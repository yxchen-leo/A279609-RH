"""Compare all 25 tabulated values with Lean and the dated 22-row OEIS snapshot."""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_snapshot import rows_and_data
from _project import LEAN, ROOT, check_version, read, require, verify_axioms

sys.path.insert(0, str(ROOT / "computations"))
from scaled import positions

CHECKS = ("csvInputs", "csvFloors", "csvObserved", "csvDifferences",
          "displayed_bound", "lastInputs", "lastFloors")


def comparison():
    """Only validated nonnegative integer literals enter the temporary Lean file."""
    rows, shown, differences, _ = rows_and_data()
    inputs = [int(r["CA_integer"]) for r in rows]
    values = [int(r["F_exact"]) for r in rows]
    require(min(inputs + values + shown + differences) >= 0, "Negative table entry")
    scaled = list(positions(verbose=False))
    require(len(scaled) == 25 and [r[0] for r in scaled] == list(range(1, 26)), "Ranks")
    require(all(type(q) is int and q >= 0 for s in scaled for q in (s[1], s[5])), "Not a natural number")
    require([s[1] for s in scaled[:22]] == inputs and [s[5] for s in scaled[:22]] == values,
            "Independent computations disagree")
    require([s[0] for s in scaled[1:] if s[6] < 0] == [25] and scaled[-1][6] == -718636135679194643,
            "Unexpected first decrease")
    paper = read(ROOT / "paper/sections/07-intervals.tex").split(r"\label{scaled}", 1)[1]
    body = paper.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0]
    table = re.findall(r"(\d+) *& *(\d+)", body)
    require(sorted((int(j), int(x)) for j, x in table) == [(s[0], s[5]) for s in scaled],
            "Printed table differs from the computed floors")
    ex_i = " ∧ ".join(f"c {j} = {s[1]}" for j, s in enumerate(scaled[22:], 22))
    ex_v = " ∧ ".join(f"a {j} = {s[5]}" for j, s in enumerate(scaled[22:], 22))
    return f"""module
public import Scaled
public import HistoricalRows
@[expose] public section
namespace IndexAudit
noncomputable section
set_option maxHeartbeats 1600000
set_option maxRecDepth 10000

theorem csvInputs : reads 0 {inputs} := actualInputs

theorem csvFloors : entries 0 22 = {values} := first22

theorem csvObserved : A279609History.observed = {shown} := rfl

theorem csvDifferences : A279609History.differences = {differences} := rfl

def displayed (i : ℕ) : ℤ := (({shown} : List ℤ)[i]?).getD 0

theorem displayed_bound (i : ℕ) (hi : i < 22) :
    displayed i ≤ a i ∧ (13 ≤ i ↔ displayed i < a i) := by
  have all : ∀ t : Fin 22,
      displayed t.val ≤ ((entries 0 22)[t.val]?).getD 0 ∧
      (13 ≤ t.val ↔ displayed t.val < ((entries 0 22)[t.val]?).getD 0) := by
    rw [csvFloors]
    decide +kernel
  have h := all ⟨i,hi⟩
  have e := entries_get 0 22 i hi
  rw [Nat.zero_add] at e
  simpa only [e] using h

theorem lastInputs : {ex_i} := nextThree

theorem lastFloors : {ex_v} := extra_terms
end
end IndexAudit
""" + "".join(f"#print axioms IndexAudit.{name}\n" for name in CHECKS)


def run(direct=False):
    if not direct:
        subprocess.run(
            ["lake", "env", sys.executable, "-I", "-B", "-X", "utf8", "-u",
             Path(__file__).resolve(), "--direct"], cwd=LEAN, check=True,
        )
        return
    print(check_version(True), flush=True)
    with tempfile.TemporaryDirectory(prefix="a279609-positions-") as name:
        tmp = Path(name)
        env = os.environ.copy()
        original = [str(Path(p).resolve()) for p in env["LEAN_PATH"].split(os.pathsep) if p]
        env["LEAN_PATH"] = os.pathsep.join([str(tmp), *original])

        def lean(*args):
            r = subprocess.run(
                ["lean", "-j1", *args], env=env, cwd=tmp, capture_output=True,
                text=True, encoding="utf-8",
            )
            if r.returncode:
                raise RuntimeError(r.stdout + r.stderr)
            return r.stdout + r.stderr

        path = tmp / "ComparePositions.lean"
        path.write_text(comparison(), encoding="utf8", newline="\n")
        output = lean("-DElab.async=false", "-o", "ComparePositions.olean", path.name)
        names = [f"IndexAudit.{q}" for q in CHECKS]
        rows = verify_axioms(output, names)
        for decl in names:
            print(f"{decl}\t{', '.join(sorted(rows[decl])) or '(none)'}", flush=True)
        replay = lean("--run", str(ROOT / "scripts/GroupReplay.lean"), "ComparePositions")
        require(re.findall(r"(?m)^OK (.+)$", replay) == ["ComparePositions"]
                and "No project overlap." in replay, "Incomplete replay of the data comparison")
        print(replay.strip())
        print("All 25 ordered inputs and floors agree with the independent calculations.")
        print("The 22 observed integers and the signed differences match HistoricalRows.")
        print("The dated table is strictly smaller exactly at positions 14 through 22.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--direct", action="store_true", help="Use an already built LEAN_PATH.")
    run(p.parse_args().direct)

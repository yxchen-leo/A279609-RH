"""Compile the supplementary proofs for the first 22 terms and check the dated CSV."""

import argparse
import csv
import os
import re
import subprocess
import sys
import tempfile
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import LEAN, ROOT, check_version, read, require, verify_axioms

HERE = ROOT / "computations"
SOURCES = HERE / "lean"
MODULES = (
    "HarmonicAudit",
    "LogExpAudit",
    "FloorsAudit",
    "TableAudit",
    "Indexed",
    "OEISAudit",
)
CHECKS = ("csvInputs", "csvFloors", "displayed_bound")


def comparison():
    """Only natural number literals from the CSV may enter the temporary Lean file."""
    with (HERE / "data/positions.csv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    require([int(r["CA_rank"]) for r in rows] == list(range(1, 23)), "Unexpected ranks")
    inputs = [int(r["CA_integer"]) for r in rows]
    values = [int(r["F_exact"]) for r in rows]
    shown = [v - int(r["exact_minus_table"]) for v, r in zip(values, rows)]
    require(min(inputs + values + shown) >= 0, "Negative table entry")
    digest = re.search(
        r'(?m)^HISTORICAL_SHA256 = "([0-9a-f]{64})"$', read(HERE / "oeis.py")
    )
    snapshot = "# A279609 (b-file synthesized from sequence entry)\n" + "".join(
        f"{label} {v}\n" for label, v in enumerate(shown, 2)
    )
    require(
        digest and sha256(snapshot.encode("ascii")).hexdigest() == digest[1],
        "The table no longer matches the dated digest",
    )
    return f"""module
public import OEISAudit
@[expose] public section
namespace IndexAudit
noncomputable section
set_option maxHeartbeats 1600000
set_option maxRecDepth 10000

theorem csvInputs : reads 0 {inputs} := actualInputs

theorem csvFloors : entries 0 22 = {values} := first22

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
end
end IndexAudit
""" + "".join(f"#print axioms IndexAudit.{name}\n" for name in CHECKS)


def run(direct=False):
    if not direct:
        subprocess.run(
            [
                "lake",
                "env",
                sys.executable,
                "-I",
                "-B",
                "-X",
                "utf8",
                "-u",
                Path(__file__).resolve(),
                "--direct",
            ],
            cwd=LEAN,
            check=True,
        )
        return
    print(check_version(True), flush=True)
    modules = [*MODULES, "ComparePositions"]
    with tempfile.TemporaryDirectory(prefix="a279609-positions-") as name:
        tmp = Path(name)
        env = os.environ.copy()
        original = [
            str(Path(p).resolve()) for p in env["LEAN_PATH"].split(os.pathsep) if p
        ]
        env["LEAN_PATH"] = os.pathsep.join([str(tmp), *original])

        def lean(*args):
            r = subprocess.run(
                ["lean", "-j1", *args],
                env=env,
                cwd=tmp,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            if r.returncode:
                raise RuntimeError(r.stdout + r.stderr)
            return r.stdout + r.stderr

        audited = set()
        for module in modules:
            source = (
                comparison()
                if module == modules[-1]
                else read(SOURCES / f"{module}.lean")
            )
            require(
                not re.search(r"\b(sorry|admit|axiom|native_decide)\b", source), module
            )
            filename = f"{module}.lean"
            (tmp / filename).write_text(source, encoding="utf8", newline="\n")
            output = lean("-o", f"{module}.olean", filename)
            names = re.findall(r"(?m)^#print axioms (\S+)$", source)
            require(
                names and not audited.intersection(names), "Check the declaration list"
            )
            rows = verify_axioms(output, names)
            audited.update(names)
            for decl in names:
                print(
                    f"{decl}\t{', '.join(sorted(rows[decl])) or '(none)'}", flush=True
                )
        require(len(audited) == 38, "Incomplete supplementary proof audit")
        replay = lean("--run", str(ROOT / "scripts/GroupReplay.lean"), *modules)
        require(
            re.findall(r"(?m)^OK (.+)$", replay) == modules
            and "No project overlap." in replay,
            "Incomplete replay of the supplementary modules",
        )
        print(replay.strip())
        print(
            "38 supplementary declarations checked. The CSV agrees on all 22 inputs and floors."
        )
        print("The dated table is strictly smaller exactly at positions 14 through 22.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--direct", action="store_true", help="Use an already built LEAN_PATH."
    )
    run(p.parse_args().direct)

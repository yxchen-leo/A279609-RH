"""Small shared helpers for the repository checks. Python 3.10 or newer."""

import json
import re
import subprocess
import tempfile
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean"
PAPER = ROOT / "paper"
RESULTS = ROOT / "verification"
OUTPUT = ROOT / "output"
ARCHIVE = OUTPUT / "A279609-source.zip"
PDF = OUTPUT / "A279609.pdf"
LEGACY_PDF = PAPER / "A279609.pdf"
TARGETS = (
    'A279609Registry.criteria',
    'A279609Registry.all_pairs',
    'A279609Registry.shifted',
    'A279609Registry.nonnegative',
    'A279609Registry.robin_criterion',
    'A279609Registry.excursions',
    'A279609Registry.growth',
    'A279609Registry.exception',
    'A279609Registry.inputs',
    'A279609Registry.values',
    'A279609Registry.deficit',
    'A279609Registry.first_scaled_drop',
    'A279609Registry.scaled_failure',
)
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def config():
    return json.loads(read(LEAN / "comparator.json"))


def check_list(directory):
    seen = set()
    for row in read(directory / "SHA256SUMS").splitlines():
        expected, name = row.split("  ", 1)
        path = (directory / name).resolve(strict=True)
        require(path.is_relative_to(directory) and path.is_file(), f"Bad path: {name}")
        require(path not in seen, f"Duplicate digest: {name}")
        require(digest(path) == expected, f"Digest mismatch: {name}")
        seen.add(path)
    require(seen, f"No hashes for {directory.name}")
    return seen


def proof_graph():
    """Return the local Solution imports in dependency order."""
    graph = {}
    stack = set()
    pattern = r"(?m)^[ \t]*(?:(?:public|private|meta|all)[ \t]+)*import[ \t]+([\w.']+)"

    def visit(name):
        require(name != "Challenge", "Solution must not depend on the specification")
        require(name not in stack, f"Import cycle at {name}")
        if name in graph:
            return
        stack.add(name)
        path = LEAN.joinpath(*name.split(".")).with_suffix(".lean")
        imports = []
        for dep in re.findall(pattern, read(path)):
            relative = LEAN.joinpath(*dep.split(".")).with_suffix(".lean")
            if relative.is_file() and dep not in imports:
                visit(dep)
                imports.append(dep)
        graph[name] = imports
        stack.remove(name)

    visit("Solution")
    require("Paper" in graph and "Equivalence" in graph, "Missing manuscript modules")
    return graph


def lean_command(direct, *args):
    prefix = [] if direct else ["lake", "env"]
    return [*prefix, "lean", "-j1", *map(str, args)]


def check_version(direct):
    expected = read(LEAN / "lean-toolchain").strip().split(":v")[-1]
    cmd = lean_command(direct, "--version")
    actual = subprocess.check_output(cmd, cwd=LEAN, text=True, encoding="utf-8")
    require(f"version {expected}," in actual, f"Unexpected Lean version: {actual}")
    return actual.strip()


def run_lean_text(source, direct):
    """Check a generated Lean file outside the project, without creating an object."""
    with tempfile.TemporaryDirectory(prefix="a279609-check-") as name:
        path = Path(name) / "Readback.lean"
        path.write_text(source, encoding="utf-8", newline="\n")
        result = subprocess.run(
            lean_command(direct, path),
            cwd=LEAN,
            text=True,
            encoding="utf-8",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
    if result.returncode:
        raise RuntimeError(result.stdout)
    return result.stdout


def axiom_map(output):
    rows = {}
    for name, group in re.findall(
        r"'([^'\n]+)' depends on axioms: \[([^\]]*)\]", output
    ):
        rows[name] = {value.strip() for value in group.split(",") if value.strip()}
    for name in re.findall(r"'([^'\n]+)' does not depend on any axioms", output):
        rows[name] = set()
    return rows


def verify_axioms(output, names):
    rows = axiom_map(output)
    require(
        set(rows) == set(names), f"Unmatched declarations: {set(rows) ^ set(names)}"
    )
    for name in names:
        require(
            rows[name] <= ALLOWED, f"Disallowed axiom in {name}: {rows[name] - ALLOWED}"
        )
    return rows


def paper_declarations():
    names = re.findall(r"(?m)^#print axioms (\S+)", read(LEAN / "Paper.lean"))
    require(
        len(names) == len(set(names)) == 83, "Unexpected Paper.lean declaration list"
    )
    return names


def declared(file):
    names = re.findall(r"(?m)^#print axioms (\S+)$", read(LEAN / (file + ".lean")))
    require(names and len(names) == len(set(names)), f"Unexpected audit list in {file}")
    return names


SUPPLEMENTS = (
    "Indexed", "HarmonicAudit", "LogExpAudit", "FloorsAudit",
    "TableAudit", "OEISAudit", "Scaled",
    "FigureSupport", "HistoricalRows", "QueueHeap", "QueueInvariant",
    "QueueRates", "QueueOrder", "QueueCorrect",
)


def audited_names():
    names = paper_declarations()
    for mod in SUPPLEMENTS:
        names.extend(declared(mod))
    require(declared("Solution") == list(TARGETS), "Solution target audit order changed")
    names.extend(TARGETS)
    require(len(names) == len(set(names)) == 176, "Expected 83 + 35 + 16 + 4 + 25 + 13 declarations")
    return names

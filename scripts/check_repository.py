"""Check the local manuscript, released files, recorded checks, and theorem map."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import (
    ALLOWED,
    LEAN,
    LEGACY_PDF,
    OUTPUT,
    PAPER,
    PDF,
    RESULTS,
    ROOT,
    TARGETS,
    audited_names,
    axiom_map,
    check_list,
    digest,
    proof_graph,
    read,
    require,
)
from check_comparator import independent_target
from check_positions import CHECKS, comparison
from check_sources import run as check_lean_sources
from package_arxiv import expand
from package_arxiv import run as check_package

MANIFEST = RESULTS / "manifest.json"


def release_files():
    """Use an explicit inventory so local editor files and Lake caches stay private."""
    lean = check_list(LEAN)
    paper = check_list(PAPER)
    require(
        {p.resolve() for p in PAPER.rglob("*.tex")} <= paper, "Missing manuscript hash"
    )
    for name in [*proof_graph(), "Challenge", "Replay"]:
        path = LEAN.joinpath(*name.split(".")).with_suffix(".lean")
        require(path.resolve() in lean, f"Unhashed module {name}")
    result = (
        lean | paper | {LEAN / "SHA256SUMS", PAPER / "SHA256SUMS", LEAN / "README.md"}
    )
    for name in (
        ".gitattributes",
        ".gitignore",
        "CITATION.cff",
        "citation.bib",
        "formalization.yaml",
        "HISTORY.md",
        "LICENSE",
        "NOTICE.md",
        "README.md",
        "README.zh-CN.md",
    ):
        result.add(ROOT / name)
    for folder, pattern in [
        (".github/workflows", "*.yml"),
        ("computations", "*.py"),
        ("computations/data", "*.csv"),
        ("docs", "*.yaml"),
        ("docs", "*.md"),
        ("scripts", "*.py"),
        ("scripts", "*.lean"),
        ("verification", "*.txt"),
        ("verification", "*.py"),
    ]:
        result.update((ROOT / folder).glob(pattern))
    for folder in ["computations", "paper", "verification"]:
        result.add(ROOT / folder / "README.md")
    for stem in ["axioms", "comparator", "computations", "lean", "pdf", "positions", "queue"]:
        result.add(RESULTS / (stem + ".log"))
    result.update([PDF, OUTPUT / "A279609-source.zip"])
    return sorted(result, key=lambda p: p.relative_to(ROOT).as_posix())


def check_navigation(files):
    for file in files:
        if file.suffix != ".md":
            continue
        text = read(file)
        # In GitHub's inline math renderer, literal angle brackets may be
        # escaped twice. Use the same TeX inequalities in both languages.
        prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        formula = r"\$\$.*?\$\$|\$[^\n$]+\$"
        math = re.findall(formula, prose, flags=re.S)
        require(
            all(not re.search(r"[<>]|\\operatorname\b", item) for item in math),
            rf"Use \lt and \gt in GitHub math in {file.name}",
        )
        rest = re.sub(formula, "", prose, flags=re.S)
        require(
            "$" not in rest and not re.search(r"\\(?:[a-zA-Z]+|[()\[\]])", rest),
            f"Check Markdown math delimiters in {file.name}",
        )
        for ref in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", text):
            url = urlsplit(ref)
            if url.scheme or not url.path:
                continue
            path = (file.parent / unquote(url.path)).resolve()
            require(
                path.is_relative_to(ROOT) and (path.exists() or path == MANIFEST),
                f"Invalid link from {file.name}: {ref}",
            )
            if url.fragment and path.suffix == ".lean":
                lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", url.fragment)
                require(
                    lines
                    and 0
                    < int(lines[1])
                    <= int(lines[2] or lines[1])
                    <= len(read(path).splitlines()),
                    f"Invalid source lines: {ref}",
                )


def check_map():
    text = read(ROOT / "docs/statement-index.yaml")
    names = audited_names()
    rows = re.findall(
        r"(?m)^  - name: (\S+)\n    file: (lean/[\w./]+\.lean)\n    line: (\d+)$", text
    )
    require([x[0] for x in rows] == names, "Outdated declaration index")
    for name, file, num in rows:
        src = (ROOT / file).resolve()
        require(src.is_relative_to(LEAN), file)
        line = read(src).splitlines()[int(num) - 1]
        require(name.split(".")[-1] in line, f"Check the source line for {name}")
    thms = re.findall(
        r"(?m)^  (Theorem|Lemma|Proposition|Corollary) (\d+\.\d+): (\S+)$", text
    )
    eqs = re.findall(r'(?m)^  "\((\d+\.\d+)\)": (\S+)$', text)
    # The four result environments share a counter. Equations have their own.
    expected_results, expected_equations = [], []
    section = result = equation = 0
    for match in re.finditer(
        r"\\section\{|\\begin\{(theorem|lemma|proposition|corollary|equation)\}",
        expand(),
    ):
        kind = match[1]
        if kind is None:
            section += 1
            result = equation = 0
        elif kind == "equation":
            equation += 1
            expected_equations.append(f"{section}.{equation}")
        else:
            result += 1
            expected_results.append((kind.title(), f"{section}.{result}"))
    require(len(thms) == 14 and [t[:2] for t in thms] == expected_results, "Check result numbers and types")
    require([t[0] for t in eqs] == expected_equations, "Check equation numbers")
    require(all(t[-1] in names for t in thms + eqs), "Unknown declaration in the map")
    targets = re.findall(r"(?m)^  - (A279609Registry\.\w+)$", text)
    require(targets == list(TARGETS), "Unexpected top-level targets")
    metadata = read(ROOT / "formalization.yaml")
    # Check the project's fixed YAML layout with only the Python standard library.
    aligned = re.findall(
        r"(?m)^    lean: (\S+)\n    module: (\S+)\n    status: proved$", metadata
    )
    require(
        len(aligned) == len(rows)
        and set(aligned) == {(name, file) for name, file, _ in rows},
        "The proved statements in formalization.yaml differ from the index",
    )
    require(
        re.findall(r"(?m)^  - declaration: (\S+)$", metadata) == list(TARGETS),
        "Missing or reordered registry target",
    )
    links = {k: f"../{f}#L{n}" for k, f, n in rows}
    markdown = read(ROOT / "docs/theorem-map.md")
    for entry in thms + eqs:
        key = " ".join(entry[:-1]) if len(entry) == 3 else f"({entry[0]})"
        name = entry[-1]
        line = next(
            (s for s in markdown.splitlines() if s.startswith(f"| [{key}](")), ""
        )
        require(f"({links[name]})" in line, f"Outdated theorem map link for {key}")
    print(f"Theorem map: 14 numbered results, 17 equations and {len(names)} checked declarations.")


def check_records():
    baseline = axiom_map(read(LEAN / "Verification.txt"))
    records = read(RESULTS / "axioms.log")
    reports = {}
    for line in records.splitlines():
        if "\t" in line:
            name, seq = line.split("\t")
            reports[name] = set() if seq == "(none)" else set(seq.split(", "))
    require(
        set(reports) == set(audited_names()), "Incomplete axiom log"
    )
    require(
        all(
            axioms <= ALLOWED and baseline.get(name) == axioms
            for name, axioms in reports.items()
        ),
        "Recorded axiom sets differ",
    )
    log = read(RESULTS / "lean.log")
    require(
        re.findall(r"(?m)^OK (.+)$", log) == list(proof_graph()),
        "Incomplete project replay",
    )
    require(
        "No project overlap." in log, "Replay did not exclude the project from its base"
    )
    require(
        re.findall(r"(?m)^Lean accepted (\S+) with", read(RESULTS / "comparator.log"))
        == list(TARGETS),
        "Missing statement comparison",
    )
    require(
        read(RESULTS / "integer-check.txt").strip()
        in read(RESULTS / "computations.log"),
        "Data log mismatch",
    )
    computations = read(RESULTS / "computations.log")
    require(
        "Direct sorting at scale 2^192 agrees on all 6664 selections." in computations
        and "Checked 13206 rate intervals and the cutoff." in computations
        and "Scanning all rivals gives minimum separation 987584540354195445." in computations,
        "Missing direct order and separation check",
    )
    require(
        "All page margins passed" in read(RESULTS / "pdf.log"),
        "Missing PDF layout check",
    )
    independent_target()
    comparison()
    records = read(RESULTS / "positions.log")
    require(
        re.findall(r"(?m)^OK (.+)$", records) == ["ComparePositions"]
        and "No project overlap." in records,
        "Missing replay of the first 25 terms",
    )
    names = [f"IndexAudit.{k}" for k in CHECKS]
    reported = [line.split("\t") for line in records.splitlines() if "\t" in line]
    require(
        len(names) == 7 and [n for n, _ in reported] == names, "Incomplete table audit"
    )
    require(
        all(
            axioms == "(none)" or set(axioms.split(", ")) <= ALLOWED
            for _, axioms in reported
        ),
        "Unexpected axiom in the supplementary checks",
    )
    print("Table proof: 25 values, seven data checks and a separate replay.")
    queue = read(RESULTS / "queue.log")
    require(
        "agree on 6664 selections from 6542 primes" in queue
        and "Minimum separation 987584540354195445." in queue
        and "Verified the 94624-bit product and its divisor sum" in queue
        and "All 13326 bytes" in queue
        and "Queue code and general soundness exclude the recorded trace. The concrete proof uses it." in queue
        and "The historical comparison uses the fixed values. The floor proof and 13 targets exclude them." in queue
        and "fb0a6bbe4e119ce4751a633152baf87ac442bc6d6f9bec6deb2b84a611cd9060" in queue,
        "Incomplete queue cross-check",
    )


def check_manuscript():
    check_package(check=True)
    require(
        digest(PDF) == digest(LEGACY_PDF),
        "The two published paths must have identical bytes",
    )
    tex = expand()
    results = re.findall(r"\\begin\{(theorem|lemma|proposition|corollary)\}", tex)
    require(
        len(results) == 14 and tex.count(r"\begin{proof}") == 14,
        "Unexpected theorem or proof count",
    )
    require(tex.count(r"\begin{equation}") == 17, "Unexpected equation count")
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex)
    require(
        len(labels) == len(set(labels)) and set(refs) <= set(labels),
        "Check label references",
    )
    keys = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    bib = read(PAPER / "references.bib")
    require(keys == re.findall(r"(?m)^@\w+\{([^,]+),", bib), "Bibliography keys differ")
    cited = {
        k.strip()
        for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex)
        for k in group.split(",")
    }
    require(set(keys) == cited, "Citation keys differ")
    require(
        all(doi in bib for doi in re.findall(r"https://doi.org/([^}]+)", tex)),
        "Missing DOI",
    )
    require("81\\,053\\,642" in tex and "81\\,053\\,635" in tex, "Check the OEIS note")
    print("Manuscript, bibliography, label references and published PDF paths agree.")


def inventory(files):
    packages = json.loads(read(LEAN / "lake-manifest.json"))["packages"]
    return {
        "algorithm": "SHA-256",
        "toolchain": read(LEAN / "lean-toolchain").strip(),
        "mathlib": next(p["rev"] for p in packages if p["name"] == "mathlib"),
        "replay_modules": len(proof_graph()),
        "audited_declarations": len(audited_names()),
        "position_checks": len(CHECKS),
        "queue_declarations": sum(n.startswith("A279609Queue.") for n in audited_names()),
        "compared_theorems": list(TARGETS),
        "files": {p.relative_to(ROOT).as_posix(): digest(p) for p in files},
    }


def run(write=False):
    check_manuscript()
    check_map()
    check_records()
    files = release_files()
    check_lean_sources(inventory=files)
    check_navigation(files)
    current = inventory(files)
    if write:
        MANIFEST.write_text(
            json.dumps(current, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    saved = json.loads(read(MANIFEST))
    if current != saved:
        old = saved.get("files", {})
        changed = sorted(
            k
            for k in set(old) | set(current["files"])
            if old.get(k) != current["files"].get(k)
        )
        raise ValueError(
            f"Manifest changed. Check environment fields and files: {changed}"
        )
    print(f"Checked {len(files)} release files against the SHA-256 manifest.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--write",
        action="store_true",
        help="Regenerate the inventory after reviewing a release.",
    )
    run(p.parse_args().write)

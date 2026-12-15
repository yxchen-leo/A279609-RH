"""Compile the modular manuscript or the archived, expanded TeX in a clean directory."""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import ARCHIVE, LEGACY_PDF, PAPER, PDF, digest, read, require
from package_arxiv import run as package


def compile_paper(folder, engine):
    if engine == "pdflatex":
        cmd = [
            "pdflatex",
            "-no-shell-escape",
            "-halt-on-error",
            "-interaction=nonstopmode",
            "-file-line-error",
            "main.tex",
        ]
        passes = 3
    else:
        cmd = ["tectonic", "--keep-logs", "main.tex"]
        passes = 1
    for _ in range(passes):
        result = subprocess.run(
            cmd,
            cwd=folder,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
        )
        if result.returncode:
            raise RuntimeError(result.stdout[-5000:])
    log = read(folder / "main.log")
    bad = re.findall(
        r"(?im)^.*(?:Overfull \\[hv]box|undefined (?:references|citations)|"
        r"(?:Reference|Citation) .+ undefined|multiply defined|Rerun to get|^!).*$",
        log,
    )
    require(not bad, "Typesetting problems:\n" + "\n".join(bad))
    page = re.search(r"Output written on .+? \((\d+) pages?", log)
    require(page and int(page[1]) >= 1, "Cannot find page count")
    pdf = folder / "main.pdf"
    require(pdf.read_bytes().startswith(b"%PDF-"), "No PDF produced")
    print(
        f"{engine} compiled {page[1]} pages with no unresolved references or overfull boxes."
    )
    return pdf, int(page[1])


def write_hashes():
    files = sorted(
        p
        for p in PAPER.rglob("*")
        if p.is_file()
        and (p.suffix in (".tex", ".bib") or p.name in ("A279609.pdf", "support.pdf"))
    )
    text = "".join(f"{digest(p)}  {p.relative_to(PAPER).as_posix()}\n" for p in files)
    (PAPER / "SHA256SUMS").write_text(text, encoding="utf-8", newline="\n")


def run(engine="auto", archive=False, target=None, publish=False):
    if engine == "auto":
        engine = "pdflatex" if shutil.which("pdflatex") else "tectonic"
    require(shutil.which(engine), f"Install {engine} or select a different --engine")
    require(not (publish and target), "Use --output or --publish, not both")
    with tempfile.TemporaryDirectory(prefix="a279609-tex-") as temp:
        folder = Path(temp)
        if archive:
            package(check=True)
            with ZipFile(ARCHIVE) as z:
                (folder / "main.tex").write_bytes(z.read("main.tex"))
        else:
            for source in PAPER.rglob("*.tex"):
                dest = folder / source.relative_to(PAPER)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, dest)
        pdf, count = compile_paper(folder, engine)
        if publish:
            PDF.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pdf, PDF)
            shutil.copyfile(pdf, LEGACY_PDF)
            package()
            write_hashes()
        elif target:
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(pdf, target)
        return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--engine", choices=("auto", "pdflatex", "tectonic"), default="auto"
    )
    parser.add_argument(
        "--archive", action="store_true", help="Compile the existing source ZIP."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--output", type=Path, help="Keep a copy of the test PDF at this path."
    )
    mode.add_argument(
        "--publish",
        action="store_true",
        help="Refresh the two identical PDF paths, source ZIP and paper hashes locally.",
    )
    args = parser.parse_args()
    run(args.engine, args.archive, args.output, args.publish)

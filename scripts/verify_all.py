"""Run the project checks sequentially. The default includes both compilation and replay."""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_paper
import check_axioms
import check_comparator
import check_lean
import check_positions
import check_queue
import check_repository
from _project import PDF, ROOT, require


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--quick",
        action="store_true",
        help="Repository and arithmetic only, using Python.",
    )
    mode.add_argument(
        "--lean-only",
        action="store_true",
        help="Build, replay, inspect axioms, compare the 13 statements, verify the 25 terms and run the queue.",
    )
    mode.add_argument(
        "--paper-only",
        action="store_true",
        help="Check both manuscript builds and publication files.",
    )
    parser.add_argument(
        "--direct",
        action="store_true",
        help="Skip the Lake build only for an existing validated LEAN_PATH.",
    )
    parser.add_argument(
        "--engine", choices=["auto", "pdflatex", "tectonic"], default="auto"
    )
    parser.add_argument(
        "--measure",
        action="store_true",
        help="Also measure the PDF margins using Poppler.",
    )
    opts = parser.parse_args()
    if not opts.lean_only:
        check_repository.run()
        if not opts.paper_only:
            subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-I",
                    "-X",
                    "utf8",
                    "-u",
                    ROOT / "scripts/check_computations.py",
                ],
                check=True,
            )
        if not opts.quick:
            with tempfile.TemporaryDirectory(prefix="a279609-paper-") as tmp:
                main = Path(tmp) / "modular.pdf"
                archive = Path(tmp) / "archive.pdf"
                n = build_paper.run(opts.engine, target=main)
                require(
                    build_paper.run(opts.engine, archive=True, target=archive) == n,
                    "The expanded package paginates differently",
                )
                if opts.measure:
                    from check_pdf import run

                    for pdf in [PDF, main, archive]:
                        require(
                            run(pdf) == n,
                            "The published and rebuilt PDFs have different page counts",
                        )
    if not (opts.quick or opts.paper_only):
        check_lean.run(opts.direct)
        check_axioms.run(opts.direct)
        check_comparator.run(opts.direct)
        check_positions.run(opts.direct)
        check_queue.run(opts.direct)
    print("Selected checks passed.")


if __name__ == "__main__":
    main()

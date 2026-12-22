"""Run the independent integer and rational checks and reproduce the recorded data."""

import sys
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_snapshot import run as check_snapshot
from _project import LEGACY_PDF, PDF, check_list, digest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LEAN = ROOT / "lean"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_files():
    check_list(LEAN)
    check_list(ROOT / "paper")
    require(
        digest(PDF) == digest(LEGACY_PDF),
        "The link for earlier readers must serve the current PDF",
    )
    print("Lean and manuscript file checksums agree.")


def check_appendix():
    proc = run(
        [sys.executable, "-I", str(ROOT / "computations" / "finite.py")],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode:
        raise RuntimeError(proc.stderr or proc.stdout)
    expected = (ROOT / "verification" / "integer-check.txt").read_text(
        encoding="utf-8-sig"
    )
    require(
        proc.stdout.splitlines()[:-1] == expected.splitlines(),
        "integer calculation differs from the recorded output",
    )
    print(proc.stdout.rstrip())


def check_extension():
    with TemporaryDirectory(prefix="a279609-") as d:
        tmp = Path(d)
        for file in ["A279609.lean", "make_extended.py"]:
            copyfile(LEAN / file, tmp / file)
        proc = run(
            [sys.executable, "-I", "-X", "utf8", "make_extended.py"],
            cwd=tmp,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if proc.returncode:
            raise RuntimeError(proc.stderr or proc.stdout)
        regenerated = (tmp / "Extended.lean").read_text(encoding="utf-8")
        published = (LEAN / "Extended.lean").read_text(encoding="utf-8")
        require(regenerated == published, "extended certificate differs")
        print("The regenerated Extended.lean agrees after normalizing line endings.")


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10 or newer is required.")
    check_files()
    check_appendix()
    check_extension()
    check_snapshot()
    for name in ("order.py", "oeis.py", "figure.py", "scaled.py"):
        run(
            [
                sys.executable,
                "-I",
                "-B",
                "-X",
                "utf8",
                str(ROOT / "computations" / name),
            ],
            check=True,
        )
    print("All data checks passed. Use scripts/check_lean.py to check the proofs.")

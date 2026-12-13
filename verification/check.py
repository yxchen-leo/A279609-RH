"""Check the Lean files and integer data, optionally comparing the paper on main."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LEAN = ROOT / "lean"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_files():
    for entry in (LEAN / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = entry.split("  ", 1)
        require(Path(name).name == name, "unexpected path in manifest")
        actual = sha256((LEAN / name).read_bytes()).hexdigest()
        require(actual == digest, f"checksum mismatch for {name}")
    print("Lean file checksums agree.")


def check_calculation(paper_dir):
    cmd = [sys.executable, "-I", str(HERE / "compare.py")]
    if paper_dir is not None:
        cmd.extend(["--paper-dir", str(paper_dir)])
    proc = run(cmd, capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr or proc.stdout)
    expected = (HERE / "integer-check.txt").read_text(encoding="utf-8-sig")
    require(proc.stdout.splitlines()[:-1] == expected.splitlines(),
            "integer calculation differs from the recorded output")
    print(proc.stdout.rstrip())


def check_extension():
    with TemporaryDirectory(prefix="a279609-") as d:
        tmp = Path(d)
        for file in ["A279609.lean", "make_extended.py"]:
            copyfile(LEAN / file, tmp / file)
        proc = run([sys.executable, "-I", "-X", "utf8", "make_extended.py"],
                   cwd=tmp, capture_output=True, text=True, encoding="utf-8")
        if proc.returncode:
            raise RuntimeError(proc.stderr or proc.stdout)
        regenerated = (tmp / "Extended.lean").read_text(encoding="utf-8")
        published = (LEAN / "Extended.lean").read_text(encoding="utf-8")
        require(regenerated == published, "extended certificate differs")
        print("The regenerated Extended.lean agrees after normalizing line endings.")


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10 or newer is required.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--paper-dir", type=Path,
                        help="also compare Appendix A in main's paper directory")
    args = parser.parse_args()
    check_files()
    check_calculation(args.paper_dir)
    check_extension()
    run([sys.executable, "-I", str(HERE.parent / "prove2me" / "build.py")],
        check=True)
    print("The data checks passed. To check the proof, run Lean as described in the README.")

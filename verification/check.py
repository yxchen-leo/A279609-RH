"""Check the published source bundle and independently regenerate the integer data."""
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
    for folder in [LEAN, ROOT / "paper"]:
        for entry in (folder / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            digest, name = entry.split("  ", 1)
            target = (folder / name).resolve(strict=True)
            require(not Path(name).is_absolute() and ".." not in Path(name).parts
                    and target.is_relative_to(folder.resolve()) and target.is_file(),
                    "unexpected path in manifest")
            actual = sha256(target.read_bytes()).hexdigest()
            require(actual == digest, f"checksum mismatch for {name}")
    print("Lean and manuscript file checksums agree.")


def check_appendix():
    proc = run([sys.executable, "-I", str(HERE / "compare.py")],
               capture_output=True, text=True)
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
    check_files()
    check_appendix()
    check_extension()
    print("The data checks passed. To check the proof, run Lean as described in the README.")

"""Compare the local calculation with Lean and, optionally, Appendix A."""
from argparse import ArgumentParser
from ast import dump, parse
from hashlib import sha256
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def decode(lean):
    packed = re.search(r"def blocks : List ℕ := \[\s*(.*?)\s*\]", lean, re.S)
    tail = re.search(
        r"def multipliers : List ℕ := blocks\.flatMap \(unpack 64\) \+\+ "
        r"unpack (\d+) (0x[0-9a-f]+)\s", lean)
    check(packed and tail, "unexpected Lean encoding")
    blocks = [(64, int(hexword, 16)) for hexword in packed[1].split(",")]
    blocks.append((int(tail[1]), int(tail[2], 16)))
    return b"".join(word.to_bytes(2*n, "little") for n, word in blocks)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--paper-dir", type=Path, help="directory containing main.tex")
    args = parser.parse_args()
    code = read(HERE / "verify.py")
    tex = None
    if args.paper_dir is not None:
        tex = read(args.paper_dir / "main.tex")
        appendix = "".join(re.findall(
            r"\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}", tex, re.S))
        check(dump(parse(appendix)) == dump(parse(code)), "appendix differs from verify.py")
    # Only intercept the hash call at the end, after every interval check.
    seen = []

    def record(data):
        seen.append(data)
        return sha256(data)

    env = {"__name__": "paper_appendix"}
    exec(compile(code, str(HERE / "verify.py"), "exec"), env)
    env["sha256"] = record
    env["verify"]()
    check(len(seen) == 1 and len(seen[0]) == 2*6663, "unexpected trace length")
    if tex is not None:
        check(sha256(seen[0]).hexdigest() in tex, "digest differs from the paper")
    check(seen[0] == decode(read(HERE.parent / "lean" / "A279609.lean")), "multiplier mismatch")
    prefix = "Appendix matches verify.py. " if tex is not None else ""
    print(prefix + "All 6663 multipliers match the Lean data.")


if __name__ == "__main__":
    main()

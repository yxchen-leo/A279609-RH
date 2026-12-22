"""Execute the Lean pairing heap and compare it with the appendix and proof data."""

import argparse
import heapq
import io
import math
import re
import struct
import subprocess
import sys
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import (
    LEAN,
    ROOT,
    TARGETS,
    check_version,
    lean_command,
    proof_graph,
    read,
    require,
)

sys.path.insert(0, str(ROOT / "computations"))
from finite import decode


def appendix():
    """Record the Python program's choices without changing its comparisons."""
    path = ROOT / "verification/verify.py"
    env = {"__name__": "appendix"}
    exec(compile(read(path), str(path), "exec"), env)
    factors, gaps = [], []
    weights = {}

    def pop(heap):
        item = heapq.heappop(heap)
        _, p, s, lo = item
        require(s == weights.get(p, 1), "Unexpected prime-power divisor sum")
        weights[p] = p * s + 1
        factors.append(p)
        gaps.append(lo - max(threshold, -heap[0][0]))
        return item

    threshold = env["rate"](env["T"], 1)[1]
    env["heappop"] = pop
    out = io.StringIO()
    with redirect_stdout(out):
        env["verify"]()
    require(
        out.getvalue().strip() == read(ROOT / "verification/integer-check.txt").strip(),
        "Python integer report changed",
    )
    require(len(weights) == 6542 and len(factors) == 6664, "Incomplete Python run")
    return factors, min(gaps)


def natural(digits):
    """Parse large decimal output in small chunks without disabling Python's limit."""
    require(re.fullmatch(r"[1-9][0-9]{0,29999}", digits), "Invalid terminal integer")
    n = 0
    for i in range(0, len(digits), 12):
        part = digits[i : i + 12]
        n = n * 10 ** len(part) + int(part)
    return n


def compare(output):
    lines = output.splitlines()
    keys = ("minimum", "factors", "product", "sigma")
    require(
        len(lines) == len(keys)
        and all(line.startswith(key + " ") for line, key in zip(lines, keys)),
        "Unexpected Lean queue output",
    )
    least, trace, product, total = (line.split(" ", 1)[1] for line in lines)
    factors = list(map(int, trace.split()))
    expected, separation = appendix()
    require(factors == expected, "Lean and Python selected different primes")
    require(int(least) == separation == 987584540354195445, "Separation mismatch")

    data = decode(read(LEAN / "A279609.lean"))
    require(
        factors == [2, *(p for (p,) in struct.iter_unpack("<H", data))],
        "Queue output differs from the recorded Lean list",
    )
    counts = Counter(factors)
    n = math.prod(factors)
    sigma = math.prod((p ** (a + 1) - 1) // (p - 1) for p, a in counts.items())
    require(n == natural(product) and n.bit_length() == 94624, "Product mismatch")
    require(sigma == natural(total), "Divisor sum mismatch")
    print(
        f"Lean and Python agree on {len(factors)} selections from {len(counts)} primes."
    )
    print(f"Minimum separation {separation}.")
    print(
        f"Verified the {n.bit_length()}-bit product and its divisor sum from the prime powers."
    )
    print(f"All {len(data)} bytes after the first selection agree with the proof data.")
    print(f"SHA-256 {sha256(data).hexdigest()}")


def run(direct=False):
    print(check_version(direct), flush=True)
    command = lean_command(direct, "--run", ROOT / "scripts/RunQueue.lean")
    proc = subprocess.run(command, cwd=LEAN, capture_output=True, encoding="utf-8")
    if proc.returncode:
        raise RuntimeError(proc.stderr or proc.stdout)
    compare(proc.stdout)
    sys.stdout.flush()
    audit = lean_command(
        direct,
        "--run",
        ROOT / "scripts/CheckDependencies.lean",
        *proof_graph(),
        "--targets",
        *TARGETS,
    )
    subprocess.run(audit, cwd=LEAN, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--direct", action="store_true", help="Use an already built LEAN_PATH."
    )
    run(parser.parse_args().direct)

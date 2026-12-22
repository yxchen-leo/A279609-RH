"""Reconstruct the order by sorting prime-power layers, without using a heap."""

import sys
from functools import cache
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from finite import check, decode, read
import verify as appendix

ROOT = Path(__file__).resolve().parents[1]
SCALE = 1 << 192
LIMIT = 65536


def logarithm(a, b):
    """Enclose SCALE * log(a/b) using exact powers and one floor per term."""
    check(0 < b <= a <= 2 * b, "Invalid logarithm argument")
    if a == b:
        return 0, 0
    x, y = a - b, a + b
    # For z = x/y <= 1/3, the tail starting at odd j is at most
    # (9/8) * 2*z**j/j. Stop as soon as that costs at most one unit.
    num, den = 2 * SCALE * x, y
    lo = count = 0
    j = 1
    while 9 * num > 8 * j * den:
        lo += num // (j * den)
        count += 1
        num *= x * x
        den *= y * y
        j += 2
    return lo, lo + count + 1


@cache
def log_integer(n):
    k = n.bit_length() - 1
    lo, hi = logarithm(n, 1 << k)
    a, b = logarithm(2, 1)
    return lo + k * a, hi + k * b


def bounds(p, weight):
    d = p * weight
    a, b = logarithm(d + 1, d)
    log_lo, log_hi = log_integer(p)
    check(log_lo > 0 and a > 0, "Nonpositive endpoint")
    return a * SCALE // log_hi, (b * SCALE + log_lo - 1) // log_lo


def sorted_layers():
    """Generate every layer above the threshold and the first below for each prime."""
    lower, upper = bounds(LIMIT, 1)
    rows = []
    last = {}
    for p in range(2, LIMIT + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        b = 1
        while True:
            lo, hi = bounds(p, b)
            if hi < lower:
                last[p] = (lo, hi, b)
                break
            check(lo > upper, f"Unresolved cutoff for prime {p}")
            rows.append((lo, hi, p, b))
            b = p * b + 1
    rows.sort(reverse=True)
    check(
        all(x[0] > y[1] for x, y in zip(rows, rows[1:])),
        "Overlapping consecutive rates",
    )
    return rows, last


def verify_intervals(rows, last):
    """Check the appendix endpoints and compute the gap by scanning all rivals."""
    check(
        (appendix.T, appendix.Q) == (LIMIT, 1 << 96), "Unexpected appendix parameters"
    )

    def compare(p, b, narrow):
        lo, hi = appendix.rate(p, b)
        a, z = narrow
        check(
            lo * SCALE <= a * appendix.Q <= z * appendix.Q <= hi * SCALE,
            f"Unexpected rate enclosure for p={p}, b={b}",
        )
        return lo, hi

    t_lo, t_hi = compare(LIMIT, 1, bounds(LIMIT, 1))
    intervals = {(p, b): compare(p, b, (lo, hi)) for lo, hi, p, b in rows}
    for p, (lo, hi, b) in last.items():
        intervals[p, b] = compare(p, b, (lo, hi))
    weight = {p: 1 for p in last}
    upper = {p: intervals[p, 1][1] for p in last}
    gaps = []
    for _, _, p, b in rows:
        check(weight[p] == b, "Layer order changed within a prime")
        upper.pop(p)
        gap = intervals[p, b][0] - max(t_hi, max(upper.values()))
        check(gap > 0, "Uncertified selection")
        gaps.append(gap)
        weight[p] = p * b + 1
        upper[p] = intervals[p, weight[p]][1]
    check(all(weight[p] == last[p][2] for p in last), "Skipped a prime layer")
    check(max(upper.values()) < t_lo, "Terminal cutoff failed")
    check(min(gaps) == gaps[-1] == 987584540354195445, "Unexpected minimum separation")
    return gaps[-1]


def main():
    rows, last = sorted_layers()
    check(
        len(last) == 6542 and len(rows) == 6664 and rows[0][2] == 2,
        "Unexpected number of primes or selections",
    )
    data = b"".join(p.to_bytes(2, "little") for _, _, p, _ in rows[1:])
    check(data == decode(read(ROOT / "lean" / "A279609.lean")), "Sorted order differs")
    print("Direct sorting at scale 2^192 agrees on all 6664 selections.")
    gap = verify_intervals(rows, last)
    print(
        f"Checked {len(rows) + len(last)} rate intervals and the cutoff. "
        f"Scanning all rivals gives minimum separation {gap}."
    )


if __name__ == "__main__":
    main()

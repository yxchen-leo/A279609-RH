"""Exact rational enclosures of F at the first 22 colossally abundant inputs.
Only the Python standard library is used. No floating-point calls or external constants.
The argument list comes from the multiplier data in the Lean proof.
The optional --b-file lets readers compare a downloaded OEIS A279609 table.
"""

import argparse
import csv
import sys
from fractions import Fraction as Fr
from hashlib import sha256
from math import comb, factorial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from finite import decode, read

HERE = Path(__file__).resolve().parent

# Byte digest of https://oeis.org/A279609/b279609.txt, retrieved 2026-12-15.
HISTORICAL_SHA256 = "54d402fa9d632b7d03544a74259719e5495ea05dd1d96858a0d37788e5924541"

Q = 10**64


def ceil(a, b=1):
    return -((-a) // b)


def check(c, msg):
    if not c:
        raise ArithmeticError(msg)


# Let h(n)=H_n-log n. For f=U,L below, h(n)-h(n+1)-f(1/n)+f(1/(n+1))
# equals E_f(x)=log(1+x)-x/(1+x)-f(x)+f(x/(1+x)) at x=1/n.
# E_f(0)=0. Check the sign of every coefficient of (1+x)^(deg f+1)*E_f'(x).
# This proves E_U<=0 and E_L>=0 on x>=0. Sum to infinity using h(n)->gamma:
# L(1/n)<=h(n)-gamma<=U(1/n).
U = [0, Fr(1, 2), -Fr(1, 12), 0, Fr(1, 120)]
L = U + [0, -Fr(1, 252)]


def derivative(f):
    d = len(f) - 1
    t = [0] * (2 * d + 1)
    for j in range(d):
        t[j + 1] += comb(d - 1, j)
    for i, c in enumerate(f[1:], 1):
        for j in range(d + 2):
            t[i - 1 + j] -= i * c * comb(d + 1, j)
        for j in range(d + 1 - i):
            t[i - 1 + j] += i * c * comb(d - i, j)
    return t


check(max(derivative(U)) == min(derivative(L)) == 0, "derivative sign")


def corr(n):
    x = Fr(1, n)
    lo = sum(c * x**i for i, c in enumerate(L))
    hi = sum(c * x**i for i, c in enumerate(U))
    return Q * lo.numerator // lo.denominator, ceil(Q * hi.numerator, hi.denominator)


# Integer endpoints in units of 1/Q. For 1<=a/b<=2, z=(a-b)/(a+b)<=1/3.
# Truncate log at m terms. Its remaining terms sum to at most
# 2/(2m+1) * (1/3)^(2m+1)/(1-1/9). Round each rational term separately.
def unit(a, b):
    check(0 < b <= a <= 2 * b, "log domain")
    m = 77
    check(9 * Q < 4 * (2 * m + 1) * 3 ** (2 * m + 1), "log remainder")
    c, d = a - b, a + b
    t = sum(2 * Q * c**i // (i * d**i) for i in range(1, 2 * m, 2))
    return t, t + m + 1


l2, u2 = unit(2, 1)


def logq(a, b=1):
    check(a >= b > 0, "log positive")
    k = 0
    while 2 * b <= a:
        k += 1
        b *= 2
    lower, upper = unit(a, b)
    return lower + k * l2, upper + k * u2


# 0<=x<=42. Compute exp(x) using direct rational powers in the recurrence,
# rounding out after each term. Remaining terms from j=M on are bounded by
# 42^M/M! * (M+1)/(M+1-42).
def exp_pair(lower, upper):
    M = 250
    check(
        0 <= lower <= upper <= 42 * Q
        and Q * 42**M * (M + 1) < factorial(M) * (M + 1 - 42),
        "exp remainder",
    )
    a = b = lo = hi = Q
    for j in range(1, M):
        a = a * lower // (j * Q)
        b = ceil(b * upper, j * Q)
        lo += a
        hi += b
    return lo, hi + 1


def harmonic(n):
    h = sum(Q // k for k in range(1, n + 1))
    return h, h + n


M = 2**15
hl, hu = harmonic(M)
ll, lu = logq(M)
cl, cu = corr(M)
gl, gu = hl - lu - cu, hu - ll - cl
check(0 < gl <= gu < Q and (gu - gl) * 10**27 < Q, "gamma bounds")


def divisor_sum(n):
    t = n
    p = 2
    res = 1
    while p * p <= t:
        b = 1
        while t % p == 0:
            t //= p
            b = b * p + 1
        res *= b
        p = 3 if p == 2 else p + 2
    return res * (1 + t if t > 1 else 1)


def gap(n):
    if n <= M:
        lower, upper = harmonic(n)
    else:
        cl, cu = corr(n)
        ll, lu = logq(n)
        lower, upper = ll + gl + cl, lu + gu + cu
    el, eu = exp_pair(lower, upper)
    ll, lu = logq(lower, Q)[0], logq(upper, Q)[1]
    check(0 <= ll <= lu, "log bounds")
    s = divisor_sum(n)
    return s, lower + el * ll // Q - s * Q, upper + ceil(eu * lu, Q) - s * Q


def dec(a, upper=False, d=8):
    r = 10**d
    z = ceil(a * r, Q) if upper else a * r // Q
    return f"{z // r}.{z % r:0{d}d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--b-file",
        type=Path,
        help="Optionally compare another downloaded table by position, without changing the historical snapshot.",
    )
    args = parser.parse_args()
    with (HERE / "data/positions.csv").open(encoding="utf-8", newline="") as handle:
        records = list(csv.DictReader(handle))
    check(len(records) == 22, "expected 22 rows")
    data = decode(read(HERE.parent / "lean/A279609.lean"))
    check(len(data) == 2 * 6663, "multiplier count")
    n = 2
    mismatches = []
    b_file = "# A279609 (b-file synthesized from sequence entry)\n"
    floors = []
    for j, expected in enumerate(records, 1):
        if j > 1:
            i = 2 * (j - 2)
            n *= int.from_bytes(data[i : i + 2], "little")
        sigma, lower, upper = gap(n)
        check(lower <= upper and lower // Q == upper // Q, (j, "uncertain floor"))
        value = lower // Q
        floors.append(value)
        exact = [j, n, sigma, dec(lower), dec(upper, True), value]
        check(
            list(expected.values())[:-1] == list(map(str, exact)),
            (j, "enclosure changed"),
        )
        delta = int(expected["exact_minus_table"])
        check(delta >= 0, (j, "sign of discrepancy"))
        if delta:
            mismatches.append(j)
        b_file += f"{j + 1} {value - delta}\n"
    check(
        sha256(b_file.encode("ascii")).hexdigest() == HISTORICAL_SHA256,
        "OEIS snapshot mismatch",
    )
    check(mismatches == list(range(14, 23)), "unexpected positions")
    check(
        floors[13] == 81053642 and int(records[13]["exact_minus_table"]) == 7,
        "position 14",
    )
    print("Certified 22 floors from the Lean multiplier sequence.")
    print("The displayed values on 2026-12-15 are smaller at positions 14 through 22.")
    print("Position 14 (OEIS index 15): F(367567200) = 81053642, displayed 81053635.")
    if args.b_file:
        rows = []
        for line in read(args.b_file).splitlines():
            s = line.partition("#")[0].strip()
            if s:
                label, item = map(int, s.split())
                rows.append((label, item))
        check(len(rows) >= 22, "supply at least 22 terms")
        print(
            "Differences in the supplied file by position (position, label, formula minus data):"
        )
        print(
            [
                (j, label, v - item)
                for j, (v, (label, item)) in enumerate(zip(floors, rows), 1)
                if v != item
            ]
        )


if __name__ == "__main__":
    main()

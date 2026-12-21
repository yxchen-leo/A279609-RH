"""Verify the first drop using integer and rational arithmetic only, Python >= 3.10.

Lean proves that the listed factors give successive colossally abundant
integers. This independent numerical check uses only the factors and the
definitions, without reading Lean's enclosures, the OEIS table or its code.
"""
import argparse
import csv
import io
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path

RATIOS = (3, 2, 5, 2, 3, 7, 2, 11, 13, 2, 3, 5, 17, 19, 23, 2, 29, 31, 7, 3, 37, 41, 43, 2)
Q = 10**68
N = 65536
U = (0, F(1, 2), -F(1, 12), 0, F(1, 120))
L = (*U, 0, -F(1, 252))


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def up(x, d):
    return -(-x // d)


def polynomial(f):
    # Coefficients of (1+x)^(d+1) times d/dx of
    # log(1+x)-x/(1+x)-f(x)+f(x/(1+x)).
    d = len(f) - 1
    # The constant coefficient cancels. Return the coefficients of degrees 1 to 2d.
    return [comb(d - 1, j - 1) -
            sum(i * f[i] * (comb(d + 1, j - i + 1) - comb(d - i, j - i + 1))
                for i in range(1, min(j + 1, d) + 1))
            for j in range(1, 2 * d + 1)]


def correction(k):
    y = F(1, k)
    u = sum(c * y**i for i, c in enumerate(U))
    lo = u - y**6 / 252
    return Q * lo.numerator // lo.denominator, up(Q * u.numerator, u.denominator)


def log_unit(r, s):
    # For 1 <= r/s <= 2 sum the first 80 terms exactly.
    need(0 < s <= r <= 2 * s, 'log domain')
    z = F(r - s, r + s)
    t = 2 * sum(z**j / j for j in range(1, 160, 2))
    e = 2 * z**161 / (161 * (1 - z*z))
    need(e * Q < 1, 'log tail')
    return t.numerator * Q // t.denominator, up((t+e).numerator * Q, (t+e).denominator)


LOG2 = log_unit(2, 1)


def logarithm(r, s=1):
    need(r >= s > 0, 'logarithm input')
    k = (r // s).bit_length() - 1
    lo, hi = log_unit(r, s << k)
    return lo + k * LOG2[0], hi + k * LOG2[1]


def exponential(x, y):
    # Taylor at x/64.  The first omitted term has degree 56.
    need(0 <= x <= y <= 64 * Q and 2 * Q < factorial(56), 'exp range or tail')
    a = b = t = v = Q
    for j in range(1, 56):
        a = a * x // (64 * j * Q)
        b = up(b * y, 64 * j * Q)
        t += a
        v += b
    v += 1
    for _ in range(6):
        t, v = t*t // Q, up(v*v, Q)
    return t, v


def harmonic(k):
    u = sum(Q // j for j in range(1, k + 1))
    return u, u + k


def euler():
    need(all(v <= 0 for v in polynomial(U)) and all(v >= 0 for v in polynomial(L)),
         'correction derivative')
    a, b = harmonic(N)
    t, v = logarithm(N)
    x, y = correction(N)
    return a - v - y, b - t - x


def show(x, digits=8, upper=False):
    scale = 10**digits
    t = up(scale * x, Q) if upper else scale * x // Q
    return f'{t // scale}.{t % scale:0{digits}d}'


def positions(verbose=True):
    gl, gh = euler()
    if verbose:
        print('gamma lies in', show(gl, 33), show(gh, 33))
    factors = {}
    n = 1
    last = None
    for j, p in enumerate((2, *RATIOS), 1):
        need(p >= 2 and all(p % q for q in range(2, p)), 'composite factor')
        n *= p
        factors[p] = factors.get(p, 0) + 1
        sigma = 1
        for prime, count in factors.items():
            sigma *= sum(prime**e for e in range(count + 1))
        if n <= N:
            a, b = harmonic(n)
        else:
            x, y = logarithm(n)
            u, v = correction(n)
            a, b = x + gl + u, y + gh + v
        x, y = exponential(a, b)
        t, v = logarithm(a, Q)[0], logarithm(b, Q)[1]
        need(0 <= t <= v, 'sign of log H')
        lo, hi = a + x*t // Q - sigma*Q, b + up(y*v, Q) - sigma*Q
        value = lo // Q
        need(lo <= hi and value == hi // Q, ('ambiguous floor', j))
        need(value * Q <= lo and hi < (value + 1) * Q, ('floor', j))
        delta = '' if last is None else value - 2*last
        yield j, n, sigma, show(lo), show(hi, upper=True), value, delta
        last = value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='Compare all columns with this table.')
    parser.add_argument('--write', type=Path, help='Create a fresh CSV file.')
    args = parser.parse_args()
    rows = list(positions())
    need(len(rows) == 25 and [r[0] for r in rows[1:] if r[-1] < 0] == [25], 'first drop')
    need(rows[-2][5] < rows[-1][5] and rows[-1][-1] == -718636135679194643, 'deficit')
    output = io.StringIO()
    wr = csv.writer(output, lineterminator='\n')
    wr.writerow(('position', 'c', 'sigma', 'gap_lower', 'gap_upper', 'F', 'F_minus_twice_previous'))
    wr.writerows(rows)
    if args.write:
        with args.write.open('x', newline='', encoding='utf-8') as handle:
            handle.write(output.getvalue())
    if args.csv:
        need(args.csv.read_text(encoding='utf-8-sig') == output.getvalue(), 'CSV mismatch')
    print(output.getvalue(), end='')
    print('First decrease after position 24. All 23 earlier comparisons passed.')


if __name__ == '__main__':
    main()

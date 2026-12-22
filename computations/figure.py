"""Regenerate and validate the 119 vector points in the TeX source of Figure 1."""

import argparse
from math import log
from pathlib import Path

TARGET = Path(__file__).resolve().parents[1] / "paper/figures/support.tex"


def fig():
    def sig(n):
        return sum(d for d in range(1, n + 1) if n % d == 0)

    def x(s):
        return 28 + 390 * (s - 0.48) / 4.58

    def y(t):
        return 20 + 104 * (t - 0.015) / 1.16

    def point(n):
        return x(log(n)), y(log(sig(n) / n))

    def line(s):
        return log(28 / 12) + log(6 / 5) / log(5) * (s - log(12))

    def xy(a, b):
        return f"({a:.4f},{b:.4f})"

    a = [
        r"% Each mark uses (log k, log(sigma(k)/k)), 2 <= k <= 120.",
        r"% Regenerate from the repository root with python -I computations/figure.py.",
        r"\begingroup\small",
        r"\setlength{\unitlength}{1pt}",
        r"\definecolor{grid}{HTML}{D2DEE2}",
        r"\definecolor{axis}{HTML}{405B66}",
        r"\definecolor{dots}{HTML}{829CA7}",
        r"\definecolor{support}{HTML}{116464}",
        r"\definecolor{contact}{HTML}{9C411A}",
        r"\begin{picture}(438,132)",
        r"\color{grid}\linethickness{.4pt}",
    ]
    for t in [0.25, 0.50, 0.75, 1.0]:
        a.append(r"\put" + xy(28, y(t)) + r"{\line(1,0){390}}")
        a.append(
            r"\put"
            + xy(23, y(t))
            + r"{\makebox(0,0)[r]{\color{axis}"
            + f"{t:.2f}"
            + "}}"
        )
    a.extend(
        [
            r"\color{axis}\linethickness{.6pt}",
            r"\put(28,19){\line(1,0){391}}",
            r"\put(28,19){\line(0,1){108}}",
            r"\put(428,19){\makebox(0,0){\(s\)}}",
            r"\put(18,125){\makebox(0,0){\(y\)}}",
        ]
    )
    for t in range(1, 6):
        a.append(r"\put" + xy(x(t), 19) + r"{\line(0,-1){3}}")
        a.append(r"\put" + xy(x(t), 7) + r"{\makebox(0,0){" + str(t) + "}}")
    a.extend([r"\color{support}\linethickness{.45pt}"])
    for n in [12, 60]:
        xx, yy = point(n)
        a.append(
            r"\multiput"
            + xy(xx, 19)
            + "(0,4){"
            + str(int((yy - 18) / 4))
            + r"}{\line(0,1){2}}"
        )
    a.append(r"\color{dots}")
    a.append(r"\newcommand{\capoint}[2]{\put(#1,#2){\circle*{2.6}}}")
    a.append(r"% Coordinates in increasing order of k.")
    a.extend(
        "".join(r"\capoint{%.4f}{%.4f}" % point(n) for n in range(m, min(121, m + 3)))
        for m in range(2, 121, 3)
    )
    a.extend(
        [
            r"\color{support}\linethickness{1.15pt}",
            r"\Line" + xy(x(0.55), y(line(0.55))) + xy(x(5.02), y(line(5.02))),
            r"\color{contact}",
        ]
    )
    for n in [12, 60]:
        xx, yy = point(n)
        a.append(r"\put" + xy(xx, yy) + r"{\circle*{5.8}}")
        a.append(
            r"\put" + xy(xx - 1, yy + 11) + r"{\makebox(0,0){\(k=" + str(n) + r"\)}}"
        )
    a.append(r"\color{deep}")
    for n, dx, dy, di in [(2, 6, 6, "l"), (6, -6, -9, "r"), (120, 5, 10, "l")]:
        xx, yy = point(n)
        a.append(r"\put" + xy(xx, yy) + r"{\circle*{3.9}}")
        a.append(
            r"\put"
            + xy(xx + dx, yy + dy)
            + r"{\makebox(0,0)["
            + di
            + "]{"
            + str(n)
            + "}}"
        )
    a.extend([r"\end{picture}%", r"\endgroup"])
    return "\n".join(a)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        action="store_true",
        help="Update the TeX figure instead of checking it.",
    )
    args = parser.parse_args()
    expected = fig().rstrip() + "\n"
    if args.write:
        TARGET.write_text(expected, encoding="utf-8", newline="\n")
    if TARGET.read_text(encoding="utf-8") != expected:
        raise ValueError("Figure 1 differs from the computed coordinates")
    print("Figure 1 matches the 119 computed points and the line through 12 and 60.")


if __name__ == "__main__":
    main()

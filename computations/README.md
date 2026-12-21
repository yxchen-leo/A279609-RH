# Independent calculations

The checks use Python 3.10 or later and its standard library. Run `python -I scripts/check_computations.py` from the repository root. The [recorded output](../verification/computations.log) gives the counts, exceptional pair, margins and digest.

## Finite range

[finite.py](finite.py) compares the parsed Python program in [Appendix A](../paper/sections/appendix.tex) with [verify.py](../verification/verify.py), executes the program and compares all 6,663 prime multipliers with the data in [A279609.lean](../lean/A279609.lean). The first input is 2, so there are 6,664 inputs. The [driver](../scripts/check_computations.py) also regenerates [Extended.lean](../lean/Extended.lean) in a temporary directory and compares its contents. The extension supplies 857 further steps for a second proof of the forward implication.

## Historical comparison at 22 positions

[oeis.py](oeis.py) recovers the first 22 inputs by multiplying the primes in the Lean data. It computes the divisor sums exactly and bounds the harmonic numbers, logarithms and exponentials with rational arithmetic. It requires the lower and upper bounds of each difference to have the same floor.

[positions.csv](data/positions.csv) gives the position counted from 1, the CA integer, the divisor sum, outward-rounded decimal bounds on $D$, the integer $F$, and the formula value minus the displayed value. The [OEIS b-file](https://oeis.org/A279609/b279609.txt) labels the first term 2. Position 14 therefore has label 15. On 15 December 2026 and again on 21 December 2026, the displayed values at positions 14–22 were smaller than the floors. The script checks the SHA-256 digest of the historical table reconstructed from the differences.

To compare another download by position, save the file as `b279609.txt` in the repository root and run

```sh
python -I computations/oeis.py --b-file b279609.txt
```

This optional comparison prints the differences without changing the dated record. The theorem uses the formula and the ordered CA inputs throughout.

## Twenty-five floors and the first scaled decrease

Run `python -I computations/scaled.py` to display the full table. The optional `--write calculated.csv` writes a new file. Use `--csv calculated.csv` to compare every column. In the last column the entry at position $j\ge 2$ is $a_j-2a_{j-1}$. Its first negative value is $-718636135679194643$ at position 25. The unscaled value has increased.

This program starts from the 24 prime multipliers in [Theorem 7.1](../paper/sections/07-intervals.tex). The [Lean proof](../lean/Scaled.lean) proves the order of the inputs and the floor values. The program independently uses rational arithmetic at the given inputs. It checks the two derivative identities for the harmonic remainder, encloses Euler's constant at 65,536 and evaluates logarithms and exponentials with explicit error bounds.

## Checking the printed values in Lean

After building the main Lean project, run `python -I scripts/check_positions.py`. It uses a temporary directory and leaves all original project files unchanged.

1. [Indexed.lean](../lean/Indexed.lean) defines the CA inputs from finite sums and an increasing enumeration. Index 0 is position 1.
2. [HarmonicAudit.lean](../lean/HarmonicAudit.lean), [LogExpAudit.lean](../lean/LogExpAudit.lean) and [FloorsAudit.lean](../lean/FloorsAudit.lean) prove the analytical and integer bounds needed for the floors.
3. [TableAudit.lean](../lean/TableAudit.lean) proves the values for positions 7–22. [OEISAudit.lean](../lean/OEISAudit.lean) uses the original proof for the first six and identifies the 22 inputs in order. The formula proof uses no displayed OEIS values.
4. [Scaled.lean](../lean/Scaled.lean) supplies positions 23–25, the first scaled decrease and the preceding comparisons.
5. The script checks the digest reconstructed from the CSV, compares every entry with the 25-row calculation and reads the printed table from the TeX source. In one temporary module Lean checks that the supplied inputs and floors match the proved lists and that the displayed values in the dated 22-row file are smaller exactly at positions 14–22. The [log](../verification/positions.log) records the axiom checks and replay.

The link between the dated file digest and the external website is an observation. Lean checks the statements about the supplied integers.

## Figure 1

[figure.py](figure.py) recomputes the 119 plotted points and the line through the points for 12 and 60. It compares the TeX drawing to [support.tex](../paper/figures/support.tex). Use `python -I computations/figure.py --write` only when regenerating the drawing.

The Lean proofs establish the finite lemma independently of Python. Python execution, file digests, the external table and figure generation are separate reproducibility checks.

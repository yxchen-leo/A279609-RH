# Independent calculations

The checks use Python 3.10 or later and its standard library. Run `python -I scripts/check_computations.py` from the repository root. The [recorded output](../verification/computations.log) gives the counts, exceptional pair, margins and digest.

## Finite range

[finite.py](finite.py) compares the parsed Python program in [Appendix A](../paper/sections/appendix.tex) with [verify.py](../verification/verify.py), executes the program and compares all 6,663 prime multipliers with the data in [A279609.lean](../lean/A279609.lean). The first input is 2, so there are 6,664 inputs. The [driver](../scripts/check_computations.py) also regenerates [Extended.lean](../lean/Extended.lean) in a temporary directory and compares its contents. The extension supplies 857 further steps for a second proof of the forward implication.

## First 22 values

[oeis.py](oeis.py) recovers the first 22 inputs by multiplying the primes in the Lean data. It computes the divisor sums exactly and bounds the harmonic numbers, logarithms and exponentials with rational arithmetic. It requires the lower and upper bounds of each difference to have the same floor.

[positions.csv](data/positions.csv) gives the position counted from 1, the CA integer, the divisor sum, outward-rounded decimal bounds on $D$, the integer $F$, and the formula value minus the displayed value. The [OEIS b-file](https://oeis.org/A279609/b279609.txt) labels the first term 2. Position 14 therefore has label 15. On 15 December 2026, the displayed values at positions 14–22 were smaller than the floors. The script checks the SHA-256 digest of the historical table reconstructed from the differences.

To compare another download by position, save the file as `b279609.txt` in the repository root and run

```sh
python -I computations/oeis.py --b-file b279609.txt
```

This optional comparison prints the differences without changing the dated record. The theorem uses the formula and the ordered CA inputs throughout.

## Separate Lean calculation

After building the main Lean project, run `python -I scripts/check_positions.py`. It uses a temporary directory and leaves all original project files unchanged.

1. [Indexed.lean](lean/Indexed.lean) defines the CA inputs from finite sums and an increasing enumeration. Index 0 is position 1.
2. [HarmonicAudit.lean](lean/HarmonicAudit.lean), [LogExpAudit.lean](lean/LogExpAudit.lean) and [FloorsAudit.lean](lean/FloorsAudit.lean) prove the analytical and integer bounds needed for the floors.
3. [TableAudit.lean](lean/TableAudit.lean) proves the values for positions 7–22. [OEISAudit.lean](lean/OEISAudit.lean) uses the original proof for the first six and identifies the 22 inputs in order. The formula proof uses no displayed OEIS values.
4. The script reads the CSV, reconstructs the dated comparison list and checks its digest. It then generates a seventh Lean module. Lean checks that the CSV's inputs and floors match the proved lists and that the displayed values are strictly smaller exactly at positions 14–22. The [log](../verification/positions.log) records the axiom checks and replay.

The link between the dated file digest and the external website is an observation. Lean checks the statements about the supplied integers.

## Figure 1

[figure.py](figure.py) recomputes the 119 plotted points and the line through the points for 12 and 60. It compares the TeX drawing to [support.tex](../paper/figures/support.tex). Use `python -I computations/figure.py --write` only when regenerating the drawing.

The Lean proofs establish the finite lemma independently of Python. Python execution, file digests, the external table and figure generation are separate reproducibility checks.

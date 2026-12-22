# Independent calculations

The checks use Python 3.10 or later and its standard library. Run `python -I scripts/check_computations.py` from the repository root. The [recorded output](../verification/computations.log) gives the counts, exceptional pair, margins and digest.

## Finite range

[finite.py](finite.py) compares the parsed Python program in [Appendix A](../paper/sections/appendix.tex) with [verify.py](../verification/verify.py), executes the program and compares all 6,663 prime multipliers with the data in [A279609.lean](../lean/A279609.lean). The first input is 2, so there are 6,664 inputs. The [driver](../scripts/check_computations.py) also regenerates [Extended.lean](../lean/Extended.lean) in a temporary directory and compares its contents. The extension supplies 857 further steps for a second proof of the forward implication.

After the Lean build, run `python -I scripts/check_queue.py`. This executes the [Lean pairing heap](../lean/QueueRun.lean) and the [Python binary heap](../verification/verify.py) from 1, compares all 6,664 choices, and checks the minimum separation, product and divisor sum. See the [proof of correctness](../docs/priority-queue.md) and [results](../verification/queue.log).

## Direct sorting without a heap

Run `python -I computations/order.py` to reconstruct the order by a different method. [The script](order.py) finds primes by trial division and forms the sequence of rates for each prime down to its first rate below the cutoff. It sorts all 6,664 accepted layers and requires strict separation of consecutive intervals before comparing any recorded data.

At scale $2^{192}$ it evaluates the powers in the logarithm series as exact rational numbers. Each retained term contributes at most one unit of rounding error. With $0\le z\le 1/3$, the remaining series beginning at odd exponent $j$ is bounded by $(9/8)\,2z^j/j$. The script stops when this bound costs at most one more unit.

A second pass checks that the Appendix A intervals contain the finer bounds for all 6,664 selected layers, the 6,542 terminal layers and the cutoff. It then scans all rivals after removing each winner. This recovers the exact minimum gap at the appendix scale $2^{96}$ without using either heap. These calculations are part of the quick check. They are separate from the Lean proof.

## Historical comparison at 22 positions

[oeis.py](oeis.py) recovers the first 22 inputs by multiplying the primes in the Lean data. It computes the divisor sums exactly and bounds the harmonic numbers, logarithms and exponentials with rational arithmetic. It requires the lower and upper bounds of each difference to have the same floor.

[positions.csv](data/positions.csv) gives the position counted from 1, the CA integer, the divisor sum, outward-rounded decimal bounds on $D$, the integer $F$, and the formula value minus the displayed value. The [OEIS b-file](https://oeis.org/A279609/b279609.txt) labels the first term 2. Position 14 therefore has label 15. On 15 December 2026 and again on 21 December 2026, the displayed values at positions 14–22 were smaller than the floors. The script checks the SHA-256 digest of the historical table reconstructed from the differences.

The original observations were made on 15 and 21 December 2026 UTC. [OEIS A279609, revision 14](https://github.com/oeis/oeisdata/blob/5d3c6f683f5e0f2876df39773b7e49710c4f5f80/seq/A279/A279609.seq) fixes the 22 values and offset. It does not date the downloads. See [attribution](../NOTICE.md). Use the raw bytes of the versioned file, without line-ending conversion, for the optional check below.

| Source | SHA-256 |
| --- | --- |
| Reconstructed 288-byte b-file, labels 2–23 | `54d402fa9d632b7d03544a74259719e5495ea05dd1d96858a0d37788e5924541` |
| Original A279609.seq at commit `5d3c6f68` | `0a5f76c4f4602b5900b4e0a6312eec3f540bdcdaea2aaa4eec987ec7d6fc5958` |

Run `python -I scripts/check_snapshot.py` for the offline test. The command reconstructs the old b-file from the CSV, compares the literals in [HistoricalRows.lean](../lean/HistoricalRows.lean) and checks all nine nonzero differences printed in [Section 8](../paper/sections/08-formalization.tex). For any archived originals, add `--b-file path/to/b279609.txt` (repeatable) or `--seq path/to/A279609.seq`. These options require exact agreement with the dated record.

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
5. [HistoricalRows.lean](../lean/HistoricalRows.lean) proves all 22 signed differences and the full equality and strict inequality cases for the fixed integers. The first 13 differences vanish. The remaining nine, in order, are 7, 45, 6760, 14283, 438193, 4204347, 8624429, 379280156 and 3409908346.
6. The script checks the digest reconstructed from the CSV, compares every entry with the 25-row calculation and reads the printed table from the TeX source. Seven additional checks in one temporary Lean module prove that the supplied inputs and floors match the proved lists and that the displayed values in the dated 22-row file are smaller exactly at positions 14–22. The [log](../verification/positions.log) records the axiom checks and replay.

The link between the dated file digest and the external website is an observation. Lean checks the statements about the supplied integers.

## Figure 1

[figure.py](figure.py) recomputes the 119 plotted points and the line through the points for 12 and 60. It compares the TeX drawing to [support.tex](../paper/figures/support.tex). Use `python -I computations/figure.py --write` only when regenerating the drawing.

[FigureSupport.lean](../lean/FigureSupport.lean) proves that only 12 and 60 reach the supporting line among all integers at least 2. The calculation of the 119 plotted coordinates, rendering, file provenance, Python execution and hashes are separate reproducibility checks.

# Manuscript sources

Edit [main.tex](main.tex), [macros.tex](macros.tex) and the files in [sections](sections/) on `main`. The [published PDF](../output/A279609.pdf) and [source archive](../output/A279609-source.zip) are generated from this tree.

- The numbered sections follow the [proof outline](../docs/proof-outline.md). [Appendix A](sections/appendix.tex) prints the [standalone Python program](../verification/verify.py) in three consecutive blocks.
- [Figure 1](figures/support.tex) uses TeX drawing commands. [The figure script](../computations/figure.py) checks the coordinates. The old [support.pdf](support.pdf) remains available for earlier manuscripts.
- [references.tex](references.tex) contains the typeset bibliography. [references.bib](references.bib) supplies the same keys for reuse. No BibTeX pass is needed to compile the paper. To cite the paper itself use [citation.bib](../citation.bib).

The 11-point `amsart` layout uses US Letter paper. The running heads, page numbers and figure count toward the minimum one-inch margin. Results and equations are numbered by section. The [theorem map](../docs/theorem-map.md) includes the preceding numbers for reference. See [NOTICE](../NOTICE.md) for manuscript and software rights.

The 24 December 2026 manuscript has 17 pages. [Section 6](sections/06-finite.tex) proves correctness of the [priority queue](../docs/priority-queue.md) in Proposition 6.2. [Section 7](sections/07-intervals.tex) contains the full table for the scaled question. [Section 8](sections/08-formalization.tex) reports all nine discrepancies with the fixed historical data, describes the Lean verification of the queue and distinguishes the thirteen current targets from the earlier Palomar comparison. [Hexagon v7](https://hexagonmath.org/2612.01228v7) carries the 22 December text. The repository revision clarifies the quantifiers and which files the thirteen targets use.

## Build and check

From the repository root, with Python 3.10 or later, pdfLaTeX and Poppler, run

```sh
python -I scripts/verify_all.py --paper-only --engine pdflatex --measure
```

The check compiles the modular and expanded sources in separate temporary directories. It tests the references, page counts and margins. With Tectonic, use `--engine tectonic`. This revision uses the archive built with Tectonic. The modular and expanded builds agree on all 17 pages when rendered at 144 dpi. Without Poppler, omit `--measure`. To keep a trial PDF, use `python -I scripts/build_paper.py --output trial.pdf`.

## Distribution

[package_arxiv.py](../scripts/package_arxiv.py) expands the local TeX inputs into one `main.tex` in the root of the ZIP. It includes the drawing, bibliography and appendix. Run `python -I scripts/package_arxiv.py --check` to compare the existing archive with the source. The script only handles local files.

For a release, generate the ZIP first, then compile that archive with `python -I scripts/build_paper.py --archive --publish --engine pdflatex`. The `--publish` option refreshes local outputs and [SHA256SUMS](SHA256SUMS). It writes the same PDF bytes to [the current path](../output/A279609.pdf) and [the historical path](A279609.pdf) so existing citations still open. Follow the [release checks](../docs/reproducibility.md) before submitting a revision.

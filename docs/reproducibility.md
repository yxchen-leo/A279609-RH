# Reproducing the results

To reproduce this working revision (v1.1.2), run the commands below from the repository root. On systems where Python 3 is installed as `python3`, replace `python` with `python3`. The [archived Lean 4.33.1 project](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873) has its own instructions and dependencies.

## Quick check

Use Python 3.10 or newer with the standard library. In a checkout, the source scan also uses Git. Run

```sh
python -I scripts/verify_all.py --quick
```

This checks the release hashes, local documentation links, manuscript references, theorem index, recorded checks and expanded source archive. It also reruns the [integer and rational calculations](../computations/). It reads the stored Lean logs without invoking Lean.

The source checks added after v1.1.1 cover tracked Lean files across the repository, including standalone drivers in `scripts/`. In a source archive the checker walks the directory tree. It skips `.git` and `.lake`. Files named `lakefile.lean` are exempt from the module header check but still have a line limit.

Run `python -I scripts/check_sources.py` to check headers and size limits, or `python -I scripts/test_sources.py` for the regression cases. Full Lean verification also asks the pinned compiler to parse the headers with `--deps-json` and runs the queue driver. These checks run locally.

## Full check

Install [Elan](https://github.com/leanprover/elan) and either pdfLaTeX with the [required packages](../paper/macros.tex) or [Tectonic](https://tectonic-typesetting.github.io/). Install Poppler's `pdfinfo` and `pdftoppm` for margin measurements. The initial Lake build needs network access to fetch the pinned dependencies. Optionally run `lake exe cache get` inside `lean` before returning to the repository root. Use separate Lake build directories for Lean 4.35.0 and the archived Lean 4.33.1 project.

```sh
python -I scripts/verify_all.py --measure
```

This adds two clean paper builds, three PDF inspections, a Lake build, group replay, axiom inspection and a local comparison of the thirteen targets with independent statements. Seven additional proofs relate the 25 printed floors and the 22-row comparison to the Lean data. The generated module is replayed separately. Finally, both executable queues run and their selections, minimum separation, product and divisor sum are checked. A [dependency check](../scripts/CheckDependencies.lean) then follows compiled references to the trace and the historical lists. Omit `--measure` if Poppler is unavailable. Use `--engine pdflatex` or `--engine tectonic` to choose a compiler. The build and kernel replay can take considerable time. Each step stops on failure. A successful run ends with `Selected checks passed.`

| Selected task | Command from the repository root |
| --- | --- |
| Check release files and records | `python -I scripts/check_repository.py` |
| Recompute the tables, appendix and figure | `python -I scripts/check_computations.py` |
| Sort the layers independently and scan all rivals | `python -I computations/order.py` |
| Reconstruct the 22 historical rows offline | `python -I scripts/check_snapshot.py` |
| Compile both forms of the manuscript and inspect PDFs | `python -I scripts/verify_all.py --paper-only --measure` |
| Check the source ZIP against the modular source | `python -I scripts/package_arxiv.py --check` |
| Run all Lean checks | `python -I scripts/verify_all.py --lean-only` |
| Build with Lake and replay the proof | `python -I scripts/check_lean.py` |
| Inspect the compiled axiom dependencies | `python -I scripts/check_axioms.py` |
| Compare the 13 independent statements with the Lean proofs | `python -I scripts/check_comparator.py` |
| Check the first 25 inputs and floors, the printed table and the 22-row CSV | `python -I scripts/check_positions.py` |
| Compare the Lean and Appendix A queues and inspect dependencies | `python -I scripts/check_queue.py` |

The last four commands require the completed build. Use `--direct` only when the matching compiler is on `PATH` and `LEAN_PATH` already points to objects built from the same sources and locked dependencies. This option skips the Lake build. The normal command resolves the environment through Lake.

## What to compare

- The [theorem map](theorem-map.md) identifies the fourteen numbered results, seventeen equations and 176 selected declarations. The [machine-readable index](statement-index.yaml) lists the source lines. The [registry metadata](../formalization.yaml) describes the project, scope and thirteen targets.
- [Proposition 6.2](priority-queue.md) gives the fuel requirement and the exact order. [The recorded comparison](../verification/queue.log) covers all 6,664 choices, including 2. Its digest covers the remaining 6,663 two-byte multipliers.
- The [dated comparison](../computations/README.md) gives an immutable source, both digests and optional checks against original bytes. The proof of the 22 signed differences applies to explicit integers.
- Read the [Lean instructions](../lean/README.md) for the specification, proof and replay. Check the [recorded results](../verification/) for expected counts and axiom sets.
- The [expanded source](../output/A279609-source.zip) must contain exactly one `main.tex` equal to the expanded modular source. Different TeX versions can produce different PDF bytes. Compare the content and layout of local builds separately from the hashes of the distributed files.
- The local type comparison imports `Solution` and asks Lean to apply each of its thirteen proofs to the independently restated type in a fresh namespace. The [Palomar registry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) reports the external comparison for its own registered version. For a Lean-only comparison, remove the import of `HistoricalRows` in `lean/Solution.lean`, the associated Lake root and that file alone from the Lean sources. This leaves the independent specification, all thirteen proofs and the queue implementation intact. Use the full tree here for the record checks below.

## Temporary build files on Windows

The data check compiles a generated Lean module in a temporary directory. If Windows reports `failed to write 'ComparePositions.olean': 22 Invalid argument`, check that Lean can create object files in that directory. In a fresh PowerShell session you can choose a writable directory for this run. From the repository root, use

```powershell
$env:TMPDIR = (New-Item -ItemType Directory -Force -Path .\lean\.lake\audit-tmp).FullName
python -I scripts/verify_all.py --lean-only
```

For a completed main build, `python -I scripts/check_positions.py` reruns the data comparison alone. The environment setting lasts for the current shell session.

## Preparing a release

1. Review source changes and update [HISTORY.md](../HISTORY.md). Maintain the paper on `main` only. Preserve existing direct links to the appendix and PDF.
2. For manuscript changes, run `python -I scripts/package_arxiv.py` and `python -I scripts/build_paper.py --engine pdflatex --archive --publish`. For the PDF of this revision we used `--engine tectonic` with `SOURCE_DATE_EPOCH=1798070400` (24 December 2026, 00:00 UTC). See the [paper guide](../paper/README.md). Recheck both builds and inspect every page.
3. For changed proofs, review the target, update [Lean checksums](../lean/SHA256SUMS) and the declaration index and registry metadata, then rerun the Lean checks. Refresh each affected record from actual command output, excluding local account information.
4. After reviewing the changes, run `python -I scripts/check_repository.py --write` to update the inventory. Inspect the diff and rerun the full check. Writing hashes records the reviewed bytes. It does not prove a theorem.

[The repository workflow](../.github/workflows/verification.yml) runs the quick check. Separate [paper](../.github/workflows/paper.yml) and [Lean](../.github/workflows/lean.yml) workflows check their respective inputs. These scripts can all be run without a submission account.

The Riemann hypothesis and the Lagarias difference on colossally abundant numbers
Chen Yanxi, December 2026

Scope
The original labels (1 to 10) in this manual refer to Hexagon v5.
See ../docs/theorem-map.md for the current 14 numbered results and
17 equations. In particular, the former Theorem 1 is Theorem 1.1.
The current paper and proofs are in repository revision v1.1.2. The
22 December manuscript remains archived with GitHub release v1.1.1.
https://github.com/yxchen-leo/A279609-RH/tree/v1.1.1/paper
A279609Paper.main in Paper.lean follows the order of the manuscript. The
file prints the types and axiom dependencies of 83 declarations, including
the earlier results, the numbered formulas and supporting estimates.
Theorem A279609Equivalence.main in Equivalence.lean proves the three
equivalences of Theorem 1 by reference to Mathlib's RiemannHypothesis.
The predicate OMA.S_oeis_a279609.Monotonicity is the exact Lean formulation
of the original question. No theorem asserting RH is used. For a statement
of the converse alone, see A279609Converse.rh_of_monotonicity in Reverse.lean.
The quantitative results are A279609Converse.proposition5 in Oscillation.lean
and A279609Growth.equation12 in Growth.lean. The first assumes failure of
RH. The second assumes the weak Robin inequality (4), named H3 in Lean.
A279609Robin.equation4 proves this implication under RH for all n > 5040.
The equivalences leave the truth of RH open.

Additions in v1.1.1
QueueRun.lean implements the priority queue of Proposition 6.2.
A279609Queue.enumerate_sound holds for every successful run from 1.
A279609Queue.execution gives the exact outcome for every fuel limit.
A279609Queue.correctness includes every heap update, the divisor sum
at each prefix, all 6664 ranks, the minimum gap and the final cutoff.
See ../docs/priority-queue.md for the proof and comparison with Python.
HistoricalRows.lean proves all signed differences for 22 explicit values.
FigureSupport.lean identifies both contacts for all integers at least 2.
The 176 declaration reports cover these proofs and the thirteen targets.

Additions in v1.1.0
Indexed.lean identifies the sequence with its all-pairs statement.
OEISAudit.lean and Scaled.lean give all 25 floors of Theorem 7.1.
Scaled.lean proves that the sequence divided by powers of two first
decreases at Lean index 23, i.e. between positions 24 and 25. The
unscaled sequence increases at this pair. The file also contains the
proofs of Corollaries 1.2 and 3.3. They identify nonnegativity and the
non-strict H3 condition as two further criteria for RH.
Solution.lean provides thirteen separate targets. The only placeholders
are in the independent Challenge.lean, outside the proof graph.

Reproduction
Use Lean 4.35.0, Git and Lake. The archive contains the source proofs and
a manifest for the pinned dependencies, with no binary Lean artifacts.
With the project as the working directory run the following commands.

  lake exe cache get
  lake build +Challenge:olean +Solution:olean
  lake env lean Solution.lean
  lake env lean Paper.lean

For the historical 29-module subset only, one may also run

  lake env lean -j1 --run Replay.lean A279609 ReverseCore ReverseBound ReverseEndpoints Reverse Oscillation Extended Growth ForwardCore Equivalence PaperLemmas Enumeration Numbers Finite Startup Intervals Layers Cutoff RobinRows RobinProof LagariasFinite Analytic SupportPath Background PrimeCount Rounding Details NumericalTable Paper

The first command is optional and obtains the Mathlib cache. Building the
dependencies from scratch may take considerable time. The compilation
reported here used local checkouts of the pinned sources. The adapted
LeanChecker replayFromImports routine in Replay.lean takes
explicit module names in place of the default filesystem discovery.
It replays the declarations in each of the 29 selected modules with
its imported environment. This is Lean kernel replay and does not constitute
an independent implementation of the kernel. The dependency audit of each
final theorem includes its transitive dependencies. See Verification.txt
for the Lean 4.35.0 build and axiom reports and SHA256SUMS for file digests. Replay can also
be run in batches with the corresponding subsets of module names.
For the full 205-module replay, run python -I scripts/verify_all.py
--lean-only as a single command from the repository root.
NumericalTable.lean and QueueOrder.lean use kernel reduction and may
take several minutes each. Run one compiler at a time on memory-limited systems.

Manuscript guide
  1    A279609Paper.main and A279609Equivalence.main
  2-4  A279609PaperReview.lemma2, lemma3, lemma3_integer and lemma4
  5    Oscillation.lean and A279609Analytic.transfer_oscillation
  6    CA279609.large_prime_power in A279609.lean
  7-8  PaperLemmas.lean, declarations corollary7 and lemma8
  9    A279609Growth.equation12 and A279609Growth.growth_of_endpoints
  10   A279609Finite.lemma10, initial_pairs and unique_drop

For the exact namespaces and statements, see the checks in Paper.lean.
Equations (1)-(3) use floor_realGap, ca_iff and lemma2 respectively.
RobinProof.lean verifies (4) and (5). The initial range of (4) uses
Startup.lean, the middle range uses RobinRows.lean and lemma3_integer,
and the tail uses the large-height theorem. The proof of (5) starts from
the independent proof in Oscillation.lean. Analytic.lean proves the
mathematical transfer from (5) to Proposition 5 at the same exponent
and proves eventual monotonicity directly from the large-height bound.
Background.lean and LagariasFinite.lean include the Lagarias criterion.

Intervals.lean verifies (6) and (16). Layers.lean covers (7), (8), the
selection rule and the slope in Figure 1. PaperLemmas.lean gives (9) and
(11), and Details.lean treats (10) and supporting calculus. The strict
growth in (12) applies to consecutive CA numbers. For (13)-(15), see
Numbers.lean, Finite.lean, A279609Certificate.rate_formula, Cutoff.lean
and SupportPath.lean. Enumeration.lean proves exhaustion by induction
on the list of prime multipliers. Rounding.lean checks the interval rules
and comparison tests. A279609Certificate.normalized_formula gives (17).

PrimeCount.lean checks the number of primes through 65536.
NumericalTable.lean uses the certified list and its exponents to check
the two margins in 14 blocks after the first three products. It bounds
the rate gaps between successive, distinct choices and the distance to
the cutoff, and verifies that the final step attains both minima.
It also checks the integer log endpoints. The proof of Lemma 10 uses
separate strict inequalities and does not depend on this calculation.
The Python appendix, its heap, file comparisons and SHA-256 are separate
reproducibility tools. The Lean theorems do not model the Python runtime.

Proof outline
A279609.lean contains the original definitions, H1, H2, H4, and the
conditional implication from Robin's inequality. The extended prefix
begins at 12 and verifies 7,518 transitions, giving 7,520 transitions
in total from 2. The additional 857 transitions reach log-height at
least 74,500, where the analytic implication of RH in Robin1984 applies.
Extended.lean is self-contained apart from imports. The optional Python
program make_extended.py regenerates its witnesses. Its floating-point
estimates do not enter the proof. The Lean kernel checks the witnesses.
ForwardCore.lean uses the strict order of the rates to rule out a gap
between the finite and analytic ranges. It uses growth_of_endpoints
from Growth.lean and takes integer parts. That lemma needs Robin's bound
only at the two consecutive maximizers. For log m >= 100 and log n >= 65536
it retains the strict gain exp(gamma) * (n-m) / (100 * log n) in D.

ReverseCore.lean and ReverseBound.lean reduce the converse to a shifted
logarithmic upper bound. ReverseEndpoints.lean supplies the analytic
endpoint estimates. Reverse.lean rules out failure of RH by means of
the Nicolas-Landau oscillation on least common multiples.

Oscillation.lean uses the same oscillation at exponent a to prove
Proposition 5. For a < t < beta < 1/2, concavity of log(s + s^(1-t))
transfers a putative upper bound from CA numbers to all large integers.
The resulting excess is too small on the lcm sequence. This yields an
infinite set of CA numbers satisfying the strict inequality with b = 1.
Chen Yanxi has checked and understood part of the manuscript.
The remaining parts have not undergone human mathematical verification.

Sources and credit
Chen Yanxi releases the original Lean code under Apache-2.0.
The statement is by rantech-za and the original reduction and three
component proofs are credited in A279609.lean.
https://github.com/lefttosolve2/open-math-agents/pull/124977
https://github.com/lefttosolve2/open-math-agents/pull/227278
This version ports the required parts of Jonas Whidden's Robin1984.
See PORTING.md for the original revisions and changes.
https://github.com/kimihiro64/Robin1984/tree/5ce18bf3487c68d9353276ef5811057f60d17808
Reverse.lean adapts the proof in Robin1984/Lagarias/Reverse.lean for an
arbitrary constant and an eventual upper bound. The original is licensed
under Apache 2.0. Replay.lean adapts Lean 4.33.1's LeanChecker.lean by
Kim Morrison and Sebastian Ullrich, under Apache 2.0. The Apache license
is included. Consult the paper for the mathematical sources and AI
disclosure. Chen Yanxi reserves all rights to the 22 and 24 December manuscripts.
Earlier
CC BY 4.0 grants remain in force for the material from those editions.
See ../NOTICE.md for the scope of each license. Third-party software
retains its own licenses.

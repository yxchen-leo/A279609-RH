The Riemann hypothesis and the Lagarias difference on colossally abundant numbers
Chen Yanxi, December 2026

Scope
Theorem A279609Equivalence.main in Equivalence.lean proves the three
equivalences of Theorem 1 by reference to Mathlib's RiemannHypothesis.
The predicate OMA.S_oeis_a279609.Monotonicity is the exact Lean formulation
of the original question. No theorem asserting RH is used. For a statement
of the converse alone, see A279609Converse.rh_of_monotonicity in Reverse.lean.
The quantitative results are A279609Converse.proposition5 in Oscillation.lean
and A279609Growth.equation12 in Growth.lean. The first assumes failure of
RH. The second assumes the weak Robin inequality (4), named H3 in Lean.

Reproduction
Use Lean 4.33.1, Git and Lake. The archive contains the source proofs and
a manifest for the pinned dependencies, with no binary Lean artifacts.
With the project as the working directory run the following commands.

  lake exe cache get
  lake build +Equivalence:olean
  lake env lean Equivalence.lean
  lake env lean -j1 --run Replay.lean A279609 ReverseCore ReverseBound ReverseEndpoints Reverse Oscillation Extended Growth ForwardCore Equivalence

The first command is optional and obtains the Mathlib cache. Building the
dependencies from scratch may take considerable time. The compilation
reported here used local checkouts of the pinned sources. The standard
Lean 4.33.1 LeanChecker replayFromImports routine in Replay.lean takes
explicit module names in place of the default filesystem discovery.
It replays the declarations in each of the ten project modules with
its imported environment. This is Lean kernel replay and does not constitute
an independent implementation of the kernel. The dependency audit of each
final theorem includes its transitive dependencies. See Verification.txt
for logs and SHA256SUMS for the archive member digests.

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
The English preprint has not yet been verified by a human.

Sources and credit
The statement is by rantech-za and the original reduction and three
component proofs are credited in A279609.lean.
https://github.com/lefttosolve2/open-math-agents/pull/124977
https://github.com/lefttosolve2/open-math-agents/pull/227278
The proof uses Jonas Whidden's Robin1984 at the following revision.
https://github.com/kimihiro64/Robin1984/tree/5ce18bf3487c68d9353276ef5811057f60d17808
Reverse.lean adapts the proof in Robin1984/Lagarias/Reverse.lean for an
arbitrary constant and an eventual upper bound. The original is licensed
under Apache 2.0. Replay.lean adapts Lean 4.33.1's LeanChecker.lean by
Kim Morrison and Sebastian Ullrich, under Apache 2.0. The Apache license
is included. Consult the paper for the mathematical sources and AI
disclosure. The manuscript's CC BY 4.0 license does not supersede the
licenses of third-party software.

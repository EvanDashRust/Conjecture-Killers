# Computable exceptional-site tests at maximum circumference

Assume the [least-order singleton and bounded-gap hypotheses](bounded_gap_singleton.md), with common integer R fixed throughout the derivation. An **exceptional set** H in one opening is a set after whose deletion that opening has logical degree at most a fixed \(\Delta\ge3\). The deletion need not preserve connectivity. Write h for its cardinality, n for the opening's logical order and M for the largest logical circumference over the derivation. There is no degree hypothesis elsewhere.

Use the effective constants \(A,k\) from [finite folds](finite_apex_folds.md#determine-the-constants-once). Define
\[
             B=181+\lceil\log_2 k\rceil+11\lceil\log_2 R\rceil,
               \qquad C=4A(B+109).
\]
These depend only on the two fixed data. Then at **every** opening, for every exceptional set,
\[
                n\le A\{3+h+2h(B+108\log_2 M)\}
                  \le C(1+h(1+\log_2 M)).                        \tag{1}
\]
In particular any fixed exception budget suffices at **maximum circumference**. A separate assumption on degrees at maximum order, or on the relative sizes of those two atoms, is unnecessary.

Indeed take z at most two for the incoming ends and apply (1) and (2) of [finite folds](finite_apex_folds.md). In the power count use the numerical common true maximum in [the directed-band theorem](directed_bands.md#explicit-polynomial-control-in-the-bounded-gap-branch). Then
\[
             \lceil\log_2(2kp_*)\rceil\le B+108\log_2 M .
\]
This gives (1), without an unknown detour coefficient in C. It strengthens [the previous scale application](exceptional_degree_cutoff.md). The dependence on a fixed R is still present in A and k through the one-apex search.

## Finite disjunctions

On an atom of maximum circumference \(n\ge M\), so any of the following separate conditions gives an effective M bound.

* If \(h\le h_0\) with \(h_0\) fixed, then \(M\le16C^2(1+h_0)^2\) by \(1+\log_2 M\le4\sqrt M\).
* If \(2Ch(1+\log_2 n)\le n\), then \(M\le n\le2C\). This is a growing exception budget, with an effective coefficient.
* For any fixed rational \(0<\epsilon\le1\), a condition \(h\le n^{1-\epsilon}\) gives a computable bound as well. For \(n\ge1\),
  \(1+\log_2 n\le (1+4/\epsilon)n^{\epsilon/2}\)
  by \(\log x\le x\) in natural units and \(\log 2>1/2\). Thus \(n\le[C(2+4/\epsilon)]^{2/\epsilon}\).

The last two claims apply also to any opening with order at least M. For a comparison circumference at least a fixed fraction of M, replace \(\log_2 M\) by \(\log_2 n\) plus the logarithm of the reciprocal fraction and increase C accordingly.

Use the resulting cap on M in [the general physical bound](bounded_gap_cutoff.md#input-and-output), with its separate logical-order estimate from circumference. Enumeration must exclude **all** smaller failures when recognizing a least failure. A sparse-exception test depending on the actual unknown M is not an unconditional upper bound. There is still no evaluated successful regional cutoff or low-order verification.

## Checks

The [independent proof audit](band_review.md) verifies the orientation argument, seam comparison, degree deficits and numerical powers. Run `python -B check_directed_bands.py` against [the receipt](check_directed_bands.txt). The [scope note](directed_bands_scope.md) separates the finite path checks, the negative control with a proper cut and the synthetic cost calculations from the mathematical inputs. No new Lean code was used.

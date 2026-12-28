# Pair-only closure with arbitrary multiplicities

Continue [automatic closure](automatic_closure.md) with exactly the same definition of a body, the partial certificate at \(J,\delta,B\), ordinary labels satisfying (1) there, and the same numerical or physical tests and support obligations. Put
\[
                        P=\lceil352B+J-1\rceil.
\]
There are two additional kinds of labels.

* A **residual** label certifies a finite nonempty charged subset U described by an automatic formula as in that note. It may carry parameters of unbounded size. For every two supported choices, even equal ones, require \(E(U+V)\ge P\).
* An **interval** label certifies \([a,2a+P]\subseteq X\) for an arbitrary integer \(a\ge2\). A body whose charged menu has excess at least P can take this label, even if its true maximum is arbitrarily large compared to a.

No cross test with an interval label and no triple test are needed. None of these two kinds has an upper-price requirement.

## Order

Assign weight one to a residual letter, two to an interval letter, and zero to an ordinary letter. Use the sum of the weights in each slot in place of \(q_e\) in [pair closure](pair_closure.md), with the same parity sign. On a balanced circuit pair the residual letters arbitrarily. Each pair and each interval letter contributes at least P to excess. Thus the bound \(176Bq(C)<|C|\) on positive-weight balanced circuits holds verbatim and gives \(n\le2B\). Again no price bound is used for any omitted slot.

A circuit with positive **even** weight cannot now occur, since \(|C|\le2B\). An immediate additional simplification is that all positive-weight edges lie in one series class of the opening, by the unpaid-edge proof. At most two edges of a rigid opening can have positive weight. If there is only one, its weight is odd. If there are two, their weights sum to an odd number, since they belong to the same circuits, so exactly one edge has odd weight. This holds for the two real alternatives at a dipole as well. Thus there is at most **one edge with an odd number of residual occurrences** in the whole template, and there may be unboundedly many paired residual occurrences.

## Preprocessing a slot without changing its physical realization

For the numerical transition only, leave one residual letter unpaired if their count on the edge is odd. Group the others in pairs. A pair contributes its two charged sets to the physical sum. Choose any interval \([a,2a+P]\) inside that sum. Use also the interval certificate of each actual interval letter. Keep separate counts \(p_2,p_1\) of these two-letter groups and single interval letters. Each chosen a is at least four for a pair, and at least two for a singleton. With \(p=p_1+p_2\) and A the sum of the chosen a's, the complete aggregate is
\[
             [A,\,2A+pP],\qquad A\ge 2p_1+4p_2 ,                \tag{1}
\]
with A zero if p is zero. This follows by independent addition. Numerical verification may range over **all** integers satisfying (1), not requiring any hypothetical a to be realized. In the soundness argument the actual choices supply such parameters.

In (3) of [automatic closure](automatic_closure.md) insert (1) for those contributions to the price sum, and \(2A+pP\) for their contribution to the order lower bound. Indeed the actual charged maxima of the represented occurrences sum to at least this endpoint. Keep all ordinary labels and the possible single unpaired residual letter. The count of letters used for legal joins is
\[
          k=\#\text{ordinary}+p_1+2p_2+
                       \mathbf 1_{\text{unpaired residual present}} .
\]
Use exactly the old price translation \(1-z\), with all original internal and exterior identification counts. There was no identification, deletion or reordering in the physical graph for this simplification. The grouping need not be adjacent in the word. Only its commutative through-price sum and lower order estimate were used.

Use the same operation for (6), with the outer lead shift \(1-j\). A top word of positive even weight already closes by its interval sum. All terms in (1) are linear because P is fixed, even with arbitrary counts and minima. The remaining tests and induction therefore apply. In particular the price test and identification counts are finite-state despite the possible unbounded multiplicity of residuals or intervals. For the ordinary output case using an upper bound, exclude all inputs with either of the additional kinds.

## Exact refinements and limitations

One can replace the loose lower bounds for A in (1) by any licensed lower bounds on the chosen minima. One can also use an exact bounded number of explicitly represented pairs per slot in addition to the remaining aggregate. If that number is a fixed part of the certificate, this still uses only a finite number of parameter tuples and no products of variables. This permits keeping all prices of selected pairs, or requiring each selected pair's genuine lower interval when that avoids false positives. A rejection based solely on a formal A not known to occur is inconclusive.

A **new adverse case** in this test is one unpaired residual of very large minimum combined with a positive interval. It need not pay its whole context as a single high-excess sum. These cases must be kept in the test. Merely charging each pair independently while silently omitting its original joins or discarding the remaining letter would be an invalid simplification.

These additions preserve the earlier logical scope. They give a finite predicate on a supplied family and a certified partial-region bound. They do not compute a passing family or prove that the remaining tests always pass.

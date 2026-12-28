# The total unit cost needed by many wide links

In the 2-connected case of [the exterior theorem](wide_exterior.md) with at most two marks, let \(m\ge1\) be the number of selected links and let E count all physical unit edges remaining after removing exactly those links. Let W be the minimum selected width. With the constant C of that theorem, put
\[
            R=\lceil100000 E/m\rceil,\qquad
            k=1+\lceil\log_2(2m)\rceil .
\]
Then
\[
             W<12C(k+1)R,\qquad
             mW<1200012\, C (k+1) E .                            \tag{1}
\]
These are finite bounds with unevaluated C, at any degree. The graph may split into any number of light components. E is a count of actual remaining edges. It can be much larger than the count of logical slots if the other slots still contain large graphs.

First \(m\le E\). Around each full simple circuit the sum of the excesses on its links, each at least one, is at most the unit length by the two strict ends of the dyadic gap. This holds also on simple circuits of unit edges alone. Split a uniformly random even edge set of the 2-connected graph into simple circuits and take expectations. Every edge occurs with probability one half since a fixed circuit through it toggles inclusion. In particular \(R\ge1\).

Suppose \(W\ge12C(k+1)R\). We will discard just a few **unit** edges. In the current unit graph, while a component has diameter greater than \(2(k+1)R\), choose a root with a vertex at that distance or farther. Grow balls in this component by ordinary distance. Write \(v_j\) for the sum of current degrees in the ball of radius j. We have \(v_R\ge R\). Some
\[
                  t\in\{R,2R,\ldots,kR\}
                    \quad\text{has}\quad v_{t+R}\le2v_t,
\]
since otherwise \(v_{(k+1)R}>2^kR>2E\).

Each edge contributes to the edge boundaries of at most one ball. The sum of the boundary sizes from t through \(t+R-1\) is at most \(v_{t+R}\), charging each crossing to its closer end. Cut off a ball whose boundary has size at most \(2v_t/R\), discard those boundary edges and keep this ball as a finished part. Its internal diameter is at most \(2(k+1)R\) by the original short paths to its center within the ball. Continue on the unprocessed vertices. The charged volumes sum to at most \(2E\) since the finished balls are disjoint and degrees only decrease.

Thus discarding \(j\le4E/R\le m/25000\) unit edges makes the largest unit diameter at most \(2(k+1)R\). Restore all the marked links for the graph test and mark the ends of each discarded edge in addition to the two original marks. Any unmarked shore separating link ends in a surviving component has its original cut unchanged. Every light component lies in an original one. The independent circuit tests on the surviving graph are unaltered. The damaged version of [the diameter estimate](metric_exterior.md) now gives
\[
                 m\le1192(2+2j)\le2384(1+m/25000).
\]
In particular \(m<3000\). This forces \(j=0\) by integrality, so the original two-mark exclusion at this diameter applies, a contradiction. This proves (1) since \(R\le100001E/m\).

A variant uses edge counts only on the large unit components that require cutting. For any positive integer R with \(W\ge12C(k+1)R\) and \(2^kR>2E\), if \(E_0\) counts edges in the original unit components of diameter above \(2(k+1)R\), the same proof gives
\[
                          m\le2384(1+4E_0/R).
\]
It does not charge a long path to a prescribed pair of terminals. Nor does it say that the entire cost of one slot is measured by its interval width.

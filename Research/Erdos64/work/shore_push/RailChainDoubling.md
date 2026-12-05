# A sharp length bound on every monotone selection of physical rungs

Take two vertex-disjoint open unit-edge paths and distinct matching edges between them. Select h≥1 of the actual rungs, ordered so that their endpoints on **both** paths strictly increase after orienting the paths. Write their coordinates as (x_i,y_i). Suppose there is no physical two-rung cycle of dyadic length. This hypothesis can be imposed on just the selected rungs and the two underlying physical paths.

For any 2^r successive gaps the sum of the two coordinate spans is at least 4·2^r−1. With one gap the sum is at least two. If it were two, the two rungs and intervening rail edges would form a square, so it is at least three. For the inductive step split the selected gaps at their middle rung. The two lower bounds add because both coordinates are monotone. Their sum is 4·2^r−2. Equality gives a simple cycle of length 4·2^r by using the outer two rungs and the two physical subpaths between them. These have no repeated vertex since the paths are disjoint. Excluding equality gains the necessary extra unit.

Splitting h−1 into distinct binary powers therefore gives

    (x_last−x_first)+(y_last−y_first) ≥ 4(h−1)−popcount(h−1).

For h=1 both sides are zero. In an n-site by n-site host this bounds the size of every increasing or decreasing subsequence by n/2+O(log n), even when the remaining matching is arbitrarily scrambled. Conversely keep only the rungs (2j,2j) in two open rails. Between any two retained rungs the cycle length is 4|j−i|+2, and a simple cycle in this ladder uses exactly two rungs (cutting between consecutive columns separates the ladder by two edges). Thus the asymptotic factor one half for a single marked monotone subsequence is sharp. The unselected sites in this last construction have degree two.

This is a written result. It applies to an *existing* pair of disjoint physical paths; changing the order of rungs on one path can invalidate the span addition. Its direct use on an arbitrary permutation is a mandatory pair of strict shape restrictions on any two-rung-free matching. It imposes no synchronized path length at prescribed shore terminals.

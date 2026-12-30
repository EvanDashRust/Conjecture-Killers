# A finite bipartite gap from the two-defect circumference theorem

30 December 2026 UTC. The new steps below are written finite arguments. The only numerical graph input needed for the main table is the [two-defect circumference screen](paid_extended.md) through 40, so that the least order M in the two-defect class is at least 41. We also use the written [two-free incidence theorem](clarence_review.md#two-free-vertices-down-to-five) and its exact physical two-edge projection. No bound from an asymptotic price theorem enters. The last section discusses a separate external result.

## 1. Statement

Write \(Z(G)=\sum_v(3-d_G(v))_+\) on finite simple graphs. If G is bipartite, dyadic-free and has at least ten vertices, then the following lower bounds hold.

| Upper bound on \(Z(G)\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lower bound on order | 128 | 128 | 126 | 125 | 123 | 123 | 122 | 120 |

The 0 and 1 rows have a stronger form. Write N for the least order of a dyadic-free graph of minimum degree at least two with at most one bivalent. In a bipartite graph with \(Z\le1\) the **smaller part has order greater than** \(\lceil(3N-1)/2\rceil\). This is an amplification in the actual minimum N, independent of its relation to M beyond their definitions. The minimum is finite if there is any such bipartite graph.

We recall \(N\ge42\). With one bivalent its deletion leaves minimum degree at least two and at most two bivalents, so \(N\ge M+1\) in this branch. If a graph of order N has no defect, minimize its edge count first. It cannot have an edge incident with a high vertex of degree at least four, since deleting that edge leaves at most one bivalent at the same order. Thus in the branch with no defect we may take a cubic graph, and its order is even and at least M.

## 2. Equal numbers of branches and triple middles

We give the main finite transfer. In any bipartite incidence relation inside a dyadic-free graph, take disjoint sets of a branches and a middles of degree at least three. Trim each of these middles arbitrarily to three contacts. There is no lower bound on the branch degrees. We claim
\[
                  a>\lceil(3N-1)/2\rceil .                      \tag{1}
\]
When \(N=\infty\) this means there is no such nonempty relation. Each selected middle always supplies just one projected edge, and no branch is used as a middle.

In the binary space of states using zero or two incidences at each middle, take the product over all branches except one chosen f of the quadratics
\[
                          1+\sum_i x_i+\sum_{i<j}x_i x_j ,
\]
where the bits belong to that branch. These are the [usual branch constraints](capacity_stars.md). On a state contributing one every used branch except possibly f is full. The dimension of the state space is \(2a\), while the product degree is at most \(2a-2\). Its sum over the states vanishes in the binary field, as does its sum after multiplication by **any incidence bit**. Indeed a term missing a parameter has even sum. Thus the number of contributing nonzero states is odd, and the number using each fixed incidence is even.

In each nonzero contributing state the selected pairs give a nonempty simple dyadic-free graph on the used branches, by square exclusion and exact doubling of every projected cycle. Prune a leaf at f if needed, retaining a nonempty graph with at most one bivalent. Writing u for this order and m for the number of remaining edges gives
\[
                          3N-1\le3u-1\le2m\le2a .              \tag{2}
\]
This rules out \(N=\infty\), as well as every a below the ceiling in (1).

Suppose a equals that ceiling. Then \(u=N\), all a middles are used in every contributing nonzero state and no pruning occurs. At each individual middle, the three pair choices consequently occur **oddly often each**. Their three counts have odd sum, and each two counts have even sum by the first moments. Thus each incidence occurs at least once.

There can be no branch of degree at most two that is incident with a middle. Choose f different from that branch and apply the preceding observation to one of its incidences. There can be no isolated branch either. Otherwise every nonisolated branch has degree at least three, and some has degree greater than three by the total \(3a\). Dropping an isolated branch and one arbitrary middle leaves an equal-count system at the already excluded size \(a-1\). Hence the trimmed bipartite relation is cubic.

Fix f and choose any nonzero contributing state. Every other branch takes all its incidences or none. If N is even, \(2a=3N\), and f too takes all or none. If N is odd, \(2a=3N-1\), and f has degree two. In either case the contributing states form a binary subspace: away from f the all-or-none rule is linear, and at f there is no constraint.

Choose two nonzero contributing states differing at one middle, possible by the three odd counts. Their binary sum is another nonzero contributing state, so the chosen states differ at **every** middle. On the graph projected from the first state color each used branch other than f by its all-or-none bit in the second state. At each middle the two different pairs overlap on precisely one incidence. Thus every projected edge avoiding f has different colors at its two ends. For even N this colors f too and the entire cubic projection is bipartite. For odd N, deleting the unique bivalent f leaves a bipartite graph with at most two bivalents.

Neither is possible. A bipartite graph of order at most N with minimum degree at least two must have at least four bivalents. Indeed use the [one-free weighted capacity inequality](capacity_stars.md#physical-license-for-a-free-branch) on both orientations, since every nonzero one-free selection would project and prune to a strict smaller one-defect graph. Adding the two inequalities gives the four required units of deficit. This proves (1).

To apply (1) when \(Z(G)\le1\), take the smaller side as branches. When the sides are equal choose the possible bivalent as a branch. When unequal there are enough vertices of degree at least three on the larger side even after omitting that possible bivalent. Thus (1) applies and the smaller side has at least 64 vertices.

## 3. The other rows by truncating middles

Take any graph in Section 1 with \(Z\le7\). Successively remove vertices of degree below two. Every such removal reduces total deficit by at least one. A forest on n sites has total deficit at least \(n+2\), so at order at least ten the remaining core is nonempty. Every side in each connected component has order at least three by square exclusion.

If some component has a side of order at most four, it is a six-cycle or three internally disjoint length-three paths on the same two ends. Here are the details. The neighborhoods on that side of distinct opposite vertices share at most one site. With three sites all three pairs must occur, giving the hexagon. With four sites a neighborhood of size four would prohibit any other one. If all are pairs one would obtain a simple graph of minimum degree at least two on four sites with no square, impossible since a fourth vertex off a triangle would require at least two neighbors on it. With a triple, every other neighborhood must pair one triple member with the fourth site. All three such pairs are required by the degree bound, giving the three paths. These examples both cost six in deficit. Unless another component already satisfies the table's lower bound, the whole graph then has order at most nine, allowing one pruned vertex.

In any remaining component let a,b be side sizes, both at least five, and let x,y count bivalents on the two sides. For a as branches and a chosen cap h on the number of retained middles on the b side, retain the \(\min(h,b)\) middles of greatest degree. Trim higher degrees to three. The weight for the incidence bound is exactly
\[
                    w(h;b,y)=2\min(h,b)-\max(0,y-(b-h)_+).
\]
This calculation includes isolated branches in the chosen relation. Use three tests, and also use their transposes:
\[
\begin{array}{rl}
                     w(60;b,y)&\le2a-4,\\
                     w(62;b,y)&\le2a-2,\\
                 b-y\ge a&\ \Longrightarrow\ a\ge64 .
\end{array}                                                       \tag{3}
\]
The first follows by the two-free theorem, since a violation gives a projection of order at most \(\lfloor(2\cdot60+2)/3\rfloor=40<M\). The second follows by the one-free degree argument, since a violation gives a projection of order at most \(\lfloor(2\cdot62+1)/3\rfloor=41<N\). In each case prune as in the respective projection proof. The last is (1), selecting a middles of degree at least three.

For transparency the minimum tuples for these arithmetic tests at each exact value of \(x+y\) are listed below, up to exchanging sides.

| \(x+y\) | \(a,b,x,y\) at minimum total |
|---:|---|
| 0 | 64,64,0,0 |
| 1 | 64,64,0,1 |
| 2 | 63,63,1,1 |
| 3 | 62,63,0,3 |
| 4 | 61,62,0,4 |
| 5 | 61,62,0,5 or 61,62,1,4 |
| 6 | 60,62,0,6 or 61,61,3,3 |
| 7 | 59,61,0,7 |

These are numerical survivors, not assertions of existence. The bounds are nonincreasing in the total deficit, so the core suffices for the original graph. For example, to see the 120 threshold directly, with both parts at most 60 the first test on both sides already costs at least eight bivalents. If \(b\ge61\), the first test gives \(2a-4\ge120-7\) and hence \(a\ge59\).

In particular, for a nonempty ordinary counterexample of minimum degree at least three and order from ten through 119, at least four monochromatic edges remain at every cut. For a graph of the one-defect class, deleting its bivalent if present and then deleting at most two edges to reach a bipartite graph costs at most six in deficit. If the order before the first deletion is at least eleven, that order must be at least 123.

## 4. Unbalanced unrestricted bipartite graphs

Write U for the minimum order of a graph violating the unrestricted conjecture, allowing infinity. If a bipartite violation of minimum degree three has unequal part sizes \(a<b\), select just \(a+1\) of the b middles and trim to triples. Impose the local quadratic on **every** branch. Now \(2(a+1)>2a\), so a nonzero state exists giving a graph of minimum degree three. Therefore
\[
                    U\le\lfloor 2(a+1)/3\rfloor,\qquad
                    a+b\ge2\lceil3U/2\rceil-1 .
\]
Using the order-71 result reported by [Devine](https://doi.org/10.5281/zenodo.25637305) would give order at least 215 in this unbalanced branch. This conditional numerical substitution is separate from (1) and the table. It requires no assumption that a projected graph is bipartite.

[Finite arithmetic checks](check_finite_bipartite_gap.py) enumerate all numerical survivors of (3) through order 128, test the three possible pairs at a middle by parity and check the rounding in (2) for a finite range. The [receipt](check_finite_bipartite_gap.txt) is separate from the degree and projection arguments. See [the transfer audit](devine_transfer.md) for the distinct subcubic and ordinary order consequences.

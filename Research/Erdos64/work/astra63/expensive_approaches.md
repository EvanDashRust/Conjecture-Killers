# Counting private expensive approaches to vertices outside an optimal rim packing

29 December 2026 UTC. Written packing consequence of [the donor estimate](donor_trim.md), independent of a raw interval predicate. The test at a repeated label is in logical scores and uses maximality. A large score need not be a member of a slot menu.

## 1. The optimizing family

In an actual ordinary derivation below N take one [opening](general_pole_geometry.md#physical-bodies-and-decomposition) attaining maximum logical circumference M. Let L dominate \(1+\log_2(2P+1)\) where P bounds all actual circuit maxima. Let \(p_e,d_e\) be the true price extrema of a slot e and R the absolute bounded donor ratio. Call e large-ratio when \(p_e\ge2R d_e\). For any integer \(T\ge8\) assign the positive score
\[
       g(e)=1+\mathbf 1_{\{e\ {\rm large\mbox{-}ratio}\}}
                                      \min(p_e,T).
\]
Take \(F=\lceil C_1 T L^2\rceil\) for a sufficiently large absolute \(C_1\), with \(2F\le M\). Maximize the sum of the scores in a family of vertex-disjoint simple logical circuits, each of score at least F. Write A for its vertex union, m for the number of sites of A, and S for its total score. By [donor trimming](donor_trim.md#trimming), on each circuit of length r the sum of the large-ratio maxima apart from \(O(L^2)\) exceptions is \(O(r)\). A selected circuit therefore has length \(\Omega(F)\) since its score is at most a fixed constant times \(r+TL^2\). Increasing the absolute constants gives
\[
                  m\le S=O(m),\qquad m=\Omega(M),\qquad
                    \#\{\text{circuits}\}=O(m/F) .             \tag{1}
\]
Only genuine simple circuits are used for trimming. There is no restriction on logical degrees.

## 2. The repeated-label test

Take a set H of h sites **outside A** and paths of score at least T, each from a distinct site in A to one site of H, otherwise missing \(A\cup H\), with disjoint supports except at their final labels. Then their number k satisfies
\[
                       k=O(m/T+Fh).                             \tag{2}
\]
In particular, when \(h\le m/(T^2L^2)\), we get \(O(m/T)\). Both an ordinary path of T logical steps and any such path using one large-ratio edge of \(p_e\ge T\) are counted. No common choice of true arm price is needed.

On each rim split off successive vertex bins of internal score at most \(T/4\). Stop before each edge that would exceed \(T/4\) and start the next bin at the following vertex. The combined number of bins is at most \(O(m/T)\) by (1), since each completed bin plus the next skipped edge accounts for more than \(T/4\). Pair consecutive starts within each bin, losing at most one start there. Thus there are at least \((k-O(m/T))/2\) candidate pairs, with disjoint intervening gaps. Every gap has positive score at most \(T/4\).

Select greedily gaps with at least F old score between any two on a common rim, measuring the separating arcs in either direction. This loses a factor \(O(F)\) since all scores are positive integers, initial gaps are disjoint, and each gap selected rules out others only within F rim steps of an endpoint. For each selected pair draw an edge between its final labels, allowing loops and parallel edges.

This multigraph on H has no circuit. Otherwise use just the pairs in one simple circuit, possibly a loop or digon. Delete their gaps on the old rims and insert both approaches per pair. The resulting graph, omitting unused isolated sites, is 2-regular. Each label used occurs exactly twice as an arm end and no other intersections occur. Two arms ending at the same label have different starts and different last edges. There is no new digon in the original simple logical graph.

An affected rim used just once retains an arc of score at least \(F-T/4\). Each retained arc of a rim used more than once has score at least F. Every changed circuit in the new graph uses at least one retained arc and at least two new approaches. In particular its score exceeds F. We do not require the affected parts to give only one circuit. The total score increases since every removed gap costs at most \(T/4\) and each pair adds at least \(2T\). This contradicts optimality. Thus at most h selected pairs exist, proving (2).

## 3. Blocked approaches and bounded-ratio prices

For a set X of starts on A suppose **every** H approach with interior outside \(A\cup H\) from these starts has score at least T. Then there is a set of \(O(m/T+Fh)\) vertices outside H meeting all those approaches. Indeed attach a new target to the end of each H incidence and omit the actual vertices in H. Use ordinary vertex Menger with deletable starts, disallowing further A hits. If a target is in the resulting cut replace it by its preceding neighbor. The integral disjoint path bound is just (2). This statement uses the assumption on all routes from X, since Menger does not in general preserve a lower score constraint on prescribed paths.

A second useful form concerns starts having **any** high-priced access to H. Suppose every component of \(G-(A\cup H)\) has at most b different A contacts, \(b\ge1\). For instance it may see just one rim in a subarc of at most \(b-1\) steps. At most
\[
                            O\bigl(b(m/T+Fh)\bigr)               \tag{3}
\]
sites of A have any such approach of score at least T. Choose one witness per start and keep one per component used, including every direct A,H incidence chosen in the list. This loses a factor at most b and leaves the privacy required in Section 2.

For each of the other starting sites with a genuine access, **every** chosen simple approach with no intervening A or H sites offers a true interval \([l,u]\), allowing a singleton, with \(2l-u=O(T)\) as an upper bound. Indeed the large-ratio edges on the path have their **uncapped** prices bounded in sum by its score, so use a fixed true price there. Each remaining slot with sufficiently large maximum has an interval of positive excess by [the bounded-ratio calculation](logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess). All smaller maxima are absolutely bounded. The number of edges is itself at most T, giving the claim by independent substitution. This does not bound the interval endpoints in terms of T.

The positions and labels in these assertions may be selected **after** optimization. For \(h=o(m/(bF))\) and \(b=o(T)\), the loss in (3) is \(o(m)\). The same assertion holds for supports restricted to a further deletion of any set of vertices disjoint from H, using only the footprint bound on the resulting components and the original rims for closure, provided the approaches still meet A only at their starts.

## 4. Limitation

The condition \(H\cap A=\varnothing\) matters. In the possible projected circuit, an already occupied label acquires two further incidences. Keeping its old occurrence would generally violate simplicity. The score packing alone does not pay for removing this old visit. A wheel illustrates the distinction for the topology, without making a claim on realization of any slot prices. All vertices of an outer cycle can see one central vertex, but a longest cycle uses that vertex. The many other spokes are then absent from the test with H outside A. Nor does the score on bounded-ratio large slots control their actual maxima on the rim.

[Finite controls](check_expensive_approaches.py) and [receipt](check_expensive_approaches.txt) check the projection and scoring after arbitrary orders of arm pairs. They are separate from the donor input and asymptotic implications.

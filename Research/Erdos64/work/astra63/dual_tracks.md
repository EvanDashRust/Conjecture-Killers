# A common distance coordinate for two tracks of small spread

29 December 2026 UTC. A finite elementary flow argument in a simple 3-connected graph. We give the endpoint details because treating the two sources as a single uncapacitated site could lose the restriction to distinct endpoints. The application to [the local price problem](narrow_prices.md#1-the-local-parameter) uses real costs only in comparing different linkages.

## 1. Finite statement

Let R be simple and 3-connected, with two marked edges e and g having disjoint ends. Let \(G=R-\{e,g\}\) denote deletion of those edges. The ends of e are sources \(s_1,s_2\), the ends of g sinks \(z_1,z_2\). A linkage consists of two vertex-disjoint simple paths in G joining the sources to the sinks, in either pairing. Give edges nonnegative lengths l. Write m for minimum linkage sum and suppose **all** linkage sums are at most \(m+D\). Assume every edge at a port (source or sink) lies on some linkage. In particular this holds when G is bridgeless, by [the three-edge observation](two_track_circumference.md#the-three-edge-use).

There is a function \(\pi\) on the vertices such that, writing \(l(U)\) for the length of a path U,

* for any simple x,y path U in G,
  \[
                       |\pi(y)-\pi(x)|\le l(U)+7D ;
  \]
* for any subpath V of either track of **any** linkage, from x to y in the source-to-sink direction,
  \[
               l(V)-D\le\pi(y)-\pi(x)\le l(V)+3D .
  \]

No positive lower bound on individual lengths is required. The function can be integral when the lengths are integral.

## 2. Prices on internal vertices only

Use one node at each port with prescribed supply one at each source and demand one at each sink. Do not allow entry to sources or departure from sinks. Split each other vertex x into an input \(x^-\) and output \(x^+\), with one arc between them in that order of capacity one and cost zero. A graph edge gives each allowed directed arc from output to input at its own cost, using the port itself when applicable. Give these arcs capacity three so they are never tight on a linkage.

With the flow supplied by a minimizing linkage take the residual graph. It has no negative circuit. Otherwise augment one unit around that circuit, decompose the resulting integral flow into source-to-sink paths and circulations, and discard the circulations, whose original costs are nonnegative. The two paths are disjoint by the capacities and give a cheaper linkage. Let \(\phi\) be shortest distances in the residual graph from an extra origin with a zero-cost outgoing arc to every node. Thus along any residual arc the rise is at most its cost.

Put \(\pi(x)=\phi(x^-)\) at internal sites, and use the sole potential at each port. Let
\[
           \lambda_x=\max(0,\phi(x^+)-\phi(x^-))
\]
at internal sites, zero at ports. A positive \(\lambda_x\) requires a used split arc since an unused one gives a forward residual arc of cost zero. At a used one the rise is nonnegative by the backward residual arc. For each allowed direction of an original edge \(xy\),
\[
            \sigma_{xy}=l(xy)+\lambda_x-\pi(y)+\pi(x)\ge0 .
\]
Indeed the forward residual arc exists, and on each edge used by the minimizing linkage it is tight by the backward arc. In that case the rise on the split at its tail (if internal) is exactly the toll, giving \(\sigma_{xy}=0\).

Summing on that linkage gives
\[
          \pi(z_1)+\pi(z_2)-\pi(s_1)-\pi(s_2)=m+\sum_x\lambda_x .
\]
Summing instead on **any** linkage L oriented from the two sources gives
\[
       \sum_{xy\in L}\sigma_{xy}+\sum_{x\notin V(L)}\lambda_x
                                =l(L)-m\le D.                   \tag{1}
\]

## 3. Every internal site can be missed with probability at least one third

Lower all internal capacities to \(2/3\). There is still a fractional flow meeting both demands. For the cut test join an auxiliary source to the two sources and the two sinks to an auxiliary sink with arcs of capacity one. A cut of capacity below two can delete at most two sites, with an auxiliary arc counting as deletion of its port, and cannot delete both members of either group. The remaining sites of R are connected. A path between surviving groups can be trimmed to start at its last source before its first sink, so it uses neither e nor g and gives a directed crossing of the cut, impossible.

Forget the auxiliary arcs. At **unit** internal capacities this fractional flow is a convex combination of integral feasible flows. One direct proof replaces the fractional arcs along an undirected cycle of them by positive and negative perturbations with consistent signs until some arc reaches an adjacent integer. Such a cycle exists by integer supplies, since a vertex cannot meet a single fractional arc. Both perturbed flows still meet the unit bounds and the original lies between them. Induct on the number of fractional arcs. Discard circulations in every integral output to get a distribution on honest linkages. At each internal site its use probability is at most the original fractional usage \(2/3\). Thus (1) implies
\[
                             \sum_x\lambda_x\le3D.             \tag{2}
\]

On a directed linkage subpath the second assertion follows by (1),(2). Along a general simple path in its given direction, every allowed arc costs at most its length plus the toll at its tail in potential increase. Traversals in a forbidden direction can occur only on entering a source or leaving a sink, at most four in total. Each reverse arc is used by some linkage by the assumption on the port edges. Thus its slack is at most D by (1), so the potential increase in the direction actually traversed is at most D. Summing gives the first bound, also in reverse. This proves the finite statement.

## 4. Use on physical slots

In [the two-track problem](narrow_prices.md#1-the-local-parameter) let t be the maximum and w the width of the real linkage menu. Consider the disjoint, bridgeless case. Give bare edges length one and nonbare edges length zero in this lemma. Every logical linkage has bare length between \(t-3w\) and t. Indeed by the integer charged margin each raw maximum exceeds twice its minimum by at least two. A nonbare slot with k raw terms has at most \(k+1\) actual joins, hence true maximum at least twice minimum since \(2k\ge k+1\). The slot diameters on the linkage sum to at most w by simultaneous substitution. Thus the nonbare slot maxima sum to at most \(2w\). The full price at maxima is at least \(t-w\), proving the bound. In particular the number of nonbare steps on this linkage is at most \(2w\).

Consequently with \(D=3w\), the logical distance controls potential differences up to \(21w\), and on any linkage the increase along either rail equals the **logical** subpath length up to \(11w\). The total logical length of a linkage is between \(t-3w\) and t. No zero used in this proof is a physical price for a nonbare slot.

[Finite controls](check_dual_tracks.py) and [receipt](check_dual_tracks.txt) test the potential on independent weighted small graphs. No formal verification is claimed.

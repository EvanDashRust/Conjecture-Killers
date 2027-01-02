# An order-free count at the additive half-price threshold

2 January 2027 UTC. In [the fork count](fork_rank.md#1-two-quantities-on-a-finite-derivation) the price difference \(p-2t\), rather than p itself, controls the number of t-large slots near half. We need only a component count, the [three-edge criterion](../path_packing.md#the-prescribed-edge-fact), and the placement of the true maxima on actual terminal routes. No quantitative bound on a fan or degree is used.

## 1. Result

Take a strict ordinary body at a rigid opening, with simple 3-connected skeleton T, marker e, and terminal maximum p. Write \(p_f\) for the maximum through price of the genuine slot at any other link f. As usual the poles of e have degree three in T. Let \(t\ge1\) be an integer. Put
\[
                F=\{f\ne e:p_f\ge t\},\quad d=p-2t .
\]
If \(d<0\) then \(|F|\le2\). For \(d\ge0\),
\[
                    \boxed{\quad |F|\le
                           \exp(O(d+1)).\quad}         \tag{1}
\]
All constants are absolute. In particular the count is bounded at any fixed additive loss from half, independent even of p. This includes a marked star and any number of disjoint candidate openings at the same time. A parallel node has only two alternatives.

For \(d\ge0\) we use logical edges at cost one only for counting. Take \(G=T-e\). For any nonempty vertex deletion W in G, the remaining graph has at most \(2|W|+2\) components. Use the [two-degeneracy proof](../../astra63/bounded_interior_growth.md#2-a-component-count-and-a-block-count) as follows.

Every logical subgraph of minimum degree at least three would expand to a dyadic-free graph of minimum degree at least three at strict order. Keep the entire represented slots, each with full interior sites and at least one incidence per end. Thus G has an ordering with at most two later neighbors at each site. The earliest vertex of each component off W needs an earlier neighbor in W, except possibly when that first vertex is one of the two poles. Each W site can pay for at most two such components. This gives the claimed count.

## 2. One track at bounded price on just the paths using a monitored edge

Here is a finite lemma. Let J be a finite simple graph such that
\[
                         c(J-W)\le c_0(b+|W|)
\]
for every W, with \(c_0\ge1,\ b\ge1\). Take distinct terminals x,y and a set of monitored edges. Count only the monitored edges on some simple x,y path. Suppose **every** simple x,y path using any monitored edge has at most k edges, for integer \(k\ge1\). No upper bound is imposed on paths missing the list. Then the count is at most
\[
                  2 k(b+2)(2c_0+2)^k .                         \tag{2}
\]

At a node use terminals a,b' and a current connected open set U, one whole component of the complement of the sites paid on this history. Include edges meeting U within \(U\cup\{a,b'\}\). Initially take all components after deleting x,y with these two terminals, counting the possible direct terminal edge separately once. At each node where such a monitored-edge path exists choose one P with its nonempty open part in U. Charge the monitored edges on P to the node.

Every other counted edge g belongs to a passage between two sites of P, internal off P, whose old interval on P is **proper**, i.e. not all of P. Indeed choose an a,b' path Q using g. Since g is not an edge of P, take the portion of Q containing g between consecutive P hits. If its ends are the original two terminals, Q misses P internally. The two paths each have a nonempty open part in the **same connected** U. Join these parts by a path within U with no further contacts to either. At the Q hit one of the two portions of Q contains g. Keep that portion and the new connector, ending at an interior site of P. The resulting passage witnesses the assertion.

Restore P on both flanks of that proper interval. We have a path using g and retaining **at least one of the first and last edges of P**. Thus two continuations suffice. In the first freeze only the first edge, making its second site the new left terminal. In the second freeze only the last edge, making its penultimate site the new right terminal. Decrease the budget by one, since any new path with a monitored edge extends by the frozen edge. Internal vertices of the new path must lie in U, so it cannot visit the old pole of that frozen edge. It may use **all other** internal sites of P freely. All chargeable g still occur at one of these two continuations, except already charged edges. Each continuation counts a possible direct edge separately and submits the components of U minus the one new terminal as open sets for further tests.

Apply the same choice of left or right at all nodes of one history. With paid vertex set W, these nodes use pairwise distinct whole components of \(J-W\). Both terminals belong to W. For each continuation add just the one new terminal of every active node to its copy of W. Thus the submitted sets are again distinct whole components of the new deletion. A prescribed history of j left-right choices has
\[
                 b+|W|\le (b+2)(1+c_0)^j.
\]
No more than \(c_0(b+2)(1+c_0)^j\) nodes at that history can choose P. Each charges at most k edges and at most two direct continuations. There are at most \(2^j\) histories. Summing for \(0\le j\le k-2\), with the initial direct edge added, gives (2). At budget one there is no active nonempty open test. This counting proof does not assume that a deletion in one history is available in a different one.

## 3. Keeping only some opposite tracks

Fix one \(f\in F\), assuming F nonempty. At most one other link g can be incompatible with e,f. In fact an independent failing triple is a three-edge cut. If the triple is not independent it can fail only when all meet, hence at a pole of e of degree three, again a three-edge cut. Two different such cuts through e and f would give a two-edge cut by symmetric difference. Thus for all remaining g we have a simple cycle in T through e,f,g. Open at e and use the maxima at f,g, with all other steps costing at least one. This is a true through route, so beyond f and g it has at most d links. This already proves the assertion for \(d<0\).

When e,f are incident, the rest after removing e and f is a path between their other ends in the graph with their common pole deleted. Every such path using a member of \(F-\{f\}\) has at most \(d+1\) edges by the same price calculation. Apply (2) there with \(k=d+1,\ c_0=2,\ b=d+4\), valid by §1.

When e,f are disjoint, removing them leaves two disjoint connecting tracks joining their end pairs. For the test of g designate the track containing g as the first. There are four choices of its end pair, one end from e, the other from f. Its length is at most \(d+1\), the second track's length at most d.

For each of these four assignments take an inclusion-minimal list of second tracks of length through d preserving the following guarantee. For every set W of at most \(d+2\) sites, if any such track avoids W, some listed one does. For each member \(B_i\) there is a set \(W_i\) it avoids but meeting all other members. In a uniform random ordering of all sites the events that all sites of \(B_i\) precede all of \(W_i\) are disjoint. Indeed for two events the sites from the two cross intersections would each have to precede the other. Each event has probability at least \(\binom{2d+3}{d+1}^{-1}\) since \(|B_i|\le d+1\). This is the finite set-pair argument. Thus the list has length at most \(\binom{2d+3}{d+1}\). No disjointness between different second tracks is required.

Take W to be the sites of a first track through g. Thus this first track reappears in the graph after deleting some listed second track. In **each** such deletion apply (2) to the first track ends, ignoring a deletion that removed one of them. Use the same \(c_0,b,k\) as before. The deletion removes at most \(d+1\) sites. The edges e,f are automatically absent since one end of each was deleted. Any first track using a monitored link from \(F-\{f\}\), joined to that fixed second track and e,f, gives a single simple cycle. After opening at e this again puts the two actual high prices on the same through route. Thus all such first tracks have length through k as required.

In total, for \(k=d+1,\ c_0=2,\ b=d+4\), both cases give
\[
                   |F|\le2+8\binom{2d+3}{d+1} k(b+2)6^k,
\]
proving (1).

## 4. Unequal costs

One may use a maximum slot f of price a rather than paying just t on it. For every threshold \(1\le t\le a\) the same proof gives the displayed finite bound with
\[
                              d=p-a-t.
\]
In particular if k slots qualify, then \(\ln(2+k)\ll 1+\max(0,p-a-t)\). If one slot has \(a\ge p-O(\log p)\), the **whole logical order** is at most polynomial in p, by using \(t=1\). Likewise for any diverging list of \(p/2-o(p)\) slots the additive loss of the lowest from half must be at least logarithmic in the size of the list. The result supplies no polynomial-in-ratio count for t a smaller fixed fraction of p.

[Controls](expander_half_layer_check.py) and [receipt](expander_half_layer_check.txt) enumerate a,b' paths with open part in one connected side through graph order six, checking the first-or-last edge reduction against every other eligible edge. They also build irredundant opposite lists on small graphs and verify the cross intersections for the permutation test. The general path-cover and order arguments require the written proof.

# Polynomial expansion of the active edges, even at width two

Let G be a simple graph. Every edge is bare of price one or offers a full integer interval of positive costs with upper endpoint at least twice the lower plus one. Call the latter edges selected. Assume the independent sum of prices on every simple cycle avoids all dyadics \(4,8,16,\ldots\). For fixed positive s let \(U_s\) consist of the selected edges and all edges of cycles of at most s logical edges containing a selected edge. Fix one witness for each such edge as in [active projections](activation_minor.md), taking a selected edge as its own witness.

Here the only price assumption is the one just stated. No large minimum width is needed. In particular this is separate from the tail result of [weak activation](weak_activation.md).

**Theorem.** Take disjoint branch sets, each with a tree of radius at most r using any edges of G. Use one active crossing for each edge of a simple projection H on the sets. Suppose each of their witnesses intersects at most A such witnesses, counting itself. There is an absolute constant K with
\[
        |E(H)|\le K\, A\, 2^{s+2}(4r+1+s)^{48}|V(H)| .           \tag{1}
\]
In particular at bounded degree the graph of the active edges has polynomial expansion with constants depending only on s and the degree bound. One can allow arbitrary degrees on edges that are not on any chosen witness, using the intersection budget directly. For projection edges already selected there is no intersection requirement, as one can omit the thinning and the replacements in the proof.

## A large balanced system with changes on every branch

Put \(M=4r+1+s\). To prepare a clique with q sites, thin and color as in [the projection lemma](activation_minor.md), retaining at least a fraction \(1/(A2^{s+2})\) of the edges. Every pair of retained witnesses is vertex-disjoint. A retained witness can meet only its own endpoint sets among all the retained red sets.

By [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2), average degree \(O(v^2)\) with a sufficiently large absolute coefficient suffices to force a balanced subdivision of the v-clique. Use \(v=q+3\binom q2\). Keep q sites and join each pair through three different private spare sites. This gives a balanced q-clique with \(p\ge4\) projected edges per branch. The required density after thinning is \(O(q^4)\). For direct selected crossings apply this construction without thinning.

In a tree representing a branch site retain its separate incident contacts. Do **not** try to route every incident branch simultaneously to one point. For each clique pair \(i,j\) form its path between its contacts at the two end trees, using tree paths at all internal visits. The replacements on nonadjacent internal crossing edges of [active projections](activation_minor.md) put at least \(p/4\) selected edges on this path, or retain them all in the direct case. Distinct such paths have disjoint interiors off the end trees and avoid all other branch trees. Each path uses at most Mp logical edges, with no upper estimate yet on their actual lengths.

Call these the link paths, just within this proof. Each has interval width at least \(p/4\) and lower cost at least \(p/4\). Signed cost, twice lower minus upper, is at most Mp. A turn through any end tree between two contacts is its unique tree path. Its signed cost is at most \(2r\) even though its lower price could be very large. Any logical simple cycle in the clique system lifts simply by making its turn at each visited site. Two coincident contacts require a trivial turn.

## Four expensive pairs or many cheap turns

Set \(T=8Mp\). Call a pair i,j costly if its link path has lower price at least T, **or** if for at least ten distinct other sites x the route i,x,j has lower price at least T. This last price includes the entire turn at x but nothing inside the trees at i and j.

Four sites cannot have all six pairs costly. For each such pair take a costly direct link when available. Otherwise use a distinct intermediate site outside the four. Ten choices suffice, since at most two of the other branch sites and five earlier intermediates are unavailable. Now use the median of the three contacts at each of the four sites. These six new branches form a four-clique subdivision. Each lower price is at least T, and each signed cost is at most
\[
                        2Mp+2r+4r\le4Mp .
\]
This contradicts [the seven intervals](disjoint_rails_loss.md#seven-intervals).

Put
\[
        k_0=161M,\quad b=200M k_0,\quad a=100b^2,
                      \quad q=\binom{a+2}{3}.
\]
One may round r up at the start or simply take the integer depth. The elementary Ramsey bound \(R(4,a)\le\binom{a+2}{3}\) follows from the two-color recurrence. Thus there is a set of a sites with no costly pair. Every link path there is short, and for each pair there are at most nine bad intermediates giving the two-link lower price at least T.

Sample \(2b\) distinct sites uniformly. The expected number of bad pair-intermediate triples is at most
\[
                   9\binom a2(2b/a)^3\le36b^3/a<b .
\]
Choose such a sample with fewer than b bad triples, and delete a member of each. On any b survivors every link and every turn between different incident clique edges has lower price less than T. It matters here that a large turn cost was tested separately from the path prices.

## Crossing the next power

Order the survivors arbitrarily. For \(k_0\le k\le b\) take their first k sites cyclically in that order, and let \(L_k\) be the lower cost of the lift. Its width is at least \(kp/4>5T\). We have
\[
           kp/4\le L_k<2kT,\qquad
           L_{k+1}-L_k\le5T\quad(k<b).
\]
Indeed one insertion adds at most two new link paths and three new turns. No monotonicity is needed. Also \(L_b>2L_{k_0}\).

Let D be the first power strictly above \(L_{k_0}\). It is a dyadic. At the first step with \(L_{k+1}\ge D\), the preceding lift starts below D and extends past it by the jump and width bounds. This is impossible.

Thus a projection cannot have the stated density to produce the clique system. Since \(q=O(M^{12})\), the required exponent in (1) follows. All the changes used for a particular interval take place on one simple lifted cycle, including the part within each visited tree. No independence of turns on overlapping cycles is assumed.

## Consequences at bounded degree

For fixed degree bound and s, every simple depth-r minor of the graph on \(U_s\) satisfies (1) with A bounded in terms of the degree and s by [the witness estimate](activation_minor.md#a-uniform-intersection-budget-on-bounded-neighborhoods). This is polynomial expansion. Hence the class has strongly sublinear balanced separators by [the consequence of Plotkin, Rao and Smith in Dvořák and Norin](https://arxiv.org/pdf/1504.04821#page=3). This concerns the abstract graph on the active edges, not its physical expansion. The [unrestricted-price grouping proof](polynomial_groups.md) gives the transfer across the other edges.

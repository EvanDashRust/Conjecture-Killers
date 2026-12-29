# Minimum-price agreement on short routes

29 December 2026 UTC. Written consequence of [the bounded-ratio surplus theorem](bounded_ratio_surplus.md), [uncapped logical detour](uncapped_logical.md), and addition of bounded ordinary menus. There is no least-ratio or extremal-price hypothesis.

## Setting

Let G be a connected logical subgraph of a finite simple 3-connected host, with two distinct terminals. Every edge is a genuine slot, as in [the ordinary decomposition](general_pole_geometry.md#physical-bodies-and-decomposition), and the full expansion is simple, dyadic-free and of order at most N. Use only raw constituent bodies below N. At slot e write \(d_e,p_e\) for the true minimum and maximum between its two logical ends. For a set S of edges use \(d(S),p(S)\) for the sums of the corresponding weights. For a simple terminal route A both weights are actual attainable physical prices by independent substitution. Write d and p for the minimum and maximum over all simple terminal routes.

Consider sequences with \(p\to\infty\). A route is short if its **number of logical edges** is \(o(p)\). Count by z the sites of G losing any host incidence. Unless specified, the results apply to a simple skeleton, with the marker if present already deleted.

## 1. The cost of a circuit union

For every fixed \(\eta>0\) there is a constant \(C_\eta\) and a fixed absolute \(\gamma>0\) such that for any logical even edge set S,
\[
                            \gamma d(S)
                   \le \eta p(S)+C_\eta |S| .                     \tag{1}
\]
Here an even edge set has even degree at every site. No simultaneous physical lift of the whole even set is asserted.

To see this, first derive the estimate for one slot. Unpack its k raw terms into their actual minima \(a_i\) and maxima \(b_i\), with r true unit leads or joins, \(r\le k+1\). An identification adds no price. The case \(k=0\) allows a bare edge. Take a connected interval of lengths realizing the best surplus \(s_i\) of each raw term, allowing a singleton. For the large terms the [arbitrary-ratio form](bounded_ratio_surplus.md#a-form-for-arbitrary-ratios) gives
\[
                     s_i\ge c a_i-(\eta/2)b_i-C'_\eta
\]
with absolute c. Beyond a fixed cutoff \(B_\eta\) on \(b_i\) this is at least \(1+c a_i-\eta b_i\).

For the terms with \(b_i\le B_\eta\), add their independent menus together. By [the explicit sum lemma](route_trim.md#an-explicit-interval-loss) the total endpoint loss from the full extremes is at most the constant \(E(B_\eta)\), including the possibility of using a singleton. Their combined interval surplus is at least
\[
                 \sum_{\rm small}(1+c_0 a_i)-2E(B_\eta)
\]
by the [charged ordinary margin](general_pole_geometry.md#physical-bodies-and-decomposition) for a fixed \(c_0>0\). Thus adding all these intervals, paying r, gives surplus at least
\[
       k-r+\min(c,c_0)\sum_i a_i-\eta\sum_i b_i-2E(B_\eta)
                    \ \ge\ \gamma d_e-\eta p_e-C_\eta
\]
with \(\gamma=\min(c,c_0)/2\), since \(d_e\le2\sum_i a_i+1\). This step pays even for a single slot with arbitrarily many small terms. A constant error per **raw** body would not suffice.

Every logical circuit lifts with every such interval choice simultaneously on its distinct slots. The sum interval has negative surplus since it starts at least at three and misses all powers of two. Sum the resulting inequalities over an edge-disjoint circuit decomposition of S, proving (1).

In particular if two simple terminal routes A and B are short, their symmetric difference satisfies
\[
                             d(A\triangle B)=o(p).                \tag{2}
\]
Indeed it is an even edge set with \(p(A\triangle B)\le p(A)+p(B)\le2p\), and \(|A\triangle B|=o(p)\). Take the limsup for each fixed \(\eta\) and then let \(\eta\downarrow0\). This works equally for a pair of intersecting paths sharing many edges, in either orientation. On any subfamily of the difference with \(p_e\le R d_e\) for fixed R, (2) bounds the sum of *maxima* by \(o(p)\) as well. It does not bound the sum of all maxima on the difference without that qualification.

## 2. An arbitrary thin deletion

Suppose \(z\le C p^{1-\epsilon}\) for some fixed \(C>0,\ 0<\epsilon<1\). If deleting \(O(p^{1-\epsilon})\) logical edges leaves the terminals connected, there is a short simple terminal path avoiding the deleted edges. Indeed take the component of the terminals. Every newly missing incidence at a surviving site occurs at an endpoint of a deleted edge, allowing a further \(O(p^{1-\epsilon})\) damaged sites. Its expansion is still a true subgraph with terminal maximum at most p. If its shortest logical distance j were at least \(\delta p\) along a subsequence for any fixed \(\delta>0\), then its damage would be \(O_\delta(j^{1-\epsilon})\) and the [uncapped theorem](uncapped_logical.md) would force terminal maximum larger than p. This proves the claim, including the empty deletion. One must delete edges, not all incidences of an uncontrolled number of high-degree sites.

Let A be any short route and E any \(O(p^{1-\epsilon})\) of its edges. For **every** terminal route T, regardless of its logical length,
\[
                             d(E-T)=o(p).                       \tag{3}
\]
Delete \(E-T\). This leaves T and hence both terminals connected. Take a short route B in the resulting component. Since \(E-T\subseteq A\triangle B\), (2) gives (3). Quantifiers here are uniform over all the choices. Otherwise select choices witnessing a nonvanishing ratio and apply the same contradiction.

If two edge-disjoint logical terminal paths \(T_1,T_2\) exist, every edge of E is absent from at least one. Apply (3) twice:
\[
                      \boxed{\quad d(E)=o(p).\quad}              \tag{4}
\]
Thus at a genuine rigid opening no small list of edges on **any** short terminal route can support a positive fraction of the terminal maximum in minimum charges. The opening is 2-connected, since the completed simple skeleton is 3-connected before removing its marker.

An additional formulation uses room for one more allowed deletion. If every cut separating the terminals consists of at least three edges, then (4) holds after avoiding any single prescribed edge, since two edge-disjoint paths still exist. For an opening with exactly two terminal incidences at a pole this strengthened hypothesis usually fails; (4) itself uses only two.

## 3. The scale forced at bounded ratio

Suppose the damage hypothesis and the two paths of (4) are available. For every fixed \(0<\alpha<1\), a short route A satisfies
\[
                 \sum_{e\in A:\,p_e\ge p^\alpha} d_e=o(p).        \tag{5}
\]
Indeed the count is at most \(p^{1-\alpha}\), and one can decrease \(\epsilon\) to \(\min(\epsilon,\alpha)\) for (4). Equivalently for each such route there is a cutoff \(p^{o(1)}\) tending to infinity above which the total minimum charge is \(o(p)\), by diagonal choice.

If also \(p\le Rd\) at fixed R, the remaining edges cost at least \(p/R-o(p)\) in minimum sum. Thus the shortest logical distance j satisfies
\[
                           j=p^{1-o(1)},\qquad j=o(p).
\]
The lower assertion follows by retaining edges with \(p_e<p^\alpha\) for arbitrarily small fixed \(\alpha\). For every short route, at least a fixed positive fraction of p in minimum sum occurs on slots with
\[
                   d_e\longrightarrow\infty,\qquad
                    p_e\le4R d_e,\qquad
                    p_e\le p^{o(1)}.
\]
The small minima through a slowly growing cutoff cost \(o(p)\) since \(|A|=o(p)\). Terms with \(p_e>4R d_e\) cost at most \(p/(4R)\) by \(p(A)\le p\). All omitted terms in (5) cost \(o(p)\). In particular an effective bound \(j=O(p^{1-\alpha})\) for any fixed \(\alpha>0\) here would rule out bounded physical ratio at growing rigid openings. One cannot infer such a rate from the qualitative uncapped result.

## 4. A sharper specialization for minimizing charged ratios

Let \(\rho\) be the infimum of \((p_Y+1)/(d_Y+1)\) over all ordinary bodies below N, whenever nonempty. By the charged margin \(\rho>2\). In a sequence of rigid ordinary bodies with \(p\to\infty,\ p/d\to\rho\), for **every** short logical route A unpack its k raw occurrences with \(a_i,b_i\) as above and total true unit count r. Then
\[
       p-p(A)+\rho(d(A)-d)+\sum_i(b_i+1-\rho(a_i+1))
                    +(\rho-1)(k-r)=p-\rho d=o(p).
\]
Only the last summand on the left can be negative, and it is at least \(-(\rho-1)|A|\). Thus **both route extrema** agree with their global counterparts up to \(o(p)\), and the aggregate charged slack of the raw terms is \(o(p)\). For any subfamily E of the route's slots,
\[
                       p(E)\le \rho d(E)+o(p).
\]
Indeed the contribution of its raw terms above \(\rho\) costs at most the full nonnegative slack plus \((\rho-1)\) times the number of its raw terms minus its own unit count. This last difference is at most \(k-r+|A|\), by the join count on the complementary slots.

Consequently (5) now holds with true maxima instead. In particular, one can take \(\alpha=1/2\), fix the heavy terms arbitrarily, and sum the menus of the other slots by the explicit interval loss at \(\lceil\sqrt p\rceil\), costing \(o(p)\). The actual terminal menu contains a full integer interval with endpoints
\[
                              d+o(p),\qquad p-o(p).
\]
This does not assert that the endpoint losses are zero, or that a second disjoint route with the same properties is available.

All implications above are written deductions with the cited inputs. Neither the case of growing maximum-to-minimum ratio nor a uniform finite order cutoff is settled by this estimate.

# Genuine two-terminal supports from bounded folded tests

31 December 2026 UTC. A consequence of [the folded star cover](folded_star_cover.md) and [terminal-scale matching](terminal_scale_matching.md). This keeps the original unmerged contacts in the result. The proof uses no path lifting at an identified label.

## 1. The matching

Let N be the one-defect order minimum, allowing infinity. Fix an integer \(J\ge1\). There exist constants \(D,C,B\), depending only on J, with the following property. Assume \(N>B\). In a simple dyadic-free graph G of **any order** n, mark a set Z of z vertices including all sites below degree three. A candidate has the following data.

* A connected nonempty open set U with exactly two actual outside neighbors x,y.
* Its closed support \(U\cup\{x,y\}\) misses Z and has size at most D.
* In the subgraph retaining only edges at U on this support, a simple x,y path has more than J edges.

If a maximal family of candidates with disjoint closed supports has size t, then
\[
                                 n\le C z+C t .                  \tag{1}
\]
One can require minimality by inclusion of U in the candidate tests. In that version a smaller eligible U with the same avoidance and price requirements is prohibited even without the order bound. Without the hypothesis on N, an additional summand \(C n/N\) suffices with a change of C. A stronger form avoiding a separate size qualification in small graphs is to take \(B\) larger than the fixed comparison thresholds of the proof.

Use \(D=D_J,C_J\) of [the original result](terminal_scale_matching.md#1-fixed-price-matching-theorem), increasing both to at least one. Let \(Z'\) be Z plus all selected supports, so \(|Z'|\le z+D t\). No candidate with support off \(Z'\) remains. In the minimality version, if any ordinary candidate remains there, minimize inside it among nonempty choices satisfying the conditions. A smaller open set might have different outside neighbors, but all such neighbors stay within its original closed support. Consequently minimality on that support already implies the required minimality in G, including relative to Z. This also proves absence of ordinary candidates after selecting a maximal family of the minimal ones.

Take \(V_0\) fixed large enough that
\[
               C_* (1+5 C_J)V_0^{-\rho}<1/2
\]
for the constants of [the cover](folded_star_cover.md#1-statement). Take \(B\ge2V_0+D\). If \(n<V_0(1+|Z'|)\), then \(n\le2V_0 |Z'|\) unless \(|Z'|=0\), in which case the graph on fewer than \(V_0\) sites would already be an excluded one-defect witness. Assume \(n\ge V_0(1+|Z'|)\). Use the cover with parameter \(V_0\) and initial marks \(Z'\).

In each resulting nonempty test \(F_i\) use the full mark set \(E_i\). It includes every site below degree three. It is nonempty since \(|F_i|<N\). Pad to three sites when possible, treating smaller graphs directly. A candidate of the original matching theorem off these marks has its entire closed support unmarked. Every open incidence is therefore to another unmarked site, and all such edges are literal. Every unmarked site retains its degree and every incidence into Y would have gone to a marked site. Hence at the open sites the retained edges account for **all** original edges. Any new adjacency between the two outside poles in G would be immaterial. Thus the candidate is genuine in G and misses \(Z'\), impossible. This is the step where excluding the two poles from the marks matters.

The original matching theorem is applied only inside the individual test, at order below N. It gives \(|F_i|\le 5C_J |E_i|\) since the empty family is maximal there. Summing the orders and adding Y contradicts the choice of \(V_0\). This proves (1). For \(N\le B\) use the term \(C n/N\) trivially. In particular the bound with the added term does not itself give a finite obstruction at small N.

## 2. Prescribed lengths on actual supports

For any fixed r, increase J first by [the terminal run theorem](consecutive_linear.md) so that a full interior and maximum transit above J gives r consecutive transits whenever its order is licensed. Indeed the two poles are the only sites potentially below three and the order of the path union exceeds J. The closed support is bounded by D and \(D\le B\), so the test is licensed. Thus (1) gives linearly many disjoint actual supports for this fixed run, whenever \(Cz\le n/2\).

For example, in a two-connected block of a physical graph mark a designated cycle and all sites of the block below degree three. When their total number is small enough relative to the block, such a support misses the cycle entirely. Two disjoint first-hit links from the two contacts to that cycle give a private reserve on a new cycle of at least half the original length by [the placement argument](relative_circumference.md#3-placement-and-finish). This use also needs \(N>B\) for the chosen width. No single selected arm is required to pass through two of these supports.

## 3. Three external neighbors

Suppose every nonempty set avoiding an original mark set Z and leaving at least three sites in the complement has at least three distinct exterior neighbors. Pad Z to three where possible. Every unmarked singleton then has degree at least three. There is no candidate of §1 for \(J=1\), so at \(N>B(1)\)
\[
                              |G|\ll 1+|Z| .                    \tag{2}
\]
Without that numerical comparison one may add \(O(|G|/N)\) on the right. This extends [the embedded order result](embedded_loss.md) as an order-qualified bound at arbitrary ambient size, with a fixed finite lower cutoff on N. The threshold B has not been computed. If the test uses an ambient three-connected host and all stars off Z have been retained, any such unmarked set also has three different exterior neighbors by the same connectivity test in the host. There is no maximum-degree assumption in either use.

## 4. Logical marks and bounded maximum prices

Let X be a finite simple logical graph, its anchors marked at Z. Assume every nonempty unmarked set with at least three anchors in its complement has at least three distinct exterior neighbors in X. Each edge represents a connected physical slot joining its two distinct anchors, privately off its endpoints. Allow a single bare edge. Require that all internal vertices lie on simple pole-to-pole passages and are full in the slot, all unmarked anchors are full in the expansion, and the expanded graph G is simple and dyadic-free. Counts of marks below concern **logical** vertices. Suppose every slot has true maximum through price at most J.

Then, with \(N>B(J)\) from §1,
\[
                      |V(X)|\le |G|\le C'(J)(1+|Z|).             \tag{3}
\]
This needs no upper-order assumption on G itself or on the aggregate volume of a typical slot. If X has fewer than three anchors one may instead use one mark per anchor. In all cases pad to at least three anchors or mark all. These marks are the only sites below degree three that need be allowed in the expanded graph.

Indeed take a candidate U of §1 in G off the padded marks. Suppose it contains any anchor, and call the set of such anchors A. For each different exterior neighbor of A in X take one edge witnessing that adjacency and use a through passage in its slot. Its first step out of U reaches an exterior pole of U. Different chosen edges give different first outside vertices: a first exit at an exterior anchor is already the specified neighbor, and a first exit at a nonanchor is private to that slot. Thus A would have at most two distinct exterior neighbors in X, against hypothesis.

Otherwise U lies in the open part of one slot. Choose any of its sites and a simple slot traversal containing it. Both slot ends are outside U. The traversal has to enter and leave via the two different candidate poles and has no second visit to U. Replacing the piece between these two visits by any proper candidate passage still gives a simple traversal of the slot. In particular a candidate price above J is impossible. The empty packing in (1) now proves (3). Only at this last step was the transit cutoff J used.

The same proof works if a slot is allowed additional hanging parts, provided that **every** possible candidate avoiding both logical anchors still has its price bounded by J; the traversal assumption is a convenient sufficient condition. A hidden hanging component cannot be assumed to have that bound without a separate proof.

## 5. Bounded physical tests for unbounded actual slots

Keep the marked logical graph X and the genuine private geometry, now with no bound on any actual maximum. Let \(A_e\) be the actual through prices of each edge. Fix J. Allow deletion of an arbitrary list of edges, adding **both** ends of all deleted edges to the marks. Let Z′ denote the resulting marks.

For each remaining edge choose any comparison slot as in §4 of through maximum at most J, individually simple and dyadic-free, full off the poles. Use separate open vertices for these comparison slots, and write \(T_e\) for their through menus. In particular all comparison slots may just be single edges. Suppose for every oriented simple circuit of the remaining logical graph, **every** independent selection \(t_e\in T_e\) with dyadic sum admits actual independent choices in the \(A_e\) giving a dyadic sum. Then
\[
                           |V(X)|\le C_J'(1+|Z'|)                 \tag{4}
\]
when \(N>B(J)\). Indeed the comparison expansion is simple by privacy and logical simplicity. A cycle in it is internal to a slot or uses a simple logical cycle with one complete through path per used slot. Any such dyadic would lift to an actual forbidden cycle. The required three-outside-neighbor property survives for every set disjoint from Z′, since none of its incident edges was removed. Each unmarked anchor retains at least three logical neighbors, hence is full in the comparison expansion. Apply §4 to that expansion. We bound the number of anchors here, **not** the order of the original unbounded expansion.

Here is one sufficient arithmetic test, including the direction of use of an edge. Fix a power \(Q\ge1\), an integer \(d\ge1\) and a potential \(\phi_v\in\mathbb Z\) at each anchor. At each directed edge uv and every \(t\in T_{uv}\) suppose the actual menu contains
\[
     Qt+\phi_v-\phi_u + d [a_{uv}(t), b_{uv}(t)]_{\mathbb Z}.     \tag{5}
\]
Actual prices are positive. The intervals can be singletons and the two directions may use different actual prices. It suffices to require that on all directed simple circuits the sum of \(\max_t a_{uv}(t)\) is nonpositive and the sum of \(\min_t b_{uv}(t)\) is nonnegative. Then for each chosen list of comparison prices the integer correction indices sum to a full interval containing zero. The potentials telescope, so the actual sum can be taken exactly Q times the comparison sum. Only one direction on each edge was used. The two circuit inequalities may be checked by stronger sufficient vertex inequalities, for example \(\max_t a_{uv}(t)\le f_v-f_u\) and \(\min_t b_{uv}(t)\ge h_v-h_u\) at fixed f,h. No need to infer a graph lifting of virtual edges from single-site congestion.

In particular fixed J is compatible with unbounded comparison scales Q. Using only comparison edges, a common admissible actual power Q suffices, as do symmetric choices \(Q\pm(\phi_v-\phi_u)\) at each edge. More generally suppose every actual menu contains all the odd offsets \(Q\pm1\), and the unmarked data run on a bipartite graph. Using \(\phi=0,1\) on the two sides proves (4) even if Q itself were absent on every edge. For example the same condition applies to the subgraph after deleting a few offending edges and marking their incident anchors. Another direct version needs only \(Q\pm1\) at all edges on an **arbitrary** logical graph: the comparison dyadic has an even number of edges, so allocate the two signs equally. This last argument uses the actual even target and need not solve a potential system.

For a rigid opening at its two marker ends take those two ends as original marks. Every unmarked set with at least three anchors outside it has the required three distinct neighbors by the original simple three-connected skeleton; the omitted marker is incident only at marked sites. Thus for any family of such openings growing in anchor order, keeping the same fixed J, every valid certificate (5) on a remaining subgraph must discard edges incident to a positive fraction of the anchors. No such certificate for arbitrary real slot menus has been established.

[Finite controls](check_bounded_comparison.py) and the [receipt](check_bounded_comparison.txt) test the contact containment, price bound and telescoping identities on small examples. These tests do not evaluate the earlier matching constants.

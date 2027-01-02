# How far below one quarter can a large matching reach?

2 January 2027 UTC. [The four-link result](marker_four.md) gives an absolute cover above one quarter. The same geometry has a quantitative form **below** one quarter. The cut needed to expose the two common labels is bounded before comparing any physical prices. The spare gate-to-gate connection can itself be used to test a new approach.

## 1. Result

Work in a genuine strict ordinary opening with simple 3-connected completion T, marker \(e=ab\) at its trivalent ends, and opened graph G. Let p be the actual terminal maximum, and for an integer \(1\le t\le p\) use
\[
                F=\{f\in E(G):p_f\ge t\},\qquad
          d=(p-4t)_+,\qquad H=\ln(3+\ln(2p)).
\]
Here \(p_f\) is the through maximum of the entire genuine slot, with real joins. On the same comparison, graph and volume inputs as [the rooted layer theorem](rooted_layer.md#1-result) and [the marked count](marked_cost_only.md),
\[
        \boxed{\quad
          \ln(2+\tau(F))\ll\min\{1+d,\ \sqrt{1+d}+H^6\}.
                      \quad}                                     \tag{1}
\]
In particular for a matching of size k with \(\ln k/H^6\to\infty\), \(p-4t\gg\ln^2 k\). A matching of any fixed positive power of p therefore costs at least a squared logarithm in the deficit, while a fixed price deficit gives a constant cover independently of p. The one-center alternative is necessary, since a common center may have arbitrarily many incident designated links under the abstract graph hypotheses.

For \(4t>p\) use the finite cover in the cited result. When \(5t\le p\), use \(\ln(2+|T|)=O(\sqrt p)\) on the stated inputs, for example by [the logical volume step](whole_pole_charge.md#6-whole-graph-consequence-and-the-lower-gap) at path cap \(5p\), true price cap p and two original marks. This gives (1) since \(d\ge p/5\). We will work in the remaining range \(p/5<t\le p/4\).

## 2. Short ordinary paths after four different turns

Every path in T uses at most 25 marked edges, by the ten-cycle argument in [the marked theorem](marked_cost_only.md#1-statement). Thus we use fixed \(h=25\), with \(j,K\) absolute as there and the two poles included in \(S_0\). We need only bound A, the size of a family with a fixed pair of destinations y,z, disjoint open parts \(U_i\) and different gates \(u_i\) behind a common cut S. Each gate has a marked passage to either name in that part. Each can be charged at least t on either choice. If \(A\le5j+20\) there is nothing to prove.

As in [the order comparison](marker_four.md#2-the-two-approaches) discard at most \(3j\) parts to ensure that all used names D in S have at least four surviving inward incidences at different parts. Neither a nor b belongs to D. Let J be G without D and without all the surviving open parts. There are three mutually disjoint paths in J as in [the spare construction](marker_four.md#3-two-more-gates-disjoint-from-both-approaches). They go from a and b to different gates, and between two further gates. More generally for **every** such system the total number of edges on these three paths is at most d. Indeed the four prescribed turns complete one genuine marker passage in the order given there. All the marked maxima can be taken simultaneously. Every other edge costs at least one. This argument applies to paths in J passing unused gate sites, since no other open part occurs on these three paths. Each surviving open part outside D has only its own gate as an exit.

Fix one system, taking the spare path with no additional gates internally by trimming. The initial two paths may likewise be stopped at first gates in the construction of that system. Pay
\[
             Z=D\cup V(P_a)\cup V(P_b)\cup V(P_*),
                              \qquad |Z|\le j+d+3
\]
where \(P_*\) denotes the spare. Ignore target gates already in Z. The marker ends belong to Z. We show that in each component of \(T-Z\) with a remaining target there is one root from which **all** simple paths to those targets in this component have length through d.

* Suppose a target in this component can reach a paid path by a connection in J missing the three paths up to the last step. Take such a connection. Call the paid hit w and its predecessor the root. Any simple path from the root to a remaining gate of this component lies in J, since its ends are outside the retained open parts and an excursion inside one would repeat its only available gate. Keep the edge from w to the root and follow this new path. If w is on a primary path, keep its prefix from the corresponding start. If w is on the spare, keep the portion from one of the two old spare gates to w. In either case we have replaced one of the three paths, kept the other two untouched and obtained another legitimate four-turn test. Hence the root-to-target portion costs through d. This includes a possible last hit w at one of the original four gates.
* Otherwise choose any remaining gate as the root. To any other such gate, every simple path in the component is in J by the same single-exit argument. Use it in place of the entire spare path. The two unchanged primary paths are disjoint from the component, so again its price in links is through d.

The second rule also works in the first case for a bound on paths between gates alone. In fact one can always take **an arbitrary remaining gate** as root. The first rule provides the additional conclusion at entrances to the paid paths. The argument needs one fixed active pair of primary gate directions, not a low-cost bound on every unmarked path in the opening.

## 3. Two counts of remaining gates

For the second estimate in (1) put \(L=4p^2\), valid for X as in [the layer proof](rooted_layer.md#1-result). With Z as the actual deleted labels, \(T-Z\) on surviving anchors is a torso of \(X-Z\). Apply [the root count in the reduced graph](root_targets.md#starting-from-an-already-reduced-graph) at \(D_{\rm length}=\max(1,d)\). By §2 the number of remaining gates is at most
\[
                        |Z|\exp(O(\sqrt{1+d}+H^6)).
\]
Alternatively use just the deletion-count argument from [the phase estimates](shared_phase_sum.md#1-one-free-estimate). In each relevant component of \(T-Z\) take a depth-first tree from the stated root. Every target has depth at most d. Add all tree levels up to d simultaneously over the components, one level per round. Distinct nodes on a new level lie in different remaining components by ancestor comparability. The paid set therefore grows by at most a factor five per round by the component estimate. Through d the cost is at most \(|Z|5^{d+1}\). No physical price enters this count.

Add back at most \(3j+|Z|\) gates in either estimate. This bounds A. Use [the covering inequality](marked_cost_only.md#1-statement) with its **fixed** constants to get (1). The first part \(O(1+d)\) can use just the finite graph, transversal and strict order arguments. No logarithmic estimate on the physical volume of an individual slot is needed in either proof.

In particular on a sequence of strict openings with \(t\ge p/4-o(\ln^2 p)\), the entire layer is covered by \(p^{o(1)}\) sites. If its actual count is at least \(p^\alpha\), some vertex must be incident to \(p^{\alpha-o(1)}\) of these slots. This does not ensure such a vertex is on the longest logical route, and the count does not include a bound on that center's degree.

[Finite checks](quarter_loss_check.py) and [receipt](quarter_loss_check.txt) test both choices for replacing a path, the separate exposure of each gate and the order-free depth charge.

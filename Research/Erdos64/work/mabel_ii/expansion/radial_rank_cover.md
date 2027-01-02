# True-cycle covers of a binary quotient and the whole proper-price bill

2 January 2027 UTC. The global conclusion of [the weighted exterior proof](radial_exterior.md#6-removing-the-remaining-label-cost-in-the-whole-host) has a much shorter, stronger proof. It needs **no upper price ratio, no proper order guard on the regions and no assumptions on label count or expansion**. For one fixed threshold this recovers [the separated-class count](radial_uniform_cut.md#1-disjoint-sides). The new form allows arbitrary overlapping weighted cut systems at their **joint binary rank**. In the graphic case there is an integral family cover with three layers and a seven-layer fractional cover with denominator four.

## 1. Weighted charges on simple cycles

Let X be simple, dyadic-free and 2-connected of order \(n\le2N\) with z vertices below degree three. Use the [connected representative bound](expander_quotient_support.md#1-the-support-bound) at exponent \(0\le\delta\le1/4\) with its guarded inputs, allowing \(\delta=0\) under its trivial-path variant. Write \(p=1/(1-\delta)\) and \(q=p+1\). Let \(f_j\) be any finite list of nonzero binary linear functionals on the cycle space \(\mathcal C(X)\), of joint rank \(h\ge1\). Repetitions are allowed. There is a common physical subgraph H with
\[
               m=\#\text{cyclic edges of H}\ll
                B(h):= z+n^{1/q}\{h\ln(2+n/h)\}^{1-1/q}
\]
on which the joint image is preserved. When \(h>n\), use X itself, since X has \(O(n)\) edges by [the hereditary edge bound](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component).

Give edges arbitrary nonnegative tolls \(c_e\). Suppose nonnegative prices \(w_j\) obey, on **each simple cycle C**,
\[
                       \sum_{j:f_j(C)=1}w_j\le \sum_{e\in C}c_e .
\]
Then
\[
                \boxed{\displaystyle
                  \sum_j w_j\le\sum_{e\ {\rm cyclic\ in}\ H} c_e .}      \tag{1}
\]
In particular unit tolls give \(O(B(h))\). This is an upper bound by the actual toll on one common support, also bounded by the sum of the m largest edge tolls.

To see it, choose a uniform binary even set in H, and decompose it into edge-disjoint simple cycles of H by any fixed rule. Each functional is odd on the set with probability one half and in that event at least one constituent cycle is odd for it. Every cyclic edge occurs with probability one half, and every other edge with probability zero. Taking expected sums and multiplying by two proves (1).

Equivalently, the expected multiplicities of those **single physical cycles**, doubled, give a fractional cover of every demanded coordinate with edge congestion at most one and total length at most m. Some one edge-disjoint family sees at least one half the total weight of any given weighted list of demands. If the joint image contains the all-ones vector, a preimage of that vector covers every demand in one such family. This last condition is equivalent to absence of an odd-length zero relation among the \(f_j\), by binary orthogonality. The cover never claims that two coordinates witnessed by different cycles can be adjusted on a common circuit.

## 2. Cut packing inside the genuine regions

Use any family of pairwise edge-disjoint full open tests \(F_i\) as in [the internal rank proof](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component). Namely each \(Z_i\) is connected and all its actual X edges are included, with true external labels as their ends. Call the edges leaving \(Z_i\) its tokens. In each test take an arbitrary system of token subsets S, with a nonnegative price \(\lambda_{iS}\) at each. Keep only subsets for which the parity of the selected tokens is a nonzero functional on \(\mathcal C(X)\). For two different tokens e and g let
\[
        d_i(e,g)=2+\operatorname{dist}_{X[Z_i]}(x_e,x_g)
\]
where the x sites are the ordinary feet. They may coincide. Impose just the local packing constraints
\[
                  \sum_{S:\ |\{e,g\}\cap S|=1}
                                \lambda_{iS}\le d_i(e,g).              \tag{2}
\]
This includes pairs returning to the same external site. Split any genuine simple cycle at its crossings of the open graph. A subset with odd parity has a crossing section having just one end in that subset. Each such section is a simple ordinary route between its two actual tokens and pays at least their distance. Summing (2) therefore verifies (1) with unit toll. The resulting bound is
\[
                     \boxed{\sum_{i,S}\lambda_{iS}\ll B(h),}          \tag{3}
\]
where h is the joint rank of these parity functionals. For overlapping tests use nonnegative tolls allocated to local edge occurrences with summed payments per physical edge at most \(c_e\), and replace the right side of (2) by the corresponding minimum paid passage. The same proof gives (1). Thus (3) is also a finite linear program for the price of a given rank space.

## 3. Charges for all active labels, including class hierarchies

At i partition the tokens arbitrarily into nonempty classes. Call a class active if its parity is nonzero on \(\mathcal C(X)\). For a class C let \(d_{iC}\) be the least token distance from C to its complement. Ignore tests with only one class. Taking \(\lambda_{iC}=d_{iC}/2\) is feasible in (2), since only the two endpoint classes can separate two tokens. Thus
\[
               \boxed{\displaystyle
                     \sum_i\sum_{C\ {\rm active}}d_{iC}
                                      \ll B(h).}                     \tag{4}
\]
There is no common threshold requirement. For classes by true label x, activity means there is another edge at x towards the outside of \(Z_i\). Indeed two edges of X at x lie on a common simple cycle, by connectivity off x. With no outside edge the parity is always even. In the notation of [the exterior result](radial_exterior.md#1-statement), each such class pays at least \(D_i\), the true all-pairs proper minimum. Hence
\[
                   \sum_i |C_i|D_i\ll B(h),\qquad
                           h\le\sum_i |C_i|.
\]
On sublists nothing about activity in a given \(Z_i\) changes. In particular when \(z\le1\),
\[
                \sum_{D_i\ge t}|C_i|\ll n t^{-q}\ln^{q-1}(2t)
                          \quad(t\ge1)
\]
with none of the ratio or arity restrictions. This direct argument supersedes the extra hypotheses for the **global** conclusion of the weighted proof. It does not give the separate exterior cost \(\sigma(F)\) there.

One can price an entire hierarchy at once. For all outgoing edge tokens of one region, take the components of the graph linking tokens at distance at most t, for each \(t\ge0\). Give each class half the length of the threshold interval in which it occurs, stopping as soon as there is only one class. Ignore inactive classes. At a fixed pair e,g the per-unit sum is at most one and becomes zero at \(t=d_i(e,g)\) or earlier, proving (2). Thus half the integral of the number of active classes, summed over the regions, is at most the total cyclic support size. The rank needed is just that of the full token parities. This argument works equally with tokens grouped by their true label at threshold zero. When all nontrivial classes are active, the integral of the class count minus one up to the last merge equals the minimum spanning tree cost by [the elementary threshold calculation](radial_label_clusters.md#5-the-large-edges-of-a-proper-distance-spanning-tree).

## 4. An integral and a quarter-integral cover for a graph image

Suppose the image of the joint map is the binary cycle space of a multigraph J in the coordinates of its edges. Bridges have zero coordinate and can be dropped. This happens in particular if the nodes of J are connected disjoint parts partitioning X and, for each pair of parts, their edges are grouped into one or more nonempty bundles between those same parts. A coordinate is the parity on one bundle. Every physical even set maps to an even set by summing parities inside each part. Conversely choose one physical edge per selected bundle of a quotient even set. In each connected part pair the odd incidence sites and toggle paths joining them. The resulting physical edge set is even with exactly the required coordinates. All such vectors thus also have preimages in H.

Use the classical eight-flow theorem in its form giving three binary even sets covering every cyclic edge of J, as in [Chan, Theorem 10 and its proof](https://www.math.brown.edu/mchan2/cdc.pdf#page=5). Lift each set independently to H. For the seven nonzero binary combinations of these three preimages decompose each chosen even set into simple physical cycles. Each demand is odd in exactly four combinations, since its three initial bits form a nonzero vector. Each physical edge occurs in either zero or four combinations. Hence the following hold.

* Seven layers of edge-disjoint physical cycles, at weight \(1/4\) per occurrence, cover all active demands at edge congestion at most one. The total weighted length is at most m. At least one layer sees at least \(4/7\) of the weight of any nonnegative demand list.
* Any three combinations whose coefficient vectors form a basis see all demands. By uniformly averaging over such bases there are three layers with total toll at most \(12/7\) of the toll on the used physical support, with edge congestion at most three. Indeed each used edge occurs on average \(3\cdot4/7\) times. For unit toll this gives total length at most \(12m/7\). The best basis may depend on the chosen toll.

Both claims are also available with \(H=X\) without any numerical or dyadic hypothesis. The support estimate only saves on the physical size. No graph-flow assumption applies to an arbitrary list of binary tests outside this graph-image setting.

The \(4/7\) assertion refers to one of the **same seven** layers. If one may instead choose an additional layer, the [earlier odd-cut argument](../explicit_packing.md#2-dispersed-marks-between-connected-regions) gives \(2/3\) for any nonnegative demand weights. Delete the bridges of J and take the odd-degree sites in each remaining component. Every odd cut has size at least three, so by that T-join bound there is a correction of at most one third of the total weight. Its complement is even and has a preimage inside H. After decomposition the covered coordinates include the entire chosen even set. This preserves the old reward fraction **inside the smaller common physical support**. No bound of \(4/7\) on the expected toll of this separately chosen layer is claimed.

## 5. One concrete three-section selection test

On a finite connected graph with a set D of designated physical edges, contract the connected components after deleting D. Remove designated loops of this contraction and bundle all parallel designated edges between each remaining pair into one coordinate. Let J be the resulting **simple** graph on components. The graph-image argument above applies to the actual parities on these bundles. Each nonbridge bundle in J is an active demand.

In any one layer delete the constituent simple physical cycles whose projection is zero. Every remaining single cycle now contains **at least three** designated edges of distinct bundles. Indeed the projection of this one cycle is a nonempty even edge set of a simple graph, so it uses at least three edges. Every bundle charged as odd on the layer must still be odd on at least one retained physical cycle. In particular if r nonbridge bundles are singletons, an edge-disjoint family in H sees at least \(2r/3\) actual such edges with at least three designations on each cycle. More generally the weighted \(2/3\), seven-layer \(4/7\) and the two congestion conclusions apply to active bundles. For a nonsingleton bundle they guarantee the occurrence of a member, without prescribing which member.

For any nonnegative outside toll, the seven layers also have the following direct averaging use. Give each active bundle a benefit \(w_j\ge0\) and suppose
\[
               \sum_{j\ {\rm active}} w_j >
                    \sum_{e\ {\rm cyclic\ in}\ H} c_e .
\]
Some one retained physical simple cycle has benefit, counting just its odd bundles, strictly exceeding its actual toll. This follows by the quarter-integral cover, or by (1). For arithmetic applications take as D just one chosen comparable scale of sections, leaving all other edges to the actual outside toll. A benefit assigned to a nonsingleton bundle must be available at whichever actual member is used.

Replacing each designated edge on that cycle by a choice between its same two ends is legitimate when the given replacement interiors are private, pairwise disjoint and off all remaining vertices of the cycle. Under those hypotheses the three or more choices are simultaneous on one simple physical cycle. Neither an even set nor the union of several cycles is used as a substitute. Without privacy or a separately proved passage rule the projection implies only the stated occurrences.

This criterion can lose all demands if the remaining undistinguished graph is connected, if the quotient is a tree after bundling, or if most designated edges have become loops. In particular it makes no general assertion that an arbitrary matching yields many active bundles. It separates the common-cycle selection issue from the actual geometric cost of deleting enough other edges to expose such a quotient.

[Finite controls](radial_banks_check.py) and [receipt](radial_banks_check.txt) test 2,174 actual class-to-class transits, 6,842 even-set cut charges, 209 seven-layer covers and 1,314 physical cycles with at least three distinct designations. Run `python -B radial_banks_check.py` with NetworkX. These synthetic controls do not prove the uniform price inputs or the eight-flow theorem.

# Keeping signed connections from many child regions to one short outside path

2 January 2027 UTC. The price comparison is local. Only the graph on the chosen child with its actual contacts must have order strictly below N. The cut is obtained with an outside path of order comparable to the working scale even when its contact set is too large for [linear loss in label count](radial_cut_linear.md). The applications below use [the smaller power of that count at a prescribed cut](radial_cut_power.md), [the bounded central-ear transversal](expander_cut_torso.md) and their written dependencies.

## 1. A separation test

Use a connected open graph U with real label incidences to two disjoint lists L and B, keeping all the indicated incidences. Every label is used, and no edge between labels is part of this test F. A proper passage is simple with different label endpoints and nonempty open part wholly in U. Count z low sites in U, those of degree below three in F. Require F to have order strictly below the numerical one-defect threshold N. Require the common simple host containing F and the outside path below to be dyadic-free.

Fix \(R\ge1,\ m\ge1\), take \(D\to\infty,\ z=o(D)\) and suppose

* \(1\le |L|\le m\), and \(\varnothing\ne B\subseteq V(P)\) for a real path P of at most \(RD\) edges, disjoint from \(U\cup L\).
* All proper prices in F are at most \(RD\).

Take **any** proper path Q in F, a nonempty interval J of its ordinary sites and fixed \(\kappa>0\). If J has F-distance at least \(\kappa D\) from B, then
\[
 \boxed{\text{some }T\subseteq U,\quad |T|=o(D),\qquad
                   T\text{ meets every U path from J to a neighbor of B}.} \tag{1}
\]
The estimate is uniform, with constants depending on \(R,m,\kappa\) and the signed inputs only. T may meet either end of such a path. Distances use the whole F, with all label sites but without P. The ordinary sites of J need not be far from L.

Here are the details. We may reduce \(\kappa\) to at most \(1/10\). Suppose there are \(\Omega(D)\) disjoint paths as in (1). Use the [distant subset extraction](expander_cut_many.md#8-any-rail-and-any-distant-subset) only through the private branches, pruning and actual local price cap, before making any folds. Use the scale D and \(\theta=\gamma\kappa/10^5\), with \(0<\gamma\le1\) the [connected signed coefficient](label_detour.md#1-statement-and-price-input). This extraction uses the [central-ear lemma for an arbitrary rail](expander_cut_torso.md#1-statement), coloring the labels to put the two Q ends on opposite sides. The separation from B guarantees ordinary sites at distance at least \(\theta D\) from J on the disjoint paths. The conclusions are a bounded private \(S\subseteq U\), and \(\Omega(D)\) disjoint connected branches \(W_j\subseteq U\) missing Q and S. Each sees a label in B. Its only possible contacts are its ordinary base \(v_j\), S, L and B. The bases are different sites of U outside S and all the \(W_j\), at U-distance at most \(\theta D\) from J. The [local cap](expander_cut_many.md#3-all-local-prices-are-bounded-before-any-label-fold) on passages between these contacts through \(W_j\) is \(2RD\). Each open star in \(W_j\) is kept. Drop the \(o(D)\) branches with an original low site.

Put \(S'=S\cup L\), of bounded size. Use [the two types of distant-label tests](expander_cut_forest.md#2-separating-distant-labels-when-a-bounded-list-is-nearby), with distance measured in F. In detail,

* If \(W_j\) has an \(S'\) contact within \(\kappa D/3\) of J, place \(v_j\) in the open set with \(W_j\), using just edges incident with \(W_j\). Split the remaining contacts by their distances from J at a gap within \([\kappa D/3,2\kappa D/3]\) of length at least \(\kappa D/(3(1+|S'|))\). Give its left endpoint the near side and its right endpoint the far side. All B contacts are far. The transverse minimum is at least the gap by the distance inequality. The transverse maximum is at most \(4RD\), splitting at the extra open site \(v_j\) if visited.
* Otherwise keep \(W_j\) as the open set and \(v_j\) as the only near label. Its price to any other contact is at least \((\kappa/3-\theta)D\) and at most \(2RD\).

Keep a more numerous type. Every resulting test has strict order, at most one open low site and \(O_R(D)+O_{R,\kappa,m}(1)\) actual labels. Its transverse minimum is at least \(\rho D\) for fixed \(\rho>0\) chosen uniformly in the separator bound, using \(\rho=\kappa/3-\theta\) for the second type. Apply [the prescribed-cut theorem](radial_cut_power.md#1-result) at \(\alpha=1/2,\ \eta=\gamma\rho/(16R)\). For large D each branch thus supplies an actual proper interval between one near and one far label, of excess at least \(\gamma\rho D/2\). Its open support is private even if the base has become ordinary.

Partition P into boundedly many disjoint consecutive bins of diameter at most \(\gamma\rho D/4\). Classify a far end in \(S'\) by its identity, and a far end in B by its bin on P. At the first type classify near ends by their identity in \(S'\). Two records agreeing in both classes give a single physical cycle, joining the two far ends by the indicated short subpath of P or the trivial path. Indeed if the far ends are in \(S'\) they are the same and different from the common near end. The total interval excess exceeds the connector cost. This forces a dyadic.

At the second type, join each base to J by a shortest U path. None visits a retained \(W_j\), since it would need to repeat the sole base or pass an S contact farther than \(\kappa D/3\) from J. The paths avoid all possible far ends. Group their feet in bins of span at most \(\theta D\) along J. Two records with the same foot bin and far class have a simple connection between the bases off both branches, avoiding both far ends, of length at most \(3\theta D\). Use the approaches and the intervening J portion and erase loops. The other connector, when nontrivial, lies on P and is disjoint. The total cost is at most \(3\theta D+\gamma\rho D/4<\gamma\rho D\). Again the two independently adjustable passages close to a simple cycle with a dyadic price. There are boundedly many classes in either type, so the required pair exists. This proves the disjoint path bound and hence (1) by vertex Menger.

## 2. Serving every remote label by disjoint clusters

In the same setting suppose any two distinct sites of L are at F-distance at least D. This condition is empty at a singleton. Fix \(0<c<1/3\). Call \(x\in L\) remote if \(d_F(x,B)\ge cD\). Then for some \(a>0\) and all \(D\ge D_0\) and \(z\le a D\), with constants depending on \(R,m,c\) and the price inputs, one can group all remote labels as follows.

* Each group has one assigned real contact \(b\in B\). For every two different sites among the group's labels and b, one can choose a true simple route between them, with fixed visits to **all** label sites and with private variable sections having integer interval choices. The route's value, the sum of interval excesses \(u-2l\) less the fixed cost, is at least \(\gamma cD/2\). Only b can be used on P, as an end. One such route is required per group.
* The U supports allocated to different groups are disjoint. A label appearing in a fixed position of some route might be used elsewhere in a different test. No variable section has a variable visit to any label.

It suffices to prove this along every sequence with \(D\to\infty,\ z=o(D)\). Otherwise use failures at \(D\ge j,\ z\le D/j\). In particular we can choose all the constants below with m fixed before choosing the asymptotic tolerance.

From each remote label x take a shortest path \(Q_x\) in F to B. It visits at most m sites of L, possibly including additional labels, and has length at most \(RD\), since some proper passage from x to B exists by connectivity in U. Use a small fixed \(\kappa>0\), to be determined below, less than \(c/4\). Keep the prefix ending at distance \(\lceil\kappa D\rceil\) along the path before its B end. Every site on it has F-distance at least \(\kappa D\) to B by shortestness. Split each \(Q_x\) at the labels visited into proper paths. On each such path apply (1) to the nonempty ordinary interval of the kept prefix, when there is one. This costs a total cut \(T\subseteq U\) of size \(o(D)\) for all the paths, since m is bounded.

In \(U-T\) keep all components containing ordinary sites of these prefixes, restore T, and restore the labels in L with their available incidences. Use no site of B yet. Every ordinary site kept outside T has its entire open star and has no B incidence, by (1). All the prefixes are present. Now restore **every** remaining ordinary site and every remaining L site of the finitely many \(Q_x\). Stop just before B. Use the subgraph induced on the resulting sites by F. There are at most
\[
                  z+|T|+m\lceil\kappa D\rceil +m              \tag{2}
\]
low sites, charging the entire added part at its full order. Thus no disjointness is required of these short last parts.

Take the connected components of this retained graph containing remote labels, each as one group with the remote labels it contains. In each choose just **one** final edge to B from one of the \(Q_x\) ending out of this component, and adjoin that edge with its B site as a leaf. Such an edge exists because every \(Q_x\) is present up to its final edge. Different groups may choose the same B site. This is a selection of separate connected tests, each with the B site as a leaf in its own test. They have the asserted disjoint U supports.

## 3. The value at any requested pair

In one group fix two requested endpoints. Let r be its total low count, at most (2) plus one. The maximum cost of a simple path between the endpoints is at most \(mRD\), since dividing at L visits and the possible B end gives at most m proper passages of F. The minimum d is at least \(cD\). As in [the fixed visits proof](label_forest.md#2-a-route-with-fixed-behavior-at-every-label), in the block chain between the endpoints fix a shortest path and freeze every block containing a label, including both endpoint labels. This costs at most \(2(m+1)\) frozen blocks. All other consecutive runs of blocks supply separate variable passages off the labels. Equivalently one can split the chain at the labels even at a cutvertex.

For any one block or run restricted to its actual edges the low count is at most \(2r+2\). Every hanging part beyond an omitted incident edge attaches at a single joint and must contain a low site away from that joint. Otherwise retaining the part with its joint, pruning the joint if a leaf, gives a forbidden strict one-defect comparison. Different joints have different such charges. Also every single passage through a block or run extends with the other portions of the chosen path, so its maximum is at most \(mRD\). All tests are physical subgraphs of F of strict order.

Consequently the [guarded arbitrary-terminal estimate](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) on nonbridges bounds the total frozen shortest cost at each fixed \(\nu>0\) by
\[
                   O_{m,R}(\nu D)+O_{m,\nu}(1+r).
\]
A bridge costs one. The [connected signed bound](label_detour.md#1-statement-and-price-input) on each remaining run gives interval excess at least \(\gamma\) times its shortest length less \(\nu m R D+O_\nu(1+r)\). The exact chain gives independent options, with no label visit inside a variable run. In total the value is at least
\[
                   \gamma d-O_{m,R}(\nu D)-O_{m,\nu}(1+r).
\]
First choose \(\nu\) small for \(m,R,c\), then \(\kappa\) small enough for (2) at these fixed coefficients. Finally take D large, using the \(o(D)\) terms for that fixed \(\kappa\). The value is at least \(\gamma cD/2\). This proves the assertion of §2.

The construction allows different routes for different requests in a group. Its [use in the incidence bound](radial_incidence.md) makes at most one request per group on the projected simple circuit, before any lifting through shared labels.

[Finite geometry and arithmetic controls](radial_incidence_check.py) and [receipt](radial_incidence_check.txt) cover 18,011 proper passages, 1,288 ancestor price comparisons, 2,768 whole subtree tests, 2,928 retained paths and 1,500 rank checks. Run `python -B radial_incidence_check.py` with NetworkX. The synthetic graphs test local interfaces. They do not verify the uniform signed constants.

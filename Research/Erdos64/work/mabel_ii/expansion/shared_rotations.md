# Preserving many adjustable star paths on one subcubic tree

1 January 2027 UTC. This develops the [fixed spanning tree](shared_pairing.md#uniformity-at-the-ordinary-minimum-including-larger-order-than-n) and the [first adjustable-return family](shared_activation.md#6-genuine-closures-at-one-y-and-the-moment-estimate). It gives a simultaneous tree containing prescribed private returns, exact independent parity choices at their positions, a price bound on **every path** of a resulting tree and a physical obstruction to short connections between the selected returns.

## 1. Simultaneous extension

At either 2-connected order minimum G, fix a site y and put \(F=G-y,\ T=N_G(y)\). Suppose \(P_1,\ldots,P_k\) are vertex-disjoint simple paths in F, each joining two different members of T with no other T site internally. There is a single spanning tree of F containing all the \(P_i\), of maximum degree three even after adding one designated leaf at each T site. Each leaf edge represents its original incidence to y.

Indeed if \(k\ge2\), take a shortest connection in F between two distinct paths of the list. It hits neither elsewhere and misses every other path, by minimality of the length over the entire list. Start with those two paths and the connection. The two attachments obey the degree bounds. An internal site of a prescribed path has two path edges and no reserved leaf. An end has one path edge and one reserved leaf. The joining path can itself pass other T sites, keeping their leaves. At least four different neighbors of y are now in the tree.

Grow by one edge to an outside site while respecting all reservations. Whenever an unused prescribed path is first hit, include that entire path immediately. It is disjoint from the previous tree, and its first hit again has room, regardless of which site was hit. If growth stops while a site remains outside, every site seeing an omitted vertex already has three retained incidences, with the leaf edges counted as real spokes. The other retained sites have full G-stars in the induced graph on the tree sites and y. Restoring y therefore gives a strictly smaller example in the original comparison class, which is impossible. With one prescribed path use the [one-path version](shared_pairing.md#uniformity-at-the-ordinary-minimum-including-larger-order-than-n) bringing a third terminal if needed. With no paths the original statement applies. At the one-defect minimum with y the bivalent its two neighbors already suffice. At an ordinary cutvertex use the two lobes separately for paths in them.

## 2. Traversals in the tree of selected edges

Suppose a connected two-port body \(W_i\) off y with full internal stars lies on each prescribed path, traversed from one port to the other. Require the \(W_i\) disjoint, with only those ports as possible contacts with the rest of G. Require also that neither path end lies internally in its body. This setting always applies to the first family of [the adjustable-return proof](shared_activation.md#3-actual-traversal-and-disjoint-substitutions). Trim each path on either side of its W traversal at the first T site. No internal W site can see y. Thus no adjustment in W is lost. The two chosen spokes may change under this trimming.

Use the tree from §1 with the leaf edges included. On each \(P_i\) select one edge \(e_i\) of the W traversal incident with a nonport. In this application we use a traversal with such an edge. Let J be the tree obtained by contracting each component after removing the k selected edges to one node and restoring the k edges between the corresponding nodes. It has \(k+1\) nodes. Every node contains a designated leaf when \(k\ge1\). Indeed at each end of its incident \(e_i\), the rest of \(P_i\) on that side reaches one of its own designated leaves with no other \(e_j\) in the way. Those two leaves for each i are distinct across all i.

For any two nodes, choose a designated leaf in each. Their tree path, closed at y, is one simple physical cycle. Its selected edges are **exactly** the edges of the indicated simple J path. If it uses \(e_i\), it traverses \(W_i\) between its two ports. The route is the same as on \(P_i\), by uniqueness in the tree. A leaf path entering any open W site must traverse W completely and use that same tree route. Thus any combination of variable passages at the selected W bodies on this path is genuine on the one physical cycle. There is no restriction on where the rest of the tree branches inside the W bodies.

For a simultaneous version take an arbitrary edge set Q of J, even a disconnected set. At every odd-degree node of Q choose **one** of its designated leaves and select no others. Their total number is even. Pair in the subcubic tree by retaining the edges that split the chosen leaves oddly. This gives vertex-disjoint paths before closing at y. The selected edges used by this family are precisely Q by the parity identity on each tree cut. A used body is private across all the paths, since no other path can meet its ports or enter the open part. The family is therefore simultaneously adjustable, with each of its cycles using exactly its own assigned sections. This asserts a **family** for general Q. For one J path choose its two node-end leaves to get one cycle.

There is another useful prescription. Select one of the two own leaves for each of an even number of indices, and fix any assignment of zero or two leaves on the remaining indices. On each one-leaf index we can prescribe independently whether its \(e_i\) is to occur. Exchanging the two leaves available there toggles exactly its own selected edge, since its own path meets no other selected edge. Pair once after all toggles. This does not prescribe which two leaves are paired along any one resulting cycle.

## 3. A toll on every tree path

Fix a price threshold and take an integer r sufficiently large. Suppose each selected traversal in \(W_i\) has r independent copies of the same ordinary body with maximum true through price \(p_i\) and minimum \(d_i\), with the type allowed to depend on i. Use the comparisons of [the repeated-section inequality](../repeated_sections.md#5-cost-and-limits-of-the-packing). For absolute constants \(\beta,\gamma>0\) the size minus one of the individual menu is at least \(\beta p_i\), it has a unit change and \(p_i-2d_i\ge 2+\gamma p_i\). By the integer interpolation there, the r-fold sum contains every integer between \(r d_i+C p_i\) and \(r p_i-C p_i\), with a fixed integer \(C\ge1\) large enough. Take \(r\ge 6C/\gamma+2\), increasing it to meet the interpolation threshold as well.

For **any** nonempty simple J path use the terminal choices of §2. Let l be the remaining physical length of its corresponding y-cycle outside the selected copies. Actual joins and all other traversals remain fixed. The displayed intervals add on this one cycle, so their translated interval must have negative upper-minus-twice-lower. Otherwise its lower end at least three and its width would force a dyadic. Consequently, writing i for the J path edges,
\[
                l>\sum_i(r(p_i-2d_i)-3C p_i)
                            \ge 2r\,|E(\mathrm{path})|
                                      +\tfrac12\gamma r\sum_i p_i.
\]
This can be tested with different terminal leaf choices on the same J path. There is no multiplication of an ambient cost by all possible leaf pairs. For each Q of §2 one may add the inequalities on just its disjoint passages, paying the bare portion of the actual tree at most once. The substituted passages of the W's there use the same fixed exteriors as the prescribed tree paths.

## 4. Stations on power lengths and actual exterior exclusions

Take one of the original disjoint \(P_i\) and close it at y, choosing the longer member of a unit pair in each of its r copies and fixing the rest of that traversal. The initial paths in §1 can be fixed to these choices. Write b for the resulting physical cycle length and D for the largest dyadic below b, with r large enough that \(b>4\). Then \(D<b<2D\). From one of the two directions out of y, the first D edges contain at least \(\lfloor r/2\rfloor\) complete variable sections. Indeed at most one is split by the halfway point of the cycle, and either closed half has length less than D. Use this D-edge path as an arm to a station x. Its price set includes
\[
                  [D-\lfloor r/2\rfloor,\ D]_{\mathbb Z}.
\]
In particular every reduction in this range is made **before** reaching x without changing it. Include all the used alternatives in the protected support of this arm.

Take two stations \(x_i,x_j\) with arms at \(D_i,D_j\) disjoint except at y, including all protected alternatives. For any simple connecting path between them avoiding the two protected supports except for its indicated ends, of length d, necessarily
\[
         d\ \notin\
          [\,|D_i-D_j|,\ |D_i-D_j|+2\lfloor r/2\rfloor\,] .
\]
Otherwise the two arms and the connector can be adjusted to exactly \(2\max(D_i,D_j)\). This would be one simple forbidden cycle. For equal D this excludes all positive such lengths through \(2\lfloor r/2\rfloor\). It does not assert the same lower bound on unrestricted host distance. In particular a connection through y, the opposite entrance of a protected section, or another site of the reserved arms is not a permissible input to this test.

The uncharged alternatives are still relevant. The first activation family can be sparse if the same second label supports many returns. Also a tree with many selected edges can have most of them in leaf branches. No lower bound on the number in one prescribed simple J path follows just from their count.

## 5. A linear-hub control with many adjustable turns

For any fixed integer \(r\ge1\), the bare geometry of the tree and even \(2r\) separate unit changes on **every** cycle through y do not suffice. Take a complete binary tree of height \(h\ge2\) with all edges replaced by chains of one common power length K. Add one common vertex y. From each of the \(2^h\) original leaves add a path of length \(b=2r+2\) to y, with separate interiors. On the first \(b-1\) edges of each path choose r nonconsecutive edges including the last of those \(b-1\) edges. Keep each chosen edge and add one new two-edge alternative. For instance choose the edges in positions \(1,3,\ldots,2r-3,2r+1\), using just the last for \(r=1\). Take \(K>b+r\).

The only high site is y and its neighbors are cubic. All cycles avoiding y are triangles. A cycle through y uses two different arms and the unique underlying tree path between their original leaves. It has one of the lengths
\[
                       2Kj+2b+i,\qquad
                   1\le j\le h,\quad 0\le i\le2r .
\]
All these choices occur independently along that path. The value exceeds \(2K\) and is nonzero modulo \(2K\), so it cannot be a power. The graph is 2-connected. Deleting y leaves the connected tree with its triangle alternatives. After deleting any base tree site the surviving branches lead to other original leaves or to the arm at the deleted site. After an internal deletion on an arm its remaining pieces reach either y or the tree, and the tree has another arm. An added alternative vertex can simply be dropped. A spanning tree off y with the terminal leaves attached is subcubic by taking the longer option in every triangle. The order is \(O_r(2^h)\), so the center has linear degree at every fixed r.

This is **not** an instance of the full-star hypotheses. Many ordinary sites are bivalent, the switches are individual triangles, and no large two-terminal body is supplied. In particular the order of a switch cannot simply be interpreted as its excess over twice its minimum.

[Finite controls](shared_rotations_check.py) and [receipt](shared_rotations_check.txt) exercise 236 extensions including 611 first hits, 276 arbitrary gate masks and 276 endpoint prescriptions. The \(r=2,\ K=16\) controls enumerate all cycles through height four. Run `python -B shared_rotations_check.py` here.

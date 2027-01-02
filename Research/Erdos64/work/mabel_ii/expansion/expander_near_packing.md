# A packing bound in the deficit from the longest path

2 January 2027 UTC. The [three-path gain](expander_three_paths.md) survives arbitrary vertex deletions in a weaker form. Some deleted vertices may be common hubs of unbounded degree. We charge their number once. We use [the simultaneous cut calculation](radial_relative_volume.md#2-blocks-across-many-components), and the [small block-tree and skeleton counts](shared_fan_packing.md#2-a-linear-payment-for-lost-sites-in-a-bounded-degree-graph) before any use of a degree bound.

## 1. Result

Use the logical graph G of [the volume calculation](expander_light_volume.md#1-statement), with physical order through \(2N\) and the strict one-defect comparison below N. Thus each slot is genuine with all internal stars full and maximum through B. The graph G lies in a simple 3-connected R. Take a nonempty S covering every vertex of G that lost any R incidence. Allow additional sites in S.

Take arbitrary real edge weights at least one on \(G-S\). These weights need not be the slot prices. Write L for an upper bound on the weight of any simple path entirely in \(G-S\), with \(L\ge2\). Take \(15L/16<t\le L\), put \(K=2+L+\ln(2+B)\), and let \(\nu_t\) be the largest number of pairwise vertex-disjoint simple paths in this deletion, each of weight at least t. Then
\[
        \boxed{\quad
         \nu_t\ \le\ |S|\exp\!\big(O(\ln K+\sqrt{(L-t)\ln K})\big).
                         \quad}                             \tag{1}
\]
In particular with polynomially bounded logarithmic slot prices the packing of paths within \(O(\log L)\) of the maximum costs only \(|S| L^{O(1)}\). For a graph with no defects and no deletion we can use [the stronger direct bound](expander_three_paths.md#1-a-constant-gain) of two. After any further deletion the comparison length for (1) can be reset to the actual longest surviving path.

## 2. Why one light side costs only polynomially many paths

For any current cut \(S'\supseteq S\) of at least three sites and a block tree rooted at an entrance in a component of \(G-S'\), use [the light convention](expander_light_volume.md#2-rooting-after-an-arbitrary-payment). Let U be an open light side attached at a joint v. There are at most two edges from U to \(S'\), and no other exit except at v. The graph J on \(U\cup\{v\}\), with all edges meeting U there, is contained in \(G-S\). Mark v and the sites in U receiving the two possible incidences from \(S'\). Every nonempty set off the marks has at least three different neighbors outside it in J: all its R incidences are present, and at least three vertices remain outside it in the ambient R. There are at most three marks.

The number of blocks of J and the total number of nodes of their reduced trees of skeletons are \(O((L+1)^2)\) by the following argument of [the terminal fan proof](shared_fan_packing.md#2-a-linear-payment-for-lost-sites-in-a-bounded-degree-graph).

* Every leaf block in a nontrivial block tree has a mark off its attaching site. Each block-tree chain has at most L blocks by using a simple path between its ends. Thus there are \(O(L+1)\) blocks. Count all sites where two blocks meet as additional marks in every block using them. The sum of the enlarged mark counts over the blocks is \(O(L+1)\) by the tree identity.
* A nonbridge block A has the ordinary reduced tree of skeletons. If nontrivial, every leaf has an A mark off the incoming pair. The open side otherwise would have at most two exterior neighbors in J and no mark. Every chain of nodes has at most \(2L+2\) nodes. Indeed take a true edge at either endpoint leaf of a maximal chain. A cycle of A through these two edges traverses every intervening occurrence from its one indicated slot to the other.

   Except in a bundle, each intermediate node requires at least one further edge on this cycle, disjoint in expenditure across nodes. There are no adjacent bundles. Thus the node bound follows from the mark count times the chain bound, adding one per trivial tree. Polygon orders are at most \(L+1\) by lifting. These are logical statements in J before any slot prices are used.

Discard paths in our disjoint family that hit joints or any of the separating pairs of these trees. This loses at most \(O((L+1)^2)\). Among paths lying in the side the rest each belong to one node, with literal J edges. Bundles and bridges can be paid trivially, and even all polygon sites together cost \(O((L+1)^3)\).

For a rigid node assign the true weights of its J edges and to every virtual edge assign the weight along one fixed through path in J. The different realizations are private. The maximum path weight in this **simple 3-connected** node is at most L because of these actual lifts. Thus at most two retained paths can use this node by the [three-path result](expander_three_paths.md#1-a-constant-gain), since \((16/15)t>L\). The bound on the number of paths inside one such side is therefore \(O((1+L)^3)\). We have not assumed that any surviving component in a deletion is still 3-connected.

## 3. One threshold, starting and ending on paid paths

Fix a disjoint family. Preserve individual paths exactly until they are counted or first cut. We may first pad S to three sites, losing at most two paths. In each initial component of \(G-S\) containing paths choose one \(P_0\) of them and add its whole vertex set to the current cut, paying that path. The cost is \(O(|S|(1+L))\) sites total by the [component bound even at order through twice the comparison](expander_light_volume.md#5-allowances). In every remaining component there that still has a path choose an entrance x reached by one step from \(P_0\). Approach this entrance by the longer portion of \(P_0\) and that step. This gives a simple initial path of weight at least \(t/2\).

Use an integer threshold \(r\ge3\), counting the circumference in edges. In a current list of entire components at a cut \(S'\) of size s keep, for each component with a remaining path, an individual simple approach inside \(G-S\) to an entrance there, with all its preceding sites in the cut. The following charges apply simultaneously across the whole list.

1. The heavy blocks number at most \(s K^{O(1)}\). Apply [the two projections](radial_relative_volume.md#2-blocks-across-many-components) in the logical notation. At minimal heavy sides set aside the boundedly many with physical open order at least \(N/4\), counting the expansions into the contacts. These open sets are disjoint. Keep one side per different entrance and merge the actual \(S'\) labels separately on each side. Their closures with the entrances are disjoint off \(S'\). The merged site has three incident edges before simplification. A duplicate or the strict one-defect comparison gives a true power path between different labels, allowing a possible leaf at the entrance to be pruned first. Its price is through \((L+2)B\), since the open logical part is in \(G-S\) and whole private slots are used. At each power these paths project simply and dyadic-freely by lifting, so there are \(O(s\ln(2+LB))\) different entrances. Repeat, now including the distinct entrances themselves as labels. The open tests are disjoint even at repeated entrances since each such entrance is now a label. This costs \(O(s\ln^2(2+LB))\) minimal heavy sides. If a label list reaches \(N/4\) the same required polynomial bound follows by the ambient order instead. Block depth is through L.
2. Select all **first heavy blocks** of circumference at least r. The total order of earlier heavy blocks and those on branches reaching no such threshold is \(sK^{O(1)}C^r\) by [the simultaneous treedepth calculation](radial_relative_volume.md#2-blocks-across-many-components). The calculation only needs the component count at the present and enlarged cuts. Light sides contain no heavy descendants.

3. Pay paths that hit these earlier heavy blocks or the component entrances. For counting only, put those sites aside. Every remaining maximal light side outside the selected open sides is an entire component off this enlarged cut. Thus their number is at most \(sK^{O(1)}C^r\). By §2 we can pay every path wholly inside one of them for the same type of bound. Any other path not within a selected open side must hit a site already charged. The enlarged cut here is temporary.
4. Use the [common cut](radial_relative_volume.md#3-the-first-blocks-reaching-their-thresholds) on the selected heavy blocks. For each one add to \(S'\) a path from the entrance of its component to the entrance of that block, a cycle of length at least r and two disjoint first approaches within that block, with immediate arrival allowed. The new cut costs at most \(sK^{O(1)}\) sites. Pay all paths hitting them. In each remaining component of a selected open side there is a new entrance with its own approach extended by at least \(r/2\) edges and hence at least that weight. In fact a block remainder sees two different sites of the selected material, and a descendant side attached at a removed nonentrance site sees that site. Reach the desired site using the longer arc of the cycle. The connectors to other selected blocks never visit a selected open side, so no other deletion prevents this access. All earlier sites in such an extension remain in the new cut.

The credits now bound the number of advancing rounds by the **deficit**, not by L. At any live component the entrance can reach one of its still uncut t-paths. Stop at the first hit and then follow the longer portion of the path. This supplies an additional \(t/2\) in weight, since the cut does not meet that path and the existing approach has no site in the component except its end. With j previous advances this is a genuine simple path in \(G-S\) of weight at least
\[
                             t+jr/2.
\]
Thus \(j\le2(L-t)/r\). The two half-weight payments use different paths of the original disjoint family.

The cut size grows by a polynomial in K each advancing round. The number of paths counted at that round is at most its current size times \(K^{O(1)}C^r\). Summing those bounds gives
\[
              \ln(1+\nu_t/|S|)
               \ll \bigl(1+(L-t)/r\bigr)\ln K+r.
\]
Use \(r=3+\lceil\sqrt{(L-t)\ln K}\rceil\) to obtain (1). The case of a zero deficit is included.

This does not supply the same bound at arbitrarily small t. In particular the step paying the light sides at polynomial cost in K used the strict ratio \(t/L>15/16\). A direct volume iteration restarting at a smaller t must pay for all newly cut sites.

## 4. A bound independent of the price scale at bounded deficit

In fact under just the component bound
\[
                c(G-S')\le C|S'|\qquad(S'\supseteq S)
\]
for S nonempty, any edge weights at least one and \(0<t\le L\) give
\[
                 \nu_t \ll_C |S|(1+L-t)(1+C)^{L-t+2}.            \tag{2}
\]
No three-connectivity is used here. The same applies directly in an arbitrary physical graph on the [component inputs](radial_path_volume.md#2-counting-components-and-large-blocks). In particular the packing at bounded deficit is linear in the size of the cut, regardless of how large L and B are.

Write \(d=L-t\). In each component with selected paths keep a first \(P_0\), of weight w. Mark only its sites with weight coordinates in
\[
                  [\,w-(L-t/2),\ L-t/2\,] .
\]
This interval has length at most \(2d\), hence contains at most \(2d+1\) vertices. Every connection from another selected path that stops at first contact on \(P_0\) has that contact marked. Indeed start the connection at its last visit to the other path. Extend by the longer parts on both paths. The other path adds at least \(t/2\), so neither part of \(P_0\) can exceed \(L-t/2\). Consequently on deleting only the marked positions every component with remaining targets avoids **the whole** of \(P_0\). It can be approached from that path by an edge, paying at least \(t/2\) as before.

At each subsequent round add just the current entrance per live component. All children still having a target entirely off the enlarged cut can be entered by a single step from that entrance. Pay for paths intersected, one per new vertex at most. Although the unpaid part of \(P_0\) has not been deleted, it is outside every live component of its history. Thus the same first-hit argument with the two halves permits at most \(1+\lfloor d\rfloor\) rounds.

Initially the cut order including the new marks is \(O_C(|S|(1+d))\). Each round increases it by a factor at most \(1+C\). Including the initial count of first paths, this proves (2). In the powered bound (1), unlike here, we use the small factor from the choice of each additional *large* block before charging the order of the others.

[The finite check](expander_near_packing_check.py) tests weighted coordinates, first-hit payments, simultaneous cut rounds and a small-order support bound in two-connected pieces. [Receipt](expander_near_packing_check.txt).

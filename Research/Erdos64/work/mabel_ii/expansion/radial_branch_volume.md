# An almost squared-logarithm path lower at every physical loss ratio

2 January 2027 UTC. Combine [the one-node volume theorem](expander_light_volume.md) with the [common cut argument](radial_relative_volume.md). A separate issue is the number of nested ordinary bodies. At a split with two large children the three-edge obstruction itself supplies a crossing **through the sibling** on the way down. This pays all such choices on one actual path with a free end. No sum of all jumps across a two-contact decomposition is assumed realizable.

## 1. Result

Let G be finite simple dyadic-free of order \(n\le2N\), with the one-defect comparison valid strictly below N. Let S be a nonempty set containing every site of degree below three. Let L bound the number of edges of every simple path of \(G-S\), using \(L\ge2\). There is an absolute coefficient C such that
\[
         \boxed{\qquad n\le |S|\exp(C\sqrt{L\ln(2L)}).\qquad}       \tag{1}
\]
The exponent has **no** degree, exterior order or vertex-exposure multiplicity term. The paths bounded by L are internal to the remaining graph. The proof uses the [ordinary physical decomposition](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), the three-edge criterion, the logical volume theorem with its finite graph inputs, and the treedepth and cut estimates in [the relative proof](radial_relative_volume.md#2-blocks-across-many-components).

In particular every open set U with z original low sites and b distinct outside neighbors has a simple path wholly inside it of length at least
\[
                       c\frac{\ln^2 t}{\ln\ln t},
                \qquad t=|U|/(1+z+b)\to\infty .                   \tag{2}
\]
Apply (1) with those neighbors restored and included in S with the lows, padding by one if necessary. If \(L\ge\ln^2 t\) there is nothing to prove, otherwise \(\ln(2L)=O(\ln\ln t)\) for the actual maximum. At both physical minima this gives \(\Omega(\ln^2 n/\ln\ln n)\) for the longest path. The lower does not contradict the [subpower upper](four_landings.md#4-consequence-at-the-physical-minima).

## 2. Large children on a physical ray

Use a strict ordinary body B with two bivalent ports and full stars at every other site. Write \(p(B)\) for its maximum simple port-to-port price. Its children are the individual ordinary **raw** factors in the serial slots of its opening. These are the genuine rooted expansions, retaining real unit joins and the identifications. Each child belongs to a particular slot. A logical route through that slot accepts a maximizing passage in every one of its raw factors simultaneously. A nonmarker slot belongs to a terminal route by 2-connectivity of the completion. Thus
\[
                 p(\text{child})\le p(B)-1 .
\]
At a rigid node any such logical route uses another link since the completion is simple and has the marker between the two ports. A parallel alternative with a raw has two actual unit leads. A nonbare slot incident to an original rigid port has a unit lead at that end, since the physical port has degree two and two different nonmarker directions.

Call a child large here if its maximum exceeds \(p(B)/2\). There is at most one large child per slot. In a rigid opening two slots containing large children cannot occur together with the marker in one cycle, by independence and their summed prices. Consequently they form a three-edge cut with the marker. This uses [the three-edge criterion](../path_packing.md#the-prescribed-edge-fact) for three pairwise disjoint edges. If two meet, either all meet at the same marker port of degree three or a cycle through them exists by deleting the common site and using a path through the third edge in the 2-connected remainder. Every cut of the indicated size is a bond. With the marker and one slot fixed there is at most one other incompatible slot by the symmetric difference argument. Thus there are at most two large children in total, also clear at a parallel root.

Fix **any** descending ray of raw children. Pay a step if it goes to one of two large children. At such a step write q for the maximum of the other large child. If L bounds the length of a longest arbitrary simple path of the physical root, then
\[
                         \sum_{\rm paid} q\le L .                   \tag{3}
\]
Here is the construction. Enter the initial body at either port. At every entrance the path so far meets the current body only at its entering port. We extend to one of the chosen child's ports and no other site of that child. We never require the final exit to connect back to the starting point.

* At an unpaid step take a path from the entering port to a first end of the selected slot, using neither the marker nor that slot, allowing immediate arrival. This is possible in the rigid graph by connectivity after deleting two edges. At a parallel decision take the entrance itself. Follow the near flank of the slot to the selected child, possibly by an identification. The other port of the child is avoided.
* At a paid parallel step take the whole opposite alternative from the entering port to the other port, using its large raw at maximum. Continue on that side of the selected alternative up to the selected child's near port. The two leads ensure that no old port lies inside that selected child.
* At a paid rigid step call the marker e, the chosen slot g and the other large slot h. In the two shores of the cut \(e,g,h\), each nonsingleton shore has three distinct contacts and is 2-connected by [the three-edge shore argument](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). In the shore of the entering e end go to the h end avoiding the g end. This is possible in a nonsingleton shore. On a singleton shore just start there. Cross h, using the counted raw at maximum, and in the opposite shore go from the h end to the g end, again allowing coincidence. Restore the chosen passages and continue from that g end along the g flank to the chosen child's nearest port. The two shores are disjoint. The only possible earlier visit to a g end was the initial singleton case. There that end was a physical marker port, which has an actual unit lead into g. Thus the entered child has no earlier site on the path. All traversals stay in genuine slots.

Continuing this single path proves (3), allowing a zero-cost advance at an unpaid identification. In particular if b steps are paid on the ray then the successive parent maxima there are strictly decreasing positive integers, so \(b(b+1)/4\le L\). This bound includes a ray always choosing the larger child whenever it has a choice of two large ones.

## 3. Coding the actual number of ordinary occurrences

First bound a single node of price p. At a rigid node every cycle in its logical completion has length at most \(2p\). Indeed a cycle using e opens to a through path plus that one edge. Without e it lifts to a simple physical cycle. Two disjoint approaches from the actual ports to that cycle and the longer arc give a through path using at least half its length. By [Locke's path cover as used for full graphs](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound), every simple path of the completed logical graph therefore has at most \(5p\) links. The covering argument here uses just the logical graph. No marker is charged a genuine physical price.

Apply [the logical volume estimate](expander_light_volume.md#1-statement) **after omitting e**, marking its ends. The physical hypothesis uses just the given strict ordinary graph and the original minimum and maximum comparisons use genuine alternatives. Every slot has maximum through p. Thus
\[
                     \ln(2+|V(T)|)\ll\sqrt{p\ln(2p)}
\]
for this skeleton T. Each slot has at most p raw factors, and a serial chain with k factors adds only \(O(1+k)\) sites outside their interiors. The same costs hold for a parallel node with its two slots. Consequently both the number of children and the number of physical sites that can be counted here outside the open children are at most
\[
                            \exp(C_0\sqrt{p\ln(2p)}) .             \tag{4}
\]
We may overcount the ports of successive occurrences.

To bound the total number of nodes, fix an ordering of the children at each node. Encode the path from the root to any particular node as follows.

1. Give its depth, at most L, then the list of depths at which a **nonlarge** child is chosen. There are at most \(1+\log_2 L\) such steps, as each at least halves the price. This uses \(O(\log^2(2L))\) bits, including counts and padding.
2. At the j-th such step, counting from zero, give the index of the chosen child using (4) at \(p\le 2^{-j}L\). This can be padded to a predetermined integer number of bits. The total over these instructions is \(O(\sqrt{L\ln(2L)})\) by geometric summation.
3. At every remaining step a large child must be taken. A single large child needs no instruction. When two are available take one bit. By (3) at most \(2\sqrt L\) bits are needed **without specifying positions**. The decoder knows at each node whether it faces this choice.

All routes thus have distinct descriptions of length \(O(\sqrt{L\ln(2L)})\), since \(\log^2(2L)\) is absorbed at that scale. Counting sites once more by (4), we have proved an order bound \(\exp(O(\sqrt{L\ln(2L)}))\) for every strict ordinary body of free path length at most L. The binary payment in (3) is needed precisely because (4) would be too expensive if charged on every step. Compare [the earlier decision count](../upper_forks.md#2-which-decisions-have-to-be-counted) at a global logical scale and [the order calculation at terminal price](../order_rate.md#2-the-rate-for-physical-terminal-order). Here the extra parameter L is a **free path** bound. The simultaneous test of the incompatible siblings uses this distinction. One can also use the earlier [logical side bound](../side_detour.md#1-statement) in (4).

## 4. Three losses at strict order

Let X be any **connected** simple dyadic-free graph of order below N with at most three low sites and free path length at most M, using \(M\ge2\). We claim
\[
                      |X|\le \exp(C_1\sqrt{M\ln(2M)}).          \tag{5}
\]
Pad the low list Z to four sites, treating smaller orders separately. Use the [maximal set construction](../../astra63/physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals), with the following verification since X need not be 2-connected.

Every nonempty set off Z has at least two exterior neighbors. Otherwise keep a component with at most one outside neighbor and restore just that site, pruning a possible leaf. Its open sites are full and this contradicts strict comparison. Consequently the inclusion-maximal nonempty sets off Z with at most two exterior neighbors have exactly two. They are disjoint and nonadjacent. An intersection would give an eligible union by submodularity of boundary size, and a disjoint adjacent pair has union boundary at most two by absorbing a neighbor of each into the union. Sets here need not be connected. Two disjoint maximal sets with identical contacts would also have an eligible union.

Use one slot on each such pair, keeping all its open material and any direct edge between those contacts. Every component of that material attaches to both contacts. In the slot graph each block lies on the pole chain, since a part away from that chain would hang at one joint with all its other sites full and fail strict comparison. This includes parts at a pole. Each nonbridge block on the chain is a strict ordinary body. Indeed its two chain sites have degree at least two there, its remaining sites are full, and one higher chain degree would already violate N. Every site of a block lies on some through path in that block by 2-connectivity. A series of such choices shows that each slot's maximum and number of blocks are through M. Thus its physical order is at most \(1+M\exp(O(\sqrt{M\ln(2M)}))\) by §3.

The remaining logical graph is connected and simple. Each nonempty subset of its unmarked sites has at least three exterior neighbors. Indeed otherwise restore the open parts of every slot incident with that subset. The new set still avoids Z and has the same upper boundary size, while containing a retained anchor, contrary to maximal removal. Thus completing Z to a clique gives a simple 3-connected host. On deletion of two sites every remaining component must contain a surviving mark. Use only the original logical graph in the volume theorem, with at most four sites marked. Its maximum logical path length is through M by genuine simultaneous lifts. [The one-node result](expander_light_volume.md#1-statement) gives at most \(\exp(O(\sqrt{M\ln(2M)}))\) anchors. Even the square of that bound for the number of slots and the preceding physical order estimate prove (5).

## 5. One threshold with linear loss cost

Now use the simultaneous component argument of [relative volume §§2–4](radial_relative_volume.md#2-blocks-across-many-components). At the current cut \(S'\supseteq S\) of size s take the indicated collection of components, one entrance per component, each reached by a simple path in \(G-S\) with all earlier sites in \(S'\). Write
\[
                     r=\lceil\sqrt{L\ln(2L)}\rceil+2 .
\]
Use just this one threshold. The number of heavy blocks across the collection is \(s(2L)^{O(1)}\). There are two cases at a maximal light side U attached at v.

* When \(|U|<N/2\), restore v and the actual neighbors of U in \(S'\), taking all edges meeting U. There are at most three contacts in total, since the light test counts at most two edges into \(S'\). This connected graph is strict for large N. It has full open stars and paths through \(3L+4\) edges. Indeed split at the at most two \(S'\) sites, retaining v inside \(G-S\). More explicitly splitting yields at most three sections of length through L and at most **four** extra incident edges. Use \(3L+4\) in (5). Thus the order of every such side is at most \(\exp(O(r))\).
* Otherwise U is one of at most four such large-order sides. Include all its blocks as candidates for selection, at most \(6L\) each by the leaf argument of [the block estimate](radial_path_volume.md#2-counting-components-and-large-blocks). No strict comparison is applied to the whole open side.

Select all first blocks of circumference at least r among the heavy blocks and the candidates of the second case. There are at most \(s(2L)^{O(1)}\) selected. Earlier blocks of these types or those on branches never reaching the threshold have total order \(s\exp(O(r))\), by the simultaneous small-block estimate (3) there. Every light side of the first case outside the selected open sides attaches to these earlier heavy blocks or at component entrances. Putting these attachment sites aside temporarily bounds the number of these sides by \(s\exp(O(r))\) by the component bound, since each remains an entire component off this cut. Their orders by (5) therefore leave the same bound on the total charge.

For each selected block add the approach from the entrance of its component and the cycle with its two first approaches as in [the common cut](radial_relative_volume.md#3-the-first-blocks-reaching-their-thresholds). Every undeleted component of its open side now has a physical extension of the saved path of length at least \(r/2\), including components attached at a deleted nonentrance site. A connector to a different selected block never enters this open side. Keep all such components for the next step. The new cut has size at most \(s(2L)^{O(1)}\), with **no exponential factor**. Everything discarded at this stage costs at most \(s\exp(O(r))\).

After at most \(1+2L/r\) steps the saved path bound forces termination. Summing the charges gives
\[
              \ln(n/|S|)\ll r+(1+L/r)\ln(2L)
                        \ll\sqrt{L\ln(2L)} .
\]
This proves (1). If there is no light side of the first case the recursion is identical with its cost omitted. The argument keeps the actual order guard on all restored graphs. In particular it does not use an unjustified external edge on poles of a non-strict large side.

[Finite controls](radial_branch_volume_check.py) and [receipt](radial_branch_volume_check.txt) test the crossing into either side of each eligible cut, index coding on unbalanced trees and the halving and opposite-budget calculations. The [simultaneous-cut checks](radial_relative_volume_check.txt) also apply with the thresholds equal.

## 6. The location of the order cost

For a single strict ordinary body of order v and through maximum p, let b be the greatest number of paid steps on any descending ray. Keeping that count in the code gives
\[
           \ln(2+v)\ll b+\sqrt{p\ln(2p)}.
\]
In particular if \(p\ln(2p)=o(\ln^2(2+v))\), there is one genuine physical descent with \(\Omega(\ln(2+v))\) incompatible large-child choices. The **single free path** in (3) on that descent spends \(\Omega(\ln^2(2+v))\) real edges. On its first half of paid steps each sibling maximum is at least a constant times \(\ln(2+v)\). An equally long cycle or a through passage paying the same bill does not follow from this argument.

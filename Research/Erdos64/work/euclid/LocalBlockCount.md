# Small circumference inside a puncture costs less than an exponential in the circumference

2 January 2027 UTC. This is the local estimate used in [SquareLog](SquareLog.md). It is finite. It keeps two length bounds separate. A path between neighbors of a prescribed vertex is charged to an internal cycle. Successive alternative branches are charged to a single path with a free endpoint.

## 1. Setting and result

Use a finite simple graph G with genuine edge expansions by private two-terminal slots. Their interiors are mutually disjoint and miss all named G sites. Every expanded edge has a genuine traversal, and prices in each slot are at most B, taken at least two. A single edge per slot is allowed. The full physical expansion is simple and dyadic-free, of order at most \(2N\), with the strict numerical one-defect comparison below N. All private interior vertices are full. Let S be a nonempty set of s named sites covering every named site of physical degree below three. In the logical use we also require the following component count for all \(S'\supseteq S\).
\[
                   \#\operatorname{comp}(G-S')\le C_0 |S'| .    \tag{1}
\]
It holds for a physical graph with unit slots as in [ForkVolume §2](ForkVolume.md#2-price-and-order-of-a-logical-node). It also holds for a marked logical graph where every nonmarked anchor has at least three different neighbors, by the grouping argument of [Mabel expander_light_volume §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/expander_light_volume.md). In that application S contains all marks, including the missing marker ends. The estimates may depend on \(C_0\).

Write L for an upper bound on the length of **every simple path of G off S**, in numbers of logical edges, floored at three. Let D be a nonbridge block of \(G-S\), with circumference c in those same units. Put
\[
                  K=2+s+L+\ln(2+B),\qquad H=\ln K.
\]
We claim
\[
       \boxed{\quad
           \ln(2+|D|)\ll
              \sqrt L+(H+\sqrt{cH})\ln^2(2L).
                    \quad}                                      \tag{2}
\]
In particular when \(s+\ln(2+B)\le L^A\) for fixed A, this bounds the order by \(\exp(O_A(\sqrt L))\) up to circumference \(c\le\sqrt L\,\ln(2L)\), and indeed up to \(L/\ln^5(2L)\). This avoids using the treedepth bound \(\exp(O(c))\) at the final block.

## 2. The target version of the incidence count

We first show
\[
                         \ln(2+\Delta D)\ll H+\sqrt{cH}.         \tag{3}
\]
Fix a vertex w of D and a neighbor x **in D**. Remove \(S\cup\{w\}\). The remaining neighbors of w in D are in one component with x. The target mass consists only of the edges from w to these neighbors, counting x as well. Every simple path from x in this component ending at a **different** target has length at most \(c-2\). Indeed together with the two real D edges at w it makes a single simple cycle, which must stay in D, since it contains a D edge. Equivalently every simple path between D vertices in \(G-S\) stays in D. Only the length count is logical here. We impose no dyadic test on this cycle without lifting it.

Use the incidence argument of [Mabel radial_path_volume §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/65f2c3b91d4f1e1af8be24548f37d69f0025ce01/Research/Erdos64/work/mabel_ii/expansion/radial_path_volume.md), with the physical slot rule of ForkVolume §2. Here are the changes needed in full.

* Grow the cut \(S'\) from \(S\cup\{w\}\), maintaining a simple path from x to the current entrance with earlier vertices in the cut. Root the block tree of the current component at that entrance. A block is heavy if at least three **logical** edges go from its whole descendant side off its entrance to \(S'\). The number of heavy blocks is polynomial in \(|S'|+L+\ln(2+B)\). For clarity a minimal heavy side with its one entrance restored and the \(S'\) names identified gives a power path between distinct cut names, possibly of price two. Restore all slots at that side, including those toward the names, and use no boundary-only edges. The merged site has at least three incidences before simplification. A duplicate opens directly. Otherwise only the entrance can be low, so prune it if a leaf before applying strict comparison. If the cut is of order at least \(N/4\) the global order already gives the polynomial count. Otherwise set aside at most eight disjoint open physical sides of order at least \(N/4\). Distinct entrances give disjoint ordinary supports for the remaining minimal sides. Split repeated entrances into \(O(1+|S'|)\) classes by (1) after removing that entrance too. At each power the projected graph on \(S'\) in a class is simple by doubling and dyadic-free by uniform lifting. Strict comparison gives at most \(2|S'|\) edges. Only \(O(\ln(2+(L+2)B))\) powers occur, since any such opening uses whole slots with at most L consecutive logical steps off \(S'\) and the two final steps. Ancestor chains cost at most L blocks each. This proves the asserted polynomial bound without needing all X degrees off the named sites in the smaller test to be logical degrees.
* Assign the still counted targets on each maximal light side to its attachment vertex, up to two per side. The other targets stay where they are. Each vertex receives \(O(1+|S'|)\) units, by (1) applied also with that vertex removed, including its own direct charge. The groups of charges are the entrance itself and the nonentrance sites of the heavy blocks. An articulation belongs to the block in which it is first reached. Indeed no heavy block is below a light block. Select a largest group at polynomial cost.
* At a block of circumference below \(r=\max(3,\lceil\sqrt{cH}\rceil)\), or a bridge, the order bound \((1+|S'|)C^r\) follows by treedepth and (1) exactly as in ForkVolume §2. Stop there or at the single entrance group. Otherwise cut at a cycle of length at least r and the two first approaches, using the entrance path and paid extension of that section. This adds \(O(L)\) sites and loses polynomial mass at the cut sites. At a surviving block site its light assignments are still connected to that site. Pass to one surviving component with **actual remaining target mass**, extending the path by at least \(r/2\). If there is none, stop.
* After any positive number of successful extensions one can finish inside that component at a remaining target, since it is connected. That target is not x, which entered the cut at the first extension. All earlier path sites are outside the component. Thus the extension count is at most \(2c/r\), using the original terminal budget instead of L. In particular \(|S'|\le s+1+O(L^2)\). Iterate the polynomial costs on one plus the remaining mass. This proves (3) since \(r+(1+c/r)H=O(H+\sqrt{cH})\). When \(H>c\) one may also stop immediately by treedepth on D itself.

This target restriction is important even for the case \(B=2\) of physical graphs. We charged degrees **in D**, and did not charge an unbounded number of external incidences at w.

## 3. One simultaneous hitting set for every later part

Put \(A\) equal to the connected component of \(G-S\) containing D. If \(s\ge N/4\), (2) is immediate, so assume otherwise. Consider every physical simple path priced at a power of two from two upwards with ends at distinct S sites, otherwise using only named vertices of A and the slots within A and from A to S. Do not use any S-to-S slot. Each such path is a succession of whole slots and has a nonempty list of A sites. It cannot enter an interior and leave it at the same contact, or pass through another S site. Its length is through \((L+2)B\).

Take a maximal family whose **lists of A sites are disjoint**. This also makes their open supports disjoint, since a shared open slot needs a common A site. The same power projection as in §2 gives at most \(O(s\ln(2+(L+2)B))\) paths. Their A sites form a set of size polynomial in K. Every other such path hits this set.

Project this set to D by keeping sites on D and replacing a site outside D by the unique attaching site of its component off D in A. Call the resulting set Q. Thus \(|Q|\le K^{O(1)}\). The following assertion is simultaneous for all sets J of D sites avoiding Q.

> Take J, any components of \(A-D\) attached in J, and any slots inside this union or from it to S, including any subset of the S incidences. On identifying all S names to a single v there is neither a duplicate nor a dyadic.

Indeed either failure produces one of the tested paths missing the hitting set. Keep no v when no incidence is supplied. To exclude an accidental edge case, no S-S edges are present, every pre-identification slot is a genuine graph and the only identified vertices are S. If a forbidden cycle at v uses edges originally incident at the same S name it was already a physical cycle, impossible. The hitting argument charges no reused end in Q as a new interior site.

## 4. A small list of exceptional skeletons

Use the elementary split tree on **D itself**, with triangles, bundles and simple 3-connected nodes, merging adjacent bundles. No new price or degree test is imposed on a marker. Root the tree at any node. Each oriented edge defines a side with two pole vertices and genuine D edges inside that side. An occurrence is that side, including its poles but omitting the incoming marker. Its children are the sides at the other markers of its node. An occurrence contains an actual terminal traversal, and each child is independently usable on every template traversing its marker.

Every tree path has length at most \(2c+3\) by the two-edge cycle argument of ForkVolume §5 applied to D. A simple 3-connected node has circumference at most c and degree at most \(\Delta D\). Its number of vertices and of incident markers or real edges is therefore at most
\[
                     M=\exp\!\big(C(H+\sqrt{cH})\ln(2L)\big)     \tag{4}
\]
by (3) and the Jackson–Wormald bound of ForkVolume §2. This holds also at a triangle or bundle, whose multiplicity counts different D incidences.

Flag the root and all nodes containing any Q site. There are at most \(1+O((c+1)|Q|\Delta D)\) of these. For a site q, the nodes containing q form a subtree. Choose one incident real edge of q as origin. Every node containing q lies on a path from that origin node to some node holding a real incidence of q: in the direction away from the origin, a marker carrying q always has a genuine side realizing a q incidence. If the node itself has no such real edge, at least one other incident occurrence at q supplies this further direction. Thus at most \(\deg_D(q)\) paths suffice.

For a directed side mark also as large in **physical order** those occurrences for which the following ordinary expansion excluding the two poles has order at least \(N/4\). Expand all D edges on the side, attach all outside components of A at nonpole sites of the side, and restore all slots of these attached components, as well as all slots from the open A sites of this construction to S. Count interiors of the slots but no S sites. Incomparable occurrences have disjoint such open supports, since they can share only their poles in D and take no hanging set at those poles. At most eight are large at any one depth. Flag their nodes.

The total number of flagged nodes is at most a fixed power of M. Count all nodes on paths to them as exceptional, still at most \(M^{O(1)}\) by the depth bound. All maximal remaining subtrees start at children of these nodes. They number at most \(M^{O(1)}\). The same bound pays for all sites in the exceptional bags. In the rest of the proof work in one of the remaining rooted subtrees.

## 5. Why two exceptional incidence counts cost only once

For each remaining occurrence use the entire physical expansion of §4 with both its poles and the S names identified at v (only the S names are identified). All earlier cut incidences from internal sites of A are present. Each such site retains its full physical star: off a block D an entire component has just its one attaching vertex, and all D incidences at a nonpole of the side are on the side. The S contacts can be arbitrarily numerous. By §3 the resulting graph is simple and dyadic-free, and by §4 its order is below N for all sufficiently large N. The bounded exceptional values of N contribute only a fixed bound to (2).

Let \(a_U\) count the **physical incidences** at v of occurrence U. This is zero if v is absent. Children count disjoint subsets of those incidences. In particular
\[
                     \sum_{W\text{ child of }U}a_W\le a_U .     \tag{5}
\]
An incoming pole cannot turn into an interior vertex in a descendant, by connectedness of its occurrences in the tree. Attached open components are assigned only at interior vertices. This proves (5) even if a vertex in two child poles is internal in U.

If \(a_U=0\) or \(a_U\ge3\), each of the two poles of U has physical degree at most two in the test. Otherwise we have a forbidden strict comparison, pruning a sole opposite leaf if needed. The only possible difficulty would be a leaf directly adjacent to a high pole, in which case their edge is the sole terminal transit since every D edge in this side lies on a pole transit. A high pole in this situation is impossible. To check this last assertion physically, all incidences at a pole in the test are provided by the D slots of this side, with no assignments at the pole itself. Their open material is through-complete in the ordinary applications. More generally, if an arbitrary slot had only one incidence at one end, a direct edge to the opposite end, and additional material at that other end, the material with that other end restored would itself be a strict forbidden one-joint comparison. Its open stars are full. Thus a bare direct transit with a leaf has no such extra material. This proves the degree claim and bounds the logical degree at either pole in the opened node by two. Each distinct logical occurrence uses its own physical incidence there.

Call a node exceptional in incidence if \(1\le a_U\le2\). After first reaching such a node, the part of its descendant tree where \(a>0\) has at most two nodes at every depth, by (5). This fact does not require any degree bound at its poles. We can encode the entire portion of a descent through that tree by naming its last such node, at most \(O(c+1)\) possibilities once the first node is known, then a stop or the index of a child with count zero. The latter uses \(O(\ln(2M))\) bits. Below that step the counts stay zero. Thus at most **one** exceptional stretch is paid per descent, even if its length is comparable to the whole depth.

## 6. A paid descent when the old endpoint may be occupied

Measure every remaining virtual side U by the greatest length \(p_U\) of a path between its poles **in its D edges**, with unit lengths in D. It is at most c by the actual exterior in D. This use is topological. Measured prices are never tested for dyadics. Each child price is at most its parent's and drops strictly unless the parent node is a bundle. A route through a link in a triangle or rigid opening uses another positive link. Bundles are not consecutive.

Outside the exceptional stretch, at most two children have \(p_W>p_U/2\), called large. This is immediate in a triangle, where two links add, and in a bundle by the pole degree bound, since there are at most two alternatives. At a rigid node the marker ends have completed degree three by §5, so use the three-edge criterion of [ForkVolume §3](ForkVolume.md#3-a-paid-fork-on-a-single-descending-line). A step taking one of two large children is paid, of cost the **other** child's maximum.

For any descending segment with no exceptional step the sum of the paid costs is at most L. Here the continuations are whole child links, without the two unit leads guaranteed in the ordinary derivation. Use the following invariant. Enter a side at one pole. The initial path reaches this site only at its end, has not visited any open site of the side and has used no edge of the side. The other pole may already have been visited only if it has degree **one in the entire D side under consideration**. It must not be used again.

* At an unpaid step take the prefix of a genuine pole traversal up to its first encounter with the chosen child. It uses only that first pole of the child. An occupied old pole cannot be visited on this prefix, since it would be the other end of the full traversal. If still present in the child, it is a pole there with at most its old degree one, and a true traversal shows equality.
* At a paid bundle or rigid node the two original poles have degree at least two on this side, hence the other pole is free. In a bundle go through the other child at maximum, finishing at the other pole. The earlier entry is now the occupied pole of the continuing child. That child has just one incidence there by the parent degree bound and the distinct incidence used by the other alternative.
* In a rigid node take the switch of ForkVolume §3 in the D graph. Reach the opposite large slot's endpoint while missing the continuing endpoint on the first shore, cross the whole unused child at maximum and enter the continuing child from the other shore. Lift each used logical link to a true path of its D side. Only the singleton entry shore can have consumed the other pole of the continuing child, and in that case the same incidence count as in a bundle gives degree one there.

Stop without adding a transit at the last child. The prefixes concatenate to a simple path in D even if some have zero length. The occupied pole convention is needed if the next direction passes directly into a series string. Reusing that pole without the convention would not be justified by the ordinary two-lead argument.

If there are j paid steps on that segment then \(j^2\ll L\). Indeed parent maxima are nonincreasing positive integers, each repeated at most twice, and each charge is above half that maximum. Their sum is at least \(j^2/8\). We can start this argument afresh after the one exceptional stretch, so \(O(\sqrt L)\) binary choices suffice on the whole descent. Only two individual paths have been priced, each bounded by L separately.

## 7. Count and conclusion

At the regular steps record all moves of price at most half the current one. There are \(O(\ln(2c))\) along any descending line since all other steps are nonincreasing. Each such record costs \(O(\ln(2M)+\ln(2L))\) bits for the index and position. Also record the total depth and the one exceptional stretch of §5 if encountered. All other moves go to a unique large child or require one bit with the binary fork charged in §6. Given the current node the decoder knows which of these applies. Thus every node is specified using
\[
                     O\big(\sqrt L+\ln(2L)\ln(2M)\big)
\]
bits, increasing M by a fixed factor if necessary. Including the number of starting subtrees and exceptional nodes of §4, and the sizes of individual bags, gives (2) by (4).

This is a bound on D's named sites only. Disjointness and comparison for the whole lift were needed in §§2–5, whereas the small-circumference payment in §6 is made on a simple path in D. In particular no assertion that the entire physical lift of D has circumference c has been made.

## 8. Main failure modes of the count

Using the old physical degree at w in (3) could charge many neighbors outside D. Charging the full order of an S attachment at every site could overcount the marks in Q. Approaches representing omissions at adjacent internal sites would then needlessly be paid at every level. The proof instead projects only the selected **hitting set** and charges each flag along paths of real incidences. It does not assume that different failed folds using a common pole give disjoint openings. The true degree clipping at a pole is applied only after the entire test misses the projected set, and only at the two regular types of (5).

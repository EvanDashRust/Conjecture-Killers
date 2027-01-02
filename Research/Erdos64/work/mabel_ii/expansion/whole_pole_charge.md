# Count all the large pole degrees before following a branch

2 January 2027 UTC. This removes the triple-logarithm loss in [the free path lower bound](shared_phase_volume.md). Instead of applying a separate contact estimate at every transition, first use the **whole starting side**, including the pole with at least three entering directions. A comparison on this side can allow one deficiency at the other pole. For sides with at most two exterior payments, a separate argument counts all large pole degrees below the first such occurrence. Neither argument needs the number of incidences at a deleted vertex to be bounded.

The same final order estimate was independently reached in [Euclid's relative bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/2d48230d51f9fa573d2d00e2781e64a00967930f/Research/Erdos64/work/euclid/RelativeSquareLog.md) with [a separate treatment of the degrees in punctured blocks](https://github.com/EvanDashRust/Conjecture-Killers/blob/2d48230d51f9fa573d2d00e2781e64a00967930f/Research/Erdos64/work/euclid/JointBlockCount.md). Those files were checked after constructing the argument here. The proofs share earlier cut and extension inputs. The proof below uses a maximal disjoint family of unpaid pole sets and two passes through the surviving forest.

## 1. The small blocks

Use the setting and the earlier inputs of [the small-block proof §§1–2](shared_pole_phases.md#1-bound-on-all-small-blocks). To specify the roles, G is a finite simple graph of logical sites with each edge represented by one genuine private physical slot. These slots and the anchors form a simple dyadic-free graph X of order through \(2N\), where N licenses one-defect comparison strictly below N. Different slots have disjoint interiors off their own two poles, all their open sites are full, and each nonempty open component meets both poles. All slots have proper through realizations and consist of their through paths. A unit edge is allowed. Outside a nonempty set S of \(s\) sites every anchor has degree at least three **physically**. All physical prices of one slot are through \(H\le (2L)^A\), at some fixed A. In \(G-S\) every simple path has at most L edges, \(L\ge3\). For the purely physical application G equals X and \(H=1\).

Set
\[
       W=\ln(2L),\qquad c=\min\{L+1,\lceil\sqrt L\, W\rceil+2\}.
\]
Fix b distinct blocks of \(G-S\), bridges allowed, each of circumference at most c. Then
\[
                \boxed{\quad\sum_B |B|\le
                              (s+b)\exp(O_A(\sqrt L)).\quad}     \tag{1}
\]
The improvement concerns unrestricted physical degree. We use the following statements from the cited small-block proof, **before its common-pole estimate**.

* Root the reduced decomposition of each nonbridge block at a real edge. A node occurrence M has two poles x,y of its entering link. Its side includes all real edges below, omitting the entering edge and the side beyond it. At the root omit just that real edge. Occurrences in any one block have depth \(O(c)\). Incomparable occurrences have disjoint open parts, no edges in common and no pole of one in another's open part. Descendant side edges are a subset of the ancestor side edges and descendant open sites are open at the ancestor.
* In the list of blocks, for **any** f occurrences, the number of their children plus the total number of sites of their skeletons, counting repetitions, is at most
\[
                (s+b+f)A_1,\qquad
                \ln A_1=O_A(W+\sqrt{cW}).                        \tag{2}
\]
This is [the unpriced branching bound](shared_pole_phases.md#2-unpriced-branching-overhead), with the depth enlargement for arbitrary lists. It uses [the aggregate estimate for incomparable rigid nodes](shared_shadow_volume.md) on the earlier four-side and contact inputs, not (1). A bijection of logical and physical path lengths is unnecessary. Here and below path lengths in the reduced tree arguments are measured in **G**.

Call M exceptional if one of its two poles has at least three **distinct G edges** of the side incident with it. Choose such a pole and call it x. This requires three distinct physical incidences into the side because different G edges consume different first edges. We count the entire side regardless of which child might later be selected.

## 2. Restore one fixed exterior for each block

Root the component block trees at any sites and let I contain the entrance of every listed block, meaning the first joint toward that root, or the root itself when in the block. Put \(R=S\cup I\), so \(|R|\le s+b\). We use two properties of [the entrance separation](shared_shadow_volume.md#2-restoring-the-full-physical-support-at-each-logical-test). First, \(\sum_B |I\cap V(B)|\le 2b\) by the block-site incidence forest. Second, no two surviving sites of different listed blocks can be joined off R. Indeed their block-tree path uses the entrance of at least one, including at a shared joint. A surviving site cannot belong to two listed blocks.

Fix one listed block B. For \(w\in B-I\) restore the hanging material at w in \(G-S\), stopping at I. In detail, components off B attach to at most one B site. Include all reachable off-block sites from w without another B visit, I or S, and all the off-block edges at w and edges from the included sites to R. Take the induced edges on the included sites as well. Include edges from w to S, but leave all B edges, even those from w to a B site in I, for the block calculation. On each included G edge keep the entire physical slot. All exits of this material other than w are real names in R. Distinct such restorations are disjoint outside R, also across the listed blocks. If w is directly adjacent to a site of I by an edge outside B, that edge belongs to this restoration. At no point do we restore an unrelated edge between labels.

Mark w red if its hanging material, including just a direct edge when applicable, sends any incidence to R. This definition is fixed **before** the choice of occurrence. If the open part of M contains a site of I, put M aside. Otherwise its test consists of all G edges of its side with their physical slots, plus this hanging material at **each open B site** of M. No such material is required at x,y. Each open physical site has its entire star. The only possible losses are at x,y and R. Different tested occurrences in a common antichain have disjoint physical material off their poles and R. Moreover no pole of any test is open in another test. For this last assertion across different blocks, any non-R site of one represented block or its hanging material lies in the surviving component of a site of that block, or in a slot between contacts. Interior sites of original G edges are private. An edge between two R sites of a tested side can occur only in its own block.

Use as the interior size the number of physical sites except x,y and R. This includes all interior sites of every realized G slot of the side. If this size is at least \(N/4\), put M aside as well. Call the remaining exceptional occurrences large in exterior if their open B part contains at least **three red sites**, otherwise small in exterior. The terminology concerns only this proof.

## 3. At most three rounds of projection

Fix an antichain of occurrences in each block and take their union. There are at most \(2b\) occurrences with I in their open parts by §2, and at most eight more put aside by size. Among those remaining there are no exceptional occurrences with zero red sites. Indeed the test graph then has only x,y as possible losses, with x full. Its order is below N. Prune y if it is a leaf, leaving at most one bivalent. This would be a smaller comparison. The site y is incident to the side, and three distinct incidences at x ensure a nonempty graph remains. We can use \(N\ge16\) throughout the proof. Smaller N gives (1) directly by total order.

For the large exterior case we claim a count of
\[
                          O_A((s+b) W^3)                         \tag{3}
\]
over the whole antichain. The number of occurrences in the family, or of their actual pole names, is absent from this estimate.

Start with the paid set \(Z=R\). We will add only poles of occurrences in this antichain. In each test all its open sites are off Z by the privacy in §2. The following comparison applies at **any** stage.

Identify all incident Z names in the test to one site. When **both** poles are in Z first omit the slot on a possible direct G edge xy in that side, since it would be unnecessary. No open B site loses an incidence from this omission. No edge with both ends in Z remains, so there is no loop. The three red sites contribute at least three different physical edges to the merged site, from material distinct before reaching R. For one or both poles in Z the merged site may also receive the incidences at those poles.

A duplicate gives a two-edge path between different Z names. If no duplicate occurs the test is simple, of order at most the interior size plus three, strictly below N. The only possible deficiency off the merged site is the unmerged y, if present. The pole x if unmerged still has all three indicated incidences. If y is a leaf prune it, creating at most one deficiency. A forced dyadic must open at the merger to a path between **different** Z names, since the unmerged test was a real subgraph of X. Thus in both cases we have one genuine power path with its open part off Z. At successive G-vertex hits it uses entire through paths in the corresponding slots. Its length is at most \((L+2)H\), since its internal G sites avoid S. In particular there are \(O_A(W)\) possible powers, including two.

When the sets of **unpaid poles** \(\{x,y\}-Z\) of a subfamily are pairwise disjoint, these power paths are private off Z. At one power, a parallel pair gives a doubled-power cycle. The resulting simple graph on Z has no dyadic cycle, since a cycle of dyadic order there lifts with that power multiplier to a simple physical dyadic cycle. Thus it has at most \(2|Z|\) edges for \(|Z|<N\), by 2-degeneracy. For \(|Z|\ge N\) there are at most \(2N-|Z|\le |Z|\) paths in the private family by counting one actual open site each. This proves the bound \(O_A(W|Z|)\) for every such subfamily.

1. Take a maximal subfamily with pairwise disjoint unpaid pole sets, **including all empty sets**. Charge it at this bound and add all its poles to Z. Every unselected set has lost at least one unpaid pole by maximality.
2. Take a maximal such subfamily on the rest, paying and adding its poles as before. Every remaining test now has no unpaid pole.
3. Pay the remainder in one projection.

The set Z grows by a factor \(O_A(W)\) in each of the first two rounds. This proves (3), including multiplicities at the same ordered or unordered pair. The use of the entire side to give x its third incidence is essential. A projection on each terminal child separately might have two uncovered poles.

Apply this at each depth, grouping equal depths across the different blocks. The total number of exceptional occurrences put aside or large in exterior is
\[
                          O_A\big((s+b)(1+L)W^3\big).             \tag{4}
\]
Call these the counted exceptions. The other exceptions have one or two red sites. For any one such exception, every exceptional descendant still has at least one of those very same red sites openly. In fact it cannot have an open I site, the restored interior can only shrink on descent, and a test with zero red sites was already impossible. To see the size assertion, descendant poles are either the old poles or sites previously open. The only hanging material restored is at sites still open. No old pole can enter an open descendant. In particular the total number of exceptional nodes below and including **one** small exterior exception is at most \(O(1+L)\), by the disjoint open parts at one depth. It is not necessary that the red contact names at two different sites be different.

## 4. Count the portions with no exceptional branching

Start at any list of f node occurrences. From each start descend in every way, including the first exceptional node on each ray but stopping there. We claim that the number reached, including the starts, is at most
\[
                          (s+b+f)\exp(O_A(\sqrt L)).            \tag{5}
\]
A start that is already exceptional just stops. For the others use the price bands \(t\le p<2t\) of [the earlier classification](shared_pole_phases.md#3-high-choices-within-one-price-band), where p is the maximum simple pole passage length of that side in G. We have \(p\le c\), p cannot increase on descent, and every two consecutive descents drop the price by at least one. A high child stays in this band. There are at most two high children at a nonexceptional node. At a rigid split they are the two other links of a three-edge cut with the entering edge, or they both meet one pole x of the entering edge. In the latter case the number is at most two because each consumes a distinct G incidence at x into the side. The same holds at a bundle. A polygon cannot have two high children.

On any ray from a start, every decision between two such high children at which a high child is taken can be paid on **one** simple path. To check this, start at either pole, maintaining that the path has reached an entering pole, visited no open site and possibly visited the other pole earlier. If that other pole is forbidden, we maintain the stronger invariant that **at most one G edge of this side enters the forbidden pole**.

* On a free movement stop upon first reaching a chosen link end, without the entering edge and avoiding a forbidden site. In a polygon or rigid node, when excluding a pole we use connectivity after its deletion. Without a forbidden pole the skeleton minus the entering edge is connected. Stop immediately at the entrance if it is a chosen end. On a bundle stay at the entrance. Actual lifts use only previously unused open parts. The only possible forbidden pole of the child was previously forbidden, so its remaining edge count does not increase.
* In the independent three-edge cut use the two 2-connected shores with distinct contacts. From the entering pole approach the unchosen link avoiding the chosen end, cross the unchosen link at maximum, and reach the chosen link in the other shore avoiding the old other pole. There is no forbidden pole in the new occurrence.
* At a common-pole split the shared pole x cannot be forbidden, since it has two inward edges. If at x in a rigid node, cross the sibling and reach the chosen link's other end avoiding both original poles, by 3-connectivity. If entering at the other pole, reach the sibling's non-x end without x or the chosen non-x end, then cross the sibling to x. These two link ends are distinct from the opposite entering pole, by simplicity. At a bundle neither pole can be forbidden, so cross the sibling and enter the chosen link at the new end. Whenever x, or the starting pole of the bundle, is left forbidden in the child, it now has just one inward edge there. The two high children took the two different edges available at that pole.

The path therefore gains at least t, hence more than half the parent price, at every charged decision. This uses length in \(G-S\) and no completion edge. In particular the sum of the parent prices at the charged decisions is at most \(2L\). Since price drops in every two steps, their number is \(O(\sqrt L)\).

For each ray record its length, the depths where a lower-band child is taken and the bits distinguishing the two high choices, with a fixed order at each fork. There are \(O(W)\) band changes, each position costs \(O(W)\) bits and the binary decisions require only \(O(\sqrt L)\) bits in total. A single high child needs no bit. This gives at most \(\exp(O(\sqrt L+W^2))\) records. For a fixed record advance all possible occurrences from the starting list. A string of high moves cannot increase the count. On a lower-band move (2) bounds all available children at once over the distinct preceding occurrences. One may keep the index of the next unused binary bit with each occurrence, multiplying by \(O(1+L)\) per band change, or overcount these indices by giving the number of consumed bits at every band end in the record. Thus on the logarithmic scale the multiplier on \(s+b+f\) is at most
\[
               O_A\big(\sqrt L+W^2+W[W+\sqrt{cW}]\big)
                    =O_A(\sqrt L).
\]
This proves (5). It applies only to the part up to a first exceptional node.

## 5. Just two applications

Start (5) at all block roots and also at **all children of the counted exceptions in (4)**. We may charge their number by one use of (2) since (4) was independent of an intermediate list size. The number of reached nodes, including every first small exterior exception, is at most \((s+b)\exp(O_A(\sqrt L))\).

Every remaining exceptional node descends from one of those first small exterior exceptions. Indeed trace up to just after the last counted exception, or to the root in its absence. By §3 all exceptional descendants of each first small exterior exception together cost \(O(1+L)\) occurrences. Hence the same bound \((s+b)\exp(O_A(\sqrt L))\) holds for **all** exceptional nodes. Include their children in the starting list using (2) once more. The second application of (5) reaches the entire forest, since a last exceptional ancestor exists whenever a root path has any exception. This is a fixed number of overhead payments, independent of depth. Apply (2) to the resulting node count to cover all skeleton sites and add the bridge costs directly. This proves (1).

## 6. Whole-graph consequence and the lower gap

In [the transfer to arbitrary degree](shared_phase_volume.md#2-first-improve-the-strict-logical-bound-with-a-fixed-initial-mark-budget), replace its small-block bound throughout by (1). This is a one-way substitution. The estimate (2) used above is based on the older bound at smaller logical circumference. It does not use the transfer with the improved exponent. The changes are as follows.

* At a strict logical scale l from \(\sqrt L\) through L, the fixed physical price cap \(H\le(2L)^A\) is at most \((2l)^{2A}\). The current cut has polynomial size in l. The logarithmic cost to bound the earlier blocks and the remaining components is now \(O_A(\sqrt l+(1+l/\lceil\sqrt l\ln(2l)\rceil)\ln(2l))=O_A(\sqrt l)\). Use the same four-side test, reducing the free path cap by the fixed ratio \(0.95\) on a restart, and the earlier bound at the first scale below \(\sqrt L\). Geometric summation gives \(O_A(\sqrt L)\) in the logarithm.
* At a strict physical raw, use this bound at the individual opening's \(5p\) logical length cap. Sum over the at-most-halving child steps of [the physical encoding](radial_branch_volume.md#3-coding-the-actual-number-of-ordinary-occurrences). The logarithmic charge is \(O(\sqrt L)\) by the geometric sum, the \(O(\sqrt L)\) existing binary count and the \(O(\ln^2(2L))\) position record. For a strict connected piece with up to three low sites use the same maximal two-contact reduction as [the transfer §3](shared_phase_volume.md#3-from-strict-logical-pieces-to-three-actual-losses). This gives \(O(\sqrt L)\) in the logarithm again.
* At the final physical threshold \(r=\lceil\sqrt L\ln(2L)\rceil+2\), (1) pays for all small blocks with the current physical cut cost entering linearly. The preceding strict bound pays each small light side after its true contact restoration. The remaining multiplicative cost per continuing round is polynomial in L on the size of the current cut. There are at most \(O(1+L/r)\) rounds by extension of one real path, so the extra logarithmic bill is \(O(\sqrt L)\).

Consequently for X physical of order \(n\le2N\) and a nonempty set S of s actual sites covering all sites below degree three, writing \(L\ge3\) for an upper bound on all simple path lengths **off S**, we have
\[
                  \boxed{\quad n\le s\exp(C\sqrt L).\quad}      \tag{6}
\]
The constant is absolute on the geometric and comparison inputs above. No bound on the degrees in or off S is needed. In a full-star region U with b distinct exterior neighbors and z original low sites, restore those neighbors and all edges meeting U. Take the b names and z low sites, padding by one site if empty. For \(t=|U|/(1+b+z)\to\infty\) we obtain a simple path **entirely inside U** of length \(\Omega(\ln^2 t)\). For a given growing graph, applying (6) to S covering the low sites and also a set meeting every path above a chosen length uses the actual residual path cap. No low count is charged at all neighbors of S.

In particular at either connected physical minimum, with L the largest simple path length, \(L\gg\ln^2 n\), and vertex expansion through half-order is at least \(\exp(-O(\sqrt L))\) by applying (6) to each closure and using a nonempty boundary. This improves the dependence on L. The lower bound by connectivity remains available separately. A [subpower upper bound](four_landings.md#4-consequence-at-the-physical-minima) still permits such growth. The volume comparison is exponential in \(\sqrt L\), so it supplies no absolute order ceiling.

[Controls](whole_pole_charge_check.py) and [receipt](whole_pole_charge_check.txt) test the separate projections, two-pass coverage, forbidden-pole invariant and finite payments. They do not evaluate the general analytic constants.

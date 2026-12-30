# Short changes on an arbitrary path and the three-port case of Pass 532

30 December 2026 UTC. Written proof. The first part concerns a path with no optimality or degree requirement. The second is a joint physical packing alternative. In particular it includes the weak two-foot branch with **one** label incidence left out of [Pass 532 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/608bfd80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-532.md). Either the ordinary passage menu is large or the original graph has to pay for many short cycles in one optimum. No one-defect comparison on a formal concatenation is needed.

## 1. Bounded changes at distinct positions

Take a finite path P and n additional private paths, called ears, each meeting P just at its two different ends. The open ears are disjoint, their edges are distinct and outside P, and their left endpoints on P are all distinct. Require each ear's price to **differ from its span**, in either direction. Let the list of allowed prices have size a. Write k for the number of different lengths of simple paths between the two ends of P, using P and the ears, minus one. Then
\[
                         n\le 10^{18}a k .                     \tag{1}
\]
P need not be longest. There is **no upper bound on an allowed price**. We can also work in the path of formal unit edges joining otherwise separate rails, solely for a bound on the number of ordinary lengths in that auxiliary graph.

Retain the largest class of one common price p. The [pair condition on two rails](power_rail_count.md#1-statement-and-the-only-pair-test) always holds across any cut. It remains to verify the divided-width assertion for every nonempty subfamily of this class, as in [the global count](power_ear_count.md#1-two-kinds-of-private-ears). Let g divide all savings against P in such a subfamily, writing M for their diameter. The savings may be negative. We prove that the number of records is at most \(10^5 M/g\).

For clarity, here is the needed observation from the [fixed-price divisor proof](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor). In any window of length \(L\ge g/2\), the number of ears entirely there of span at least \(g/2\) is at most \(100 L/g\). Indeed their spans equal p modulo g. For interlacing records, \(x_i<x_j<y_i<y_j\), use both single substitutions and the reversal, giving \(g\mid 2(y_i-x_j)\). Thus \(x_j-x_i=p\bmod g_0\) where \(g_0=g/\gcd(g,2)\). The signs of the savings are immaterial.

* In at most \(10 L/g\) bins of width \(g/8\), when \(g_0\nmid p\) no three chords can pairwise strictly interlace by the three congruences. At most two records use a bin pair since their equal spans modulo g must then be equal, making three such records interlace. Apply [Capoyleas–Pach](https://www.sciencedirect.com/science/article/pii/009589569290003G) to the simple graph of bin pairs to get at most eight records per bin on average, counting each record just once.
* When \(g_0\mid p\), all endpoints in each connected component of the actual chord drawing, joining at crossings and common ends, have one residue modulo \(g_0\). The [same disjoint hull argument](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor) counts at most four times the number of bins in distinct endpoints. In detail, the hull polygons do not interlace by planar separation, all endpoints of each component are in different bins, and edges of different hulls on the same bin pair would have equal lengths in coordinates as multiples of \(g_0\), hence interlace. The compressed hull edges are simple noncrossing and their ends cover every left tip.

A bin may include the last site at its right endpoint. The bound \(10L/g\) allows the extra rounding. All spans shorter than \(g/2\) have one common length modulo g and thus the very same length. They cannot interlace since the positive overlap would have to be a multiple of \(g_0\). With distinct left tips their interiors are therefore disjoint and all substitutions may be done together. Their savings have one nonzero sign. This class contributes at most \(M/g\) records.

On spans \(S>2p\) take disjoint closed spans greedily in decreasing order. Each chosen S owns records contained in its threefold enlargement. Their count is at most \(300S/g\) by the observation, since \(S-p\ge g\) throughout this class. The selected savings exceed half their spans and are simultaneous. This costs at most \(600 M/g\) records.

Finally take \(g/2\le S\le2p\). Divide the left tips into bins of width \(p/4\), half open. All records of a bin fit in a window of length \(3p\), so there are at most \(300p/g\) of them. Write w for the saving diameter using just the records of this bin. If \(w\ge p/2\) they cost at most \(600w/g\). Otherwise every span exceeds \(p/2\). The right tips cannot strictly rise with increasing left tips, since the reversal on any rise has saving
\[
                   2(x_j-x_i)+(s_j-s_i)-2p<-p/2 ,
\]
where \(s_i=y_i-x_i-p\). Its magnitude would exceed w since zero is available. Thus the spans strictly decrease, and their nonzero savings are all distinct multiples of g, at most \(w/g\) records. Bins of one index modulo ten have disjoint whole windows of use, since each record ends before \(9p/4\) steps beyond the bin start. Their local savings add, hence their diameters sum to at most M. This costs at most \(6000M/g\) more records, proving the divided-width assertion.

Now use [the two halves](power_ear_count.md#the-two-halves) on the common-price class. Translate each savings set to minimum zero for the residue calculation. Every untranslated set contains zero, so divisibility of the translated set by g implies divisibility of the original one. The changed width coefficient \(10^5\) still gives \(.49/10^5>10^{-18}\) in the one-coset case. This proves (1).

## 2. The physical setting

Take the simple dyadic-free graph G, actual label set H of size h including all deficiencies, \(r\ge1\) disjoint bare paths off H with t sites, and one maximum packing of length at least \(\ell\) cycles in \(G-X\) from [Pass 532](https://github.com/EvanDashRust/Conjecture-Killers/blob/608bfd80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-532.md#1-hypotheses-and-output). In particular \(|G|\le N\) and X is a subset of H containing the deficiencies. Use the [shared-boundary](shared_boundary.md) parameters B and R at \(\ell\ge4\). Use integer \(T\ge C_0B\), increasing the absolute lower threshold if necessary.

At distinct sites, called feet, take g private groups serving s sites in all. Each group has between one and d feet, d fixed. It consists of a nonempty connected open part W off all rails and H, its own incidences to its feet and to H, and no edges among these exterior vertices. Every foot meets W, at least one edge goes from W to H, and every W site is full using the stated edges. The W's are disjoint. A direct rail-to-H edge alone is allowed instead in a single-foot group. As in 532, a two-foot group uses **one edge per foot**. There is no lower bound of two on its H incidences.

Define a count K in either of the following ways.

* When each group lies on a single rail in the sense that all its feet are there, take the sum over rails of the number of different end-to-end lengths minus one on that rail with its groups, omitting H entirely.
* In general linearly order and orient the rails any way, joining successive ones by formal unit edges. Count the different lengths minus one from first to last on this path with all its groups, omitting H. Keep the actual sites distinct even for repeated rail lengths. These connecting edges are only for counting. No physical cycle is deduced from a traversal of a formal edge.

Use the designated subgraphs in these counts. Unused edges off H may enlarge the count if desired. With \(u\) counting short members of the fixed optimum wholly inside the union of touched components of \(G-H\) specified in §4, we have
\[
              \boxed{\displaystyle
           s+g\le t+C_d\left\{T(r+h\log(2T)+K)
                                              +\frac{B u}T\right\}.} \tag{2}
\]
In fact the number b of groups with three or more feet or with two feet and just one H incidence obeys
\[
                   b\le C\{T K+r+h+B u/T\}.                    \tag{3}
\]
Inequality (3) has **no dependence on d**. Thus a linear number of these groups alone already forces payment even if many sites elsewhere have no service.

## 3. A short change or a long approach to H

For a group counted by b call it high if some foot has a path of length above T to H with its nonempty open interior in W. Require that path to use only the chosen group edges. In a nonhigh group every proper passage between two different feet through W costs at most \(2T\). Indeed connect an actual H incidence inside W to the first hit of the open passage, approaching along W and using the incidence itself. This gives a path to H from one of the two feet using at least half the passage. The path does not meet any third foot.

For at least three feet take three in their order on the counting path. They can be made leaves of a tree with open interior in W. Their pairwise distances cannot all be the path spans. The sum of the distances to the middle leaf exceeds the distance between the extreme leaves by twice the positive middle leg. Thus one pair gives a nonzero change.

For the two-foot groups counted by b, omit the sole H incidence and keep W and both feet. In this graph take the block chain between the feet. A side hanging off it must have the omitted incidence in its open interior. Otherwise keeping the side and joint and pruning a possible leaf joint gives a smaller graph with at most one bivalent. Thus the only loss of full degree at nonterminal chain vertices can be the W end of that incidence or the joint of the discarded side containing it. There is at most one such vertex.

A nonbridge block of this chain would have at most one bivalent other than its two passage sites. By the [fixed-pair step](fixed_two_spare_step.md) there are two different lengths in this block, and either through transit can be used with fixed passages elsewhere. This gives a change from the counting span. If there is no nonbridge block the chain is a path. Every internal site of that path needs the single loss just discussed. There is at least one such site since each foot connects into W. Thus only a two-edge path can remain. On a single rail equality of span and price two would be a real square. On the concatenation it can occur only across a formal join, with at most two different left sites per join, hence at most \(2r\) exceptional groups.

For every other nonhigh group counted by b we have one changed passage of length at most \(2T\), with tips distinct across groups and open interior outside the entire counting path. Apply (1), separately on each real rail in the first convention. Their count is at most \(10^{18}(2T+1)K\). Neither a shifted price nor an arbitrary path itself was called a power in this argument.

### The weak two-foot charge uses only logarithmically many prices

There is a refinement for a nonhigh two-foot group with one H incidence. Let A,B be the inward neighbors of its two leaves, and Y the W end of its sole H edge. If A=B we have the price two already considered, with only the same formal-join exceptions. Otherwise the proper menu offers **both an odd and an even price**, each in
\[
         \{3\}\ \cup\ \{Q+1,Q+2,Q+4: Q=2,4,8,\ldots\}.         \tag{5}
\]
At least one changes the given span. Here is the small-order check extending [the terminal parity argument](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) to the possible leaf.

If A,B are nonadjacent, add AB in W. All sites are full except possibly the site Y after this operation. It has degree at least two, even when \(Y=A\) or B. A forced dyadic uses AB. The opening in W and the two foot edges give an odd price \(Q+1\). A common neighbor of A,B gives four. Otherwise identify the nonadjacent A,B, retaining every edge. The merger has degree at least three, as the two degrees sum to at least three. Again only Y, if separate, can be low. This forces an even price \(Q+2\). No fold opens with two edges from the same old site since W itself is dyadic-free.

If A,B are adjacent, use price three. Each has degree at least two in W. Otherwise one, say A, is a leaf with \(Y=A\). If only A,B remain, B lacks degree. Otherwise the rest after deleting A has all sites full except possibly B. Prune B if a leaf to contradict N. Hence the ordinary parity proof applies to A,B with at most one extra bivalent. To spell out its price, a common neighbor gives four, and with none, identify A,B dropping AB. Unless the merger and another site are both bivalent this forces \(Q+2\).

In that remaining case A,B are both bivalent and Y is distinct. Their other neighbors \(A',B'\) are distinct and nonadjacent by common-neighbor and square exclusion. On deleting A and B, a common neighbor of \(A',B'\) gives price six with the two removed edges and the two foot edges. Otherwise identify \(A',B'\) there. They had at least five incidences between them before deletion of A,B and lost just two. All nonmerged vertices still have degree at least three except possibly Y. A forced opening gives \(Q+4\). In all comparisons W has strictly fewer sites than the host, none add vertices, and the reconstruction uses only actual passages with the original foot edges.

Thus through price \(2T\) there are at most \(2+3\lfloor\log_2(2T)\rfloor\) choices, including two. In the contribution to (3) from weak two-foot groups alone one may replace \(TK\) by \(K\log_2(2T)\), by (1). For \(d\le2\) the same improvement holds in (2). This deals also with the groups offering only one power spoke in [Pass 533](https://github.com/EvanDashRust/Conjecture-Killers/blob/42175109/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-533.md), with no volume term and no charge per short cross-rail group in the concatenated version. It uses the ordinary count K, including nonpositive changes as well, and is complementary to the estimate there that does not use a path menu.

## 4. One packing for the actual long paths

From every high group counted by b take one actual path of length above T as in §3. Along each **physical** rail separately, pair these chosen feet in successive pairs, leaving at most one unpaired. Join each pair by its rail segment. The two chosen H paths with this segment make one simple path between distinct H sites or one simple cycle visiting H just once. Only a single path from any group was used. The resulting routes are disjoint off H since the rail segments are disjoint and meet no chosen open path. All prices exceed \(2T\). This is precisely a bank for [Vivian 531 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/c6a0d73e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-531.md#3-a-weighted-route-ledger-allowing-actual-loops) with weights one. Its size is at most \(C(h+B u_1/T)\), counting by \(u_1\) the short members in touched components. Since only r unpaired paths were lost, this proves (3).

Use [Vivian 532, (9)](https://github.com/EvanDashRust/Conjecture-Killers/blob/608bfd80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-532.md#5-a-separate-label-extraction-for-actual-one--and-two-foot-branches) on the remaining groups. These are singleton groups and two-foot groups with at least two label edges. Keep **all** t sites in this payment. This costs \(C\{T(r+h\log(2T))+B u_2/T\}\) beyond t. The removed groups add back at most \((d+1)b\). Count u in the union of the components used for \(u_1,u_2\), with the same original optimum. Then \(u_1+u_2\le2u\), giving (2). The two uses of that optimum are separate. The proof does not require disjointness of paths chosen in the two different applications.

For the extra groups alone take \(b\gg r+h\) and \(b\gg B(K+1)\), with sufficiently large absolute threshold ratios. Choose T a sufficiently small constant times \(b/(K+1)\), rounded down. Then (3) gives
\[
                         u_1\ge c\, b^2/(B(K+1)).              \tag{4}
\]
For \(K=0\) one can instead take T arbitrarily large in (3), forcing \(b=O(r+h)\). With K positive the physical packing demand is independent of any price cap on the attachments. More generally at \(s+g-t\ge\delta t\), \(r+h+K=o(t)\), fixed d and fixed \(\ell\), equation (2) forces \(u/t\to\infty\) by taking T to infinity sufficiently slowly. Thus the configuration cannot occupy a positive fraction of the graph's order. These are conditional restrictions. Neither sparsity of the ordinary menu nor the supply of private groups is automatic.

[Finite checks](check_short_path_changes.py) and [receipt](check_short_path_changes.txt) verify the divided-diameter arithmetic and short changes on small private passages. No formal verification of the graph and packing dependencies is asserted.

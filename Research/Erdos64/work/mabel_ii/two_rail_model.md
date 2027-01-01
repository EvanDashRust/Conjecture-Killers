# A physical subcubic obstruction with near-full sums of any three menus

1 January 2027 UTC. We realize [the new periodic lists](three_rich_menus.md) in simple 2-connected graphs. These graphs have maximum degree three with **bivalent interiors**. This qualification is essential to their relevance. They show the failure of an unqualified three-section prescription under strong pricing tests. They do not give a counterexample to Erdős #64, or to a theorem assuming ordinary two-poles or a 3-connected completed host.

## 1. Graph and conclusions

There is a sequence of finite 2-connected simple dyadic-free graphs of maximum degree three with two ordered rails, n positions up to a loss \(o(n)\), and two-contact sections at all but \(o(n)\) of the positions. Each section has one actual lead edge at each end. Its terminals on the rails are different from all the other terminals. Distinct sections have disjoint closed supports. The chosen first leads are a matching. Every individual section offers the corresponding entire menu of [the arithmetic construction](three_rich_menus.md#1-result) with the following properties, writing B for the common asymptotic maximum.

* \(B\to\infty,\ B=o(n)\), and the minimum diverges while staying \(B^{o(1)}\). An initial interval at the minimum has diverging width with that many **independent** changes of one.
* Every fixed-length run appears with positive linear count in every fixed fractional window. The relative mesh vanishes, the longest consecutive width is \(o(B)\), and every prefix has density below one third.
* The sum of **any three** menus contains every integer of the summed range apart from \(o(B)\) losses at either end. The same holds for every longer list with the same two endpoint losses.
* For any two sections and each \(r=1,2,3,4\), subtracting r from the sum of their menus gives a dyadic. These are the four reverse prices with the leads included.

Every two different sections lie together on a single simple cycle, with all their true choices independent. In fact there are m further independent choices of step two for each intervening interruption. **No simple cycle can traverse three sections.** The leads have zero integral, fractional and bounded-congestion triple packing value, whatever the outside prices, since there is no eligible circuit at all.

## 2. Two elementary pieces

Use precisely the price sets from [the lists](three_rich_menus.md). A path with j independent increases of one can be built from j vertex-disjoint triangles in series with the two contacts of each at adjacent sites. A path with j independent increases of two uses j disjoint six-cycles with contacts of distance two. Use unit edges between successive cycles and one lead at either end, lengthening one lead to pad the minimum as needed. The two minimum costs before padding are \(2j+1\) and \(3j+1\) respectively. Each internal simple cycle is an individual triangle or six-cycle. Intermediate contacts have degree three. Both outer ends have degree one within this construction.

For a nonempty set of large prices \(A'\) available at a position, take two separate copies of a rooted full binary tree with \(|A'|\) leaves and height at most \(\lceil\log_2 |A'|\rceil\), e.g. by halving the list recursively. Label corresponding leaves by the same price a. Join the leaves by private paths whose lengths will be specified below. The root-to-root routes use one matching leaf pair each. This follows inductively since the two child subgraphs with their two leads are parallel alternatives between the roots, with private interiors. At a singleton the sole path suffices.

An internal cycle of this tree pair uses exactly two **different** matching leaf connections. Indeed apply the same parallel decomposition, descending as long as both connections of the cycle stay in one branch. At the fork where the cycle crosses, each of the two branches supplies one simple passage. The two branch vertices are the corresponding copies of the least common ancestor of the leaf names. This also proves that arbitrary additional jumps from one side of a tree pair to the other are unavailable in a simple route.

## 3. One section

Keep the initial lead at each of the two rail sites to new sites s,t. Between s,t use these two parallel alternatives.

1. Use the small interval \(2q_i+1,\ldots,2q_i+m\) at the price **including** the two initial leads. Build the triangle chain of §2 with \(j=m-1\), padding it to have minimum \(2q_i-1\) between s,t. The least \(q_i\) easily permits this.
2. Pay one further lead at each end to new sites u,v. Between them keep two more parallel alternatives. One is a six-cycle chain with a single change of two, padded to give the fixed prices \(P_b L,P_b L+2\) including the four outer leads. The other pays one lead at each end to the two binary roots for just the retained added prices, with the construction of §2. At a leaf of depth d use a path of length
\[
                             a-6-2d .
\]
All these lengths are positive since \(a\ge N_0 L\) and \(d\le\lceil\log_2 B\rceil\).

This gives the exact listed menu. There are no internal contacts between separate alternatives. A vertex where a binary or parallel choice begins has two children and at most one edge in the other direction. All new sites have degree two or three.

The cycles inside the triangle and six-cycle chains are already safe. A cycle between the small and another alternative has price \(a+b-4\) with a small, b fixed or added. For b fixed it is strictly between \(P_b L\) and \(2P_b L\), where the subscript b in \(P_b\) denotes the cell. For b added it was explicitly excluded in [the last deletion](three_rich_menus.md#5-the-small-exceptional-prices). Between a fixed and an added choice the cycle price is their sum less eight. Inside the tree pair it is the sum of two different added prices less \(12+4d_0\), with \(d_0\) the least common ancestor depth. These last two deductions are even and at most \(12+4\lceil\log_2 B\rceil<m^{100}\) for large m. Indeed \(\log_2 B=O(m^{73})\) by the prescribed positions of the checksum bits.

Neither of the latter prices can be dyadic. Such a dyadic would be a multiple of \(N_0 L\), since an added price occurs and the other summand exceeds the deduction. Thus for those two options \(a,b'\) the two positions \(x+a,x-b'\) would have the same parity and differ modulo \(N_0 L\) by just that deduction. The buffers in [the sign test](three_rich_menus.md#4-the-large-and-the-fixed-prices) then put them in the same cell modulo \(N_0\). The positive and negative sets for that parity are disjoint, impossible. This accounts for cycles inside one section, independently of the constraints on different sections.

## 4. Rails and all remaining cycles

Use two distinct rail sites at every position. Put a single edge on each rail between consecutive positions without an interruption. At a change of color between cells keep one of the two edges. On the other rail replace its edge by the step-two chain of §2 with m changes, padded to minimum \(4m+2\). The total between the two pairs of rail positions now ranges from \(4m+3\) to \(6m+3\) by twos, i.e. two plus a permitted interruption charge. This is a genuine subset of the allowed prices. The independent choices in different segments have private interiors.

Use a section of §3 precisely at each served position. Trim the rails at the first and last served positions, retaining those positions. This loses \(o(n)\) sites of each original index list. Between them every served rail site is cubic except those ends, which are bivalent. Every unserved internal rail site has degree two. The underlying ladder between the two extreme sections is 2-connected, since the perimeter is a cycle through all the rail sites. Replacing its edges and added rungs by the indicated pieces preserves 2-connectivity. Each piece is connected with its contact-edge completion 2-connected, or is a single edge, by the series and parallel construction. On deleting an internal site its remaining parts reach the poles, which have an exterior bypass. On deleting a pole each incident piece still reaches the other pole. No duplicate edge or identification across open parts is used.

Every remaining simple cycle projects to one simple cycle in this ladder. Each traversed piece uses its two different ends, which the cycle cannot visit again. At each cut between consecutive positions a crossing cycle must take both rail edges. Between the extreme positions visited it crosses every such cut, so every strictly intermediate rail site already uses both its horizontal edges. Thus it uses just the two extreme rungs. The remaining price is precisely the forward separation with the selected interruptions, giving the [forward exclusion](three_rich_menus.md#4-the-large-and-the-fixed-prices) and [the small-price test](three_rich_menus.md#5-the-small-exceptional-prices). Conversely using both rail portions and these two rungs realizes all indicated choices with no repeated site.

The degree-two sites inside the slots prevent treating them as true full-star ordinary restorations. The many two-vertex cuts of the ladder prevent applying a completed-host prescription without additional edges. Even with an excellent triple sumset, a purported three-section witness here would have to be checked for a repeated physical vertex.

## 5. A cubic 3-connected completion at the logical level

Designate only the nonextreme served positions. On each of the two extreme sections keep one actual route only, with a specified internal bivalent s or t on it. This is a deletion, so no new dyadic can appear. Suppress all unserved rail positions in the **description** of the logical graph, keeping every actual intervening connector and price in its corresponding horizontal slot. Take the two portions of the first extreme path as two slots incident with s, and similarly at t. The intermediate ladder has all the served rail pairs, interior rungs, rail edges, and s,t joined to the two sites of their respective end columns. The two end columns in this description have **no direct rung**. Each of their sites then has only one rail edge and one edge to an end, so suppress those four sites too, retaining the actual leads. This gives precisely the [capped ladder](obstructions.md#1-a-matching-of-rungs-can-have-zero-lp-value-in-an-opened-atom) on the interior served columns.

With the marker st added to that description one has a simple cubic 3-connected host. The 3-connectivity follows by successive replacements of a cubic vertex by a triangle. The physical opening itself retains all the pair choices at the designated positions. Its logical nonmarker sites have full stars. All but \(o(n)\) horizontal steps are actual single edges. No cycle can use three marked rungs. In the completed logical graph **every** subset of rungs can be used on a terminal route closed by the marker. This illustrates why a marker has an actual toll in the arguments on ordinary graphs.

## 6. A version with a third of the sites bivalent

One can additionally arrange that the physical degree-two fraction tends to \(1/3\) while keeping exactly the same price lists on the designated slots, all their pair choices and the preceding logical description. This does not remove the positive density of deficient interior sites.

In each designated menu there is a consecutive run of at least \(4j+1\) **added high** prices for \(j=\lceil3\log_2 B\rceil\). To check the growing run length, in [the high-period test](three_rich_menus.md#6-what-still-survives-on-these-menus) use just the displacement of length L with the two fractional coordinates \(x\pm v\). Split it at the at most two cell boundaries, keeping an interval of width at least \(L/4\) after the \(m^{100}\) margins. The six-position choice gives one common shift on this interval because its two cells are constant.

Here is a check that the subsequent deletions preserve one long interval. On the integers modulo P the checksum f is constant on each aligned interval of length \(Z=2^{s_1}\). The union of levels whose checksum is among **any** of the \(mT\) labels has size \(O(PmT/d)=o(P)\), where \(T,d,s_i\) are the [bit parameters](three_rich_menus.md#5-the-small-exceptional-prices). A high price a lost at position x through a small price at another site must have one of
\[
                \lfloor(x+a)/2\rfloor,\quad\lfloor(x-a)/2\rfloor
\]
within \(O(m^2)\) of that union modulo P. This follows by rearranging the proposed equality, since the large dyadic is divisible by \(2P\), and the small site's two signed images divided by two are \(y\pm q_i\) up to the accumulated interruptions and small offsets. The statement holds for all legal choices of the intermediate costs. Enlarge the union by \(O(m^2+j)\) on either side of each constant-checksum interval. The additional cost is \(O((m^2+j)P/Z)=o(P)\), since \(s_1\ge100d\) and \(j=O(m^{73})\). Its preimages under the two maps in any interval of length L cost \(o(L)\). The extra within-site deletions for the small alternative cost only \(O(m\log B)\) individual sites and their j-sized neighborhoods also have size \(o(L)\). There is therefore room for the stated interval in one high period.

Use the binary trees of §2, but permit **one selected leaf** of price a at the bottom of that interval to carry an additional network. Keep all the other price leaves even if they supply duplicated choices as lengths. On this selected connection substitute the [sharp network](third_bivalents.md#6-sharp-family) at height \(2j\), connected to the leaf pair by positive-length leads with total length chosen so that its shortest route gives the former price a. This fits since a is at least \(N_0L\) and both the old binary depth and the new j are \(O(\log B)\). It is immaterial that the other prescribed leaves still include these prices. A path can only use one alternative. The added costs are exactly \(0,4,\ldots,4j\) and stay inside the **same** old menu at that position. The two old binary depths outside the new network are unchanged. Every new cycle internal to it is safe, and at the higher forks the old sign proof permits every indicated high value, including equal values at two leaves.

This adds \(\Theta(B^3)\) sites per selected section, of which one third up to an additive constant are bivalent after accounting for its two added leads. Every other contribution per position is \(O(B^2+m)\), counting the old tree with \(O(B)\) leaves, all connecting paths and the rails. Hence the claimed degree proportions. This still has physical order polynomial in the number n of logical positions.

## 7. A fully enumerated finite control

[The finite graph script](check_rail_model.py) and [its receipt](check_rail_model.txt) use four separate sections with identical menus
\[
      [65,68]\ \cup\ \{128,130,385,387\}
                     \ \cup\ [313,320]\ \cup\ [395,402] .
\]
One rail has the interruption of §4 at \(m=3\). This is a small control of the physical construction, independent of the large-period existence proof and without the optional changes in §§5–6. It has 25,946 vertices and 26,043 edges. In particular 25,752 sites have degree two. All 28,071 cycles are enumerated, including the internal cycles of a section. The search suppresses chains of degree-two sites for indexing only, records the actual paths in both directions, expands each multigraph circuit including parallel pairs and verifies simplicity and length on its literal sites. All 10,368 price and connector combinations on the six designated pairs occur. The whole graph has no dyadic cycle, although \(319+128+65=512\) is an arithmetic choice on three distinct sections.

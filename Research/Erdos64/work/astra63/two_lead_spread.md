# Two-lead restorations charged on one actual path

30 December 2026 UTC. This extends [folded spread](folded_spread.md) when the three-neighbor property is unavailable. It isolates two-lead obstructions on one true passage. It does not charge their total number in off-route branches.

## Statement

Keep the finite setting and terminology of the folded spread proof. At internal bare bivalent sites other than k exceptions, allow either direct D, a W with zero or one lead, or a **two-lead** arm. The latter is an ordinary pole with one unit edge from its base to its first terminal and one from its last terminal to the common apex z. Its open support has full degrees with these incidences. Keep the simultaneous dyadic-free fold, strict order bound and the maximum-price bound M. Write \(J=1+\lceil\log_2(2M)\rceil\), and use the donor order v as there, taking one if no pole is present.

Call such a two-lead arm **charged** only when its full menu contains no interval \([a,2a+1]\) for any positive integer a. Let
\[
       t=\max_{P:s\leadsto t_0}
         \#\{\text{internal sites of P carrying charged arms}\},
\]
where \(s,t_0\) are the given terminals and the maximum uses actual simple terminal paths in the bare through graph. Then
\[
                    b=O\bigl(1+(vJ)^3(12h+k+t)\bigr).          \tag{1}
\]
In particular if \(b/(vJ)^3\to\infty\) and \(h+k=o(b/(vJ)^3)\), a **single passage** has \(\Omega(b/(vJ)^3)\) charged sites, with their private arms meeting only at z. Its actual length is at least \(b-h\). The upper price and the attainment of the marks need not be simultaneous.

## Which arms require the charge

One can start with arbitrary nontrivial actual single-joint restorations, each connected between its base and z, with each end having an incidence, all internal stars full, and private as required. Both endpoint degrees are at most two by the [one-defect comparison](terminal_omission.md#terminal-counting-and-the-two-deleted-sites). A nontrivial branch off the terminal chain would give a smaller one-defect graph by adjoining its unique joint, pruning a leaf if needed. Thus all edges lie on terminal passages. A wholly bare chain of bridges can only be a single edge since internal sites are full. Each nonbridge block on the chain has its two contacts bivalent and all other degrees full. Again this follows from the one-defect comparison inside that block.

For r such blocks the menu therefore has the form
\[
                       P_1+\cdots+P_r+u,\qquad u\le r+1 ,
\]
where \(P_i\) denotes the through menu of block i and u counts **all** unit bridges, even exterior leads. If \(u\le r\), realize the same arm with at most one lead, placing the first \(r-1\) units if available between successive blocks and making any remaining internal joins by identifying the two poles. If \(u=r\) use the one remaining edge on the base side. There is no lead on the apex side. A zero-lead arm uses its actual base as first pole. These are D/W data for the spread proof. When \(u=r+1\) all joins are unit and the two leads remain.

Indeed each rearrangement keeps the order \(\sum n_i-(r-1)+u\), with \(n_i\) the block orders and both ends counted once, and the actual terminal menu. Internal cycles are still confined to individual blocks. Any cycle not so confined either misses the arm's open interior or uses one full through passage, so simultaneous dyadic avoidance is preserved when the changes are made at every relevant site. The new graphs are simple and the pole degrees after any internal identification or one-edge join are full. Thus one may count in t only the restorations with **no identified joint, both terminal leads, and the stated interval failure**. The proof does not require that such a realization be a subgraph of the original beyond its exact observed menu, order, and full-degree comparisons. Every passage on the bare graph remains unchanged.

Every charged occurrence contains an actual ordinary block failing [the raw singleton test](bounded_gap_singleton.md). Indeed if every block menu offered an interval of excess at least three, summing them and all \(r+1\) units gives excess at least \(2r-1\ge1\). The charged occurrences along the selected passage therefore give **vertex-disjoint actual failed raw blocks**. Their two leads ensure these blocks include neither the joint nor the common apex.

## Why a two-lead arm with an interval needs no charge

Let E denote a two-lead arm whose **whole** physical price menu contains \([a,2a+1]\) for some positive integer a. In this section take only D, W and E at the tested bivalents. We need the following three conclusions, without a general congruence hypothesis at the marked sites.

1. Three distinct marked bivalent neighbors of a common site are impossible.
2. Three consecutive marked bivalents are impossible.
3. A nonpath through piece with all internal bivalents restored in these types cannot have all its terminal prices equal.

Here are the verifications. A D and E cannot have a bare connecting path of length one or two. Use both arms and that path. Their cycle interval has lower endpoint l and upper endpoint at least \(2l-2\), so contains a dyadic, since \(l\ge3\). Likewise two E cannot be linked at distance one, two or three. The same test gives upper endpoint at least \(2l-1\) there. These tests mean actual simple paths of the indicated lengths.

For the first assertion it therefore remains, beyond [the three D/W rules](unbounded_group_strands.md#three-elementary-rules), to treat one E and two W. In the star centered at the common site and at z these three branches have prices \(P_i+1+e_i\), where \(e_i\) is the respective lead count, two on E. Use the pole of each branch separately, connecting its two ends to fresh centers by connectors totaling \(1+e_i\). Totals one, two, three are split as \((1,0),(1,1),(1,2)\), with zero an identification. Each pole terminal is full after the joins unless it is itself a center, and each center has degree at least three. At most one internal bivalent occurs, from the total three. A forced dyadic uses two of the branches, and their entire prices occur on the old arms through their common neighbor, impossible.

For the second assertion with E present, its neighbors in the three-site run must be W. If E is an end, the other end cannot be E or D by the two-step test, and cannot be W by the prohibition on adjacent W. If E is in the middle, the three physical branches from that middle site to z have total connectors two for E and one or two for each neighboring W. The same star argument applies. For these fresh comparisons the order budget of [folded spread §2](folded_spread.md#2-the-decomposition-and-what-it-costs) holds with an extra unit available per additional lead. More explicitly three separate pole orders plus \(6-6+\sum e_i\) sites are available when the bare graph has at least five sites. The first star uses at most the sum of pole orders plus \(\sum e_i-1\) and the second even less. For a three-site run the bare graph indeed has its two additional neighbors on a terminal chain when testing consecutive bridges. If the entire bare graph has fewer than five sites one can instead use the immediate bound \(b\le3\).

For the third assertion suppose a nonbridge block occurs in the chain, with its pair of entrances. Every passage across that block is exact by substitution. Two internally disjoint passages exist. A direct one would contradict simplicity and constancy. An interior connection off the two poles between their open parts would yield two crossed passages whose summed lengths exceed twice the common length, again impossible. Thus different parallel alternatives with private open interiors exist. Each alternative, with both poles restored, is a through chain. Repeating in any nonbridge block of a branch gives a deepest parallel decision whose alternatives are paths. This descent preserves all bare interior stars, since only the new end sites can lose incidence in each restriction.

The common path length must be three, by simplicity, square exclusion and the second assertion. Two such paths form a six-cycle written \(u,x,x',v,y',y,u\). Its four interior bivalents cannot all be D/W by the [common-end restriction](unbounded_group_strands.md#three-elementary-rules). At most one is E by the path exclusions above. Reorient so x is E. Then \(x'\) and y are W and \(y'\) must be D because it is adjacent to y. At \(y'\) we have disjoint bare arms of lengths one and two to y and \(x'\), respectively. The [additional theta test](unbounded_group_strands.md#an-additional-theta-test) rules this out. This proves all three assertions.

## Changes to the proof

Keep exactly the old internal marks and \(w_U=12h_U+k_U\). Do **not** mark the restored two-lead sites. A clean nonbridge block can now have zero weight. Whenever this happens at least one charged site is internal to it. Otherwise the third assertion above excludes such a block. Some terminal path visits that site since every edge of the piece lies on a passage.

Use the stopping test \(b_U\le100\max(1,w_U)\). The estimate (3) of [the proof](folded_spread.md#2-the-decomposition-and-what-it-costs) is unchanged with possibly zero weights. Apply it also after stopping at the low threshold \(B_0\) of its last section. The auxiliary inequality counting all bare bivalents used no decoration. Thus at a free split we still have at least three restored internal bivalents. In fact \(b_U>100\max(1,w_U)\) rules out \(b_U\le96h_U+17\). Each restoration gives at least one incidence at z, so both poles still have degree two. Either omitted side still supplies a marked endpoint. In the donor calculation (6) a two-lead arm merely gives \(e=2\), with
\[
               1-e+\sum_{j=1}^{Q+2}(1+\ell_j)\ge 2Q+3>Q .
\]
The upper and order bounds are unchanged.

In any realized decomposition following the selected sides, choose an arbitrary passage at each stop, and when the stop is a zero-weight nonbridge choose one passing through a charged internal site. At a split take all successive bridges and all the recursively chosen child passages. This makes **one** true root passage. Consequently the number of zero-weight nonbridge stops, summed with the number of charged sites internal to bridge runs at all expanded nodes including the initial list, is at most t. These sites are distinct because subsequent expansion is only within the nonbridge blocks, and their poles are not counted as internal. The choice made to bound t is independent of all the horizontal turns used in the separate price test.

In a selected side having \(a\) nonbridge blocks, \(k'\) internal marks and j charged internal joints of bridge runs, the bridge count is at most \(3(a+1+k'+j)\). Between marked or charged interruptions the second assertion applies. A free split with no nonbridge child now has at least one such charged joint, since \(b_U>100\) and no mark occurs. A paid split with no nonbridge child is already counted by (3) of the original proof. Hence the expected number of leaves (including the early stops at \(B_0\)) and the expected number of forks are \(O(w+t)\), and the expected total of all child counts at forks is \(O(w+t)\). The same argument at the initial list counts at most \(w+t\) roots, by choosing a passage through a charged site independently at each zero-weight root.

Declare a step pure only when it is free, the selected side has exactly one nonbridge child, and both leads have **no internal charged site**. A disqualification on the last test costs a site on the chosen passage. The total cost of nonpure steps, including all bridges exposed there, is therefore \(O(w+t)\) in expectation, by the same accounting with the additional j terms summed only once. The initial bridges have cost \(O(1+w+t)\). High stops cost \(O(w+t)\) in expectation and the first low blocks at most \(O(B_0(w+t))\). For the pure steps the lead lengths are still between one and three.

If a bad pure step (left lead longer than one) is followed by a split, the preceding bivalent neighbor of the next left pole is D, W or E. Two alternatives that would both be bad pure steps would supply two further neighbors of those types. This is excluded by the first assertion above, which only uses those three restorations. Thus the same fair-choice estimate for the frequency of good pure steps holds with the new definition. The packet geometry and the price calculation require no qualification on the omitted side's internal two-lead count.

Finally each band has the same incomparable-top bound and the same estimate (7) on disjoint packets. Formula (8) there becomes
\[
                   b\le O(1+B_0(w+t))+6\,\mathbf E N' .
\]
The same absorption of \(O(vJ b/B_0^{1/3})\) now proves (1). When applied to a fold representing different physical labels, this is a statement on the successful fold. A pair of arms at that apex need not unfold at a common physical label.

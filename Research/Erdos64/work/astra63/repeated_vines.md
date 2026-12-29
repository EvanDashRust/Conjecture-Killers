# Paying for repeated targets on two maximum rails by overlapping ears

29 December 2026 UTC. Written argument. The signed sets in this proof count independent integer sums of prices, not simultaneous physical passages. Actual simultaneous choices are confined to one linkage at a time. The main issue is a group of many private rungs sharing one end.

## 1. Statement

Use the graph and linkage in [monotone track bands](monotone_track_bands.md#1-statement). In particular R is simple 3-connected, e,g are disjoint marked edges, the other edges have independent positive integer prices and the bare graph has no square or octagon. A bare edge costs one and every nonbare edge has a nonconstant menu. P,Q are maximum tracks, directed from the ends of e to the ends of g, attaining total t, and V is the full set of linkage totals in either pairing. Give track sites increasing coordinates at their original true prices. A **resource** is a direct edge outside the rails joining rail sites or a component off both rails with its contact edges back to them.

Write
\[
          f=|V|-1,\qquad q=|V-V|-1 .
\]
Take n specified rungs, each from one P site to one Q site with interior off both rails, from **different resources**. They have an available power price including one or two. Assume different P tips \(x_i\) in increasing order and nondecreasing Q tips \(y_i\). In a physical setting the powers can be assumed to have the ordinary exclusion on actual simple cycles. The proof itself works first with all specified rung prices equal. Then
\[
                               n=O(1+q).                 \tag{1}
\]
The same proof works at mixed powers if the two-realization tests through a common Q tip and the P segment miss dyadics. We keep equal prices for the proof.

There are \(g_0=O(f+1)\) distinct Q tips, by taking one rung per tip and applying [the strictly increasing bound](monotone_track_bands.md). Call the records at each Q tip a group. Throughout we may discard \(O(1)\) records per original group. All positions and group names keep their original coordinates after discards. We will also keep track of the number of resources discarded.

### Basic counting conventions

In a two-rail rectangle keep the original paths outside the two specified subarcs, allowing either pairing through the rectangle. Rectangles in the same order on both rails with disjoint closed footprints on each rail give simultaneous choices when their used off-rail interiors are disjoint. Swapping in one rectangle only changes the names of the two continuations. For sets \(V_j\) of local through totals, the sum of their \(|V_j|-1\) is then at most f by elementary addition. The same statement holds for savings against the fixed original paths.

We also use a signed form. Suppose a local witness price varies as \(C+x+p_x-\sigma_x\), for x in a single group, with \(p_x\) the prescribed price. If each \(\sigma_x\) is a sum of disjoint ear savings on P plus a fixed constant, then an independent test using these ears alone gives a price \(C'-\sigma_x\). Thus the signed difference contains a fixed translate of \(x+p_x\). When combining groups we require the first tests to concatenate and, separately, all the corrections to constitute independent disjoint savings in a single second test. Then \(\sum(|\text{group}|-1)\le |V-V|-1\le q\). This uses the ordinary sumset inequality on the resulting local differences, since the possible sums of the resulting signatures lie inside one translate of \(V-V\). The case \(-x+p_x\) works identically. Distinctness holds by equal power, or in the mixed case by the usual two-image test. Equal \(x+p_x\) for two different x at one y would give a dyadic of twice the larger power using these rungs and the P gap. It is at least four. Equal \(-x+p_x\) is the reflected test.

## 2. Removing the inverted records

We first discard all records i for which one resource has any contacts in the strict order
\[
                a<x_i \text{ on P},\qquad b>y_i\text{ on Q}.    \tag{2}
\]
This includes the possibility that this very resource contains the specified rung of i. For each such resource take its leftmost P and rightmost Q contacts as \(a,b\), and choose one passage between them. Call it an anchor. Its price need not be a power. It covers a nonempty interval I of consecutive records satisfying (2).

We detail the count on one such interval. Omit a possible one record whose rung is in the anchor resource. With the remaining ordered rungs and the anchor, one path may follow P up to a, the anchor and Q after b. The other may cross from Q to P by any one remaining rung. In one y group these total prices are distinct by the \(-x+p_x\) test. Moreover we can pay all earlier groups together.

Indeed fix the last remaining group as a guard and use one of its rungs to enter P. On Q before that rung, take two consecutive earlier groups in the list and select one rung from each. Replace their Q gap by these rungs and the P portion between their x sites. Fix one of the two rungs and vary the other inside its group. The changes are distinct by the \(x+p_x\) or \(-x+p_x\) test. Such choices compose on disjoint group pairs in increasing order, since all their P sites precede the guard and follow a. Use both pairings of consecutive groups along the list in separate tests, and vary the first or the second group separately. This counts all but one member per group by at most four local menu excesses. The last group and, if needed, a lone earlier group are paid separately by the single crossing. Thus
\[
             |I|\le 6 f_I+\#\{\text{groups meeting }I\}+1,     \tag{3}
\]
where \(f_I\) is the cardinality minus one of the local through menu on the rectangle from a to the last P tip and from the first Q tip to b with the indicated resources. We may include the unchanged paths in this menu.

Choose disjoint record intervals greedily in decreasing size among those of size at least four. Their triple enlargements cover the union of all such intervals. For disjoint selected intervals in order, the last P tip of the earlier one is at or before the later a, and the earlier b is at or before the first Q tip of the later one, by (2). Thus their group sets are disjoint. On taking every other selected interval the rectangles are disjoint on both rails. Their resource supports are disjoint too. Indeed an earlier anchor resource has no Q contact beyond its b, and a later one no P contact before its a. This also prevents one of their specified rungs from meeting another chosen anchor. Summing (3), absorbing the final one by \(|I|/4\), therefore costs \(O(f+g_0+1)\).

An interval of size less than four meets a group only among its last three members. Indeed once (2) holds at a member of a group it holds at all its later members. We discard those three per group. Repeat the entire argument with both tracks reversed to remove inversions of the other orientation, measured from the original list. Thus after \(O(f+1)\) deletions we have the following property of **every** remaining record \((x,y)\):
\[
       \text{No resource has P and Q contacts strictly inverting }(x,y).
                                                                    \tag{4}
\]

## 3. Q bypasses

If a group y lies strictly between two Q contacts of one resource, use that resource to bypass all such y groups between its extreme Q contacts. Work with a greedy disjoint selection by decreasing number of records strictly covered, extending to a cover by triple enlargements as in Section 2. The Q footprints for every other selected interval are disjoint, and each covers whole groups. Each resource is used for at most one bypass, and its only specified rung if any has Q contact in its closed footprint, so does not meet the other tests.

In each selected interval skip a possible record in its own bypass resource. Use the Q bypass and replace a P gap by two of the remaining rungs to one covered y, exploiting that y is off the new Q. Fix the first record at this y and use any later one. There are as many different prices as later records, by the \(-x+p_x\) test. These choices compose over all groups in the interval, since the P groups are ordered and y itself is the only Q site used between the two rungs. This pays all but two sites per covered group. The tests for alternating selected intervals compose as well, proving a total charge \(O(f+g_0+1)\) for the covered records. Delete them all. In the remaining groups
\[
       \text{no proper same-rail ear on Q strictly spans } y.      \tag{5}
\]

## 4. The spans on P

A P bypass interval is the **open** interval of coordinates between two distinct P contacts of one resource. Use just the extreme contacts per resource, and fix one path in that resource between them. Thus different bypasses have disjoint open supports. Their union is a disjoint collection of open intervals J. Omit P's two endpoint records.

All remaining records of each group lie strictly within a single J. To see this, no record \((x,y)\) can have x itself in no open interval. In \(R-\{x,y\}\) both the union of the two strict prefixes and that of the two strict suffixes are nonempty and connected to each other. Some consecutive visits to the two rails go from one union to the other, necessarily through a resource since e and g join sites on the same side. This contradicts (4), (5) or the presumed absence of a bypass. Likewise two surviving x sites at the same y in different intervals J would have a P site between them in no open interval. Deleting it with y gives the same argument, since any cross connection across that cut inverts at least one of the two records. In particular at most \(g_0\) intervals J are needed and they meet disjoint consecutive lists of groups.

### Two routes through J

For each needed \(J=(a,b)\) take an inclusion-minimal cover by its bypass intervals. They run
\[
       (a_1,b_1),\dots,(a_k,b_k),\quad
       a_1=a,\quad b_k=b,\quad a_{j+1}< b_j\le a_{j+2}
\]
where the comparisons with the next or second-next term apply when defined. Both lists of endpoints strictly increase. Indeed containment and overlap of nonconsecutive open intervals would make a member redundant. Write \(U_j\) for the corresponding path of price \(c_j\), and
\[
                        s_j=b_j-a_j-c_j\ge0
\]
for the saving of its substitution on P.

Summed across the needed J we have \(\sum k=O(f+g_0+1)\). For two consecutive intervals the separate single-ear savings and the saving H of the reversal through the two ears satisfy
\[
                 s_j+s_{j+1}-H=2(b_j-a_{j+1})>0 .
\]
The reversal follows \(U_j\), P backwards through the overlap, then \(U_{j+1}\). Hence one choice has positive saving. Use consecutive pairs starting at indices \(1,4,7,\ldots\) where available. Their closed hulls may meet at endpoints only. All these changes compose on P, also across different J, proving the estimate. Discard every specified rung whose resource is one of the chosen \(U_j\) and every record at any \(a_j,b_j\), at this same total cost.

Take two paths from a to b, taking all odd \(U_j\) in one and all even \(U_j\) in the other, using the intervening forward portions of P. These paths, henceforth called the two tracks in J, have disjoint interiors since the open bypass intervals cover J. For clarity, a shared P site would be strictly inside none of the bypasses. Each track uses its own disjoint sublist and has no backward piece. A surviving x is either on one track or strictly in an overlap \(a_{j+1}<x<b_j\). Such an overlap is available as a stub from \(a_{j+1}\) on one track or \(b_j\) on the other, since its open P interior is on neither.

When approaching x from the left, use its actual track or the left end of its overlap and a forward stub there. The length from a along its track to x, including that stub, is
\[
        x-a-\sum_{j\ {\rm on\ that\ track},\ b_j\le x}s_j .       \tag{6}
\]
When approaching from the right take the reflected formula, \(b-x\) less the savings with \(a_j\ge x\) on the chosen track. There is no skipped endpoint hidden in the stub: the next ear of the chosen parity starts at its left end in (6), and the preceding one has already finished.

## 5. Paying J with several groups

First pay any overlap containing records from two or more surviving groups, and delete those records. Use a single one of the two bypasses on P, exposing the whole overlap for Q detours. Pair adjacent groups there in order and use the detours of Section 2 without the anchor or guard. The bypass already frees all the required P sites. With a second pairing shifted by one group this counts all records except \(O(1)\) per group occurrence. The number of group occurrences over the overlaps is \(O(g_0+\sum k)\) by their order. Color the tested overlaps by the parity of j, using \(U_j\) at \(a_{j+1}<x<b_j\). In either parity their P bypass interiors are disjoint, and Q footprints are ordered and can meet only at extremes. Taking every other tested overlap in that order makes these Q footprints disjoint since each has at least two groups. Thus this payment costs \(O(f+1)\) in total. Every remaining nonempty overlap now has just one group.

### Many different groups with a common track

Work in each J, on each of its two tracks \(\mathcal T\). First assign the sites x by the track used in (6), including all its left-end stubs. Contacts with that track occur in nondecreasing order along it, strictly between a and b, with no shared contact across different groups. Indeed a stub meets the track at a bypass endpoint, excluded as an original record, and all the records in one overlap have the same group.

Use the other track as the fixed a,b path replacing P. For each of several pairs of adjacent groups on \(\mathcal T\), fix one record in the earlier group. Vary the record x in the later group and take the Q detour using both rungs, the two stubs if applicable and the track interval between the two contacts. For disjoint pairs these choices compose. The variable part of the cost is exactly \(x+p_x\) less the sum of savings in (6), up to translation. There is also an independent signed correction as in Section 1. It is enough to correct the **difference** between the sums in (6) at x and at the first x in its group on this track. The varying lists of \(U_j\)'s are disjoint between the groups, all of one parity on this track, and have disjoint open intervals on P. Thus any combination of those savings is attained by one test using just these ear substitutions on the original P, keeping Q.

Every J works in parallel, with disjoint P interiors and disjoint Q group lists. Use each track number separately and both pairings of successive groups. Hence all but the first group assigned to each track are paid at total cost \(O(q+f+1)\), including the one-unit cardinality loss per paid group. For these last counts a group divided between tracks costs at most twice. We have only a bounded number of group portions per J left to test. Keep the already paid sites available as individual guards.

### One target portion in J

If J has at least two groups still available including guards, use one guard from a different group for the remaining portion. If the guard is earlier, approach each variable x from the left as in (6); for a later guard reverse both orientations. Split the variable portion into its two possible tracks, tested separately. Use the analogous track assignment for the guard. Their contacts occur in strict order whenever on the same track and their stubs are disjoint, since they are not in the same overlap.

With a common track use the preceding detour. With opposite tracks use the following crossed linkage. Follow P to a and the variable track to x, then the rung to the later Q tip and Q onward. The other path follows Q to the earlier guard tip, crosses to its contact and continues on the other track to b and then along P. This is a valid interchange of suffixes. Again (6) gives the correction by a separate original-P test. As there are at most a fixed number of portions per J, one test per J in each of a bounded number of rounds suffices, costing \(O(q+1)\) collectively. Nothing here requires two crossings at the same label.

## 6. A single surviving group in J

Let its tip be y. At one of the two cuts \((a,y)\), \((b,y)\) the unions of strict prefixes and of strict suffixes are both nonempty. Use the first when possible, otherwise the second with both directions reversed. A passage through a resource crosses that cut by 3-connectivity. It cannot bypass a on P nor y on Q. A connection from before a to after y would contradict (4). Thus there is a cross connection from some \(x'>a\) on P to some \(y'<y\) on Q. Again by (4) we have \(x'\le x\) for **every** surviving record at y. In fact every P contact of this resource is at or before every such x. Choose \(x'\) as its last P contact. Thus \(a<x'<b\). Omit a possible record exactly at \(x'\) and a possible record of this resource.

If the stated inequality \(y'<y\) is impossible because y itself starts Q, this cut has already given a contradiction. In particular the reasoning does not require an extra Q site before a terminal.

If the connection's resource is separate from the \(U_j\)'s, use \(x'\) as a guard to \(y'\). A location on a bypass endpoint can be taken directly on its track. If \(x'\) is inside an overlap, we first pay the records still lying in that same overlap using one bypass to permit the Q detour from \(y'\) to y through the P interval between \(x'\) and x. For the others take the leftward stub to the guard's track, meaning the stub from \(x'\) to the left end of its own overlap. If \(x'\) itself is the left end \(a_{j+1}\) of an overlap, pay the records in that overlap first in the same way: \(U_j\) bypasses both \(x'\) and these x sites strictly. This covers a shared endpoint \(b_{j-1}=a_{j+1}\) as well. The remaining contacts on the same track are strictly beyond the guard.

If instead the resource is that of \(U_j\), then \(b_j=x'\). Take a path from \(y'\) in this resource to the first hit of \(U_j\) internally, using connectivity of the open component. This case cannot be a direct edge. Use this hit as the guard contact on the track containing \(U_j\). It precedes every variable contact on that track. Its approach to \(y'\) misses both tracks internally and uses no retained rung. The rest of the \(U_j\) path may be used in the linkage as required, since only the first hit has been made.

Thus in every case the tests in the last paragraph of Section 5 apply. This includes a guard not itself offered at a power price. Its cost is fixed. To justify combining different J's now using these extra contacts, the P portions still have disjoint interiors. The P contacts of a guard resource with a tip strictly in J are all in its closure, since otherwise the open interval to a second such contact would extend J. It therefore cannot be a guard or a retained rung resource in another tested J. The same argument applies to a vine resource: its open span is contained in this J. Distinct resources have disjoint open interiors and only their actually used tips on the rails matter. The guard Q interval contains no strict interior group of any other needed J. If an earlier such group lay strictly above \(y'\), it would invert the guard, contrary to (4). The reflected case is identical. Use the left and right cases in separate tests, and in either case take alternate needed J's to avoid endpoint coincidences. This supplies simultaneous physical choices in each of a bounded number of rounds. The total charge is \(O(q+f+1)\), proving (1).

## Scope

The required 3-connectivity is on the logical graph including the two marks. A movement using a resource in this proof is lifted at the true prices of its slots, using arbitrary fixed choices where needed. A disjointness argument on different resources concerns logical sites outside the rails, while the alternating bypasses of one parity use whole intervening rail portions. The compatible mixed-power version uses only the explicit dyadic tests in Section 1. No estimate on the price or the internal size of an anchor or an ear was used.

[Finite checks](check_repeated_vines.py) and [receipt](check_repeated_vines.txt) check the track decomposition, stub positions, swap geometry and signed correction on small ordered systems. The charge argument is a written proof.

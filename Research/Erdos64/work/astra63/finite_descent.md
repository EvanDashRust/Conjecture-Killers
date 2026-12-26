# Exact cycle lifting with exterior information

A finite result for the [rotation tail](rotation_core.md#two-fixed-links-and-seven-independent-exits). We give an exterior-sensitive reduction on nine sites, a count of necessary exterior returns using forty-five smaller graphs, a general necessity test using path exteriors and a classification of the fourteen-site tail under a fixed bipartite color assignment. The complementary [rigidity argument](chain_rigidity.md) has no order bound.

All graphs are finite, simple and undirected. A dyadic cycle is simple and has length 4, 8, 16 or a larger power of two. Path lengths count edges. Each assertion about a least graph uses the [one-defect comparison](terminal_comparison.md#exact-reduction) and the cubic case is an extra assumption. No growth hypothesis, numerical frontier or equivalence between different minima is needed.

## A nine-to-six replacement

Suppose a cubic graph has an induced piece K on 1 through 9 with edges
\[
  12,23,67,45,17,36,25,47,38,89,94 .
\]
The two digits name the two sites of an edge. The ports are 1, 5, 6, 8 and 9. Each has one exterior edge. For example these are the first nine sites of the fourteen-site tail J, so the exterior can include the entire other fixed link. For this example the two remaining core edges at 5 and 6 go to 10 and 14. An exterior return from i to j is a path between the corresponding ports using the two attachment edges and otherwise off K. A pair of returns must be vertex-disjoint, including at all exterior sites.

Delete K, drop the attachment of 5 and replace it by two triangles on \(1,6,h\) and \(8,9,k\) joined by hk. Retain the four remaining attachments at their labels. The replacement is connected and all its degrees after attaching are three. Only the old exterior neighbor of 5 becomes bivalent. The order decreases by three. In a bridgeless connected host no component of the exterior loses its last attachment. There the connected cycle rank also drops by two, so this is also a strict [rank descent](rank_split.md) whenever it succeeds.

**Exact test.** If the old graph is dyadic-free, then the new graph is dyadic-free if and only if the following six possibilities are all absent, allowing a separate dyadic D in each.

| Exterior endpoints | Total exterior length |
|---|---:|
| 1 and 6 | \(D-1\) |
| 8 and 9 | \(D-2\) |
| 6 and 8 | \(D-3\) |
| 6 and 9 | \(D-4\) |
| 1 to 8 and 6 to 9 | \(D-2\) |
| 1 to 9 and 6 to 8 | \(D-2\) |

A turn inside either triangle costs one or two edges. Between the triangles the costs are three, four or five. Among single passages only the four prices subtracted in the first four rows are missing from K. A double passage cannot use the bridge, since its other path would also have to cross the bridge. Its pairs are therefore 1 to 6 and 8 to 9, with possible total two, three or four. K has the same pairings at totals three and four. Only total two is missing, and either of the last two exterior pairings completes a simple cycle. The [direct check](check_parity_caps.py) verifies these small spectra and also allows changing the interior pairing. Neither piece has an internal dyadic. These observations prove both directions of the test, even if some exterior neighbors coincide.

In particular in a cubic order or rank minimum **at least one** of the six returns must be present. Reflecting the first piece interchanges 3 with 4, 2 with 7, 5 with 6, and 8 with 9. This gives a second test dropping 6. The reduction does not require that the exterior be bipartite. One sufficient condition is that it admit a bipartite coloring with exterior ends at 1, 6, 8 of one color and the end at 9 of the other. All six total-length requirements then fail by parity. The end at 5 is unrestricted.

The same reduction works inside any larger piece whose remaining vertices and edges supply the exterior. One must check the stated port and degree conditions. In particular arbitrary visits to the rest of a long second link are included in the exterior paths. No test of their individual prices is substituted for the two joint returns.

## A replacement that genuinely changes the pairing

There is a different descent on the same nine-site K. Use an eight-site graph on fresh sites 1 through 8 with edges
\[
     23,15,48,57,25,68,78,16,47,36 .
\]
Attach the old labels 1, 9, 5, 6 at the new sites 1, 2, 3, 4, respectively, and omit label 8. Every new site now has degree three. Exactly the former exterior end at 8 becomes bivalent in a cubic host. The order drops by one and, for a connected bridgeless starting graph, the connected cycle rank also drops by one.

**The only obstructions are single exterior returns.** Under dyadic-freeness of the old host, the new graph has a dyadic if and only if at least one row in this table occurs.

| Return | Length |
|---|---:|
| 1 to 6 | \(D-4\) |
| 1 to 9 | \(D-2\) |
| 5 to 9 | \(D-1\) |
| 6 to 9 | \(D-4\) |

Indeed the only new two-passage price on its specified pairing is five for \((1,9),(5,6)\). That price is **missing** in K on these pairs. But K offers five on both \((1,5),(6,9)\) and \((1,6),(5,9)\). The exterior system uses one of the latter two pairings in order to close the new cycle. Take the **other** one in K. The two exterior arcs are retained and joined into one simple old cycle of exactly the same length. All remaining double passages have the same pairs and price in K. The single-price differences are precisely those in the table. These statements and the internal cycle test are in [the direct checker](check_parity_caps.py).

The reflected cap gives a second list by interchanging 5 with 6 and 8 with 9. The two lists use disjoint sets of unordered endpoint pairs. Also parity alone cannot eliminate all four entries in the displayed table. The even prices on \(1,6\), \(1,9\) and \(6,9\) would require three pairwise different binary colors. Thus the test can make use of actual holes in return spectra beyond a fixed parity.

## Forty-five comparisons at one finite minimum

Consider a cubic graph attaining the one-defect order or rank minimum and containing K as specified above. Write Q for a matching of two or four boundary labels. A realization consists of simple exterior returns for Q, disjoint including at exterior endpoints, and t is their total length including two old attachment edges per pair. The following are simultaneous **necessary counts** across the exterior of this same K.

* At least **six different Q** occur in the obstructions below.
* At least **ten different pairs \((Q,t)\)** occur. Hence at least ten actual exterior systems are required.
* At least **twelve different pairs \((Q,w)\)** occur with \(t+w\) dyadic for a suitable realization, counting only prices w requested by a comparison. Here \(-2\le w\le4\).

The second and third counts measure different things. A single exterior length may answer more than one request. No disjointness between different systems is asserted. At least four of the required subtraction records are single returns. Indeed the eight-site test and its reflection require two pairs with positive w. In addition, the single-hub tests below require at least two different endpoint pairs at zero, with no one label present in every zero-price pair. Endpoint pairs may be reused between these two groups.

Here is the calculation. First, every two exterior ends of K are distinct and nonadjacent. For each pair of ports an exterior return of length two or three would already close a dyadic in K, as verified by the checker. Thus a new direct edge between exterior ends is simple. Use the following forty-five smaller comparisons.

1. Four choices of the eight-site cap and their reflections. The explicit edge lists in [the checker](check_return_family.py) use the same four labels and the same omission as above before reflection. All eight have only single-return exceptions when one permits a change of the inside pairing. The displayed eight-site example is the third.
2. The two six-site caps above.
3. For each of the five omissions, join the remaining four exterior ends to a single new vertex. A forced cycle uses a single exterior pair with \(w=0\). Consequently no single label is present in all the resulting zero-price pairs.
4. For each omission and each of the three pairings P of the four other labels, join each pair of exterior ends directly by an edge. If a forced cycle uses just one such join, Q consists of that pair and \(w=-1\). If it uses both, Q is a different pairing of the same labels and \(w=-2\).
5. For each of the same fifteen choices attach one pair to each of two new adjacent vertices.

These are all actual order decreases, with correct degrees because there is only one omitted edge in each and no previously deficient exterior site. They work at the rank minimum too. The old graph is bridgeless, so each exterior component had at least two attachments and there are at most two components. All the internal caps are connected, including the four eight-site shapes, so omitting one incidence preserves connectedness. Their rank savings are one or more by counting the removed sites and edges. Direct matching removes nine sites and fourteen edges net. Even if two components result, their ranks sum to four less than the old connected rank, so each has smaller rank. Any dyadic must use the new part. The fifth comparison allows both returns through the two new sites independently. All cases use the connected-pairing rule below.

For each comparison compute the set of \((Q,w)\) it can require by discarding all inside totals already available at Q in K. For the direct joins the prices are negative so no such total is present. Every comparison needs at least one of its records witnessed in the actual exterior. To count Q only, group records by Q. To count \((Q,t)\), for each request try \(t=D-w\) with \(D=4,8,16,32,64,128\), keeping \(t\ge2|Q|\) and rejecting t if any old price at Q would give a dyadic. Larger D give exactly the same set of answered comparisons as 128 for that w. All old prices are at most eight and the new ones between minus two and four. Such a representative can combine several actual t but cannot inflate the lower bound.

Associate with each retained record the set of comparisons it answers. Discard sets contained in another. For a nonempty collection of remaining comparisons pick one and branch on each record that answers it. Remove all comparisons answered by that record and add one to the minimum count for the residue. At the empty collection the count is zero. This is an exact covering calculation on the relaxed lists. The [receipt](check_return_family.txt) gives the three lower bounds. It uses no assumption that arbitrary abstract records can be realized simultaneously.

## A criterion allowing different pairings

Let K be any dyadic-free piece with one boundary incidence for each label, at distinct ports. Consider a new piece B attached at some or all of those incidences. We initially take distinct exterior endpoints. We allow several labels at a common site of B or a pair of exterior endpoints joined directly in place of both attachments. Each incidence is used at most once. Retain the rest of the exterior. Assume the resulting graph is simple.

For any even nonempty subset S of the retained labels let P and Q be perfect matchings of S. Call them linked if their union is connected, counting a coincident pair twice. This includes the two-label case. A system for P in a piece consists of vertex-disjoint paths for those pairs, with no restriction on unused labels as internal vertices. Its price is the sum of their edge lengths. A pairing of two labels at the same site uses the singleton vertex at cost zero. A direct join of exterior ends occupies no vertex in B and has price **minus one**, since two boundary edges are counted separately in the exterior price.

For an exterior matching Q write \(C_K(Q)\) for the set of all prices of systems for **any** P linked to Q in K. Define \(C_B(Q)\) analogously. Thus one may change the interior pairing separately for each possible Q. Use ordinary exterior path lengths plus two per pair as before, including the two formal attachment charges at a direct join. If the exterior is bipartite, fix the binary colors \(c_i\) at its exterior ends. The sufficient condition for exact lifting is
\[
      w\in C_B(Q),\quad w+\sum_{i\in S}c_i\equiv0\pmod 2
           \quad\Longrightarrow\quad w\in C_K(Q).                 \tag{1}
\]
Also require B to be dyadic-free internally. Without a parity hypothesis use the same inclusion at all prices.

Indeed a crossing simple cycle supplies an exterior system Q and interior system P. Linkedness is exactly the requirement that they form one cycle. Replacing P by a system in K of equal total linked to Q leaves the exterior untouched, still gives a simple cycle, and preserves the total length. The parity check uses the sum of the endpoint colors of all exterior paths. This proof also works for coincidences among exterior endpoints whenever the replacement is simple. A used pair of edges incident at the same exterior vertex can give an exterior segment with no edges beyond its two attachments. The path systems of any actual simple cycle remain disjoint.

For four labels there are three matchings. Given an interior pairing P of price w in B, at an eligible parity there must either be the **same** pairing at w in K or at least **two** pairings there at w. If K offers just one different pairing, choose it as Q. This explains the pairing rule in the finite search.

### Necessity even on one path

Condition (1) is necessary for a *fixed* replacement to preserve dyadic-freeness for every path exterior with these terminal colors and arbitrary spacing. The order of the labels may vary. We may prescribe that one specified label, even an omitted one, is last. All the old incidences are present, with different exterior endpoints. This is a test against exterior paths. There is no minimum degree assumption on their internal sites.

Suppose w fails the inclusion for Q on \(2k\) labels. Put the two labels of each Q pair consecutively along a path, making k intended intervals. Each other label is a singleton group. Order the groups so the group of the specified label comes last, reversing that pair if needed. Fix a sufficiently large dyadic D. Prescribe positive lengths for the intended intervals, each with parity the sum of its endpoint colors and with total
\[
                              D-w-2k .
\]
For example take a power \(M>8k+8\). Make the first \(k-1\) intervals \(3D/M\) plus their required parity bit, and put the balance in the last. Take D large enough that \(D/M\) is even and much larger than the two piece orders, the number of labels and \(|w|\). The parity eligibility in (1) gives the correct last bit.

No nonempty proper subset of these intervals can make a dyadic after adding any old interior price and the attachment charges. A subset of the first intervals has main term \(3jD/M\) for \(j\ge1\), at distance at least \(D/M\) from every dyadic because its integer multiplier is divisible by three. A proper subset containing the last interval lies strictly between \(D/2\) and D with room for all bounded charges. This also covers \(k=1\), when there is no nonempty proper subset.

Put gaps between the groups, in turn choosing each of length \(3T+e\), where e is the needed parity bit and T is a power of two exceeding the sum of all previously chosen lengths, the old order and twice the number of labels by at least two. A cycle using a gap lies strictly between twice and four times the T of its largest gap. The exterior has no other edges and no cycle. A crossing cycle avoiding gaps can only use whole intended intervals. To use all of them as a dyadic, the old interior total would have to be w, excluded by the failed inclusion. This proves that the old graph is dyadic-free. The new system, using those intervals and linked to Q, has length D. Thus even permission to lift to a *different* dyadic cannot rescue the failed test. For uncolored exteriors one may freely give the required parity to one of the labels and choose the other colors to make the price eligible.

## The fourteen-site classification

Take the [two-link tail](rotation_core.md#two-fixed-links-and-seven-independent-exits), namely K above with the additional path
\[
                         5,10,11,12,13,14,6 .
\]
Use label order \(1,8,9,10,11,12,13,14\). An assignment is represented by the integer with those successive bits starting at the least significant bit. Complement colors to put the end at 14 in color zero.

Use an order at most thirteen for B and permit arbitrary internal degrees above their minimum. Give each site degree at least three counting retained incidences. Either one of these requirements can be reduced by one, or one exterior incidence can be omitted. This matches the cubic one-defect comparison. Allow mergers and direct joins as above. We ask for safety over **all** path exteriors with the given colors and hence, by (1), over arbitrary bipartite exteriors with those colors whenever the replacement is simple.

**Result.** Exactly the following six of the 128 assignments admit a smaller cap. Each indicated order is best under these rules.

| Mask | Exterior ends of color one | Least order |
|---:|---|---:|
| 80 | 11, 13 | 13 |
| 82 | 8, 11, 13 | 12 |
| 83 | 1, 8, 11, 13 | 11 |
| 84 | 9, 11, 13 | 12 |
| 85 | 1, 9, 11, 13 | 11 |
| 86 | 8, 9, 11, 13 | 12 |

In a cubic host the degree sums in a bipartite exterior require the counts in the two colors to differ by a multiple of three. Of the 43 allowable assignments only **83, 85, 86** occur in the table. The positive cases are quite close to bipartite even before replacement. Extending these three assignments by coloring the following respective sites of J one and the others zero gives just 2, 2 and 3 monochromatic edges in the full graph.
\[
 \{2,3,7,9,10,12,14\},\quad
 \{2,4,6,8,10,12,14\},\quad
 \{1,2,4,6,8,10,12,14\}.
\]
Thus we do not assert that these cases are new exclusions beyond small-cut arguments. The six exact exterior tests on the nine-site piece apply more generally.

### Explicit constructions

Use vertices numbered starting at 1. In each vector give the site receiving the corresponding boundary incidence in the label order above, writing 0 for omission. The [checker](check_parity_caps.py) gives the edge lists and verifies every price for every system of up to four disjoint passages. The positive examples already satisfy the stronger test keeping the same inside pairs.

* Order 11, mask 83. Use vector \((1,2,3,4,5,6,7,8)\). This is the nine-to-six replacement, with the long chain restored. Its edges are
  \[
  (1,9),(1,10),(2,3),(2,11),(3,11),(4,5),
  (5,6),(6,7),(7,8),(8,9),(9,10),(10,11).
  \]
* Order 12, masks 82 and 86. Use \((2,3,0,1,1,4,5,6)\), with edges
  \[
  (1,4),(2,7),(2,8),(3,9),(3,10),(4,5),(5,6),(6,11),
  (7,8),(7,9),(7,12),(8,10),(9,12),(10,11),(11,12).
  \]
  The merged labels 10 and 11 have opposite colors, so their exterior endpoints are different.
* Order 13, mask 80 (also 82). Use \((1,0,2,3,4,5,6,7)\), with edges
  \[
  (1,8),(1,9),(2,3),(2,10),(3,4),(4,5),(5,6),(6,7),
  (7,11),(8,9),(8,12),(9,10),(10,13),(11,12),(11,13),(12,13).
  \]
* Reflect labels 8 with 9, 10 with 14 and 11 with 13, giving in particular masks 85 and 84 from 83 and 82. The old graph has this symmetry.

All three caps are connected. In a bridgeless connected cubic host they drop connected rank by 2, 1 and 1, respectively. The only possible new deficiency is the internal leaf with its retained attachment at order 11, or the exterior loss at orders 12 and 13.

### Why two passages matter

At mask 83 put an eight-site path in the label order above and add the edge from 12 to 14. Retain all incidences. This passes every eligible individual path test and has no internal dyadic. The two single edges from 1 to 8 and 9 to 10 cost two in total. With exterior pairs \((1,10),(8,9)\) the parity is eligible and the union is connected. The old piece has no such price for this exterior pairing. The path construction consequently makes an actual failing exterior. In particular, relying on the individual tests here would give a false order saving.

### Scope of the exterior controls

The negative classification already follows from one or two visits. The path counterexteriors just built can then keep label 1 last and start with some other, unused singleton group. They can also accommodate a trivalent starting site. Choose the first gap last, now of length \(12T+e\) with T larger than all other data combined as before. Add a chord from the first site r to the vertex at distance \(5T+1\) in this gap. The exterior remains bipartite. Its own cycle has length \(5T+2\). A crossing cycle using the gap either traverses its full length or uses the chord and the rest of the gap at price \(7T+e\). Neither can make an old dyadic, and the intended intervals are intact.

Use a spanning path of J starting at 1 after the prefix. This gives a globally longest path. The eight rotations of the [tail example](rotation_core.md#two-fixed-links-and-seven-independent-exits) still work, with all moving ends cubic and the other seven incidences direct to distinct prefix sites. The old graph is not Hamiltonian. The unmarked vertices of the exterior path force all its path edges, since the gaps and intervals have long interiors. The optional chord cannot be used in a Hamilton cycle. A spanning path of J from 1 to another port would then be needed, excluded by the old path spectra.

Even adding one common apex at all remaining bivalents makes these old graphs 3-connected. Without that apex they are 2-connected by 2-connectivity of J and the two distinct end attachments of the exterior path, then adding the other edges. With the apex surviving two deletions, use the eight internally disjoint links from J to the apex, taking for each marked prefix site one adjacent bivalent, or using the marked site itself if bivalent. Those choices are disjoint by the spacing. Deleting at most two tail sites or links in total still leaves all surviving tail vertices connected to the apex, as checked on the abstract tail. Any internal attachment site on the prefix has two adjacent bivalents. If both are deleted its link to J is intact. The same holds at the optional chord junction via r. At r itself if both the adjacent bivalent and the tail neighbor are deleted, the chord to the intact junction suffices. All surviving bivalents are directly at the apex. There are still many bivalents **before** adding the apex. Full ambient minimum degree is still missing in these controls.

## Exhaustiveness and reproduction

A merged pair has price zero, absent from J. Its two colors must therefore differ. Three labels cannot be merged by the pigeonhole principle. A direct join has price minus one, also absent, so its colors must agree. Two distinct mergers or direct joins in any combination would be disjoint and jointly parity-eligible at nonpositive total, impossible by (1). Thus [the C++ program](parity_caps.cpp) only needs three initial cases, each with or without an omitted label.

Number the sites receiving incidences first. At a deficit take the first deficient site and branch on relaxing it by one if the budget remains, adding an edge to an old site, or adding a fresh neighbor. When repeatedly adding edges at the same deficient site take its missing neighbors in increasing order. In a target completion one may take named neighbors first and assign the next number to a new neighbor when needed. Once the goal is reached an edge to this site is still allowed from a later pivot. Only the choice of a pivot stops when every lower bound holds. Additional edges or components could only introduce more forbidden systems, so stopping then is sufficient even with unbounded degrees.

Each insertion rejects newly completed internal squares and octagons, the only possible dyadics under the cap. For the 128 masks in parallel, reject a mask as soon as an uncovered price in one or two disjoint passages has the eligible parity. The two-passage test uses all alternative pairings as above. A violation survives every further insertion. This proves lower bounds even without checking higher visits in the search. The separate positive examples check all visits at the minima.

Run with a C++20 compiler and Python assertions enabled.

~~~sh
g++ -std=c++20 -O3 parity_caps.cpp -o parity_caps
./parity_caps > repeated.txt
diff -u parity_caps.txt repeated.txt
python -B check_parity_caps.py
python -B check_return_family.py
~~~

[Search receipt](parity_caps.txt), [direct checks](check_parity_caps.txt) and [the forty-five comparisons](check_return_family.txt). The programs count 204 single prices and 707 paired totals in J. Search completions count construction histories, which may repeat an isomorphism type. The direct controls include 2,842 instances of the interval arithmetic on every exterior matching with test prices zero and minus one, plus the actual failing eight-site example. The computations used Zig 0.14.1 as C++ driver and Python 3.14.7. There is no Lean certification here. The negative result concerns a uniform replacement over path exteriors with specified colors, allowing flexible spacing and order. It leaves open a descent depending on actual terminal path lengths or on all the exterior degree conditions.

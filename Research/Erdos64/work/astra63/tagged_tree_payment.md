# Repeated links allowed across the bare trees

31 December 2026 UTC. This is a companion to [the bare-tree estimate](tree_mark_payment.md). For actual strings of bivalent sites it removes the restriction on the number of links between two fixed cells. It even allows a link with both ends in one cell if there is no short return. No bound on slot prices or minimal-order license enters.

## 1. Statement

Use the physical form of [the bare-tree calculation](tree_mark_payment.md#1-a-physical-form-of-the-result), with the following changes.

* The marked graph need only exclude simple paths between distinct marks at lengths \(2,6,14\). The arithmetic of any chosen unilateral arms must still be valid. In particular the earlier sufficient rules for obtaining such arms may separately need the condition at thirty.
* Each retained link is a path of length p at least two between two distinct junctions. It has a private interior of bivalent sites. All marks inside the link are actual sites. The score is the sum of one per marked interior site and minus two per unmarked one.
* There may be any number of links between the same two cells or the same two actual junctions. For a link with both ends in the same cell require that every path in that cell between its ends, together with the link, has length **above fourteen**. This condition has no content for distinct cells.
* Keep the condition that each bare cell is a tree or is unicyclic with cycle length at least fifteen. Require no physical octagon, as holds for dyadic-free graphs.

The count again uses m retained links, a unilateral arms and s empty incidences. Every junction needs total incidence degree at least three including these and its bare edges. In this version
\[
                           \boxed{ W\le1.50s-0.06m-0.05a .}          \tag{1}
\]
Here W sums the link and arm scores, so any debits in an arm summary must still be paid.

For example take a 2-connected F, with u marked and v unmarked bivalents, no other marks, and at least one site of degree above two. Take its vertices of degree above two as junctions. Use all the edges between junctions as a candidate bare graph and all strings with at least one bivalent as candidate links. Because there is no cutvertex, no such string returns to the same junction. Omit d bare edges and j longer links so that the above conditions hold, with m longer links retained. Then
\[
                           u-2v\le3d+5j-0.06m .                    \tag{2}
\]
Indeed the discarded links cost at most two each by [the string estimate](block_mark_strings.md#1-a-string-of-arbitrary-length). Each omission incurs two empty incidences. For (2) that earlier estimate needs no distance beyond fourteen: a string of n sites has at most \((n+2)/2\) marks by distance two, and for \(n\le12\) the finite enumeration below covers every positive score. In particular if u is the degree of a single deleted paying site with neighbors cubic before deletion and v counts all original bivalents, the left side is the original incidence pressure at that payer.

Taking \(j=0\) is always possible by deleting enough bare edges. No d charge is needed merely because different links have the same pair of cells. Thus, for instance, when the bare graph is a forest the positive part in (2) requires short returns inside its individual trees.

## 2. Signals on a literal link

Use the signal convention of [the earlier table](tree_mark_payment.md#2-the-table), indexing ordinary bits from one to seven. For an oriented link e of length p let l be the positions of all marked interior vertices from its left end, r the reflected positions from the other end. Each end supplies the corresponding prices through seven. On a link with score at most minus four one may instead suppress both masks completely. A link of length three with **both** interior vertices marked is called a double link here.

There are two more bits.

* Bit 8 records that a price one is supplied directly by a double link.
* Bit 9 records such a price after traversing a single bare edge to the double link.

Thus bit 8 implies prices one and two, and bit 9 implies prices two and three. A zero-length transmission in a split junction preserves both bits. A unit transmission moves bit 8 to bit 9 and forgets an old bit 9. Combine branches by union. An arm never supplies these bits. Write \(B(h),C(h)\) for their respective presence in a signal h, and write \(i\in h\) for the ordinary bits.

The trivalent splitting of junctions, the relations (3)–(4) of [the bare-tree estimate](tree_mark_payment.md#2-the-table) and all ordinary compatibility tests at a split site still apply. Here is the extra disjointness check when a link has both ends in the cell. If the two directions lead to the opposite ends of that same link by bare routes of combined length d, then \(d+p>14\). A tested sum of at most fourteen can use prices i and j into the two ends only with \(i+j<p\). Therefore the two prefixes inside the link are disjoint, and the marks are distinct. The same argument covers the comparison of a full link-end mask against the other incoming prices at its base. This latter comparison can involve an entry of l or r above seven, but their sum with the rest of the tested path is still at most fourteen. Other comparisons at a junction use the private interiors at distinct incidences as before.

We do **not** require the full through comparison \(h+P+k\) from the earlier table. In fact when prices involve two ends of a second link, they could come from the very same marked site.

## 3. Exact restrictions at a two-edge link

Take just such a link e between x and y. Let h and k be the ordinary and tagged environments at x and y, namely the unions of the two signals other than this incidence in their respective split nodes. If the bases are in one cell their bare distance is at least thirteen. The following three necessary conditions suffice. In the last two impose both orientations.

1. It is impossible that \(\{1,3\}\subseteq h\cap k\).
2. If \(C(h)\) and \(2\in k\), then \(B(k)\) holds and \(C(k)\) does not.
3. If \(1\in h\) and \(3\in k\), then \(B(h)\) and \(C(k)\) have the same truth value.

For any two chosen offers of prices i and j from h and k, with \(i+j=4\), the two arms must meet. Otherwise the central two edges give a simple path of length six between distinct marks. The bare parts of the arms are disjoint because the bases are in different cells or far apart. The two arms do not visit the open part of e. An intersection must therefore occur in a **single other link f**, entered from its opposite ends. Each unilateral arm belongs at only one junction, and reaching that same junction from the two bases is impossible at these lengths.

In a \(1,3\) comparison the unit arm ends at the first interior vertex of f. The arm from the other end must stop at that very vertex: it can go no farther inside f in that direction. Hence the arms join into an actual x,y path of length four. If the reverse \(3,1\) comparison is available too, use both. The two links responsible are distinct. If they were the same, that link would run directly from x to y, have length four and have marks on its first and last interior sites. Those two marks have forbidden distance two. On using distinct links, the path starting with the unit arm at x has a bare tail of length at most two near y, and the other one has its possible bare part near x. The bare parts are disjoint. Thus the two length-four paths are internally disjoint, giving a physical octagon. This proves condition 1.

For condition 2 realize \(C(h)\) by the first mark after a bare step from x to a double link f. A matching two-price from k must reach that same first mark. It must start at the opposite end of f itself, since f has two internal sites. This gives \(B(k)\). A two-price from a bare step to a double link cannot do this. It would meet only the opposite mark if using f, so \(C(k)\) is impossible.

For condition 3, a unit offer provided by a double link can meet a three-price only if the latter first takes a single bare step to the opposite pole of that double link. Thus \(B(h)\) implies \(C(k)\). Conversely, use the **second** mark offered by a double link after one bare step from y. This is a price three in k. Its compulsory meeting with a unit offer from h forces that unit to be on the same double link, giving \(B(h)\). This proves all the restrictions. No claim has been made about meeting independently chosen longer arms inside an arbitrary two-pole support.

## 4. Arithmetic and summation

The [integer table](tagged_tree_values.txt) again uses units of \(1/1000\). Use the earlier lexicographic convention, now over the 208 admissible masks with the two implications in §2. Two masks are compatible if the ordinary bits have no pair sum \(2,6,14\). In order of their two integer indices the table lists values on the 3,792 compatible ordered pairs. The table obeys the earlier root and transmission inequalities with the two tagged shifts as specified and \(T(\varnothing,h)\ge-1500\).

Let \(l',r'\) denote the two truncated link masks with bit 8 included exactly on the double links. For h and k compatible with the corresponding full masks l and r under ordinary pair addition, impose just the three conditions of §3 when \(p=2\). The new lower bound is
\[
                      T(l',h)+T(r',k)\ge1000w+60 ,                  \tag{3}
\]
where w is the link score. For a unilateral arm use the old mask through seven with no tags; the margin over \(1000w\) is at least fifty.

For (3) a link with score at most minus four already passes by using the empty masks. With n interior sites the number of marks is at most \((n+2)/2\), by taking alternate positions separately and using the distance-two prohibition in each list. Thus \(w\le3-n/2\), so \(w>-4\) implies \(n\le13\). For \(n=13\), integrality of the number of marks gives \(w\le3\cdot7-26=-5\). All remaining rows are short enough for direct checking.

Apply the cancellation at the trivalent nodes of each cell exactly as in [the original proof](tree_mark_payment.md#3-summing-at-a-cell). Its only geometric ingredients here were checked in §§2 and 3. The total vertex contribution to the exterior incidences is nonpositive. The opposite estimate from (3), the arm margins and the empty-incidence allowance gives (1).

The [checker](check_tagged_trees.py) uses the standard library and the arm definitions from [the small table control](check_mark_table.py). Run with assertions enabled.

~~~sh
python -B check_tagged_trees.py
~~~

The [receipt](check_tagged_trees.txt) records 7,956 triples, 47,992 transmissions, 662 unilateral contexts and 63,312 contexts on the 28 surviving literal strings. The least margins were 65 on the unary rows and 62 on the strings. The table was found by linear programming. Its verification uses only finite integer calculations. The restrictions on marks and true disjointness are written arguments, not tests on a relaxed model.

An [additional shape check](check_tagged_shapes.py) uses two disjoint bare approaches, a central two-edge link and one or two ancillary literal links. It tries all positive lengths of the ancillary strings through four and the short bare walks giving total cost through four, including every possible common prefix on each side. The [receipt](check_tagged_shapes.txt) reports that the three tag rules hold on all 43 surviving instances out of 640. In 39 of those instances the stronger through comparison would fail. The smallest illustration is a six-cycle with one mark. Take a two-edge subpath e whose near endpoint is one step from the mark along the complementary arc. The far endpoint is three steps from that mark along the same arc. The formal sum \(1+2+3\) counts a closed return to one mark, not a path between different marks. This is a check of the local geometry only; the small shapes are not required to have full junction degrees.

# A five-edge bound for every route to the forced horizontal boundary

1 January 2027 UTC. Use the [fixed destination](sole_destination.md), the [joint arrangements](sixth_fan.md) and [the exact zero component](sixth_bank.md) in a putative free-center failure at radius six. This tests genuine costs at once on two different sides of S, then uses a short metric argument inside just one side.

## 1. Result

Let x be a height-three source with only type 1 possible. Write U for its whole descending part, and H for the graph induced by U with x. For every site a of U having an edge to the exterior other than x, **every simple x,a path in H has length in \(\{3,4,5\}\)**. No restriction is placed here on how many contacts there are to the exterior. Also every edge of H lies on some such path. The intrinsic distances to x in H are at most three.

## 2. The variable return

Fix a horizontal edge ab to the exterior. Its endpoints have height zero. Choose any ascent of a to x and b to z, of lengths three and five. They are disjoint since their possible destinations differ. Fix upward parents off S including these paths, and use the crossing ab at x. Choose the other three extensions with these same parents. By [the joint enumeration](sixth_fan.md#3-surviving-data-and-reproduction) the four open parts are disjoint and at most one extension is directed to the root o. By symmetry suppose x is on the A branch. At least one of the two sources on the C branch therefore has an extension of type 0 or 1.

Reach that source from C in two edges. Take its new passage, either eight edges to its own height-four parent followed by one edge to z, or nine edges directly to z. Including the first two edges this is a simple C,z path of length eleven. It is disjoint from U since the chosen extension uses only its own and its destination's assigned sites, while all of U is assigned to x. It misses the selected b,z path except at z by the disjointness conclusion at this very choice of parents.

From x go down the two old edges to A and then to C inside the eight-site configuration. The A,C traversal can take every length from two to seven, including passages using B. None touches the chosen C,z path before C. We have thus given actual x,z paths of every length **15 through 20** outside U, disjoint from the return through ab and its b,z ascent. Any x,a path in H of length l now provides cycles of all lengths
\[
                                [l+21,l+26].
\]
For \(6\le l\le11\) this includes 32, impossible. In particular the new traversal inside H need not respect any upward directions. It only has to be simple. The compatible exterior has already been fixed.

## 3. Closing the gap without an order bound

The following elementary lemma applies to an arbitrary finite graph of eccentricity at most three about x. If a has distance three from x and there are no simple x,a paths of lengths 6 through 11, then there are none of length at least six.

Otherwise let \(P=v_0\ldots v_L\) be shortest among paths of length at least six, with \(v_0=x,v_L=a\), so \(L\ge12\). Any proper P-ear between indices i and j, with open interior off P and cost b smaller than its span, satisfies
\[
                         |i-j|\ge L-5+b .
\]
Indeed the shorter path using it must have length at most five. In particular every chord has span at least \(L-4\).

Take a shortest path from \(v_5\) to x, of length at most three. Let j be the largest index on P it visits. Use its portion from x to \(v_j\), then the P suffix from \(v_j\) to a. This is simple and shorter than L since \(j\ge5\). Thus the result has length at most five. Since reaching \(v_j\) from x costs at least one, \(j\ge L-4\ge8\). Also \(j<L\), since visiting a en route from \(v_5\) would require at least four edges.

The portion from \(v_5\) to \(v_j\) has length at most two, against span at least three. If it has no internal P site it violates the ear inequality since \(j-5\le L-6\). Otherwise its one internal site has index 4 or 6: an edge from index 5 to any other index cannot be a chord of span \(L-4\) or more, since \(L\ge12\). From index 4 or 6 to \(8\le j\le L-1\) the remaining edge would be a chord of span at most \(L-5\), again impossible.

Apply the lemma in H, using the ascending routes within U to x and the level difference three to every horizontal boundary site. This proves the price bound.

## 4. Every edge is involved

Adjoin a fresh vertex w to H and join it to x and to every inside boundary site a. This graph is 2-connected. Indeed deleting w leaves H connected. On deleting x any component not reaching w would have no boundary site. On deleting any other old site v, a component not reaching x or w also has no boundary site. In either case write v for the deleted vertex. Every vertex of that component has all its original neighbors in the component with v restored, by the proved boundary description. Its ascent to x hits v, giving distance at most three to v in this restored graph. This contradicts the [free-center theorem](center_radius.md). Thus deletion always leaves a connected graph.

In the augmented graph any old edge lies on a common simple cycle with xw, by the two-edge property of a 2-connected graph. Deleting w from this cycle gives the required x,a path through the old edge. This is the only use of the auxiliary graph; no cycle price is taken from it. In particular a collection of short paths can still meet at x and may end at many different boundary sites.

[Local checks](check_short_boundary.py) and [receipt](check_short_boundary.txt) verify the arithmetic and the short-ear obstruction by finite indices. The proof above treats all L.

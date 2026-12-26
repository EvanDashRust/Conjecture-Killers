# Collecting independent price changes on a prescribed path

All graphs are finite and undirected. P is a simple path from s to t, with at least three vertices, in X. K and w are positive integers. A menu is a finite set of nonnegative integers, of diameter at most w, with gcd of differences one or two. Its origin is arbitrary. A patch is a 2-connected subgraph in which **each pair** of distinct vertices has a menu of simple path lengths inside it. One may also just require a prescribed family of patches with this property.

Say the s,t spectrum has r independent menus if it contains a translate of the ordinary sum of r menus. The constructions below actually give a simple s,t path for every simultaneous choice. The origin of the translate is allowed to depend on the construction. There is no requirement that P is longest or that X avoids any particular cycle.

Assume the s,t spectrum does **not** have r independent menus, \(r\ge2\). Let Z contain s,t and suppose that every nonempty set off Z with at least three vertices in its complement has at least three distinct outside neighbors in X. This is available off the incidence losses of an embedded 3-connected host, adding s,t to those losses.

**Claim.** There is a set C containing Z with
\[
                |C|=O\big((|Z|+K^2 r^6)r^3\big)
\]
such that the return core in \(X-C\), **off P**, contains no patch of order at most K. Here the return core is induced on the surviving P sites and all vertices of paths between distinct surviving P sites. A site of P or even a terminal can be deleted for finding this core and still used in an actual s,t path in X.

The argument uses [the simultaneous separator lemma](r2.md#the-return-core-and-a-separator-lemma), from [the enclosure proof](long_ab.md#enclosing-small-separators). In particular the cost of lowering the rank of an entire set of new starts does not depend on its order. We replace the scale estimates for optimal path packings by elementary counts of choices on one path. We need only a single patch in a slot, even when a separator goes through the patch.

## Three physical tips

Suppose we have private pieces with three tips each on P. All tips are distinct across the system. Inside a piece assume each tip pair has a menu of passages meeting P only at their ends. Only one passage per used piece is required. Then there are fewer than \(r^6\) pieces.

In a list of two-tip passages ordered increasingly by **both** left and right positions on P, there are fewer than \(r^2\) entries. Indeed r disjoint closed spans give simultaneous substitutions. Otherwise at most \(r-1\) points hit all spans by the greedy interval argument. In one group through a common point all left sites precede all right sites. From any odd number of entries, take them in list order, crossing first from left to right and then alternating directions. Between consecutive passages advance along P on the current side. Use the prefix up to the first left site and the suffix from the final right site. This is a simple s,t path. Thus the group has at most r entries, since \(r+1\) would allow an odd number at least r. This proves the list bound.

Write the three tips at each piece in order. For each of the three coordinate pairs, record the length of the longest list increasing in both coordinates that ends at this piece. Distinct pieces have distinct triples of ranks. For any two, at least two of the three coordinates strictly increase in one of the two orders. The corresponding list rank then increases. The list bound proves the assertion.

## Two tips with a shared exit

Suppose now that the private pieces offer menus only between their two tips on P. In addition each can reach **one common vertex c**, different from every tip, from either of its own tips. These c paths meet P only at their tips and possibly c. The pieces, including these paths, are private off P except at c, which the main passages miss. The two paths within a piece are alternatives. There are \(O(r^3)\) such pieces.

Order by left tip. An increasing subsequence of right tips has length less than \(r^2\). A decreasing subsequence gives nested spans
\[
                   x_1<\cdots<x_k<y_k<\cdots<y_1.
\]
Thin to one of at most three classes, with c off P or inside all spans, before all spans, or after all spans. We show that in each class \(k\le r+1\).

* With c off P or inside, set aside the first and last pieces. Start along P to \(x_2\). Traverse pieces 2 through \(k-1\) in order, alternating directions and moving inwards on the current rail. Go to the tip of piece k on the current side. Reach c through that piece, continue to \(y_1\) through piece 1, and follow the suffix of P.
* With c after all spans, start at \(x_1\) from the prefix and use the menus through piece \(k-1\) in the same inward fashion. Exit by piece k to c and take the suffix. The case before all spans follows by reversing P.

There is no repeated vertex. In particular in the first case c, if on P, is strictly between the two innermost tips, and neither of the two outer paths on P goes through it. This gives at least \(k-2\) independent choices. The two subsequence bounds imply the count by recording the increasing and decreasing ranks in the original list. A family of size \(O(|C|r^3)\) is therefore the most possible when each exit is assigned to one member of C, under the stated privacy within each class.

## The first cut

In \(X-Z\) choose as many disjoint patches off P of order at most K as possible with three starts per patch **jointly** linkable by disjoint paths to \(P-Z\). Write j for their number. Links may initially meet other selected patches. From the P ends trim at the last P visit before a patch and the first patch hit, using just the initial portion up to the first selected patch. Equivalently first stop each link at the first selected patch and then keep the suffix from its last P site to that hit. We have \(3j\) disjoint links, whose distinct ends in patches have been reassigned. At most \(2j\) hits belong to patches with at most two hits, so at least \(j/K\) patches have three or more. Choose three links at each of these. They meet the assumptions of the three-tip test, by using any two and a passage within that patch. Thus \(j\le K r^6\).

Let U be the \(3j\) original starts. Every other eligible patch J disjoint from all the selected ones has linkage rank at most \(|U|+2\) from \(U\cup V(J)\) to \(P-Z\). Otherwise augment the linkage retaining the occupied source arcs at U, giving three additional distinct starts in J. Apply the simultaneous separator lemma with parameter two, and include also the sites of the selected patches. Together with Z this costs \(O(|Z|+K^2r^6)\) sites, forming \(C_1\). Each surviving eligible patch has at most two disjoint links to \(P-C_1\) outside \(C_1\).

## The slot cut

Let D be the return core after this deletion. Every nonempty subset of D off P has at least two external neighbors in D, by taking a return through a site of the set. Every other component in \(X-C_1\) touching D has just one joint in D. Indeed any two D sites have disjoint links to distinct surviving P sites, by the one-deletion test and Menger, so an excursion between them would put its interior in D.

Call the maximal subsets off P with exactly two external neighbors in D slots. They are disjoint and nonadjacent by submodularity for intersecting sets and the two lost neighbors in the union for disjoint adjacent sets. Each connected component in a slot sees both poles. Every interior site lies on a traversal through its component between them, since a return through it has to use both poles.

Test a slot if its union with its two poles contains an eligible patch J entirely off P. Every eligible J in \(D-P\) lies in a tested closed slot. Indeed take a separator of at most two sites from J to \(P-C_1\) in D, allowing deletion of terminals. The union of components meeting the remainder of J has no P vertex. It is nonempty since J has at least three sites. It must have exactly two neighbors, hence lies in a slot. Every lost J site is adjacent to that union since J has minimum degree at least two. Thus each lies in the slot or at one of its poles.

For a tested slot its two poles have a menu of passages in the closed slot. If neither or only one is in J, link the poles disjointly to J, stopping at their first hits. This is possible because adjoining the pole edge makes the slot 2-connected: each component after one deletion reaches a surviving pole by the traversal property. The extra edge cannot occur in those two links. If both poles are in J use J directly. The selected passage may use the actual pole edge if present. The whole closed slot is reserved, even when some options use different components of its interior.

Choose a maximum family of tested slots with distinct poles all jointly linkable to \(P-C_1\) inside D. Trim at first P sites. The links miss all selected slot interiors, since entering and leaving one requires both occupied poles. Include with each slot its components hanging at internal sites in \(X-C_1\). This open enlargement has outside neighbors only at the two poles and in \(C_1\). It avoids Z and misses P. Therefore it has an actual contact c in \(C_1\), by the three-neighbor assumption. From either pole there is an approach to c through this enlargement, using the component with the contact, since each slot component sees both poles. The attached components have only their own joint in D. Thus the selected systems are private as required by the two-tip test after grouping by c. Their number is \(O(|C_1|r^3)\).

Finally apply the simultaneous separator lemma with parameter one to the selected pole starts in D. For any tested slot with both poles outside these starts, the augmentation argument bounds the rank increase by one. Include the selected starts in the deletion as well. A surviving return visiting any tested slot interior would have disjoint links from both poles to P, impossible. Every new return is an old return. Thus with the resulting C the new return core off P avoids all the patches in question, with the claimed cost.

**Scope.** This controls even patches at arbitrarily large approach costs. It does not bound the number of pieces hanging behind one joint after the cut. See [the packed path bound](packed_return_core.md) for an application and [the finite controls](check_path_menu_cut.txt). The shared-exit argument concerns one ordered path. It does not treat three tips on three unrelated members of a packing.

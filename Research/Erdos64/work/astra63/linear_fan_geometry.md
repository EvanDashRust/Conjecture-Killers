# Why the sparse singleton table already defeats all opaque-body comparisons

This is the graph part of [the linear-scale fan construction](no_raw_linear_fan.md). Use the finite template convention of [the earlier fan obstruction](no_raw_fan.md). An ordinary edge costs one and contributes one incidence at each end. A raw edge contributes **two** incidences at each end and carries a prescribed raw menu with label i. Templates may use each label on arbitrarily many edges. Ordinary edges form a simple graph. Check simple circuits, counting any raw loop or parallel pair as a circuit. Assume every such circuit has at most B ordinary edges.

For \(0\le t\le B\) assume the following entries of the table, with t an ordinary shift.

* A single raw menu hits a dyadic after shift t whenever \(t\le24\) or t lies within 24 of a power of two.
* A pair of menus hits after shift t except possibly for different labels i,j with \(t=4+|i-j|\).
* At least three raw menus always hit.

**Claim.** If a nonempty template with all counted degrees at least three except possibly one of degree two passes without any hit, there is a genuine **bare** dyadic-free simple graph of order at most the template order with the same one-defect degree requirement. In particular when there is no bare counterexample through that order no template works. This argument never asserts that the numerical arm menus are realizable.

Suppose there is no such bare comparison. Every nonbridge block W must then have at least two sites of counted degree below three within the block. We prove this by supposing at most one. A bridge also has both ends low as a two-site block even when raw. Consequently a block tree with more than one block contributes two distinct low sites from different leaf blocks. An isolated block cannot work either.

Every two edges in W belong to a common simple circuit. Thus its raw labels are distinct, and no circuit uses three raw edges. A raw edge and a bare path between its ends require bare length above 24 and farther than 24 from every dyadic. Loops and parallel pairs are impossible. W is simple. The ordinary subgraph has no dyadic. With no raw edge W already gives the forbidden bare comparison.

## One or two raw edges

Call a vertex suppressible if its unweighted degree in W is two and it sees a raw edge. They cannot comprise all vertices. In the one-raw case a cycle containing the raw edge uses at least 25 bare edges. In the two-raw case such a cycle through both uses at least five. Suppress all the indicated vertices, using one ordinary edge for each resulting path with suppressible internal sites and retained ends. The latter may initially coincide, allowing the test for loops. Call a replacement path with a raw edge a wire, including a single raw edge. The other retained edges are ordinary. Each wire with k raw edges has at most \(k+1\) bare edges, since between consecutive bare edges some raw edge is required.

A cycle in the compressed graph, even a loop or parallel pair, lifts to a circuit of W. The wires have disjoint interiors. If just one raw edge occurs, the compressed length differs from the original **bare count** by at most one. For a cycle through both raw edges, the compressed length is fixed. It equals
\[
             h=4+|i-j|+\sum_{\text{wires }S}(1-b_S)\ \ge3,
\]
where \(b_S\) counts bare edges of S. Such a circuit uses every wire, whether the two raw edges are in one wire or separate ones. There are thus no loops or parallel pairs in the compressed graph. All degrees are at least three except possibly one degree two. Every dyadic there needs both raw edges, so there must be two of them and h must be dyadic.

Contract one of the wire edges. It is on no triangle by the single-raw distance bound and \(h\ge4\). The graph stays simple. The merged degree is at least three since at most one of its ends was bivalent. Every old dyadic used this edge. A new dyadic must therefore lift to an old cycle containing the chosen edge with length one above a power. The single-raw case still contradicts the table, and h cannot be one above a power. This produces the forbidden bare comparison.

## The interior raw edges force actual two-vertex cuts

Take at least three raw edges. Choose one cycle C through the edges e,f with extreme labels \(i<j\). Their removal gives two oriented bare rails
\[
             A_0,\ldots,A_m,\qquad B_0,\ldots,B_n,\qquad
                         m+n=4+j-i .
\]
The edge e joins the first two sites and f the last two. Allow one stationary rail if e and f share a site. Any two disjoint longitudinal paths between the two end pairs, with either pairing and avoiding e,f, close to a circuit with e and f. Thus these paths use only bare edges and their total length is fixed at \(m+n\).

A resource is a chord of C or a connected component off C with its incidences to C. Every nonempty off-C component has at least two different contacts. Every edge outside C lies on a C-ear in its resource. For instance subdivide that edge and take a two-fan to C in the 2-connected graph, stopping at first hits.

Take an ear containing a further raw edge with label g. The ear cannot use two raw edges, since one arc of C supplies at least one more. Its ends are on opposite rails since otherwise a complementary arc contains both e and f. Write \(A_a,B_b\) for the ends and t for the number of bare edges in it. Closing it in both directions gives
\[
        a+b+t=4+g-i,\qquad
        m+n-a-b+t=4+j-g .
\]
It follows that \(t=2\) and \(a+b=2+g-i\).

The resource of g has **no other contact**. It is not a chord by \(t=2\). From another A contact take a path through the open component to a first interior hit of the ear. If the hit lies on the B side of g along the ear, a same-rail passage through g is possible. If on its A side, use the new entrance to get another g-ear with the same B contact. This contradicts the prescribed coordinate sum. The B side is identical. Hence different raw labels occupy different resources.

We call \((a,b)\) a state if deleting \(A_a,B_b\) separates all strict prefixes of the two rails from all strict suffixes. Include the two end states. Every pair obtained from g is a state. Otherwise there is a C-ear from a strict prefix to a strict suffix, by cutting a connecting path at its C visits. It cannot be in the resource of g. For opposite rails the two ears give an interlacing replacement retaining both e and f and using g, impossible. For a same-rail bypass between sites strictly flanking the g contact replace that open C segment. The new circuit retains e,f and so is again bare elsewhere with the same total length. The g-ear now extends along the vacated original segment from its old contact to one flank of the bypass. Its interior misses the new circuit. It has more than two bare edges, contradicting the preceding computation on this new circuit.

All the g states occur in a common coordinatewise order by separation, with strictly increasing sums. Enlarge their list together with the end states to a maximal chain of states. Each resource at a state has all its contacts in either the closed prefix or the closed suffix. If both, it has exactly the two cut contacts and is called transverse at the state. Otherwise its side changes monotonically as the chain increases. Assign each nontransverse resource to the one step between successive states where it changes sides. It has all contacts in the corresponding pair of closed rail portions. The resources of all the additional raw edges are transverse.

At each end the coordinate distance, measured as total movement on the rails, to the nearest additional raw state is at least three, by \(a+b=2+g-i\) and its reflection. Between the initial state and the first raw state, or between the last raw state and the end, we therefore have an end section of length at least three without an internal low site. Indeed the two open sections are disjoint and W has at most one low site. Include in that section the resources assigned to its steps and those transverse at strictly internal states. Orient from the chosen end, calling its closing raw edge e again. The two end contacts of e need not be full within the bare portion. Every other site except the far boundary pair keeps all incidences, and all such incidences are ordinary.

## A step cannot move both rails

Consider one step in the selected end section. Use its two closed rail portions and all assigned resources. Add two markers between the respective boundary pairs, for the moment supposing both rails move. The markers are disjoint and do not duplicate an actual edge, since transverse resources are set aside. Every interior site off the four boundary sites has degree at least three in the actual step. Any pair of disjoint tracks between its boundary pairs in either order extends along the old rails to a circuit with the original two extreme raw edges. Thus its price in bare edges is fixed.

First remove any nonempty connected side avoiding the four boundary sites with at most two exterior neighbors. With fewer than two contacts restoring the one possible joint and pruning a leaf if necessary gives a forbidden bare one-defect comparison. With contacts x,y retain all edges of the side up to its two contacts. Every through path substitutes at equal endpoints. This side has **two different through lengths**. In fact a nonthrough branch hanging from one joint would itself yield a one-defect comparison. Thus it is a block chain with possible terminal leads. It has a nonbridge block since all internal sites are full. Its entrance and exit have degree at least two there and all other sites have degree at least three. Apply [the fixed-pair two-spare theorem](fixed_two_spare_step.md) to this bare, square-free block, and append the other blocks. The different transits show that no longitudinal layout can use this side. A path entering the side on such a layout would have to traverse between its two contacts, and the companion could not meet it. In particular the side is disjoint from the original tracks internally.

Compress this side to a link, coalescing a possible parallel with another link or a marker. Keep the two original lengths as actual options on the link. Iterate, restoring all earlier internal pieces when doing a further two-contact test. More precisely each link represents all its accumulated actual edges and pieces, private off its two ends. At each removal the expanded interior and incident links retain all original stars there, so the same chain proof applies. A layout using an earlier compressed link can be expanded in two ways, impossible. Links between the two vertices of one marked pair are never needed in a layout. The original tracks thus persist, every removed interior lies off them, and no new nonterminal graphs need to be presumed full after the contractions.

When no such side remains, the resulting simple graph with the two markers is 3-connected. Indeed after deleting at most two sites, every component contains a surviving marker end. Each surviving marked group is joined by its marker if necessary. A separation must therefore leave two groups and must cut both rails, so exactly one site was deleted on each. This would be a strictly intermediate state. To check this last implication in W, a strict cross-cut path can be split at C contacts to produce a proper ear crossing the two deletions. Its resource must lie in the present step, since all other resources are on one closed side of the step or are transverse at its ends. The ear connects surviving prefix and suffix contacts, which remain connected to the corresponding surviving ends on their own tracks. Its open excursions through compressed pieces can be replaced by their links, contradicting the separation. Such a state was excluded by maximality of the chain.

Every edge on a cycle after removing both markers belongs to a layout, by [the port and independent-edge proof](indispensable_strip.md#nontrivial-pieces). Here one uses the three-edge criterion in the compressed 3-connected graph only. In particular all cycle edges outside the markers are true bare unit edges, since a compressed side in a layout is impossible. No square or octagon can be present there. Apply [two marked edges](two_mark_step.md) in this same graph. It gives layouts of two different prices. Neither can use a compressed link, so these are genuine different totals in W, the desired contradiction.

## Finishing at the first three steps

We use a small bare comparison. In a connected graph take two distinct terminals of positive degree, with all other sites full except possibly one further site of positive degree. A terminal path exists with length at most four or within three of a dyadic, provided the graph is dyadic-free and all bare one-defect comparisons through its order hold.

To see this prune the possible nonterminal leaf first. Its neighbor can become a bivalent, and all remaining nonterminals except at most one have degree at least three. Peel terminal leaves, moving each terminal in by one after its incident edge. Each moves at most once except for one additional step when it reaches the sole spare bivalent. If the ends meet, the short path suffices. Otherwise when both have degree at least two take their edge if present. If absent add it. This creates a one-defect comparison at the same order, hence a forced dyadic through the new edge. Restore the peeled leads. The resulting through price is a dyadic minus one plus at most three. The comparison used no inserted vertices.

A transverse resource at either of the first two positive movement totals in the chosen section gives this small through test between the current paired sites. Apply it to that resource with just its two contacts. Appending the two rail prefixes back to e gives a one-raw circuit whose bare price is at most six or within five of a power, impossible. These states, if present, are strictly interior.

At any step starting at total movement zero, one or two, one rail is stationary by the previous section. Denote its site by v and the moving start and end by x,y. If v meets an assigned resource, the bare step is connected. Use the same small test from x to v, with y allowed as the one possible further loss. Add the rail prefixes as before. This is impossible. If v meets no assigned resource, use the connected portion with poles x,y. All interiors are full. Any nonempty interior would yield two different through lengths by the block-chain argument above. Thus this step consists of just a single bare edge advancing one rail.

Consequently the first three steps are single bare edges and the intermediate states have no transverse resource. One rail advances at least twice. Its first new site has already been left behind by the third step, and all its incidences are accounted for in these steps or the intermediate states. It has just two bare incidences, contrary to fullness there. This proves the block assertion and the claim.

The proof is a finite implication about the specified opaque-body model. A numerical template satisfying the hypothesis would yield a bare one-defect witness by the comparisons just described. It supplies no example of a physical arm menu with the numerical table.

The [finite control](check_linear_fan_geometry.py) checks the wire lengths, the two kinds of straddling comparisons and small stationary or moving steps. Run `python -B check_linear_fan_geometry.py` for [the receipt](check_linear_fan_geometry.txt). This is separate from the full written argument.

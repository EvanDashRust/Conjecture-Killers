# A uniform bound for unary stretches with clean exact nonbridge transitions

Use the actual fixed-slot assumptions and all-order comparisons in [exact two sites](exact_two_sites.md). We use the following local consequences. They can be required outside a negligible number of original records, with fixed constants chosen in the order below.

* The underlying failed blocks are bare. Each consecutive chain of bare bridges in a unary stretch has at most \(U+1\) edges. This is the unary estimate of [failed depth projection](failed_depth_projection.md) at the interior sites of that chain. Any interior site has a decoration, chosen among a bare D, direct nonbare slot V, an R, or a successful W with the unit change at both prescribed exits. In R a bare edge leads to an additional site with a D and a nonbare direct slot there. Prefer D, V or R whenever available. Distinct chosen W sites are not adjacent along the chain.
* Each nonbridge transition between its entrance u and unique continuing site v is exact. Its entire selected two-terminal core is a simple bare nonpath, every u,v traversal has the same length, and it is the union of such traversals. Each internal bivalent has a private direct decoration. For this transition alone a common fold of these decorations is simple and dyadic-free. It suffices to select a 2-connected subcore with these properties. No common fold involving bridge-gap W sites is needed.
* Use the direct-pair test of [true slot contacts](true_slot_contacts.md) on all fixed-length bare connectors needed below, anywhere along the failed chain. This is a test on **actual direct** slots at the two ends, including a D one step into an R. Outside negligible records, each such pair has bounded sum of maxima in terms of the connector length and fixed data and gives no power, including two for a duplicate. The negligible-exception interpretation is simultaneous at each fixed length, by selecting one witness per offending original record.

**Result.** The total number of consecutive unary blocks in the stretch is bounded by a fixed constant. It need not be known that all their decorations fold jointly. In particular the proof uses no power bound and no power assignment for a W separating consecutive direct contacts in a bridge gap.

## Marking the transitions and gaps

The exact nonbridge transitions have length \(3\le l\le E\) and bounded D/V prices by [exact two sites](exact_two_sites.md). Their bare orders are bounded as well. Indeed the flattened parallel parts are binary, each alternative starts and ends with one bare edge, and a strictly nested parallel part has length at least two less. The outer part of a 2-connected exact transition is parallel, since a series junction would be a cut vertex. Length one is impossible by simplicity and length two would give a square.

Choose any through route in every transition. Every position of this route including both endpoints has a bounded power arm to a label. At an internal bivalent take the prescribed D or the power choice of the direct slot. At a split or merge take the unused-alternative power arm of [exact two sites](exact_two_sites.md) from that pole avoiding the opposite pole. If several such roles are available at a vertex, choose just one. This applies also at a common pole of successive transitions.

The power arm uses bare edges until one final direct contact. If a slot was represented by a price-preserving lead redistribution, take the corresponding original passage at the same price. The actual arm avoids the rest of the through route. Arms from different positions have disjoint interiors away from the actual labels except possibly for the two poles using the same unused alternative. These exceptions form a matching. Indeed distinct unused alternatives at traversed parts have disjoint interiors even for nested parts, since the inner traversed part lies in the chosen outer alternative. Inside any one transition there are at most \(\lfloor(l+1)/2\rfloor\) exceptional pairs.

Along any gap of g bare bridges between two consecutive transitions, mark every D, V or R position among the \(g-1\) interior positions if \(g>0\). In R take the two bare steps to its rigid label. For a direct contact use an actual power choice as in [mixed aligned](mixed_aligned.md). A direct contact here is at bounded distance from a direct contact of an adjacent transition, since \(g\le U+1\) and that transition has a bounded bare order and contains an internal bivalent. Thus this price is bounded by the direct-pair test even if no second direct site occurs in the bridge gap. There are at most \(\lfloor g/2\rfloor\) unmarked positions since W sites are nonconsecutive. At \(g=0\) the common pole was already marked once.

All assigned powers \(p_i\) are now at most some fixed H. First choose the unary bridge bound and exact-transition bound. Next apply the direct-pair maximum test at the fixed connector length just specified. Only then fix H and a power \(R>2H+E\).

## The two images

Look at the part from the first nonbridge entrance to the last nonbridge exit, containing k transitions of lengths \(l_i\) and total bridge-gap length G. Index route positions from 0 through \(n=G+\sum_i l_i\). If k is zero use the pure bridge bound. With M marked sites and b exceptional pairs we have
\[
            M\ge n+1-G/2,\qquad
            b\le\sum_i\lfloor(l_i+1)/2\rfloor\le\sum_i(l_i-1).
\]

For each marked i take \(i+p_i\) and \(i-p_i+R\). An equality of two first images, or two second images, would give a connector plus the two arms of cost twice the larger power. For an equality \(i+p_i=j-p_j+R\) we have \(i-j=R-p_i-p_j>E\), so this is not an exceptional pair. It gives the price R. All these tests use a bare connector of bounded length, at most \(R+2H\) including the initial bare portions of the arms. Thus any nonexceptional equality contradicts the direct-pair test at that fixed length. An exceptional pair can lose at most one image because the two same-sign equalities require opposite nonzero differences of the prices. Both images of each site are distinct and lie in \([1,n+R-1]\). Consequently
\[
                 n+2+k\le 2M-b\le n+R-1.
\]
So \(k\le R-3\). Restoring the initial and final bridge strings gives at most \(k+(k+1)(U+1)\) blocks in the entire unary stretch. This uses no assumption about the relative sizes of different successful W's.

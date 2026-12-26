# A local rigidity theorem for chains of bivalent ports

This complements the [positive exterior-sensitive reductions](finite_descent.md). Here the replacement is chosen before seeing the exterior or its coloring. All graphs are finite and simple. A port has degree two in the old piece and bears one exterior incidence. Every other site of the old piece is cubic. A price is the number of edges of a simple path.

**Obstruction.** There are dyadic-free pieces of arbitrarily large order for which no smaller replacement works uniformly over all path exteriors, even allowing at most one degree loss, arbitrary new degrees above the requirements, changes of the interior pairing on repeated visits, and a lift to a different power. They include the following two families.

1. Take a disjoint union C of cycles. Attach to it a collection of disjoint chains, each with at least two ports and with the number of ports different from four. Each chain joins its two ends by one edge each to two distinct vertices of C. Each vertex of C receives exactly one attachment.
2. For \(J(a,b)\) take the cycle \(2,3,6,7,4,5,2\), attach the single port 1 at 2 and 7, and join 3 to 4 by a chain of a ports and 5 to 6 by a chain of b ports. Here a and b count internal vertices on these joins. The statement covers every dyadic-free member with \(a,b\ge2\). In particular the [rotation tail](rotation_core.md#two-fixed-links-and-seven-independent-exits) is \(J(2,5)\).

Assume the old piece is dyadic-free. For the first family only the single prices one, two and three are needed for the obstruction. For the second, prices through four suffice, and the use of four is sharp over this family. The obstruction does not require a bound on the degrees above their minima in the replacement.

The interface has the same rules as in [the path criterion](finite_descent.md#a-criterion-allowing-different-pairings). Retarget each retained exterior edge at one new site. One may instead join two exterior ends directly, or identify ports at a common new site. Either omit at most one incidence, leaving all new sites of degree at least three after attachments, or retain all with at most one new bivalent. Distinct exterior endpoints are sufficient for the negative result. A direct join or a merger already fails the uncolored single-price test at minus one or zero. We may therefore work with distinct retained ports and no direct joins.

It suffices to show the impossibility of a smaller square-free replacement having all required short single prices also in the old piece. A square would already be a forbidden internal cycle. If a new price is missing, [the separated path construction](finite_descent.md#necessity-even-on-one-path) supplies an exterior with an actual new dyadic while the old graph has none. This applies even if a prescribed port must occur last along the path.

## The cost of missing a chain edge

Refer to a vertex off the ports as an interior site. In the old piece each such site has exactly one port neighbor. The old port graph is a union of paths, possibly including the single port 1. If it has k components, there are precisely \(2k\) old interior sites. Each endpoint of a nontrivial chain has one neighbor in C. Call these endpoints corners. A port strictly inside a chain has no neighbor in C.

Only old chain edges can remain as port edges. Two different ports can have a common neighbor in the replacement only at distance two along a single old chain, since the price two has to occur in the old piece. These pairs form a disjoint union of paths. Thus an interior site of the replacement has at most two port neighbors. Two such sites cannot serve the same pair, by square exclusion.

Suppose a new interior site joins p and q, which in the old chain surround a middle site w. **If w is retained, both old edges pw and wq must be missing.** Indeed the presence of pw gives a three-edge path from w to q via p and the new site. The old edge wq precludes price three there by square exclusion. The other case is symmetric.

Write m for the number of missing chain edges with both ports retained, and t for the number of replacement interior sites serving two ports. Apart from a possible omitted middle port, each of these t incidences with a middle corresponds to a different adjacent pair among the m missing edges. Thus, with \(\epsilon=1\) if the omitted port is strictly inside an old chain and zero otherwise,
\[
                  t\le\max(0,m-1)+\epsilon .
\]
If the old port graph on the retained sites has k' components, then at least \(2k'+2m-\delta\) edges to interior sites are needed, where \(\delta=1\) if every port is retained and zero otherwise. This follows by summing the required internal degrees at ports and subtracting twice the retained chain edges. If i denotes the new number of interior sites,
\[
           i\ge2k'+2m-\delta-t,\qquad i\le2k-\delta .              \tag{1}
\]
The upper bound includes the strict order saving. In particular, omitting an internal chain site is impossible, since then \(k'=k+1\).

If all ports are retained or one corner is omitted, then \(k'=k\). Equation (1) forces \(m=t=0\), \(i=2k-\delta\), and equality in all port demands. Every new interior site serves exactly one port and needs at least two neighbors among the other interior sites. In the case of retaining everyone the sole loss must be at a port. Call an interior site serving a port p a contact at p.

Here is the price-three rule for different labels. An edge between two contacts requires their labels either to be at distance three along an old chain or to have neighbors in C adjacent to one another. These are all the possibilities for a three-edge path in the old graph. A mixed pair of internal steps, one at a port and the other at an interior site, would require an interior site with two different port neighbors. Also, a contact cannot be adjacent to two contacts at a different common label, since that would give a square through their shared port.

## No isolated port

First take family 1. When all ports are retained the missing contact belongs to a corner. No two corners have chain distance three by the restriction on four-port chains. Among contacts, an edge must therefore correspond to an edge of C. The contact at either neighbor in C of the missing site has at most one possible interior neighbor left, impossible.

If a corner of a chain with at least three ports is omitted, its old next site now needs a contact. That port had no old interior neighbor. It can use only a partner three positions along its old chain, with at most one such retained partner. This cannot supply the required two neighbors.

If a corner of a two-port chain is omitted, its mate becomes isolated and has two contacts. The old interior site at the omitted corner has at least one neighbor in C whose port is different from the mate. The contact at this third label has lost one of its two possible neighboring labels. It still cannot use both contacts of the mate. This completes the first family.

## One isolated port and a six-cycle

Write s for the isolated port 1 of family 2. The possible chain sizes are two or at least five. A three-port chain together with the two-edge path through s and two opposite single edges of C gives an octagon. A four-port chain with a three-edge arc of C also gives an octagon. Both chains cannot have two ports, since their two three-edge joins and two single edges make an octagon.

The four corners come in two matched pairs from the two edges of C off the neighbors of s. Each pair has one corner in each chain. Among different corner labels price three is possible only in a matched pair. Price four is impossible at a matched pair. Indeed its two distinct interior neighbors are adjacent in the six-cycle and have no common neighbor. A route using the short chain from one of the two corners, if present, reaches the opposite core position, which is at distance two from the other corner's core position. Such a route costs at least five. A route using the path through s cannot help at price four either. Finally, between the two ends of any chain with seven ports, price four is impossible. The chain price is six and the two attached core positions are opposite. They are not the two neighbors of s or those of a common intermediate vertex.

If all ports are retained and a corner loses its contact, the contact at its matched partner can only see contacts at s, at most one of them. If the loss is at s, each corner contact must be adjacent to its matched contact and to the single contact at s. This gives the forbidden price four between matched corners. An omitted corner of a long chain fails as in the first family. For an omitted corner of a two-port chain its matched partner can only see contacts at s, again at most one.

It remains to omit s. Now \(k=3,k'=2,\delta=0\) and \(i\le6\). By (1) either all chain edges are retained, or exactly one is missing and six distinct contact sites supply the six required incidences. In the latter case, if a long chain loses an edge with an internal endpoint p, its new contact can only use partners at distance three on the chain. The other endpoint of the missing edge is at distance one. Only the two chain ends are other possible partners. For an edge incident to a corner, p is too near that corner to use it. For an edge between two internal ports at most one of them can be three from both ends. Thus at least one new contact cannot be supplied. If the missing edge was the sole edge of a two-port chain, a contact on the other chain could only use the two contacts at its matched corner, and cannot see both.

Suppose then that all chain edges are retained. The four required corner contacts have up to two additional sites available. Each additional site is either an extra contact or has no port neighbor. Every contact needs two interior neighbors. Every site without a port needs three.

* With no extra contacts, each matched pair needs two different sites without ports, since a common one would give the forbidden price four. Thus both sites have to be present. Each contact has exactly one of these neighbors and its matched neighbor. The two sites without ports now need an edge to one another, which completes a square with either matched pair.
* With one extra contact there is at most one site without a port. If a corner was duplicated, the opposite matched pair must both see the single site without a port, impossible. If the extra contact is at an internal port, both contacts of the other chain must see that site without a port. Their matched partners therefore cannot use it. To be supplied, both of the latter contacts must join the extra contact on their chain. Its label must be three from both ends, so there are seven ports on the chain. This gives the forbidden price four between its ends.
* With two extra contacts there is no site without a port. A corner having only its mandatory contact needs a compatible contact beyond its matched label, even if the latter is duplicated. Duplications alone cannot suffice. With exactly one extra contact at an internal port, some corner of the other chain still has just one contact and no further compatible label. Thus one extra is required in the interior of each chain. Each then has to be three from both ends, again giving a forbidden price four.

This proves the obstruction with no restriction on how long the chains are.

## The scale and the last required price

Family 1 permits unboundedly many chains and even connected examples. Start with an arbitrarily large cycle of even nonpower length. Pair up its vertices, attaching a separate chain at each pair. Take the numbers of ports on the successive chains to be powers of two, each larger than the initial cycle length plus the sum of the earlier full joins plus one. Any cycle using a chain must traverse that whole join. Its largest join therefore places its length strictly between consecutive powers.

In family 2 take \(a=b=2^h\), \(h\ge3\). The part off the long joins has cycles of lengths five and six. A cycle using one or both joins has length strictly between \(a\) and \(2a\), or between \(2a\) and \(4a\), respectively. For one join the off-join path uses at most six edges on seven sites. For two joins the off-join edges form disjoint paths on those sites. Hence these tails are dyadic-free at arbitrarily large orders.

Identify the two interior neighbors of s and discard the duplicate edge to s. The new piece is one vertex smaller, has a single loss at s and may have high internal degree. Its remaining core is two triangles at a common vertex. It is dyadic-free by the same large-join bound. Every port price through three still lifts. Chain prices are unchanged, and every price three through two interior sites still corresponds to old adjacent attachments, using the appropriate neighbor of s. But each matched pair now has a four-edge route through the merged vertex. Thus the fourth price in the obstruction is essential. The [independent control](check_parity_caps.py) verifies the two eight-port chains directly. Its [receipt](check_parity_caps.txt) also accompanies the exterior-sensitive reductions.

These arguments exclude a uniform shortening of the stated kind. They do not exclude replacing a larger region, using outside information, or supplying a different replacement for each exterior.

# A forced rigid end and complementary prices at a one-sided offer

31 December 2026 UTC. A further reduction on a deficient pair of [the tight ladder analysis](tight_two_pole_ladders.md). No assertion is made here that the remaining rigid case cannot occur. The restrictions apply before any need to select a numerical cutoff for how large a power arm must be.

## 1. Complementary images

Let W be a connected open piece with three distinct boundary vertices \(x,z,y\), nonempty incidence to each, no boundary edges. All open sites are full counting these incidences. Use a simple dyadic-free graph of order below the one-defect minimum N. Every x,z turn (a proper path with open interior in W) has the same residue modulo \(g\ge2000\). Take x as the powered end, z the unserved end. In the application these are the two ends of an unused alternative of a maximum path, with y the result of successfully folding the exterior incidences of this individual piece.

A pair of different proper x,y prices \(a,b\) with dyadic sum can count as **four images at x**, even if the piece offers no power at all at z. The corresponding arithmetical test is as follows. At one position i with chosen complementary prices use
\[
                         i+a,\ i+b,\ i-a+D,\ i-b+D
\]
where D is a power exceeding twice all chosen prices. Ordinary individual power offers elsewhere count as self-complementary choices. Two coincident plus images at \(i<j\) give a power by using the complementary price at i, and two minus images by using the complementary price at j. Opposite signs give D using the actual displayed prices. Within the single pair there is no equality since the shift is large enough.

These are genuine cycles for a common physical y when different pieces are private off y and the relevant positions. For distinct labels, in the usual sparse-owner application discard the long prices and take maximal disjoint short spans as in [mixed service](mixed_maximum_service.md). A collision from different offers is projected by using the indicated complementary price in its own piece. The second price need not be used simultaneously there. The same proof works for a collision at the very same position between different pieces, since the two displayed values before translation must coincide.


If selected for this use, count at most one complementary pair per piece; no other offer in that piece is necessary. For a high pole giving just a power and a different complementary pair, use only the latter. Cost and multiplicity of the support claims increase by at most a constant under this convention. Thus one may further restrict a putative tight family to have **no nontrivial complementary sum** even at a single pole.

## 2. A single failed piece

Assume the following situation:

* the proper through prices at x,z are variable, with no power or complementary pair;
* no proper z,y price is a power, and the proper x,y prices contain only the one power P;
* there is no nontrivial complementary pair of proper x,y prices;
* x has two incidences and z has one in this piece.

The degree at y is at least three by the [two-spare test](fixed_two_spare_step.md): the proper x,z core, containing a nonbridge chain block, has at least three bivalent internal sites. Every such site needs a direct incidence to y or a hanging part reaching it. As usual a hanging part seeing no y would lie behind one site, impossible by the one-defect comparison. In these tests the x,z core is the union of all simple x,z passages with y omitted, with its serial chain of blocks. Each incidence from either terminal belongs to that core by connectivity of W. All its through subexpansions inherit the congruence by substitution.

Here are some consequences for the x,y powers and shifts.

1. A power path from x to y of price P starts through **each** of the two x edges. Moreover some two such paths have different first edges and different last edges. Indeed identify x,z,y on just their incidences and omit any one of their edges chosen in advance. The merged degree remains at least three unless there is a duplicate, with at most one interior degree loss. A forced dyadic, or a duplicate, therefore opens to P on the x,y contacts. In the bipartite graph joining the possible initial edges to the possible final edges, no one incident edge on either side covers all pairs. Two disjoint pairs follow, for example by the elementary matching-cover theorem.


2. Every two such P paths meet internally by the doubled cycle. Whenever swapping their tails at a shared vertex would leave two simple x,y paths, that vertex occurs at the **same index** on both. The two lengths sum to \(2P\) and must be equal by assumption. This conclusion requires simplicity after switching; it is not inferred at a reversed list of common vertices.
3. A proper x,y price \(Q-1\) exists for some power \(Q\ge4\). Omit z and add an edge xy. Only the lost neighbor at z might still be bivalent, and a forced dyadic uses the added edge. More generally when a new edge is added from x to **any** nonneighbor in W or to y, it gives such a length to that vertex after z is deleted. With y not prescribed as the destination it may then be used internally. Also, there is a z,y power via x. Identify z,y and keep x as the one bivalent. A duplicate giving a proper price two is already excluded, and a forced power must use x internally.

## 3. Only one nonbridge terminal block

Consider any proper initial subchain from z to an articulation u of the core with \(u\ne x\). Restore the incidences to y at its interior bivalent vertices, using their complete private decorations. Such a subchain cannot contain a nonbridge term or have length at least three when a path. In either case it would have at least two such interior bivalents, using the two-spare argument in the nonbridge case. Identify z with y, keeping u if its degree is at least two or pruning it when a leaf. The merger would be full before the possible pruning, so there is at most one remaining deficiency. A duplicate or a dyadic would give the prohibited proper power from z, since x lies outside the comparison. There is no original edge from the boundary pole z to the restored y.


Thus the through core consists of a nonbridge block C starting at x and ending at w, followed by a one- or two-edge path to z. Write r for the length of that last path. A final nonbridge block cannot itself end at z since z has only one incidence. The degree of w in C is two. Indeed C already has at least three restored bivalent incidences to y, so if w were full the comparison on C with its restorations and without the terminal path would have at most one bivalent (x).

Use the reduced series, parallel and rigid decomposition of C opened at an additional x,w marker. In a root link or parallel alternative starting at x, call a branch long if its maximum price is at least three. A long branch supplies a **proper** x,y power inside that branch with its bivalent restorations, possibly using its other pole. To see this, use its two interior bivalents at least, as before (a nonpath has at least three). Identify x,y and prune the far pole if a leaf. No claim is needed to avoid that far pole in this test. For a parallel root the far pole is w. For a rigid root the two links at x have different far poles. In any case two such long branches cannot both be present:

* at a parallel root both far poles w can actually be avoided. With two alternatives each has one incidence at w by its degree two, so it is pruned in both tests;
* at a rigid root the far poles are distinct and the two link interiors are private.

The two powers would therefore be distinct by doubling, impossible. A parallel root has an alternative of length one or two, and the x,z passage residue then lies in \(\{2,3,4\}\) modulo g. Thus, apart from these residues, the only possible root is a simple rigid skeleton.


## 4. A severe restriction on the long wing at x

For a rigid root choose x as its first terminal. Use the bands and their two-link seams as in [clean strands](clean_strands.md#decomposition-and-clean-pieces). Put \(q=g/\gcd(g,2)\). Every link internal to a band has price zero modulo q by the [interior-link identity](interior_weights.md). The two initial link prices agree modulo q, and likewise the two prices on every seam and the two final link prices. Indeed one may choose either entrance to the next band and walk within the connected band to a fixed exit contact. The within-band links all vanish modulo q. More explicitly one can prescribe any one of the two links at each longitudinal cut independently, joining the incoming and outgoing contacts inside each new band by a simple path, possibly trivial. This is an actual skeletal path from x to w, so comparing two choices proves the assertion cut by cut.

Consequently, for the first two links their common residue is one or two by §3. If they are both short they have the same actual price. In case of one long link, let t be its inward endpoint. **Every** P path starting on the short-link side must pass through t. Indeed the long link gives a P inside that link and its restorations. A path entering the long link from outside it after starting through the other incidence can do so before its endpoint y only at t, since x is already used. Avoiding t would give two internally disjoint P paths and a doubled cycle. By §2 there is an actual P path starting through the short incidence.

If the rigid chain has only j bands and offers a price below T on at least one link of every seam and at its final pair, then the through price at x,z has residue in the sum of those small ranges and the first and last shifts. For integer \(T\ge3\) this is a subset of
\[
                         [1,\,4+j(T-1)]\pmod q .
\]
The initial link and final path to z cost at most four together in this formula.


For the disjoint pole pairs of the tight ladder, whose spans on each path are laminar and each at least g, a fixed residue class modulo q can pay at most \(O(t/q)\) pairs in total, with t the summed path lengths. Restrict to that class. The leaf intervals have disjoint edges and length at least g; unary advances occupy disjoint edge lengths of at least q; branch count is at most leaf count. Thus in the asymptotic regime \(g\to\infty\), all but \(o(t)\) deficient pairs have a rigid root in §3 and either arbitrarily many bands or **both** links on some seam or the final pair are arbitrarily long. For instance take \(T=\lfloor g^{1/4}\rfloor\) for both thresholds; the excluded residues number \(O(\sqrt g)\). No assumption on the through residue of the single rigid root was used to generate this dichotomy.

The [finite checks](check_deficient_rigid_end.py) verify the complementary image arithmetic, the band combinations and a negative control for overly general path switches. These are necessary conditions, not a proof that a growing family of these rigid pieces is impossible.

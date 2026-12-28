# Excluding the odd-factor variable case

Use [projected turns](projected_turns.md), [unpaid positions](odd_positions.md) and [the interval counts](odd_intervals.md), with their hypotheses and sparse preparations. In particular the full turn gcd is \(g=QO>2\), Q a power of two including one, O odd and at least three. Write \(s=g/\gcd(g,2)\). We prove a contradiction in the fixed-slot **tagged** law at any such g. The argument does not require actual payment of every remaining later contact.

We use all fixed finite common folds on paid contacts from Vivian [Pass 311](https://github.com/EvanDashRust/Conjecture-Killers/blob/ee581415836925312d2aafe43ccf949eebf77b24/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-311.md). Any fully paid two-terminal part of a variable block, with no live corners internally, is exact if each passage extends to a live turn. This is [the W-free power argument](live_cap.md#each-expansion-is-exact). The finite power marking bound and the G-incidence statements use the [base-rooted transfers](live_cap_transfer.md). A finite nonbridge with at least three live corners necessarily has a variable turn by uniqueness of the exact mate. A bridge cannot vary here since the core is bare.

## A block with three or more live corners

Suppose B is such a block. If every nonlive bivalent of B is paid, [the live-cap calculation](live_cap.md) applies. It uses no group at a live corner in the reduction of B. Its only residual has g exactly four, already impossible since O is greater than one. Otherwise there is an unpaid nonlive bivalent x, and it has an exact mate by [the payment convention](odd_positions.md#the-payment-convention-including-an-exact-mate).

Consequently B is series-parallel as a graph, by the exact decomposition at this pair. In particular it has no 3-connected simple minor on at least four vertices. For an elementary check one may construct a tree decomposition with bags of size at most three and with both poles in a common bag for each two-terminal network. A series join uses a new bag on its two exterior poles and the joint, and a parallel join uses a bag on the shared poles. Attaching the child decompositions gives the assertion inductively. This width bound is preserved by deletions and contractions, identifying the contracted sites in the bags. A 3-connected simple graph of order at least four cannot have it. Remove bags contained in neighbors. Any remaining tree edge then has intersection of size at most two and separates nonempty vertex sets.

Add the temporary live cap c and take its unique central rigid skeleton T as in [live cap](live_cap.md#capping-the-live-corners). Consider the private two-terminal expansion of an edge of T minus c. It has no live interior site. Its decomposition at the two link ends cannot have a rigid node. Indeed its completion by the pole edge is a minor of B by contracting a real exterior route in T minus c. Each descendant capped skeleton is likewise a minor by contracting outside and inside expansions to the corresponding links. The artificial edges incident with c do not enter this minor.

If the expansion varies, take a minimal varying node. It cannot be series since a sum of constant prices is constant. Thus it is parallel, with each alternative exact. All their lengths agree modulo g by extending through the expansion to a live turn. Each alternative is avoidable at both ends, using an opposite alternative on such a turn. The open interiors are private. Since the block has at least three live corners the core incidence tree branches. Hence every alternative has the [spacing including both ends](odd_positions.md#spacing-in-an-avoidable-exact-link).

* At \(Q\le2\), every alternative has length at most two, impossible for unequal congruent lengths.
* At \(Q=4,8\), each has length at most nine while \(g\ge12\), again impossible.
* At \(Q\ge16\), the longer of two unequal alternatives has length greater than \(g\ge3Q\). It has excess at least three and the other has excess at least minus two. Their two real routes form a cycle longer than Q with strictly positive excess, impossible by the [cycle count](odd_intervals.md#links-with-all-gaps-at-least-three).

All expansions are therefore exact. Let their lengths be \(w(e)\). The [three-tail calculation](live_cap.md#a-weight-lemma-using-three-tails) gives \(s\mid w(e)\). Each expansion is itself avoidable at both ends on a live turn by deleting its edge in T and using a two-fan to c. Apply the same spacing statement to the whole expansion.

* At \(Q\le2\) the length bound two contradicts \(s\ge3\).
* At \(Q=8\) the bound nine contradicts \(s\ge12\). At \(Q=4\), \(s\ge6\), so if an expansion exists it has a cut because a paid length is at most three. Its first step reaches D by the [small two-part count](odd_intervals.md#small-two-part). From the near end, on a live turn avoiding the expansion, this gives a private power arm of cost two, contradicting \(p<Q/2\).
* At \(Q\ge16\) every length is at least \(3Q/2\). A cycle in T minus c contradicts the final assertion of [the full-spacing count](odd_intervals.md#links-with-all-gaps-at-least-three), with all its markings lifted inside the respective private links. Even in the possible saturated case the seven-step spare move is internal.

This rules out every block with three or more live corners.

## Two live corners, an exact pair and the principal circle

Choose any variable nonbridge B with just two live corners p,q. Such a block must now exist. If there is no unpaid nonlive bivalent, the W-free power argument applies to B itself and forbids variation. Otherwise choose one such bivalent x. It has an exact mate y. At these exact poles, B is a parallel part with exactly two outer alternatives of a common length D. Indeed 2-connectivity precludes an initial series separation, and degree two at x permits just two alternatives. All proper parallel constituents have only paid nonlive sites internally, by [the proper-parallel argument](odd_positions.md#a-paid-proper-parallel-interior). A possible interior **live** corner is handled explicitly below.

Call the circle obtained by replacing the maximal proper parallel parts by links of their exact lengths the principal circle. Each of its two arcs from x to y is a serial route with independent choices through its links. In any proper parallel part we use the same convention for its individual alternatives. All open intervals between indicated serial sites have private interiors apart from their two ends. In particular a subinterval which avoids live sites internally is extendable to a live turn. Any edge there lies on some simple p,q path in B. Such a path using an open interior must traverse the interval, since p and q are not in the open interior and there are only two exits.

If both live corners are on the principal circle, their two arcs have lengths L,R unequal and congruent modulo g. They account for all p,q prices because the inserted links are exact. The [antipodal spacing calculation](odd_positions.md#spacing-on-a-whole-exact-circle-cut-by-two-live-corners) applies to each arc including both ends. The longer arc has length greater than g. For \(Q\le2\) this is impossible by the length bound two. For \(Q=4,8\) it exceeds nine. For \(Q\ge16\) the same positive-excess argument as for unequal parallel alternatives gives a forbidden cycle. In this argument an unpaid bivalent's mate could be a higher-degree serial site. Its remaining exterior contact, not its bivalence, is what makes the spacing proof work.

## A proper parallel part containing one live corner

Suppose a proper parallel part H contains just p in its open interior. Take a minimal such part. All alternatives are exact of a common length h. Let a,b be its poles. The point p is on the serial route of one alternative, outside all strictly smaller open parallel parts there, by minimality. Write i for its distance along that alternative from a. In particular \(0<i<h\). The following comparisons use the actual position of q.

* If q is neither pole, there is a fixed suffix from a to q outside the open H avoiding b by 2-connectivity after deleting b and the two-exit property. Compare access from p to a directly with access via b and another alternative. This gives \(s\mid h-i\). The symmetric suffix from b gives \(s\mid i\).
* If q is b, compare the two paths **ending at b** from p through its own alternative or through a and another one. This gives \(s\mid i\). If q is a it gives \(s\mid h-i\).

Thus \(h\ge s+1\) and at least one of the two positive pieces split at p is at least s. Use a cycle made of that alternative and another one. The pieces on the first alternative and the entire second one are exact intervals with all internal bivalents paid and no interior live sites. For \(Q\le2\) the second alternative is too long for the bound two. For \(Q=4,8\) it exceeds three. At \(Q\ge16\), both the second alternative and the long piece of the first have length at least \(s\ge3Q/2\) and hence excess at least three by (2) of [the interval count](odd_intervals.md#large-two-part). The remaining piece has excess at least minus two. The cycle length is at least Q and its excess is positive, impossible. Thus no proper parallel part contains only one live corner in its open interior.

## A proper parallel part containing both live corners

Assume some proper parallel part contains both p and q in its open interior. Take a minimal such H with poles a,b and common length h. By minimality and the preceding section neither live site lies in the open interior of a smaller parallel part there. Hence both are at serial positions of alternatives of H.

### Both on one alternative

If both lie on the same alternative, let d be the segment length between them on it. Comparing this segment with the route using another alternative gives \(s\mid h-d\). Thus \(h\ge s+1\). The other alternative has all internal bivalents paid, immediately impossible for \(Q\le8\) by the small length bounds. For \(Q\ge16\), use the cycle of the two alternatives. The two outer pieces of the first, split at p and q, have sum \(h-d\ge s\). At least one has length at least \(s/2\ge3Q/4>Q/2+2\). This piece and the other whole alternative each give excess at least three. The remaining two pieces each cost at most two units. The cycle has strictly positive excess at length above Q, impossible.

### On different alternatives

Let i,j be the distances of p and q from a on their respective alternatives. We have
\[
                       i+j\equiv h,\qquad i\equiv j\pmod s .
\]
For the first congruence compare the p,q routes via a and via b. For the second take a fixed exterior a,b path, which exists because H is proper, and use it in both orders on p,q routes. Each of the four intervals of lengths \(i,h-i,j,h-j\) is exact with fully paid internal bivalents.

We claim \(h\le s\). At \(Q\le2\) the four lengths are at most two and \(h\le4\). Equality four gives an octagon, so \(h\le3\le s\). At \(Q=4,8\) all are at most three and \(h\le6\le s\). At \(Q\ge16\), if \(h\ge s\), each alternative has a piece of length at least \(s/2>Q/2+2\). These two pieces contribute at least three each and the other two cost at most two each. The cycle of length \(2h\) is too long for this positive excess.

Since \(0<i,j<h\le s\), the congruences force \(i=j=h/2\). In particular h is even. The internal p,q turn via a costs h. A turn using any exterior a,b path of length t costs \(h+t\). Thus
\[
                          g\mid t                              \tag{1}
\]
for **every** such exterior path. Values \(h=2,4,8\) are impossible because the physical cycle of length \(2h\) would be dyadic. For \(Q\le2\) this already leaves no case.

### The surrounding alternative is not nested in a proper parallel part

Suppose the smallest enclosing parallel part J of H is itself proper in B. Let its length be \(h'>h\). The strict inequality follows from the reduced decomposition since H occurs in a nontrivial series in an alternative of J. The remaining portions of this alternative before and after H have lengths of sum \(h'-h\), allowing a zero at an end. Another entire alternative of J has length \(h'\). These three pieces have no live interior and all their internal bivalents are paid because J is proper. The resulting exterior passage between a,b has length \(2h'-h\). By (1),
\[
                           h'\ge (g+h)/2 .
\]
For \(Q=4,8\) this contradicts the length bound three on the other whole alternative.

For \(Q\ge16\), use the real cycle of length \(2h'\) through the alternative of H containing p. The whole opposite alternative of J contributes at least three. An empty portion has excess zero. If \(h/2\ge5\), each of the two length-\(h/2\) pieces at p has excess at least one, while the two portions outside H each cost at most two. The total is positive. Otherwise only \(h=6\) remains by dyadic exclusion. The portions before and after H have total length at least \(g/2-3\), so one has length at least \(3Q/4-3/2>Q/2+2\) and gives at least three. The other costs at most two, as do the two length-three pieces **together**, since each costs at most one. The total is again positive, impossible.

### The exterior string

Thus H is an immediate parallel child in the serial decomposition of one of the two outer alternatives of B at x,y. The part of B outside the open H and its edges is exactly one two-terminal **serial** network from a to b, following the adjacent portions of this alternative and the other whole outer alternative. There are only two outer alternatives by degree two at x. In particular every exterior price is the same number t. It is positive and divisible by g by (1). Every proper parallel constituent of this string has paid internal sites. Its unpaid bivalent positions, if any, are serial positions.

For a cut at position r measured from a, the p-side accesses to it can go via a or via b, with lengths
\[
                        h/2+r,\qquad h/2+t-r .
\]
The q-side accesses have the identical options. Use the same ordered p,q turn in [the opposite-access test](odd_positions.md#comparing-opposite-access-differences) for any two such cuts r and u. Thus
\[
                      \gcd(O,t-2r,t-2u)>1 .
\]
Since \(O\mid t\), each position, each distance from the far end, and each nonzero distance between positions is at least three. No orientation assumption is needed.

For \(Q=4,8\) the length bound nine contradicts \(t\ge g\ge12\). For \(Q\ge16\), \(t\ge g\ge3Q\) gives excess at least three by (3) of [the full-spacing count](odd_intervals.md#links-with-all-gaps-at-least-three), since \(2Q+10<3Q\). Close this actual string by the alternative of H through p. Its two pieces have equal length \(h/2\). Their total excess is at least minus two because \(h/2=1,2,4\) were excluded, at length three each costs at most one, and above four each is positive. The resulting cycle has length at least Q and positive excess, impossible.

## Conclusion and scope

There is no variable live block, contradicting the positive gcd hypothesis. Combined with [projected turns](projected_turns.md) for powers of two and [live cap](live_cap.md), this excludes **every tagged variable finite-block event with g greater than two**, under the indicated fixed-slot growing assumptions and the stated earlier-deletion preparations. This is not an exclusion of g zero, one or two, a proof of the upstream inputs, or a reduction from a single finite obstruction to the growing law.


## Controls

The [finite checks](check_odd_blocks.py) use [the projected-turn utilities](check_projected_turns.py). The [receipt](check_odd_blocks.txt) includes 4,456 oriented arcs, the actual four route types in 2,565 two-alternative cases with exterior paths, the small-gap words and the excess arithmetic. In particular the exterior paths in the equal-midpoint case contribute h plus t, forcing divisibility of t itself. The 48 terminal-tree controls compare cycle multiplicities before and after the W-facing-parallel replacement and check the single bivalent in the comparison. The ordinary test pole is a degree-correct mock with its own short cycles. Only the crossing identities and degrees are tested.

The exact-mate hypothesis matters in the arithmetic. With odd part 1,155, a circle of length 4,422 and an oriented arc of length 3,366, adjacent sites 615 and 616 pass the directed difference test if used without their mates. Adding the two antipodal contacts prohibits the assignment. This is an arithmetic control, not a physical tagged candidate.

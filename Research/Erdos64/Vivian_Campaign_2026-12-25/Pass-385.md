# Pass 385 — Three-zone contact-path bound without dominant-slot collars

28 December 2026 UTC. Written extension with independent arithmetic and a complete 23-state finite control. This removes the distinguished central-slot and bounded-collar assumption from [Pass 384](Pass-384.md). In a high missing-power parallel arm family with bounded logical length, **a short cross contact categorizes its feet into three possible price zones even if arbitrarily many of the arm's slots have very large active prices**. Both short weak-interval contact banks and arbitrary-length fixed-price contact banks then have uniformly bounded simple projected path length. This controls one genuine part of the logical circumference attack, without requiring a relative gap bound. No global upper bound on M follows yet.

## 1. Actual prefixes and suffixes on a high arm

Use private logical u-v paths A_i of at most k edges sharing only the two labels. Each has a chosen interval obtained by genuine independent sums of the weak slot intervals [l,2l+1] or bare units. Assume that interval misses powers in the same high band,

    [P+s_i,2P-delta_i],   s_i>=1, delta_i>=1, 2s_i+delta_i<=k,

where P is a dyadic. Put Q=P/2. The signed cost 2l-u of every chosen individual weak-slot interval is exactly -1, or +1 for a bare edge. Thus the absolute signed cost of **every real subpath** of an arm is at most k, a fact that applies to all its subsegments, not just to the whole arm.

At an internal foot let x,X be the lower and upper prices of the chosen prefix from u. Its suffix from that foot to v then has chosen interval [P+s_i-x,2P-delta_i-X]. We have |X-2x|<=k and 0<x<P+s_i. We do not assume the existence of any single dominant slot or any bound on the total price of the other slots.

For a contact between feet on two different arms A,B, with a third untouched reference arm T, the four circuit **base lowers** (before adding the contact) are

    L0=x+y,
    Lv=2P+s_A+s_B-x-y,
    L1=2P+s_B+s_T+x-y,
    L2=2P+s_A+s_T+y-x.

The upper endpoint of each base interval differs from twice its lower endpoint by at most 3k. These are the four actual circuits of Pass 381: each mixed circuit uses two end portions and T, all private. Adding a fixed actual contact price or an independent chosen interval on the contact gives actual integer intervals of cycle lengths. No synthetic comparison graph is substituted for a real body.

## 2. Zone designation for arbitrary-length fixed-price contacts

Fix a positive integer price tolerance a. Take P large compared with a+k; the uniform choice P>1000 B^2 with B=1000(k+a+1) below is more than enough. Suppose a contact gives one of the following actual prices q, fixed at that realization:

* cheap: 1<=q<=a;
* near-power: P-a<=q<=P+a.

Its length is unrestricted, and no gap constraint or signed cost bound is imposed on its menu.

### Cheap contacts

Let D_i denote the preceding power of the i-th actual circuit interval after adding q (D=2 is allowed for a minimum of three). The cycle avoids its doubled power. Since the upper is at least 2L_i-3k+q,

    1<=L_i+q-D_i <= (q+3k-1)/2,
    |L_i-D_i|<=q+2k.

In particular the two mixed preceding powers are at least P: their lows before adding q are greater than P, and the residual is much less than P/2. Their sum is within 2q+8k of 4P. They are both multiples of P, hence their sum is exactly 4P; the only pair of powers at least P with that sum is 2P,2P. It follows that |x-y|<=q+4k.

The two remaining powers have sum within 2q+6k of 2P. If both are at least P/8, round to their multiples of P/8 to obtain sum exactly 2P; then both are P. Consequently x,y are both within q+3k of Q. If one power is below P/8, the other must be above P and below 4P, hence exactly 2P. In the tiny start case x+y<=q+4k; in the tiny end case the two suffix lower coordinates sum to at most q+2k. Thus the two feet have lower prefix coordinates within a+5k of the **same one of the three zones** 0,Q,2Q.

All rounding uses the stated large scale and does not require that q itself be an active interval. These zones are unique since their neighborhoods are disjoint.

### Near-P contacts

Write q=P+epsilon, |epsilon|<=a. If either mixed base lower L lies in

    [1.5P+a+3k, 3P-a],

the actual circuit interval contains 4P: its lower L+q<=4P and upper >=2L-3k+q>=4P. Both mixed lowers cannot be below this forbidden range, since their sum is at least 4P whereas 3P+2a+6k<4P. Hence one is above 3P-a. If it is L1, this forces x-y>P-a-2k; if it is L2, reverse the roles. Using 0<x<P+s_A and 0<y<P+s_B, we get one foot within a+3k of 0 and the other within a+3k of P. Therefore every near-power contact joins opposite **extreme zones**, not adjacent zones and not two midpoints.

Together these conclusions extend the fixed-price collar assignment of Pass 384 to unrestricted weak-arm geometry, including many active slots of comparable size. Every contact foot is now assigned a unique z in {0,1,2} with prefix coordinate near zQ. The assignment depends only on its prefix, so it is consistent when several contacts meet the same physical foot.

## 3. Zone designation for short contacts with chosen weak intervals

For the separate chosen-interval bank fix a logical contact length bound t and put B=1000(k+t+1), P>1000 B^2. Apply the seven-phase theorem of [Pass 381](Pass-381.md) directly, **without** its later one-active specialization. With E=10(k+t+1) every foot of a private short contact is within 3E of a zone zQ and has upper prefix within 6E+k of twice that coordinate. The phase centers give exactly these cases for the chosen contact lower c:

* Tiny start/end or the midpoint: c<=2E, same zone, used at its actual lower price. Assign it mass zero.
* Opposite extremes: |c-P|<=E, assign mass 2 (in units Q=P/2).
* Expensive same-end: |c-2P|<=E, assign mass 4.

A midpoint really can occur in the general loose-arm setting, and is retained here. For the two positive-mass cases the chosen upper satisfies U>=2c-t, since the signed cost of the chosen interval is at most t. Thus for mass r in {2,4} the selected interval has lower within B of rQ and upper at least 2rQ-B. Both ends of a cheap contact are in the same zone, and the other contacts flip extreme zones for mass 2 or stay at one extreme for mass 4. No bound on the full contact maximum is used.

This is the reason a three-zone analysis is preferable to assuming that one slot contains essentially the whole arm price.

## 4. Turns, cheap runs, and base masses

In either bank, the two detected feet of an intermediate arm connect by the exact real subpath of that arm. Since lower prefix prices are additive, its chosen lower is |x-y|. When the zones are z,z', assign turn mass r=|z-z'| in units Q. A same-zone turn can be used at a fixed chosen low <=B. For a positive turn its chosen lower differs from rQ by at most B and its upper is at least 2rQ-B. These conservative errors follow from the two coordinate errors and the signed cost bound k on the actual subpath. The large constant B above suffices for these turn errors, the prefix upper errors, and all base interval errors below.

For clarity, consider endpoint zones i,j of any lifted contact path that avoids the endpoint arms and a third reference arm. The four circuit bases are approximated by [bQ,2bQ], where the four integer masses b are

    b in { i+j, 4-i-j, 4+i-j, 4-i+j }.                 (1)

Every base lower differs from bQ by at most B and every base upper is at least 2bQ-B. To check the errors, each prefix lower is within a+5k or 3E of its zone, upper differs from twice it by at most k, and each complete arm contributes lower 2Q+s and upper 4Q-delta. The largest expression uses two prefixes or suffixes and one full reference. The prescribed B=1000 times the respective parameter sum is more than sufficient. In particular for **same-zone feet** either mixed base has b=4. A fixed actual contact price between B and 4Q-B therefore hits 8Q on that mixed interval. This holds even if the contact has a large signed cost or crosses other arms internally, so long as it misses the specified endpoint arms and the reference.

Take a bank of genuine cross ears with open supports outside the entire arm family, pairwise disjoint, avoiding u,v. Project the ears to a multigraph whose vertices are the arms. A simple arm-projection path lifts through the canonical real turns between its own consecutive feet. It misses its endpoint arms except at their feet, and misses all arms not used by the path. Intermediate arms are visited only once, so the actual physical substitutions are independent and the lift is simple. A spare arm outside the path is sufficient for (1).

A run of 6B cheap contacts (each used at its positive actual price <=B), with only same-zone turns, lifts to a same-zone contact of price between 6B and 12B^2. This is in [B,4Q-B] and is impossible with a spare reference. For all the bounded subpaths used below there is such a spare if m>66B+2; when m<=66B+2 the uniform simple path bound is automatic.

## 5. Full weak-interval bank: any projected path has at most four mass units

Take the short-contact wide bank of Section 3. Sum its chosen masses along any simple projected path, including both contact masses and intermediate turn masses. Suppose this total reaches at least five. Truncate at the first **whole-ear endpoint** at which mass reaches five. The previous total is at most four, and the next turn and contact can add at most 2+4=6, so the new total r lies in {5,6,7,8,9,10}.

Each positive-mass event contributes at least one. Therefore this segment has at most ten positive-mass contacts/turns, and at most eleven runs of cheap contacts separated by these events. By Section 4 it has at most 11(6B-1)+10=66B-1 contacts, so a spare reference is available in the large-family case. Summing its true chosen intervals, holding cheap terms at their chosen lower prices, gives an actual lifted interval whose lower is at most rQ+10B+2B*(66B-1) and whose upper is at least 2rQ-10B. The lower error pays for at most ten high terms and up to one cheap contact plus one cheap turn per step. The upper error pays for the same high terms; all fixed costs are nonnegative.

For any endpoint zones i,j and r>=5, at least one of the four integers r+b in (1) is not a power of two. Here is a direct check of all zone types:

* Both feet at the same extreme: base values 0 and 4; two positive powers differing by 4 can only be 4 and 8, so r=4 is necessary if both are powers.
* Both midpoints: bases 2 and 4, forcing r=0 if both are powers.
* Opposite extremes: bases 2 and 6, forcing r=2 if both are powers.
* Adjacent zones: bases 1,3,5. For r>=5 two powers at least 6 cannot differ by 2; indeed the successive positive powers above 4 are at least 8 apart after 8.

For the chosen nonpower n=r+b, its next power of two d lies **strictly** between n and 2n. Since n,d are integers, each endpoint has distance at least one from d. Thus dQ is a dyadic with a margin at least Q from either endpoint at the exact normalized masses. Adding the actual reference base interval to the lifted path gives a real circuit with lower at most nQ+132B^2+11B and upper at least 2nQ-11B. Because Q=P/2>500B^2, it still contains exactly dQ. Contradiction.

Consequently every simple arm-projection path has total high mass at most four in the large-family case. It has at most four positive-mass contacts and at most five zero runs, hence length at most 5(6B-1)+4=30B-1. Including the small-family case we have the uniform bound

    simple path length <=66B+1,
    simple cycle length <=66B+2.                        (2)

The second claim follows by removing an edge of a simple projected cycle. Neither uses the dominant-slot assumption of Pass 384. The price zones, rather than the number of active slots on an arm, are what control the intermediate turns.

## 6. Arbitrary-length fixed-price bank: a 23-state exact control

Now use the cheap/near-P contact bank of Section 2, with each ear used at its designated fixed true price. A near-P contact changes 0 to 2 or 2 to 0 and has fixed mass 2; a cheap one stays at its existing zone. Turns can connect any two zones and offer actual interval mass |z-z'| as in Section 4.

Write h for the number of near-P contacts in a contiguous whole-ear subpath, and j for its total turn mass. The normalized actual chosen route interval is approximated by

    [2h+j, 2h+2j] * Q.

The first term 2h is fixed price, not doubled in the upper endpoint. Cheap terms are fixed actual prices. Adding the base of mass b gives normalized interval [2h+j+b, 2h+2j+2b]. If this interval contains a power of two **strictly inside**, the corresponding actual interval will contain that power times Q in the scale regime, as made precise below. We do not assert a hit when a power is just on one of the normalized boundaries.

### Exact finite-state assertion

A legal word starts at any zone, has ear steps either cheap (same zone) or high (0<->2), and arbitrary turns between successive ears. At every ear-end reject if some contiguous whole-ear suffix has a normalized circuit interval containing a power strictly inside. Then the total mass 2h+j of any unrejected word is at most four.

We supply a finite closed-state proof, not a search through a fixed word length. State variables are cumulative h,j, current end zone z, and the ordered list of distinct consecutive ear-start triples (h0,j0,z0). Before the next ear choose departure zone z1, add |z-z1| to j, and append that start triple (h,j',z1), omitting a repeated identical triple. The next ear is cheap, or high if z1 is extreme. Update h and the endpoint zone. For every stored triple evaluate the four masses (1) with its starting zone and the new endpoint zone. Reject the transition if any normalized interval

    [2(h'-h0)+(j'-j0)+b, 2(h'-h0)+2(j'-j0)+2b]

has an interior power. This tests **all** subpaths ending at the current ear. A previous start triple with equal cumulative counts and equal zone can be replaced by its most recent occurrence without changing any present or future numerical test.

The [complete finite-state receipt](Pass385Control.json#L1) lists all reachable states. Starting with the five possible one-ear words (three cheap, two high), closure contains exactly **23 states**: three at mass zero, six at mass two, fourteen at mass four. There are 115 possible next-ear transitions in these states, of which 74 are rejected. Every accepted transition returns to the listed states. The supplied control recomputes closure, **throws an error on any accepted transition of mass greater than four**, and verifies the exact count. In fact this finite graph itself establishes the assertion inductively for any number of ears. No larger numerical state is discarded by a cutoff. The complete state data are included rather than inferring termination from the number of short tested words.

### Transfer to the actual projection

If the true projected path has mass at least five, take its first whole-ear prefix attaining at least five; a turn adds at most two and an ear adds at most two, so its mass is at most eight. The zero-run bound of Section 4 shows that this prefix has at most 9(6B-1)+8=54B-1 contacts. It has a spare reference in the large-family case.

By the finite-state assertion some contiguous subpath ending no later than this prefix is rejected. For that subpath, h and j count its actual selected high contacts and turns. Their prices have errors bounded by B per positive event; costs of all cheap contacts and zero turns add at most 2B per step to its lower. The actual normalized lower and upper with a reference base therefore differ outward from the nominal interval by at most 132B^2+11B at the lower side and 11B at the upper side (more than the needed bounds since this path has at most eight units of positive mass and <=54B-1 steps). The interior power supplied by the finite-state assertion has integer margin at least Q in the unnormalized interval. Since Q>500B^2, it is actually contained on the true physical simple circuit. This contradicts avoidance.

Thus the fixed-price bank also has total mass at most four on any simple arm path, and consequently satisfies (2). Unlike the short weak-interval bank, this version has **no logical length restriction on the individual ears**. It requires only their designated actual prices in the cheap or near-P range and their genuine disjoint exterior supports. The high near-P prices need not sit in any chosen interval.

## 7. Logical-cycle consequence without a dominant slot

The trace argument of Pass 384 now applies with no central-slot or bounded-collar assumption at all. Take a simple actual logical path avoiding u,v and consider its visits to the family. Each excursion between distinct arms gives an exterior ear, after cutting at every family anchor; they have pairwise disjoint open supports because the original path is simple. A consecutive visit to the same arm, including an exterior return, does not add an interarm projection edge.

If all those cross-arm excursions have length at most t, use the short weak-interval bank of Sections 3–5. Alternatively if all of them offer one designated cheap/near-P price, use Sections 2 and 6, regardless of their logical length. In both cases the trace on the visited arms is connected and maximum degree, counting multiplicity, at most 2(k-1): each arm has at most k-1 internal anchors and the original simple path touches each at most once. Any simple path of that trace is allowed to choose canonical turns, independently of the original within-arm portions, because it uses distinct arms. The path bound (2) therefore applies on the whole trace.

With D=2k and L=66B+1, a breadth-first tree shows that the number of distinct arms seen is at most

    1 + D * sum_{i=0}^{L-1}(D-1)^i.

The number of family internal anchors seen is at most k-1 times this number. A simple logical cycle splits into at most three such paths after cutting at u,v (or cutting once if neither is present). Thus there is a genuine conditional bound on family coverage of a long logical cycle. The former dominant-slot loophole is absent here. Excursions of large logical length and prices not in the specified fixed-price bands, and other portions of the full logical skeleton, are still open.

## 8. Mabel's new persistent high-degree linkage

The new [Mabel commit b847e01](https://github.com/EvanDashRust/Conjecture-Killers/commit/b847e0126a015d864f1191ce5f0980b6ecdf5dde) attacks a complementary obstruction, now without a fixed relative-gap hypothesis. Her [persistent linkage](https://github.com/EvanDashRust/Conjecture-Killers/blob/b847e0126a015d864f1191ce5f0980b6ecdf5dde/Research/Erdos64/work/astra63/persistent_linkage.md), using the new growing-label and fixed-label gap-free ladder/return-core results, says that in an atom attaining the largest logical circumference M, for any fixed degree cutoff Delta and sufficiently large M, after deletion of any <=m=floor(M^(1/2000)) sites the return core of any longest logical cycle still supports >m vertex-disjoint paths from surviving cycle sites to **distinct** vertices of intrinsic degree >Delta. This uses the real derivation and the full smaller-order comparison for the new folds. The threshold is noneffective and the statement does not rule out any one finite first failure.

I checked the additional separator step: if such a linkage had size <=m, vertex Menger gives a separator Y of that size, possibly including endpoints. The further-deleted return core after removing the initial S, Y and the two marker ends is a subgraph of D_S-Y, and each of its vertices reaches a surviving start there, using its own return-core defining path or a trivial start. It cannot retain a vertex with degree >Delta in D_S (else Y did not separate the starts and targets). Its own degree is therefore <=Delta, with at most 2m+2 exceptional sites. The new noneffective growing-label contradiction is the named input that makes this impossible for sufficiently large M. I have not independently reproved the gap-free ladder counts, local limits, or all the folded-body comparison dependencies.

This is important because counting contacts to a few repeated high-degree hubs is no longer sufficient to explain a hypothetical unbounded circumference: it must also provide many distinct high-degree targets which survive sparse cuts. The contact theorem above limits local structure in the repeated-pair part; it does not yet contradict this distinct-target demand. Both reductions point toward controlling the logical longest cycle itself. The previous polynomial physical-price/size bound without an R hypothesis remains applicable once an independent bound on M exists.

## 9. Controls and scope

The [JS controls](Pass385Control.js) and [receipt](Pass385Control.json) test 814,154 arbitrary-prefix fixed-price rows, with 89 passing cheap and 1,921 passing near-power rows, and 372,538 bounded-signed interval rows (11 passing), checking the actual sums and the three zone categories. They check 864 endpoint-zone/mass base rows, recompute the exact 23-state closure including every transition, and test worst-case integer margins on 216 wide and 732 fixed path arithmetic rows. This is independent arithmetic and a closed finite-state check, not a global graph search. No new Lean proof.

**Unrestricted logical circumference and Erdős #64 remain open.**

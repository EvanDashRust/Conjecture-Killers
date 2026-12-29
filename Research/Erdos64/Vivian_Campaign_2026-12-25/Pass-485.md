# Pass 485 — Fixed-endpoint wrapper chains and the odd-start obstruction

29 December 2026 UTC. Continue [Pass 484](Pass-484.md), with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) still pinned. This pass uses the adjacent-pole ordinary wrappers to turn **arbitrarily many independently selected critical arms into smaller fixed-endpoint comparisons**. It also gives a no-raw local restriction on the degree of the residual short graph: all but two critical arms at any one hub must have a genuine odd price with a missing predecessor.

## 1. Actual supports and the pair-fold comparison

Work in the same successful dyadic-free one-apex comparison U+ below the original one-defect minimum N as in Pass 483. For each chosen edge of J retain the full two-ended critical arm from its distinct physical midpoint w_i to the common actual comparison apex v. The support has degree one at both ends, every internal degree is at least three, and the separate supports are private off v. Write A_i for its complete actual terminal path-length menu, s_i for its vertex order. Each is nonbare, lacks every power-minus-one price, and has an ordinary adjacent-pole wrapper T_i obtained by adding the edge w_i v, as in Pass 484. Its menu is exactly {1} union A_i; it is dyadic-free and has two bivalent ports.

For any distinct i,j, take just the two arms, identify w_i with w_j, and retain their original common v. The two resulting ports have degree two. Add a direct edge between them. The graph is simple (neither arm has a direct end edge), all vertices have degree at least three, and its order is strictly below N. Any simple cycle is inside one arm, a single arm plus the new unit edge, or one passage through each arm. The first class is dyadic-free in U+, and the second is dyadic-free by the critical missing-power-minus-one hypothesis. Minimality therefore forces

    A_i + A_j contains a power of two.                        (1)

This is true for **every pair** of private critical arms in the successful fold, not merely for a pigeonholed class with repeating selected power exponents. It does not assert that (1) lifts physically: in U+ the two distinct midpoints have not been identified.

In contrast, if a genuine simple middle path of length t connects their midpoints in F, avoiding the apex and both hanging interiors, then

    (A_i + A_j + t) contains no power of two.                  (2)

In particular any two incident J edges have t=2 via their actual common hub. Thus every pair witness a_i+a_j=P from (1) must satisfy a_i-2 not in A_i, a_j-2 not in A_j, and at least one of a_i-1 not in A_i or a_j-1 not in A_j. Otherwise shortening by two in total would close a real dyadic by (2). These are restrictions at actual selected witness prices, not a statement about approximate intervals.

## 2. Fixed-endpoint wrapper-chain theorem at arbitrary prices

Retain two distinguished arms i,j. Choose m>=1 further distinct private critical arms r_1,...,r_m. Make disjoint fresh copies of their actual ordinary wrappers T_r. Chain the wrappers in the given order, either identifying their successive bivalent ports (giving one joint of degree four) or joining the successive ports by a new unit edge (giving two joints of degree three). Choose any number b of unit joins, with 0<=b<=m-1. Identify the two outer chain ports with w_i and w_j, separately, while the distinguished arms still meet at their common apex v.

The new graph is simple. Each original distinguished-arm terminal w_i,w_j now has degree three, all internal wrapper and chain sites are full, and v is its only bivalent. There are no cycles through multiple wrappers alone, because they meet in serial joints or bridges. The only new cross-piece simple cycles use both distinguished arms via v and a full terminal passage through the wrapper chain. Internal cycles of each wrapper remain dyadic-free. All wrapper choices are independent along the chain.

**Exact order license.** The union of the m+2 distinct actual supports in U+ has order

    Q = s_i + s_j + sum_r s_r - (m+1).

Before the chain attachments, the fresh wrapper copies are separated from the distinguished arms, which share v. There are two outer-port identifications and exactly m-1-b internal port identifications. Hence the new order is

    Q + b - 1.

For b=0 it is smaller than the actual support union, even if that union exhausts U+. For any b use the explicit condition Q+b-1<N. In a single actual J star the m+2 selected noncentral endpoints are distinct and, together with the common hub, are outside every hanging arm support. Thus all b in the displayed range are licensed there. No old apex incidences or order credits are counted repeatedly.

Minimality forces a dyadic cross-piece cycle. Since each wrapper offers the direct edge or a complete genuine original arm passage, for every licensed b we obtain the following exact, no-raw arithmetic statement:

    for some S subset of {r_1,...,r_m},
    A_i + A_j + sum_{r in S} A_r + (m+b-|S|)
       contains a power of two.                               (3)

Here the sum over an empty S is the single price zero. This is a family of fixed-endpoint comparisons; the two distinguished arms always participate, unlike cyclic reassembly of all ordinary bodies where a chosen target pair may disappear. No upper bound on prices, no interval hypothesis, and no equality of exponents between different comparisons is used.

If m+b is the length of a real private midpoint connector in the original fold, its all-direct choice S=empty is impossible by (2). Thus the certificate requires at least one further **actual arm price**, though the joined comparison is fresh and its forced cycle is not being claimed as a cycle in U+.

For a large inherited path-length supply the theorem provides a count as well. For fixed distinguished pair, fixed reserve list, and a set B of licensed b for which actual middle length m+b exists, choose a witness nonempty S for each b. Let k=|S| and D be the selected genuine sum of the k+2 actual arm prices. Then D+m+b-k is a power. If D>=m, a fixed pair (k,D) can witness at most one b, since the interval of possible totals has width at most m-1 and begins at or above D>=m. Without that size assumption a fixed (k,D) witnesses at most L different b, where L bounds the relevant power exponents. In particular if every chosen sum is at least m, B forces at least |B| distinct such arithmetic signatures. No independent physical realization of their different witnesses is assumed.

## 3. Small exact consequences in a single short star

With an actual common hub, t=2 in (2). In the following all listed arms are distinct and private.

* m=1, b=0: for **each** spare r, either A_i+A_j+1 offers a dyadic, or A_i+A_j+A_r does. In particular if the distinguished pair lacks the first type, then every spare gives a genuine three-arm sum equal to a power.
* m=2, b=0: the all-direct choice A_i+A_j+2 is physically forbidden. For **every** distinct pair of spare arms r,s, at least one of A_i+A_j+A_r+1, A_i+A_j+A_s+1, A_i+A_j+A_r+A_s offers a power. If each spare individually fails the three-arm-plus-one test with the fixed pair, then every such spare pair forces an exact four-arm sum.
* m=2, b=1: at least one of A_i+A_j+3, A_i+A_j+A_r+2, A_i+A_j+A_s+2, A_i+A_j+A_r+A_s+1 offers a power. In a case where the lower-arity alternatives fail, the full four-arm sum has a power-minus-one ticket, in addition to any separately forced power ticket from b=0.

The four-arm result is particularly useful for the prospective unfolded comparison: even-sized groups of actual hanging arms can in principle be joined by two inside and two outside connectors. Such a joining with the correct physical lengths and independent supports is not supplied here. Three arms meeting a single folded apex cannot simply be traversed as one simple cycle. Nothing in (3) permits that shortcut.

## 4. Every high critical star is nearly all odd starts

There is another fresh smaller comparison with three selected arms i,j,k, all incident to the same actual J hub. Retain their common v, but add a triangle on their three distinct w sites (no new sites). All three w sites now have degree three, v has degree three, and every internal vertex is full. There are no duplicate triangle edges because the hanging arm supports were private. The graph has order no greater than their actual union and below N.

Every simple cycle is inside an arm, the new triangle, or two genuine arm passages plus one of the two routes on the triangle, of length one or two. The internal cycles and triangle are dyadic-free. The length-two alternatives are forbidden in the original graph by the true common-hub path. Therefore at least one of the three pairs has

    A_i + A_j + 1 contains a power of two.                    (4)

Let C_z be the ordinary auxiliary compatibility graph on the d critical arms incident to a fixed actual hub z, with an edge exactly when (4) holds. Every triple contains an edge, so its complement is triangle-free. Mantel's theorem gives

    |E(C_z)| >= binom(d,2) - floor(d^2/4).

This is a quadratic count of forced *pair* tickets at high degree; it is not an assumption about the overlap of their exponents.

Take any witness a_i+a_j=P-1 for an edge of C_z. Both chosen prices must be true starts of their consecutive-price runs: a_i-1 not in A_i and a_j-1 not in A_j. If either predecessor existed, the actual length-two path via z would close P. Exactly one of the two chosen prices is odd, because P-1 is odd. Define an **odd start** of an arm to mean an odd actual price a with a-1 absent from its complete menu.

Consequently every edge of C_z is incident to an arm with an odd start. The set of arms without an odd start is independent in C_z, so its size is at most two. This proves

    at least d-2 of the d distinct critical arms at z
    have a genuine odd start.                                (5)

Equivalently the spanning subgraph J_0 of residual J consisting only of arms without any odd start has maximum degree two, hence consists of paths, cycles and isolated vertices. This restriction is independent of any upper bound on the total degree of J, and does not count a bound on a raw body as an actual path.

There is even a witness-concentration statement: orient each compatibility edge toward its odd-price carrier for one chosen witness. Some arm is the odd carrier on at least ceil((binom(d,2)-floor(d^2/4))/d) distinct partner comparisons. Different partners need not use the same odd price.

The previous Hall bank of Pass 483 has q private selected strands per retained hub with all far endpoints distinct. Apply (5) just to each such selected substar. At least max(q-2,0) per hub, and therefore at least max(q-2,0)|Z'| over the bank, possess true odd starts. Those are distinct physical arms, not merely a count with repeated logical labels.

Finally an odd start in a saturated independent serial arm A=u+sum_{r=1}^k A_r, u=k+1, has a structural implication. Choose any representation a=u+sum a_r of the selected odd start. Every a_r is itself a start of a consecutive-price run in its constituent actual raw menu: if a_r-1 existed one could change that single independent price and obtain a-1. For odd k the join count u is even, so at least one constituent's selected a_r is odd. Thus on that subbranch of the Hall bank, each marked arm contains a separate actual **raw odd start**, not just a generic raw V failure. For even k the same start property holds at every constituent, but the selected constituent parities need not include an odd one.

Neither an odd start nor (4) implies the arm has a power-minus-one price; in fact every arm under consideration excludes that price. The selected odd start can be far from the particular powers furnished by Pass 484. The new restriction is on genuine missing immediate predecessors, not a replacement by a synthetic dense interval.

## 5. What remains and controls

The fixed-endpoint chain supplies exact forced two-, three- and four-arm comparisons at arbitrary price scales and with freely varied independent reserve wrappers. The high internal degree obstruction has narrowed: except for a maximum-degree-two subgraph, its critical edges must support odd-start gaps; at a hub almost every selected arm has one. The next useful step is to obtain a genuinely physical even-arm assembly using the third-incidence supply of Pass 483, or exploit the odd-start witness counts in the growing inner V-failing atoms. The unrestricted logical circumference, arbitrary-degree vertex ceiling and original conjecture remain open. No new Lean claim is made.

[Controls](Pass-485-controls.js) independently check exact degrees, order and complete simple-cycle menus of the pair fold, three-arm triangle and 31 chain configurations with all possible join masks through five wrappers. The finite fixture intentionally contains forbidden cycles; this verifies the construction/cycle identities, not the minimum-counterexample hypothesis. They also exhaust compatibility graphs on three through six arms satisfying triple coverage and every possible carrier vertex cover, confirming the edge and carrier counts. [Receipt](Pass-485-controls.txt).

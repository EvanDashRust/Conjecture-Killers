# Pass 540 — Exact port-price witnesses and tighter forced-odd skeleton profiles

30 December 2026 UTC. A written reduction for the only remaining forced-odd transitions in Mabel's [half_linear_prices.md §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/9431cef72014523575be57232425f5d8b0e81de5/Research/Erdos64/work/astra63/half_linear_prices.md). It does not assume that the unrestricted minimum is cubic. All named comparison sources refer to that immutable Mabel revision. The Mabel, Clarence and Eastern heads at the 10:15 review were unchanged (9431cef, 83e99751, 55ced8de respectively). This pass adds finite constraints on the actual four-port configuration left by Pass 539, not a new general lower-vise search.

## 1. Setup and individual port prices

Use the odd-only thin transition described there. Write W for the actual bipartite bare graph obtained from the rigid completed skeleton by removing its two disjoint marked edges e and g. Its four distinct degree-two sites are the marked ends; all other sites have degree at least three. The ordinary body lies strictly below the one-defect minimum N; W itself and the small completions below have strict order slack, since the nonbare continuing child occupies additional sites. In the original slot there is just one real unit lead and one identification at g, so the actual advance menu is

    U = 1 + V,

where V is the set of actual even total lengths of two vertex-disjoint e-to-g paths in W, allowing either pairing. The port color split is (2,2), (4,0), or (0,4) by the tight capacity theorem. In particular each partition of the ports into two pairs has either both pairs same-colored or both opposite-colored.

For two ports x,y define lambda(x,y)=1 if opposite-colored, 2 if same-colored. If they are opposite-colored we require that they are nonadjacent for the following assertion (this holds for e and g themselves, since they are deleted nonloop edges of the simple skeleton). There is an actual x-y path in W of length D-lambda(x,y) for some dyadic D>=4. To see this, join the ports by a fresh path of lambda edges, preserving bipartiteness. The resulting bipartite graph has total truncated deficit 4-2+(lambda-1)<=3 and has edges. If it were dyadic-free, the two-direction [weighted capacity inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/9431cef72014523575be57232425f5d8b0e81de5/Research/Erdos64/work/astra63/linear_pocket.md) would require deficit at least four. The comparison has order below N. A forced dyadic uses the entire added connector; deleting it gives the claimed genuine path. In particular a parity-preserving shortest hypothetical connector is forbidden as an external actual passage disjoint from W.

**For each same-colored port pair there is also an x-y path of dyadic length D' (not necessarily the same exponent).** Identify that pair. Because W is square-free, they have at most one common neighbor. Their merged degree is four or three; a common neighbor loses one incidence, and is the only possible newly deficient site. Join the other two ports by an edge, possible because both are of the same color. If a common neighbor was one of the other ports, the new edge repairs its leaf to degree two; if not, the common neighbor was full before the merge. The comparison is simple and has at most one bivalent. It is bipartite except for the one added monochromatic edge. Any cycle using that edge is odd, since it was inserted in a bipartite graph. The forced dyadic therefore does not use it. If it avoids the merged vertex or can lift with both incidences at one preimage, it is a forbidden original cycle. If it uses the coalesced common-neighbor incidence, choose the preimage agreeing with its other incidence and the same immediate contradiction results. Thus the forced cycle switches across the distinct original ports, giving the actual dyadic terminal path in W. This works also if all four ports belong to one color. Only actual W prices result from the comparison; its added edge is not charged in the original graph.

## 2. Marked two-track menu offers bounded dyadic-offset advances

Since the marked pairs are nonadjacent, we may do the following smaller comparisons.

**Both marked pairs same-colored.** Add their two missing edges e,g. The graph is full-degree. Any cycle using exactly one new monochromatic edge is odd, and any avoiding both was present in W. Thus a forced dyadic uses both, yielding disjoint e-to-g paths of total D-2. In particular U contains D-1. By §1 each of the two marked pairs separately also has actual W paths of a dyadic length and a dyadic-minus-two length. For upper/lower caps the physical charge adds the one real lead only on the g/child side. These are separate choices, not an assertion that the two separate port paths are disjoint.

**Both marked pairs opposite-colored.** Identify the ends of e and join the ends of g by a new two-edge path. Opposite-color nonadjacent ports have disjoint neighborhoods, so the identification introduces no duplicates or loops. The new g path has just one bivalent middle; all other sites are full. The order is |W|, below N. If a forced dyadic uses the new two-edge path but does not switch at the merged e site, it would lift to an odd circuit (its original g-to-g return has odd parity). If it switches at e but avoids the new g path, the lifted e-terminal path has odd parity, also impossible. If neither happens there is a forbidden original cycle. Therefore it switches at e and uses the new connector at g, giving a disjoint e-to-g linkage of total D-2. Swapping e,g works equally. Again U contains D-1.

In this opposite-colored case **V also contains a dyadic D'**, so U contains D'+1. Identify both marked pairs, without a new connector. The four original degree-two ports now form two degree-four sites, possibly reduced to degree three if both opposite-color cross edges between the two pairs coalesce. There are at most two such original cross edges because each pair has one vertex of each color; no other duplicates can arise, and there are no loops since the marked pairs were nonadjacent. Thus the quotient is simple of minimum degree at least three and order |W|-2<N.

A forced dyadic avoiding both merged sites would already exist. If it visits only one site, it either stays at one original preimage (original cycle) or lifts to a path between opposite colors of even length (impossible). If it uses both merged sites, cut it at those sites. In the absence of a coalesced cross edge on this cycle, its two lifted paths already have fixed endpoint preimages. The number of preimage switches is even: the total length is even and a switch changes the original color. Zero switches give an original cycle, so both switch, giving the required two disjoint physical paths of total D'. If the cycle uses the coalesced cross edge, the other lifted path has odd length (since the cycle length is even). Its two preimages therefore have opposite colors, and the other two preimages also have opposite colors. The two original cross edges are both present. Choose the one connecting these remaining preimages, making both switches, and obtain the two desired disjoint paths. This supplies the required physical price without ever using a merged vertex as a physical path segment.

If additionally |W|+2 is strictly below the *two*-defect minimum N_2 (which is not guaranteed at a general thin layer), replace both opposite-colored marks by new two-edge paths. At most two bivalent sites remain and the same parity observation forces a dyadic using both connectors, hence V contains a dyadic minus four and U a dyadic minus three. This last extra witness has this explicit additional order license only.

Thus an odd-only step is not an arbitrary bounded odd pair of prices. It always has a true power-minus-one advance; in the opposite-mark class it also has a true power-plus-one advance (the exponents may differ). In particular the two available advances lie on specified dyadic offsets, not on a hypothetical arithmetic extension of V. Whether these extra prices suffice to resolve interrupted alignment remains open.

## 3. Opposite high-degree profiles even with unequal sides

We now extend the written one/two/three-high comparisons [high_opposite.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9431cef72014523575be57232425f5d8b0e81de5/Research/Erdos64/work/astra63/high_opposite.md) and [three_high.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9431cef72014523575be57232425f5d8b0e81de5/Research/Erdos64/work/astra63/three_high.md) to *all* tight port-color splits, not just two bivalents on each side. We retain the existing finite label theorem for three highs as a computer-assisted dependency, not a fresh replay.

If necessary trim edges joining two high sites in W until high sites are independent; this preserves all four bivalent ports, since each deleted endpoint was of degree at least four before that deletion. This is an actual subgraph. At exact capacity, high stars have cubic neighboring vertices with no common neighbor among stars on the same side, by capacity_stars.md. No new 3-connectivity assumption is made on the trimmed W.

Write a,b for the part sizes, x,y=4-x for their respective bivalent counts, t,u for their high counts, and E_A,E_B for summed degree excess above three. Two-direction weighted equality and degree sums give

    b-a=1-x/2,
    E_A-E_B=-1+x/2.                                         (1)

Both sides contain high sites by the strict rainbow comparison. Suppose one high row z in B has degree r>=5. Arbitrarily trim every other high B row to a triple and delete z entirely, as in high_opposite.md. The number of remaining cubic columns of A is

    a-t-x - (E_B-(r-3)) - r = a-t-x-E_B-3.

The column incidence vectors are linearly independent by exactly the same physical projection: a dependence would select full cubic columns, each used row seeing exactly two contacts, yielding a smaller graph with all degrees three after private-row lifting. Quotient the (b-1)-dimensional row space by these columns. Its dimension is

    (b-1) - (a-t-x-E_B-3)
      = (b-a)+t+x+E_B+2
      = t+E_A+4
      = sum_{high A} d_i - 2t + 4.                          (2)

Thus the entire dimension used in the one-, two- and three-column label proofs is **unchanged**, including x=0 and x=4. Their two local tests on the high incidence blocks and on sums of the r neighbor labels use only the physical projection with at most one bad used column, together with actual distinct row contacts. This is legal because W is below N; the projected graph has strictly smaller order (at most a) and its cycles lift at twice the length using distinct private middles. No requirement that a=b enters those local tests or the remaining finite three-high interface calculation. The equality rank and distinctness assumptions are provided by tight capacity in either orientation, not by equal part sizes.

It follows from their written and finite label arguments that for t<=3 **every B high site has degree exactly four**, for any of the three allowed port-color splits. Likewise with the colors exchanged. In particular if both sides have at most three highs, *all* highs are degree four and

    u-t=1-x/2.

In an unbalanced port split the high counts must differ by one, not be equal. A forced odd skeleton with a site of degree five or greater must have at least four high sites on its opposite side. This extends the finite profile restrictions previously stated only for a=b. It is not an exclusion of all-degree-four skeletons.

## 4. A square-and-octagon-free length-four counting filter

Here is a further elementary order filter for the trimmed skeleton, particularly the all-degree-four branch above. In any bipartite graph with neither a square nor an octagon, fix distinct vertices v,w in A. A simple four-edge path v-b-z-c-w has b in N(v) minus N(w) and c in N(w) minus N(v): otherwise z,w or z,v would have two common neighbors. For each pair b,c at most one such z exists by square exclusion. Two paths with distinct b and distinct c have distinct z (otherwise v or w and z share two neighbors), so would form an octagon. Consequently their pairs b,c are pairwise intersecting in a bipartite graph of pairs, hence all share one fixed middle in the sense of a star. Through this fixed middle there are at most d_middle-1 different internal z's (distinctness by square exclusion at the other end). Therefore the number of length-four paths between v,w is at most max_{p in N(v) union N(w)}(d_p-1).

Count these paths by their central vertex in A, with ends unordered. Their exact number is

    P_A = sum_{z in A} sum_{unordered b,c in N(z)} (d_b-1)(d_c-1).

Thus P_A is at most the sum of the above pair caps over all unordered distinct v,w in A. This formula applies also with arbitrary high degrees. In the all-high-degree-four, independent-tight case, exactly 4u distinct A sites see a high site in B, and all are cubic. Pairs avoiding those sites have cap at most two; all others have cap at most three. A useful explicit inequality is

    12a - 8x + 12t + 16u - 10y
                <= 3 binom(a,2) - binom(a-4u,2).            (3)

For the lower bound, provisionally give each low B neighbor weight two and each high B neighbor weight three in the path sum. A high A site has four cubic neighbors and contributes 24, a cubic A site normally 12 plus four for its single high neighbor, and a bivalent A site contributes four. There are 4u such cubic sites with a high neighbor. Now restore the actual weight one of each bivalent B site: each of its two incidences can reduce the contribution by at most five (the other incident weights on that ordinary A site sum at most five, by the one-high-neighbor restriction). This proves the left bound. The pair caps give the right bound. Swap A,B for the second filter. Use also a>=x+t+4u, b>=y+u+4t from the disjoint actual cubic stars. Together with (1) these give the following necessary order thresholds when both high counts are at most three:

    x    t    u    min a    min b    total
    0    1    2       10       11       21
    0    2    3       14       15       29
    2    1    1       10       10       20
    2    2    2       12       12       24
    2    3    3       17       17       34
    4    2    1       11       10       21
    4    3    2       15       14       29

These are **only** elementary necessary filters, not census results, and no candidate of these orders is claimed to exist. The stronger exact count and pair-dependent caps can be checked directly on a candidate skeleton; they need no degree four hypothesis. This supplies a finite catalogue filter as part of the specific upper-price obstruction, not a claim about the general minimal order.

## 5. Remaining issue

The odd-only layer has both arithmetic offset witnesses, in the opposite-mark case, and stringent high-degree profile constraints. The new comparisons do not ensure that the power-plus-one and power-minus-one advances use the same dyadic, nor that the same reference move is a larger member of a two-apart pair. Thus they cannot be substituted blindly into the interrupted alignment proof. The exact failure mode remains repeated single-identification four-port layers and sparse small odd prices among actual caps. None of this evaluates the enormous effective catalogue bound or proves R=O(D) at arbitrary degree. The [companion controls](Pass-540-controls.js) and [receipt](Pass-540-controls.txt) verify parity lift/completion logic on synthetic bipartite graphs, dimension identities and numerical order filters; no underlying structural theorem or Lean proof is newly certified.

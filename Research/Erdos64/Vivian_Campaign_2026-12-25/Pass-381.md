# Pass 381 — Exact phase rigidity between high parallel arms

28 December 2026 UTC. Written structural restriction, with independent arithmetic and a finite topology check. This attacks the repeated-label-pair bank of [Pass 380](Pass-380.md). It confines actual cross-ears between high missing-power arms to seven phase geometries, and gives a stronger exact confinement for minimal tight arms. The five-slot case forces a genuine incidence leaving every unmarked parallel arm. Neither the arbitrary-length arm case nor the unrestricted ceiling is closed.

## 1. Four actual cycles in a repeated pair family

Work with three private logical paths A,B,T between distinct labels u,v, with no other common sites, and real weak slot intervals as in Pass 380. Each has at most k logical edges. Test an additional private ear C from an internal logical anchor of A to one of B, with open support avoiding all three arms. Let its chosen actual interval have low c>0 and signed cost at most t, integers k,t>=1. A single bare or active logical edge is a valid ear (t=1). The paths are physical whenever choices are made; no path joins its own repeated labelled endpoint.

Suppose each of A,B,T has a chosen independent interval missing powers, with the same preceding dyadic P>=4 and lows P+s_A,P+s_B,P+s_T. Their signed costs w_A,w_B,w_T are at most k. Then 1<=s_i<k/2; write delta_i=w_i-2s_i>=1, so the upper endpoint is 2P-delta_i. Put E=10(k+t+1) and assume P>64E. Write x,y for the chosen lower prices from u to the ear feet along A,B. Thus 0<x<P+s_A, 0<y<P+s_B. The prefixes and suffixes of each path supply independent chosen intervals by actual slot boundaries.

The four physical circuits are the two arcs through u and v, and the two mixed u-v routes closed through T. Their exact lower prices are

    L_u = x+y+c,
    L_v = 2P+s_A+s_B-x-y+c,
    L_1 = 2P+s_B+s_T+x-y+c,
    L_2 = 2P+s_A+s_T+y-x+c.                               (1)

They exist one at a time using private actual slots and C, even if their supports overlap between tests. Signed costs w_u,w_v are at most 2k+t, w_1,w_2 at most 3k+t. Every circuit has physical minimum at least three. By avoidance each L_i equals D_i+e_i, D_i a power at least two, 1<=e_i<w_i/2 (D_i=2 allowed only for a minimum of three). Call the four preceding powers a,b,f,g. In particular f,g>=P since both mixed prices exceed P. The identities (1) give

    |f+g-a-b-2P| < E,
    |a-b|+|f-g| <= 2P+E.                                  (2)

For the first bound use the identity L_1+L_2-L_u-L_v=2P+2s_T and the bounded positive residuals. For the second use |x+y-P|+|x-y|=2 max(|x-P/2|,|y-P/2|)<=P+k and add the bounded s and residual terms. These constants are deliberately conservative.

## 2. Exact phase classification

If a<P/8, then L_u<P/8+E<P/4, so L_v>7P/4 and b>=P. Since b,f,g are multiples of P, (2) forces a<E (the only multiple of P within E of this small power is zero). Thus x+y+c=L_u<2E, and all three prices are near zero. The other three circuit lows lie within 6E of 2P, so their preceding powers must be precisely 2P: a smaller power would yield residual at least P-6E, too large, and a larger one exceeds the low. The symmetric b<P/8 case gives the same result with the two suffix coordinates P+s_A-x and P+s_B-y near zero. Call these the tiny start/end corner cases. No cap on c was postulated.

Otherwise all four powers are multiples of P/8 and (2), including a+b>=2P, rounds exactly to

    f+g=a+b+2P,   |a-b|+|f-g|<=2P,   a+b>=2P, f,g>=P.    (3)

Here the last sum bound follows from L_u+L_v>=2P and bounded residuals. The possible ordered quadruples, normalized by P, are exactly

    (a,b,f,g)=(1,1,2,2),
                (2,2,2,4), (2,2,4,2),
                (2,4,4,4), (4,2,4,4).                   (4)

Indeed if f,g differ, their gap at most 2P with both >=P leaves only P,2P (whose sum would give a+b=P, impossible) or 2P,4P; the latter forces a=b=2P. If equal, they are at least 2P. Equality at 2P forces a=b=P; equality at 4P forces {a,b}={2P,4P} by the unique binary representation. Equality at 8P or above would make a+b=2f-2P have at least three binary ones, impossible as a sum of two powers. Thus no bound on the original ear lower or power exponents was necessary.

Define exact phase centers

    c0=(a+b-2P)/2,
    x0=(a-b+2P+f-g)/4,
    y0=(a-b+2P-f+g)/4.

By (1) the true c differs from c0 by at most E, x,y from x0,y0 by at most 3E. The five non-tiny geometries (x0,y0,c0) are

    (P/2,P/2,0);
    (0,P,P), (P,0,P);
    (0,0,2P), (P,P,2P).

The two tiny corners have coordinates (0,0,0) or (P,P,0) within 3E. This is a finite seven-phase restriction for an arbitrary signed-cheap cross ear. In particular any inexpensive direct edge can only join the same end collar or both midpoint collars. Feet outside the three collars cannot cross directly to another path in this family. The result concerns chosen actual price coordinates, not arbitrary full slot maxima.

## 3. Tight arms force a sharper exact confinement

For a non-tiny pattern, use the summed **upper** prices on the u and v circuits. If C offers [c,u_C], the two uppers sum to 4P-delta_A-delta_B+2u_C, yet by avoidance are at most 2(a+b)-2. The lower sums are at least a+b+2. Hence

    c >= c0+1-(s_A+s_B)/2,
    u_C <= 2c0+(delta_A+delta_B-2)/2.                    (5)

Combining with w_C=2c-u_C gives
    w_A+w_B+2w_C >= 6.
Thus if both arms are tight [P+1,2P-1] (s=delta=1, signed cost 3), a midpoint ear is impossible (its upper would be <=0), and any non-tiny ear has signed cost >=0. In particular a direct active slot of excess >=1 cannot occur in a non-tiny pattern. A direct bare edge has c=1 so cannot occur at the medium or expensive phase either.

For a bare edge between tight arms, therefore the tiny start or end case is mandatory. At the start L_v=2P+3-x-y and its preceding power is 2P by the tiny-corner result. Since L_v>2P, we obtain x+y<=2 and hence x=y=1. The corresponding circuit at u is an actual bare triangle with both feet the first bare neighbors. At the end the symmetric argument makes both suffix prices equal one. Logical simplicity and no squares imply these bare cross edges at each endpoint form a matching on its first neighbors: two such edges incident at one neighbor produce a square through the common label.

If each tight arm has just one nonbare slot, the other <=k-1 slots are bare, so the unique active lower is >=P+2-k; a tiny prefix or suffix cannot traverse that large slot. Now a direct active cross edge at the tiny start would have u_x=x,u_y=y for the two bare prefixes. Avoidance on the v circuit implies x+y<=c+1 and u_C<=x+y+1 (using both total arm uppers 2P-1). But u_C>=2c+1 gives c<=1. If c=1 it forces x=y=1, and the u circuit interval includes four. Therefore no direct active cross edge is possible at either end. In a family of at least three tight high missing-power parallel arms each with just one nonbare slot, the only logical edges directly crossing between their interiors are consequently bare first-neighbor triangles at the same label. The third arm used for each comparison lies outside that pair.

## 4. A genuine escape incidence on every tight five-slot arm

If a high missing-power arm has at most five logical edges, high P>64E forces a nonbare edge. Since signed cost <=bare count minus active count <=3 and avoidance gives signed cost>=3, it has exactly five edges, one active slot with excess one, the other four bare, and chosen interval [P+1,2P-1]. Section 3 applies.

Take a family of at least three such private arms with the same preceding P, and an arm with no original degree-loss marks among its four internal sites. **At least one of its internal sites has a logical edge leaving the union of the entire family and their two labels.** This is a finite necessary-topology exclusion, with a reproducible exhaustive control below.

Number the arm's six sites 0 (label u) to 5 (label v). There are ten possible nonconsecutive chord pairs among these sites. Give every chord the bare status for this necessary test, which only relaxes the triangle exclusion; any actual active chord would impose an additional restriction. The only possible cross incidences to other family arms are at site 1 or 4, at most one each, by the matching conclusion. Mark each such incidence by a Boolean flag. If the active edge is at the corresponding terminal end its flag must be zero. A flag at site 1 forbids any local triangle containing edge 01, because its distinct cross triangle shares that edge and would yield a square. The analogous flag at site 4 forbids a local triangle containing 45.

Enumerate the five possible active edge positions, the 2^10 chord subsets, and both flags (20,480 cases). Reject every graph with a square (some pair of distinct sites has two common neighbors), a triangle containing the active edge, a triangle sharing a flagged terminal edge, or a flag using an active terminal edge. In the 143 cases surviving these necessary tests, NONE has degree at least three at all four internal sites after adding the flagged cross incidences. Thus if the arm has no external incidence, some unmarked internal site is underfull, contradiction. This is a fully specified small finite check on a six-vertex topology; no arbitrary graph search is assumed.

For m such arms, at most two arms contain original marker ends of a first-failing rigid opening. Hence at least m-2 distinct arms supply an escaping incidence to real sites outside the whole repeated-label family; the inside endpoints of these incidences are distinct. The exterior targets may repeat and need not give disjoint subsequent routes. This is a new physical obstruction to the high-price repeated-pair alternative of Pass 380, though longer paths and non-tight bands are not covered by the finite five-slot exclusion.

## 5. No intermediate shortcut, including full alternative menus

Even a single reference arm with chosen interval [P+s,2P-delta] gives an exact forbidden-price window for every other private u-v connector, not necessarily one of the high family. If that connector has any actual price q with

    delta <= q <= P-s,

then combining it with the reference interval contains exactly 2P. Independence and simplicity give the contradiction. Therefore every such true price is either <=delta-1 or >=P-s+1. In particular if its full true menu has relative gap bound R, and P>(R+2)k, it cannot straddle the two allowed regions, since a consecutive crossing jump would exceed R times its low endpoint. Thus its full menu either lies entirely below delta<=k or starts at least P-s+1. This includes paths whose isolated powers are far above their chosen interval and rules out a cheap-low, high-true-maximum private connector parallel to a sufficiently high missing-power reference. It also applies to a shortcut within another arm, provided the new terminal route avoids the reference. For a replacement of a subpath of an arm by an ear, a chosen-low saving cannot be intermediate between the two forbidden-price thresholds. Arbitrary incompatible internal price choices are not combined.

This separates the expensive and cheap repeated-pair regimes of Pass 380 geometrically. It does not prohibit a family of many high tight arms by itself; the five-slot result provides an actual source of further incidences that the next step needs to connect or charge.

## 6. Controls and scope

The independent [JS control](Pass381Control.js) and [receipt](Pass381Control.json) enumerate the exact normalized power possibilities in the finite sample and verify all five types. They test 123,269 broad synthetic interval systems (20 avoiding examples), 507,276 direct forbidden-price-window rows, and 352,800 targeted tight direct-edge rows (only two surviving bare corner rows in this sample); a separate loose midpoint example verifies that the midpoint type cannot simply be deleted in general. The 20,480 five-slot topology cases include 143 passing the local square, triangle and flag tests and zero with all interior degrees full. These are synthetic arithmetic controls plus an exhaustive finite *necessary topology* test, not a global graph search or new Lean proof.

Mabel's 1f2ea52 common-apex loss, Eastern 55ced8d and Clarence 83e9975 were unchanged when checked. The next goal is to extract mutually compatible routes from the escaping incidences of many such tight arms, and to extend the charge to the not-necessarily-tight and longer openings left by her sparse-apex theorem.

**Unrestricted vertex ceiling remains open.**

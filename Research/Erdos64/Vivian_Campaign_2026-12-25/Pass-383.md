# Pass 383 — Full-menu cross-ear windows and a bounded exact-power contact network

28 December 2026 UTC. Written, physically tracked price restrictions with independent finite controls. Pass 382 required the chosen cross-ear interval to have bounded signed cost, and the global charge required P much larger than the number of logical sites. **Neither is necessary for the new full-menu lower-price windows.** They hold for every actual price of a private cross ear, regardless of its length or how widely separated its full menu is. They also force the exact-P cross-ear graph on the tight arm family to be a matching, even when the candidate ears overlap. Together with the direct triangular connections, its actual components contain at most six arms. This makes a particular high-price repeated-pair obstruction substantially more rigid; no unrestricted circumference ceiling is claimed.

## 1. Setting and actual price coordinates

Retain an actual rigid opening and m>=3 private logical u-v arms, each using at most k logical steps and offering the chosen interval [P+1,2P-1] for the same dyadic P. Each has exactly one nonbare slot. Assume P>640(2k+1), more than sufficient for the elementary inequalities below and the direct-triangle result of [Pass 382](Pass-382.md). No condition P>>n on the logical order n is imposed for this pass. Nor is any relative gap bound imposed.

Each internal anchor of an arm is on a short bare end collar: its prefix from u or its suffix from v is bare (and has positive length at most k-1). Indeed the one nonbare slot has chosen lower at least P+2-k. Define the foot coordinate a to be its positive bare distance from that end. The remaining side of the same arm offers [P+1-a,2P-1-a] by independent choices of actual private slots. The end labels themselves are not feet.

A cross ear is a simple actual logical route connecting feet on two different arms, with open support outside the **entire** family and avoiding u,v. At each actual price q of that ear, hold an actual realization of q fixed. Use independent chosen intervals on the two arms and a third reference arm T not through the ear. The four cycles of Pass 381 remain actual simple circuits. The ear need not have any particular chosen interval and its signed width is irrelevant. We derive direct forbidden windows on q by using just the fixed realization and the independent arm intervals.

## 2. Same-end feet: a literal triangle or a very high true price

Suppose the feet are at distances a,b from u. Write s=a+b>=2, z=|a-b|. Adding q, the two mixed circuits through the reference T have intervals

    [2P+2+q+(a-b), 4P-2+q+(a-b)],
    [2P+2+q+(b-a), 4P-2+q+(b-a)].

Each excludes its respective closed price interval that would hit 4P. The union of the two forbidden ranges is

    [2-z, 2P-2+z].

They overlap or abut since z is much smaller than P. The long circuit through v has interval [2P+2-s+q,4P-2-s+q]. It hits 4P for q in [2+s,2P-2+s], a range overlapping the previous union. Thus every integer price q from max(1,2-z) through 2P-2+s is impossible. For q=1 and z=0, the circuit through v instead hits 2P if s>=3. The conclusion is

    q=1 with a=b=1,  or  q>=2P+s-1.                     (1)

The q=1 alternative must be one actual edge (all physical edge counts positive), hence one logical step. By the direct-edge exclusion of Pass 381/382 it is a bare first-neighbor triangle, not an active slot with some isolated unit realization. This use of the previous direct result is only at t=1 and does not assume any bound on the length of other ears.

In particular, every genuine cross ear of physical price between 2 and 2P, regardless of the number of logical steps or active slots, is impossible between same-end feet.

## 3. Opposite-end feet: two forbidden full-price ranges

Suppose a is measured from u on A and b from v on B. Write s=a+b. The short and long mixed circuits through T have price intervals

    [P+1+s+q, 2P-1+s+q],
    [3P+3-s+q, 6P-3-s+q].

The long circuit hits 4P for every q in [s+3-2P,P+s-3], covering all positive q up to P+s-3. The short circuit hits 4P for q in [2P+1-s,3P-1-s]. The long circuit hits 8P for q in [2P+3+s,5P-3+s]. The last two ranges overlap or abut because P>=2s+3. Hence every actual q must satisfy

    P+s-2 <= q <= 2P-s,  or  q>=5P-2+s.                 (2)

The stated ranges are necessary, not sufficient claims of realizability. In particular, any actual price P can occur only between opposite first neighbors (a=b=1), and every price from 2P-1 through 5P-1 is excluded at those feet. For q=P+2 and s=2, (2) does not exclude it; we do not round near prices down to exact P.

Neither (1) nor (2) needs signed interval control on C. The same argument works when the full menu contains both low and much higher prices: every price is separately subject to these forbidden ranges. If a common relative gap bound R happens to hold on the full ear menu, (2) additionally prevents straddling the gap from <=2P-s to >=5P-2+s whenever R(2P-s)<3P-2+2s, but this is optional and not used below.

## 4. Opposite collars on the same arm

An exterior ear joining opposite collars of a single arm A (distances a,b from different ends) with open support outside the family is also constrained. With q its actual fixed price, the alternative u-v route via its two bare collar segments has price q+s. A different tight reference arm gives a 2P circuit if q+s<=P-1. Thus q>=P-s.

On A itself, the physical inner route between these feet offers [P+1-s,2P-1-s]. Closing this route with the ear hits 2P for q in [s+1,P+s-1]. Since P>=2s+1, the preceding lower bound P-s is within this forbidden range. Consequently

    q>=P+s.                                             (3)

This inequality uses the real inner route and separately the real comparison arm. For first and last bare neighbors it is q>=P+2, independent of the ear's chosen interval, width, or logical length.

## 5. Exact-P ears form a matching, even allowing overlap

Define a graph on the m arms, joining a pair whenever an actual exterior ear offers **exactly P** as one of its true physical prices. Edges record existence, not disjointness. Select a realization at P when using such an ear. By (1)–(2), every exact-P ear necessarily joins first neighbors at opposite labels. It cannot use a different foot on either arm. We prove:

1. Each arm has at most one distinct partner in this graph.
2. A given pair cannot admit both orientations (u-foot of A to v-foot of B, and v-foot of A to u-foot of B).
3. Exact-P ears between distinct pairs of arms have disjoint open logical supports, whether or not chosen via a disjointness optimization.

For the first two claims, let E,F be exact-P ears incident to a common arm A.

**Same foot, different partners B,C.** Their other feet are at the same label. If E,F meet only at their common A-foot, join them at that foot and close through B and C's long parts to their other label, choosing price P on each long part. The simple circuit has price 4P. If they meet outside A, choose a common exterior site so that the two suffixes from it to B and C have no further shared site. Such a site exists by taking a maximal common site in the coordinatewise order along the two paths oriented away from A. The recombined ear has true price at most 2P and at least 2, since each suffix contains a real edge. It avoids A and all other arms. Equation (1), with A as the third reference, gives a contradiction.

**Opposite feet, different partners B,C.** If E,F have disjoint open supports, join them through the inner part of A at price P-1. The endpoint feet on B,C are at opposite labels. Close through one long part of B or C of price P and a bare end edge of the other of price 1, at their common label. This is an actual simple 4P circuit:

    P+P+(P-1)+P+1 = 4P.

**Opposite feet, same partner B.** If open supports are disjoint, join both inner parts (of A and B) between the ears. The chosen circuit interval starts at 4P-2 and contains 4P: both inner parts offer [P-1,2P-3]. So opposite orientations are impossible also for the same partner.

**Opposite feet, ears intersect outside the family.** Orient E and F from their A-feet to their other feet. Their common logical sites are all outside the family. Select a common site x minimal in the coordinatewise order of positions along the two oriented paths (no common site lies before x on both paths). Select a maximal common site y succeeding x in both positions; x=y is permitted. Joining the two prefixes to x gives a simple exterior ear between the opposite A-feet, and joining the two suffixes from y gives a simple exterior ear between the other feet. Minimality/maximality in this order guarantees simplicity of each recombination. They need not be mutually disjoint: we use their two fixed actual prices for two separate tests. Because x precedes y on both original paths, the combined price of the prefixes and suffixes is at most the sum of original prices 2P, with no extra cost. Every chosen prefix or suffix retains its true original physical realization, and actual slot privacy gives a simple lift. But (3) requires the first recombined price >=P+2. For the other, (2) requires price >=P if the partners are distinct (use A as reference); if the partners coincide, (3) gives >=P+2. Either way the summed price exceeds 2P. Contradiction.

Thus an arm cannot have two different partners or two opposite orientations with its same partner. Multiple same-oriented ears between the same pair are not excluded here; any two with disjoint open supports would themselves make a circuit of price 2P, so they must intersect.

**Disjointness across different pairs.** Consider two exact-P ears whose arm pairs are disjoint. Orient both from their u-foot to their v-foot. If they meet in the exterior, choose a minimal common site in the coordinatewise order and join the two prefixes. This creates a simple exterior ear between the u-feet of the two distinct starting arms. The price is between 2 and 2P (actually below 2P), since no endpoint is a common interior site and each original ear had price P. Equation (1) forbids it; a third arm is available and untouched. Thus the open supports cannot meet. In particular, selecting **one ear per pair** gives a bank of real ears with genuinely disjoint interiors automatically. This is stronger than a combinatorial matching extracted from an already disjoint family.

## 6. Direct triangles and power ears cannot form long alternating chains

For m>=4, Pass 382 proved that all direct cross triangles together form a matching on the arms. Combine that matching with the exact-P matching just proved. There is no pair belonging to both matchings: a triangle joining either pair of same-end first neighbors, an exact-P ear joining opposite first neighbors of that pair, and the other arm's inner route of price P-1 would form a simple circuit of price 1+P+(P-1)=2P.

Furthermore, if a given arm A participates in one direct triangle and one exact-P ear, they must touch **the same foot** of A. Otherwise, on the opposite feet A supplies its actual inner route of price P-1. The triangle, inner route and exact-P ear together give price 2P between same-end feet of their two other partner arms; closing through the two actual long parts to the opposite label at price P each gives 4P. Distinctness of the partners and privacy ensure the circuit is simple. The same-partner case was already excluded.

The union of the two matchings is a graph of alternating paths and even alternating cycles, and at every interior arm of such a component the consecutive edges join at one identical physical first-neighbor foot. All exact-P ears from different pairs have disjoint open support by Section 5, and the triangle edges are bare and use no other interiors. Therefore a simple alternating path with three power edges separated by two triangle edges is a real simple exterior route between opposite first-neighbor feet of its six distinct arms. Its fixed physical price is

    P+1+P+1+P=3P+2.

If m>=7 there is a spare reference arm not among these six, so the long mixed circuit formed with it and the endpoint arms hits 8P: (2) forbids q=3P+2. The intermediate arms only contribute their actual first-neighbor anchors to this path, not their nonbare inner slots. The price-window proof of Section 3 needs only avoidance of the two endpoint arms and the selected reference; intersecting other family arms at their feet does not impair the physical lift. Thus for this test the path is exterior relative to those three arms, even though it is not exterior to the whole family. This is the sole relaxation of the full-family exterior requirement.

Any alternating component containing at least three power edges has such a five-edge path, even a component that is a cycle (take three successive power edges). It follows that each component has at most two power edges, at most three triangle edges, and hence at most six arms. If m<=6 the size conclusion is already immediate; we make no claim that every small component realizes all these possibilities.

We have thus excluded an unbounded chain of exact-P contacts even if the initial candidate ears were presented as overlapping. Every actual realization of that exact power between the arms must organize itself into a bounded matching component. Other prices in the allowed windows are not ruled out.

## 7. Global outside price mass, now on true minima without P>>n

In the actual rigid skeleton setting of Pass 382, delete u,v, contract each arm's internal path and merge the direct triangle pairs for accounting only. Let q0>=ceil(m/2) denote the number of distinguished cluster sites. We use m>=4 here. Assign to every uncontracted logical slot its **full true minimum price**, not the lower endpoint of a selected weak interval. These weights are positive integers. No new physical comparison graph is created by contraction.

As before, the real skeleton with restored marker is 3-connected, so removing u,v and then the marker leaves at most two connected components. A quotient path between distinct clusters with no other cluster in its open interior lifts to a real logical ear between distinct original arms, with interior outside the whole family. Taking every slot at its true minimum gives its exact total price. If it had price below P, (1)–(2) would force it to be a bare first-neighbor triangle (one edge), and its arms would already be in the same cluster. Thus every such segment, **of arbitrary length**, costs at least P. Weighted distances among connected distinct cluster sites are at least P.

The open metric balls of radius P/2 around non-isolated clusters are disjoint, each containing weighted length at least P/2 along a route to another cluster. There are at most two clusters lying in components containing no other cluster. Consequently, with L_min the sum of true slot minima over all uncontracted slots,

    L_min >= (P/2)*max(0,q0-2)
          >= (P/2)*max(0,ceil(m/2)-2).                   (4)

This improves Pass 382 in **two independent ways**: it uses true minima, and needs no scale inequality P>640(k+n+1) relating the band to the number of anchors. Only P sufficiently large relative to the fixed arm length k is needed. Also at least q0-2 uncontracted slots have true minimum at least P/(n-1), by deleting edges at this threshold and counting the necessary connected components, as in Pass 382. When this threshold is >1 they are necessarily nonbare.

Each uncontracted slot of true minimum d contains at least d-1 private physical internal vertices, and these interiors are all disjoint (shared logical anchors are not counted). If the actual opening is logically 2-degenerate, it has at most 2n logical edges. Equation (4) therefore charges at least

    max(0, (P/2)*max(0,q0-2)-2n)

private physical internal vertices outside the arms' contracted supports. This is a real outside-order lower bound, not a bound on the full order or an unrestricted ceiling.

## 8. Mabel's new circumference-to-price reduction

The current [Mabel commit c5d0079](https://github.com/EvanDashRust/Conjecture-Killers/commit/c5d0079d7135bb9556fd05e9cd2fba85272168cb) is a significant simplification of the global target. Her [absolute prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/c5d0079d7135bb9556fd05e9cd2fba85272168cb/Research/Erdos64/work/astra63/absolute_prices.md) gives written polynomial control of all true physical through prices as a function of the **largest logical circumference M** in the actual derivation, without any relative-gap or degree hypothesis. The qualifying width bound is W<=32*10^8 M^17 via the new directed/modular/hybrid band arguments. Setting T=M^2W, the maximum consecutive absolute gap is <=T, hierarchy height <128T^2, and maximum true price <=2^11 T^4<=2^139 M^76. Consequently an independent bound m0 on M suffices for a numerical physical-order bound 2*3^(4(2^139 m0^76)^2+1) by her price-to-order lemma. It would not itself certify all singleton failures or prove the unrestricted problem.

I checked the arithmetic of the new frontier argument: before the first frontier of 2T unexpanded occurrences, each expansion raises the baseline by <=T, height <128T^2, so baseline D<=259T^4. Reserve T proper child intervals (width >=T, excess >=3 each), absorb all remaining full menus using absolute gap T. The complementary maxima sum <=2D+2. Repeat with a disjoint reserve, so the total root maximum <=5D+4<=2^11 T^4. The exponent 76 follows from (M^2 W)^4 and the factor 2^139 from W<2^32 M^17. This arithmetic works with actual occurrences and independent choices as described; I have **not** independently reproved her new width-without-gaps, site-deficit, or height-clock inputs. No Lean proof or complete successful cutoff search has been supplied for this result.

Her separate [circumference-exception theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c5d0079d7135bb9556fd05e9cd2fba85272168cb/Research/Erdos64/work/astra63/circumference_exceptions.md) strengthens the earlier fixed-budget bounded-gap case to maximum circumference, and some growing sublinear exceptional populations. Its local test length still requires fixed R; polynomial true price alone does not supply a uniform R. This is why the absolute full-menu price windows above, which do not use R, are useful in the complementary large-gap branch. The principal missing global step is now an independent uniform logical circumference bound.

## 9. Independent controls

The [integer controls](Pass383Control.js) and [receipt](Pass383Control.json) check 635,904 fixed-price four-circuit rows (same/opposite corners), 51,120 passing same-arm opposite-collar tests, and the recombination ledger for all 46,233 orders of up to eight common sites. They also check 482,596 disjoint-edge pairs of matchings on seven and eight labels: 134,400 have a component with at least three power edges and all exhibit the prohibited alternating path; the remaining 348,196 all have maximum component size at most six. Twenty-five literal interval-cycle controls reproduce the disjoint-ear and alternating-path exact hits. These are independent integer/small-topology checks, not a global graph census, no arbitrary repository scripts executed, no Lean verification.

The full-menu windows concern the tight one-active repeated family. Looser or multiple-active arms and general unbounded logical circumference still require substantially new structure.

**Unrestricted Erdős #64 remains open.**

# Pass 837 — Broken Chain: full-star gap descent and nested powered ears

**Status: a physical descent preserving both gap size and upper headroom, and a quantitative nested-ear obstruction.** This is aimed directly at the one-large and two-large-receiver escapes surviving Pass 836. Unlike the compatible-strip descent in Pass 825, the present descendant preserves the original full-star condition off its two ports and the possible single defect. An absolute gap or series-class bound is not yet obtained.

## 1. Gap-and-tail inheritance through an exact independent sum

Suppose finite nonempty integer menus \(M_1,\ldots,M_t\) are independent, with actual sum menu \(M=\sum_i M_i\). Every term is nonnegative. Write \(a<b\) for adjacent attained prices, \(P=\max M\), \(g=b-a\), \(W=P-b\). Choose any attained representation of b, \(b=\sum_i b_i\). Since b is not the minimum, at least one \(b_j>\min M_j\). Let \(a_j\) be the actual predecessor of \(b_j\) in that term and \(P_j=\max M_j\). Keeping all other choices fixed gives the attained global price \(b-b_j+a_j\), necessarily at most a. Also the total headroom is exactly \(\sum_i(P_i-b_i)=W\). Thus
\[
 \boxed{b_j-a_j\ge g,\qquad P_j-b_j\le W,\qquad
 a_j\le a-\sum_{i\ne j}b_i\le a.}
\tag{1}
\]
In fact these inequalities hold for *every* term in the chosen b-representation which is not at its minimum. In particular the selected term is nonconstant. Notice that this preserves the upper tail as well as the gap; a largest-gap bound on the sum alone would not do that.

In a connected physical graph Y with two terminals x,y, if every vertex lies on some actual simple x,y path, its block-cut tree is a chain between the terminal locations. An off-chain block would have to be entered and left at the same articulation, contradicting the simple-path property. Its actual path lengths therefore form the independent sum over its nonbridge blocks and bridge edges (one per bridge). Choices in consecutive blocks have only their specified articulation in common, so all lift. Equation (1) selects a real nonbridge block in such a chain carrying an adjacent gap at least as large and upper tail no bigger. If Y's open sites have their original full stars except for at most one extra bivalent, the selected block has those same original full stars off its two chain ports. No extra lost degree is introduced by selecting the block: a vertex incident to an outside block is an articulation, and only the two interface articulations can be present in this block. Each port has at least two internal incidences. Original outer terminals are either omitted or remain ports.

## 2. Parallel separator descent without degree damage

Let R be an actual two-connected sub-N receiver in the true vertex minimum, with distinct terminals s,t, full nonterminal sites except e≤1 original bivalent, and terminal prices a<b adjacent as above. Assume
\[
                             g\ge W+3.                         \tag{2}
\]
Allow arbitrary terminal degrees. If deleting s,t disconnects R, or if the edge st exists alongside other terminal paths, view the actual alternative terminal regions separately: for each component C of R-{s,t}, take C together with s,t and its incident edges to them, omitting st; the edge st itself is a singleton alternative when present. Every C touches both s and t by two-connectivity. All vertices of each nonsingleton alternative lie on some simple terminal passage: in the two-connected R each site has two disjoint approaches to the two terminals, and the resulting terminal path can use only one of these components. Each tested physical alternative keeps the original full interior stars; its two terminal degrees are at least one.

Choose an alternative attaining the particular attained upper endpoint b. Since (2) implies b≥4, it is not the edge alone. If its true minimum were at least b, then the finite site-deficit inequality of [site_deficit.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) gives
\[
 p_Y\ge 2b+1-\lfloor3(2+e)/2\rfloor\ge2b-3.
\]
Here the actual site deficit is at most 2+e, even with unbounded contact degrees at the old terminals. But \(P=b+W\le2b-4\), since \(a\ge1\) and (2). Contradiction. This comparison is at strict order below N and uses the separate finite dependency, not the disputed uniform exponent.

Therefore the alternative attaining b has a price at most a. Its largest price below b is an attained predecessor a'≤a, with gap at least g and headroom at most W. If there were at least two actual components of R-{s,t}, this alternative has strictly smaller order. Apply (1) to its actual block chain. We obtain a genuine smaller two-connected receiver with full open stars, adjacent gap \(g'\ge g\), upper tail \(W'\le W\), and predecessor \(a'\le a\). The original condition (2) survives indefinitely. The edge st alone in parallel with a single component does not by itself save a vertex; we do not count that deletion as a strict order reduction (it can be treated with an edge-count secondary measure if its deletion preserves the relevant port condition). The strict disconnected-core statement does not need this extra case.

## 3. Descent via a mixed two-contact body on a longest path

Fix a real longest simple terminal path Q, of P edges, indexed from 0 to P. Put H=P-a=W+g. Every clean ear (including a chord) between Q positions i<j of span D=j-i has saving D-r≥0 by longestness, and that saving belongs to [0,W] or [H,P]. This uses a single genuine substitution on Q.

Take a component C of R-Q with *exactly two distinct Q contacts* i,j. Suppose its genuine clean ear menu has at least one saving ≤W and at least one saving ≥H. Form Y from C and the two contacts with all their edges to C, not the Q interval itself. Every interior site has its original full star, except possibly the original defect. Every vertex lies on a simple i,j passage by disjoint first-hit approaches to Q in R. The actual Y passage menu avoids the translated open gap (D-H,D-W). There are attained prices on both sides. If a_Y is the greatest price at most D-H and b_Y the least price at least D-W, then
\[
 b_Y-a_Y\ge g,\quad P_Y-b_Y\le W,\quad a_Y\le a-(P-D)\le a.
\tag{3}
\]
The true maximum P_Y≤D follows by extending every actual clean passage with the original fixed tails. Y omits the open Q span, which contains a vertex because the crossing clean ear has length at least two and saving at least H. Hence Y has strictly smaller order, even when its two contacts are the original terminals. Use its genuine block chain and (1), not an abstract sum over overlapping ears. Again the selected two-connected child preserves the full-star condition.

This disposes of a mixed *two-contact* component in a minimal gap carrier even if its port-deleted core is connected. A component with three or more contacts is not automatically eligible: retaining only two contacts might damage full sites.

## 4. Closed physical intervals and a surviving indecomposable carrier

For any proper index interval [i,j] of Q, take Y induced by its Q segment and every off-Q component with all contacts in [i,j]. Require that every component touching an **open** interval site has all contacts there, and that no chord from an open interval site goes outside the interval. Chords between sites inside are retained. Precisely these conditions ensure full open stars in Y; outside incidences can occur at the two ends. All its vertices are on simple i,j paths, by the same disjoint approach argument stopped at first Q hits. Its maximum terminal price is exactly D=j-i by longestness of Q.

Suppose this closed interval contains a large-saving actual ear: its contacts are inside the interval and its actual open part is retained. The translated gap and (3) apply, with P_Y=D; the original Q segment gives the high side. The interval is proper, so Y omits at least one original Q site. Select a nonbridge block via (1). This is a strictly smaller full-star gap receiver; additionally its predecessor strictly decreases, by at least the omitted Q-tail length.

All three strict descents preserve actual external-incidence licensing. The parent receiver has outside incidence at each port. At a chosen branch or child interval supplied here, each new port has an omitted neighbor on a sibling, Q tail, or original exterior. Subsequent chain-block selection has outside connections at the discarded bridge or neighboring block where appropriate. The original parent terminals are never turned into damaged interior vertices. In the original H every open site of the final child still has its full original star (except q), so a legitimate cheaper substitute with two ports of internal degree at least two would likewise preserve admissibility. This is a real physical descendant, not a compatible graph carrying a growing collection of uncharged deleted incidences.

Starting with (2), choose a minimum-order carrier among all such descendants. It has at least the initial gap, no more headroom, and no larger predecessor. Then:

* its two deleted terminal sites leave a connected core;
* no exactly-two-contact component of a longest Q is mixed between small and large savings;
* no proper closed Q interval contains a large-saving ear.

There is a large-saving ear: decompose a real low terminal path (price ≤a) by its successive Q visits into actual private-open paths/chords. Add them one at a time to Q. Each decreases the true shortest distance by at most its saving, by substituting the old Q interval into a walk and erasing loops for the distance inequality. If all saves were ≤W, the first move below b could not reach ≤a since g>W; every intermediate shortest distance is a real attained price. Thus there must be a large-saving ear.

Starting at the extreme contact span of any component carrying one such ear (or the span of a crossing chord), repeatedly extend an interval when an off-Q component touches its interior and has a contact outside, or a chord does the same. Include the whole extreme contact span of the extending body. In the minimum carrier this closure reaches the **entire Q**: otherwise it terminates at a proper closed interval containing the original crossing ear. This is a physical entanglement requirement for the surviving gap, not a recursion among abstract menus.

Every proper closed-interval descent consumes at least one unit of predecessor; every mixed-body descent discards the P-1 or more original Q sites apart from at most its two contacts (the actual count is at least P-1). These discarded sites from different stages are disjoint since descendants are nested subgraphs. No N-independent bound on their number is asserted. A class of receivers whose actual terminal menu decomposes all the way into bounded-price two-terminal blocks by these moves cannot carry arbitrarily large gaps satisfying (2).

## 5. Many crossing records, and an exact nesting frontier

There is additional quantitative pressure on the final entangled carrier, or indeed any receiver satisfying the same longest-path gap.

Within any interval of H+2 consecutive **positions** on Q, one off-Q component has at most
\[
                           t=\lfloor W/2\rfloor+2
\tag{4}
\]
contacts. To see this, take a tree inside the component with a single pendant incidence to each contact; every pair's tree distance is a genuine clean ear. A pair in the interval has span≤H+1 and distance≥2; its saving is therefore <H and hence ≤W. With ordered contacts x_0<x_1<..., the savings from x_0 strictly increase by at least two at each step after the first, because at the intermediate pendant leaf the tree walk backtracks at least two edges. Thus at most floor(W/2)+1 later contacts are possible. In total one component sees at most
\[
              T=t\left\lceil\frac{P+1}{H+2}\right\rceil
\]
points of Q. A chord also has at most T contacts. The [global retained-component estimate in Mabel II radial_central.md §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/ee934da28954e63e0dcb1a5abc21ca608cb130d8/Research/Erdos64/work/mabel_ii/expansion/radial_central.md) counts at most 3W+e small-only active sites. Every interior full Q vertex has an extra incidence. Consequently the number m of distinct crossing components and crossing chords is at least
\[
             m\ge\max\{0,\lceil(P-1-2e-3W)/T\rceil\}.
\tag{5}
\]
In particular a near-top gap W=0 with H a fixed positive fraction of P requires linearly many crossing records. At W=0 every ordinary off-Q component supplies a powered ear by the actual contact-folding comparison (as in Mabel's radial_cubic_menu.md): folding its contacts forces a dyadic or a duplicate giving price two; a powered ear with zero saving would itself close a forbidden power of two. Thus all those positive records are crossing when W=0. Chords have price one. At most one exceptional open component is omitted. No simultaneous use of all those records in a path is asserted.

Here is a separate geometric organization of any selection with one actual crossing ear per component, plus chords. Their open parts are private. Put \(L=\lfloor(H+1)/2\rfloor\) and partition each endpoint coordinate into bins of L consecutive integer positions. In one endpoint box, if two records strictly increase in both endpoints, they interleave: their spans exceed H, while the left coordinates differ by less than L. Write them as [i,j],[k,l], i<k<j<l, and true prices r,s. The actual reverse-overlap terminal path gives saving
\[
                   (k-i)+(l-j)-r-s\in[0,W].
\]
The value is nonnegative by longestness and <H by the bin widths, so must be in that band. For a chain of n records strictly increasing in both endpoints, the first-to-last saving equals the sum of consecutive pair savings plus twice the sum of the n-2 interior ear prices. Each price is at least one. It follows that \(n\le\lfloor W/2\rfloor+2=t\). Partition the box by longest increasing-chain rank: each rank class has no pair strictly increasing in both endpoints. Ordering by increasing left and decreasing right (including ties), the intervals in each rank class are weakly nested. Therefore the selected collection has a weakly nested subfamily of size at least
\[
 \frac{\#\text{records}}{t\,\lceil(P+1)/L\rceil^2}.
\tag{6}
\]
At W=0 and H≥εP this is linear in P for the powered selection just obtained. For two weakly nested distinct intervals with the same power price p, their own two actual ears and the two connecting Q arcs form one genuine cycle of length \(2p+\) difference of spans. The same result holds when one endpoint coincides, using the empty connecting arc. Equal intervals of the same p would give a forbidden 2p cycle (for p≥2), and two distinct chords of equal endpoints are unavailable. Thus within a same-price nested family the span differences avoid \(2^k-2p>0\).

This is not yet a contradiction: a sparse modular progression can evade those scalar differences, and weak nesting does not mean simultaneous terminal substitutions. The useful outcome is that any large top-gap escape must supply a linearly large actual nested powered family in the comparable-gap regime, in a full-star physical carrier that cannot be simplified by the three strict moves above. The next attack is to combine these genuinely nested ears with the **full stars between their endpoints** and the interval-closure condition; simply counting nested abstract spans is insufficient. It specifically addresses the top-gap all-windows model surviving Pass 836, rather than purporting to close all headroom regimes.

## 6. Verification and scope

[Deterministic controls](check_pass837.js) exercise 53,169 exact sumset gap transfers, 260 actual finite graph fixtures and 2,092 real block-chain transfers (147 parallel, 1,068 mixed, 877 closed-interval instances). Two high-only synthetic parallel alternatives violate the finite numerical comparison exactly as expected. Additional actual contact and interval geometry controls test 432 contact-window bounds, 30 interleaving reversals, 428 endpoint boxes and 359 nested cycles. [Receipt](check_pass837.txt). The fixtures are not asserted to be dyadic-free true minima; the finite deficit and Mabel global counts remain named dependencies. No unrestricted solution or absolute series-class ceiling is claimed.

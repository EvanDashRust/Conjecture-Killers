# Finite strip partition and a power saving for small logical edits

31 December 2026 UTC. This replaces the limiting [partition of paired intervals](strip_partition.md) for the present width range. The two inputs at the scale of the logical skeleton are [the diameter theorem](unbounded_fan_diameter.md) and [the isolated opposite-pair bound](opposite_strip_exclusion.md). All reconnections are actual paths. The estimates concern logical steps and counts of old edges. No dyadic test substitutes a logical price for a physical one.

## 1. Result

Use a rigid opening \(G=R-e\) of an ordinary derivation strictly below the one-defect minimum N. Let M denote its maximum opened marker-free logical circumference throughout the derivation and w the longest consecutive physical terminal width at its initial raw, raised to one. Fix \(0<\epsilon<1/8\), and assume
\[
                       w\le M^{1-\epsilon}.
\]
For all sufficiently large M, every nonshortest simple logical path P in G between the ends of e admits a strictly shorter simple path between those same ends which loses fewer than
\[
                    g=\big\lceil M^{1-\epsilon/10^6}\big\rceil    \tag{1}
\]
of its original undirected edges. Thus every pair of terminal paths is joined by symmetric-difference steps of size at most \(2g\), first nonincreasing and then nondecreasing in logical length. In particular the gaps between consecutive ordinary **logical** terminal lengths are at most g.

To see the second assertion, iterate strict decreases until reaching a shortest path. All shortest paths are shorter than g by diameter. Across a strict shortening, fewer new edges are added than old ones omitted. This proves the connection assertion. The argument is conditional on the stated upstream written inputs and does not compute an order threshold.

Suppose the claim fails on a sequence of growing M. Use coordinates \(0,\ldots,m\) on P in its order, where \(g\le m=O(M)\) by [width rank](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). We cannot save a positive amount while omitting fewer than g old edges. We use the following scales, rounding lengths up where necessary.
\[
 \begin{aligned}
 \delta&=\epsilon/10^4,\qquad n=M^{1-\delta},
    & R&=100\lceil n\rceil,\qquad T=\lceil M^{1-\delta/2}\rceil,\\
 r&=\lceil M^{1-8\delta}\rceil,
    & b&=\lceil M^{1-4\delta}\rceil,\qquad
         B=\lceil M^{2\delta}\rceil.
 \end{aligned}                                                    \tag{2}
\]
Thus \(g\ge M^{1-\delta/100}\), the diameter is \(o(r)\), and
\[
                     Br=o(b),\qquad b=o(n),\qquad R=o(T).
\]
In particular the action budgets spent below will be \(o(g)\). Let K be an integer sufficiently large for the contradiction in [the opposite-pair bound §1](opposite_strip_exclusion.md#1-finite-scale-consequence) at n and length cutoff \(M^{1-10\delta}\), fixed throughout.

## 2. A domain with an outside crossing for every inner contact

A link is a proper P-ear of length at most r strictly shorter than its span. A proper P-ear has different tips on P, no other P visits and no P edges. Every link has span at least g by direct substitution. Every r-edge interval of P contains a link tip. Indeed from a middle site take a shortest path to one of the far ends of P. Split at P visits. Before the first shortening piece all motions of the P coordinates are at most the total cost so far, \(o(r)\). A shortening piece must occur and gives the required link.

Say two links cross robustly if their four tips are in strictly interlacing order, all gaps between successive tips greater than \(10r\). If some link has no robust crossing, choose one of minimum span among such links and write \([a,c]\) for its closed span. Use as domain
\[
                  P'=[\max(0,a-20r),\,\min(m,c+20r)].
\]
Otherwise take \(P'=[a,c]=[0,m]\). We will edit only within this domain. A link with one tip more than \(20r\) inside \([a,c]\) must have its other tip in \(P'\), as otherwise it would robustly cross the chosen link. Every link strictly inside \([a,c]\) has a robust crossing by minimality. Its crossing need not stay in \(P'\).

Two elementary rules will be used throughout.

* Two links with tips on one stretch of length below g, those tips at distance greater than \(2r\), have disjoint open parts. Otherwise join the tips via a meeting, using at most \(2r\) steps off P. This would save by dropping fewer than g edges.
* When two links run between the same two disjoint bins each of diameter at most \(g/50\), increasing order of their tips on both bins in P order implies that the sum of the two bin gaps is at most \(2r\). If disjoint use the reversal of the middle P section, dropping just the two gaps. If they meet, join each pair of same-bin sites through the meeting, giving the bound by nonshortening within either bin. The same proof with the two actual costs in place of \(2r\) applies to arbitrary proper ears between the bins.

## 3. A finite list of centers and ordered rectangles

Divide the domain into \(k=O(1+m/g)\) consecutive bins of vertices of diameter at most \(g/50\), using pieces of \(\lfloor g/100\rfloor\) vertices and one possible shorter piece. Thus \(k=O(M^{\delta/100})\). Start a list of centers with the ends of all bins, both domain ends and a,c. In the decomposition use all links with tips in the domain. Each joins two different bins.

For an ordered pair of bins \(I,J\) regard I as the source. Use as witnesses pairs of links with source tips at distance greater than \(20r\) and **different** target tips in J. An arbitrary family with no witness is covered either by one center within \(40r\) of all its sources or by one common target. Indeed if two sources are more than \(40r\) apart their target must agree and every other source is more than \(20r\) from at least one of them.

If there are no witnesses add the indicated center for that whole channel, ignoring empty channels. Otherwise put
\[
  l_{IJ}=\min_{\text{witnesses}}\max(x_1,x_2),\qquad
  u_{IJ}=\max_{\text{witnesses}}\min(x_1,x_2),
\]
using the two source positions in a witness. Add those two values to the centers, and add a covering center separately for the sources strictly before \(l_{IJ}\) and those strictly after \(u_{IJ}\), using their respective families. Do this in both directions. The final number of centers is \(O(k^2)\). Call a link stellar if a tip lies within \(500r\) of one of these centers. The remaining links are called paired.

All paired source positions in I toward J lie in
\[
                 (l_{IJ}+500r,\ u_{IJ}-500r).
\]
For different targets the intervals with \(400r\) in place of \(500r\) are disjoint. Otherwise take an interior common point. List target bins cyclically after I, and take a witness strictly before that point for the earlier target bin, and a witness strictly after it for the later one. Such witnesses exist at the two defining extrema. In particular the two witness groups are separated in I by more than \(20r\). Their four links are private by §2. Within each target bin the two arrivals are in strict reverse order, again by §2. The [four-jump table](four_jump_interval.md#three-possible-orders-for-four-jumps) now makes a single path with the original ends, dropping the two within-witness source gaps and the two target gaps. Their total is below g and the source gaps alone exceed the added price. This is impossible.

For each unordered pair of bins orient the first rail in P order and the second against P. Write \(x,y\) for coordinates increasing in these orientations. Sort the paired links by \(x+y\), breaking ties arbitrarily. For an earlier and a later point in this order an inverted coordinate exceeds the later one by at most \(2r\) by §2. Replace each coordinate by its running maximum. These **bookkeeping** coordinates are nondecreasing and within \(2r\) of the true coordinates. Thus the separation into different target intervals in one bin stays valid. The changes never cross any center.

Split each sorted list into maximal consecutive blocks for which neither coordinate changes its open interval between successive centers. There are \(O(k^4)\) blocks altogether, by monotonicity and the center count per list. Use the two closed projection ranges of each block as its rectangle, allowing a single-point range. The interiors of **all** projected intervals are disjoint, by monotonicity within one list and the disjoint target intervals for different lists. A degenerate projection shared between lists cannot be inside a positive-length projection. In one list this assertion also follows from monotonicity. Every paired link uses its own actual tips. Its two adjusted coordinates belong to its rectangle.

## 4. Steps inside one rectangle

In the monotone list of one block take its first point as an anchor. Successively take the first later point where **both** adjusted coordinates have increased by at least R from the preceding anchor. Each such transition is a full step. Use the final range from the last anchor to the end as one further tail step (possibly trivial).

A key elementary property of this rule is the following. For either coordinate on a step, every link of the list with its adjusted coordinate strictly between the two bounds of this step is within R of the initial anchor on **at least one** of its two adjusted coordinates. Indeed it occurs before the next anchor, and at or after the current one by the strict comparison. The tail has the same property without any next anchor. No bound on the larger displacement is required.

A full step is small when neither increment exceeds T. Call a position in such a step eligible for a stellar change if it belongs to either projected step interval, lies more than \(100r\) inside both ends of that interval, and is a true source tip with a stellar link. The source here is understood on the indicated projection. At such a position the **other** tip is within \(500r\) of an original center. Indeed all interior points considered are farther than \(500r\) from every center by §3 and the additional margin. Call the step rich if on one projection there are B such positions pairwise farther than \(10r\), regardless of their target centers.

### No long run of small steps without richness

There is a fixed \(q=10K+20\) such that every q consecutive small steps include a rich step. Suppose otherwise on a sequence. Each of these steps, on each projection, has only \(O(Br)=o(n)\) stellar sources, including its end margins, by maximal separated selection.

Take a middle anchor as a real link L. Its tips are strictly inside \([a,c]\) since all paired links avoid the centers and their \(500r\) neighborhoods. Take a link E crossing L robustly as in §2. At most one E tip belongs to the union of the two bins of the rectangle. Two such tips would have to be in different bins by the required span. Then the interlacing with L would contradict §2 using the robust separations.

In the original P order let L join \(x_*\) to \(y_*\), with \(x_*<y_*\). One E tip is inside this span and one outside. If the inside E tip lies in a rectangle bin, use steps **earlier** in anchor order. The outside E tip misses both bins, and on both projections the chosen earlier steps move outward from this span. If the outside E tip lies in a rectangle bin use steps **later**, moving inward. When neither tip is in a rectangle bin either side works. In each case, staying two steps from the middle anchor and from the ends of the q-step list, we may take K steps separated by at least one intervening step. The E tips miss all their projections. Replacing the E span retains every one of their first projections and skips all their second projections, or conversely. Indeed in the first case the selected projections lie beyond the inside E tip in the two opposite directions, with the outside E tip farther out than one whole bin. In the second case they lie between the two tips of L, with the inside E tip in the gap between the bins. The \(2r\) error at L cannot affect these strict orders.

Use the K pairs of projected steps, enlarged on both sides of each projection by \(10r\). They are still disjoint in the same order and each has both lengths at least n. Use their combined hull on each rail as the two testing intervals. These are still within the two bins because of their distances from the bin-end centers, and E still gives the stated one-rail route. The two order tests hold by the gap as in §2.

For one selected pair except the stellar sources and strips of \(120r\) at both ends, no proper P-ear from a remaining position to P outside this enlarged pair can cost at most r. Its span would exceed its length, and its endpoint would lie in the domain by §2. It would be a paired link. Its adjusted source coordinate lies strictly inside the projection and thus its other adjusted coordinate lies between the other two anchor values by monotonicity of that block. Indeed the adjusted source lies in the same block, by the disjoint interiors and §3. The actual opposite tip therefore lies in the enlarged interval. This is a contradiction.

A path costing at most \(r/3\) from the same source into the open E, internally off P and E, is also impossible. Continue it by the shorter part of E to one tip. The result is a proper P-ear to the outside of the pair of length at most \(r/3+r/2\). Thus the precise hypothesis of [opposite-pair exclusion](opposite_strip_exclusion.md#1-finite-scale-consequence) holds, as \(r/3>M^{1-10\delta}\) and each exceptional count is \(O(Br)=o(n)\). This contradicts the choice of K.

## 5. Trimming the flanks without paying per small step

Write \(Q_0=q+4\). In each rectangle find the earliest beginning of \(Q_0\) consecutive small full steps, and the latest end of such a sequence. If their combined range, inclusive, has at least \(2Q_0\) steps, keep **all** full steps from that beginning to that end as a single central pair of projected intervals. The first and last \(Q_0\) steps of this central pair are small. There is no restriction on any of the intermediate steps. If the two sequences overlap, or do not exist, keep no central pair. Peel all other steps, including any tail.

Put \(J_0=k^4+1\). There are \(O(J_0)\) central pairs. If N denotes the number of peeled steps, then
\[
                          N=O_{K}(J_0+m/T).                   \tag{3}
\]
Indeed a flank without \(Q_0\) consecutive small steps contains at most \(Q_0\) times one plus its number of nonsmall steps. If the initial and final sequences overlap, count their union separately at cost \(2Q_0\). There are at most \(m/T\) nonsmall full steps in total since their two projection increments have sum above T and all step interiors on the rail projections are disjoint. The point of (3) is that a long run of small steps can remain **inside a single interval pair**. A bound on the number of all microscopic flats or the ratio of their two coordinate lengths is unnecessary.

## 6. The intervals used as hubs

Take the following closed portions of the domain.

* Use the original centers with neighborhoods of radius \(600r\), clipped to the domain.
* Include all rectangle ends, all ends of peeled steps and both ends of each central interval, on both projections. On each projection of each peeled step include also the first \(R+10r\) edges, or the whole projection if shorter. Here “first” follows the oriented step, including when it is opposite P order.

Thicken this union by b positions, still clipping to the domain, and unite across any remaining gaps shorter than \(10b\). Use its connected components as **hubs**. This includes a hub at each domain endpoint. The sum of their lengths is
\[
               O\big((J_0+N)(R+b)\big)=o(g).                  \tag{4}
\]
Indeed \(J_0=O(M^{4\delta/100})\) and \(N=O_K(J_0+M^{\delta/2})\). In particular there are at least two hubs. Between consecutive hubs keep the entire original portion of P as one segment, with ends on the hubs and open interior missing them. Call the number of segments l, so \(l=O(J_0+N)=o(B)\).

Each central interval gives one such segment. Its only trimming occurs at the ends, by at most \(b+600r\) at each. In fact its interior contains no original center or other designated checkpoint and all portions taken on peeled steps go outward from it. Its length is at least \(2Q_0R\) before trimming. Each other segment lies either between projection ranges or on a peeled projection after the absorbed beginning. Both assertions use the disjointness of all projection interiors.

We give one alternative hub for each end of every segment, distinct from that end's original hub. All claimed changes are prepared on disjoint end portions. The physical meaning for a pair of mixed changes is given separately.

## 7. End offers

For a noncentral segment, at either end take starts between \(2b\) and \(3b\) inward from its actual hub boundary. There are more than B starts with links there, separated by more than \(10r\), by §2 and \(Br=o(b)\). Every link at such a start reaches a hub. Indeed in a gap between projected ranges it must be stellar by the \(2r\) adjustment bound. On a peeled step a nonstellar link has its adjusted source strictly inside the step, farther than R from its initial coordinate. Therefore its adjusted other end is within R of the opposite starting anchor, by §4. The true other tip lies in the corresponding hub. The endpoint cannot be in the original hub itself, by the lower bound g on the span, (4) and the length of the end portion. The two end portions of a segment of length at least \(10b\) are disjoint.

For a central pair use the two groups of \(Q_0\) small steps at its ends. Work inward at both ends, reversing both coordinates for the last group. In this local orientation the adjusted order and the \(2r\) errors are unchanged in absolute size. Among its steps numbered \(3,\ldots,Q_0-2\) there is a rich one by §4. Name the rich projection X and the other Y for this end. We have B candidate starts for an ordinary change on X by a stellar link to a hub, more than \(10r\) apart.

On Y take starts more than \(100r\) inside its **second** step. This gives more than \(2B\) starts separated by more than \(10r\), using link coverage and \(R\gg Br\). If B of them supply stellar links, use an independent ordinary change there too. Otherwise take B paired links there. Each is a real rung to the other projection X. Its actual X end lies within the second X step up to \(2r\), since the adjusted Y end is strictly inside the second step. Thus it comes **before** any of the selected X stars by at least \(98r\) in the inward orientation. Both rung tips are at distance at least \(R-b-602r\) inward from their own hubs.

All the central end operations are within \(Q_0 T+2r\) of their respective outside ends. They use disjoint boundary portions at the two ends since the candidate tips lie strictly before the last full step in their respective groups. No alternative goes to its own hub, by (4) and the span test. In the rung alternative on Y the proposed new name is the hub at the original end of X, different from Y's hub since the projections lie in different bins with link span at least g.

Fix one link for each need, requiring all the chosen open link interiors disjoint. This can be done **before** the parity choice. A previously selected link hitting the open interiors of two current candidates would yield an off-P walk between the two candidate starts of length at most \(3r\), using just the intervening part of the previous link. Removing loops gives a shortcut dropping fewer than g edges, since these starts differ by more than \(10r\) and lie within one short portion of diameter below g. Thus a previous link excludes at most one candidate. There are fewer than B needs in total. Hubs may receive several offers, even at the same actual vertex. No physical traversal has yet been made through them.

## 8. One terminal path with a small strict saving

Name the hubs in order and use the segments as edges between them. Add one fixed formal closing edge between the two endpoint names. The [held-link parity lemma](held_links.md#1-a-closed-tour-of-held-links) gives a nonidentity selection of end moves making one spanning cycle. Remove the formal edge. The ordered segments of the resulting path connect the two prescribed endpoint names. No loop can occur.

An ordinary selected end change skips the old end portion to its departure and takes its link to the indicated hub. In the mixed case let X run inward from hub A and Y from hub D. X can change to its indicated star hub and Y can change to A. Write \(a_1\) for the inward length to the chosen X star, \(a_2,b_2\) for the lengths to the X and Y tips of the chosen rung. Then \(a_1-a_2\ge98r\), and \(a_2,b_2\gg r\). Use [the mixed-end rule](paired_strip_parity.md#one-ordinary-change-can-pay-for-its-opposite).

* When neither changes, keep the old end portions.
* Only X changing uses the ordinary X change.
* If only Y changes, the two segments meet at A in the abstract path, with no other incidence there. Replace that meeting by the rung between the two interiors, omitting both end portions to the rung. This drops \(a_2+b_2\) edges before paying for the rung.
* If both change, use the ordinary X change, and from Y take the rung and the outer X part back to A. That portion was left free by the X change. The old-edge loss here is \(a_1-a_2+b_2\) before paying for the two links.

All nonidentity uses give a strict saving, even after paying for the links. Every suppression concerns a hub of degree two in the abstract path, never one of its endpoints. Several such suppressions may be consecutive since the segment interiors between the modified portions remain intact.

Inside every unsuppressed hub join its two assigned actual positions by the intervening segment of P, possibly a single site. Use the domain endpoint as the fixed position of the removed closing edge when applicable. No other use of a hub occurs. The end portions, link interiors and unused parts of the segments are disjoint in exactly the arrangement just described. Therefore this is one simple route through the domain, using neither its external prefix nor suffix internally. Put those two portions of P back.

The entire loss of old edges, counting even those replaced at nonzero cost, is bounded by (4) plus
\[
                      O_K\big((J_0+N)b+J_0T\big)=o(g).
\]
Here the \(T\) term is charged just once per original rectangle end, regardless of the number or nature of its inner steps. Every new hub join costs at most the original length of that hub. At least one selected action changed and every changed action saves strictly. We have obtained the forbidden shorter terminal path. This proves (1).

## 9. Status

The [finite replay](check_quantitative_strip.py) and [receipt](check_quantitative_strip.txt) test the three orders for the four-link contradiction, the monotone envelope, greedy anchor and flank accounting (71,575 full steps), and 1,956 nonidentity physical layouts coming from exhaustive endpoint choices on 600 sampled short systems. These include 121 layouts with multiple simultaneous hub suppressions. The synthetic layouts exercise the combinatorial assertions only. They do not establish the thinness or opposite-pair theorem, or give a numerical cutoff in M.

## 10. A variable scale and the width dependence

With [the variable version of the isolated-pair bound](opposite_strip_exclusion.md#8-a-varying-ratio-version) one can strengthen (1). First note the number of rectangles in §3 is in fact \(O(k^2)\). Start with at most one sorted list per bin pair. Any new block after splitting into chambers requires one original center strictly between two successive adjusted coordinates on one of its projections. A particular center can be so used at most once. It belongs to just one bin, the projected ranges for different targets there have disjoint interiors, and the list on a given pair is monotone. This proves the stronger count, so use \(J_0=1+k^2\) henceforth.

Take any \(\rho\to\infty\) with
\[
        \rho\le M^{1/1000},\qquad w\rho^{10}\log^3(2+M)=o(M).
\]
Use (2) with the following replacements, rounding up if needed:
\[
 \begin{gathered}
 n=M/\rho,\quad R=100\lceil n\rceil,\quad r=\lceil M/\rho^8\rceil,
 \quad b=\lceil M/\rho^4\rceil,\quad B=\lceil\rho^2\rceil,\\
 T=\lceil M/\rho^{7/10}\rceil,\qquad
                      g=\lceil M/\rho^{1/5}\rceil .
 \end{gathered}
\]
As before the diameter of G is \(o(r)\) by the actual width bound and \(\rho\le M^{1/1000}\). The length threshold for opposite-pair exclusion is now \(M/\rho^{10}<r/3\), and the exceptional-site cost \(O(Br)=o(n)\). There is no other change in the geometry of §§2–5. In particular all that is needed of the exponent parameters in the short-link and end choices is
\[
              Br=o(b),\quad b=o(n),\quad R=o(T).
\]

This time \(k=O(\rho^{1/5})\), \(J_0=O(\rho^{2/5})\), and \(N=O_K(\rho^{7/10})=o(B)\). Hence both hub lengths and all operation losses in §§6–8 together cost
\[
          O_K\big((J_0+N)R+J_0 T\big)
                         =O_K(M/\rho^{3/10})=o(g).
\]
The same contradiction proves the stronger edit threshold g on every such sequence.

For clarity, whenever \(1\le w\le M\) every nonshortest path admits a shortening dropping at most an absolute multiple of
\[
                M^{1-1/5000}
                   +M\left(\frac{w\log^3(2+M)}M\right)^{1/50} . \tag{5}
\]
Take \(\rho=\min\{M^{1/1000},(M/(w\log^3(2+M)))^{1/10}\}\). If (5) failed by a factor F tending to infinity, \(m=O(M)\) would force \(\rho\to\infty\). Apply the preceding result with \(\rho'=\rho/\min(F,\sqrt\rho)\). This still tends to infinity and now meets the strict little-oh condition. Its shortening budget is at most \(F^{1/5}\) times (5) plus one, contradicting failure by factor F. For \(w>M\) use the elementary \(O(M+w)\) path bound. For any fixed power saving on w this also improves the small exponent in (1).

By [the rank-to-price transfer](rank_transfer_mesh.md#1-statement), for \(1\le w\le M\) the expression (5) also bounds, up to an absolute factor, **all raw and slot physical minima and internal gaps** throughout the same derivation. Indeed take \(\eta=1/8\) there. For \(w>M\), use the earlier \(O(M)\) minimum and gap bound. This includes an explicit decay rate whenever \(w\log^3(2+M)=o(M)\). The constants and threshold are still not numerically evaluated.

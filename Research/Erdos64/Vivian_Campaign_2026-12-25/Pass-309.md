# Pass 309 — Exact-link overhead outside the two-edge W obstruction

27 December 2026 UTC. **Written conditional repair of part of the one-ended strip overhead gap.** This uses the marked bare one-ended block and actual common-fold assumptions of [Mabel's strip frontier](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/strip_frontier.md), [band repair](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/band_w_repair.md) and [untagged strips](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/untagged_strips.md). It does not assume bounded orders of unused varying links or assume that finite W decorations have bounded maxima. It leaves an explicit residual in modulus four.

## 1. Exact link data and bounded physical marks

Use a common through-length congruence modulo d>2. Write s=d/gcd(d,2), so s>=2. Every internal band link has weight a multiple of s by the [interior-link congruence](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/interior_weights.md). All internal band links are nonbare. Consider a consecutive segment of traversed **exact** internal links of a simple route, with every internal skeleton joint regular (its incident links are internal to the band, all supplied, and there is no missing incidence). One can split at the bounded number of seam/terminal contact sites of a band to arrange this.

Use the D/W/V terminology of [exact two sites](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/exact_two_sites.md) and band_w_repair. At all bivalents of an exact nonpath link the decorations are D/V; the exact through lengths are uniformly bounded by that theorem, including for pure paths. Write L for a fixed upper bound on length and, enlarging it, bare order. For the latter bound, exact parallel constituents are binary, a nested constituent's length strictly decreases, and a branch is a serial list of shorter parallel parts and bare edges. The edge-count induction bounded by 4^l at length l is one explicit bound (bare path cases immediate); a serial sum of shorter positive lengths l has sum of 4^length at most 4^(l−1)+4, and there are at most two alternatives.

Call an exact link bad if it is a pure path with an internal W. Such a link has length two, three or four, at most one W, and at length four the W is at the middle site by the local three-arm comparisons. All other exact links are good. The bad-link matching proof of band_w_repair applies at a **regular joint**, even if the third link is an untraversed varying piece of arbitrarily large finite order. That proof uses the two truncated bad links and the third complete nonpath link or a pure link's first bivalent with decoration; no bound on the third link's bare order is used. Consequently no two bad links are consecutive in the regular segment. This does not mean all bad links in a band containing missing incidences form a matching; we use it only between the relevant regular sites.

All D/V sites needed on a sufficiently long such exact segment have uniformly bounded maxima, by the D/V price-pair estimate in band_w_repair (§1), never by a bound on W. In fact a nonpath exact link has at least four internal bivalent D/V sites and bounded bare order, so every one of those D/V sites has a different bounded-distance partner. A good pure link of length at least three has at least two D/V sites. If a link has just one D/V site, pair it with a D/V from one of the nearest good links, at most two links away except for a segment of bounded length at an end. This follows from the bad-link matching rule; the only link type with zero D/V sites is the bad two-edge link. These paths between selected sites are simple in the private serial links, of length bounded in terms of L, even when other arms are not used. The D/V estimate therefore applies to both actual maxima. For a nonpath exact link any spare power arm drawn from an unused alternative stays inside its bare bounded piece and, before reaching the apex, uses at most one D/V decoration. Its cost is bounded by the bounded bare order plus the uniform D/V maximum. The power existence for such a spare is the one-incidence endpoint test of exact_two_sites. No W arm is used for this bound.

Fix H>=1 bounding these actual power arms. At most bounded-length end exceptions are harmless; one could also include them by adding a fixed endpoint term.

## 2. Signed images with both endpoints counted

For an exact link of length l on a through route, at a physical coordinate i with power arm p<=H record the plus and minus images i+p, i-p. Any two marks used on the same route with private arms have distinct same-sign images: a collision gives a physical cycle of length twice the larger power. At a common pole of consecutive links, two spare arms of equal power would also give a dyadic since each such spare power is at least two and their supports are private.

For an exact **nonpath** link we can do better than its internal-arm excess. Flatten its serial decomposition into parallel constituents interspersed with bare edges. The following count includes images from separate possible arms at the two poles of a parallel constituent, without assuming those two arms are simultaneously disjoint. It uses the same local matching of incompatible alternatives as [finite cells](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/finite_cells.md#a-proper-parallel-constituent) (see its proper parallel constituent calculation); here all these parts are clean and W-free by exact_two_sites.

For a parallel constituent of length h, choose one actual through route. At each position on it, including its two outer poles, assign a bounded power: at a bivalent take D/V, and at a split/merge use an unused alternative of a traversed parallel part. If a position belongs to two parts, keep just one assignment. Every nonbivalent internal vertex of the route is a pole of a traversed proper parallel part. Its unused branch is disjoint from other unused branches internally; assignments at opposite poles of **the same** unused branch are the only potentially incompatible pairs. They form a matching of route positions.

For a matched pair at distinct positions at most one of the two same-sign image collisions is possible: the plus collision and minus collision would require opposite strict inequalities on the two power costs. Other pairs cannot collide by actual path/arm privacy. This gives at least
\[
                         2(h+1)-\lfloor(h+1)/2\rfloor
\]
distinct images summed over the two signs. At h=3 or h=5 no loss is possible: each traversed parallel part then has length three or five, odd, and its two spare powers are both even, so their difference cannot equal the odd separation of its poles. The excluded lengths one, two, four would give a duplicate, square or octagon. At h>=6 the displayed floor bound is at least h+5. Thus each clean parallel constituent contributes at least h+5 images including both ends. This is an image count: the paths used for both endpoint images of the same unused alternative need not be used together in one cycle.

A bare run of a>=1 edges between constituent poles has a-1 internal D/V sites and contributes 2(a-1) images, thus a score (images minus length) of a-2>=-1. A zero run costs zero. Between different serial constituents the chosen images are private, even when they come from distinct spare arms at a shared pole. Equality of same-sign images at that pole would force a doubled power via two private arms; such spare powers are at least two. Therefore a nonpath link with k>=1 flattened parallel constituents has total score at least
\[
                           5k-(k+1)=4k-1\ge3.                \tag{1}
\]
Every image here has a physical witness inside its own link and a bounded power cost. It is stronger than merely counting the arms simultaneously chosen on one route, and no W decoration has been bounded or counted.

Now concatenate the exact links in the regular segment, with physical coordinates x given by their common lengths. Choose a dyadic D>L+2H. Sum all the distinct plus images and all the distinct minus images shifted by D. Within a single link mixed-sign collisions are impossible because its length is at most L, while D>L+2H. Across different links both selected arm witnesses can be used with the intervening fixed-length path: their terminal accesses extend along their own chosen route, the link interiors are private, and exactness makes the global coordinates independent of any alternative chosen within a link. A mixed collision of later plus and earlier shifted minus would give a genuine dyadic D; the reverse order and equal positions are excluded by D>2H. Same-sign collisions are excluded as above. Thus for a segment of length n the total distinct image count is at most n+D+1, giving the **global score budget D+1**.

In particular the following lower scores are available:
  
| Exact link type | Lower score (images minus length) |
|---|---:|
| Pure good length l | l-2 |
| Nonpath exact | 3 |
| Bad length 2 with uncounted W | -2 |
| Bad length 3 | -1 |
| Bad length 4 | 0 |

In the last two rows we count only the actual internal D/V sites. At length two a bad link whose W supplies a power <=H may instead contribute score zero. The link is still bad in the matching rule.

## 3. Exact regular segments for all s except two

**Uniform run bound for s>=3.** The number and total actual length of consecutive exact internal links on a regular band segment are bounded in terms of the fixed slot data, without any assumption on the orders of untraversed varying children elsewhere in the band.

For s>=5, no bad link is possible, and every good link supplies a positive score. The global score bound suffices.

For s=4, the only bad link has length four and score zero. Every good link scores at least two, and no consecutive links can be bad. The global score bounds the number of good links, then the bad matching bounds the whole segment.

For s=3, the only bad link has length three with score -1. Call a pure good three-edge link ordinary (score one), and every other good link exceptional (score at least three by (1) or its pure length). If b,p,r count the bad, ordinary and exceptional links, respectively, then b<=p+r+1, so the total score is at least
\[
                       -b+p+3r\ge2r-1 .
\]
Consequently r<=(D+2)/2, a uniform bound. Delete these exceptional links to split the segment into boundedly many runs of pure three-edge links. Inside any such run with t links and n=3t choose one power at its good sites. Each link supplies one or two powers at positions nonzero modulo three, at least 2t-ceil(t/2) in total.

Here apply the new [two shifts modulo three](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/two_shift_three.md) calculation. For clarity: unshifted plus and minus residue counts are P_a,M_a. For either shift D or 2D the two image sets are disjoint and occupy at most B=(n+2D)/3+1 cells in any one residue. Every position and every power is nonzero modulo three, so exactly one sign is zero at each marked position. Since the two shifts have opposite nonzero residues, all four inequalities P_0+M_j<=B and M_0+P_j<=B (j=1,2) hold. Their sum gives 3k<=4B when k is the number of marked positions. Hence
\[
    (3t-1)/2\le k\le4(3t+2D)/9+4/3,
    \qquad t\le16D/3+11 .
\]
Each run is bounded, completing the proof. This handles both saturated mixtures of W and ordinary links and the nonsaturated longer exact nonpaths; it does not require an all-type residue argument for positions inside the exceptional links.

## 4. Modulus four: isolate the only remaining exact-link charge

The remaining s=2 means d=4. Let b_2(H) count the bad length-two links whose W midpoint has **no certified power arm of cost at most H**, for the chosen cap enlarged as needed. (The looser count of all bad two-edge links also works.) Their score is -2. Every other good or bad link has score nonnegative. More specifically other good links than pure length two score at least two. Thus if r is the number of those other good links,
\[
                       2r-2b_2(H)\le D+1.
\]
Remove these r links and the b_2(H) uncounted bad links. The remaining runs consist only of two-edge links with a bounded middle power and bad four-edge links with bounded powers at the two odd positions. The four-edge link's W at position two is uncounted. Therefore every odd position of each run is marked by a bounded power. Because the link lengths are even, these are sites at successive physical distances exactly two, with private arms. The elementary spacing-two bound of [nonbare path](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/nonbare_path.md#an-elementary-spacing-bound-including-cost-two) applies. One explicit (deliberately loose) version is the following recursion for a power cap C:
\[
             M(1)=1,\quad
             M(C)=2((C+1)+(C+2)M(C/2))+1 .
\]
To see it, number the marked sites consecutively, so pair distance is 2(j-i). Two consecutive cost-one sites are impossible. The even-cost subset, after halving its costs, has the standard two-image bound with shift 2C in the index coordinates, hence has at most (n+2C)/2 members among n sites. Pair consecutive indices, with at most one leftover. At most C+1 pairs lack a unit. In a run of the other pairs the unit must stay in the same position of each pair; a switch gives a unit-index distance one or three, closing to four or eight. The even-cost sites of that run are then at index spacing two and halved cost cap C/2, obeying the same spacing constraint. This proves the stated recursion. Each remaining odd-position run thus has total physical length at most 2M(C) for a dyadic C>=H.

We have proved the quantitative alternative
\[
          \boxed{\quad\text{length of a regular exact segment}
                       \le C_0(1+b_2(H))\quad (d=4),\quad}
\]
with C_0 depending only on fixed data and H. No other exact type can cause the overhead failure. In particular a W with a terminal-edge option that gives a power two at the midpoint does not belong to b_2(H), even if its full maximum is huge.

A further price-pressure test on a pure remaining long run of length-two and bad length-four links is available before deleting unbounded W marks. At every odd position one has an ordinary column menu of type unit, power >=4, or 2 and Q+1, by [mixed aligned](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/mixed_aligned.md#ordinary-columns-in-arbitrary-degree) for the actual W with two contacts, or by the good D/V arm. The pair condition is exactly the aligned arithmetic constraint in index coordinates at spacing two. If the run has n odd positions, take the largest dyadic S<=n/52 and discard all menus whose offered maximum is at least S. The counting lemma n<=22h+13S+10 gives h>=(3n/4-10)/22. For n sufficiently large, D/V prices are uniformly bounded but S grows, with S>n/104. Thus such a long run forces linearly many large offered W menu prices at two-edge midpoints. This does **not** imply a linear number of genuine infinite-price attachments in the original base-root law, since runs on optimized paths can be exceptionally situated. Likewise a B-type column with small available power two but a huge odd option counts in this price-pressure estimate, not necessarily in b_2(H). The signed-image overhead and large-menu pressure are distinct conclusions.

## 5. Consequence for the outstanding route-overhead estimate

In the [maximum retained-count route](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/ratio_route.md#choosing-paths-and-counting-their-edges), let k count the varying children actually traversed at a node. The earlier argument bounds the number of its rigid bands by O(1+k). To recall the license: a run of unselected bands and seams cannot contain a varying link away from the end bands, since resetting the passages in that band and its two neighbors would add a positive count while removing only exact links. A sufficiently long consecutive run of entirely exact bands would violate [untagged strips](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/untagged_strips.md#long-runs-of-consecutive-bands), using the bounded-bare-order single-band result with **no holes**. Seams have two links and the actual exact seam expansions have bounded order.

Within a visited band split the route at varying traversals and at its boundedly many nonregular seam/terminal sites. The pieces between are precisely the regular exact segments proved above. The total number of such segments is O(1+k), since the number of bands is O(1+k), and each band has at most the four seam incidences or real-pole contacts besides its interior. Exact seam/terminal links contribute at most another O(1+k). Series and parallel nodes use their existing exact-run and binary estimates.

Consequently, **for every common congruence divisor d>2 with d neq4**, the route-overhead gap identified in strip_frontier is filled under the stated earlier inputs:
\[
                     \boxed{\text{actual length outside traversed varying children}
                             =O(1+k).}
\]
For d=4 the same reasoning gives O(1+k+B2), where B2 is the number of residual uncounted W-midpoint length-two exact links along the traversed regular band segments. This avoids any unjustified assumption that unused varying children of a band are bounded in number or size. Only the unselected-band replacement step invokes the absence of varying links in an **entire** band; the exact-run image argument does not. In particular it addresses the specific gap in strip_frontier rather than reusing the bounded-decorated-order premise.

This is a partial uniform estimate for the congruence case, not a completed one-ended-block contradiction. In a prospective application with common gcd g>2, a divisor d>2 other than four can be chosen unless g=4, but one must also verify the rest of the spectral/recurrence and large-link inputs (including the separate endpoint-price correction in strip_frontier). The modulus-four case is still open; it is now localized to the two-edge W-midpoint charge. We have not shown that B2=O(1+k), that the relevant old W offers bounded powers, or that the forced large W prices can be converted into a forbidden auxiliary tagged configuration.

## 6. Independent controls and scope

[Pass309Control.js](Pass309Control.js), [receipt](Pass309Control.json). The deterministic controls check the arithmetic/incompatibility bookkeeping, not the existence of a full marked host:
* 50,000 seeded local parallel image assignments; 22,556 pass the allowed-collision test, including 664 permitted same-sign matched collisions. The h+5 lower count holds in those controls.
* 16,000 actual arithmetic lists of bounded power marks at nonzero residues modulo three, 472,055 marks; the two-shift inequalities and length bound are checked.
* 12,000 spacing-two arithmetic lists, and 1,000 odd-lattice structural fixtures from length-two and length-four links.
* 30,000 abstract regular link-type lists check the score bills for s=2,3,4 and larger, including 4,293 modulus-two runs.

No test executes collaborator code, normalizes an infinite-price arm, or certifies the imported growing comparison theorems. The analytical overhead result is conditional on their stated inputs.

## 7. Collaborator checkpoint

[Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/tree/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63) added the two-shift length-three argument used in Section 3. Pass 309 extends it to mixed exact lengths and nonpaths by bounded signed-image excess, and isolates the length-two W exception in modulus four.

[Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/tree/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front) keeps the main written ratio 1448/775 and finite saving 105; the new FourteenPoints inequality 28n-15e >= a+x+rho-2Delta is explicitly conditional on controlling high-arity loss Delta, not a proof of 28/15. MergedMarks, RealStars and ActiveOwners improve the structural budgets. [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence) unchanged. The unrestricted floor is 40; global ceiling remains open, fully Lean density 17/9. No new numerical unrestricted jaw is claimed in this pass.

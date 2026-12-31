# Pass 608 — Two-sided shadows of near-power prices and second-neighbor reverse comparisons

31 December 2026 UTC. A new restriction on the remaining odd-interruption escape in the nearly-linear **true maximum price** bound. The unrestricted order and circumference ceilings remain open. Mabel's pinned head is [c86bc956](https://github.com/EvanDashRust/Conjecture-Killers/commit/c86bc9562314f92154373fde4a3af2983e839edf); Clarence 83e99751 and Eastern 55ced8de unchanged.

## 1. New collaborative frontier: all fixed logical expansion rates

Mabel's [restart 48](https://github.com/EvanDashRust/Conjecture-Killers/blob/c86bc956/Research/Erdos64/work/astra63/ViseRestart48.md) synthesizes the mixed-tree exclusion and new cheap consecutive prices. Her [logical separator transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/c86bc956/Research/Erdos64/work/astra63/logical_separator_transfer.md) proves the written relative-damage restriction for genuine ordinary logical regions of order n>=cM at fixed positive expansion alpha: the number of low physical anchors exceeds 10^-5 alpha n eventually. At o(n) low anchors it gives a separator and pathwidth o(n), even balancing arbitrary vertex demands. This supersedes the fixed-period scans of Passes 604–607 in this class; the theorem does not assert that a maximum-circumference opening expands, or that o(n)=o(M) when n/M grows. Its proof uses actual arms at a common label and the prescribed linear stable return. It remains an asymptotic written implication at the one-defect comparison, not an end-to-end Lean proof or an effective finite ceiling.

The following independent argument attacks a separate problem where the true maximum R is still potentially much larger than the logical/minimum scale K=O(M). It strengthens the necessary configurations of [plain parity images](https://github.com/EvanDashRust/Conjecture-Killers/blob/c86bc956/Research/Erdos64/work/astra63/plain_parity_images.md).

## 2. Exact data and arbitrary-price shadows

Assume the hypothetical nearly uninterrupted plain segment of [half-linear prices §§5–6](https://github.com/EvanDashRust/Conjecture-Killers/blob/c86bc956/Research/Erdos64/work/astra63/half_linear_prices.md#5-a-single-nearly-uninterrupted-segment). There are n growing plain sites, o(n) unserved, all other cap maxima at most H=o(n), and total nonplain advances B=o(n). Reference plain increments are 2; at every forced odd interruption choose the larger of a pair differing by 2. Use any even advance where available. Let x_i be the strictly increasing reference coordinates. A cycle between two sites with chosen prices a,b has length a+b+|x_i-x_j|; each intervening forced odd interruption may independently reduce it by 2. No cycle of power-of-two length at least four exists. These are simultaneous actual physical choices on one pair closure.

Break into parity blocks at forced odd interruptions; let L_I be the integer span of each block increased by one. As in the cited image argument, max L_I=o(n), and choose a dyadic S>=10(H+max L_I+1) with S=o(n). Drop the o(n) unit sites, the unserved sites, and the exceptional sites with more than one even power. For each remaining site fix its unique even dyadic P_i>=4. Its two primary positions are
```
        F_i = x_i+P_i,          G_i = x_i-P_i+S .
```
They are all distinct by the earlier physical image argument. Their containing interval has length 2n+o(n), so its unoccupied set Z has size o(n). Dropped images are included in Z. Work only with retained sites and actual cap prices a<=H.

**Arbitrary-price shadow rule.** Put F(i,a)=x_i+a and G(i,a)=x_i-a+S. No F(i,a) can coincide with any primary G_j, and no G(i,a) can coincide with any primary F_j. More generally the two unions of *all* actual price images of the two signs are disjoint: a cross collision gives reference gap S-a-b>0 and hence the dyadic S, with actual choices on the distinct two caps. A same-site cross collision is impossible since S>2H.

If a is not P_i, and neither image belongs to Z, the same-sign matches have the exact form
```
        x_k-P_k = x_i-a,      x_j+P_j = x_i+a,
        k<i<j,                P_k<a, P_j<a.                    (1)
```
Indeed a plus match at an earlier site gives a+P_j+gap=2P_j; a minus match at a later site gives 2P_k. Both are forbidden, and a match at i would be a=P_i. The two matched sites are unique; their gap satisfies
```
                       x_j-x_k = 2a-P_j-P_k.                    (2)
```
The real cycle between these two *primary* caps therefore has reference length 2a. Only two caps are traversed, not three. In particular every non-primary available price is either recorded in a hole of one sign, or demands two distinct smaller-power stations, one on each side at distance less than a. This gives local price-count estimates: for any t<=H, the number of prices <=t at i other than P_i is at most the number of holes in [x_i+1,x_i+t] plus the number of forward primary stations within distance t having P_j<t. The analogous backward estimate uses [x_i-t+S,x_i-1+S]. These follow by injectivity of the images for distinct prices at a fixed site.

## 3. Near-power choices must have very local shadows

Fix a positive integer d and fixed epsilon>0. Consider any price a=Q+d, where Q is a power of two and Q>=epsilon L_I at its site i. Restrict to the non-primary such prices; bounded block spans can be dropped at a cost o(n), because there are at most B+1=o(n) blocks. All sufficiently large remaining Q have Q>d.

**Claim:** except at o(n) sites, every such available price has both shadows (1), and the interval from k to j crosses fewer than d forced odd interruptions. Hence the two shadows are confined to at most d successive parity blocks. If d is even the number of crossed forced odd interruptions is even, hence at most d-2; if d is odd it is even and at least two (each shadow has parity opposite x_i), hence between two and d-1. In particular for d=1 this is impossible.

To verify the exceptional count for any one sign, suppose several stations supply the same image with possibly different Q. For any two of these stations the positive coordinate difference equals the difference of the two powers, and the reference cycle joining their selected prices is 2*max(Q)+2d. If at least d forced odd interruptions intervene, choose the smaller advance at d of them to obtain the genuine dyadic 2*max(Q). Thus the indices mapping to any fixed image lie in at most d consecutive parity blocks. Within any one block I, the possible powers Q lie in an interval of length L_I with lower endpoint at least epsilon L_I. There are at most 2+ceil(log2(1+1/epsilon)) such powers. Each determines the unique station coordinate for the fixed image. This bounds the image multiplicity by an absolute constant depending only on d and epsilon. Since |Z|=o(n), only o(n) sites admit any choice of the specified kind with that sign in Z. Repeat for the other sign. This count covers all eligible choices, not just one conveniently selected price at each site.

Outside those exceptions, (1)–(2) give reference cycle 2Q+2d between the matched primary caps themselves. Again d forced odd interruptions would yield 2Q, so fewer than d occur. The parity assertions follow from x_j-x_k even (both P's and 2a even), and from x_i-to-shadow differences having parity d. This proves the claim. It recovers the earlier sparseness of large Q+1 but also restricts every other fixed positive offset from a power.

For d=2, both shadows are necessarily in the **same block**. If Q>2L_I, their powers must each equal Q: a=Q+2 and a-P_j or a-P_k is bounded by L_I, whereas the next smaller power is at most Q/2 and the next larger is 2Q>a. Thus the two exact shadow positions are x_i-2 and x_i+2, both with power Q. A large imitated power plus two is not free: it requires matching powers at both adjacent actual coordinates. For general fixed d, on the union of the at most d relevant blocks, whenever its coordinate span is less than Q/2 and Q>d the same argument forces both primaries to be Q and the exact distances to be d.

## 4. A new second-neighbor reverse comparison

At two ordinary E caps i,j separated by an actual reference gap g<=4, strip the two outside leads at each to leave disjoint ordinary poles. The four-offset comparison of [folded spacers](https://github.com/EvanDashRust/Conjecture-Killers/blob/c86bc956/Research/Erdos64/work/astra63/folded_spacers.md#four-exact-offsets) at total offset 4-g forces actual a in A_i and b in A_j with
```
                              a+b-g=D                          (3)
```
dyadic D>=4, subject to its strict order slack. The exceptional t=0 result D=2 requires both poles to have terminal edges; this gives cap price 3 and is absent at all but o(n) sites by the earlier Q=2 exclusion. No reverse traversal of the original rails is assumed: this is the smaller comparison graph only.

For any solution put t=x_i+a=x_j+D-b and s=x_j-b+S=x_i+a-D+S. A collision between t and any opposite-sign primary gives the actual dyadic S, as above; the same holds for s. A same-sign collision outside the closed interval of sites [i,j] gives a dyadic 2P_k (on the nearer end of the tested pair) or D (on the opposite end). For instance t with plus primary k>j gives x_k-x_j=D-b-P_k, closing a genuine D using b and P_k. The other three cases are symmetric exact equalities. Thus any primary matches for these two images are inside [i,j].

Moreover across any disjoint, ordered closed intervals satisfying (3), each sign's image is injective even when the solution is selected arbitrarily. Equal t's for a first pair and later pair give the *first pair's D* from the first right price and later left price, with their real intervening gap. Equal s's give the later pair's D with the same two selected prices. Thus at most |Z| intervals in such a disjoint list can admit any solution putting one designated sign in Z. Partition the consecutive three-site intervals into three classes to apply this bound to overlapping triples.

Take a triple of consecutive served ordinary plain sites with no intervening nonplain step. Their coordinates relative to the first are 0,2,4. Write p,q,r for their unique primary powers. The pair of outer caps has g=4, so (3) holds (except the excluded terminal-edge case). For all but o(n) such triples, **every** reverse solution has
```
               a in {p, q+2, r+4},   b in {p+4, q+2, r}.
```
These are exactly the possibilities from matching the two images at one of the three primary sites. Test the nine choices. All powers are multiples of four. The cases using precisely one q+2 and another price from the list give excess modulo four equal to two, hence fail. Taking a=r+4,b=p+4 gives D=p+r+4, forbidden by the actual positive-gap closure with the native outer powers. Taking a=p,b=r gives p+r-4, which is a dyadic only if min(p,r)=4. Therefore the only remaining possibilities are:

1. The right cap contains p+4, imitating the left power;
2. The left cap contains r+4, imitating the right power;
3. Both outer caps contain q+2, imitating the middle power;
4. The small-power exception min(p,r)=4 and both native powers used (also subject to actual pair avoidance).

This is a new necessary second-neighbor relation, in addition to the previous nearest-neighbor imitation law in plain_parity_images §4. In particular for large powers, choices at adjacent pairs cannot be analyzed independently: if the outside four-offset imitations are absent, the same middle power plus two must occur on *both* outside caps. Section 3 then forces its two-sided shadows whenever its scale is large relative to the block.

## 5. Arithmetic controls and remaining obstacle

Independent hosted enumeration over powers 4 through 2^18 checked 44,217 triple cases, retaining 15,164 reverse solutions after the direct outer power conflict test. The four classes above contained respectively 4,879, 4,879, 4,879 and 527 cases. All reductions hold symbolically by the identities and modulus-four argument. A separate 4,624-case two-site check for gaps 1–4 and 4,060 shadow-coordinate identities for shifts 1–8 found no discrepancy. No full graph or Lean replay is implied.

These restrictions may help remove the forced-odd interruption escape of half_linear_prices: all large near-power offers must propagate locally, and adjacent and second-neighbor comparisons force linked imitators. They do not prove R=O(K). A stubborn case is allowed to have many blocks with large primary powers relative to block span and sparse low-price odd menus; the cheap-consecutive theorem supplies fixed runs, not automatically positive proportional density at low prices. In parallel, the new fixed-expansion exclusion leaves vanishing expansion and order n much larger than M. Neither case is an unrestricted finite ceiling.

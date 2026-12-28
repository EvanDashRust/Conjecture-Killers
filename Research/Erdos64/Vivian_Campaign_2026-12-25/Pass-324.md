# Pass 324 — Chord parity deletion certificates and a linear-size exact savings bank

28 December 2026 UTC. **Written finite upper-side deductions with independent controls.** We use Mabel's new [chord-rank test](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/chord_rank.md) and [every feasible pairing](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/every_feasible_steps.md). The new chord test uses the actual family of eligible rim circuits, including cycles newly admitted after deleting chords, rather than only the dimension of their potential binary space. The second result reduces the sufficient number of bounded-span independent menus from quadratic to linear, even with only two-step differences, and gives an exact absolute two-power shortening certificate. The unrestricted order ceiling remains open.

## 1. Exact parity certificate on a chorded longest cycle

Use the hypotheses of Mabel's chord-rank test, namely a nonspanning longest C in a finite simple 2-connected cubic graph. Her construction also works whenever actual chord endpoints and chosen exterior feet are disjoint, each used physical component receives a positive even number of distinct chosen exterior feet, and the unused C sites form T. There is at least one chosen exterior foot; it is compulsory. In that broader setting keep t=|T|. Distinct hubs represent distinct physical connected exterior components, so each actual use gives one private path through its component, with no need to route two disjoint paths through one hub.

Let M be the chord matching, m=|M|, and B the compulsory exterior feet (all but one in each odd exterior component in the original cubic application). Let Q denote the multigraph on nonempty C intervals between B sites, with chords as its edges (loops and parallel edges allowed). Every chord-only circuit that contains B determines a binary even set S of chords in Q. For each even S, construct the missing rim edges D(S) **uniquely**: on each interval pair consecutive selected chord endpoints in cyclic rim order and delete the rim segments between the paired endpoints. Other rim edges are used. This is forced because the boundary modulo two is precisely the chosen chord endpoints and a rim edge at B is retained. Keep all chords in S. The resulting graph, ignoring isolated sites, is 2-regular. Test whether it is one connected circuit; if yes call S a valid rim support and record its omission mask O(S), the chords with at least one actual endpoint omitted from that circuit. Always S∩O(S)=empty. The reference rim has S=O=empty. The map S→D(S), viewed over the binary field on the space of even sets in Q, is linear: its boundary is linear and the deleted-edge set with that boundary and the fixed zero deletion at B is unique. Connectivity of the circuit is **not** a linear condition.

Now delete an arbitrary chord set R from the auxiliary parity graph, as Mabel does. Ends of the retained chords and all B sites are compulsory; T and the endpoints of R are optional. The pure rim circuits of this new comparison are exactly
```
H_R = { valid S : S∩R=empty and O(S)⊆R }.
```
This includes circuits that were not admitted before deletion. In particular it is generally FALSE to use merely the original Hamiltonian circuits avoiding R: deleting a chord makes its endpoints optional. The exact support/omission masks retain this change in the parity comparison.

Define the binary vector
```
v_R = XOR_{S∈H_R} (1,S).
```
If v_R≠0, there is an actual edge f with an odd number of pure rim circuits through it. If the first coordinate is one, use a real rim edge incident to B. Otherwise a nonzero chord coordinate specifies that retained chord. In the full auxiliary graph the Cameron–Thomassen theorem (cited in Mabel's rank proof) gives even parity through that same edge with all compulsory vertices. Hence at least one cycle through f uses an exterior hub. All actual exterior paths chosen by this cycle can be maximized independently. If their maximum prices are h_i, longestness gives Mabel's exact real-budget comparison
```
sum_used(h_i−1) ≤ t+2|R|.
```
The cycle contains the actual specified edge f, including when f is a chord. Conversely if v_R=0, every pure rim edge count is even: on a rim edge its use bit is 1 plus the corresponding linear coordinate of D(S), while a chord use bit is its coordinate in S. The test is therefore precisely the pure-rim fixed-edge parity obstruction, not a proxy based on how many chord vectors exist.

This gives a finite adaptive deletion certificate: find the smallest R with v_R≠0 rather than always spend beta−1 deletions, where beta is the cycle rank of Q. The rank bound is a universal upper bound on this search by Mabel's theorem: retain a forest and at most one additional chord; at most one nonzero valid support remains. If the adaptive certificate needs fewer deletions, its exterior-return budget is genuinely smaller. This is a necessary comparison at the original C, not an upper bound on its length by itself.

### A support-count sufficient test

For a uniform deletion set R of size r, the expected number of nonreference valid supports admitted is exactly
```
sum_{valid S≠0} binom(m−|S|−|O(S)|, r−|O(S)|) / binom(m,r),
```
with impossible binomial choices set to zero. If the sum is <3, some R admits at most two nonreference supports. Together with 0 their vector XOR has nonzero first coordinate if there are zero or two alternatives, or a nonzero chord coordinate if there is one. The preceding exterior budget follows. This can be used with a bound on each class of support/omission sizes, instead of enumerating the exact admissible deletion set.

## 2. Parity moment and exponential chord-circuit obstruction under safe deletion

Call a chord protected for deletion if both its ends are first or last chord endpoints in their respective gaps between B sites. A site with no retained chord on the chain connecting it to a B edge is forced in any pure rim circuit through B. Thus each of these protected endpoints is forced even if its chord is deleted. This remains true when any subset of the protected set P is deleted. In particular deletion of R⊆P cannot admit new omitted chord endpoints, and
```
H_R={S∈H_empty : S∩R=empty}.
```
The original pure family H_empty contains every chord endpoint and every B site, but may omit T. It is not necessarily a family of spanning Hamilton cycles.

Project H_empty onto the protected coordinates P, and let U be the set of projection vectors with odd fibre cardinality. If U is nonempty, define d as the least integer for which one squarefree monomial on protected coordinates of degree d has odd sum over U. Such a d always exists: the full Boolean monomial basis spans all functions on that cube. For every proper subset of a minimum degree monomial's support D, the moment vanishes. Expanding the product of (1+x_i) for i in D shows an odd number of H_empty avoids D, while every proper subset gives an even avoidance count. If d≥1, delete just D minus one coordinate j. The number avoiding this smaller set is even and the number among them also avoiding j is odd. Thus an odd number of pure circuits uses the retained chord j. By Section 1, this forces an actual exterior visit through j with at most d−1 deleted chords. If d=0, delete none and use an edge at B.

There is a simple sharp support bound
```
|U| ≥ 2^d,       d ≤ floor(log_2 |H_empty|).
```
Proof: by induction on d. For d≥1, U is nonempty of even size, so some coordinate varies. Each half at a fixed value of that coordinate has vanishing moments of degrees below d−1 by multiplying with the coordinate or its complement. Each half is nonempty and therefore has size at least 2^(d−1). This proof also works with affine linear coordinates because all polynomials of degrees below d have zero sums.

In particular if ALL chords are protected, then U=H_empty. At fixed exterior maxima h_i≥p, if p−1>t, a dyadic-free longest-cycle candidate must satisfy
```
d ≥ 1+ceil((p−1−t)/2),     |H_empty| ≥ 2^d.
```
Thus a large price gap forces exponentially many genuine pure rim circuits, not merely a large hypothetical rank. If U is empty for a proper protected set the moment argument promises nothing; use the general exact test. If all exterior components even (t=0), this framework sharpens the rank-two obstruction by distinguishing actual pure circuit count even when Q has large rank.

### Minimum-support rigidity

For all chords protected, if |H_empty|=2^d, the family of chord supports is a d-dimensional linear subspace. Here is an elementary equality proof. The moment premise is invariant under linear coordinate changes. Every linear functional that is nonconstant on the family splits it into nonempty halves of equal size by the induction, hence is balanced. The family contains 0. In its linear span V, every nonzero linear functional is therefore balanced. Character orthogonality (or binary Fourier inversion) implies that the indicator of the family is constant on V, and the family equals V. Hence its dimension is d.

The removed-rim-edge sets also form a linear subspace under S→D(S). Consider their union. At any chord endpoint, two different removed incident edges cannot occur in two valid vectors: their sum would have degree two there and omit this compulsory site. At each T site, either both incident rim edges are deleted or neither. At every B site neither is deleted. Therefore the union of removed rim paths consists of vertex-disjoint paths with endpoints at active chord ends and interiors in T; a whole-rim deleted cycle is impossible because B is nonempty. Add the active chord matching. The result is a disjoint union of actual alternating cycles. Every member of the linear family switches a union of these complete cycles. There are at least d cycles, because their disjoint chord supports span a space containing the d-dimensional family. If there are exactly d, all choices of the switches are valid.

In a dyadic-free graph every such alternating cycle with no T site consists of a nonpower number, at least three, of chord edges and the same number of rim edges. There are at most t blocks containing any T site, each requiring at least one chord. Thus the minimum-support equality case implies
```
m ≥ 3d−2t.
```
At t=0 it gives at least d vertex-disjoint physical unit switch blocks. This is a generalization of Mabel's rank-two rigidity to the exact parity-support boundary. It does not infer that equality must hold, or that each block is individually a Hamiltonian switch when there are more than d blocks.

### Refinement of the independent-representative cost

Mabel's chord-rank inequality with independent T uses `sum(h_i−2)≤u+4r`, where u is the number of used retained chords and r=|R|. Keep actual deletion endpoints D_R, and let Gamma count actual consecutive C pairs with one endpoint in T and the other in D_R. In each open missing-rim interval, any two successive omitted T sites have at least one deleted-chord-end site between them and contribute two distinct T-to-D_R adjacencies. If q exterior visits and u chords are used there are q+u missing intervals; consequently the number of omitted T sites is at most q+u+floor(Gamma/2). The number of other omissions is at most 2r. Longestness gives the stronger real-price budget
```
sum(h_i−2) ≤ u + 2r + floor(Gamma/2).
```
For any chosen R, three disjoint independent T selections of the odd-component triples have total Gamma at most 4r. Some selection has Gamma≤floor(4r/3), giving u+2r+floor(2r/3) rather than u+4r. This optimization is valid when R already gives the rank-at-most-one comparison independently of T; for adaptive parity deletion, one must re-evaluate v_R on the chosen T (B changes). We do not silently interchange those quantifiers.

## 3. Linear number of bounded-span physical menus suffices

Take k independent actual menus of cycle lengths on a single fixed exterior, each preserving its true used port pairing, as in Mabel's four-port theorem. Normalize prices by their minima to finite integer sets A_i with 0∈A_i, let w_i=max A_i, and suppose 1≤w_i≤b. Each A_i has two entries differing by one or two. Put L equal to the true fixed exterior cost plus the minima, and V=L+sum w_i. The physical lengths include exactly the sum choices from these installed menus. Assume at least one of these choices gives even length.

**Theorem.** If k≥b (b≥2), every even integer in [L+b²,V−b²] is an actual length. For b=1 the whole interval [L,V] is available. This reduces the sufficient count from the earlier 8b²+1 in [fixed_shore_transfer.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/fixed_shore_transfer.md) to linear in span, with smaller absolute end losses. It only concerns the fixed installed family, not the possible choice of a route.

If at least one menu contains a unit step, choose b−1 seed menus including it. Pick a short-step pair a_i,a_i+d_i with d_i=1 or2 in each seed. Their sums include a whole integer interval from u=sum a_i through u+sum d_i (because one unit step plus the two-step pairs fill the interval). Its width is at least b−1. Absorb each unused menu using even just its two endpoints 0,w_i: the translate overlaps or is adjacent since w_i≤b. The exact end losses are sums of a_i and of w_i−a_i−d_i, both bounded by (b−1)². This recovers the unit-step portion of Mabel's later savings algorithm.

If no menu has a unit step, take b−1 seeds with two-step pairs; reserve one odd-entry menu if present, possible since k≥b. Their sum contains the step-two interval u+2{0,…,b−1}. If L+u is odd, use any odd entry in the reserved menu (must exist under the parity premise; otherwise all menus have even entries and L+u has the same fixed parity as every actual length). This adds at most b and fixes the parity. If no parity correction is needed the reserved menu is unused as usual.

For each remaining menu of even maximum absorb {0,w_i}; for those of odd maximum pair them arbitrarily and absorb the combined jump {0,w_i+w_j}. Every combined positive jump is even and at most 2b, so it overlaps or is adjacent on the grid of the seed interval of width 2b−2. Ignore at most one leftover odd maximum. This retains a full even interval, with absolute lower loss at most (b−1)(b−2)+b, and upper loss at most (b−1)(b−2)+2b, both at most b². The two potential costs b are the reserved parity-fixed menu and the solitary odd maximum. No interval at a hypothetical price is used, and all menu selections still preserve one real circuit.

### Absolute payment in a two-power cycle

In the setting of Mabel's [two-sided power test](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/split_powers.md), suppose an actual compatible cycle has length P+Q with distinct powers b²≤P<Q. Keep its physical port roles, and install at least b visited disjoint menus of span≤b, varying only inside the larger paid side (all other edges held fixed). Let A be the total shortening from the **actual** price choices of this cycle to menu minima; let V be the length at the maxima. Then L=P+Q−A and V≥P+Q. Parity is already supplied by the actual even P+Q. If A≥P+b², the interval in the theorem contains Q: its lower endpoint is ≤Q and upper ≥Q. This gives a genuine physical dyadic. In a surviving dyadic-free case with such a bank, A<P+b². This condition is on the actual starting power payment, rather than unrelated nearby path prices. It does not guarantee that enough visited shores have this shortening capacity, nor that the smaller power exceeds the margin. The exact seed endpoints can be substituted for the conservative b² losses when P is small.

## 4. Independent audit and controls

[Pass324Control.js](Pass324Control.js) and [receipt](Pass324Control.json) check 8,625 even supports and 6,023 real pure cycles across 838 chorded rim fixtures. They verify all 13,572 deletion parity comparisons, including 2,306 protected-deletion cases. Adaptive parity uses fewer deletions than the rank upper bound in 327 controls; these are structural fixtures, not claimed counterexamples or examples of longest cycles. A concrete 15-site rim control shows a new pure cycle appears upon deleting a chord, so simply restricting the original pure family is invalid for unprotected deletions. The moment-support and affine equality statement was independently verified on all 32,768 support sets containing zero in four binary coordinates; the linear-seed interval proof was checked against literal sumsets on 7,513 parity-compatible families, including 3,843 two-step families and 131,826 claimed prices.

[Pass324FourPoleAudit.js](Pass324FourPoleAudit.js) and [receipt](Pass324FourPoleAudit.json) independently reproduce Mabel's small every-feasible pairing checks by enumerating cubic multigraph skeletons of orders two, four and six and all distributions of four subdivision ports, testing connectivity, port-free cuts, no square/octagon, and every fixed linkage. All 90 nonempty menus on physical orders six, eight and ten have a one- or two-step pair, including the minimum-gap countercontrol {2,5,6,7}. I also reviewed Mabel's new same-pairing flip and four-rung arguments and their endpoint bookkeeping. This does not independently replay every earlier tree/cyclic reduction on arbitrary-size shores. All 90 small menus and 11 additional feasible menus from a limited random sample at orders 12 and 14 happen to have a unit step at the **maximum** price. The sample at larger orders admitted no eligible shores; it is not evidence sufficient for a maximum-step theorem. The general statement is still a step somewhere in the menu, and the new arithmetic respects that distinction.

Start heads main 907c82d, Mabel ac9416e, Eastern 55ced8d, Clarence 83e9975. Next target: exploit the exponential pure circuit obstruction or an actual opposite-power payment with a bank whose true shortening margin pays P. This remains a finite upper-side comparison, not an unrestricted order ceiling.

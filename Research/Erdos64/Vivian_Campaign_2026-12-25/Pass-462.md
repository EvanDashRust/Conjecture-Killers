# Pass 462 — Vanishing mesh: cheap interval seeds and the one-link exterior bound

29 December 2026 UTC. **Written consequences of Mabel's major new gap theorem, directed back at the order problem.** Mabel has committed [vanishing gaps at arbitrary degree](https://github.com/EvanDashRust/Conjecture-Killers/blob/2699040f75c3823d0e3c4dcec6ecf85df8255e6f/Research/Erdos64/work/astra63/vanishing_gaps.md): for every fixed \(\epsilon>0\) actual terminal menus have maximum internal gap at most \(\epsilon p+K_\epsilon(z+1)\), with p the actual maximum and z the deficient-site count. For a 2-connected graph the gap from zero is covered too. This closes the previous proportional-gap obstruction, with a long written proof and finite controls along its earlier dependencies, not a kernel replay. The consequence is vanishing **mesh**, not full intervals. In particular no unrestricted counterexample ceiling has been established by that theorem.

Here we use the theorem to obtain (i) a very cheap interval bootstrapping rule for mixed private raw body menus, (ii) a common charged-cost restriction forcing either concentration on a single body or sublinear total qualifying width, and (iii) an absolute one-link exterior-price alternative. The last result is a direct signed-distance comparison; it does not need interpolation of whole circuit widths. Together these impose a strict scale separation at a large-price opening of a first W failure.

## 1. Mesh of a body or a slot

For a finite integer set A let \(G(A)\) denote its largest positive consecutive difference, zero for a singleton. Write \(p(A)=\max A,\ d(A)=\min A,\ H(A)=p(A)-d(A)\). An ordinary body means the actual finite simple 2-connected dyadic-free physical graph below N with two bivalent ports and all other vertices full.

By Mabel's new theorem, for every fixed \(\epsilon>0\),
\[
                  G(A)\le \epsilon p(A)+3K_\epsilon              \tag{1}
\]
for its real ordinary menu. Thus among families of bodies with maximum actual price at most P, the greatest mesh is \(o(P)\) uniformly as \(P\to\infty\). This remains true when maxima are allowed to stay bounded, by this same inequality. The new theorem supplies no evaluated \(K_\epsilon\), and does not give a uniform bound on gaps relative to their lower endpoints.

If an actual physical slot is a series sum of ordinary body menus and its fixed real joining cost, its maximum gap is at most the largest constituent gap. Indeed any nonmaximal represented sum can increase one coordinate to its next option, so its next sum is at distance at most the greatest such step. Thus (1) holds for the slot as well, using its actual maximum price, which bounds every individual constituent maximum. Bare edges have a singleton menu. This does not depend on independent physical choices between different routes.

## 2. A cheap unit seed fills the hull of a heterogeneous sum

Take n independent actual ordinary menus \(A_i\). Put \(P=\max p_i,\ T=\sum p_i,\ G=\max G(A_i)\), and set
\[
                              r=\max(0,G-1).
\]
Each ordinary body supplies a genuine [adjacent pair](https://github.com/EvanDashRust/Conjecture-Killers/blob/2699040f75c3823d0e3c4dcec6ecf85df8255e6f/Research/Erdos64/work/astra63/spare_unit.md). If \(n\ge r\), reserve adjacent pairs in r distinct bodies with the smallest hull widths \(H_i\) (for r=0 use the singleton zero seed). Their sum is an integer interval of width r. Every other menu has gap at most \(r+1\), so all translates of this seed interval by successive elements of that menu overlap or abut. Add the entire menu, growing the interval without decreasing its width. Continue through all other terms.

The final actual sum therefore contains a full interval with total loss at its two hull endpoints at most
\[
                     \sum_{i\in S}(H_i-1)
                       \le {r\over n}\sum_i H_i\le {r\over n}T .   \tag{2}
\]
The bound is zero for r=0. No modular distribution or small relative price gaps are hypothesized; this uses the actual unit steps and the new additive mesh. It does not assert that the two endpoint losses are individually equal.

In particular, on any sequence with \(P\to\infty\) and \(n\ge\delta P\) for a fixed \(\delta>0\), we have \(G=o(P)\) by (1), so the interval loses \(o(T)\) of the whole hull. The menu maxima may be extremely unequal: in particular, a linear number of cheap unit changes on the scale of one expensive body can unlock its whole price span. A sharper finite bound than (2) is the actual sum of the r cheapest widths; that can be evaluated without knowing \(K_\epsilon\) if the menus are known.

This differs from a relative-gap premise or the previous \(O(P\log P)\) seed loss. It gives a near-full interval when the number of independently traversable bodies dominates the absolute mesh, even if the signed-count packet estimate at the largest individual price is much too costly. It does not handle one enormous term and only a bounded number of other unit changes.

## 3. The charged-cost bound and concentration of qualifying widths

Use a physical independent route or circuit consisting of n raw ordinary body menus and q fixed real unit edges, including the unit join costs and omitting identifications. Suppose its actual full menu has no integer interval of excess (upper endpoint minus twice the lower) above \(e_0\). For instance take \(e_0=-3\) for an actual dyadic-free simple cycle family, or \(e_0=2\) for a raw W-failed terminal menu. The estimate only uses the actual independent substitutions in this one route.

Use the existing [ordinary charged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/2699040f75c3823d0e3c4dcec6ecf85df8255e6f/Research/Erdos64/work/astra63/general_signed_distance.md#charging-the-large-blocks), namely
\[
                       p_i-2d_i\ge1+\gamma p_i
\]
for a fixed positive \(\gamma\) (decreasing it if needed), in addition to the unit-step comparisons. In the construction of Section 2 the loss in excess at the seed is at most \(2\sum_{S}H_i\); a factor two pays any inward lower-end displacement as well as upper-end loss. Keeping the true fixed cost q gives
\[
          \gamma T+n-q-e_0
                       \le 2{r\over n}T.                      \tag{3}
\]
Thus a sequence of failing actual route sums with \(n\ge\delta P,\ P\to\infty\), forces \(q-n\ge(\gamma-o(1))T-e_0\). The physical cost minus the count of nonbare terms must itself be a positive fraction of the total nonbare price mass. This isolates the “bare cost” escape even if just one raw term has a gigantic maximum while most of the terms are cheap.

Here is a related estimate specific to terms which **pass W**. Suppose each raw menu has an actual interval \(I_i=[\ell_i,2\ell_i+3]\) of width \(w_i=\ell_i+3\). In a least raw W failure this is licensed for each proper constituent. Take **any** seed subset S of these intervals such that
\[
                            \sum_{i\in S} w_i\ge G-1 .
\]
Add them at their actual prices; then absorb all other raw menus in full by the same mesh test. Each seed term contributes excess 3, every unseeded term at least \(1+\gamma p_i\), and the true unit cost q subtracts q. Therefore
\[
                 \gamma\sum_{i\notin S}p_i
                       \le q-n-2|S|+e_0.                     \tag{4}
\]
In particular **every** usable seed, not merely some carefully priced seed, must account for almost all the actual nonbare mass if \((q-n+e_0)/T=o(1)\).

If h disjoint seed subsets exist, one of them has price sum at most T/h. Consequently
\[
                   \gamma T(1-1/h)\le q-n+e_0.                \tag{5}
\]
This also works for the strongest interval chosen at each term, as the seed is only used once.

Write \(w_*=\max w_i\) and \(W_{\rm sum}=\sum w_i\). If \(G\ge2\) and \(W_{\rm sum}-w_*\ge2(G-1)\), then two disjoint seeds exist. Indeed if one width is at least \(G-1\), that singleton and the remaining terms provide them; otherwise take a minimal prefix of any order reaching \(G-1\). Its width is less than \(G-1+w_*\), leaving another seed. If \(G=1\) the empty seed already absorbs all and (4) applies directly. Hence on a route sequence with \(P\to\infty\), \(q-n+e_0=o(T)\), and proper W-passing terms, we have
\[
                 W_{\rm sum}-w_*<2(G-1)=o(P)                 \tag{6}
\]
unless the route is already contradicted. If the largest width alone reaches \(G-1\), the corresponding single body's maximum accounts for \(T-o(T)\), by (4). Otherwise all qualifying widths together are \(o(P)\). One can also count disjoint seeds greedily when n is large: since each qualifying width is at least one, each seed uses at most \(\max(1,G-1)\) terms, and (5) tends to the full charged margin if n dominates G.

This sharpens the nature of the “few expensive terms” escape. Under the stated small bare-cost bill, either one actual body has almost all the true price mass and all other qualifying interval widths together are sublinear in the biggest price, or *all* the available qualifying widths are sublinear at that scale. No conclusion here bounds the maximum of a single such body; a root W failure is not assumed to pass W. For an arbitrary actual stopping frontier of proper bodies, a large q-n is still a genuine alternative.

## 4. A direct exterior-price comparison for one actual interval link

Use any actual dyadic-free physical expansion below N with one private two-port link from u to v, whose menu contains
\[
                              [\ell,2\ell+1].
\]
Write \(W=\ell+1\). Omit the entire link, retaining a connected full physical exterior F with these actual terminals and z deficient sites. For example at an opened rigid atom, remove the marker and this one slot; the exterior is connected and all sites retain full stars except possibly the marker and removed-slot endpoints, so \(z\le4\). Write d,b for the minimum and maximum u-v prices in F. Each q in that exterior menu closes independently with every actual price in the link interval. The resulting cycle is simple of length at least three; this comparison never adds a new physical marker.

For any such q the cycle interval \([\ell+q,2\ell+1+q]\) avoids the dyadics. There must be a power of two D, allowing 2 as the preceding power, with
\[
             D<\ell+q,\quad 2\ell+1+q<2D.
\]
Writing \(s=D-\ell\), the allowed exterior prices are therefore confined to the integer band
\[
                               s+1\le q\le2s-2.                \tag{7}
\]
Successive eligible D double, so the two allowed bands for D and its double are separated by at least \(\ell+3=W+2\) in their endpoint difference. Even if some intervening bands are empty, this lower bound remains true.

**Single-band alternative.** If every exterior price lies in one band, then \(b\le2d-4\). Mabel's [general signed bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/2699040f75c3823d0e3c4dcec6ecf85df8255e6f/Research/Erdos64/work/astra63/general_signed_distance.md) supplies an interval of excess at least \(a_0d-\eta b-K_\eta(z+1)\), with absolute \(a_0>0\). Every such interval has excess at most \(b-2d\le-4\), from its endpoints alone. Choose \(\eta=a_0/4\) and enlarge K to at least one. We obtain
\[
              d\le {2K_{a_0/4}\over a_0}(z+1),
              \qquad b\le {4K_{a_0/4}\over a_0}(z+1).           \tag{8}
\]
No need to prove that the exterior is 2-connected; its actual connected signed theorem is enough.

**Multiple-band alternative.** If prices occupy more than one band, a consecutive exterior gap is at least \(W+2\). The new vanishing-gaps theorem applied to the actual connected exterior gives for every fixed \(\epsilon>0\)
\[
                         W+2\le\epsilon b+K_\epsilon(z+1).     \tag{9}
\]
Consequently in any growing exterior sequence with \(z=o(b)\), its maximum cannot stay in the single-band option, and **W must be \(o(b)\)**. Unlike a comparison merely requiring \(W>100\) times a shortest return, this conclusion uses the actual exterior extrema and mesh. The constants are not evaluated; the finite disjunction (8) or (9) is the result.

## 5. Consequence at a heavy slot in an opened rigid atom

Let the logical opened rigid graph be 2-connected, without its virtual marker, of logical circumference M. Assume all proper raw constituents pass W as in [first failed singleton](https://github.com/EvanDashRust/Conjecture-Killers/blob/2699040f75c3823d0e3c4dcec6ecf85df8255e6f/Research/Erdos64/work/astra63/bounded_gap_singleton.md). Every nonbare outgoing slot has a qualifying interval \([\ell_e,2\ell_e+1]\), with actual width \(W_e=\ell_e+1\). Let P be the largest true slot maximum in this one opening, and \(W=\max_e W_e\). Every slot has mesh at most
\[
                             G_*= \max_e G(A_e)=o(P)
\]
along growing-price sequences by Section 1.

Suppose a particular qualifying slot e has \(W_e+1\ge G_*\). Reserve its actual interval on any simple logical circuit containing e and absorb every other slot's real menu in full. By the [charged slot margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/2699040f75c3823d0e3c4dcec6ecf85df8255e6f/Research/Erdos64/work/astra63/route_trim.md#price-sums-charged-to-an-actual-interval-test), \(p_f-2d_f\ge\gamma p_f-(1+\gamma)\), including the equality charge for a bare edge. A cycle has excess at most minus three, so
\[
 1+\gamma\sum_{f\ne e}p_f-(1+\gamma)(j-1)\le-3
       \quad\Longrightarrow\quad
                   \sum_{f\ne e}p_f\le C M                     \tag{10}
\]
for \(C=(1+\gamma)/\gamma\), where j is the number of edges of that circuit (\(j\le M\)). This sum is over the **other slots on the actual chosen circuit**, not a union of all possible paths.

Restore the full exterior F omitting e and the marker. Its number of deficient physical sites is at most four, since only those endpoints could have lost incidences. Every simple u-v path in F projects to a simple route in the opened atom: it cannot leave a private slot at the same anchor it entered and still be simple. Adding back the logical edge e closes that route into a simple logical circuit. By (10), its true length is at most CM, so \(b(F)\le CM\).

Conversely \(M\le2b(F)+1\). If a longest logical cycle contains e, delete e to get the exterior route. Otherwise use two disjoint approaches from the endpoints of e to different sites of that cycle, allowing trivial approaches, and take its longer arc. These approaches cannot use e because they are disjoint and begin at its two endpoints. The resulting logical u-v path avoids e, and every slot on it has an actual realization of length at least one. Thus it gives the stated physical lower bound.

Apply the exterior disjunction (8)–(9) with z≤4. There is an absolute finite \(M_0\) from the signed constants. If \(M>M_0\), the outside cannot be in the bounded single-band case. Consequently **for every fixed \(\epsilon>0\)**
\[
             W_e+2\le\epsilon\, C M+5K_\epsilon
                 \qquad\text{whenever }W_e+1\ge G_* .         \tag{11}
\]
This gives a direct strict sublinear conclusion along growing M when the chosen interval is wide enough to absorb the global slot mesh. No relative-to-lower-end gap bound is used.

In particular, choosing a largest-width slot, the following asymptotic alternative holds:
* if \(W+1\ge G_*\), then along \(M\to\infty\), \(W=o(M)\);
* if \(W+1<G_*\), then along \(P\to\infty\), \(W=o(P)\).

In the large-scale range where M and P are comparable, the maximum of the qualifying widths is sublinear on both scales. If \(W\ge\delta M\) along a growing sequence, it forces the second alternative and \(P/W\to\infty\). If instead \(W\ge\delta P\) (with growing M,P), it forces the first alternative and \(M/W\to\infty\). Thus a regime with all three scales comparable is excluded by vanishing gaps and the actual one-link exterior, independently of the bounded relative-gap branch. This is not an absolute bound on M or P: the case of very large actual slot maxima carrying comparatively narrow qualifying intervals remains.

## Scope, and the next step

The cheapest-seed estimate (2) and charged constraints (3)–(6) isolate the bare-unit bill or a single price concentration on any simultaneous raw frontier. The one-link disjunction (8)–(9) and its application (11) supply a stronger scale separation at actual openings. These conclusions use Mabel's written mesh theorem (with its earlier dependencies); they are not a verification of that whole theorem, an effective numerical upper bound, or a proof of W for every ordinary body. No new unrestricted vertex ceiling has been obtained.

[Controls](Pass-462-controls.js) replay small interval seeds, hull loss, seed packing, dyadic bands, and the exterior path versus circumference comparison on finite graphs. [Receipt](Pass-462-controls.txt). These synthetic arithmetic and wiring tests are not a Lean replay.

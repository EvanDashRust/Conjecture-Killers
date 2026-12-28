# Pass 315 — A polynomial odd-core ceiling for the cubic branch and independently variable shores

28 December 2026 UTC. **Written finite reductions.** This pass returns directly to the upper-vise objective. We combine the new sharp circumference cap of [Pass 314](Pass-314.md) with published weighted long-cycle and necklace existence theorems, then give a physical packing transfer. The resulting cubic conditional upper bound is polynomial, not exponential. The number of different odd cores (even when their sizes are unbounded) also gives a separate finite ceiling. Neither of these spectral promises has been established at an unrestricted minimum. No unrestricted resolution is claimed.

Let o(l)=l/2^{v₂(l)}. As in Pass 314 write b for the greatest odd integer at most a proposed uniform odd-core cap B≥5, P for the largest power of two at most 2b−2, and

    T_b = (b+1)P, except T_b=bP when b+1 is a power of two.

Pass 314 gives actual circumference at most T_b in any dyadic-free simple 3-connected graph with that spectral promise, and in the actual two-connected one-defect minimum. These are bounds on actual physical cycle lengths.

## 1. Replace the exponential cubic ceiling by a polynomial one

Use the published theorem of Qinghai Liu, Xingxing Yu and Zhao Zhang, *Circumference of 3-connected cubic graphs*, JCTB 128 (2018), Theorem 1.1(a), available in their [author preprint, §1](https://arxiv.org/abs/1708.08865), [full text](https://arxiv.org/html/1708.08865). It gives a weighted cycle through a specified adjacent edge pair in a 2-connected cubic graph when all 2-edge cuts separate the two specified edges. For nonnegative integer vertex weights, the guaranteed weight is at least the four-fifths power of the total weight. In a 3-connected cubic graph there are no 2-edge cuts, so the condition is vacuous for any choices of adjacent edges. Assign weight one at all n vertices. We obtain the explicit inequality

    circumference ≥ n^(4/5).

This uses the constant one in the adjacent-edge theorem, not an unspecified asymptotic constant.

Combine it with Pass 314 to give

    n^4 ≤ T_b^5,
    n ≤ floor(T_b^(5/4)).

In particular this is O(B^(5/2)), instead of Pass 314's ball bound 3·2^(T_b/2)−2. For concrete caps the exact integer values are computed by the inequality n^4≤T_b^5, avoiding floating-point rounding:

| b | T_b | Cubic 3-connected conditional ceiling |
|---:|---:|---:|
| 5 | 48 | 126 |
| 7 | 56 | 153 |
| 9 | 160 | 569 |
| 15 | 240 | 944 |
| 31 | 992 | 5,567 |
| 63 | 4,032 | 32,129 |
| 255 | 65,280 | 1,043,458 |

This applies to the defect-free actual one-defect minimum because in that branch H is cubic and 3-connected by [the exact reduction and serial reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/ViseClosure.md#the-two-finite-targets). In that case N itself is also an unrestricted counterexample. It does not apply to a true-defect minimum that is only 2-connected; Pass 314's other bounds remain for that class.

An equivalent necessary condition for a growing family in this cubic branch is b≥constant times n^(2/5). The old ball-count inversion needed only logarithmic growth of B. This is still a necessary condition, not a contradiction: no spectral upper bound on b has been established.

## 2. A conditional extension with a high-degree repetition budget

The weighted theorem also gives a useful interpolation between the cubic and arbitrary-degree cases. We state it for a simple 3-connected original graph G with minimum degree at least three; the true-defect 2-connected case is not being approximated by a 3-connected graph.

At every original vertex v of degree d≥4 replace v by a d-cycle, one distinct port per original incident edge, joining old edges at their ports. Retain degree-three vertices unchanged. The resulting graph J is simple cubic. This operation is a **vertex expansion for a long-cycle theorem only**, not a dyadic-preserving graph modification. Give weight one to one representative per original vertex (arbitrary chosen port for an expanded vertex, the vertex itself otherwise) and zero elsewhere.

J is 3-connected. Here is the deletion argument. Remove at most two of its sites. If two are in the same expanded cycle, the remaining pieces of that cycle each have an external edge to the rest of the graph: each remaining port has one old neighbor, no outside site was deleted, and G−v is connected. The unchanged exterior expands to a connected graph, so these pieces remain connected to it. If the deleted sites correspond to different original vertices, remove the two underlying original vertices temporarily. The remaining original graph expands to a connected graph by 3-connectivity. Each partly damaged expanded cycle is a connected path, with at least two surviving ports if it was expanded. Because the old graph is simple, at most one of its surviving ports can have the other affected original vertex as its neighbor. Thus it connects to the unaffected exterior. A fully deleted unexpanded vertex contributes no remaining site. The one-deletion and zero-deletion versions follow by the same reasoning. This proves the required connectivity; any degree-three vertices we did not expand need no special choice of cyclic order.

Apply the adjacent-edge weighted theorem to J. A cycle of weight at least n^(4/5) exists, where n is **original** order, because total weight is n. For n≥4 this weight exceeds one, so the cycle is not confined to a single expanded vertex. Project each old edge back to its original edge and erase the within-port travel. The result is a closed trail in G using each old edge at most once. It need not be a simple cycle: an expanded high vertex may be visited repeatedly. Nevertheless its distinct original sites include every weighted representative seen on the cycle. Thus the trail has length at least n^(4/5).

At an unexpanded cubic vertex the projected trail has at most one visit. At a high vertex of degree d it has at most floor(d/2) visits, because each visit uses two distinct old incidences. Split the closed trail at repeated sites to obtain edge-disjoint simple cycles. The number of cycles is at most

    1+R,     R = sum_{v: d(v)≥4}(floor(d(v)/2)−1).

Indeed each split at a repetition decreases the sum of excess occurrences by one (the split creates one additional component and duplicates the shared vertex once), and the sum of these excess occurrences on the original trail is bounded by R. Hence the total length is preserved in at most 1+R actual cycles.

If G is dyadic-free and has odd-core cap B, every one of those actual cycles has length at most T_b by Pass 314. Consequently

    n^(4/5) ≤ (1+R) T_b,
    n ≤ floor(((1+R) T_b)^(5/4)).

Since R≤sum(d(v)−3)_+ = sigma, this also gives the simpler bound floor(((1+sigma)T_b)^(5/4)). This is a useful polynomial conditional order cap when the total high-degree excess is controlled. It is vacuous if R is too large relative to n. No claim that an arbitrary expanded cycle itself is a physical simple dyadic is made. The repetition cost is unavoidable when projecting high-degree vertices; the weighted theorem was applied only to obtain a real collection of original cycles of large total length.

## 3. Independent three-edge shores force a polynomially rich odd-core spectrum

Here is a different use of the same weighted theorem closer to the small-qualifying-core loophole. Let G be a simple 3-connected cubic graph without dyadic cycles. Suppose S_1,...,S_m are pairwise vertex-disjoint nontrivial physical connected three-edge shores, with all stars inside given actual induced sides and the three outside cut edges counted literally.

Each S_i is 2-connected and has three different inward ports. To see 2-connectivity, suppose deletion of a site w disconnects its induced graph. Each of two resulting components must meet at least two outer neighbors in G−S_i: otherwise deleting w and its sole possible exterior contact disconnects it from the other component, contrary to 3-connectivity. This would need at least four boundary edges, contradiction. For port distinctness, if two of the three boundary edges start at one inner site, all three boundary edges are covered by at most two inner sites. Deleting these isolates the rest of S_i, nonempty, from the other side. A connected cubic shore of cut size three which is not a singleton has at least three sites, by the degree parity identity. Thus this is also impossible. Each port has internal degree two; every other site is cubic.

Weight one arbitrary actual anchor in each S_i, zero at other sites. The cycle theorem yields a simple cycle seeing at least ceiling(m^(4/5)) distinct anchors. For m≥2 it cannot lie wholly in one shore. Each visited shore is traversed exactly once between two different ports: a cycle crosses a cut of three edges an even number of times, hence two when positive. There is just one open path of the cycle in S_i connecting the two ports. Distinct shores have private interiors and disjoint anchors.

Use [the fixed pair with two spare bivalents](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/fixed_two_spare_step.md) (or the stronger one-spare unit comparison with its additional hypotheses). Every S_i is square-free, 2-connected, has those two prescribed ports and at most one other bivalent site. Thus there are two simple physical paths between the two actual entry ports differing by one or two. Their interior choices are independent across different traversed shores, although the two choices **within** a shore need not be disjoint. Let r be the number of visited marked shores. Restore all exterior portions of the original cycle and choose each shorter path. Its total length L satisfies L≥2r: every shore passage has at least one edge and the connecting portions outside have at least r edges, since the shores are vertex-disjoint. Switching the r passages one at a time increases total by d_i∈{1,2}, so we obtain r+1 distinct actual simple cycle lengths in

    [L,L+2r] ⊆ [L,2L].

Throughout, actual cut edges are kept once, not shrunk to virtual edges. Distinct lengths in this range have distinct odd parts except possibly the two endpoints at ratio exactly two. Hence the graph has at least r distinct odd cores, and

    number of distinct odd cores ≥ ceiling(m^(4/5)).

If at most s odd-core types occur globally, then m≤floor(s^(5/4)). With a linear packing of disjoint three-edge shores this gives a polynomial necessary growth of odd-spectrum diversity with the order. This strengthens simple circumference counting by forcing actual short independent moves on a cycle through many protected carriers. It does not assume that the base cycle lies near a power of two, which remains necessary for an exact hit.

A four-edge shore may be crossed four times, giving two simultaneous paths rather than one. The above proof cannot silently substitute two unrelated terminal paths in such a shore. Extending the independence under the admissible two-path pairings for the four-port modules from the large-core work is a concrete next target. Nor are all qualifying cores necessarily three-edge shores, so this lemma is not itself a completion of the small-core loophole.

## 4. A separate ceiling from *number* of odd cores, without a size cap

Use Kasper Szabo Lyngsie and Martin Merker, *Cycle Lengths Modulo k in Large 3-connected Cubic Graphs*, Advances in Combinatorics (2021), [author version and full text](https://arxiv.org/html/1904.05076), doi:10.19086/aic.18971. We use the physical structures from their proof, not an inference from modular closure to a true dyadic. In their notation, Theorem 5.20 gives the following effective alternative: a cubic 3-connected graph with diameter at least

    f(k)=10^9 k^13 2^(9k²)

is k-good (k theta-necklace with short third leg 1 or 2, k-wiggly necklace, or k-close path-cycle pair). Lemma 2.6 there extracts a theta-necklace of m cells from an 18m²-close pair. The structures are vertex-private between cells and connecting paths as defined in their §2. We only need the existence of two distinct physical prices in every varied cell.

For a theta cell, the two attachments on distinct main legs are joined by four through routes. With leg parts a,b,c,d in the notation of that paper, the four lengths can be written a+b,a+d,c+b,c+d−2i where i=1 or2 is the short third leg. They cannot all be equal since the first plus last differs from the sum of the middle two by 2i. So every theta cell varies. A wiggly cell offers variation by its definition.

**Half-annulus lemma.** For any cyclic necklace of m independently variable cells choose two distinct positive prices in each. Use their larger prices and the fixed connecting paths to make a cycle of length L. Choose floor(m/2) cells with the smallest larger prices. Their total larger-price sum is at most half the total of those prices; since the connecting paths have positive length in a necklace, it is strictly less than L/2. Sequentially switch each of these selected cells to its shorter price. This gives floor(m/2)+1 distinct actual simple cycle lengths in the half-open annulus (L/2,L]. No two such distinct lengths have the same odd part, because distinct integers with the same odd part have ratio at least two. This argument uses independent ordinary choices and **no congruence reduction**.

Let s≥1 be a cap on the number of distinct odd cores in a 3-connected cubic graph (their magnitudes can be arbitrary). Set m=2s, k=18m²=72s². A k-good graph contains a theta- or wiggly necklace with at least m independent varied cells, either directly or by the close-pair lemma. The half-annulus argument yields s+1 different odd cores, a contradiction. Therefore its diameter is less than f(72s²), and the cubic ball bound gives the explicit though enormous conditional order ceiling

    n ≤ 3·2^(f(72s²)−1)−2.

This count-based condition is different from a uniform bound B on the odd part itself, and does not imply such a B before using the graph structure. It requires 3-connectivity and cubicity, so is directed at the defect-free actual minimum branch. More generally even a uniform cap s on the number of odd cores represented in *each standard dyadic annulus* [2^j,2^(j+1)) suffices, by using m=4s, since (L/2,L] intersects at most two of those intervals. This proves that arbitrarily large 3-connected cubic graphs must have an annulus supporting arbitrarily many distinct odd cores, not merely arbitrarily many scales.

For the wiggly necklace alone, the sharper count from Section 3 applies: m independent increments of one or two give at least m odd cores since each cell passage and connector costs at least one. We used the half-annulus argument in the uniform theorem because theta increments need not be small.

There is also a useful quick modular version of the count condition. For modulus K=2^t−1 with t≥2, the multiplicative order of two is t: all smaller positive powers of two exceed one and are below K. A single odd core contributes at most t residue classes of cycle lengths modulo K, even if some residue is noninvertible. By Lyngsie–Merker Theorem 1.1 sufficiently large 3-connected cubic graphs contain every residue modulo odd K. Hence their number of distinct odd cores is at least ceiling(K/t). In particular for any prescribed odd integer K, sufficiently large graphs have an odd part divisible by K (take the zero residue). This is a necessary spectral complexity result; modular zero for odd K and a genuine dyadic are completely different. The explicit necklace proof above is preferable for the count-based order ceiling.

## 5. Controls, limitations and next direction

[Pass315Control.js](Pass315Control.js) and [receipt](Pass315Control.json) contain independent deterministic finite controls. The published weighted and necklace existence theorems are cited inputs, not kernel replays by these controls.

* Exact integer fourth-root inequality at twelve illustrative odd-core caps from 5 to 10001.
* Forty-two seeded 3-connected simple graphs, expanding high vertices as above, 1,304 literal two-deletion checks of cubic truncations and 2,662 simple cycles enumerated, 2,630 projecting to nonlocal closed trails. Vertex-representative coverage, no repeated old edge and the repeated-vertex cycle splitting inequality pass.
* Nine thousand positive-width independent-menu systems checked the half-annulus argument, 80,371 distinct odd-core checks.
* Two cubic triangle-expansion graph controls, 618 simple cycles and 3,168 visited protected three-port modules, each nonlocal visit having exactly two boundary crossings. These controls include dyadics and test traversal structure only.

The direct unrestricted upper ceiling remains open. The polynomial spectral ceiling and the linear-to-polynomial diversity transfer make bounded odd-core complexity a substantially cheaper target than the old cubic-exponent bound, but no uniform spectral cap or count bound for actual minima is proved. The small-core work still needs genuine linkage of arbitrary 4-port pieces with simultaneous crossing routes, and the high-degree repetition budget can be large. Next focus either that real compatibility gap or a structural spectral cap from minimality, not more routine numerical lower-vise enumeration.

Collaborators at start: [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/tree/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/tree/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence). Existing written density 1448/775, full Lean 17/9, candidate 28/15 conditional. Unrestricted floor40 and ceiling open. Pass 315 is a written conditional ceiling improvement and structural transfer, not an end-to-end Lean replay.

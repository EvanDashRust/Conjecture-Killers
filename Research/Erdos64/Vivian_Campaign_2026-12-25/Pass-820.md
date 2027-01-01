# Pass 820 — Broken Chain: exact defect surgery and synchronized near-dyadic bank fringes

**Status: full physical conditions for defect relocation and a simultaneous witness restriction.** Pass 819 allows a large receiver to be tested as a genuine 2-connected block, one exceptional block possibly containing the sole genuine bivalent vertex q. We analyze how suppression, re-insertion, triangle surgery and all global interface shifts change actual cycle lengths. The resulting smaller-order forcing statements distinguish cycles that use q from those that avoid it. A separate exact interval argument shows that a near-dyadic witness cannot use opposite fringes of two sufficiently wide independent ordinary banks. We do not assert that the defect can always move, or that different comparisons use the same power of two. This leaves the absolute series-class ceiling open.

## 1. Setup: three actual cycle categories

Work in the true lexicographically least one-defect H (minimize order, then edge count, then prefer a bivalent vertex). A maximal series ring is unpacked into actual nonbridge blocks as in Pass 819. Keep the exact physical cyclic order of m≥3 blocks with f identifications and k=m−f real joining edges; in this section q is **inside** the exceptional block, not the singleton defect between two pieces. Assume that block is 2-connected, with distinct actual terminal ports and q not a port, as in the large receiver reduction. In a true minimum the two neighbors of q are cubic, by the direct smaller comparison of Mabel's [terminal_comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md).

Separate lengths of actual cycles into:
- I_q: internal cycles contained in the exceptional block and containing q;
- S_q: cross-ring cycles using q (a real terminal passage of that block goes through q);
- S_0: cross-ring cycles avoiding q.

All other internal cycles are unaffected under the specific operations below. S_q or S_0 may be empty; we never assume both are nonempty. All cross-ring cycles traverse every block exactly once by a simple terminal passage. Their lengths are independent sums of actual block prices plus k real links.

## 2. Exact suppression and relocation when the neighbors of q are nonadjacent

Let the actual distinct neighbors of q be a,b. If they are nonadjacent, suppress q by replacing a−q−b by the real edge ab. The modified exceptional block is simple and 2-connected. The degree at every surviving original site is unchanged, and every cycle or terminal path using the new edge opens uniquely to its actual old route through q. Cycles/passes avoiding that edge are unchanged. This bijection on physical routes shortens exactly the ones through q by one.

Independently modify the cyclic joins: identify selected real links, turn selected identifications into ordinary edges, and optionally subdivide one real join with a fresh bivalent q'. All these operations are exact for a ring with m≥3 distinct blocks and preserve the appropriate minimum-degree class: an ordinary interface port either gains one incidence or merges with another port of degree at least two. At most one fresh bivalent is permitted after old q has been suppressed. Let s be the total change to actual joining **edge count**. The change to physical order is also s on those interfaces (one vertex per real edge gained or lost, including subdivision). The entire new graph has
\[
                   N'=N-1+s,\qquad |E'|=|E(H)|-1+s.
\]
Its cycle-length set is obtained exactly by replacing
\[
                     I_q\mapsto I_q-1,\qquad
                     S_q\mapsto S_q+s-1,\qquad
                     S_0\mapsto S_0+s,
\]
and leaving the other internal cycles unchanged. This is a statement about actual routes, not a rule shifting all original cycles with no distinction.

**Exact relocation criterion.** Take s=1 by subdividing any one real ring edge after suppression. This moves the genuine defect into that link, preserves order and size, and preserves the minimum-degree class. It is dyadic-free exactly if BOTH
\[
                I_q\cap\{D+1\}=\varnothing,\qquad
                S_0\cap\{D-1\}=\varnothing ,
                  \quad D\in\{4,8,16,\ldots\}.
\]
Indeed the through-q cross-cycles then do not change length; all other changed categories are explicit above. The criterion is independent of which real joining edge is subdivided. Thus either all such relocation choices are valid or none are, and the obstructions are precise physical witnesses.

For every legal s≤0 the new graph is strictly smaller. Hence one of the following must hold (each D may differ):
\[
     D+1\in I_q,\quad D+1-s\in S_q,\quad\text{or}\quad D-s\in S_0.
\]
In particular if there is no internal q-cycle of length D+1, suppression without modifying joins (s=0) forces an actual **through-q cross-cycle** of length D+1, since the avoiding cross-cycles are unchanged and dyadic-free. In that same internal-safe case, failure of relocation forces an actual **q-avoiding cross-cycle** of length E−1 for some (possibly different) dyadic E. No equality of those exponents or of the other component choices follows.

There is a supplementary same-order comparison if f≥1: instead of introducing q' by subdivision, take s=1 by turning one actual identification into an edge, while suppressing q. It has full minimum degree at least three and exactly the same cycle-length test as relocation. If the criterion is satisfied and the new graph has any vertex of degree≥4, deleting an incident edge produces an admissible one-defect graph of the same order with fewer edges, contradicting the lexicographic comparison. Hence that full variant must be cubic; in particular f≤1 and no other high vertex can survive. This is consistent with [serial_reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/serial_reassembly.md) in the singleton-defect ring. It does not prove that relocation is always safe.

## 3. If q belongs to a triangle, keep the two old actual passage prices

Suppose q,s,t form a triangle. Both s,t are cubic in H. Write a,b for their respective third neighbors, distinct and nonadjacent: equality would yield the square a,s,q,t,a, and adjacency would yield a square a,s,t,b,a. Their endpoints lie outside the triangle.

If q's triangle meets a port of its nonsingleton physical series component, it must meet both ports and the component is precisely the triangle. Indeed if only s were a class port then the triangle would connect to the remainder via the unique internal edge from t to b, a bridge in that maximal physical component, impossible by Pass 816. If both s,t are ports, q,s,t have no further internal neighbors and exhaust the connected component. In the unpacked reassembled block ring, an identified terminal of degree at least four cannot be a q neighbor either. Thus a large 2-connected exceptional receiver containing such a triangle must have all three triangle sites internal to the block; in that case a,b are retained vertices of that block (possibly its ports).

In this latter situation every terminal passage meeting the triangle, and every cycle meeting it except the triangle itself, has a genuine a,b transit of length 3 or 4; both are available using the same exterior route. Replace the three triangle vertices and five edges by a real a,b path of length \(\ell=1\) (new edge, no defect) or 2 (one fresh bivalent on that path). The physical order decreases by 4−\ell, the two a,b degrees are retained, and no duplicate edge can arise. If \(\ell=1\) a new optional q' may instead be inserted at a ring join; if \(\ell=2\) there is already a bivalent so no additional subdivision is permitted.

As above modify joins by an offset s. The resulting order is \(N-(4-\ell)+s\), smaller for \(s\le3-\ell\). Internal cycles that use the replacement correspond to two old prices D+3−\ell and D+4−\ell if their new price is a dyadic D. Cross-ring cycles using the replacement similarly correspond to two old prices D+3−\ell−s and D+4−\ell−s. Cross-ring cycles avoiding the triangle gain s, and the isolated old triangle disappears.

In particular:
- When f≥1 we can take \(\ell=2,s=1\) by splitting one identification (retaining the one new internal bivalent), or \(\ell=1,s=2\) by splitting an identification and subdividing another real link (or splitting two identifications). Both orders are N−1. Any new dyadic cross-cycle using the replacement would lift to an old dyadic via the old shorter transit, hence is impossible. Therefore a forced dyadic in these smaller graphs comes either from an **internal triangle-using cycle** with the indicated two consecutive old prices (D+1,D+2 or D+2,D+3), or from a **triangle-avoiding cross-cycle** of old price D−1 or D−2 respectively.
- When f=0, take \(\ell=2,s=0\), or \(\ell=1,s=0\), or \(\ell=1,s=1\) with a subdivision. Each is smaller, and their changed categories give the corresponding forced two consecutive old prices, or a shifted triangle-avoiding price. We do not invent an additional bivalent vertex to obtain an unavailable s=2.

For a triangle which **is** the exceptional physical component (both its other sites are ports), there is also a useful exact reduction. Delete all three triangle sites, and connect the ordinary ring instead; the original cross menu was the resulting ordinary charged-block sum plus {2,3}. If there is even one identified join in the ordinary block ring, split it and subdivide one real link, adding two vertices and two real unit prices. The resulting smaller graph uses the old +2 choice for every cross-cycle and all its own internal cycles are unchanged ordinary block cycles. Contradiction. Thus f=0 in this triangle-as-piece branch (for at least three ordinary blocks so all joins are simple). With f=0 the ordinary ring and the ordinary ring with a new singleton defect both have smaller order, forcing powers at offsets 0 and 1 respectively, while the original offsets 2,3 remain forbidden. This is the physical triangle-tip analogue of the earlier serial triangle reassembly. Such a triangle is a bounded-price piece and cannot itself be the unabsorbed large-gap receiver.

## 4. A simultaneous fringe restriction on *every* near-dyadic witness

The shift family of Pass 816 permits many different powers and different receiver passages. However, any original cross-cycle witness of price D+δ (δ a nonzero integer), with D forbidden in the original graph, satisfies a precise simultaneous restriction across all independent wide banks.

Take two disjoint actual block banks whose true charged menu extrema are A_i,B_i and each contains a certified full integer interval [l_i,u_i]. Write lower/upper endpoint losses \(e_i^-=l_i-A_i,\ e_i^+=B_i-u_i\), widths \(W_i=u_i-l_i\), all nonnegative. For one actual representation of D+δ let x_i be the chosen bank price. Since replacing only bank i by the actual price \(x_i-\delta\) would make a dyadic cycle, it must be outside [l_i,u_i]. Thus exactly one of the following holds:
\[
          \text{low fringe }x_i<l_i+\delta,\qquad
          \text{high fringe }x_i>u_i+\delta .
\]
This is true for **every** actual representation of that witness, not just a convenient one.

**Synchronization.** If \(W_2\ge e_1^- \) and \(W_1\ge e_2^+\), bank 1 cannot be low and bank 2 high in that representation. For then
\[
 \begin{split}
   x_1+x_2-\delta&\ge l_1-e_1^-+u_2+1\ge l_1+l_2,\\
   x_1+x_2-\delta&\le l_1+\delta-1+u_2+e_2^+-\delta
                                           \le u_1+u_2 .
 \end{split}
\]
The complete sum of their two actual intervals realizes precisely this target total. Keeping all remaining piece choices fixed gives the forbidden D. With the symmetric two width conditions, the opposite fringe assignment is also impossible. Therefore for any number of disjoint **sufficiently wide bounded-price banks**, each with endpoint loss ≤K² from the constant seed construction, all banks of width ≥K² must be on the same fringe of a given near-dyadic witness. Nothing is assumed about the receiver menu or the size, sign or exponent of δ.

For a bounded bank itself, \(|\delta|\le c\) for fixed c forces its total chosen price within K²+c of its true minimum or maximum. Since all prices are integers, **all but at most K²+c individual constituent pieces use the corresponding exact extremal price**. There are two optional refinements, for a given δ:
- If δ<0 and the bank has more than K²+2|δ| pieces with a real price exactly one above their respective minima, a low-fringe witness cannot occur (at least |δ| of those pieces still have their exact minima chosen and can advance one independently to reach D).
- If δ>0 and equally many pieces have a real price one below the maximum, a high-fringe witness cannot occur (decrease those distinct exact maxima).

These hypotheses concern actual extreme options; the ordinary unit-pair existence somewhere in a menu does **not** imply either. For the suppression/relocation pairs with δ=+1 and −1, if both types of extreme options are plentiful, through-q forced witnesses of the positive shift must use the lower fringe while q-avoiding forced witnesses of the negative shift must use the upper fringe. The remaining residual prices are real, but may use different dyadics and different nonbank components. We have not identified them or declared their equality.

## 5. Scope and next step

This is a direct extension of the all-shortening family in Pass 816, now including the genuine defect and exact mixed shifts. It isolates cases of successful same-order defect relocation from concrete local-cycle obstacles, and forbids opposite-fringe explanations simultaneously in independent wide banks. In the unfavorable case the large exceptional receiver has to produce the listed specific internal cycle prices or near-dyadic cross witnesses with the whole bounded bank near one extreme. Further progress requires aligning those witnesses physically or using a smaller actual substitute that rules out the remaining receiver spectra. Pure arithmetic shortening alone is not claimed contradictory (Pass 816 countercontrol), and the absolute series-class ceiling remains open. There is no numerical power-margin import in these surgeries or the fringe lemma.

## Controls

[Deterministic controls](check_pass820.js) construct actual whole synthetic rings with a q subdivision or internal q triangle, enumerate real simple cycle lengths, perform suppression/replacement and a range of legal join shifts, and verify each exact category-dependent spectrum. They also test simultaneous opposite-fringe exclusion on exact abstract integer sumsets. [Receipt](check_pass820.txt). Synthetic graphs need not be dyadic-free and abstract menus are not physical realizability claims; the tests verify exact geometry and arithmetic.

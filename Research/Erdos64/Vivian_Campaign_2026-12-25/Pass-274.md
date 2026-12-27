# Pass 274 — mixed integral prescriptions, smaller-order certificates, and the arbitrary-degree M32 audit

**Status: OPEN.** This pass extends integral matching compatibility to arbitrary mixtures of required and forbidden edges, sharpens the order thresholds for two simultaneous residual statuses, and independently reproduces two exact rows of Clarence's newly released arbitrary-degree search certificate. The integral-cycle and dyadic-length conclusions remain different.

Principal head [45e84f7](https://github.com/EvanDashRust/Conjecture-Killers/commit/45e84f75a7e690dd784075374587f33cd066c9a1) refines our [Pass 271](Pass-271.md) using [seven Fano obstructions](https://github.com/EvanDashRust/Conjecture-Killers/blob/45e84f75a7e690dd784075374587f33cd066c9a1/Research/Erdos64/work/astra63/fano_obstructions.md) for a single integral edge status. Its [replacement search](https://github.com/EvanDashRust/Conjecture-Killers/blob/45e84f75a7e690dd784075374587f33cd066c9a1/Research/Erdos64/work/astra63/fano_replacement.md) finds no context-free smaller repair preserving every retained individual port menu; this is not an impossibility result for repairs exploiting the physical exterior. It also reports reproducing our Pass 271 arithmetic. Clarence advanced to [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), publishing the previously requested M32 source, receipts and CW-2 scope corrections. All collaborator material was read; no collaborator executable or script was run.

## 1. Mixed integral matching theorem

Let W be finite simple subcubic dyadic-free, with exactly two bivalent sites s,t and all others cubic, and with strict proper induced-subset deficit at least three. Let M3 be the least order of a nonempty simple dyadic-free **subcubic** graph with minimum degree two and at most two bivalents, and n=|W|. Denote the virtual cap C=W+st. As in Pass 271, strictness makes s,t nonadjacent and the cap simple cubic 3-edge-connected; a cycle through the virtual edge is **not** a physical W cycle. An integral cover of W corresponds exactly to a perfect matching of C containing st.

Fix a matching R of r edges in C containing st, r>=1. Let F be a set of f forbidden physical edges disjoint from R as an edge set. Forbidden edges incident to a fixed endpoint are harmless and may be discarded. We will require

    n+2r < 3M3.                                       (A)

This holds at the actual M3 minimum for the small prescriptions considered here. It explicitly licenses smaller projections in the subcubic two-defect class, not the general two-defect or unrestricted comparison. Suppose no perfect matching of C contains R and avoids F. Then at least one of these alternatives holds:

1. There is a connected cyclic shore K of W, avoiding all fixed endpoints of R, with at most **4r+2f−3** physical exit edges. (An even-order component has at most 4r+2f−6.)
2. The order satisfies

       n <= 2^(2r+2f−1) − 2r − 4f.                     (B)

Thus in the absence of such a physical small cyclic shore, arbitrary mixed matching prescriptions in the stated range are realizable at all orders above (B). The shore need not have a cyclic complement in this general theorem, and an existing small shore does not itself certify failure. These are **integral** status statements, not fractional ones.

### Tutte count with forbidden incidences

Let X contain the 2r fixed endpoints. A violating set U of size k in the residual C−X−F exists by Tutte's perfect matching criterion. Put B0=X union U. Let q be the number of odd components of the remaining graph. The residual order is even before U is deleted; thus delta=q−k is even and at least two.

Write z for the number of forbidden edges joining two distinct remaining components (z<=f). The boundary sizes of **those components in the original C**, including the forbidden intercomponent edges, sum to at most

    3(k+2r) − 2r + 2z = 3k+4r+2z.

This follows because edges inside B0 use at least two incidences for each of the r fixed edges, and exactly the forbidden intercomponent edges are double counted in the component boundaries. Any deleted edge internal to a component contributes nothing to its boundary. Every odd component has cut at least three, every even component cut at least four, by cubic parity and 3-edge-connectivity. Consequently an odd component has at most

    3k+4r+2z−3(q−1) <= 4r+2f−3

exits, and an even component at most 4r+2f−6. The cap edge st has both ends in B0, so these are actual W boundaries. If any such component is cyclic in the original W we have the first alternative.

### All remaining components trees: retain the actual crossing relation

Otherwise all these components, in the **original C**, are trees, since they are connected even after deleting F. Put B0 into B. In each tree place its larger bipartition class in A and the other in B. Each odd tree contributes at least one extra A site, each even tree nonnegative extra A sites. Thus, with a=|A|, b=|B|, n=a+b,

    b−a <= 2r−delta <= 2r−2.                          (C)

Use all **physical W** edges crossing A,B, even a forbidden edge if it happens to cross. Every A vertex is cubic in W because s,t are in X. Any of its incidences not used in the crossing relation must be an intercomponent forbidden edge; ordinary in-tree edges are crossing and edges to B0 are crossing. Write l for the number of lost A incidences, so l<=2z<=2f. Pad each missing incidence by its own private formal coordinate; every A incidence row now has weight three in the binary space on b+l coordinates. Formal coordinates are bookkeeping for lost incidence, never edges or cycle paths.

No nonempty selection of rows can have parity weight at most two. Indeed each odd formal coordinate charges its one actual lost incidence. At each odd **real** middle drop precisely one selected incidence. As middle degrees are at most three, each nonzero remaining middle has exactly two contacts. Replace it by the edge between those contacts in A. Different such edges have different physical middles; no parallel edges (which would create a square in W) and no loops. Each cycle in the projected graph lifts to a physical simple cycle in W of twice its length. Every selected branch started with three incidences and the total loss (formal and real) is at most two. No selected vertex becomes isolated. If a leaf occurs, it has consumed both losses; prune it and its neighbor loses at most one incidence. The remaining graph is nonempty and subcubic, has minimum degree two and at most two bivalents. A one-row selection cannot have low parity since its three coordinates are distinct. With j retained vertices, at least (3j−2)/2 actual distinct real middles are used, so 3j−2<=2b. By (C), 2b+2<=n+2r<3M3, contradicting the definition of M3. This is the physical smaller comparison, not a conclusion from an abstract code alone. All incidence paths have length exactly two, and no degree can exceed three in the comparison.

Therefore the a triples are linearly independent, and all coordinate images in the binary quotient by their span are distinct and nonzero (a zero image would give an odd unit relation; equal images give a weight-two relation). In quotient dimension d=b+l−a, counting labels gives

    b+l <= 2^d−1,
    n = a+b <= 2^(d+1)−d−l−2.                        (D)

By (C), d<=2r−2+l. The function 2^(d+1)−d−2 is increasing for nonnegative d. Substituting this upper bound into (D) gives n<=2^(2r−1+l)−2r−2l. The right-hand expression is increasing in l for r>=1 (a unit increase adds 2^(2r−1+l)−2>=0). At l<=2f we get exactly (B). Retaining the formal positions in the label count is why the constant is −4f and not merely −2f. The order license, monotonicity and thresholds in this argument are Lean-checked.

### Locating the core if cyclic components do occur

The same label count can be used without pretending the cyclic components are trees. Ignore all components cyclic in original W; bipartition the actual tree components as above and include B0 in B. Let h count the ignored odd components, and n0=a+b the retained order. A is still cubic in W and can lose at most 2z true incidences (only intercomponent forbidden edges into A or the ignored vertices). Thus (D) holds for n0, because b−a<=2r−delta+h; if n_ignored is their total order then

    2b+2 = n−n_ignored+(b−a)+2 <= n+2r < 3M3

using h<=n_ignored and delta>=2. If no cyclic shore of cut three avoiding the genuine defects exists, each ignored odd component has cut at least five. The same boundary count gives 2h+3delta<=4r+2z. Consequently

    d <= 4r+3f−5,      b+l <= 2^(4r+3f−5)−1.

This is a bounded, physically supported Tutte core outside the ignored cyclic pieces, extending the dimension-three Fano case. It does not bound the sizes of the cyclic pieces or eliminate the dyadic alignment question.

## 2. Two simultaneous integral statuses

At the actual subcubic two-defect minimum M3, the principal numerical search gives M3>=36 ([cap order](https://github.com/EvanDashRust/Conjecture-Killers/blob/45e84f75a7e690dd784075374587f33cd066c9a1/Research/Erdos64/work/astra63/cap_order.md); even its older >=30 bound suffices). We do not claim an independent replay of that subcubic exhaustive search. With st fixed the following thresholds are all below M3:

| Integral 2-factor request on two residual edges | r | f | Maximum tree-only order | Largest possible cyclic-shore boundary |
|---|---:|---:|---:|---:|
| Include both (forbid both in matching) | 1 | 2 | 22 | 5 |
| Include one, omit the other | 2 | 1 | 24 | 7 |
| Omit both, when disjoint | 3 | 0 | 26 | 9 |

The omitted integral-cover edges must form a matching along with st: no two required matching edges may share a vertex. This is the ordinary local compatibility condition. A forbidden matching edge touching a fixed endpoint is already absent and causes no difficulty. In the first row the two required cover edges may meet at a vertex.

In particular at M3, if there is no connected cyclic shore of boundary at most five disjoint from both defects, **every two chosen residual edges can simultaneously be included** in an integral 2-factor. With absence of such shores through seven or nine, the respective mixed or double-omission conclusions also hold. These improve from individual integral status tests to mixed simultaneous choices. They do not say the resulting cycle cover contains a dyadic cycle.

### Exact form for failure of simultaneous inclusion of two residual edges

Set r=1 (st) and f=2. Then the boundary equations force q=k+2, no even components, and total spare cut budget at most two. Let e_B count edges of C inside B0. The exact identity is

    3(k+2)+2z = 2e_B+3q+sum_odd(cut−3),

with e_B>=1 and z<=2. Hence only three possibilities remain:

    z=1, e_B=1, all odd cuts three;
    z=2, e_B=2, all odd cuts three;
    z=2, e_B=1, one odd cut five and all others three.

(The case z=0 is impossible.) This arithmetic is Lean-checked.

Under absence of a cyclic three-edge shore disjoint from the defects, every odd cut-three component is a singleton. In the first two alternatives, all components are trees, and (B) excludes failure when n>22. In the last alternative the unique cut-five component K must be cyclic by the same tree-only theorem. All other components are singleton sites A of cardinality a=k+1; b=|B0|=k+2=a+1. Both forbidden matching edges join distinct components. Let l count their incidences at the singleton sites. Each such edge either joins K to a singleton or two singletons (neither joins K to itself), so l is 2, 3 or 4. Here d=b+l−a=1+l. The retained core bound (D) specializes to:

| Forbidden incidences at singletons l | Quotient dimension | Bound on retained core a+b |
|---:|---:|---:|
| 2 (both forbidden edges cross K) | 3 | 9 |
| 3 (one crosses K) | 4 | 23 |
| 4 (neither crosses K) | 5 | 53 |

This leaves a single physical five-exit cyclic region and a bounded exterior. If both prescribed cover edges are disjoint and both cross K in the violating test (l=2), we can refine the location still more. The two formal unit positions belong to distinct singleton vertices, so a>=2. Dimension three gives b+l<=7, hence a<=4. The row triples are distinct lines of the seven-point binary projective plane (each sums to zero in the quotient); any pair intersects at a real middle, since a formal coordinate belongs to only one row. For a=2 the union of the rows is five positions, all b+l. For a=3, three concurrent triples would use seven positions, more than the available six; nonconcurrent triples use exactly six. For a=4, if no three are concurrent the distinct pair intersections give a physical eight-cycle on any cyclic ordering of the four rows. That is impossible. Three concurrent lines already cover all seven points. (This is the projective incidence mechanism of the principal Fano theorem.)

Thus all B vertices are actually supported by the rows, and every two B vertices have distance at most four through the singleton branches and their common middle. In particular d_W(s,t)<=4. The two endpoints of F on the singleton side have distance exactly two through a common real B site. **For disjoint prescribed cover edges and defects farther than four apart, the failure shore cannot be crossed by both prescribed edges.** This is only a necessary localization, not an exclusion of the l=3 or l=4 cases. The actual Fano configurations with one prescribed matching edge in the principal theorem are distinct from this two-forbidden-edge application.

## 3. Clarence's M32 certificate: exact source/hash audit and two independently reproduced rows

At [M32_cert](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/M32_cert), Clarence supplied the missing arbitrary-degree source and run receipts requested in Pass 266. The source is not the subcubic M3 solver. The min_edge_M option caps the two marked poles at degree two, prevents pole neighbors from becoming high, and prevents adjacent high vertices, but does not cap other vertices at degree three. I read that portion of the source and checked the four literal SHA256 digests in the manifest; all match. The eight heavy order-31 rows have summed node count 15,909,570, as reported. The README distinguishes those rows from the earlier b=2..22 rows. This is a concrete reproducibility improvement, rather than only a report of a bound.

I independently implemented a substantially simpler exact replay of the two **chord-only Hamiltonian cases**, in [HamiltonChordReplay274.cpp](Lean274/HamiltonChordReplay274.cpp). At order n=b+1, the prescribed longest terminal path occupies every site, so no ear with a new vertex or tripod is necessary. Every completion is obtained by chords alone. The independent solver holds the path vertices fixed, branches at a deficient vertex of fewest admissible chords, uses three direct exhaustive simple-path searches of lengths 3,7,15 to reject a chord (new dyadics 4,8,16), and enforces the monotone pole-neighbor-cubic and high-site-independence tests. No collaborator program was compiled or executed. A branch with no legal chord for an unsatisfied site is closed. Any possible completed graph satisfying the conditions would have been reported, rather than requiring another unverified search heuristic.

Results:

| Case | Independent nodes | Leaves | Chords | Clarence nodes/leaves/chords |
|---|---:|---:|---:|---|
| b=30, max_n=31 | 434,266 | 241,369 | 434,265 | exact match |
| b=29, max_n=30 | 286,429 | 159,154 | 286,428 | exact match |

Both searches closed with zero candidate. The exact node agreement is particularly useful because the chord and path checks were implemented independently. See [order-31 receipt](Lean274/HamiltonChordReplay274.log), [order-30 receipt](Lean274/HamiltonChordReplay29.log). The b=30 row addresses Clarence's spot replay directly; b=29/order30 is an additional independently reproduced row. Build with `g++ -O3 -std=c++20 HamiltonChordReplay274.cpp -o chord`; for the order-30 row add `-DCAP_ORDER=30`. The deadline was only a safety stop and neither row timed out. I have **not** independently rerun the other heavy rows with added sites or the older small b rows; the complete published M>=32 result remains a collaborator certificate, with these two rows independently verified. Do not equate arbitrary-degree M and subcubic M3 or call the entire certificate independently replayed on this evidence.

## 4. Verification and next work

[Lean arithmetic](Lean274/VivianMixed274.lean), [build receipt](Lean274/Build274.log): fresh official Lean 4.19.0 checks the mixed boundary budgets and parity consequences, subcubic projection order license, retained dimension and component bounds, formal-label cardinal and threshold monotonicity, the numbers 22,24,26, and the exact two-forbidden-edge normalization; checked roots have only standard axioms. Tutte and actual graph projection are written arguments; no new full transitive replay or graph formalization claimed.

Independent [mixed matching control](Lean274/MixedMatchingControl274.cpp) checks exact matchings/violating subsets of synthetic strict square-free two-defect graphs at orders 8–16. Over 208 graphs and 18,720 mixed edge prescriptions, 5,757 failed the literal matching test; 2,865 tree-only and 2,892 cyclic-component certificates were examined, with complete boundary/order/dimension checks. On each retained A-B incidence relation the independent checker enumerates binary selections, constructs a physical subcubic projection after dropping odd real incidences and counting formal losses, or confirms the exact label inequality if no low parity selection exists. It tested 79,797 subsets, found 735 explicit comparisons including 289 dropped formal incidences, and verified 5,022 no-low cases and 76 tree-only cases above the threshold (all supplied explicit smaller comparison graphs in the synthetic host). Zero errors. See [receipt](Lean274/MixedMatchingControl274.log). These synthetic graphs can contain dyadic cycles; the projected graphs are controls for actual incidence bookkeeping, not claims of dyadic-free witnesses.

[Separate Fano control](Lean274/FanoDoubleAvoidControl274.py) enumerates seven-vector line sets with two distinct padded singleton rows. It confirms the union coverage, distance at most four between all real B sites, and distance two between the two padded branch vertices for a=2,3,4. In each case there are 84 valid labeled configurations and zero discrepancies; [receipt](Lean274/FanoDoubleAvoidControl274.log). [SHA256 manifest](Lean274/SHA256SUMS).

**Next:** exploit the bounded core outside the five-exit component, now with the actual mixed-status condition and the location of the two forbidden seams. The principal seven single-status patterns and the new two-forbidden core need physical port-price or exterior-dependent comparisons, not automatic independent replacements. The universal dyadic conclusion is still open.

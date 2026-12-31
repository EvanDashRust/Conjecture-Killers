# Pass 664 — Exact nested-cut interface grammar and a mixed-mode depth obstruction

31 December 2026 UTC. **New conditional constraint on actual physical nesting; no uniform depth or unrestricted order ceiling.** This joins the localized shell quota from Pass 663 §7 to the finite body compression of Passes 661–662. Mabel head bad8989c at start (pair-specific potentials correction), then ad628991 via ViseRestart66. The new checkpoint records absolute power-saving conditional physical gap bounds with no binary-height assumption, and private four-edge arms on the concentrated high-degree front. These separate inputs await full audit. Clarence and Eastern remain 83e9975 and 55ced8d. We explicitly distinguish physical 2-edge cuts from the cuts of a virtual skeleton.

## 1. Physical setting and an exact two-mode recurrence

Let H be a finite connected simple dyadic-free **minimum one-defect** graph of order N, cubic except possibly its sole bivalent root r; if cubic choose any root. In particular H is 2-connected and bridgeless. Use actual connected induced two-edge shores S_0 proper subset S_1 proper subset ... proper subset S_h avoiding r. Both sides of every cut are connected: deletion of two edges in a connected bridgeless graph produces at most two components, and a side with cut exactly two cannot have two components with boundary at least two each. Distinct ports on the shore side are forced by 2-connectivity (a repeated endpoint would be a cut vertex, and a cubic singleton has cut three). All shore vertices away from the two actual cubic boundary endpoints have their original degree three.

Let A_i be the actual simple terminal length set of H[S_i], measured between its two boundary ports. Define the annulus W_i=S_i minus S_(i−1). There are two physical modes:

- V_i is the set of lengths of simple outer-port paths wholly inside the annulus (empty if an outer port lies in S_(i−1)).
- E_i is the set of total lengths of two vertex-disjoint tracks between the two outer ports and the two inner ports, in either pairing, with interiors in W_i, including the actual inner crossing edge when present. A shared original inner/outer port is allowed as a trivial track of length zero. No edge strictly inside S_(i−1) is used by either track. The two outer ports and two inner ports are all actual sites, not artificial copies.

Then the **exact** set identity is

    A_i = V_i union (E_i + A_(i−1)),                             (1)
    E_i nonempty, E_i subset [1,|W_i|],
    V_i subset [1,|W_i|−1] when nonempty.

Proof: any simple outer-port path either avoids the inner shore, or traverses its two boundary sites once in one simple passage, with the rest giving the two tracks. If an outer port belongs to the inner shore, it is also an inner port (its original outer crossing edge remains the corresponding inner boundary edge); the shared endpoint gives a trivial track. Both outer ports cannot belong to the strictly smaller inner shore because then its two outside edges would already leave S_i and the larger shore would not be connected. If both outer ports are exterior to it, merely visiting one inner port without using an interior edge would force a repetition or make that port a path endpoint, so creates no additional mode. Conversely the two disjoint tracks and any true inner passage join to a simple path. The tracks use disjoint shell vertices; each nontrivial track has one shell start and one inner end, hence its length equals its number of used shell vertices. There is at least one nontrivial track. The V price bound is the usual simple-path vertex bound.

Why is E_i nonempty? Add a virtual edge between the outer ports, yielding a 2-connected graph (after deleting a vertex, project excursions in H outside S_i onto the virtual cap; if a port was deleted, a simple path cannot make such a two-port excursion). Any internal edge of the connected inner shore lies on a cycle through the cap, by 2-connectivity (subdivide the two edges and link those subdivision vertices). The cap-removed path supplies an E_i witness. The virtual cap never supplies a physical price. If the cap is parallel to an existing direct edge the same argument works in the two-connected multigraph, or with the direct-edge path treated separately.

This recurrence is exact even when the annulus has disconnected tracks or cut vertices. In particular it is not the approximation of an inner graph by a virtual unit edge.

## 2. Which nested transitions really are separate series classes

In a connected bridgeless G, define two edges equivalent if they are equal or deleting both disconnects G. Equivalently every simple cycle containing one contains the other: one direction follows from the even number of cut crossings; conversely in G minus the second edge the first lies on no cycle, so is a bridge, and the first deletion alone did not disconnect G. This proves the equivalence relation directly.

The two boundary edges of every physical two-cut shore are in one equivalence class. For the two nested shores of §1,

    V_i is empty  iff  their boundary pairs belong to the same class.      (2)

If V_i is empty, every simple cycle crossing the outer cut traverses the inner shore and hence crosses both inner cut edges. If the cuts share an edge they are already in one class; otherwise the preceding characterization proves equality of their classes. Conversely a bypass in V_i avoids the inner boundary (both outer ports are outside the inner shore when a bypass exists). Complete it through the two original outer edges and a shortest path in the connected exterior of S_i between the outside endpoints, permitting a trivial path when those endpoints coincide. This is a true simple cycle crossing the outer cut and missing the inner cut. Thus the classes differ.

A same-class run consequently consists of **only E_i additions**, with no V_i union. If both cut pairs are disjoint and V_i empty, the annulus has exactly two components: connectivity of S_i means each component attaches to the inner shore, there are only two such crossing edges, and the two outer ports must be in different annulus components, since otherwise V_i exists. Each component has exactly two boundary edges in H, one inner and one outer. It is a connected true two-bivalent body, because both boundary ports are distinct by 2-connectivity and original ambient degrees in the shell are three. If instead one crossing edge is shared, only one annulus component exists (only one inner crossing inside S_i); it has two boundary edges and is likewise a true two-bivalent body. If the same boundary pair were shared completely the shores would be identical. These are actual series-track regions, not induced artificial links with repeated vertices.

For empty V_i, E_i is the sum of the one or two genuine track-body terminal menus plus respectively one or two original crossing edges (trivial track in the shared-port case). By Mabel's terminal comparison and computer-assisted third margin below the one-defect minimum, it has difference gcd one and

    max E_i − 2 min E_i >= 2       (at least four for two tracks).         (3)

Indeed each connected two-bivalent track body has max>=2min+3, and its inner crossing edge costs one. Thus for a run of empty V_i with bounded annulus order B, all advancement menus are primitive, bounded by B, and have positive strict margin. The finite-type sumset argument of Pass 662 gives a genuine interval within the accumulated two-track menu with signed excess proportional to the run length as it grows. It is a **two-track passage** unless an ordinary slot representation of the two corridors is separately made; it must not be regarded as a single arbitrary traversable edge. On each corridor the ordinary serial slot argument of Pass 662 applies to its track bodies. This narrows the remaining depth issue to genuine changes of cut class, not merely length within one class.

## 3. Fresh bounded leaf gives a real choice in one of the two modes

Let a fresh original inclusion-minimal physical two-cut shore F lie wholly in W_i. It has two cubic boundary ports, is disjoint from the inner shore, and its actual terminal menu A_F has difference gcd one when |F|<N. We may assume |F|<=K for a fixed bound K (e.g. the inclusion-minimal leaf bound from the rounded quota). Its graph need not be induced by a logical contraction; this is an original physical leaf.

Take a simple outer terminal path through an actual edge of F using the cap/2-connectivity argument of §1. If both outer ports are outside F, it enters and leaves by its two real cut edges. If one outer port lies inside F, it is necessarily a port of F (its outer crossing edge also crosses F); the path starts or ends there and traverses to the other port. Both outer ports cannot lie in F since then F's two crossing edges would both leave S_i and S_i would not contain the inner shore connectedly. Thus this path uses a single full F passage. Vary it freely through every actual F path, leaving the rest fixed. If the path also traverses the inner shore, the variation occurs entirely in the two shell tracks and supplies a translate of A_F in E_i. Otherwise it supplies a translate of A_F in V_i.

Consequently each leaf-bearing annulus forces **through-richness or bypass-richness**, possibly both. We call an E_i through-rich when it contains such a translated primitive menu of a whole bounded original leaf, not merely two unrelated lengths. The choices are genuinely compatible because the fresh leaf and inner shore are disjoint. One cannot infer that fresh leaves in all annuli give through-richness: a leaf may occur only on an alternative route avoiding the inner shore.

By Pass 663 §7, |W_i|<=C(4+l_i) where l_i is the number of original inclusion-minimal physical shores wholly inside W_i. Every floor(4C)+1 strict inclusions can be grouped to obtain a leaf-bearing annulus. If each such group contains at most some fixed L leaves, its physical order is at most B=ceil(C(4+L)). Grouping preserves (1)–(2), and an entire original leaf is still outside the inner shore. If successive chosen group cuts are in different series classes, every V_i is nonempty.

## 4. Bounded replacement from an actual terminal interval

Fix any one genuine bounded leaf body F_0 avoiding the root, of order at most K, with two bivalent ports and other degrees at least three (if it is a connected series body the same argument applies). Write a=min(A_(F0)+1), b=max(A_(F0)+1), so 2<=a<=b<=K. Join q disjoint copies of F_0 in a series chain using q−1 ordinary connector edges, leaving just the two extreme bivalent ports. Internal cycles lie inside a copy since the joining edges are bridges, and all terminal prices belong to [qa−1,qb−1].

If a proper physical two-edge shore T avoiding r in the true minimum has a terminal interval [L,U], take

    q = ceil((L+1)/a).

If U>=qb−1 and |T|>q|F_0|, this chain is a valid strictly smaller replacement. Remove the original shore, attach the two outside incidences to the two distinct new ports (even a common outside site receives two different edges). All outside degrees remain, defect root remains, internal degrees are correct. Any new cycle either stays inside a copy (already dyadic-free) or uses both boundary edges and one terminal passage of the replacement plus the old exterior. Since that passage has length in [L,U] and hence in the original terminal menu, the same exterior closes a genuine original cycle of exactly that length, an impossibility if it is dyadic. The replacement need not be 2-connected; the one-defect minimum permits any such graph, which is why this gives a contradiction. This argument compares orders, not just path prices. We will use this as the **interval absorption** test.

## 5. Uniform obstruction to long bounded-shell chains with early through variation and recurring bypasses

Assume now the grouped annuli from the top (outermost) inward are numbered j=1,...,h; each has physical order <=B. Write its exact E_j,V_j in this *outer-to-inner* order, reversing the indexing of (1) for this section. The outer terminal menu contains each

    E_1+...+E_(j−1)+V_j       (when V_j nonempty),

and the product E_1+...+E_h+A_bottom. Each sum is independent in real disjoint shells, not a weighted walk. We prove an explicit useful partial depth obstruction.

Let an initial prefix of ell shells contain enough through-rich E_j that some **one** bounded primitive leaf menu occurs translated in q0 of those E_j, where

    q0 = 2 K^2 + 2B + K + 1.

By finite pigeonhole it suffices to have R=2^K(q0−1)+1 through-rich shells (ignore the translations when choosing the type). The primitive interval calculation of Pass 661 supplies a consecutive interval in the sum of those q0 leaf menus with width at least 2B. Fix one actual price at all other prefix shells. Thus E_1+...+E_ell contains a true interval I_ell=[a_ell,b_ell] of width at least 2B, with a_ell<=B ell. Every deeper through menu E_j has all prices in [1,B]; adding it to an interval of width at least B preserves a full interval with shifted extremes. Define for k>=ell

    I_k = [a_ell+sum_(ell<j<=k) min E_j,
           b_ell+sum_(ell<j<=k) max E_j] subset of E_1+...+E_k,
    W_k = width(I_k).

The interval W_k is nondecreasing under real additions. At any j>ell with V_j nonempty, adding V_j also preserves a full interval because its prices lie in [1,B]. Hence the outer menu contains

    R_j = [low(I_(j−1))+min V_j, high(I_(j−1))+max V_j].

For consecutive bypass-capable shells j<j', the difference between the next low and previous high is at most

    −W_(j−1) + B(j'−j+1).

So whenever this is at most one their attained intervals meet or are adjacent. This is an adaptive sufficient condition: accumulated real through width pays longer gaps between bypasses. In particular **if every post-prefix transition changes cut class** (and thus every V_j nonempty), the prefix width 2B pays all successive overlaps. The outer terminal menu contains an interval

    [L,U] with L <= B(ell+1), U >= h.

(The first bypass is ell+1; the last at h has every outer E minimum >=1 and its V minimum >=1.) If

    h >= K [B(ell+1)+2],                                        (4)

apply the interval absorption test using any fixed leaf F_0 of order<=K. The serial replacement size is at most K(L+1), its largest price is at most K(L+1), and both are <= the right side of (4). The original shore has strictly more than h vertices since h strict inclusions from a nonempty bottom. Thus the replacement is strictly smaller and valid, contradicting the actual minimum. The argument also works for gaps between bypass stops of size <=G with first/last stops bounded away from the prefix and bottom by G, using width >=B(G+1), an increased q0 and the corresponding explicit L,U inequalities. No periodicity assumption on E or V is used.

### Quantitative localization of the remaining depth problem

Suppose every transition of a long chosen chain changes series class and each shell has bounded physical order B. Put R as above. If h is large, choose j=floor(h/(2BK)). Then for h sufficiently large (4) holds for every ell<=j. The first j shells must therefore contain **fewer than R through-rich shells**. In particular if each of these shells has a fresh bounded leaf (one can group via the localized quota in §3), all but at most R−1 of them are bypass-rich with no identified through-rich witness. We have proved that an indefinitely deep bounded-shell hierarchy cannot be sustained by recurrent truly compatible primitive leaf choices along the same spine near its outer end. It must have a long leading run of branches whose fresh leaf choices can be exhibited only on bypasses, or have large shell order, or have long same-series additions that are not being grouped.

This is a stronger specific remaining obstruction than the prior mere count of fresh leaves: it discriminates **which actual mode their variation enters** and gives an explicit menu-domination test before trying to pump the whole graph. But it is not a proof that bypass-rich/through-poor runs cannot survive. Such a proof needs additional topology or arithmetic beyond (1) and the bounded-shell count (for instance exact comparison of opposite bypasses or a controlled rigid decomposition). We do not infer that each bounded physical annulus is a single ordinary atom, nor apply the plain/nonplain step classification to an unspecified nested cut.

## 6. Independent finite structural controls

The control independently generated actual simple cubic graphs by replacing randomly selected edges of K4 with full K4-minus-edge two-port graphs. It exhaustively finds all original physical two-edge-cut shores avoiding a fixed root, all nested pairs, simple port paths, and two disjoint track choices in the annulus. It compares the exact ordinary standalone path menu with (1), checks (2) by the actual cut deletion test, and tests whether each whole original minimal leaf in an annulus has a translated actual menu in at least one mode.

- 81 cubic fixtures (80 generated plus the deliberate three-parallel-branch parent control).
- 280 actual rooted shores and 171 strict nested pairs.
- 64 empty bypass cases (=same series class), 107 nonempty bypass cases, and 62 shared-port cases.
- 838 genuine disjoint track pair checks.
- 113 fresh leaf tests, 111 with a translated through menu, 43 with a translated bypass menu; these categories overlap. The added parallel-parent fixture supplies two genuinely bypass-only cases, so one cannot omit that mode on topological grounds.

These are structural controls on arbitrary cubic fixtures, which need not be dyadic-free; they do not test Mabel's compactness theorem or establish that a real counterexample exhibits either kind. Actual degree, boundary and path checks are enough for the recurrence. The subsequent primitive interval and replacement arguments are written, not Lean-verified.

## 7. Status and target

Pass 662 controls fixed peeling depth. Pass 663 bounds leaf-free annuli and shows growth of depth requires new physical leaves. This pass identifies the exact additional missing implication: force enough of those fresh primitive menus into the **through** mode near an outer end, or eliminate the long **bypass-only** leading runs, after grouping true series-class chains. The latter have primitive positive-margin additive tracks, but do not by themselves authorize replacement of a large central length by a short one. Neither a conditional logical distance ceiling nor the compactness bounded rounded region theorem supplies an unrestricted physical order ceiling. 

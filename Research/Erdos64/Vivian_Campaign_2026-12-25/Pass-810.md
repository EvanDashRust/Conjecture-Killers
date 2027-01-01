# Pass 810 — a common-return reserve and a private-vertex allocation for positive menus

**Status: qualitative, uniform repair of the signed common-forest comparison, plus an exact exterior-resource inequality.** No quantitative power estimate, unrestricted upper order bound, or additional numerical radius floor is asserted. The finite-test weak path estimate from Pass 806 replaces the disputed signed-distance slope. This is motivated by Mabel's [signed Steiner forest, §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md#4-the-parity-average) and the positive intervals for long block-rich radial chains in Pass 809. In particular we do not use §§2–3 of that signed Steiner proof or its square-root conclusion.

## 1. Exact physical shared-return bill

Let G be any finite simple graph with no cycle of length a power of two. Let A_1,...,A_h be connected genuine two-terminal regions, with distinct ends s_i,t_i for each region. Their edge sets are disjoint, their open interiors are disjoint from all other regions and all terminals, and every incidence at an open vertex stays in its region. End sharing is permitted. Suppose each region has an actual exterior bypass of its two ends in G, which can traverse other regions. Give each region a full integer interval [a_i,b_i] of *actual simple terminal path lengths*. Keep the regions with positive E_i=b_i−2a_i only; h below counts the retained regions. If none remain the claims are trivial.

Form F by deleting the open interiors and all edges of the retained regions, keeping their ends. In each component of F containing terminals, take any inclusion-minimal tree connecting all those terminals (isolated single terminals need no edge). Let T be this forest. Mark every terminal and every branching vertex of T. Suppress the other degree-two sites to divide T into physical path segments; each terminal component has all its leaves among its marked terminals. There are at most 2t≤4h segments, with t the number of distinct terminals. Interior vertices of segments are private, and none is a terminal. Length l_f is the **actual number of physical edges** of segment f.

Construct the multigraph M with nodes the marked sites, a forest edge for each segment, and one region edge for each A_i. Every region edge lies in a circuit: an actual exterior bypass of that region gives a walk after replacing passages through the other regions by their abstract edges, and replacing the outside portions by routes in the tree of the appropriate F component. The full-star hypothesis makes the substitutions legitimate: a simple passage into another open region has to exit by its other terminal. The walk never uses the omitted region edge; thus that edge is not a bridge.

Use interval [l_f,l_f] on forest edge f, so its signed excess is −l_f. On every simple circuit of M, the independent choices from its intervals give real simple cycles in G, with exactly the resulting total prices. Interiors are disjoint, and the circuit has distinct nodes except its closing node; two-edge parallel circuits are also valid (simplicity of G forbids two distinct bare edges with the same ends). Thus the cycle interval starts at an integer a≥3 and must end before 2a, since some power of two lies in [a,2a]. Therefore the sum of signed excesses on every simple circuit is strictly negative.

A uniformly random even edge subset of M contains each nonbridge edge with probability exactly 1/2, by toggling any fixed circuit through it; bridges are never present. A nonempty even set decomposes into edge-disjoint simple circuits, so its sum of signed excesses is negative. We do not claim the circuits are vertex-disjoint or one physical cycle. Since h>0 guarantees a circuit, the average is strictly negative. It follows that
\[
                     \sum_{i=1}^h E_i < \sum_{f\ {\rm nonbridge\ in}\ M} l_f .             \tag{1}
\]
In particular the exterior forest as a whole has more physical edges than the total positive reserve. This holds for **every** inclusion-minimal connecting forest as above, not merely a specially chosen minimum tree. The right side counts each forest segment once, irrespective of the number of region bypasses using it. This exact form uses only physical graph geometry and power-of-two exclusion, no comparison order or degree restrictions elsewhere.

## 2. Uniform qualitative repair (finite-test path estimate)

Each abstract nonbridge forest segment belongs to a simple circuit of M. Lifting this circuit by any one actual choice per region gives a real cycle in G containing that entire segment. Thus the latter lies in one actual nonbridge block of G. Trim its two marked endpoints; the remaining paths are mutually vertex-disjoint, and each lies in an actual nonbridge block (a one-edge segment has no interior and can be discarded). Their number m is at most 4h and their combined vertex order S is at least the right side of (1) minus 4h.

Let w be the order of G, z its original number of degree-below-three sites, and N the comparison minimum used in Pass 806. For any fixed γ>0 the uniform weak all-scale bound of [Pass 806](Pass-806.md) gives
\[
                     S\le\gamma w+C_\gamma(1+z+m+w/N).
\]
Absorb 4h and the count of trimmed segments into the constant. We obtain the replacement for the signed common-forest bound:
\[
       \boxed{\quad \sum_i(E_i)_+\le
                   \gamma w+C'_\gamma(1+z+h+w/N)\quad\text{for every fixed }\gamma>0.\quad}       \tag{2}
\]
This uses the separate explicitly finite-test qualitative no-lines theorem via Pass 806, **not** ordinary_margin, true_nested's signed slope, or the quantitative all-scale and signed estimates qualified in Pass 804. If w≤2N the term w/N is bounded by 2. The argument works also when G has articulations or several connected components because the paths being charged each belong to an actual nonbridge block. It makes no assumption on the maximum degree.

For fixed c>0, suppose there is a family of private positive-menu regions with total reserve at least cL, with L growing, in activation hosts (graphs where all these regions really have exterior bypasses) of order w≤2N. If h+z=o(L), (2) forces w/L→∞ uniformly: for any proposed fixed upper ratio M, choose γ<c/(2M), then absorb the remaining lower-order term for sufficiently large L. Equivalently, any activation host of order at most ML must contain at least a positive fraction of L low sites or retained region terminals/regions, for sufficiently large L. There is no claimed explicit power or rate for this superlinear bill.

## 3. Exact Hall allocation when chosen bypasses avoid all open regions

There is a useful stronger **local** resource statement in a more restrictive situation. Suppose one has chosen an actual bypass P_i for every positive-menu region which avoids the edges and open vertices of *all* the retained regions, not just its own. Denote by S_i the actual vertices strictly internal to P_i; the P_i may overlap arbitrarily, including having common hubs and long common trunks.

For every nonempty subfamily J of regions with E_i≥3, apply §1 to the graph consisting of their actual regions and the union of their chosen bypasses. Their bypasses are entirely in the common exterior. This graph is a subgraph of G, so remains dyadic-free. One may choose T in the union of those bypasses, spanning the selected ends in its corresponding components. Its edge count is strictly greater than the sum of the reserves of the selected regions. The forest vertices number at least its edge count, and every forest vertex is either one of at most 2|J| selected ends or a site in the union of the S_i. Consequently
\[
             \left|\bigcup_{i\in J}S_i\right|\ge
                      \sum_{i\in J}(E_i-2).
\]
Subfamilies containing regions with E_i≤2 need no demand for those regions. By the finite Hall marriage theorem, applied to E_i−2 copies of each demand with the same allowed resource set (or zero copies if E_i≤2), there exist **pairwise disjoint sets of real vertices** R_i⊆S_i with
\[
                           |R_i|=\max(0,E_i-2).
\]
Each positive interval can therefore be charged its own distinct vertices on its chosen exterior path, even if the paths share arbitrarily many initial routes. No independence of the original bypasses is assumed. These resources are outside all open region interiors, but they can be a terminal of another region if that terminal is internal to P_i. We do not assert the same allocation for bypasses traversing other open regions; in that more general case (1) and (2) still apply.

## 4. Radial consequence and next target

Pass 808 gives a private full-star delay chain in each sufficiently large completed near-linear ball |B_R(v)|≤A(R+1) of a true minimum H. Pass 809 gives that chain an actual interval with E≥c_A R. For a collection of disjoint such balls, each of sufficiently large radius R_i (allow unequal radii), select those chains, and let a physical activation host W include them with their full interiors and actual exterior bypasses, possibly via other chains. For instance W can be an induced larger union of radial neighborhoods once all selected returns have activated. Suppose |W|≤2N. The uniform inequality (2) yields
\[
                 c_A\sum_i R_i\le\gamma |W|+
                      C'_\gamma(3+z(W)+h).
\]
For large R_i and small z(W)/sum R_i, the volume of the common return host must exceed any fixed multiple of the sum of the original radii. If chosen paths avoid all chain interiors, §3 also yields distinct actual resource sets on those paths, with size proportional to each original radius. Thus delayed chains cannot all pay for their positive reserve with the same small set of outside vertices, even though many may use a common high-degree receiver.

This is a simultaneous amortized growth-or-exposure obstruction, not a lower bound on the activation radius, a fixed-layer doubling theorem or a guarantee that sparse-exception activation hosts exist. In particular a host with a large boundary deficit can legitimately evade the estimate. The next question is whether cut selection, or nested radial activation, forces sparse enough exposure where the common return paths are activated; if not, the exposure itself must be converted into radial growth. No uniform signed slope or square-root rate is restored by this pass.

## Reproducibility

[Deterministic quotient controls](check_pass810.js) cover the even-edge parity, circuit decomposition, strict forest inequality, and weighted Hall union condition on weighted test trees and added parallel-capable chords. The menu intervals in these controls are abstract arithmetic inputs, not claimed realizable counterexample regions. [Receipt](check_pass810.txt). The proof above is the analytic result.

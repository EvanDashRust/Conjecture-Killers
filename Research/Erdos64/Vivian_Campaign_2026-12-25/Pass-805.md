# Pass 805 — exact two-sided layer deficit under uniform doubling; retire the globally minimal cubic bipartite radius-six subbranch

**Status: elementary finite comparisons, no disputed all-scale or multiplicative-margin input.** We revisit the matching-bank compression from Pass 803 and identify a previously archived parity descent which makes one narrow campaign branch redundant. No unrestricted radius floor or solution changes. The earlier radius-six geometry remains mathematically useful when the host is not globally least, or where its hypotheses genuinely apply.

## 1. Scope correction: the global least cubic bipartite case was already excluded

The repository already contains the binary incidence reduction in [independent_expansion.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/1ba073815d504a678bb7cd86f43f688be21d9066/Research/Erdos64/work/structural/2026-11-28_independent_expansion.md), and [its independent minimum-order audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/1ba073815d504a678bb7cd86f43f688be21d9066/Research/Erdos64/work/reviewer/independent_expansion_audit.md). See also the explicit [cubic bipartite parity descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/1ba073815d504a678bb7cd86f43f688be21d9066/Research/Erdos64/work/reviewer/findings.md#cubic-bipartite-parity-descent). We credit these earlier results; the following is a direct order-guard recheck, not a newly discovered parity theorem.

Let H be a cubic bipartite graph with part sizes m,m. If it is dyadic-free, take its square binary biadjacency matrix B. If B is singular select a nonzero kernel vector; if invertible, select the inverse image of one coordinate vector. Select the support on the column side. Every ordinary row sees zero or two selected neighbors; pair those two through the real row vertex. In the possible single odd row, either one or three neighbors are selected, so leave exactly one incidence unpaired and pair the other two if present. Every edge of the resulting graph Q on selected columns is represented by a two-edge path with its own distinct row interior. Parallel pairs are impossible by C4 avoidance. Q is therefore simple, dyadic-free (any target cycle doubles to a real target), and cubic or has just one bivalent vertex with all other degrees three.

For the globally least unrestricted H of order n, the one-defect minimum N satisfies \(n\le2N-1\) by the exact two-copy wedge construction. Since \(m=n/2<N\), the nonempty Q on at most m sites contradicts N directly. In the genuine least one-defect subcubic bipartite case the degree sums on the two parts also preclude a single bivalent (the part degree sums would differ from multiples of three by exactly one on only one side), so it reduces to this cubic case. The earlier independent-set proof actually yields a stronger descent within the cubic class itself.

**Disposition.** Passes 785–793's condition “globally least cubic bipartite counterexample of radius six” is an already impossible subclass, at *any* radius, by the older parity descent. Hence the 60–120 window and terminal jump-six residual for that subclass are not an active obstruction to an unrestricted global minimum. Do not spend more compute closing this particular branch. They remain valid restricted necessary geometric deductions absent the contradictory global-minimum premise, but do not prove that all radius-six graphs or all cubic bipartite graphs are impossible. In particular a minimum taken only within the cubic-bipartite class is a different comparison; one-defect descent need not remain bipartite. The general nonbipartite/arbitrary-degree radius-six residual is not eliminated.

## 2. Exact missing-slot charge for a two-sided physical layer quotient

Here is the direct radial application in the style of Passes 796/803, not requiring the matrix argument or any growth estimate.

Let H be a dyadic-free graph in the comparison range with witness minimum N. Take a set P of actual cubic vertices in a sphere, each having a unique inward parent, and suppose \(|P|<N\). For each chosen sibling pair within P use its real common inward vertex as a private length-two connector. Choose the pairs disjoint on the P side (at most one pair per middle vertex), and let s count them. Separately select forward incidence pairs through actual next-layer sites that each connect two different parents in P; take at most one pair per such actual site, let m count them, and allow each original P vertex to use both of its possible outward incidence slots in these selected forward connectors. This includes the two-parent exclusive records but does not require a full matching or a common ancestor. Real forward and backward middle vertices have distinct depths. Only actual physical edges are used.

Form the quotient Q on P with these s+m edges. All middle vertices are distinct and outside P. Q is simple by C4 exclusion and each quotient cycle lifts by exact multiplication by two. At vertex v its degree is exactly its selected sibling bit (0 or 1) plus its selected outward incidence count (0,1,2); hence Q is subcubic. Define the actual missing-slot bill
\[
 D=3|P|-2(s+m)
    =(|P|-2s)+(2|P|-2m).
\]
The first summand counts P sites without a selected sibling link, and the second counts the unspent actual forward capacity (a missing outward slot may correspond to a same-level edge, missing bank membership or a triple merger whose third incidence was not selected). No fictitious new parents count.

**Theorem.** Every nonempty connected component C of Q has deficiency \(D(C)=\sum_{v\in C}(3-\deg_Q(v))\ge2\). If equality holds then C has exactly two distinct bivalent vertices and all others cubic. Consequently
\[
 \boxed{D\ge2\,c(Q),\qquad
 m\le \tfrac32|P|-s-c(Q).}
\]
If every parent has a selected sibling, this simplifies to \(m\le |P|-c(Q)\).

Proof: zero deficit is a smaller cubic dyadic-free witness; one deficit is a smaller one-defect witness, both impossible since |P|<N. Deficit two at only one vertex means degree one there, all other degrees three. Prune that leaf; its neighbor is now bivalent, and all other degrees remain three. The nonempty resulting graph contradicts N as well. (A singleton has deficit three; a two-site single edge has deficit four.) This leaves exactly two bivalents in the equality case. The aggregate statement follows by summation, including isolated vertices. This argument uses only the actual one-defect minimum and private physical two-edge lifts.

In particular a complete two-outward-slot exclusive bank with all its parents paired as siblings is impossible: the resulting quotient would be cubic. This addresses a larger outward-incidence bank than the one-slot countercontrol of Pass 803. It does **not** require that the forward connector graph is one of the affine banks analyzed there, or that the physical graph is bipartite. The amount of guaranteed missing capacity is proportional to the number of actual quotient components; if there is only one giant component, this argument charges only a constant number of slots, not a uniform expansion factor.

## 3. The extremal debts are actual two-terminal problems

Every component with exactly two missing slots has two distinct degree-two roots. In its true order range below N the ordinary terminal comparison applies. The root-to-root actual path menu has gcd-one differences, and the finite additive three-edge margin gives maximum at least twice minimum plus three. These are the separate written/computer-assisted finite comparison inputs (terminal_comparison and full_third), not the disputed uniform power or multiplicative margin of Pass 804. Each of those terminal paths doubles physically in H.

If an unused real physical two-edge path with private interior could connect the two roots and safely be added as another quotient edge, it would create a smaller cubic witness (or duplicate an existing edge, forcing C4). Thus equality debts cannot simply be repaired by another available uniform short join. Longer exterior returns retain their actual absolute lengths and do not give this immediate reduction. More generally any admissible further layer-center pairing can only reduce D while respecting the component bound.

The next question is whether a layer with very few missing slots and a small number of quotient components must have an exploitable real long terminal return. The exact deficit relation alone permits densely linked large two-defect quotients, so it is not a proof of geometric expansion. In the wake of Pass 804, preserve such finite, order-safe conclusions separately from the unverified quantitative power estimates.

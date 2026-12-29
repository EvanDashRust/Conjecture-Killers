# Pass 450 — The bare population is necessarily linear

29 December 2026 UTC. **Written closure of the sparse-singleton alternative from [Pass 449](Pass-449.md), under the cited existing comparisons.** The key is to keep the separate physical contact vertices, rather than contract a whole contact tree to one quotient vertex. A long cycle in this skeleton must spend a fixed positive proportion of its length on genuine bare singleton sites. The existing bounded-band cycle-packing theorem then shows that there must be linearly many such sites in any sufficiently large actual minimum. A separate application of embedded loss forces a linear matching of those sites to distinct actual ordinary-body contacts.

This is an unconditional structural restriction at an actual order/edge minimum under the previously stated written and computer-assisted dependencies. It is **not** an unrestricted finite order ceiling: the remaining case is a genuinely mixed population of ordinary bodies and bare vertices, with a linear interface between them. It no longer includes the possibility that almost everything is hidden inside the contact trees. No new end-to-end Lean proof is claimed.

## 1. The unsuppressed physical-contact skeleton

Use the exact set-up of [Pass 449 §1](Pass-449.md#1-set-up-and-prior-inputs). H is a dyadic-free one-defect minimum, minimized first by order N then by size. Its possible unique bivalent is q; in the cubic case designate any q. In X=H-q mark all deficient sites, the neighbors of q, and enough other sites to have at least four. By the minimum convention these are at most a fixed number: the genuine defect has two cubic neighbors, and in the cubic case q has three neighbors. Take all inclusion-minimal open shores from [Mabel's embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/embedded_loss.md#a-finite-localization-of-the-missing-case). The closed bodies P have order bounded by an absolute integer K≥4, bivalent nonadjacent poles, full internal stars, private open interiors, and a simple 3-connected completion by the missing pole edge. No contact is in another open interior. Since the neighbors of q are marked, restoration of q preserves the privacy of every body.

Let F be the contact forest, with one edge per body. It is a forest because any forest-edge circuit, even a parallel pair, would restore all degrees in its entire union of closed bodies inside X. The studies [full third margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/full_third.md) and [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/spare_unit.md) give each raw terminal length menu L_i a pair with difference one and
\[
                        \max L_i-2\min L_i\ge3 .
\tag{1}\]
These are genuine body path lengths; all bodies are strictly below N. Let S be the set of bare singletons, namely all original H vertices neither a contact nor in an open body, and put s=|S|. In particular q∈S.

The new skeleton T has **one vertex for each actual contact** and one for each singleton. Its edges are the F edges and all genuine bare edges of H between those vertices. We do not contract contact trees. T is simple: real bare edges are simple; no pair of poles of a body is adjacent; the F edges have no loops or repeated edges. H is exactly obtained by substituting the private full bodies into the F edges. This is a physical representation, not an assertion that T avoids dyadic cycles.

Every simple physical cycle of H is either entirely inside one body, or projects to a simple cycle of T. Indeed a crossing cycle entering an open body has to exit at the other pole; returning to the same pole would already close the cycle. It cannot cross the same body twice without repeating a pole. It cannot repeat any other retained vertex either. Conversely every simple cycle of T containing k F edges and j bare edges genuinely realizes all simple cycle lengths in
\[
                                  j+\sum_{i=1}^k L_i.
\tag{2}\]
The private interiors and the consecutive poles give exact simultaneous lifts. This continues to hold for a cycle visiting the same large F tree at several distinct contact vertices. Pass 449 only counted circuits that visited each contracted tree once.

## 2. Every long cycle pays for itself in singleton sites

Let t be the number of S sites on a simple cycle of T. A contact that is incident to two consecutive bare edges on that cycle has original H-degree at least four: two different body incidences and the two bare edges. Call this a bare-bare contact. By edge minimality of H, two vertices of original degree at least four are never adjacent. Thus consecutive internal sites of a bare run cannot both be contacts; if they were, the intervening original edge would be prohibited.

When there is at least one F edge in the cycle, break the bare edges into maximal runs. A run of l≥1 bare edges with u singleton sites in its interior has l-1 internal positions, in which all nonsingletons are bare-bare contacts. Since no two such contacts are consecutive,
\[
                         l-1\le 2u+1,\qquad l\le2u+2.
\]
There are at most k bare runs and all singleton sites occur in their interiors. Hence
\[
                              j\le2k+2t .                       \tag{3}
\]
For an all-bare cycle this is still true: every contact on it is bare-bare, so the absence of consecutive contacts in the cyclic order gives j≤2t directly. An F-only cycle cannot occur since F is a forest.

For k≥K use the same elementary interval construction as in Pass 449: in K raw menus select adjacent pairs, which give an interval of width K; in each remaining menu select the two extremes, whose difference is at most K, and add them to the existing interval. Every intermediate integer remains present. The endpoint losses compared with the full sum of extrema are at most K² each. Adding the j bare unit edges and using (1), the resulting upper endpoint minus twice the resulting lower endpoint is at least
\[
                           3k-j-3K^2 .
\]
If this is nonnegative a dyadic length at least four occurs; the lower endpoint is already at least four since k≥K. Equation (2) then contradicts H. Thus \(3k-j<3K^2\) when k≥K. In particular (3) gives
\[
                            k<2t+3K^2                           \tag{4}
\]
for every projected cycle, including k<K.

A physical cycle projecting to the given skeleton circuit has length at most j+(K-1)k, since a body has order at most K. Combining (3) and (4) proves the following bound for **every actual simple cycle C of H** (including cycles wholly in one body, which have length at most K):
\[
                    |E(C)|\le A+B|V(C)\cap S|,
              \quad A=3K^2(K+1),\quad B=2K+4.                 \tag{5}
\]
In particular the circumference of H-S is at most A. No cut in the trees, no uniform integrability assumption, and no unweighted quotient-cycle hypothesis is needed. The improvement comes from paying attention to bare runs at high physical contacts, even when the original cycle revisits the same contact tree.

## 3. Eliminate the sparse-singleton regime

Set L=A+1. Mabel's [bounded-interval packing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/bounded_interval_packing.md) supplies constants K_L,C_L such that for a 2-connected dyadic-free graph of order at most N, any set containing the original deficient sites and hitting all cycles in [L,K_L] has cardinality satisfying n≤C_L(1+|Z|). H is 2-connected by order minimality, and the designated q belongs to S. Equation (5) makes S such a hitting set. Consequently
\[
                               N\le C_L(1+s)\le2C_Ls .          \tag{6}
\]
This is the desired linear lower proportion of bare singleton sites. In particular the sparse regime s=o(N) is now excluded entirely, even if an individual block of the contracted quotient has arbitrarily many such sites. There is no dependence on their maximum number in any single block. This strengthens Pass 449's conditional transfer in the particular representation used here.

There is also a geometric refinement. Fix any L'≥max(4,2A). Every cycle C of length at least L' contains, by (5),
\[
                        |V(C)\cap S|\ge |E(C)|/(2B).
\tag{7}
\]
The same bounded-band packing theorem at L' supplies a linear number of vertex-disjoint cycles of bounded length, each carrying this positive fraction of singleton sites. Thus the bare sites are present along real long cycles, not merely numerous at unrelated locations.

For reference an exact aggregate inequality follows without the interval-packing theorem. Write m=|E(F)|, b for the number of bare edges in T. T is bridgeless: an exterior bypass of any body connects its two poles (Pass 449 §4), and alternate routes around each physical bare edge project to walks in T missing that edge. In the binary cycle space of T, a uniform even subgraph contains each edge with probability 1/2, by symmetric difference with a cycle through that edge. Decompose it into edge-disjoint simple circuits. Each contains a bare edge since F is a forest. From the interval test in §2, for any such circuit \(k\le j/3+K^2\) (including k<K). Summing and taking expectations gives
\[
                                  m\le(K^2+1/3)b .
\tag{8}
\]
This counts the actual private bodies and bare edges, not the edges of the contracted multigraph.

## 4. The singleton population has a linear actual interface

It is not sufficient to know that many singleton sites exist, since their induced graph need not have minimum degree three. We now use the defining minimality of the open shores to get distinct real contacts rather than a boundary-degree sum.

Put S_0=S minus q. Let Y be the actual contact vertices, and form the bipartite graph of the genuine X-edges from S_0 to Y. These are all bare edges. Take any vertex cover C=C_S∪C_Y of this bipartite graph (the parts lie in S_0 and Y respectively). In the induced physical graph
\[
                              X'=X[S_0\cup C_Y]
\]
mark \(C_S\cup C_Y\) and the original marks of X that occur in X'. Every unmarked vertex of X' is a bare singleton not in C_S. All of its X-neighbors lie in X': an edge to a contact outside C_Y would violate the vertex cover, and a singleton has no edge to a private open interior.

Suppose a nonempty unmarked U⊂V(X') has at least three vertices outside it in X' and at most two distinct outside neighbors in X'. Since all U-stars are retained, the same two-neighbor condition holds in X. Taking an inclusion-minimal nonempty subset of U with at most two outside neighbors in X would produce one of the original open shores, entirely among singletons. This is impossible by definition. Thus the hypotheses of the [embedded-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/embedded_loss.md) hold for X' with the displayed marks. Its order is below N. For its absolute constant C_e, and the original marked set Z (of bounded order), we have
\[
                      s-1\le |X'|\le C_e(1+|C|+|Z|).
\tag{9}
\]
Use the bipartite matching/vertex-cover equality. If \(\mu\) is the maximum matching across this actual interface, choose a cover of that size in (9). Hence
\[
                              \mu\ge (s-1)/C_e-1-|Z|.          \tag{10}
\]
Equations (6) and (10) give a linear actual matching in any sufficiently large minimum. This conclusion is not an assertion about distinct *contracted* trees: matched contacts can lie in one tree, but they are distinct actual vertices.

For a more concrete physical consequence choose one body incident with each matched contact y, writing x for its other pole, and w∈S_0 for the singleton matched to y. Color the actual contacts independently by two colors and retain just records x colored 0 and y colored 1. Some coloring keeps at least a quarter of the matching. Every retained y and every retained w is distinct, the x list is disjoint from the entire y list, and no body is used twice (using it in reverse would violate the coloring). A common x may occur in multiple records. Thus the graphs \(J=P-x\) are pairwise disjoint, neither x nor w of any record lies in any selected J, and the w sites are genuine bare singletons of the representation.

The total H-degree of each selected J can be bounded uniformly after constant-factor thinning. Indeed every proper induced subgraph of H is 2-degenerate (a nonempty 3-core would be smaller), so summing \(|E(H-v)|\le2(N-1)-3\) over all v gives \(|E(H)|\le2N\) for N≥3. The y and w lists are injective; use this average-degree bound to discard high-degree y,w with a fixed threshold depending on the absolute matching density. The remaining sites inside J have degrees bounded by K since all their H-neighbors lie in the bounded P. The x list need not have bounded degree.

Each J is 2-connected, because P+xy has 3-connected completion and x is removed. By the [oriented shore theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/oriented_shores.md), one can require a real unit switch and a power arm using one specified entrance at x; by [oriented spacing](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/oriented_spacing.md), the entire x-to-w channel has actual powers at the three independent shifts. In the notation of the raw menu of P, \(L,L+1,L+2\) each meets the dyadics for N>K+1. The channel itself has L+1. These are independent choices, not necessarily three consecutive values near the same power. The new feature of this bank is the guarantee of distinct genuine singleton endpoints, rather than arbitrary external contacts.

## 5. Scope, remaining case and checks

We have ruled out the sparse-singleton alternative using an unsuppressed physical-contact cycle representation. The next obstruction is a linear singleton population with linear matching to bounded ordinary bodies; there may still be both an enormous bare singleton region and extensive body traffic. The selected x list in §4 may be sparse, in which case the oriented spacing and marked-arm arguments apply, or linear, in which case the two-sided private linkage problem remains. Neither condition alone supplies the exact physical dyadic return needed to close the conjecture. In particular (6) is a lower proportion theorem, not a new unrestricted vertex ceiling.

Mabel's [current branch b5adf97](https://github.com/EvanDashRust/Conjecture-Killers/commit/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a) supplies the complementary oriented-shore, spacing, even-ladder and [finite paid-incidence](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/finite_paid_tree.md) tools. Mabel has since advanced to [788f736](https://github.com/EvanDashRust/Conjecture-Killers/commit/788f736a162207d4867542f61f0f93ce7eea0ec0), with [finite oriented forks](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/finite_oriented_forks.md): a positive-density arm bank with sparse labels gives two disjoint continuing arms to a fixed distant sphere, by finite neighborhood selection. The destinations are not yet a prescribed reservoir. The sparse-x alternative in Section 4 is directly suited to that theorem, with the new guarantee that w is a genuine singleton. Other new work gives ambient-order signed interval prices for sublinear disjoint path families and bounded-ratio binary splitting. Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) and East [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb) remain unchanged at this check.

The adjacent [controls](Pass-450-controls.js) independently enumerate cyclic bare/body patterns with the high-high adjacency prohibition, check the interval construction and color thinning, and enumerate physical cycles of artificial two-port expansions to check their projections. [Receipt](Pass-450-controls.txt). Artificial bodies intentionally need not satisfy dyadic exclusion; these tests check only the relevant finite bookkeeping and path projection, not the previous packing, embedded loss or computer-assisted margin theorems. The new proofs above are written, not yet kernel formalized.

# Growth of a shore's terminal spectrum without bounding its span

Let a finite simple nonempty graph of minimum degree at least three be globally least in order among counterexamples to Erdős–Gyárfás. In either entire shore of a distinct-ended physical two-edge cut, let b be the largest length of a simple path between its terminals and K the number of different such lengths. Then

    b ≤ 1 + (K+1)(27(K−1)²+1).

The same bound holds for arbitrary distinct terminals in the whole least graph. It places **no restrictions on degrees, exterior cycles, attachment order or girth**. In particular each shore of a sequence of growing comparable spans would need an unbounded number of actual terminal lengths, quantitatively Ω(b^(1/3)). The argument below also controls their positions when a single component has locally frequent contacts.

## Successive losses through one physical component

Fix a longest terminal path P and a connected component C outside it. List its distinct feet at spine coordinates x₁<…<x_m, and for each pick any one adjacent vertex u_i in C. For i<j take the shortest u_i–u_j path in C and the two attachment edges; when the two vertices coincide use the zero-length internal path. This is a simple ear of length r_ij=2+dist_C(u_i,u_j). The saving λ_ij=x_j−x_i−r_ij is nonnegative: replacing the old interval by this ear alone gives a simple terminal path. For i<j<k the triangle inequality gives

    λ_ik ≥ λ_ij + λ_jk + 2.

The extra two arises from the attachment edge at the middle foot that is counted in both shorter ears. Consequently the m−1 savings λ_12,…,λ_1m strictly increase by at least two. They give actual paths, hence m≤K+1. No global leastness is used here and the different choices need not be disjoint from one another. The reverse triangle inequality gives an upper bound as well:

    2 ≤ λ_1,k+1−λ_1k ≤ 2(x_(k+1)−x_k)−2      (k≥2).

Thus a single component having a long run of contacts of gap ≤g produces a monotone list of true losses with successive gap ≤2g−2 and total increase at least twice the number of steps. The first loss is at most g−2. In a square-free host consecutive contacts of one component are at least three spine edges apart: at separation one an external ear would be longer, and at separation two equality forces a common neighbor and a physical square.

## Combining different components

Use the backbone comparison from [LongestSpineNestedEars.md](LongestSpineNestedEars.md). For a shore, include the whole opposite shore in the backbone as well as P, so the components under consideration have all their external incidences to P. All but at most one supply a private dyadic ear. Together with all unit spine chords these form the family in [ArbitraryEarSpectrum.md](ArbitraryEarSpectrum.md). With c chords and q exterior components this gives c+q≤27(K−1)²+1. Each of the b−1 internal sites needs an incidence besides its two path edges. The chord ends cover at most 2c sites and the components cover at most (K+1)q. Combining the inequalities gives the cubic bound. Repeated feet across components and arbitrary degrees are allowed. Entire shores are used, so an attached block is not silently removed. This argument neither chooses a smaller cubic counterexample nor assumes a cubicization.

For a true two-edge cut let B=max over its two shores of the cubic bound above. The [existing bounded-span comparison](BoundedTerminalSpanComparison.md) then gives the explicit order bound 10(3·2^(B²)−2)−1, and 4(3·2^(B²)−2) when the least graph has no articulation. When localization to the common block is necessary, terminal paths of its smaller shores are paths in the original entire shores, so their spans are at most B. Thus this comparison now accepts only the **cardinalities** of the two spectra as inputs, even if their actual numerical lengths have not been supplied. The order bound is far too large for a general search.

## Exact synchronization when the opposite shore can absorb the gap

Let c=b_P+b_Q+2 and E=c−D≥0 for a dyadic D. Suppose the contacts on P give an increasing saving list with endpoints l,u and gaps ≤h. If Q independently realizes every saving from a through a+h inclusive, and l+a≤E≤u+a, then choose the largest P saving ≤E−a. The Q remainder lies in [a,a+h]. Adding the two intact seam edges joins the two chosen physical terminal paths into one simple cycle of length D. This criterion can use a constant-width correction even when spans grow. Actual compatible parity matters for a progression of stride two. The [equal-span obstruction](EqualSpanReserveObstruction.md) shows why a large spectrum on both shores, and even many individually successful cap offsets, do not alone place the two menus in the right window.

**A short restriction on contact order.** If four P sites a<b<c<d attach respectively to two distinct components A,B,A,B, take one simple exterior ear in each component joining its two specified feet. These ears are disjoint off P. Traveling from a to c by the first ear, backwards along P to b, then from b to d by the second ear gives a new simple path. Therefore longestness forces the sum of the two ear lengths to be at most (b−a)+(d−c). Both ears have length at least two. In a dyadic-free host the right-hand side cannot even be four, since equality would give a physical C8 using the two short outer P segments. It follows, for example, that five consecutive spine sites cannot all have a contact in just three prescribed components: no component may repeat within distance two, so any selected labels would start ABCAB; the two outside spacings of that alternation are both one. These observations concern the actual exterior components and not an arbitrary edge labeling of a quotient.

The single-component estimate and the least-host combination are written proofs with independent adversarial review. The global exact phase alignment and the canonical conjecture are not proved here.

# Small exposed slots and a limit to the decoration rules

Use the notation and one-defect comparison convention of [slot signed](slot_signed.md). At an internal bivalent of the bare core, D is a direct bare edge, W an ordinary pole with zero or one paid leads, V an ordinary pole with two paid leads. Here we allow **every** V, including the exceptional bounded ones. Fold all contacts at the tested bare sites to a common apex, keeping their actual supports. In the following clean tests the fold is simple and dyadic-free.

## A geometric alternative

The argument for (1) in [slot signed](slot_signed.md) still works if the following tests replace the cap on counts of exceptional incidences. In a directed exposure write i for the base vertex, a for its prospective label and S for the price set of the slot to that label. Consider only bare exposures (D) and nonbare exposures with all joins paid by edges (V). Test a pair of such incidences whenever the two bases are distinct and joined by a two- or three-edge bare path of length g, and the path misses both prospective labels. Include prospective labels that are ordinary interior sites of F as well as the original Y. The two prospective labels may agree.

Require that the sum of the two slot menus plus g hits a dyadic. Only pairs with at least one exceptional V need this check. Bare-bare pairs are needed solely at g=2, where the check is automatic. Indeed the first two local tests need the two bases at distance two. In the six-cycle test a V and a D or V on the other arm can be joined by a two- or three-edge path. These are all uses of the additive interval assumption after marking. If the condition holds, make **no** exceptional-incidence marks. The same proof gives (1) with q=0.

More generally one may delete a set of r directed incidences which covers all failed tests, marking their base when they become exposed, for q replaced by r in (1). This only tests bare neighborhoods actually capable of appearing in the descent. It suffices to test the pairs that can be exposed simultaneously. In every failed test both maxima are bounded by a constant depending only on J₀,δ₀. Indeed the exceptional arm costs at most T=max(J₀,4/δ₀), and an interval of excess T+3 on the other one already suffices. A simple sufficient geometry is absence of all such nearby pairs involving an exceptional incidence.

## Unconditional bound on a consecutive chain

A consecutive stretch of decorated bare bivalents in a clean fold has bounded length at the fixed slot parameters **without** the additional hypothesis. This is weaker than the local rules in the signed proof.

For any three consecutive sites a W at either end forces a dyadic by the terminal-tree calculation of [slot signed](slot_signed.md). That calculation did not require interval richness on the other arm. Thus a stretch on at least four sites contains only D and V types. Each V has maximum at most

                         A=max(4,J₀,(J₀+1)/δ₀).

Otherwise its own interval with a neighboring D or an option on a neighboring V of maximum at most J₀ gives a dyadic across the one-edge gap. A neighboring V above J₀ supplies its own positive-excess interval, also enough.

At each site i select a price a_i which is a power of two, allowing one for D. At V this follows by joining the two terminal sites of its ordinary pole to one fresh bivalent and opening the forced dyadic. Take a dyadic C>2A. On a stretch of m sites the 2m integers

                         i+a_i,       i−a_i+C

are distinct. Equality within one family gives a cycle of length twice the larger power (which is at least two). Equality across families gives length C since the two powers sum to less than C, and equality at the same site is impossible. All these cycles in the fold would be simple. The integers lie in [2,m+C−1], so m≤C−2. This also covers shorter stretches.

For a terminal core which is literally a path of bare edges, a maximal disjoint family of longer unmarked stretches now costs O(|Y| log(2M)) by the opening projection. Individual decoration failures are charged first as in [slot signed](slot_signed.md). One gets length O((1+u+|Y|)log(2M)) for that case. The argument does not control branching into two equal-price arms or ensure a unit connection between clean free choices.

## Local negative controls

Take a=64, A=1024. Use two possible charged menus S=P+2 at V, with P the uncharged pole price.

    S₁ = [a,a+a/8] union {2a−2} union [3a,3a+a/8],
    S₂ = [A,A+A/8] union {2A−2,2A−a,2A−2a−1,2A−2a−4,2A−3a,2A−4a}
         union [3A,3A+A/8].

Both uncharged sets have arbitrarily selectable individual prices at powers shifted by 0,1,2,4, in the sense that P+t contains a dyadic for each such t. They have unit changes and maxima above twice their minima plus two. The dyadic hits of S_i+S_j+t for −4≤t≤9 are precisely

| Pair | Shifts t |
|---|---|
| 11 or 22 | −4,−3,−2,−1,0,4 |
| 12 | −4,−3,−2,−1,0,3,6 |

In particular these satisfy the two-piece alternatives with shifts from each of {−1}, {0,1}, {2,3,4,5} in the charged convention of [pole phases](pole_phases.md).

The menus even satisfy **all ordinary ring tests** with any multiplicities. For n copies of P₁ and m copies of P₂, n+m≥2, every shift from 0 through n+m+1 gives a dyadic. The checker deals with the 2173 remaining multisets below n+16m=256 by exact integer bitsets. Above that threshold use just the two main bands in every summand. Pick an arbitrary order of the pieces and switch a prefix from the low to the high band. Consecutive starting points rise by at most 2A=2048, and every sum interval has width 8(n+16m)≥2048. They cover the whole range from the sum of minima to the sum of maxima. Its excess exceeds n+m+1, which proves the shifted hits.

Nevertheless all of the following bare graph configurations with the indicated private V slots to a common z are dyadic-free.

* Three consecutive bivalents on a path, all of type 1.
* A vertex with three distinct bivalent neighbors, all of type 1.
* Two three-edge paths with the same ends and disjoint interiors. In cyclic order on the six-cycle, leave sites 0 and 3 unadorned, put type 1 at sites 1 and 4, and type 2 at sites 2 and 5.

The only cycles using z use exactly two slots. The first two graphs need avoidance at offsets one and two. In the six-cycle the same-arm distances are one and five, the cross distances two, three and four. The table gives all the required avoidances. In the second graph take just the star for the test, or add one pendant edge at each leaf to make it bivalent in the bare graph. In the six-cycle the opposite poles 0,3 have the direct price three, the two equal-type sums shifted by two or four, and the mixed sum shifted by two or three. Their through menu even hits every dyadic shift from zero through five, with the powers allowed to differ.

These masks can be realized by genuine **degree-relaxed** graphs. For either scale b=a or A put two common stems of total b/4 edges, split equally, between the terminals and two internal branch sites. Join the branch sites in parallel with one alternative per displayed band or isolated value. Subtract two for the outer leads and b/4 for the common stems. Thus if the band is [l,h], the shortest branch has length l−2−b/4. Mark h−l vertex-disjoint interior edges and at each keep the edge and insert a parallel two-edge path. The additional cycles are triangles. Finally put a single separate path of price max(S)−2 between the two terminals, making both exactly bivalent. These poles are 2-connected. The check enumerates all pairs of distinct parallel branches and all possible prices with the last separate path, and verifies internal dyadic exclusion. No nonterminal degree condition holds on the subdivisions. They are **not** examples of genuine ordinary poles or of a failure of (1). In particular additional interior comparisons could invalidate their masks.

Run python -B check_slot_signed.py for check_slot_signed.txt. These controls are exact only for the displayed configurations, ring comparisons and arithmetic. The general descent is a written adaptation of the cited proofs.

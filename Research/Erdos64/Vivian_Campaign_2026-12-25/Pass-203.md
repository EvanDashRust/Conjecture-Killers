# Pass 203 — minimum adjustable patches and the order-27 two-defect closure

December 26, 2026 UTC. Erdős #64 remains open. This pass complements the principal [arbitrary approach theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d22a4fd894625c0d70845e6211bc62e3a6626479/Research/Erdos64/work/astra63/arbitrary_gate.md) and [patch-on-link theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d22a4fd894625c0d70845e6211bc62e3a6626479/Research/Erdos64/work/astra63/patch_on_link.md). Those are conditional asymptotic deductions under the embedded-packing hypotheses, not a solution. We identify precisely the first triangle-free patches that can supply their bounded menu hypothesis. Separately, the order-27 auxiliary search is finished.

## 1. Patch monotonicity

Call a simple 2-connected graph adjustable if for each pair of distinct vertices the gcd of the differences of its simple path lengths is 1 or 2 (gcd zero when there is only one length). The existence of a small adjustable subgraph J in a possibly large 2-connected graph B implies an adjustable menu of diameter at most |J|-1 for every pair x,y of B. By the disjoint-link form of Menger's theorem there are vertex-disjoint paths from x,y to distinct first hits of J, disjoint from J before those hits; a terminal in J uses a trivial link. Concatenation with any selected path in J is simple. Fixed access lengths translate every price equally. This does not assert that all paths in B have the small diameter, only the chosen menu. Thus a 2-connected superset of an adjustable subgraph is adjustable, including in the absence of an order bound on the superset.

## 2. Exactly why theta patches are insufficient in triangle-free hosts

A theta consists of three internally disjoint u-v strands of respective lengths a≤b≤c. In general, for k≥3 parallel strands with lengths l_i, the following formulas test every pair (all lengths are physical edge counts):
* u,v: gcd of the differences of all l_i.
* Two sites on one strand i, including an endpoint but not both endpoints, separated by d with 1≤d<l_i: gcd of l_i+l_j-2d over j≠i. Equivalently gcd of one such value and all differences among the remaining lengths.
* Interior sites on different strands i,j, at distances x,y from u respectively: choose any remaining strand length z. The gcd is gcd(2z, l_i+z-2x, l_j+z-2y, and all remaining-strand differences from z). Indeed the valid routes are via u alone, v alone, or via u then v (or v then u) using one other strand. These four kinds give precisely the displayed gcd. For multiple remaining strands their pairwise price changes are the respective differences.

A simple theta without a triangle in a graph forbidding dyadic cycles cannot be adjustable. Proof:
* If a≥2 and the lengths repeat, all three equal gives zero endpoint gcd. If exactly two equal, choose an endpoint and a site one step along the unequal strand. The only two distinct possible prices differ by the sum of the unequal and repeated lengths minus two, at least three.
* If a≥2 and the lengths are distinct, when any is odd choose the smallest odd length z≥3 as the unused strand. For each of the other two strands of length l, choose the interior midpoint l/2 when l is even, and (l+z)/2 when l is odd (the latter length is strictly larger than z). Both corresponding differences are multiples of z, so the gcd is a multiple of z. When all are even, choose an unused length z≥4 and the two midpoints, giving gcd z. All these pairs are genuine interior sites.
* If a=1, b≥3, b odd, on the b strand choose d=(b+1)/2. One detour ties the direct segment; the other yields difference c-1≥3. If b even and b≥4, on the c strand choose 1≤d<c with c+1-2d divisible by b-1. Such d exists because b-1 is odd and c-1≥b-1. Both differences are divisible by b-1≥3.
* The only remaining simple case a=1,b=2 has a triangle; that triangle is already adjustable, so the theta is adjustable by monotonicity.

Thus the all-pairs gcd condition cannot be inferred merely from a bounded triangle-free theta, even a theta having a consecutive menu at its ends. Four or more strands can suffice, e.g. (2,3,4,7) or (4,5,6,7). For four distinct consecutive lengths t,t+1,t+2,t+3 with t not divisible by 3, the only complement pair with difference exceeding 2 is the extreme pair, difference 3; its gcd with 2t is 1. Every other case of the formulas has gcd 1 or 2. Choose t so that all six pair sums are nondyadic and triangle-free; t=4 is one example.

The parallel-strand formula was checked against literal simple path enumeration on all tested small assignments and against the theta classification on 1,220 dyadic-free simple triples (14 adjustable); 2,895 dyadic-free four-strand assignments, of which 663 adjustable, were classified within the recorded bounded length ranges.

## 3. The smallest triangle-free adjustable patches have exactly 9 vertices

In this section exclude triangles and all power-of-two cycles. Every simple 2-connected graph of cycle rank at least three has a 2-connected rank-three subgraph: start from a cycle and take two ears of an open-ear decomposition, including single-edge ears. Suppress all bivalent sites of this rank-three subgraph. The resulting loopless 2-connected multigraph has k branch vertices, k+2 edges, min degree at least three, hence 2≤k≤4. A loop at a branch would give an articulation of the original graph. The possibilities are four parallel edges, a triangle with two doubled edges sharing a vertex, K4, or a four-site double ladder (opposite doubled edges plus two single joining edges). These exhaust degree sequences and the 2-connected possibilities at k=2,3,4. All subdivided edges have positive integer lengths, of sum S=n+2 for order n.

Here is an arithmetic exclusion for n≤8 and classification at n=9, independently of the exhaustive assignment search:
* Four rails: every pair of lengths has sum at least 5. If the smallest is 1, S≥13; if it is 2, S≥11 with equality only (2,3,3,3). Otherwise S≥12. At n=9 the sole pattern is bad: along the length-two strand a unit segment has detours differing by exactly three.
* Doubled triangle: each doubled pair sums at least 5 and the singleton at least 1, so S≥11. Equality forces each pair to be (1,4) or (2,3), but a route choosing both shortest members and the singleton must have length at least five. Both pairs must be (2,3) and the singleton length one.
* Double ladder: each pair sums at least 5 and there are two joining edges, so S≥12.
* K4 subdivision: the four weighted triangles have total length 2S, each at least five, so S≥10. If S=10 all four triangles have length five, opposite edges have equal weights, and the three opposite-pair lengths a,b,c satisfy a+b+c=5. The two partitions (1,1,3) and (1,2,2) both give a four-cycle of length 4 or 8. For S=11, triangle lengths are either (5,5,5,7) or (5,5,6,6). In the first case each opposite pair differs by one, so the three pair sums are 3,3,5; leaving out a pair of sum three gives an octagon. In the second case precisely one opposite pair differs by one and the other two have equal lengths within the pair. The unique odd pair sum is at least three; cannot be three or seven (the complementary four-cycle has length eight or four), cannot be nine because the other pair sums total at least four. Hence it is five, and the other sums are two and four. These are the opposite pairs (2,3),(1,1),(2,2).

The doubled-triangle and K4 patterns at n=9 have every pair gcd 1 or 2, by the explicit physical path tables in the audit. Their cycle length sets are respectively {5,6,7} and {5,6,7,9}; neither contains a dyadic cycle. All possible additional simple edges in the order-nine rank-three graphs were tested, and every addition introduces a triangle or dyadic cycle. Therefore a 2-connected triangle-free dyadic-free graph on ≤8 sites cannot be adjustable (rank zero is impossible, rank one is a cycle, rank two is a theta). On nine sites exactly the two displayed isomorphism types are adjustable. In the subcubic case only the K4 pattern is possible.

As an independent finite check, all four kernels and all positive length assignments through order nine were enumerated; 20 labelled assignments survived at n=9: 12 K4, four doubled triangle, four four-rail (not adjustable). A second path-set dynamic program enumerated endpoint masks, independently returning the same classifications and exact cycle lengths.

## 4. Subcubic rank-four patches

A subcubic 2-connected rank-four graph has exactly six branch vertices after suppressing bivalents, a cubic loopless multigraph with nine edges. The generator enumerated every labelled loopless cubic multigraph on six vertices with multiplicities ≤2 and tested 2-connectivity. A triple edge would make a disconnected pair. There were 550 labelled 2-connected kernels and five unlabelled types, canonicalized by all six-site permutations. For each type enumerate positive integer strand lengths with sum n+3, removing only permutations of parallel edges. For order n≤16 this yields 309,002 assignments, of which 14,629 are simple triangle-free dyadic-free graphs. Of these 14,408 are adjustable.

| n | allowed assignments | adjustable |
|---:|---:|---:|
| 6–11 | 0 | 0 |
| 12 | 134 | 134 |
| 13 | 292 | 290 |
| 14 | 1,416 | 1,406 |
| 15 | 4,258 | 4,208 |
| 16 | 8,529 | 8,370 |

An independent weighted-kernel edge-simple-cycle enumeration, including two-edge multigraph cycles, reproduced all 309,002 assignment validity counts by checking the actual physical summed lengths. The endpoint-mask dynamic program independently replayed all 426 valid n=12,13 cases (zero mismatches). The larger-order menu classifications are direct physical DFS results, not independently replayed in full. The two n=13 counterassignments have a pair of branch sites with gcd 3. Consequently the twelve-site bound cannot be extended to arbitrary thirteen-site rank-four graphs.

It follows that **every triangle-free dyadic-free subcubic 2-connected graph of rank at least four and order at most 12 is adjustable**. Take a rank-four subgraph by ears; it has at most 12 sites and must have exactly 12, and monotonicity applies. This is a theorem about patches, not about the entire cubic host. These small patterns are now explicit sufficient inputs to the principal linked-patch theorem.

## 5. Implication for the linked weak-record obstruction

Under the full assumptions of the principal patch-on-link theorem, these constitute eligible bounded patch families: triangles, the two order-nine patterns, any subcubic rank-four 2-connected body of order at most twelve, and any bounded 2-connected enlargement of such a pattern. A proposed positive family of disjoint original approaches meeting two sites of such private bounded patches is excluded. In the subcubic triangle-free case a maximal disjoint selection thus permits removal of o(m) approaches/patch sites so no retained original approach meets such eligible patches twice in the residual graph. This retains the principal requirement that patches be outside A and C and miss all selected weak bodies. It does not assume that every private approach actually has an eligible patch; proving structural supply, particularly for long thin high-girth corridors, remains open.

## 6. Auxiliary order-27 closure

The two-defect ear-extension search initiated at [Pass 195](Pass-195.md) is completely exhausted for all terminal-maximal lengths b=23,24,25,26. These are physical simple path/chord/tripod extensions with both roots degree two, high-degree sites independent with cubic neighbors, capped 3-connectivity, and no C4/C8/C16. The order cap is 27; all previously saved stacks were resumed, no new root seed or pruning rule was substituted. Statistics below include earlier prefix calls:

| b | calls | leaves | physical pair tests | limited-mask audit tests |
|---:|---:|---:|---:|---:|
| 23 | 339,672 | 244,492 | 34,233,787 | 267,451 |
| 24 | 270,780 | 184,555 | 30,783,345 | 240,494 |
| 25 | 157,766 | 98,845 | 21,679,866 | 169,373 |
| 26 | 72,954 | 40,371 | 9,506,183 | 74,267 |

Total 841,172 calls, 568,263 leaves. All four pending stacks empty; no surviving candidate. Using the principal ordinary-link lower bound b≥23 (reported in [FiniteHandoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/e9c8a810e82907682c121c623170307b498304b1/Research/Erdos64/work/astra63/FiniteHandoff.md), not independently replayed through b=22 here), every auxiliary two-defect minimum of order ≤27 would appear in one of these four searches. **Conditional M≥28**, improving the conditional M≥26 of Pass 194. The independent M≥24 stays unchanged. M is separate from actual one-defect minimum N, and none of these claims settles the unrestricted conjecture.

The source, completed search rows, construction/audit code and finite patch results accompany this pass. No Lean or unrestricted proof claim.

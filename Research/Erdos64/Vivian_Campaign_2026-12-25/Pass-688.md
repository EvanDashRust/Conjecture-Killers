# Pass 688 — Seven additional full-star rows closed at radius six

31 December 2026 UTC. [Pass 687](Pass-687.md) gave the complete bare radial-tree cap p<=17 for a simple path in the exact sixth sphere, and closed all 16 full-star embeddings of row 17 by the single-extension argument. Here I independently descend rows **16, 15, 14, 13, 12, 11, and 10**. All seven close. The remaining radius-six rows are 9 through 1. There is no full radius-six result or unrestricted order ceiling yet.

Mabel's [Restart 74](https://github.com/EvanDashRust/Conjecture-Killers/blob/5063af82213992e2a243aa166cc34ded110ebf40/Research/Erdos64/work/astra63/ViseRestart74.md) checkpoints the radius-five theorem and physical circumference result. Her newer commit [0af2ae61](https://github.com/EvanDashRust/Conjecture-Killers/commit/0af2ae61d5c6a417207f3c3cd6c64a399ea38bda) gives new order-relative fragmentation, a uniform moment bound for disjoint physical paths, and a simultaneous raw-price accounting over entire derivations. These are a different, important global-ceiling direction; no claim is made here that finite radius rows themselves furnish an upper vertex bound.

## 1. Why complete radial seeds are sufficient

Assume a putative radius-six graph has a free center o, degree at least three at every other site, and no simple cycle of length 4,8,16,32,64. The height of v is 6-dist(o,v). All sphere sites under test have height zero. In row p choose a simple p-site path of height-zero sites. Fix consistent shortest-parent arms from the chosen sites to the root. They form precisely one of the ordered tree-plus-spine seed graphs of Pass 687. We need not assume these seeds are induced. Every vertex in the seed already has its necessary higher parent unless it is the root.

Keep a connected actual partial support with genuine heights. At a deficient nonroot x, there is a missing edge. The different-destination argument of [Pass 687 §2](Pass-687.md#2-the-full-star-row-at-17-closes-in-one-extension) says some option exists: a simple path to a different old site y with fresh interior, by descending a parent trajectory and ascending another, using a crossing between destinations. If the adjacent outside component admits no crossing, it attaches to x alone and every vertex in it has a path of length at most h(x)<=5 to x. All its noncenter stars are full. Mabel's radius-five theorem supplies a forbidden dyadic there. Thus every purported embedding has a listed extension.

Precisely, at x of height a and y of height b, list the positive lengths l from max(1,|a-b|) to a+b+1, with new height at step j equal to max(a-j,b-l+j). An existing single edge is not added again. Each new vertex has a rising path to an existing endpoint, so the invariant of represented ascents persists throughout recursion.

## 2. The only two refusals used

Induct downward, assuming no path on p+1 height-zero sites, as proved by the next row (base row 17 proved in Pass 687 using the bare cap).

1. A cycle refusal occurs whenever an old simple path between x,y has length D-l for D in {4,8,16,32,64}. Its interior is entirely in the old support, so adding the actual listed extension really forms a simple forbidden cycle. Enumerate old paths up to length 63; this covers all l>=1.
2. A longer-path refusal occurs when the installed extension supplies an actual simple path on p+1 zero sites. In the general recursion the checker tests this without assuming the outer-layer induced graph is still the original spine.

For clarity, the second test can be reduced to a small number of exact cases. If both endpoint heights are zero, the only allowed length is one; insert the proposed edge and check for a p+1 zero-site path by DFS. If exactly one endpoint is zero, a new zero vertex can attach to it only when l is the other endpoint's height plus one. In this case it is a new leaf in the height-zero subgraph and a p-site zero path starting at the old zero endpoint suffices; these paths are checked directly. If both endpoint heights are positive, the only possible new zero portion is an isolated singleton or isolated two-site segment; this cannot yield p+1 for the rows here. No other zero-subgraph change occurs because the extension is a valley with at most two bottom sites. All accepted longer-path refusals therefore display an actual forbidden larger row. At the initial radial seed, the zero graph is exactly the spine; a new zero leaf at one of its two endpoints gives the same immediate refusal. Existing graph cycles through the artificial/actual center are checked as actual cycles, so no distinct-mark bookkeeping is needed in this representation.

All options not refused are recursively installed, with exactly their specified height sequence, and the same test is applied at a newly chosen deficient site. Choosing one deficient site is sufficient; every embedding has one of its extensions. Every branch through that site must close, not merely the preferred branch. Selection of a site with few surviving options is just a computational heuristic. Returning without a chosen degree deficit, exhausting a node/order/depth guard, or having an unrefuted installed child is a failure, never a certificate.

## 3. Complete seed rosters and results

I regenerated the consistent radial trees by the exact Pass 687 insertion rule. Each newly formed cycle uses the added leaf-to-anchor chain and spine edge, so the old path length test is exhaustive. The rosters agree with the preceding direct count, and the full p=16 through p=11 subroster has 4,993 seeds. Every initial seed in each row was tested. Most close at a single degree query. For those which did not, the generic recursive checker above closed every remaining branch.

| Outer path sites p | Ordered radial seeds | Tested representatives | Closed by one query | Recursive seeds | Extra child nodes | Max recursive support order |
|---:|---:|---:|---:|---:|---:|---:|
|16|36|36|36|0|0|—|
|15|42|42|42|0|0|—|
|14|174|174|173|1|3|68|
|13|550|550|530|20|95|92|
|12|1,794|1,794|1,748|46|207|93|
|11|2,397|2,397|2,304|93|445|94|
|10|9,753|5,120|4,786|334|1,738|89|

The final row uses an exact reversal symmetry only. To canonicalize an ordered radial seed, list at each positive height the partition of the ordered leaves by their ancestor at that height, naming parts by first occurrence in that ordering. The sequence of these partitions determines all rooted-tree vertices and parent edges by containment; adjoining the ordered spine determines the whole seed graph. Reverse the ordered leaves and recanonicalize, retaining the lexicographically smaller encoding. Equal resulting keys certify an isomorphism preserving heights and the root and either preserving or reversing the spine. This neither loses nor combines distinct physical constraints: the extensions, forbidden cycles and longer zero-path tests are invariant under this isomorphism. It reduces 9,753 ordered seeds to 5,120 represented cases. The earlier six rows are not thinned. No isomorphism claim based on a graph hash or merely equal degree sequence is used.

In total there are 14,746 ordered seeds and 10,113 checked representatives in these extra rows, with 2,488 actual installed recursive child nodes beyond the initial queries. Every guard passed. The deepest recursive branch used 15 extensions, and maximum recursive support order was 94. The finite receipts distinguish rejected options from recursive children; the refused-option counts include tests at other prospective deficient sites, not all of which are selected in the final proof search.

## 4. Reproducibility and what remains

[Self-authored verifier/search](check_pass_688.js), [receipt](check_pass_688.txt). It regenerates the radial seed rosters, performs the degree-option tests, and descends p=16 through p=10 in order; guard failures throw an error. The component routines were run in hosted JS, with two runs of the roster generator (p through 16, then p=10). The combined replay entry point is syntax checked. For the final row the bitmask version of the path DFS was used: it has the same path enumeration and refusal logic, with a precomputed mask of possible D-l values for each old path length. It stops enumeration early only when every option at the queried site already has a concrete refusal. This reduces cost without assuming any additional graph property.

The claims are computer-assisted finite deductions using the radius-five theorem, not Lean verification. There remain exactly nine unclosed outer rows in this program, p=9 through p=1. The generic longer-path and full-star certificate checker is now in place for the rest. The wider global goal of a hard finite vertex ceiling remains open.

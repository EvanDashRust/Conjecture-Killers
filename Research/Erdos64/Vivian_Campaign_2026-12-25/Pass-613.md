# Pass 613 — A quarter-square physical path bound, explicit low-band volume, and a one-exception short-return test

31 December 2026 UTC. The first result is an elementary geometric refinement of the actual vine argument. The threshold-41 consequences also use Mabel's computer-assisted two-defect circumference screen through 40, not independently fully replayed here. The resulting smaller bounds are for **restricted comparisons**, not an unrestricted counterexample-order ceiling.

## 1. Quarter-square bound for a 2-connected block

A finite simple 2-connected graph of circumference c has every simple path of length at most floor(c²/4). Here is a direct refinement of the [vine construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2e3901a5794cd3dfc62291101ffae0d6a53a0e/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits), which gave c².

For a simple path R=(0,...,d), choose the bypass E_1 from index 0 reaching the furthest possible index y_1. While y_i<d choose the bypass E_(i+1) from x_(i+1)<y_i with the furthest possible right end. A bypass has its open interior off R and uses no R edge; deleting an internal R vertex in the 2-connected block supplies one strictly spanning that vertex. Greediness gives increasing right ends, x_2>0 and y_(i-1)<=x_(i+1)<y_i. Any intersection of two bypass interiors would give a bypass from the earlier left end to the later right end, violating maximality. These are genuine internally disjoint paths.

As in the cited construction, the bypasses together with the intervening portions of R form a simple cycle C with length l<=c. The omitted intervals J_i=[x_(i+1),y_i] of R, i=1,...,r=m-1, are r positive-length rungs between its two arcs from 0 to d. In the two rail orders the tips occur monotonically in the same weak order. Only consecutive rungs can share a tip, on at most one rail. Let a_i be the length of J_i. Put u_i equal to the **sum** of distances along the two chosen rails of C from 0 to its two tips. The tips are internal on both rails, so
```
             2 <= u_1 < ... < u_r <= l-2 ,       r <= l-3 .
```
Strict increase follows because between corresponding tips of consecutive rungs one rail uses the positive-length bypass E_(i+1), and the other uses a possibly empty R segment. When there are no rungs the original path is part of a cycle and d<=c-1.

One rung plus either arc of C gives two actual simple cycles of lengths a_i+u_i and a_i+l-u_i. Two rungs i<j and the intervening rail segments give a real simple cycle of length a_i+a_j+u_j-u_i. This remains simple if consecutive rungs share a tip, because the other rail segment is nonempty. Consequently
```
          a_i <= c-ceil(l/2),
          a_i+a_j <= c-(j-i) .
```
The full vine cycle contains at least r+1 bypass edges not in R, so d <= l-r-1+sum_i a_i. Pair the extreme rungs (first and last, second and penultimate, etc.). If r=2t, the total paired distance is at least t². If r=2t+1, the total is at least t(t+1), leaving the middle rung with its one-rung bound. Thus respectively
```
 d <= l-1 + t(c-2)-t²,
 d <= floor(l/2)+c-2 + t(c-3)-t² .
```
Use l<=c, t<=floor((l-3)/2) in the even case and t<=floor((l-4)/2) in the odd case. The right sides are increasing through their permitted t ranges. At c=2h the two bounds are at most h²-1 and h², respectively; at c=2h+1 they are at most h²+h and h²+h-1. Cases with no permitted t are omitted, and d<=c-1 when r=0. This proves the quarter-square bound. It uses no minimum-degree or dyadic assumption and no arbitrary rearrangement of weighted rungs.

## 2. Finite dyadic-free improvement at circumference 40

All of the cycle lengths in §1 must avoid powers of two. In a dyadic-free block of circumference at most 40, l ranges over 3...40 except 4,8,16,32. At each integer u in [2,l-2], use variable a_u=0 if no rung has that coordinate, else its positive integer length. For a present rung require
```
a_u+u <= 40, a_u+l-u <=40, neither a power of two.
```
For two present rungs at u<v require a_u+a_v+v-u<=40 and not a power of two. Each is a *physical* cycle restriction. We have
```
                         d <= l-1 + sum_u max(0,a_u-1).
```
We use an explicit disjoint grouping of all the u positions, of sizes one, two or three, separately for each l. In each group independently maximize its total gain over integer choices a=0,...,40 with the single-rung and within-group pair tests. Ignore constraints between groups, so this gives a rigorous upper bound. The groupings were found by a noncrossing partition dynamic program maximizing the reduction from individual coordinate maxima; the optimization need not be trusted for validity of any bound. [Independent verifier and literal partitions](check_pass613.js) replay every local assignment without optimization, check each partition covers each coordinate exactly once, check all 34 l rows, and add the independently computed group maxima. The largest resulting bound is 394 (l=39). Near the top the l=33,34,35,36,37,38,39,40 bounds are 377,382,386,390,393,393,394,392, respectively. No actual graph realization of an extremal grouped assignment is asserted. Thus in every dyadic-free nonbridge block of circumference <=40 we can use **P=394**, instead of 1600. The bound P=400 follows symbolically from §1 without any finite check.

## 3. Revised bounded-apex comparison licenses

Retain the hypotheses and minimality conventions of [Pass 611](Pass-611.md). Every use of P in its Sections 2–5 and the short-returns addendum is just a bound on an actual simple path in a nonbridge block of the base after removing the apex. The vine refinement therefore applies everywhere, including the forbidden-apex-cycle construction in the addendum. At L=41 use
```
 P=394, X=3^(P+1), T=P²+8P+22,
 A=1+4X(1+3X), B=1+4X(1+20TX).
```
The same block and DFS proofs give the new A and B in place of A'_41 and B'_41. The sharper A is a 379-digit integer (leading 1.011515342770612 times 10^378), rather than 1,529 digits. B has 385 digits instead of 1,537. The unrestricted minimum would be at most 2A−1 **if** an apex one-defect witness at this threshold existed. No search to A or B has been performed. For other fixed L the elementary choice P=floor((L−1)²/4) can likewise be used in the general comparison with its original ordinary-margin and unit-pair inputs.

The base of the degree-minimal folded witness from the Pass 611 addendum has every simple path of length at most 3P+2, since it crosses at most the root block, two end blocks and two bridges. A dyadic through its apex has length <=3P+4=1186, hence at most **1024**. This replaces the prior 4096. A direct common-neighbor return of length two is also allowed. For disjoint full connected small-circumference sides off the same set K of actual labels, if N>A and |K|<N, projection by each of the ten powers 2,4,...,1024 gives at most 2|K| edges, hence at most 20|K| such sides (previously 24|K|). Parallel equal-price paths form a real doubled-power cycle, and every projected dyadic lifts to a real dyadic cycle. Here N is the one-defect minimum, including infinity.

## 4. Explicit volume and path control in the low-band base itself

Let W be any finite simple dyadic-free graph of circumference <=40. Write d_0 for its vertices of degree at most two that are not cut vertices (include isolated vertices), d_c for its cut vertices of degree at most two, and d=d_0+d_c. No order or maximum-degree hypothesis. Use the [two-defect floor](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2e3901a5794cd3dfc62291101ffae0d6a53a0e/Research/Erdos64/work/astra63/paid_extended.md). Every subgraph of W is 2-degenerate, since a nonempty subgraph of min degree three would contradict that screen. Every nonbridge block B has at least three low block-degree vertices.

For a nonbridge B let a_B count its actual cut vertices (whether low or high in B) and its noncut low vertices. Other vertices are full in B; a_B>=3. The DFS level and 2-degenerate component count of Pass 611 §2 gives |B|<=a_B X. Explicitly each connected remaining full group must meet the accumulated labels; a 2-degenerate vertex in the graph of all remaining groups and their label incidences lies among labels, removes at most two groups, and permits repeating. In a DFS from the initial exceptional set, each next-level root corresponds to a distinct such group. Each level triples the accumulated count at most; by §§1–2 the depth is at most P+1 levels.

Here is the block-tree charge, which avoids multiplying the block order bound by the number of marked cut incidences without accounting for them. In a connected W with at least two blocks, use the block-cut incidence tree containing the block nodes and the cut-vertex nodes. Write b_1 for bridge leaves, n_1,n_2 for nonbridge block nodes of tree degree one and two, and l=b_1+n_1 for the number of tree leaves. Each bridge leaf has a degree-one noncut vertex. A nonbridge leaf needs at least two low noncut sites, and every degree-two nonbridge block needs at least one, by the three-low-site screen. Thus d_0>=b_1+2n_1+n_2, and l<=d_0. Noncut low sites of nonbridge blocks total d_0-b_1. The standard tree identity says the sum of (degree-2) over branching nodes is l-2. At a branching node its degree is at most three times that excess. Hence
```
 sum_(nonbridge B) deg_tree(B) <= n_1+2n_2+3(l-2),
 sum_(nonbridge B) a_B <= d_0-b_1+n_1+2n_2+3(l-2) <= 3d_0-6.
```
In particular there are at most d_0-2 nonbridge blocks. Bound the cut-node count C_cut: branching cut nodes number at most l-2; a degree-two cut node incident to two bridge blocks is a low cut vertex; every other degree-two cut node is counted by at least one nonbridge incidence. Therefore
```
 C_cut <= l-2+d_c+sum_(nonbridge B)deg_tree(B) <= d_c+4d_0-8.
 number of blocks = C_cut+1+sum_(cut branches)(degree-2) <= d_c+5d_0-9.
```
Sum |B|-1 over the blocks and add one to count every actual site once. For the single-block and isolated-vertex cases use the direct bound. Adding over components gives
```
                     |W| <= (3X+6)d_0 + d_c .
```
Also every path in a connected W has length <=(P+5)d, by charging at most P per nonbridge block and one per bridge. (For a single block or isolated vertex the claim is immediate.) These are explicit bounds with no global order condition.

A sharper small-defect class follows: if a nonempty connected W has d<=3, it is a tree on at most four vertices, or one nonbridge block with at most three single pendant edges. Indeed in the multiple-block nonforest case the displayed exceptional budget forces d_0=3,d_c=0, exactly one nonbridge block B, and a_B=3. If B has p cut sites, there are exactly p bridge-leaf vertices outside B. Every cut of B has at least one bridge branch, and each such branch needs a leaf; equality forbids branching beyond B or any extra branches at a cut. No degree-two cut sites remain outside B, so each branch is a single bridge. The tree case is the ordinary degree sum. Thus
```
                       |W|<=3X+3, every path <=P+2=396.
```

## 5. One exceptional entrance in the short-return test

Let W be a nonempty connected induced physical side off K, with circumference <=40. All of its vertices have degree at least three counting their real edges to K **except at one designated site x**, which is allowed arbitrary degree. If any vertex sees two distinct labels K we already have a length-two return with interior in W. Otherwise fold its K incidences to a new single apex z, with no duplicates. Count the marked vertices.

If there are at least three marks, z is full. In the nontrivial base the only possible degree below two is x if unmarked and a leaf. Prune that leaf; its full neighbor loses just one edge, so a graph of minimum degree two with at most one bivalent remains. If no pruning is needed this already holds. Choose a vertex/edge-minimal nonempty one-defect subgraph **ignoring dyadic avoidance at z**. It must contain z by the base screen. The degree-only minimality and base screen give the exact bounded structure of Pass 611 Sections 2,3,5 with P=394. If it has no dyadic cycle, N<=A. Otherwise a dyadic through z opens to a real power-length return between distinct original K labels, of length <=1024, entirely in W except the labels. Identical labels would give a real forbidden cycle in the original host. If instead there were at most two marked vertices then W has at most three vertices of degree <=2 (the marks and x), and §4 yields its small-class bound.

Hence, assuming N>A, a side with an arbitrary exceptional entrance has a private power return of length <=1024 **or** has order <=3X+3 and longest path <=396. A collection of disjoint such sides exceeding either cutoff costs at most 20|K| sides for |K|<N, by the same exact physical projections. This also bounds the rooted tests with dyadic-free folded apex in [Mabel's effective-apex procedure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2e3901a5794cd3dfc62291101ffae0d6a53a0e/Research/Erdos64/work/astra63/effective_apex_test.md), in the output version permitting an unrestricted counterexample instead of an aperture-specific answer: if N>A no such test has marked diameter >396. At least three marks would produce a small one-defect witness by the preceding pruning; at most two marks uses §4. This does not require the qualitative marked-limit termination argument for that threshold. Wedge at a bivalent supplies the unrestricted witness but need not preserve a specified one-apex condition.

## 6. Bare bridge chains cannot be the surviving large low-band volume

Now W=G-K for a finite simple dyadic-free G full at every vertex outside K, with W circumference <=40 and k=|K|<N. All noncut low vertices of W that see at least two labels are counted by projecting their actual private length-two paths between two distinct labels, at most 2k. This also counts any other outside vertex with multiple labels. All remaining noncut low vertices are trivalent in G, with precisely two base edges and one actual label edge.

Low cut vertices are exactly degree-two sites on two bridges. Their induced runs in W are disjoint paths. In each run group consecutive sites into disjoint triples, leaving at most two per run. Each endpoint of a triple has a label, necessarily different from the label at the other endpoint (else a real 4-cycle). The triples yield actual length-four returns with disjoint interiors; their projection is simple, dyadic-free and 2-degenerate, so at most 2k triples. This is the projection mechanism of [Pass 234](Pass-234.md), now combined with a bounded-circumference nonforest charge.

To bound the number t of runs, contract each bridgeless connected component of W to one node; the bridges form a tree in each nontrivial quotient component. In this tree, low-cut vertices are exactly the degree-two singleton nodes. Let b be the number of nonsingleton nodes, s the number of singleton leaves and h the number of singleton branching nodes. There are at most b+s leaves and h<=b+s-2 when the tree has an edge. Suppress every degree-two singleton: a run corresponds to an edge of the resulting tree, so t<=b+s+h-1<=2(b+s)-3. There are no runs for an isolated quotient node. In the multiple-block case b<=number of nonbridge blocks<=d_0-2 and s<=d_0; forests have b=0. Thus t<=4d_0 after summing over components. We obtain
```
                d_c <= 6k + 8d_0,
                |W| <= 6k + (3X+14)d_0.
```
In particular if r is the number of genuine noncut trivalent one-mark base sites just described, d_0<=r+2k and
```
                |W| <= (3X+14)r + (6X+34)k .
```
Thus large low-circumference remainders with a vanishing label fraction require a positive proportional population of those actual marked noncut vertices. An arbitrarily long mass consisting predominantly of bare degree-two bridge chains cannot escape by itself. This is an explicit finite reduction with no degree integrability assumption, but such trivalent marks in nonbridge blocks remain unclosed; W is also not known to have circumference <=40 after deleting a small K in the unrestricted problem.

## 7. Independent controls and collaborator reports

[Verifier](check_pass613.js) checks the 34 position partitions (349 groups, 1,106,549 assignments) yielding P=394. On all labeled simple connected graphs through six sites meeting the necessary three-low-sites-in-each-nonbridge test: 11,404 graphs, 8,397 multiple-block checks, 3,641 at most three low sites, 1,441 forests; all block, pendant and run charge tests passed. This is a control on the finite combinatorial equalities, not an independent replay of the circumference-40 screen. Integer bounds evaluated exactly.

Mabel's new [all expanding minor candidate](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2e3901a5794cd3dfc62291101ffae0d6a53a0e/Research/Erdos64/work/astra63/all_expansion_minors.md) goes beyond Pass 612: all dense ordinary minor models of >=cM in a qualified opening, without bounded total model volume, are proposed excluded. Its bounded-radius, price-cap, sparse-aperture and dense-return steps are written and still require adversarial verification. It gives pathwidth o(M) on ordinary minors of order O(M), not ambient cut lifting or a theorem that large treewidth forces such a minor. Her [cube comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2e3901a5794cd3dfc62291101ffae0d6a53a0e/Research/Erdos64/work/astra63/cube_terminal_barrier.md) rules out the analogous linear subdivision inference. Her [effective apex test](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2e3901a5794cd3dfc62291101ffae0d6a53a0e/Research/Erdos64/work/astra63/effective_apex_test.md) gives written terminating finite tests at arbitrary fixed L, not evaluated. The newer [half-prefix exclusion and local cap prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/809ddee9fd50255c3f6f2f44852a2f8366fa72d2/Research/Erdos64/work/astra63/local_price_inside_caps.md) force linearly many bare edges on a single internal logical circuit in each typical large cap, uniformly for actual selected subtemplates; no closure of superlinear prices or unrestricted M has been claimed. Clarence 83e99751 and Eastern 55ced8de unchanged. **OPEN**: no actual unrestricted ceiling, proof, or counterexample.

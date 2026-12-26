# Pass 185 — exact terminal clustering, vertex-compression scans, and a wider fast-descent regime

Dec 26, 2026 UTC. Unrestricted Erdős #64 remains open; no Lean certification. The first part supplies exact constraints directly in an actual least graph. The last part extends the principal branch's written hanging-descent argument under its stated dependencies.

## 1. Terminal-cluster comparison, directly at the finite minimum

Let H be the least-order finite simple dyadic-free graph of minimum degree at least three except possibly one bivalent, of order N. Take a set U of k>=2 vertices pairwise at distance at least three in H. Thus U is independent and its neighbor sets S_u are pairwise disjoint. Remove U, obtaining the physical dyadic-free residual Q, and let S be the disjoint union of the old neighbor sets. Each site of S has lost exactly one edge. There is no assumption that S itself has distance-separated sites. If the genuine defect q is in Q, its old degree is restored by the construction below, including if it belongs to S.

Choose r<k, and assign every terminal of S exactly one of r hub colors, all colors nonempty. Join it by one edge to the new vertex for its color. Require all color class sizes at least three, except one may be two if q was removed (or there was no old defect). The new graph is simple since all hubs are fresh and a terminal has only one new edge. Each old vertex's degree is restored, all hubs have the stated degree, and the order is N-k+r<N. Thus **every valid compression into fewer hubs must contain a dyadic**. In contrast the original assignment by S_u with k hubs reconstructs H and is target-free.

The exact physical obstruction is the following family of terminal matchings. For a nonempty matching M on any even subset of S, call it hazardous if there is a matching K on the same support, with M+K connected as an alternating multigraph, and actually mutually vertex-disjoint simple Q paths realizing K, of total internal price d with
```
                         d+2|M| a dyadic.
```
If two terminals are adjacent in Q, the corresponding old path may have length one. A color assignment has a dyadic iff some hazardous M has the endpoints of each pair co-colored, with **distinct** colors on its distinct pairs.

Proof. Any new dyadic visits at least one fresh hub. At a visited hub, its two incident cycle edges specify a pair of distinct original terminals of its own color. A simple cycle visits each hub once, so all these pairs use different colors. Removing the hub edges leaves an actual mutually vertex-disjoint Q path family; M+K is one connected alternating circuit, and the lengths add as stated. Conversely any such hazardous family and matching with the color condition concatenate with the hub edges into one simple dyadic. Distinctness of colors rules out revisiting a hub; the path family is disjoint on physical vertices. Other S sites internal to one of the paths remain ordinary distinct vertices; their spokes are unused and do not require the interior-terminal mask of the earlier vertex-*identification* rule. This is an exact rule, not pairwise shortest paths alone.

Encode a partition by equivalence variables z_ab (same hub color), imposing transitivity, class-size constraints and at most r classes. Each hazardous matching forbids
```
 (all z_ab=1 for pairs in M) AND
 (the colors of these pairs are all distinct).
```
Equivalently an avoidance clause is the OR of negated pair-equivalences, or the OR of equalities between one representative from each of two different pairs. In particular a hazardous singleton pair is exactly a D-2 path between the two sites, giving an ordinary conflict edge in the coloring problem. Multi-pair hazards are essential, even if all singleton conflicts are absent.

### Counting consequence with prescribed class capacities

Let t=|S| and choose capacities s_1,...,s_r, sum t, satisfying the degree rule. Use a uniform labeled assignment with those capacities. For fixed hazardous matching of m pairs, its probability of causing a cycle is exactly
```
           (1/(t)_{2m}) * sum_{injective phi:[m]->[r]}
                                   product_i (s_{phi(i)})_2 .
```
Here (a)_b is the falling factorial. Indeed assign the two endpoints of each matched pair to its chosen distinct hub class, then count unconstrained assignments of the remaining t-2m terminals with the remaining capacities. For any r<k the sum of these probabilities over distinct physical hazardous M must be >=1 in a least H, because every admissible coloring is blocked. For cubic deleted centers with k>=2 one convenient capacity choice has r=k-1, one hub of size 6 and k-2 hubs of size 3. This gives a quantitative necessary supply of disjoint families, not a proof that it fails in an actual finite minimum.

In particular the model is not merely identifying old centers (whose original neighbor groups would be merged whole): the terminals can be reassigned individually. It applies directly to a finite least graph without needing any prior safe wedge suppression.

### Topology/price control
TerminalClusterControl.js independently checks matching hazards against literal hub construction on 200 dyadic-free physical path-based graphs, including bounded extra chords and 6 or 8 actual terminals. These are synthetic topology controls, not claimed to meet all minimum-host degree or center-removal premises. 5,061 hazardous matching patterns, 39,305 capacity assignments, 53,785 disjoint path-family tests, 7,163 path masks, 39,173 predicted and actual hazards exactly equal, and all 5,061 prescribed-capacity probability counts agree with exhaustive assignments.

## 2. New strict-replacement searches based on deletion and hub recoloring

Use the 618 distinct old cubic shapes from the 863 verified wedge certificates. The following tests **do not** automatically count creation of one new defect as success; every accepted final substitute would have full minimum degree at least three, fewer physical vertices, preserve the stub partition and have actual all-scale connected-price inclusion of Pass 178. Thus an accepted map could be used even if a genuine defect lies elsewhere in the host.

### (a) Remove an unmarked cubic center, arbitrary edge-add-only repair

For each unmarked cubic vertex u in P, delete it and its incident three edges. Its three distinct neighbors become bivalent. To restore full min degree by adding any collection of edges on the remaining old vertices, one may restrict to inclusion-minimal edge covers of the three deficits. Every selected edge must cover a deficit not otherwise covered, so at most three edges suffice. No port reattachment is allowed in this particular search.

If a final cover gives a target-free, connected-price-safe substitute, every **individual** added edge must already be safe in the intermediate graph (adding further edges cannot remove an existing path family or cycle). For each edge candidate incident to a deficit:
- A simple path of length D-1 between its ends in the deleted graph rules out the edge by the internally created dyadic.
- A newly shortened boundary distance (computable from the two possible zero-free edge traversals using actual shortest distances) rules out connected-price/raw inclusion; any such shorter walk gives a shorter simple path. Adding further edges cannot fix this.
- Otherwise literally enumerate physical disjoint matching families of the one-edge graph and test connected-price inclusion against the old P. Collect the surviving edges.

Enumerate all minimal covers of the three deficits from that collection; build and check the actual full-degree graph, its internal cycles and connected-price inclusion. This is complete for the specified operation on every processed shape, even when individually safe edges interact badly. In particular it covers a safe-suppression-plus-repair case and also three separate repairs without any wedge shortcut.

All 618 saved shapes were processed in three time-capped passes, resuming at the first unfinished shape and completing the final shape. Counters per pass in Pass185Results.json; one partial boundary shape can be repeated, so do not add the counters as distinct objects. First run 520 completed shapes (plus partial), resumed at 520 and finished 97 more (plus partial), last shape completed. First stage visited 6,529 centers, 120,826 candidate edges, 2,735 exact individual tests, 1,691 safe individual edges; only 21 centers coverable, 21 final covers, 19 internal dyadics and two connected-price failures. Second visited 1,536 centers, 32,224 candidates, 598 exact individual tests, 292 safe individual edges, seven covers all internal dyadics. Final shape 19 centers, 480 candidates, four safe individual edges, zero full covers. **No full-degree strict replacement** from this operation in this exact finite library. A complete target-free repair might require other edits, port rewiring or a different fragment.

### (b) Three separated cubic centers, compressed into two fresh hubs

Enumerate triples of unmarked centers at pairwise distance >=3, so no shared neighbors. Delete them, leaving nine distinct bivalent sites with all remaining vertices/stubs unchanged. Assign the nine sites to two fresh hubs of sizes between three and six inclusive; the result loses one vertex without introducing a defect. This is terminal clustering with capacity choices 3/6 and 4/5.

For each terminal pair use the exact D-2 conflict or a shortened old boundary-root distance through the proposed common two-edge hub path. Both are necessary conflicts for any admissible co-coloring. Thus only bipartite conflict graphs need full testing. Enumerate their component color flips up to global color swap, respect capacities, and literally check the resulting physical graph and all connected prices.

Complete finite scan of all 618 library shapes: 32,596 separated internal center triples; 295,970 cycle conflicts and 407,547 additional distance conflicts; 32,578 conflict graphs nonbipartite; 42 admissible color assignments over the remaining triples, 34 internal dyadics, eight exact boundary comparisons, no connected-safe substitute. This is a genuine negative test beyond pair identification and simple edge contraction; not a universal prohibitive theorem.

### (c) Two separated centers, one existing and one fresh hub

Delete two unmarked centers at distance>=3 (six distinct bivalent neighbors). Take any old surviving nondeficit vertex w. Assign one to three of the six terminals to w via a new edge, the remaining terminals to one fresh hub of degree at least three. This decreases order one, allows degree gain at w, and repairs all deficits. Filter each new edge to w by absence of a D-1 path and no shorter boundary distances; for the fresh hub apply the same D-2 and boundary pair conflicts. Then enumerate subsets and test the final physical graph. No assignment of a terminal to a preexisting adjacent w is counted (would duplicate its edge).

Complete finite scan of all 618 shapes: 29,779 center pairs, 353,430 possible w choices, 128,655 cycle and 96,737 distance pair conflicts, 1,144,127 proposed individual edges to w rejected by cycle and 713,676 by boundary distance; 70 assignments survived these filters, 52 internal dyadics and 18 exact price failures. Zero connected-safe strict maps.

These searches preserve the previous 241 full-degree and 863 one-defect replacement maps. They do not establish unavoidable occurrence of any fragment. More general graph replacement need not have the topology of one of these simple operations.

## 3. Variable access exponent for the large-hanging descent

The principal branch's [large hanging](https://github.com/EvanDashRust/Conjecture-Killers/blob/7d53de27fd58011ba64ca5624abc986b974873b7/Research/Erdos64/work/astra63/large_hanging.md) result uses maximum first-hit price M, original access length ell, and the fast regime M>=10(1+ell)^(4/3). It obtains an accessible weak pole at scale D with cost <=D^(4/5), outside a negligible family. The linked obstruction still does not supply this fast regime at each private approach.

There is a flexible exponent version under the same stated graph/sumset inputs. Fix any alpha with 1<alpha<2-1/1000. Then in its fast condition replace 4/3 by alpha:
```
                       M>=10(1+ell)^alpha,   M -> infinity.
```
The same descent/count gives, except for o(m) records, actual weak descendants with individual folds successful, labels on A∩C, and access at most D^(1/alpha+epsilon) for any fixed epsilon>0 with exponent <1. The scales D diverge. This extends the fast regime down to any fixed polynomially superlinear growth, or for stronger hypotheses gives access exponent arbitrarily close to one-half. No claim for a threshold only logarithmically superlinear is made.

### First, the third-arm price cap

The variable-menu three-tip count of [variable projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/7d53de27fd58011ba64ca5624abc986b974873b7/Research/Erdos64/work/astra63/variable_projection.md) quotes [source reserves](https://github.com/EvanDashRust/Conjecture-Killers/blob/7d53de27fd58011ba64ca5624abc986b974873b7/Research/Erdos64/work/astra63/source_reserves.md#the-third-arm-may-cost-od32) with third prices O(D^(3/2)). That numerical cap can be replaced by O(D^alpha) for any such fixed alpha. In the same scale argument the large bin length is W asymptotic to D^(2-1/1000), with kD about D^2/polylog(D). Every use of the old 3/2 bound is o(W) for the large-bin turns, long-type/nested/disjoint-hull ending costs or o(D^2/polylog^c(D)) for the two ending accesses in local dispersion. Both hold at alpha<2-1/1000. More precisely, the many-ladder starting cost O(q(W+D^alpha)+D^2) is negligible against qkD at the same thresholds, the single or two outer turns add o(W), and dispersion's O(D^alpha+D^2 D^(-5/144)) remains o(D^2/polylog^c(D)) for each fixed c. The grid itself only uses the genuine main passage menu (unchanged polylog width). The price/order reversals and local inner-bin overlay require only the same lower sum condition on the alternative third prices, not the old 3/2 upper bound. Thus the original numerical estimates and summability survive the substitution under the cited graph inputs. We conservatively keep the original large-bin exponent; we do not assert the critical endpoint alpha=2.

### Then modify the actual block descent

At a visited block let c(B)=max(1,circumference), l=1+ell+sum previous c, T=l+c(B). Descend to a child of largest remaining maximum if it exceeds T^alpha, otherwise stop. All visited blocks have M(B)>l^alpha. With F=sum all visited circumferences, the original largest-child argument gives
```
        M <= 1+F^2+(1+ell+F)^alpha .
```
Set x=1+ell. Since alpha<=2 and F>=1, the convexity estimate is
```
 1+F^2+(x+F)^alpha <= 1+F^2+2 x^alpha+2 F^alpha
                       <= 1+3F^2+M/5 .
```
Thus F>=sqrt(M)/3 for all sufficiently large M (in fact a better constant works). Hence T>=c sqrt(M). The stopping maximum diverges by the same bounded-l or growing-l alternatives as the original proof. At a successful individual fold, the larger body arm maximum exceeds l^alpha; D its dyadic floor satisfies 2D>l^alpha, so actual access <=l<(2D)^(1/alpha), giving the stated exponent with slack.

At a failed fold, its physical opening power P0<=c(B)^2+2T^alpha, hence T is at least a constant times sqrt(P0). Use the same entire prefix bare core from the original joint x through the visited blocks to either actual opening label contact. It has bare order >=F/2, and all paths in its private-body region have length O((1+M)^3) by the existing block count (not the length of just the maximum chosen arm). Grouping by dyadic M gives only O(m M^(-1/2) log^12(2M)) poor core records per scale, summable in the diverging tail. Our Pass 184 small-menu numerical improvement can optionally reduce the logarithm, but is not needed here. The translated short menu, fixed original access, and final label route lie on real supports. The full main maximum b dominates T and sqrt(M), so the menu width remains polylogarithmic in b.

For the third contact, approach the maximum main passage through the last branch and the final block as in large_hanging; its true access cost is now <=T^alpha+c(B)=O(b^alpha), and both alternative three-tip prices have sum at least b, maximum O(b^alpha). One is at least b/2. The actual opening orientation, private starts, formal separation >=c sqrt(P0), label overlay and all path support conditions are unchanged. Apply the enlarged price-cap version of the variable-menu three-tip bound, and the off-packing arm count, to show o(m) failed folds. This establishes the conditional variable-alpha descent. It does not supply the required full-star embedded 3-connected setting in arbitrary least H.

### Parameter margins for long-access marking

For the complementary slow regime one can also choose intermediate-price exponents more flexibly in [long access](https://github.com/EvanDashRust/Conjecture-Killers/blob/7d53de27fd58011ba64ca5624abc986b974873b7/Research/Erdos64/work/astra63/long_access_cut.md). If M=O((1+ell)^alpha_fast) and ell diverges, choose a count cap alpha_cap with alpha_fast<alpha_cap<2-1/1000 and beta strictly between 1/alpha_cap and 1/alpha_fast. Then for H_i=ell_i+M_i and intermediate mark r_i=ceil(H_i^beta):
- r_i=o(ell_i);
- H_i=O(r_i^(1/beta)), within the third-arm cap of a main passage of cost at least r_i;
- H_i-r_i dominates (1+r_i)^alpha_fast.

These are exactly the numerical margins needed in the existing re-pairing and small-transversal route, now without the arbitrary fixed choices 4/3, 7/10, 10/7. **The missing input remains the actual short change menu on the re-paired main support**, private from the third-side approach, in the absence of bounded changes near the original source. Neither the exponent margins nor the small-menu theorem alone constructs the disjoint cores with sufficiently sparse marks. The new regime isolates that physical obligation more sharply rather than incorrectly claiming the long-access argument works unconditionally.

DescentExponentControl.js checks the numerical inequalities for nine exponents from 1.02 to 1.99, 53,487 admissible (x,F,M) cases, 909 access bound comparisons, and 36 slow-margin choices; all pass. This is an arithmetic control, not a graph-side proof.

## 4. Cubic frontier

Cubic-only width-six 23,495 ->23,690 states; cursor 2,591 ->2,790. Cut3..6 counts 5/65/1,139/22,481. 535,684 pairs, 2,021,560 cuts,1,647,354 count rejects,369,640 Hall rejects,53,865 CSP nodes,19,704 pair and zero four-port conflict prunes,12,482 accepted (195 new,12,287 dominated), no empty, time cap. The saved delta appends to previous verified checkpoint chain; no closure, unrestricted problem still open.

Files: TerminalClusterControl.js, CenterDeletionRepairControl.js, TripleStarCompressionControl.js, HybridHubCompressionControl.js, DescentExponentControl.js, CubicCarvingSix23690Delta.json, Pass185Results.json.

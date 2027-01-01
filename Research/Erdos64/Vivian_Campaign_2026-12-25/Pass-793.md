# Pass 793 — The five-layer triple-merger cap, and fewer than five terminal sites excluded

1 January 2027 UTC. **Erdős #64 remains OPEN.** The general radial campaign gains a strong local compression theorem: a subcubic dyadic-free graph has at most **four** triple-inward sites at distance five from an arbitrary root. A nonroot mandatory ancestor supports at most **two** five-jump triple-inward sites, by a wholly analytic two-branch argument. We also give a degree-surplus extension to arbitrary-degree graphs and a new necessary successor-layer inequality. Applying these results to the earlier radius-six branch strengthens its conditional order window from 54–120 to **60–120**, with at least five terminal vertices and at least three genuine root-free six-jump sites. This is not a new unrestricted bound, and the unrestricted radius floor stays six.

## 1. Actual tree profile, not a guessed independent parent choice

Fix any vertex o of a subcubic simple graph avoiding C4/C8/C16. Choose an actual BFS parent tree down to depth four (one actual inward parent at each vertex). The tree embeds in the full depth-four tree with three root branches, then at most two children at every other site. Number its 24 possible depth-four leaves 0..23: U branch floor(w/8), X label floor(w/4), Y label floor(w/2). Unused template positions are not vertices of the original graph. Every tree path between real used leaves nevertheless consists entirely of real vertices and actual selected edges, because its two ancestor paths are already in the parent tree.

For every depth-five site with at least three inward neighbors, select three distinct real parents W; under subcubicity these are its full three parents. Regard their leaf labels as a triple. The chosen star plus real tree is a physical subgraph of G even if there are many other parents and edges in the full graph. No two distinct sites can have the same parent triple (indeed sharing two parents makes C4).

Within a profile, two leaves in the same U branch cannot share Y (their tree path length two would give C4), nor lie under different X (tree path length six would give C8). Thus they must share X and have distinct Y. Three leaves within one U are impossible since only two Y slots exist under any X. Accordingly the 896 possible profiles have precisely two types:
* three distinct U branches, 8^3=512 profiles;
* a double and a single branch, the two double leaves under the same X but different Y; 3*2*4*2*8=384 profiles.

A physical path between two different star sites using one leaf from each and their tree connector has length 2+the tree path length, which is one of 2,4,6,8,10. If their leaves are in different U, the connector passes through o and has length 10; if both in one U it stays wholly in that U and has possible lengths 2,4,6,8. Two such paths with vertex-disjoint tree interiors (including their chosen endpoint leaves) form an actual simple cycle. This remains valid for chosen trees from graphs with triangles or multiple inward parents among the earlier sites, since discarded edges cannot invalidate a simple cycle using these actual tree edges.

## 2. Analytic two-branch cap

Suppose all selected stars use only two U branches of a fixed parent tree. Every profile doubles one U and singles the other. Within a fixed double X, different profiles must use double-W pairs sharing exactly one W: if both W agree there is C4; if neither agrees, the two W-to-W paths through their respective same Y parents give two four-edge star-to-star routes, hence C8. Thus at most two distinct stars double a fixed X (a pairwise intersecting family of distinct ordered pairs in a 2-by-2 product has size at most two).

Consider stars A,B both doubling the first U. If their double X is the same, their double-side star-to-star paths include lengths 2 and 4 (through the shared W, or the two other W under the same Y). On the single side, a path of length 2,4 or6 would combine with one of these to make C4 or C8. Therefore their single leaves in the second U must be in different X, with path length eight. If instead A,B double distinct X in the first U, the double side supplies a length-eight star-to-star path. To avoid C16 the single-side leaves must lie in the same X in the second U.

For stars of opposite double type (one doubles each U), the following exclusive-or is necessary:
\[
\begin{split}
 &\text{C's single X equals A's double X in the first U}\\
 &\hspace{16mm}\text{exactly when C's double X differs from A's single X in the second U}.
\end{split}
\]
Indeed if both X comparisons differ there are two length-eight paths, forming C16. If both comparisons agree, each side has a length-six path from its doubled leaves to the single leaf, plus a length-two or length-four path via the same Y. If either length-two path exists combine it with six to obtain C8; otherwise combine the two length-four paths to obtain C8. The paths on opposite U branches are vertex-disjoint away from the actual star endpoints.

Now three stars are impossible. If all double the same U, at least two double the same X, and their single X are different. A third must double the other X (the same X supports at most two); its single X would have to agree with both of the previous singles, impossible. If two stars A,B double the first U and C doubles the second, then either A,B have the same double X and distinct single X, or distinct double X and the same single X, as just proved. In either case the exclusive-or for C cannot hold relative to both A and B: one of its two comparisons is constant across A,B while the other flips. This proves
\[
 \boxed{\text{Within any two-branch depth-four parent tree, at most two triple stars.}}     \tag{1}
\]
No computer-assisted input is needed for this part.

## 3. Three-branch cap: exact small profile certificate

For the full root tree, use a fixed finite compatibility graph on the 896 profiles, not a graph-order search. Precompute the unique tree route between every pair of its 24 leaves as a physical vertex mask and length; a zero-length route at a common W includes that W. For two profiles enumerate every selection of two leaves from each and both pairings. Reject the pair exactly when the two connecting tree paths have disjoint vertex masks and their length sum plus four equals 4,8,16. This necessary pairwise test is valid because attaching the four actual star edges produces the physical cycle. It accepts precisely 69,120 unordered distinct pairs.

The automorphism group of the full tree is transitive on each of the two profile types. Thus a family of five can be mapped to contain one of the representatives (0,8,16) for three U, or (0,2,8) for two U. This is legitimate even for an embedded sparse parent tree: mapping leaf labels relabels actual paths only, and no cycle certificate uses a virtual vertex outside the used leaf ancestors.

Enumerate pairwise-compatible cliques of size at most five containing the fixed seed, in increasing nonseed profile label order. At every stage use only the later neighbors common to the current clique. There is no heuristic pruning. Exact counts:

| Seed | Size 2 | Size 3 | Size 4 | Size 5 |
|---|---:|---:|---:|---:|
| 0,8,16 | 72 | 960 | 1,024 | 0 |
| 0,2,8 | 264 | 11,328 | 110,592 | 20,480 |

For each of the 20,480 five-cliques, enumerate its triples of stars. For each triple enumerate the six ordered choices of two leaves per star, then cyclically connect the outgoing leaf of each star to the incoming leaf of the next star by the literal tree route. If the three route masks are pairwise disjoint, this is a simple cycle of length six plus their three tree path lengths. **Every five-clique contains such a C16**. The exact test checks all triples until a witness is found; 3,200 distinct triple queries suffice with caching. A three-branch seed had no five-clique even at the pairwise stage. Therefore
\[
 \boxed{\text{At most four triple-inward sites on sphere five of any subcubic graph.}}    \tag{2}
\]
The certificate is a small exact finite local geometry theorem. No graph of unknown order is enumerated. The independent replay of actual star insertion on the physical tree (before adding each star, reject old simple paths of length 2,6,14 between any two of its parents) also gave no five-star completion: respectively 480 and 9,856 three-star prefixes and 256 and 69,120 four-star prefixes through the two seed classes; no five-star prefix. The published compact checker instead gives the explicit three-star C16 witness for every possible five-clique, and enumerates the two-branch control (56 seed neighbors, no compatible triple).

## 4. Arbitrary-degree stability and the all-layer consequence

Let s_v=max(0,degree_G(v)-3) and Sigma_i(o) the sum of these actual surpluses at depth i from o. For an arbitrary-degree graph, choose a true shortest-path parent tree down to depth four; prune at most three children at o and at most two children at every other retained site (keep up to those numbers). Call an omitted site bad, even if it lies below an earlier omitted child. A good nonroot parent has at most 2+s_v actual tree children, and a bad parent likewise; the root has at most 3+s_o. Therefore if b_i counts the bad sites at depth i, b_1≤s_o and b_{i+1}≤2b_i+Sigma_i for 1≤i≤3, giving
\[
 b_4\le8s_o+4\Sigma_1+2\Sigma_2+\Sigma_3.
\]
For a site in sphere five with at least three actual inward neighbors, if three good parents are available select them, and (2) applies to all such sites at once. Otherwise that site has at least one bad parent, and each bad depth-four parent has at most 2+s_v actual outward incidences (it has at least one original inward neighbor). The number of remaining sites is at most 2b_4+Sigma_4. Hence
\[
 \boxed{F_{\ge3}(5)\le4+16s_o+8\Sigma_1+4\Sigma_2+2\Sigma_3+\Sigma_4.}     \tag{3}
\]
Here F is a count of sites, not their total excess inward degree. This bound works at any chosen root even with triangles and arbitrary degree; the only forbidden cycles used are 4,8,16.

Now consider a nonroot actual mandatory ancestor a of five-jump vertices at any layer r≥6, each with at least three inward neighbors. Every one of their inward parents and every geodesic predecessor strictly between a and those sites lies in the actual D(a) descendant region of a (otherwise a shortest path avoiding a could be concatenated). Choose a parent tree of this region out to depth four from a in the original root distance. Since a already has an inward edge toward the original root, it has at most 2+s_a outward incidences. Prune to two branches at a and at most two children thereafter. The same omitted-site calculation applies, but the good three-parent sites now obey the wholly analytic bound (1) instead of (2). Sum over the distinct nonroot ancestors a at depth r−5; their dominated regions are disjoint, since two different indices of equal depth cannot dominate each other. Thus the counts and surplus are paid only once, and
\[
 \boxed{F_{5,\ge3}(r)\le2a_{r-5}
      +16\Sigma_{r-5}+8\Sigma_{r-4}+4\Sigma_{r-3}
      +2\Sigma_{r-2}+\Sigma_{r-1}\quad(r\ge6).}                     \tag{4}
\]
For subcubicity every Sigma vanishes: no matter how many split sites exist at depth r−3, there are at most two pure-three five-jump mergers per actual ancestor five layers back. This is a substantial improvement over the split-site count 2a_(r−3) of Pass 785. Distinguish this result from the cactus/receiver charges of Pass 792: they can be combined and impose different geometric taxes.

For example, in a minimum-degree-three arbitrary-degree graph, let H_r count actual horizontal **edges** at level r, and L_r count vertices of inward degree at least three with mandatory jump at least six. For r≥6 any >=3-inward site with jump three and a nonroot ancestor requires some high-degree actual vertex in its interval (nonroot a or its surroundings), since the subcubic argument alone forbids it; we explicitly retain its count J_r in this general-degree statement. J_r counts actual sites with >=3 inward and jump three, not every short merger. All other possible jumps for >=3-inward sites are five or >=6. The inward-incidence sum is at most 2a_r+F_(5,>=3)(r)+L_r+J_r+Sigma_r (since degree at most 3+s_v). Minimum degree three and outward capacity of sphere r+1 then give
\[
 3a_{r+1}+2a_{r-5}+L_r+J_r+2H_r+
 16\Sigma_{r-5}+8\Sigma_{r-4}+4\Sigma_{r-3}+2\Sigma_{r-2}
 +\Sigma_{r-1}+\Sigma_r+\Sigma_{r+1}\ \ge a_r.                   \tag{5}
\]
There is also an explicit surplus-only bound for J_r. In a jump-three interval of a triple-inward site, all paths are the actual matched arms a-u-w-v of Pass 784. The nonroot ancestor a needs at least three outward neighbors as well as an inward incidence, so s_a≥1. For each such a, let U_a be its used unique-inward children and W_a its used unique-inward depth-two arm sites. Then |U_a|≤2+s_a, |W_a|≤2|U_a|+sum_{u in U_a}s_u. Each triple-or-higher short merger consumes at least three real outward W incidences, yielding a count at most (8+4s_a+2 sum_U s_u+sum_W s_w)/3. Since s_a≥1, and the U and W sets for distinct a are disjoint by their unique inward chains, summing gives
\[
               J_r\le4\Sigma_{r-3}+\tfrac23\Sigma_{r-2}+\tfrac13\Sigma_{r-1}.
\]
This can be substituted in (5), paying all short triple mergers purely by real high degree in the arbitrary-degree setting. In a cubic bipartite graph J=H=Sigma=0. This is a real lagged successor-layer/exception bill, not a universal fixed-block expansion. Other long sinks are a concrete remaining cost.

## 5. Radius-six payoff under the existing global-minimum comparison assumptions

Assume the restricted globally least cubic bipartite radius-six candidate of Pass 790. Let e,m be its layer-three excess and layer-four two-parent mergers, respectively, and t=|S_6|. From the exact prefix table and four further closures:
\[
 q=2e+m\le5,\quad 6e+2m\le12,\quad
 a_5=16-q+t,\quad b_5=3t,\quad n=62-6e-2m+2t .
\]
Let d_i count sites of inward degree i at sphere five. From (2), d_3≤4. Cubic bipartiteness makes b_5=2d_1+d_2, so
\[
 d_1=b_5-a_5+d_3=2t-16+q+d_3\le2t-12+q.           \tag{6}
\]
In particular t≤3 is impossible. If t=4, d_1≤1, and any terminal h5 merger needs two distinct unique-inward W parents; hence no h5 merger occurs. All four sites are root-free h6 mergers. At most 2d_1 of them meet any unique-inward W, so at least two have three doubled W (d_Z=3).

Use the exact **local** d_Z=3 prefix result of [Pass 789](Pass-789.md), which imposes no condition on the rest of the terminal sphere at this prefix stage. Its 1,500 actual intervals admit no external multiple-parent site at depth three and at most two mergers at depth four. Thus even one such interval forces m≤2 and contains every actual layer-three merger. If q=5 only e=1,m=3 was possible and is now excluded. If q<4 (6) already fails. If q=4, d_1=0 and **all four** h6 sites have d_Z=3.

A layer-three merger has at most one outward incidence (none if pure-three), to a layer-four site Z with at most two outward incidences. A doubled depth-five W has precisely one outward incidence to a terminal site. Therefore this layer-three merger can belong to the geodesic intervals of at most two distinct d_Z=3 terminal sites. But every layer-three merger belonged to **each** of the four intervals by the Pass 789 prefix result. Hence e=0. Then m≤2 gives q≤2, contradiction. This proves t≥5.

By [Pass 792](Pass-792.md), if g is the number of h6 terminal sites and f the number of h5 terminal sites, then f≤g(g−1)−s. With g≤2 this would give t=f+g≤4, contradiction. Hence g≥3. Furthermore g=3,t=5 would give f=2 and require at least three distinct unique-inward W (a pair of h5 cells needs three, two singleton cells need four). By (6) this forces q=5, d_1=3,d_3=4, e=1,m=3. The two cells must form one pair; its two outgoing nonmutual W tickets reach two distinct h6 receivers by Pass 792. The three W sites exhaust d_1 (the third is the mutual W), so the remaining h6 terminal site has d_Z=3. Pass 789 then gives m≤2, contradiction. Therefore g=3 implies t≥6.

Finally t≥5 and 6e+2m≤12 imply n≥60, while the prior restricted ceiling n≤120 is unchanged. Thus under the **same restricted assumptions and finite comparison inputs**:
\[
 \boxed{60\le n\le120,\quad t\ge5,\quad g\ge3,\quad g=3\Rightarrow t\ge6.}
\]
There is no assertion that an unrestricted minimum is cubic or bipartite, or has radius six. This is an improvement to the specific surviving branch, not a numerical change in the unrestricted vise.

[Deterministic replay](check_pass_793.js), [receipt](check_pass_793.txt) contain the exact local profiles and clique counts, the 20,480 actual three-star C16 witnesses verified by the compact search, and one explicit labelled witness for independent inspection. The analytic two-branch cap and arbitrary-degree pruning count do not rely on that finite enumeration. The radius-six narrower branch uses the already documented Pass 789/790 computation and comparison limitations. No Lean formalization asserted. Native Dot compute only.

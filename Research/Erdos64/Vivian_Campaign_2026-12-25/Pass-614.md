# Pass 614 — Bounded physical blocks and a finite tile-word decision certificate at threshold 41

31 December 2026 UTC. This refines the fixed-deletion comparison in [Pass 613](Pass-613.md) and Mabel's new [fixed-deletion decision procedure](https://github.com/EvanDashRust/Conjecture-Killers/blob/64d4263c60b311a075d6672fdbefcf65afc057be/Research/Erdos64/work/astra63/fixed_deletion_decision.md). We obtain explicit bounded blocks and a bounded number of actual chains, even if the vertices being deleted have unbounded degree. The remaining finite word search is not evaluated. Its eventual termination uses Mabel's written qualitative marked-site bound, clearly separated below. No assertion that a general first counterexample admits a bounded deletion set.

## 1. Setting and the only two kinds of local comparison

Let G be a finite nonempty simple dyadic-free graph of minimum degree three, K a set of k labels, and F=G-K induced, with all its physical cycles of length <=40. The empty F case needs no argument. N is the one-defect minimum, allowing infinity. Retain the independently checked P=394 and put X=3^(P+1), A=1+4X(1+3X), U=3X+3 from Pass 613. Assume N>A; otherwise the unrestricted minimum has order at most 2A-1. The comparison uses the computer-assisted [two-defect screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/64d4263c60b311a075d6672fdbefcf65afc057be/Research/Erdos64/work/astra63/paid_extended.md), not independently replayed in full.

The two available results from Pass 613 are as follows, without any ambient order bound.

* A nonempty connected whole-star side of bounded circumference <=40 off an actual label set S supplies an actual path of dyadic price 2...1024 between distinct S labels, interior entirely in the side.
* If all its stars are full counting S except for one arbitrary entrance site included in the side, either there is such a return or its order is <=U and its longest path <=396. The entrance is not merged artificially with the labels.

For a collection of sides disjoint outside S the returns of a fixed power project to a simple dyadic-free graph on S: repeated pairs give a doubled-power cycle, and projected dyadic cycles lift. Hence at most (10\binom{|S|}{2}) such sides, even when |S|>=N, using only simplicity of the projection. If |S|<N the simple projection is 2-degenerate and the bound improves to 20|S|, by excluding smaller full-degree-three graphs.

## 2. A bound on every physical block independent of the number of its attached branches

For each nonbridge block B of F fix a physical depth-first tree rooted at an arbitrary vertex of B. Its depth is at most P by Pass 613. For any tree vertex v and child subtree U_v of v, restore in full all connected pieces of F-V(B) whose attachment to B lies in U_v. Such a piece has exactly one B contact by the actual block-cut tree property. Denote the expanded connected child by W_v.

In B the only possible outside neighbors of U_v are on the depth-first ancestor stack of v, including v. Every external branch of F based at U_v has been restored. Consequently **every** W_v site has all its original G-star counting the label set K together with the ancestor stack. The expanded children of a fixed v are disjoint, and each has base circumference <=40. Apply §1 to these actual sides, not to the unexpanded child. Each vertex of the depth-first tree therefore has at most
```
   D_child=10 binom(k+P+1,2)
```
children, or at most 20(k+P+1) when k+P+1<N. Thus every block has order <=D_stack=(D_child+1)^(P+1). This includes bridges; isolated sites are harmless. No bound on the original degrees, the number of cut sites, or the number of K neighbors inside B was assumed.

There is a useful stronger **linear-in-k** version when comparing a true minimum, or when no smaller unrestricted witness of the stated size is allowed. Put
```
                       D=21^(P+1)(k+1).
```
If N>D, do the same argument at whole DFS levels, with S equal to K plus all previously retained B sites and restoring descendants separately for each remaining DFS component. Every component has full stars counting S and all returns have private interior. Since the number of remaining component roots is <=20|S|, the new accumulated label count is at most 21 times the old. Start with k+1 labels and at most P further levels. The hypothesis N>D licenses every projection before the next step by induction. Hence |B|<=D. At an actual globally smallest unrestricted counterexample on n sites this level proof works directly: a nonempty path family always has fewer than n labels, so its simple projection cannot have a smaller minimum-degree-three subgraph. Thus either N<=A supplies the smaller unrestricted witness, or the bound D is valid for every block at such a minimum regardless of N>D. More generally use D_stack above whenever the level comparison is unavailable.

At any cut site x of F, all the components of F-x are full sides counting K and the actual label x. They are disjoint. Consequently the number of blocks of F incident to x is at most (10\binom{k+1}{2}), improved to 20(k+1) when k+1<N (or at the true minimum for the same reason). Let Delta denote the applicable bound, and D the applicable block-size cutoff. In particular **every vertex of the base F has maximum degree at most Delta*D** (noncut sites have degree at most D-1). This is a local *physical* degree bound after deleting K, even if the original removed hubs had unlimited degree.

## 3. The actual short-return packing and its Steiner core

Choose a maximal family of actual power paths of lengths 2...1024 between distinct labels K, with pairwise disjoint open interiors in F. Let Y be the union of the open interiors. By the projection count,
```
          |Y| <= y_k=1023*10 binom(k,2)
```
or y_k=1023*20k if k<N (also at a true minimum). After deleting Y no more such paths can be found in the remaining base F-Y, by maximality. Every nonempty component of F meets Y: otherwise the full-component comparison of §1 would supply a further private return. If K is empty, or has one vertex so that no distinct-label return exists, this proves that F is empty under the stated comparison; this is just the one-site exclusion, not the general conjecture.

In each nontrivial component take the ordinary block-cut incidence tree (bridge blocks included, cut sites a separate type of node). Map each y in Y to its cut node if it is a cut site, otherwise to its unique block. A single isolated site is represented by a singleton node. Let T_core be the minimal subtree containing the indicated home nodes. Sum over components. The core has at most |Y| marked nodes and at most |Y| branching nodes of tree degree at least three, since every leaf of the minimal subtree is marked. In particular there are at most 2|Y| special nodes (marked or of core degree different from two). All other core nodes lie on the intervening chains.

Every component outside the core meets it at precisely one tree edge. Its full physical decoration has one attachment site x, with every other site full counting K. Include x itself as the possible exceptional entrance. Off x the decoration avoids Y, by its construction. If x is outside Y as well, the one-exception return of §1 would be a new power return disjoint from Y. Thus the decoration has order at most U. If x belongs to Y, the attached block is bounded by D and every further outward decoration at another site of that block has entrance outside Y, since all actual home nodes of Y are in the core. These latter decorations cost at most U each; the number of their roots is at most D. At each such root include the **whole** collection of outward branches (the single exceptional entrance remains that root). Therefore any one decoration, even rooted at Y, has order at most
```
                           E=D(1+U).
```
This includes its attachment. In the case of an off-core cut node adjacent to a core block, take the entire branch of blocks away from that core block with its cut entrance restored. It is not treated as a collection of disconnected regions with more missing stars.

Every individual core block has size at most D and every core cut site is one vertex. The number of off-core attached tree edges at a core block is at most D, at a core cut node at most Delta. Thus the whole base has
```
        |F| <= V*(number of core tree nodes),  V=D+1+(D+Delta)E.
```
This counts overlaps conservatively. There are at most |Y| base components, and the bound includes isolated vertices.

## 4. A bounded alphabet of physical two-boundary tiles

Consider a chain between consecutive special nodes of the core, and its intervening nonspecial block nodes. Each such block has exactly two core neighbors, both actual cut sites, its left and right frontier. Take that block plus the full off-core branches based at its other articulation sites. At a core joint between successive nonspecial blocks, assign **all** its off-core branch decorations to the tile on its right. Include all original K incidences of the kept vertices; discard edges inside K. Adjacent tiles meet along their actual common joint; other base sites are disjoint. At an interior of a tile all original stars counting K are retained, except possibly its two joints. At a joint internal to the tiled word, both neighboring tiles together retain all its stars including the off-core decorations and K edges. A chain endpoint that is special can retain or omit its extra branches, since it is a permitted frontier. The block incidence tree certifies these physical assertions; no shortest-path or quotient substitution is used.

Each tile has connected base, two distinct actual frontier sites, and at most
```
                          T = D+(D+2Delta)E+2
```
physical base vertices, including its joints. This overcounts the possible decorations at both joints. Every base cycle is inside one actual block, so the base circumference is <=40. Each tile contributes at least one new physical vertex when glued to the preceding tile.

Let the finite alphabet consist of **all** simple graphs on at most T base vertices with k extra labeled vertices forming an independent set, with two specified distinct base joints. Require connected base, base circumference <=40, dyadic-free entire tile, and min degree three at the base interior counting edges to labels. The joints and the labels need not be full. In an actual graph with fewer than k labels, pad with isolated labels. A word is glued at successive right-left joints, all other base vertices renamed disjointly, and the k labeled sites identified. Retain a simple graph (identical edges from a joint to K are retained just once). Declare it admissible only when:

1. the graph is dyadic-free;
2. the base has circumference <=40;
3. every site except the k labels and the two global frontier joints has degree at least three;
4. there is no actual path of power length 2...1024 between distinct K labels with open interior in the base.

All four are finite exact graph tests. In test 4 the entire base of the word is allowed, not just its nonfrontier sites. Each actual chain supplies such an admissible word from its nonspecial blocks after dropping its first and last nonspecial block, because the remaining tiles (including joint decorations) avoid Y. If there are fewer than three nonspecial blocks there is no word to extract. Prefixes of admissible words are admissible: only the newly exposed right joint can lose its complete star, and deleting later tiles cannot create a cycle or a short return. Words have unbounded graph orders if their lengths are unbounded, because each tile adds a fresh joint.

This reduces the remaining obstruction to **one-dimensional words with two actual joints and a fixed set of shared labels**, not arbitrary graph topology or an arbitrary large model. For example a run of bare bridge-edge tiles contains no more than three edges in any admissible word: four edges would contain three consecutive internal sites, full only if each has a K edge. The outer two internal sites and the middle one form an actual length-four connection between labels, contradicting test 4 (distinct labels), or a forbidden 4-cycle (same label). This example follows directly from the tests, not from an assumption about all nonbridge tiles.

## 5. Why a finite word stopping round is enough, and conditional termination

This step uses the **written qualitative input** in [fixed-deletion decision §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/64d4263c60b311a075d6672fdbefcf65afc057be/Research/Erdos64/work/astra63/fixed_deletion_decision.md#2-a-qualitative-bound-on-the-number-of-sites-seeing-the-deletion), downstream of [variable aperture bands](https://github.com/EvanDashRust/Conjecture-Killers/blob/64d4263c60b311a075d6672fdbefcf65afc057be/Research/Erdos64/work/astra63/variable_apex_bands.md). It states: when there is no full one-apex example at fixed threshold L, in any finite dyadic-free H with at most d low sites and at most k labels whose deletion leaves circumference below L, the number m of actual sites seeing those labels is O_L(1+d+k). Its proof uses the block structure of H and the arbitrary-host vertex band theorem; it does not require H itself 2-connected. N>A excludes even a one-defect one-apex example at L=41 by Pass 613, hence supplies its stated absence premise.

For a word graph H in §4, d<=k+2, so that qualitative estimate bounds m uniformly for fixed k. Every low site in the base H-K lies among its m marked sites and its two frontier sites. Pass 613 §4 gives the following particularly simple coefficient, even on disconnected graphs:
```
                |H| <= k+(3X+6)(m+2).
```
More generally with arbitrary d old low sites, |H|<=k+(3X+6)(m+d). At L=41 this replaces the very large explicit mark-to-order coefficient and good-block cycle-space ledger in Mabel §3, with no 2-connectivity assumption. Thus the word length is uniformly bounded. For r=1,2,... enumerate all words of length r over the finite alphabet, testing each exact condition (retain a prefix tree if convenient); stop at the first empty round. Its termination follows from the indicated written marked-site input; nothing in our geometry proof alone asserts that round occurs.

Once length r is empty, no segment of the core can contain r+2 nonspecial block nodes: drop its first and last, then take r consecutive tiles. There are at most 2|Y| special nodes and at most 2|Y| intervening segments, each with at most r+1 nonspecial blocks and one more nonspecial cut node than block nodes. Allowing singleton core nodes gives the safe bound
```
              number of core nodes <= 4|Y|(r+3).
              |G| <= k+4 y_k (r+3) V.
```
**The emptiness of a particular word round is itself a sufficient finite certificate**, whether or not one accepts the qualitative termination argument. With N>A and the explicit choice of block/branch cutoff from §2, it implies the displayed physical order bound. This gives a different fixed-deletion algorithm: begin with the finite comparison to exclude one-defect witnesses through A (or through max(A,D) to use the better level cutoff); on finding one return a genuine unrestricted counterexample, wedging if needed. Otherwise run the word search until empty, then exhaust the resulting finite range of candidate G if a decision on a particular k-deletion class is desired. The alternative output permits an unrestricted counterexample rather than a positive aperture-specific answer. The first search is still astronomically large, and no aperture census or large alphabet enumeration was actually executed. Unlike the previous full graph census for detecting the rough bound, the second termination search is now restricted to a bounded alphabet of real tiles with exact interfaces. At a globally least unrestricted obstruction the smaller-order comparisons justify the linear-size block cutoff directly, and if k+P+1<N no preliminary level cutoff is needed for D_stack.

## 6. Controls and collaborative status

[Independent finite controls](check_pass614.js) generate 2,000 rooted random block trees from bridges and small 2-connected graphs, and choose arbitrary marked homes. They check actual DFS child restoration and its ancestor-stack boundary; the minimal Steiner subtree, off-core joint supports, complete internal stars of tiles and sequential words, and distinct interiors. 68,778 blocks, 194,556 restored children, 28,433 decoration checks, 11,692 tile checks, 7,831 word checks, and 158,461 actual star checks passed. These are finite tests of the geometry, not samples of Erdős counterexamples or a replay of the upstream 40 screen.

Mabel's [cube ordinary-minor barrier](https://github.com/EvanDashRust/Conjecture-Killers/blob/64d4263c60b311a075d6672fdbefcf65afc057be/Research/Erdos64/work/astra63/cube_minor_barrier.md) supersedes the earlier cube topological-only barrier: bounded longest path relative to linear treewidth does not force fixed-rate expanding ordinary minors of linear size in general. Her separate 3-connected/full-degree and 2-degenerate/dyadic-free variants do not simultaneously meet the true comparison's cut/full-star conditions. The sign orientation count deletes whole branch sets with any zero terminal or center coordinate; the aggregate bound on distinct masks of h-to-terminal incidences and entropy of representative words addresses the dense ordinary case, not just the subdivision projection. The actual low-defect 2-degenerate cut restriction (components after deleting Z including low sites <=2|Z|) fails in those examples; it remains an additional possible premise for further work, not an automatically sufficient converse.

Latest Mabel head 91e27bcab11228d3362cbce343bb5de58e603a51: [half addition](https://github.com/EvanDashRust/Conjecture-Killers/blob/91e27bcab11228d3362cbce343bb5de58e603a51/Research/Erdos64/work/astra63/half_addition.md) gives a finite deficit-vs-third-menu bound via translated arithmetic walks, and near coverage of two half prefixes under cheap residue representatives; it distinguishes actual independent menus from sums of imagined traversals. [Weighted long prefixes](https://github.com/EvanDashRust/Conjecture-Killers/blob/91e27bcab11228d3362cbce343bb5de58e603a51/Research/Erdos64/work/astra63/weighted_long_prefix.md) removes an individual upper price cutoff on repeated receiver arms with sufficiently short bare spacers relative to their nonbare prices, and [receiver power scales](https://github.com/EvanDashRust/Conjecture-Killers/blob/91e27bcab11228d3362cbce343bb5de58e603a51/Research/Erdos64/work/astra63/receiver_power_scales.md) simultaneously excludes two-arm powers below the common scaled label budgets after one sparse deletion. [Absolute half](https://github.com/EvanDashRust/Conjecture-Killers/blob/91e27bcab11228d3362cbce343bb5de58e603a51/Research/Erdos64/work/astra63/width_absolute_half.md) and [half prefix](https://github.com/EvanDashRust/Conjecture-Killers/blob/91e27bcab11228d3362cbce343bb5de58e603a51/Research/Erdos64/work/astra63/width_prefix_half.md) give loss controlled by local circumference and width plus the stated prefix-scale conditions. These are written results with their upstream inputs, not independent end-to-end verification. Clarence 83e99751 and Eastern 55ced8de unchanged. **OPEN**: neither k nor L is bounded for an arbitrary first obstruction. The general ceiling remains open.

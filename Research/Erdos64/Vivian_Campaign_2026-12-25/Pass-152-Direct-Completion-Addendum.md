# Pass 152 addendum — conflict-graph repair closes the homogeneous order-17 completion

The conditional distinct-root premise in Pass 152 can be guaranteed by selecting a sufficiently large subset of the actual interfaces. This repairs the zero-turn gap without assuming the raw mate projection has properly separated sockets.

**Theorem (restricted homogeneous completion).** A true minimum finite simple minimum-degree-three graph with no power-of-two cycle cannot consist solely of copies of the sharp 17-vertex treewidth-five witness, completed by ordinary edges pairing its existing nine boundary stubs per copy. No added connector vertices or mixed rooted witnesses are part of this theorem.

## 1. Exact parallel-contact property

The 24 locally admissible two-copy two-edge sets from Pass 152 all share a root at **exactly one** of their two ends. This follows by checking all 24 pairs in the exact physical data; no pair shares both roots (the graph is simple), and no surviving pair uses four distinct roots. No three-contact set is locally admissible. The graph has three degree-one roots with two residual stubs each and three degree-two roots with one each. No edge inside a copy can be added.

## 2. Conflict graph and independent selection

Suppose m copies are completed using only actual interfaces, saturating those nine stubs. If m is odd, the total number of stubs is odd, impossible. For m≥2 define a simple conflict graph F:
- its vertices are actual inter-copy edges;
- two vertices of F are adjacent if the corresponding interfaces meet the same root in a copy.

Each interface can conflict with at most one other interface at either endpoint, because every root has at most two residual stubs. Hence maximum degree F≤2. There are |V(F)|=9m/2 vertices. There are exactly 3m conflict edges, one per saturated double-stub root. No two interfaces conflict at both ends because that would repeat the same physical edge. The components of F are paths (including singletons) and cycles. The number of path components is exactly |V(F)|−|E(F)|=3m/2.

For any path on t≥1 vertices, α(P_t)=ceil(t/2)≥(t+1)/3; for any simple cycle on t≥3 vertices, α(C_t)=floor(t/2)≥t/3. Summing over components gives an independent set I of actual interfaces satisfying

    |I| ≥ (|V(F)| + # path components)/3
        = (9m/2 + 3m/2)/3 = 2m.

No two selected interfaces use the same root in a copy, so **every** cycle in their mate projection has distinct entry and exit roots at every visited copy. Moreover the selected mate projection is simple: any possible parallel pair was proved to share a root at one endpoint, hence it is a conflict edge and cannot be simultaneously selected.

This simple projection on m vertices has at least 2m edges. A 2-degenerate simple graph on m≥2 vertices has at most 2m−3 edges (delete a degree≤2 vertex successively; the last two contribute at most one edge). Therefore the projection has a nonempty subgraph of minimum degree at least three. The subgraph has fewer vertices than the purported minimum counterexample (m versus 17m), so it contains a physical simple cycle of dyadic length k≥4.

## 3. Physical lift and contradiction

Along this simple projected cycle the selected interfaces use different boundary roots at each copy; the zero-turn issue is now excluded by the conflict-independent selection. The exact shifted nonzero menus from Pass 152 supply every length in [8k,13k] by grouping k into sums of 3,4,5. In particular select 8k, a power of two. The actual local simple paths in distinct copies have disjoint interiors, and the selected physical interface edges join them into a simple cycle of length 8k in the host, contradiction.

Thus the homogeneous direct-only completion branch is unconditionally excluded in a true minimum host, using the exact local menus and minimality. It does not exclude completions with added connector graphs or arbitrary different module types.

## 4. General reusable selection lemma

More generally, suppose m disjoint modules have root stub capacities ≤2, all stubs paired by inter-module edges, and every surviving parallel contact pair shares a root. Let r be the total number of distinct saturated root sites across the modules. The conflict graph has V=total stubs/2, E=number of double-stub roots, and α≥(2V−E)/3=r/3. If r≥6m, the selected simple projection has at least 2m edges and contains a min-degree-three subgraph, with no same-root turns. A common physical dyadic-cycle transfer for such selected cycles then rules out that completion in a true minimum host. For the order-17 witness, r=6m exactly. This lemma addresses socket collisions without assuming a minimum-degree bound in the unfiltered projection.

Replay data: [Order17DirectMenus.json](Order17DirectMenus.json). The 24-pair shared-root property was independently verified from every pair in the recomputed data. This corrects the premature unrestricted projection lift suggestion; no global proof of Erdős #64 is claimed.

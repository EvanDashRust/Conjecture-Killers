# Pass 156 third addendum — arbitrary connector networks through local coverage

The line-graph pairing lemma does not require that the outside connector graph consist of isolated three-port components. It suffices to find enough small, mutually disjoint routing blocks inside an otherwise arbitrary connector network. This separates the global structural task (supply of blocks) from exact menu arithmetic.

## 1. Routing-block coverage theorem

Use m≥2 disjoint rooted modules from the L-cost compatible family of the previous addendum. Each residual root has capacity one or two, and all module interiors satisfy the already verified hypotheses. Let the rest of the host be arbitrary. Select a collection of pairwise disjoint routing subgraphs outside all modules. Each selected routing subgraph has **two or three distinct attached residual root sites**, and every pair of those selected root sites has a simple connecting path of total length between 2 and L through that subgraph, using the actual links at the roots. Select any direct inter-module edges as additional blocks (size two, cost one). Unselected edges and outside vertices may be ignored. A root may be incident to at most two distinct selected blocks since its actual capacity is at most two. Let r' be the number of distinct residual root sites covered by at least one selected block.

The auxiliary block multigraph/line graph construction applies with r' edges. Each root belongs to one or two blocks; if it belongs only to one, use a private leaf in the auxiliary graph. Every block has size two or three, so there is no isolated compatibility site and the pairing lemma selects at least ceil(r'/3) disjoint socket pairs. Each block contributes at most one selected pair. Paths through different selected subgraphs are disjoint in the exterior, and no selected path visits any other module interior. The exact local menu tests for bounded costs exclude virtual loops and duplicate mate edges, as previously.

If

    ceil(r'/3) > 2m−3,

the simple mate projection contains a nonempty min-degree-three subgraph. In a true minimum counterexample it has a dyadic cycle, lifted at 8k by the exact bounded-cost quartet menu test. In particular **r'≥6m−8 suffices**. One can instead use the exact pairing lower bound Σ floor(e_C/2) across components C of the auxiliary multigraph, which may be better than r'/3.

Thus a minimum host with the listed modules must fail this coverage test for every such disjoint block packing. This is independent of whatever graph remains outside the selected routing blocks. It allows edges between different connector blocks; those unused edges do not prevent the selected physical paths from forming a simple cycle.

## 2. Arbitrary exterior graph: one-vertex blocks and a Hall obstruction

For L=2, use the verified 947-state family. Every exterior vertex touching at least two distinct residual roots is a possible one-vertex routing block: choose any two or three of its adjacent roots. Outside vertices may have any degree and arbitrary edges among themselves. The chosen virtual route via such a vertex has length two, and matching uses it at most once. Direct interfaces are size-two blocks.

Let r be the total number of residual module root sites (r≥6m). Let W be the roots not already covered by a direct interface. Let a bipartite incidence graph connect W to exterior vertices having at least two distinct module-root neighbors in the entire host. Give each vertex on W capacity one and each exterior vertex capacity three. Let ν be the maximum number of assigned roots. A feasible assignment to an exterior vertex of size two or three is already a block; if it has exactly one assigned root, pad with any different actual module-root neighbor. Padding never exceeds a root's actual capacity, since each chosen incidence is an existing physical edge and distinct block vertices use distinct edges. It may cover extra roots, but does not uncover any assigned one. Distinct exterior vertices are disjoint routing subgraphs. Thus r'≥r−|W|+ν.

If the minimum host existed, this must be ≤6m−9. Consequently

    |W|−ν ≥ r−6m+9.

The left side equals the usual Hall deficiency of the bipartite assignment after cloning each usable exterior vertex three times:

    max_{S⊆W} (|S|−3|N(S)|).

Therefore some set S of module roots with no direct interface must have

    |S|−3|N(S)| ≥ r−6m+9.

In particular if all modules have six residual roots, there are at least nine units of Hall deficiency; each seven-root module increases the required deficiency by one. This is a necessary *structural concentration or thin-attachment obstruction* on an arbitrary exterior network, not merely a restriction to independent singleton connectors.

For example, if every residual root either has a direct inter-module edge or touches an exterior vertex with two or three actual module-root neighbors, taking every such exterior vertex as a block covers all roots and immediately contradicts minimality. This includes networks whose outside vertices have arbitrary connecting edges, not only independent connectors. If a vertex has more than three root neighbors, the capacity-three assignment handles how much useful coverage can be drawn from it.

## 3. Higher-cost blocks

For L=3 and L=4, the verified 100-state and 4-state families permit disjoint blocks spanning exterior edges or paths of length two. This can cover roots attached only to thin exterior vertices when their attachment sites are near one another. The same r' criterion applies; it is not necessary to constrain the unused exterior graph.

The restricted statement now reaches arbitrary networks that meet the explicit local routing-coverage test. The unresolved global task is forcing enough covered sites in a true minimum host, or developing menus/selection that pay for the Hall-deficient region. It does not prove an unrestricted decomposition or cover every network. No global solution or Lean certification.

# Pass 970 — Leviathan: powered three-contact modules with a sparse real attachment graph

Pass 969 found a disjoint damage bill at every other-label private branch of the complete-star core. Restoring exactly the old x-arms whose joints are inside one such branch produces a **full physical three-contact module**, not merely a path with missing degrees. Two different genuine pole folds inside this module force actual powers at two prescribed pairs. The modules therefore impose a power-scale degree constraint on their own real attachment graph.

## 1. Restore the exact ordinary stars

Use Pass 969 with |L|>=3, the actual center x, other labels y in L, the retained core K and its original x-arms U_i. Assume the original multiple-arm case when needed, so the old joint v_i of every U_i is distinct and its arm is q-free. Take one actual private branch A belonging to y with sole ordinary exterior joint w in the core K_y. Assume A contains at least one v_i. Form T_A from its open ordinary sites plus **all** the U_i whose joint v_i is in A. Restore every actual incidence touching these open sites and retain only the true external vertices x,y,w. No edges wholly between these three vertices are included.

This is a connected actual open component with precisely those three exterior contacts; each is used. All its ordinary sites retain their full original degree, with only the original possible q allowed. Indeed the loss of degree within K could occur only at a v_i, and all of those in A have their complete arms restored. The only other missing incidences of A in K are at its actual exterior y,w. The order including the contacts is strictly below N. For different A, the open sets of T_A are disjoint and nonadjacent, and meet only at permitted actual external vertices. The ordinary exterior joints never lie in the open sites of another module, by Pass 969 and the single-label core decomposition for equal y. The actual x is common to all modules, but its ordinary incidence edges are distinct.

In the stricter relative core-gap branch B<=(1/3-epsilon)D with epsilon>0 fixed and D growing, (4) of Pass 969 gives every branch A at least epsilon D-4/3 internal deficit units. At most one unit is the original q; every other unit is a distinct v_i. Thus every such A contains at least two original x-arms for large D, and the above T_A family includes **all** genuine private branches. For more general B<=(D-6)/3 the statement below simply selects modules satisfying its explicit guards.

## 2. Two different folds and two prescribed actual powered pairs

For a q-free T_A whose x has at least two actual inward incidences (in particular if A contains at least two U_i), identify x with y, leaving w distinct. The result is simple: no x,y common ordinary neighbor exists since the old proper minimum for that pair is at least D>2. The merged vertex has degree at least three. If w has degree at least two, it is the only possible bivalent; if it is a true leaf, prune it, which damages at most one full ordinary neighbor to degree two instead. All others remain full. This is a strictly smaller admissible graph, so it contains a simple dyadic cycle. The cycle must visit the merged vertex and its two incidence edges must come from different actual preimages. Otherwise it is already a forbidden cycle in H. Unfolding therefore gives a real simple proper x,y path of dyadic price in T_A (it may visit w, which is an ordinary site in the original owner).

Now separately identify x with w and leave y. There is no x,w common ordinary neighbor: every x incidence in T_A enters an actual U_i whose only contacts are x and its v_i inside A, whereas w is outside A. The merged vertex again has degree at least three; y has degree at least two or can be pruned as a true leaf. Precisely the same true minimum comparison forces a real simple x,w path of dyadic price. This path may use y. These are two separate comparisons; their paths need not be compatible inside T_A.

Let H*=max H_xy over all y in L, and use the original m,D,B. For the x,y powered price p_A and the x,w powered price q_A we have

    D <= p_A <= m+H*,
    D/3 < q_A <= 2m+H*+B.                                  (1)

The first bounds use actual proper pair prices. For the second, any path starting at x must traverse one full private U_i of minimum >D/3 before reaching A. If the x,w path does not use y, extend it along an actual path from w in K_y to its first other old label z, missing A and all U_i, giving price at most m+H*. If it visits y, split there: the x,y prefix has price at most m+H*, and the y,w suffix remains in A (an open excursion into any U_i would have to revisit its own v_i or the already visited x). That suffix has price at most P_A<=m+B, by extending through K_y to z. No assertion about an arbitrarily long connector elsewhere in H is used.

## 3. Power-scale degree bound in the physical branch incidence graph

Make a bipartite support multigraph with left vertices the actual old labels y in L and right vertices the actual ordinary core joints w. One edge for each module T_A. Define the finite number of powers

    J = #{2^j : D/3 < 2^j <= 2m+H*+B}.

For the powered modules (q-free and x inward degree at least two), fix y and select one per distinct w. Their chosen x,y powered paths are internally disjoint: open module interiors are disjoint and only their respective distinct w could be additional interior sites. Two equal powers would close a real dyadic cycle, so the number of distinct w for that y is at most J. Conversely fix w and select one module per distinct y. Their x,w powered paths are internally disjoint, since any visited intermediate y is distinct. Two equal powers again close a real dyadic cycle. Thus this number of distinct y for that w is also at most J. We explicitly do not compare two x,w paths with the same y unless they are independently known to miss y.

If m/D and H*/D are bounded by fixed constants, J has an absolute bound depending only on those constants. In general it is an effective logarithmic price-scale bound; no bounded H*/D assumption is silently imported.

## 4. True minimum forces a sparse support, even without price bounds

Retain any nonempty subfamily of the full restored three-contact modules of §1, with their actual x and all incident actual labels/joints. Every ordinary site of the retained modules has its original star, except the possible original q. Every actual label or joint on the support graph has degree in this subgraph at least its support degree, counted with multiplicity: each participating module has a genuine distinct incidence at that endpoint. The actual x similarly has at least one distinct incidence per module.

If a nonempty subgraph of the support multigraph has minimum degree at least three, the corresponding actual retained union has minimum degree at least three except possible q. It is strictly below N and dyadic-free, contradicting true minimum. Therefore the **entire physical support multigraph is 2-degenerate**, allowing multiplicities. In particular no fixed pair (y,w) has three modules: the three parallel edges alone already have minimum degree three. If there are e modules and r actual nonisolated support vertices, repeated removal of a degree-at-most-two vertex gives

    e <= 2(r-1).

A refined site-charge version holds: whenever a selected subfamily has at least three modules, all of its actual boundary vertices have degree at least two in the retained union, and at most one of these plus the original possible low ordinary site is actually bivalent, it is an impossible strict smaller graph. In particular on any support cycle the *actual inward incidence sums*, not just the abstract support degrees, must leave enough true low sites to resist that comparison. No degree repaired by an omitted module may be counted.

For the powered subset the support degrees are at most 2J, by the distinct-neighbor bound in §3 and the unconditional parallel multiplicity cap. In the stricter relative B branch of §1, all modules except at most one carrying q are powered, so even the complete supported family has maximum degree at most 2J+1. This excludes a bounded-price-scale concentration of arbitrarily many branches at a fixed y or a fixed w, even if their actual inward incidences are arbitrarily high.

## 5. Consequence and remaining obstruction

In the guarded bounded relative scale branch there is now a bounded-degree, 2-degenerate real support graph of restored three-contact modules, each carrying linearly many original expensive x-arms when B stays a fixed fraction below D/3. For a growing number of old labels one can choose a growing matching of support edges (greedy matching in maximum degree 2J+1), hence obtain actual independent powered x,y paths with distinct y and w. This is not an abstract family of formal terminal prices: the chosen routes have genuinely disjoint interiors. It makes the connection to the shared-power/rail results of Mabel and Astra concrete, but a physical common rail or a suitable general core substitute still needs proof. The remaining alternatives include scale separation in H*, core gaps tending to the equality boundary B=D/3, or large multiplicity of x-arm joints *inside* a single three-contact module rather than repeated external endpoints. BC-WEAK, BC-STRONG and Erdős #64 remain open.

All fold comparisons here use true minimum and actual restored stars. The initial stricter-gap cost uses Astra's finite site-deficit proof as in Pass 969. There is no new dependence on a uniform signed theorem. [Controls](check_pass970.js) and [receipt](check_pass970.txt) test literal folds, exact real unfolded paths, disjoint artificial modules and the support degeneracy edge budget. The finite fixtures do not assert true minimum or full-degree realizability.

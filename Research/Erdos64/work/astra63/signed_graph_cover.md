# Simultaneous fractional detection by balanced simple cycles in arbitrary graphs

This removes the spanning-path hypothesis of the [interval proof](signed_path_cover.md). Work in a finite undirected graph G with an arbitrary bit on each edge. A balanced circuit is a **simple cycle** with bit sum zero. Allow parallel edges and circuits of two distinct parallel edges, but omit loops. Work in the binary cycle space.

**Theorem.** There exist nonnegative weights on balanced circuits such that

* the total weight through any edge is at most 33,
* for **every** linear functional f on the cycle space that is nonzero on some balanced circuit, the total weight of balanced circuits with \(f=1\) is at least one.

All tests use the same weights. In particular one may test for use of a prescribed edge, or use of exactly one among two prescribed edges. One may take integer numerator weights after clearing a common denominator. The theorem does not assert the existence of any balanced circuit in a given graph.

Treat connected components separately. In a connected graph choose a spanning tree. Refer to nontree edges as chords and to their tree paths as columns with rows indexed by tree edges. The fundamental cycle of each chord consists of its column and itself. Color the column odd or even according to that cycle's bit sum. The f-value of a column means the value on that fundamental cycle. Connect two columns in the **overlap graph** when their paths share a tree edge. This graph is on columns, not on the sites of G.

## 1. Experiments on trees

For any tree T use a uniform combination over the binary field of **all even fundamental cycles**. Decompose into edge-disjoint circuits. All of these are balanced, since any circuit in T with only even chords has zero bit by expansion. Give the circuits their expected occurrence weights. This costs at most \(1/2\) per edge by linearity. If an even column has f-value one, the random vector tests one with probability \(1/2\), so the total test weight is at least \(1/2\). The same statements hold conditional on a random T.

Use this experiment with multiplier two on the original T. In analyzing any still undetected f, all even columns have value zero. This property is invariant under exchanges of even columns for tree edges, as are the identities and values of all odd chords. Indeed when a chord j enters T at row p on its path, the new chord corresponding to the departing edge has j's old fundamental cycle. For any other chord i going through p the new fundamental cycle is the old one plus the old cycle of j. Nothing changes for the others. In column notation one may keep the **position** of row p, now representing j. Other columns retain their entry in that position and toggle all other rows of j if their entry at p is one. These identities follow from the fundamental expansion, or cancellation of the single removed tree edge. The new even column corresponding to the departing edge will be called a saved column when needed.

The remaining experiments are all run independently of f. Our detection convention in the proof is that an experiment has detected f when it contributes weight at least one.

## 2. Agreement on overlapping odd columns in one tree

At a cost of at most 16 per edge we can ensure that an undetected f is constant on each connected component of the graph of **odd columns alone**. This step works on an arbitrary spanning tree, not just a path.

Root the spanning tree. Separately in each connected component of the odd overlap graph choose a root column and take graph-distance layers from it. For each layer h starting at 1, project its paths onto the union of paths of preceding layers in this component. This union is a connected subtree and each projection is a nonempty path in edges. Every projected edge is covered by a path of layer \(h-1\), since a smaller layer would make the distance less than h.

Choose a disjoint hitting family as follows. Among the remaining projections choose one whose highest vertex (nearest the tree root) is as deep as possible. Delete all projections sharing an edge with it, including itself, and repeat. Take a random pivot row on each chosen projection, uniformly among its one or two edges incident to its highest vertex. Every deleted projection has probability at least \(1/2\) of containing the corresponding pivot. Indeed it shares an edge below the chosen highest vertex and starts no deeper, so it contains the edge from that vertex toward the shared edge.

Use separate experiments for odd and even h. In one experiment the pivot columns from all its layers have **private pivot rows**, each used by no other such column. Within a layer this follows from disjointness of the projections. Their full paths need not be disjoint. Layers differing by at least two have no common edge. Switch the chosen odd pivots independently with probability \(1/2\). These exchanges commute, since the submatrix on the pivot rows and columns is an identity. In the new tree the fundamental cycle of any nonpivot i is
\[
        C_i+\sum_{j\ {\rm switched},\ p_j\in I_i} C_j,          \tag{1}
\]
where \(I_i\) was its tree path and \(C_j\) denotes a pre-exchange fundamental cycle.

If the asserted agreement fails, choose the first layer h of its component with a value different from the root. Fix a deviating column i. With probability at least \(1/2\) some chosen pivot row in its projection belongs to i and also to an earlier column. At this row two odd columns disagree. One is different in value from the pivot column j there and cannot itself be another pivot. In (1) the two tests, new bit zero and f-value one for that column, are consistent affine equations in the fair switch variables. Switching just j satisfies both. Thus their probability is at least \(1/4\). Use the even-fundamental experiment in the resulting tree with multiplier 16. The test weight is at least \(16/(2\cdot4\cdot2)=1\). The two layer parities together cost at most 16 per edge.

The odd pivots here serve only inside their own experiments. In the tree construction below all basis changes are even.

## 3. Two trees suffice to connect the odd groups

We produce trees \(T_1,T_2\) by even exchanges from T, so that taking the union of their odd overlap graphs connects all odd columns belonging to each original component of the **full** overlap graph. This is the part needed for long chains of intervening even columns. The odd chord set is fixed throughout.

### Forward steps

Work in one original component with some odd columns. Use an active list consisting initially of all its odd columns and enough even columns for the overlap graph on the list to be connected. Reduce the even list to an inclusion-minimal such subset, never using inactive even columns in further forward steps. All columns, including inactive ones, still exist in the full tree matrix.

If there is an active even column, each is a cut vertex of this list's connected overlap graph, separating odd columns. Choose one z such that one component L after its deletion consists entirely of odd columns. For existence one can minimize the order of a component after deletion of an active even column. Any further even cut vertex inside would separate off a smaller component away from the deleted vertex. The other components together are called the exterior.

Choose a row p of z incident also to a member of L. Let A be the nonempty set of members of L incident to p. No exterior column uses **any** row touched by L, since z has been deleted in defining the components. Pivot z into the tree at p. Set the departing edge's column aside as the saved even column j of this step. Among active columns only A was toggled by z at rows other than p. In particular

1. A still shares row position p. Every member of A now meets every exterior component. Indeed at least one row of z meets that component and no such row met L before the pivot.
2. In the new graph on L keep the component containing A. Set aside any other components \(F_1,\ldots,F_a\) as finished groups of odd columns. Their columns did not change at this step. Each such group has a row \(r_b\ne p\) formerly shared with A and contained in z. In fact only shared rows lost by A could have broken these connections in the originally connected L. After the pivot \(r_b\) meets \(F_b\), no other finished group of this step, and no remaining active column. These rows are distinct.
3. The saved column j meets p and all the \(r_b\), by the pivot rule. It is even. Mark these rows as protected. No still active even column uses any of them, so **no future forward pivot changes any entry on these rows**. Future saved columns are zero there. All row positions touched by a finished group are likewise free of remaining active even columns, so that group's internal connectivity persists.

The remaining active list is connected. Minimize its even list again and repeat. Each step removes at least one active even column. In the final tree \(T_1\) the remaining odd list is connected, each finished group is internally connected, and all protected row facts hold. The construction in separate original components does not interfere, since their supports in tree rows were disjoint.

### Recovery steps

Starting in \(T_1\), process the steps **in chronological order**. Skip any step having no finished group. At a step with finished groups, pivot its saved column j into the tree at \(r_1\), **not** at p.

Here are the invariants justifying these operations. A later saved column avoids every earlier protected row and hence is unchanged by earlier recovery pivots. The odd columns active just before the forward step (including its subsequently finished groups) have not changed in any earlier recovery step. Indeed an earlier recovery toggled only odd columns having a one in an earlier finished group's chosen row. All columns still active after that earlier forward step had zero there, and those entries were protected through \(T_1\). Induction over recovery steps proves the assertion. Later recovery operations cannot change the resulting incidences on the present protected rows, because their pivot columns are zero there.

In particular a representative of \(F_1\) on \(r_1\) lacks p and every \(r_b,\ b>1\), before this recovery. It gains all of them. Representatives of the other groups on their \(r_b\), and A on p, remain there since none uses \(r_1\). Thus in the final \(T_2\) a representative of \(F_1\) is joined in the odd overlap graph to A and to a representative of each other group of this step. This need not preserve all edges of the first odd overlap graph. The **union** suffices. Working backwards from the final active component, each set of finished groups is connected to a column that stayed active at their finish, and internally connected in \(T_1\). This proves the two-tree claim.

## 4. Conclusion

Use section 2 on each of \(T_1,T_2\). With section 1 this costs at most \(16+16+1=33\) per edge. An undetected f vanishes on the original even columns and is constant on all original odd columns within each original full overlap component. A simple cycle uses chords of only one such component. Otherwise its fundamental expansion would split it into nonempty even-degree subgraphs with disjoint edge supports, impossible on a simple cycle. A balanced circuit uses an even number of odd chords, so f vanishes on it. This proves the theorem.

All cycle decompositions are into actual simple circuits of a balanced subgraph. No assertion that an arbitrary vector of zero total sign decomposes into balanced cycles is needed. The proof is written. It uses no order test and no assumption on the Erdős–Gyárfás conjecture.


## Finite checks

Run `python -B signed_tree_check.py` with assertions. The [checker](signed_tree_check.py) exercises the two-tree construction in section 3, keeping a full binary representation of all cycles in original coordinates to check each column exchange. It checks the union of both overlap graphs directly. It covers all \(3\times4\) and \(4\times3\) binary matrices with all assignments of chord parity, including nongraphic inputs for that step. It does not enumerate all pivot orders. At seed 640033 it adds 3,000 sampled matrices and 1,000 sampled chains of units designed to require recoveries. The [output](signed_tree_check.txt) includes cases with four groups in one step and up to five recovery steps. This is not a test of all the hitting experiments. The proof received a separate reading.

# An absolute deficit bound for rooted series-parallel lobes

Let `B` be a finite connected simple `K₄`-minor-free graph with a specified root `v` and a marked set `A`. Assume `B` has no `C₄` or `C₈`, and no two distinct marks are joined by a simple physical path of two or six edges. Equivalently the graph obtained by joining a fresh apex to the marks has no `C₄` or `C₈`. Put

    d = Σ_{u≠v} max(0, 3−deg_B(u)−1[u∈A]).

**Theorem (finite-state proof with independent graph replay).** `|E(B)|≤1224d`, hence `|V(B)−{v}|≤1224d`. In particular a nontrivial rooted lobe of this class cannot have zero effective deficit. The bound is independent of maximum degree, order, and the number of bivalent clean marks. There is no assumption about a common modulus for terminal paths.

### Physical series-parallel decomposition

A two-pole object has distinct poles `s,t`; a one-pole object has one root. An unclosed physical pole has no edge yet to the auxiliary apex. Start from a single physical edge with its two ends as poles. The following operations suffice to build every nontrivial rooted connected `K₄`-minor-free graph.

- Form a series join of two two-pole objects by merging one pole from each, and forgetting the merged pole. Form a parallel join by identifying the two pole pairs. Reject a repeated ordinary edge.
- Close one pole of a two-pole object to leave a one-pole object. Graft a one-pole object onto either pole of a two-pole object, preserving both poles of the latter.

For completeness, use the block-cut tree rooted at `v`. A two-connected `K₄`-minor-free block has a two-terminal series-parallel decomposition with **any adjacent pole pair**. Choose its rootward vertex and a neighbor in the block. A bridge is a single edge. Allocate each child block's rooted object to one leaf edge of the parent decomposition incident to its attachment, grafting before that vertex is forgotten. At the overall root, designate one incident block to receive the remaining root blocks by grafts. The root may be the only vertex, an immediate case. This construction does not assume that an arbitrary nonadjacent pair in a series-parallel graph is a valid two-terminal decomposition pair. See Royle and Sokal, Theorem 3.3. [Primary source](https://discovery.ucl.ac.uk/id/eprint/1399078/1/Sokal_130930133.pdf#page=14)

An ordinary vertex reaches its final degree when forgotten. When its degree is two and it is an actual mark, require its edge to the auxiliary apex. At degree at least three ignore its mark, since discarding apex edges preserves exclusions. A forgotten site of degree one, or degree two without an actual mark, is a **paid** operation. These account for at most `d` distinct operations (a vertex is forgotten exactly once). The root remains unclosed. At paid operations we may ignore its apex edge; subsequent graphs are subgraphs of the permitted augmentation. Every operation which forgets a vertex without paying therefore does one of two things: it closes a vertex of degree at least three without adding an edge, or closes a degree-two vertex and adds its physical edge to the apex. No unpaid closure at degree one is allowed.

### Exact small interfaces

A two-pole signature stores both ordinary pole degrees capped at three and, for each of the six possible boundary traces of a path between two of `s,t,x`, its attainable lengths from one through eight. Here `x` is the common auxiliary apex. For each pair the path either avoids the third named site or visits it once, giving six sets in total after identifying reversal. A one-pole signature needs only its capped degree and the lengths of root-to-apex paths through length eight. All sites and edges contributing to these lengths are physical in the augmented graph.

These records are sufficient for every join above. A simple path between surviving boundary sites, or a new simple cycle, restricts within each child to at most one nonempty connected path of edges. Two disjoint nonempty restrictions would have four distinct endpoint sites among that child's at most three boundary sites. Endpoints of the final path lying in a child also belong to that child's boundary. If two pieces meet at a child boundary as consecutive edges on the path, they are a single connected restriction. A whole cycle confined to one child was already checked. Thus one may concatenate at most one oriented boundary path from each operand and the optional new apex edge. The boundary-site order records exactly which intersections to reject. Child interiors are disjoint, so every surviving concatenation is realizable as a simple path or a simple cycle. Reject every new length four or eight cycle. Discard paths longer than eight because positive unit lengths cannot decrease in a join. This establishes compositionality of the signatures. Internal vertices of degree two are permitted by the clean model only if connected to `x` as described.

Starting from one edge, the closure of unpaid two-pole operations without a hole has 15 signatures. None can close a pole unpaid: closing degree two requires that the new pole–apex edge completes neither a three- nor seven-edge path, and closing degree at least three would be automatically possible. Thus there is no nonempty wholly unpaid one-pole object, and grafts add no further signatures in this clean closure. The dependency digraph of the clean signatures is acyclic with longest chain seven. Maximizing the sum of child edge counts over it yields at most **nine ordinary edges** in any wholly unpaid object.

### A single unresolved child

To bound a unary stretch above a paid subtree, replace the subtree initially by an opaque hole with either one or two allowed poles. Give each pole three private stubs and retain no paths between poles or to the apex. This is an upper relaxation: it removes every internal path or cycle that could block later joins and saturates each pole's capped degree. When a site of originally lower degree is subsequently forgotten, saturation can suppress its apex edge and creates no new constraint. A stub's leaf cannot belong to any exterior cycle. Each legal run on a genuine child is therefore also a legal run from this matching-arity relaxed hole.

At each unary step, the only possible clean sibling is one of the 15 two-pole types. For a two-pole hole this permits series with a clean operand on either side, parallel with one, or closing either pole with no sibling. For a one-pole hole graft it at either end of a clean operand. The transition graph reachable from the two opaque holes has **2,306** states, is acyclic, and has longest path **33** operations. If only series and parallel are used there are 1,848 reachable states and longest path 14. The full result incorporates the articulation operations.

In a construction with `d>0`, retain the subtree of all parse nodes with payment somewhere below or at the node. Every leaf of this retained tree is paid, so there are at most `d−1` nodes with two retained children. Mark every paid or branching node, at most `2d−1` nodes. The remaining unary runs each end above a distinct marked node and each have at most 33 operations by the hole computation. Including the possible initial root run gives at most `34(2d−1)` retained nodes in total. Each has at most two wholly unpaid child subtrees. All ordinary edges occur in those children, since single-edge atoms themselves are unpaid and introduce no forgotten vertex. Each such child contains at most nine ordinary edges. This proves `|E(B)|≤2·9·34(2d−1)≤1224d`. If `d=0` the clean one-pole exclusion gives the edgeless root.

### Independent finite verification

The two programs use different graph representations and different tests of acyclicity. Run from the workspace:

```text
python work/shore_push/marked_sp_end_lobes.py
python work/shore_push/marked_sp_literal_audit.py
```

[The signature program](marked_sp_end_lobes.py) enumerates ordered boundary concatenations and length-mask sums. Its full clean closure, maximum edge count and both hole counts are in [the primary log](marked_sp_end_lobes.log). [The separate literal implementation](marked_sp_literal_audit.py) glues actual physical graphs, adds genuine apex edges and does vertex-simple DFS to depth eight. It computes its own signatures, discovers its own clean and hole representatives, and checks acyclicity by indegree deletion and longest-path propagation. It tested 107,515 attempted contexts, reproduced the 15 clean signatures, and independently reproduced the 2,306 states and 33-step maximum. [Literal replay log](marked_sp_literal_audit.log) Neither implementation invokes Lean. The exact-cell theorem concerns the stated class of marked rooted graphs, independent of applications to bounded hanging groups in Erdős #64.

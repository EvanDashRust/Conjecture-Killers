# Bounded two-contact regions in arbitrary graphs

Fix Δ≥3. Take \(C=C_\Delta\ge1\) from
[the linear loss theorem](linear_loss.md), with all its written
dependencies. G below is any finite simple nonempty dyadic-free
graph with maximum degree ≤Δ. There is **no connectivity assumption**.
Use \(\partial U=N_G[U]\setminus U\), counting distinct outside
vertices. Call U minimal here if it is inclusion-minimal among
nonempty sets with \(|\partial U|\le2\), allowing U to be the
entire vertex set. This notion of minimality is only within G.

**Conclusions.**

1. Each such minimal U satisfies \(|U\cup\partial U|\le 4C\).
2. Any set T meeting every such minimal U has size at least
   \(|G|/C-4\). In particular G contains linearly many pairwise
   disjoint minimal regions of bounded size when large. Even the
   sets \(U\cup\partial U\) can be made pairwise disjoint at the
   cost of a constant factor.
3. If G has minimum degree at least three, then in each
   \(U\cup\partial U\) there is a connected simple dyadic-free
   graph of minimum degree at least two with at most two bivalents.
   Thus every hypothetical counterexample of maximum degree Δ
   supplies such a graph of order ≤\(4C_\Delta\). Having one of
   these graphs need not supply a counterexample.

**Completion observation.** In a graph F, suppose a set S of at
least three vertices intersects every nonempty W with at most two
outside neighbors. Add three new vertices forming a clique, each
adjacent to every member of S and to no other old vertex. This
is 3-connected. Upon deleting at most two vertices, every nonempty
component of what remains of F contains a surviving S site, since
otherwise that component would violate the hypothesis. At least
one new vertex survives and connects them all. Hence by the linear
loss theorem \(|F|\le C(1+|S|)\) if F itself is dyadic-free of
maximum degree ≤Δ. The added vertices may have unbounded degree
and the added graph may have dyadic cycles.

For part 1 use \(F=G[U\cup\partial U]\), and mark the boundary
and one vertex of U, extending these marks to three if needed.
Orders less than three are immediate. A nonempty W disjoint from
these marks is a proper subset of U with its entire G neighborhood
retained, so cannot have boundary of size at most two. This gives
part 1. For part 2 every candidate set contains a minimal one.
Extend T to have at least three members when possible, then apply
the observation to F=G. A maximal disjoint collection of minimal
regions has union meeting all minimal regions. By part 1 this gives
at least \((|G|/C-4)/(4C)\) disjoint regions. Each enlarged region
has ≤4C sites, each belonging to at most Δ+1 of the enlarged
regions since the interiors are disjoint. Greedy thinning proves
the final disjointness assertion.

For part 3 a singleton cannot have boundary ≤2. The interior U
is connected by minimality. If a boundary site had only one
neighbor u in U, then \(U-\{u\}\) would be nonempty with boundary
in \(\{u\}\cup(\partial U-\{\text{that site}\})\), impossible.
Retain all edges in U and between U and its boundary. Interior
degrees are unchanged and boundary degrees at least two, as needed.

In particular, if there is even one graph of maximum degree ≤Δ,
minimum degree ≥2 and at most two bivalents with no dyadic, its
**minimum order within that class is at most \(4C_\Delta\)**.
In a minimum take S to be the bivalents and enough further sites
to total three. If some nonempty W avoids S with boundary of size
at most two, a minimal U in W gives the part 3 construction since
all its interior sites have degree ≥3. It omits at least one S site,
contrary to the minimum. Thus the completion observation applies.
This argument uses no bound on the order of the unrestricted
two-defect minimum. Compare the
[additional separator restrictions](../shore_push/UnrestrictedPoleCuts.md).

This is an ineffective order bound. A proof that no such finite
two-defect graph exists, or a way to rule out all uses of the
surviving regions in a minimum-degree-three graph, is still needed.

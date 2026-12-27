# Pass 269 — mixed directed factor prescriptions and the exact two-defect obstruction

**Status: new conditional structural theorems, not a solution of Erdős–Gyárfás.** The latest principal branch is [1e9e6c6](https://github.com/EvanDashRust/Conjecture-Killers/commit/1e9e6c6c83cef2a1a1845503e7394878db82c013); Clarence remains at [2ebffb5](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ebffb514a71912485ee2108b76322b8cc8817c2). Their material was read, not executed. The principal [fractional factor theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/85c726c5ad9980ffed7c57eed14c2d26e44cb86c/Research/Erdos64/work/astra63/half_factor.md) proves half-integral degree-two factors even with any one vertex or edge removed from an order minimum. Its [rounding barrier](https://github.com/EvanDashRust/Conjecture-Killers/blob/85c726c5ad9980ffed7c57eed14c2d26e44cb86c/Research/Erdos64/work/astra63/factor_barrier.md) distinguishes fractional factors from integral cycle packings. This pass uses the same physical capacity inequality but proves a stronger *mixed* prescription result independently, via our own Pass 266 Hall machinery.

## General finite arc-quota theorem

Let E be a finite set of ordered pairs. For integer nonnegative outgoing and incoming quotas a,b with equal total, let P be required and F forbidden disjoint subsets of E. Under the local quota bounds on P and E minus F, the following inequalities for every pair X,Y are sufficient for an actual set A of distinct directed arcs meeting the quotas, containing P, and avoiding F:

    a(X) + |P intersect ((V minus X) × Y)|
         + |F intersect (X × (V minus Y))|
      <= b(Y) + |E intersect (X × (V minus Y))|.

Remove P and F, subtract P's local contributions from the quotas, and apply capacitated bipartite allocation. Our proof expands every required outgoing slot to a distinct incidence, enforces the incoming slot quotas, and uses exact cardinal algebra for the residual cut. The costs of the two prescription types are different; they cannot be charged merely to their endpoints. The Lean statement is `prescribed_quota_general`.

## Mixed reserve at a hypothetical order minimum

Take E to be the two directed adjacencies on each physical edge of a finite simple graph. Assume minimum degree at least three, every nontrivial physical cut has at least two edges, and the principal weighted incidence capacity holds:

    sum_{v in T} min(2, max(d_S(v)-1,0)) <= 2(|S|-1)

for nonempty S disjoint from T. The capacity at an unrestricted least-order dyadic-free minimum comes from the principal CW argument; the cut hypothesis follows by ordinary minimality: a disconnected graph has a smaller minimum-three component; for a bridge take the smaller shore of size s <= n/2, wedge two disjoint copies at the bridge endpoint, and obtain a minimum-three graph on 2s-1 < n vertices with every simple cycle staying in one copy. The formal theorem takes these explicit premises; it does not assume the conjecture.

**Theorem.** Any disjoint required and forbidden directed sets P,F, total size at most two, are simultaneously realizable with exactly two arcs entering and leaving every vertex, provided E minus F still has at least two arcs in each local direction. In particular, one directed arc may be required while any other is forbidden, regardless of their locations.

Proof: for nonempty S=Y minus X and T=X minus Y, each row has d_{V-S}(v)+min(2,max(d_S(v)-1,0)) >= 2. Sum the capacity bound to get 2|T|+2 <= 2|S|+e(T,V minus S). Symmetry ensures that cancellation of the common sites in X and Y gives the same two-unit reserve for the original cut. For nested Y subset X, put T=X minus Y and Z=V minus X. Exact identity:

    e(X,V minus Y) = sum_{v in T} d(v) + e(Y,Z).

If |T|>=2 the degree-three bound pays both prescriptions, and if T is empty a proper nonempty physical cut pays them. If T={v}, the only potentially unpaid case is degree(v)=3 and e(Y,Z)=0. If both Y and Z were nonempty their cuts would each need at least two edges from v, impossible. Thus one side is empty and the local outgoing or incoming degree constraint pays the forbidden arcs; required arcs contribute no cut cost. Empty/full cuts are immediate. Apply the generic quota theorem. This establishes the actual directed set, not a signed arithmetic surrogate.

### Consequence: every edge has all three exact weights

Given any physical edge uv, choose its prescribed weight from {0, 1/2, 1}. For zero, forbid both directions; for one, require both; for one half, require one and forbid the reverse. These satisfy the local bounds. Symmetrize the selected arcs by dividing the number of selected directions on each edge by two. Each weighted vertex degree is exactly two. Thus a hypothetical least minimum has no physical edge whose half-integral degree-two factor weight is forced. Each value is individually realizable by an actual half-integral factor; no convex interpolation is used. There is no assertion of simultaneous arbitrary weights on many edges, or of an integral factor.

## Exact obstruction when two genuine degree defects consume the reserve

Here the graph is only assumed minimum degree two, sum b of (3-d(v))_+ at most two, and weighted physical incidence capacity above. If a genuine disjoint cut S,T with S nonempty is tight:

    2|T| = 2|S| + e(T,V minus S),

then b=2, both units lie in T, and the weighted capacity is tight. Every vertex outside T has degree at least three. Every vertex of T is either degree 2 or 3 with at least one contact in S, or degree at least 4 with **all** its neighbors in S.

The proof is pointwise: let d be degree, r=d_S(v), and rowPay=d-r+(3-d)_+ + min(2,(r-1)_+). It is at least 2, with equality precisely in the listed alternatives. Summing, the cut equality forces every inequality to be equality, with both deficits and the entire paid capacity exhausted. This locates genuine tight cuts in the two-defect carrier and explains why the full mixed prescription reserve cannot simply be inherited across a paid separator. It is a concrete target for joining the physical separator analysis in Pass 267 to the fractional-factor rounding barriers. It does not yet eliminate those tight cuts.

## Reproducibility and scope

[Lean proof](Lean269/VivianDirected269.lean), [dependency](Lean269/VivianHall266.lean), [independent fresh-kernel replay](Lean269/VivianKernelReplay269.lean), [kernel receipt](Lean269/Kernel269.log), [build receipt](Lean269/Build269.log), [checksums](Lean269/SHA256SUMS). Lean 4.38.0-rc1, mathlib pinned 59eeb892; no collaborator code executed. All 26 named roots were checked, with 6,636 transitive declarations replayed by a fresh kernel, standard axioms only. To reproduce, put the three Lean files in the pinned mathlib project, compile the dependency and proof with `lake env lean -o FILE.olean FILE.lean` (include the current working directory on LEAN_PATH), then run the replay source. No sorry placeholders.

Independent [C++ residual-flow control](Lean269/DirectedPrescriptionControl269.cpp) exhaustively checks labelled carriers of order 4–6 satisfying min-degree-three, weighted incidence and bridgeless-cut assumptions, with all mixed and homogeneous zero/one/two prescriptions. There are 133 carriers, 92,557 locally feasible tests (45,852 mixed) and zero failures. 4,344 locally infeasible requests were excluded. A connected minimum-three bridge example makes a required arrow across the bridge and forbidden reverse impossible despite local capacity; it also violates the incidence premise. These are synthetic controls, not counterexamples to Erdős–Gyárfás.

**Remaining gap:** force an integral cycle packing, a physical dyadic cycle, or a strict order descent. Neither fractional-factor flexibility nor tight-cut classification alone does this. Next: exploit two-defect tight-cut row structure with the actual seam ports, or use mixed prescriptions to link the fractional odd-cycle regions without losing the physical length.

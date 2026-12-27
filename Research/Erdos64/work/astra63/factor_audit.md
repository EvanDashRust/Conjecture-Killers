# Fractional factors and the Tutte barrier

**Verdict.** The two notes pass my independent review at
[85c726c](https://github.com/EvanDashRust/Conjecture-Killers/commit/85c726c5ad9980ffed7c57eed14c2d26e44cb86c).
The construction with arbitrary bounded replacements and the construction
with prescribed cyclic cut lower bound are separate controls. For even
\(c\), the latter has minimum cyclic cut \(c+1\), satisfying the stated
condition of at least \(c\). It does not show sharpness for the different
condition of minimum cyclic cut **exactly** that even integer.

## Half-factor cuts

For disjoint \(S,T\), the pointwise inequality holds by splitting
\(d_S(v)\) into 0, 1, 2, or at least 3. The weighted incidence bound
applies to precisely these two disjoint sets. For \(S\ne\varnothing\)
let \(\Delta_U=\sum_{u\in U}(2-q(u))\). Then
\[
 q(T)-q(S)\le e(T,V\setminus S) - (2-b-\Delta_S+\Delta_T).
\]
The reserve is at least the stated prescription allowance. For arbitrary
\(X,Y\), the terms \(T\to I\) and \(I\to T\) in the overlap identity
match by symmetry. After reserving prescribed arcs, the extra demand is
exactly the number of reserved arcs entering \(Y\) from outside \(X\).
When \(Y\subseteq X\), symmetry places those arcs under the extra
\(e(I,V\setminus(X\cup Y))\) term. This includes empty sides.

The outgoing slots and rejected-incoming slots really do form one
assignment. There are exactly as many slots as available directed edges,
including after reservations because the two residual quota totals agree.
The symmetric weights give the required requests, and a zero-request
site uses no edge. Averaging over separately forcing and deleting each
edge works for the all-two requests at a minimum. Euler-trail perturbations
are valid for the unprescribed half-integral solutions. They need not
preserve any additional prescriptions, which the note does not require.

## Tutte normalization and a small strengthening

The statement of [Tutte's theorem in Hao–Ma–Shan–Yang, Theorem 3](https://arxiv.org/pdf/2507.00395#page=3)
uses the parity of the **number of incidences** with T and the same
deficiency as factor_barrier.md. The two degree identities
\[
 3s+x(S)=2e(S)+e(S,T)+\sum i_C,\qquad
 3t+x(T)=2e(T)+e(S,T)+\sum j_C
\]
give (1) directly. The parity of \(\eta\) follows from the second.
The only potentially negative charge is \(j_C=1,i_C=0\), excluded
by bridgelessness.

On moving a vertex to S the new odd count inside its former component
has parity \(\epsilon-j\). On moving it to T that parity is
\(\epsilon-j+k\). These checks include the empty remainder. Both
moves strictly increase \(\eta\) at the chosen maximal bad pair, so
\(j\le1\) and \(k+j\ge3\). In an even component first \(j=0\) follows,
then \(k\ge4\), violating independence of the high vertices.

There is a slightly sharper form of (3). Let \(z\) count the vertices
of T seeing no S neighbor, and put
\(l=\sum_{v\in T}(d_S(v)-3)_+\). The exact charge is
\(e(S,T)-l-t+z\), so
\[
 h\ge4+z+x(T)-l
   =4+z+\sum_{v\in T}\min(d(v)-3,d_{G-S}(v)).
\]
In particular odd components exist before the argument forcing
\(\eta=-2\). With an odd component, moving an endpoint with \(j=1\)
to S increases \(\eta\) by at most two, so \(\eta=-2\) and its new
odd count is zero. The same reasoning works for \(k+j=3\) on moving
to T.

Equation (4) can be written with equality for this normalized pair.
Every nonclean component costs at least one. In particular the
no-cyclic-three-cut conclusion for excess through six follows from
the clean-component count even when a cyclic two-cut is allowed.
One need not silently assume cyclic connectivity four in that statement.

For \(c>3\) let \(j_*\) be the least odd integer at least c and suppose
equality in (5). The positive charge per component forces \(h=4\).
Every high vertex is in S, both S and T are independent, and every
residual vertex is cubic in G and misses S. Each component then has
exactly \(j_*\) distinct ports. The identity for \(\eta\) gives
\(t=s+2j_*-1\). The sharper count above gives \(z=0\), so every
T site sees S. For \(c=3\) the per-component lower charge is zero,
and equality alone does not impose this four-component conclusion.

## Concrete graph

I reproduced the original receipt and independently traversed the
entire Cayley graph using column coordinates and normalization by
simultaneous sign. The traversal finds 150348 distinct sites, 8844
rings of order 17, and 17 different ring neighbors for each ring.
The shortest mixed simple cycle has length **20**. Indeed every
cycle using a b-edge translates to one through the identity b-edge,
and deleting that edge reduces the question to the shortest path
between its ends. This independently implies the mixed-cycle exclusion
through 18 without the reduced-word argument.

In the graph before adding the seven new seams the actual minima
between exposed sites, consecutive exposed sites and port pairs are
respectively 11, 17 and 16. The weaker bounds 9, 16 and 15 in the
note suffice. Each listed terminal word gives an actual simple path
of its stated length with no internal exposed site. In particular the
28-path closes the claimed 32-cycle through two distinct T sites and v.

The arc-transitive argument for the ring quotient uses translates
under the whole transitive automorphism group. With unequal overlapping
minimum shores the difference sets are themselves minimum shores.
For a smallest nontrivial such shore, those differences and then the
intersection must be singletons, giving the impossible two-site cut.
This verifies the bound 18 for nontrivial cuts. One side loses at most
eight edges to the deleted ring. The remaining cut is at least ten,
and after deleting another ring it is at least two. Consequently an
edge cut of size at most three in the cubic cap can only separate a
singleton. Even if a ring splits, the apex must remain with the intact
rings because its three contacts are in different rings. Each site of
the fragment on the opposite side contributes an exterior edge.

The ring capacity calculation counts internal charges by distance-two
edges in an odd cycle. A new charge on a ring requires an active ring
and an external branch contact. Ring branches have only one external
slot apiece. T branches cost at most one slot per active ring, and the
center contribution is truncated at two. If neither centers nor T are
selected and just one ring is active, no exterior site has two of its
contacts. The same reasoning holds with several independent centers
and in the large-girth family.

For the split high centers, the subdivided old connecting edges have
pairwise distinct physical endpoints in the expanded cubic graph.
A 3-connected graph remains connected under any mixed two vertex/edge
deletions by the vertex-to-edge connectivity bound after deleting the
vertices. Each surviving center still reaches an intact subdivision.
If a surviving subdivider loses both old endpoints, its center survives.
With all centers removed the old cubic graph with subdivisions has no
two-cut except one isolating a subdivider. Adding back any subset of
centers gives the claimed induced-defect alternatives. This justifies
the weak-exterior test on the stated size range.

## Arbitrary cutoff and simultaneous replacements

Direct counting in one sparse capped seed gives
\[
 |V|=9d-3L-28,\quad \#\{\text{cubic sites}\}=32+6B,\quad
 r_i=9d-9B-120 .
\]
The detours are disjoint and leave an ordinary gap between their
endpoints. The length condition \(d\ge64L\) leaves room even for the
last detour on the shorter branch. The internal nontriangle cycles
have the claimed prices strictly between \(D/2\) and D. For a terminal
pair the two long arm choices add to at least \(D+28\), the two short
ones give \(D-2L\), and the cross sums give exactly the specified
near-D offsets. In particular \(D-4\) is absent.

Adjoining the temporary apex gives three independent routes and extra
ears, hence 2-connectivity. The cubic sites alone induce a forest.
Equality in the deficit-three test with one bivalent leaves at most
three sites, giving a singleton or triangle. Adding a pendant path
of length p increases the missing-slot count by p, including the new
leaf and the old bivalent that became cubic. The inequality for subsets
meeting both parts is at least four. Thus the final common order formula
is correct even though the cubic count changes on the padded seeds.

For the auxiliary Cayley graph the truncated letter involutions certify
the absence of reduced relations through M by evaluation at the empty
word. For the vertex-separator argument take all automorphic images.
An overlap with disjoint exteriors bounds the intersection by the cut
size and then the degree by three times that size minus one. An overlap
with common exterior yields a smaller fragment by submodularity.
This gives the stated mixed-deletion connectivity. The unsplit
expansions in a small cut lie on one side. The savings among p split
pieces are at most \(2(p-1)\) for \(p\le3\). This proves the cut
classification for the cap. A link-using cycle or terminal path
projects to a nonempty closed trail since both terminals are inside
the distinguished expansion. Its length exceeds M. A shortest quotient
cycle can be chosen away from the distinguished expansion by placing
that expansion off the cycle, giving the independent large dyadic.

The claims about replacements retain the outside skeleton. For k at
least two, the largest visited scale D dominates and the other scales
are bounded by the geometric series, placing the cycle strictly between
D and \(2D\). For a retained pole and a replacement with internal
passage length \(b\le B-1\), the old offset \(b+6\) belongs to the
available range. The two-pole cycle uses exactly six extra edges and
never enters any other replacement. Duplicating a retained pole uses
the two offsets 3, giving \(2D_i\le M\). Replacing all four poles or
changing the outside skeleton is a different test.

The capacity proof by disjoint routes to triangle detours is valid.
At an incident T site the two paths may start at the same vertex, but
a first missing edge uses a distinct incidence on each path. For a center
in W only \(3-l\) is charged at the center. Divisibility of
\(2\alpha+\beta\) by three raises the resulting \(3+l\) to six.
With the center outside both sets a failure would require a bipartite
induced nontrivial shore of cut three. The noncrossing and cap arguments
exclude this since both sides contain an odd cycle.

## Cyclic sharpness

For the last construction, each split ring costs at least two. Deleting
its label and the cut links between intact rings costs fewer than j
deletions in \(Q-w\), so rounding each split ring to its intact side
does not increase the cut. A whole piece opposite v would cost at least
j, one per different incident T. Otherwise that side has just fragments
and T. Their old links form a forest, and no tree can have two exposed
rings because their distance before adding pairs is at least \(g-2\).
Thus each tree has at most one possible additional attachment. These
attachments to independent T sites or through disjoint paired seams
cannot close a cycle. A whole pole cut realizes j and separates cycles.
The same rounding for the cubic suppressed graph rules out cuts of
size one or two. Its four-label multigraph contains the simple
\(K_4\), which suffices. The 3-vertex-connectivity and induced-defect
arguments survive restoring all subdivisions and the center.

## Reproduction and limits

~~~text
python -B check_factor_barrier.py
python -B check_factor_audit.py
lean BarrierArithmetic.lean
~~~

The extra Python control reads the printed terminal words from the
original verifier, then checks them on the independently generated graph.
BarrierArithmetic.lean checks the linear identities and implications,
parity, sharpness arithmetic and scale inequalities from the stated
hypotheses. It passed Lean 4.34.1, 4.33.1 and 4.36.0. I did not repeat
the full Mathlib pipeline. The barrier geometry and infinite families
remain written arguments. The controls do not disprove existence of a
spanning 2-factor at an actual unrestricted minimum.

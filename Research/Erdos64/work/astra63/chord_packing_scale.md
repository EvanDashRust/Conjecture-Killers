# Short chorded cycles on the scale of the packing number

30 December 2026 UTC. This changes the logarithmic
parameter in [the short chorded cycle theorem](short_chorded.md)
from order to vertex-disjoint cycle packing number.
No maximum-degree bound or minimum-order comparison
is used. The proof applies to disconnected graphs.

## 1. Statement

Let G be finite and simple, with n vertices and
at most q pairwise vertex-disjoint cycles. For any
graph J put
\[
  r(J)=|E(J)|-|V(J)|+\#\{\text{connected components of }J\}.
\]
For \(0<\epsilon\le1\) let
\[
   L=\left\lceil\frac{600}{\epsilon}
               \log_2\frac{2+q}{\epsilon}\right\rceil .
\]
Every subgraph J of G of girth above L has
\(r(J)\le\epsilon |V(J)|\le\epsilon n\).
Forests have infinite girth. In particular the
[robust chorded-cycle result](short_chorded.md#1-result)
holds with the length scale \(O(\log(2+q))\).
In fact let \(m=|E(G)|\), let d count sites below
degree three and let \(z=\sum_v(3-\deg_G v)_+\).
At \(\epsilon=1/100\), absence of a simple cycle
of length at most \(3L\) with a chord implies
\[
                          n\le18d,\qquad m\le26d,\qquad n\le9z .
\]

The bound is stated using an upper bound on the
packing number. No maximum packing has to be found
in the proof. In particular there is no assertion
that packings in a split graph lift as packings
to the original vertices.

## 2. A girth bound for cycle rank

It suffices to prove the claimed bound on G itself.
Indeed the packing assumption descends to every
subgraph. Suppose \(r(G)>\epsilon n\), hence
\(n\ge1\) and \(q\ge1\). We will show that G has
a cycle of length at most L.

First recall the [ordinary order-scale rank bound](short_chorded.md#2-short-cycles-and-splitting).
For clarity, on **any** graph of order at most n
and rank greater than \(\epsilon n/3\), a cycle
exists with length at most
\[
                T=2\left\lceil\frac{6}{\epsilon}
                              \log_2(2n)\right\rceil+1
                    \le\frac{15}{\epsilon}\log_2(2n).
\]
Otherwise in every nonempty remainder take a vertex.
Among the first \((T-1)/2\) consecutive pairs of
balls of increasing radii from zero there is a pair
\(B_j,B_{j+1}\) with
\(|B_{j+1}|\le(1+\epsilon/3)|B_j|\).
Continued faster growth would exceed n, using
\(\ln(1+\epsilon/3)\ge\epsilon/6\).
The induced larger ball is a tree by the girth
assumption. Each vertex of its last layer has
one edge back into the smaller ball. Peel off
the smaller ball, charging at most
\(\epsilon|B_j|/3\) edges to the later remainder.
Deleting these charged edges throughout leaves
a forest, proving the stated order-scale claim.

Use this claim repeatedly, taking out the vertices of
one such cycle whenever the **remaining** rank is
above \(\epsilon n/3\). The removed vertex set S
has size \(s\le qT\), since the chosen cycles are
vertex-disjoint. The remainder can now be made a
forest by deleting at most \(\epsilon n/3\) edges.
We retain all vertices of S and all edges incident
to S in these and the next edge deletions.

Set \(R=\lceil3/\epsilon\rceil\). Root the
remaining forest outside S arbitrarily in each
tree. For one residue of child depth modulo R,
remove all the corresponding parent edges. Choose
a least-populous residue, so at most \(n/R\)
edges are removed. The new components are trees
of diameter at most \(2R\), even if a single
root has arbitrarily many children.

We may now assume girth greater than \(4R+4\),
since \(4R+4\le L\). Contract each of these
trees to one point. Each tree has at most one
incidence to any particular member of S, or there
would be a simple cycle of length at most \(2R+2\).
No two trees see the same two distinct members
of S, since the two in-tree paths and four
incidences would give a cycle of length at most
\(4R+4\). The in-tree path may be trivial when
its two contacts coincide. The two trees are
disjoint and the vertices in S are distinct, so
this cycle is simple even in the trivial cases.

Contraction preserves rank. A forest of the
contracted graph is obtained by omitting all
edges inside S and keeping at most one incidence
from each contracted tree. The first omission
costs at most \(\binom s2\) edges. For a tree
with b neighbors in S the second costs
\((b-1)_+\le\binom b2\), and these latter
binomial coefficients sum to at most
\(\binom s2\) by pair uniqueness. This counts
even an arbitrary number of one-contact
or isolated trees without paying once per tree.
Restoring the earlier deleted edges increases
rank by at most their count, hence
\[
          \epsilon n< r(G)
             \le 2\epsilon n/3+2\binom s2
             \le 2\epsilon n/3+q^2 T^2 .
\]
In particular
\[
                      n<675\epsilon^{-3}q^2\log_2^2(2n).
\]
Use \(\log_2(2n)\le4n^{1/4}\), which follows
by writing \(x=\ln(n)/4\) and using
\(xe^{-x}\le1/\mathrm{e}\). Thus
\[
           \sqrt n<10800\epsilon^{-3}q^2,\qquad
           \log_2(2n)<28+6\log_2(1/\epsilon)+4\log_2 q .
\]
Consequently \(T\le L\). The first removed cycle
in the packing argument already has the desired
length. This proves the rank estimate.


## 3. Use before and after splitting

Here is the transfer to the chorded-cycle proof.
Take \(0<\epsilon\le1/32\) and use L from §1 with
the original packing bound q throughout.
Use \(H=G\), with all its edges retained.
Assume H has no chorded cycle of
length at most \(3L\).

Keep the edges of H on cycles of length at most L
and split each vertex into the classes of its
incidences generated by belonging to a common such
cycle through the vertex, omitting empty classes.
Call the resulting graph X. The short cycles
used to peel H persist in X. As in
[the short-cycle argument](short_chorded.md),
\[
                 r(X)\ge r(H)-\epsilon n .
\]
Indeed delete one edge of a remaining short cycle
at a time, each time lowering rank by one.
The final graph has girth above L so §2 applies.
All these cycles in their original edge coordinates
lift into X, and are independent because a deleted
edge on each cycle does not occur in later cycles.

Every vertex of X has degree at least two. Let b
be its number of bivalents and F its induced
subgraph on all vertices of degree at least three.
As before, F has girth above L. In detail, a short
cycle in F projects to a closed trail in H. Any
proper simple cycle within its edge set would
lift on those very edges to X, impossible within a
simple cycle of X. Thus it projects simply. Every
vertex of that projected cycle would have a proper
ear of length at most L because some short cycle
in its incidence class pairs one of the two cycle edges
with an extra edge there. Follow the latter to the
first other contact. Apply the minimum-span
argument in H itself. An ear between adjacent
vertices makes their edge a chord. Otherwise
take the next vertex along a shortest spanned
arc. Its own ear ends outside this arc by
minimality. If the ears meet internally, their
initial portions give a path between two adjacent
sites off the cycle. If disjoint, use both ears
and the two old arcs avoiding the adjacent gap
and its opposite gap. In both cases a chorded
cycle of length at most \(3L\) results.

**The graph on which to apply §2 is the original
edge projection of F.** Let J consist of those
same edges with their H endpoints. Every cycle
of J of length at most L would itself lift as
a cycle in X with all edges in F. Consequently
J also has girth above L. Its vertex-disjoint
cycle packing is bounded by q in the original graph.
Identifying vertices cannot lower cycle rank when
the edges are preserved. Here there are no loops
or parallel edges after projection since the
edges were distinct original edges of the simple H.
Deleting one edge at each bivalent of X leaves all
cycles inside F, so
\[
                  r(X)\le b+r(F)\le b+r(J)\le b+\epsilon n.
\]
This avoids applying the packing bound to X.

For the constants let \(c_X\) count components of X.
At an old site v let t denote its number of created
classes, l its number of discarded edge incidences,
and \(b_v\) the number of bivalent classes.
For \(z_v=(3-\deg_H v)_+\),
\[
                         t-1+l/2\ge (b_v-z_v)/2 .
\]
For \(t\ge2\) this follows from \(b_v\le t\).
For one class of size two, either a further
incidence was discarded or \(z_v=1\). One
larger class costs nothing. For \(t=0\) use
\(l+z_v\ge3\). These checks also work replacing
\(z_v\) by twice the low-site indicator. Summing
and using the rank difference gives
\(b\le2c_X+2\epsilon n+\min(z,2d)\).
On a component of X of order a with h bivalents,
the same edge projection on its high vertices gives
rank at most \(h+\epsilon a\), since its projected
high graph has at most a vertices. On the other hand
the degree sum gives rank at least \(1+(a-h)/2\).
If \(h\le2\) this gives \(a\le4\). A triangle
alone has three bivalents, and on four vertices
at least five edges are necessary. These contain
a chorded four-cycle. The four-cycle
projects simply and its chord remains a chord.
Thus \(c_X\le b/3\), whence
\(b\le6\epsilon n+3\min(z,2d)\). Finally
\[
       m-n\le r(H)\le b+2\epsilon n
                       \le8\epsilon n+3\min(z,2d).
\]
Combining with \(2m\ge3n-\min(z,3d)\) gives
\((1/2-8\epsilon)n\le\min(3.5z,7.5d)\).
At \(\epsilon=1/32\) this proves \(n\le30d\),
\(m\le44d\) and \(n\le14z\), sufficient for the
original robust result. At \(\epsilon=1/100\)
this proves the three estimates in §1.

At \(\epsilon=1/100\) every monotone deletion argument in the robust
theorem can keep the original L since q never
increases. For instance with minimum degree at
least three, successively deleting only a witnessing
chord until no such cycle remains takes at least
\(n/18\) distinct chord edges, by the deficiency
increase of at most two per deletion. This need
not be a disjoint collection of supporting cycles.
In a cubic graph an inclusion-maximal packing of
vertex-disjoint such cycles covers at least
\(n/10\) vertices, since each covered vertex has
at most one edge to the uncovered remainder.
This vertex coverage relies on the degree assumption.
For instance \(K_{3,t}\) with \(t\ge3\) has minimum
degree three and packing number one. Every cycle
uses at least two of the three vertices in the
smaller part, and every chorded cycle has length
six. This example contains squares and supplies no
dyadic-free candidate.

The [finite controls](check_chord_packing_scale.py)
and [receipt](check_chord_packing_scale.txt) compare
the actual edge projection, rank and cycle packing
on all graphs through order five starting at two,
and on sampled graphs of orders six and seven.
In 114 tested graph and cutoff combinations,
splitting increased the packing number. This is
why the projected high subgraph J is used.
The remaining checks exercise the forest cut
and contraction counts on subdivided graphs
and the numerical cutoff inequalities. They do
not constitute an independent proof of the
asymptotic statement.

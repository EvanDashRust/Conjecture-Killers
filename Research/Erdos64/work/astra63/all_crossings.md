# All four proper distances are bounded

Use the setting of the [one-crossing proof](port_variation.md).
Assume also that sums of proper lengths for a perfect matching
have spread at most \(2w\), over both matchings. The two paths
may be chosen separately. Thus a sum of two proper lengths varies
by at most \(2w\) when the left labels and the right labels are
each preserved as multisets. If a side repeats one label the two
individual spreads give this directly.

**Theorem.** Every proper length in this four-port region is at most
\[
                 M(w)=2(K+w+C+1)+N+7w .
\]
Here \(N=(w+1)^2,\ C=N+2w,\ K=2^{2w+2}(2C+1)\). Exclusion of
simple dyadics through \(2K\) suffices.

## Both labels in a branch

In a one-sided branch with outlet \(v\), one label supplies
a path of length at most \(K\) to \(v\) by the branch bound.
Consequently every path through this branch to that label has
length at most \(K+w\). For any path from \(v\) to either label,
look at the last ordinary block used before the final spoke. It
contributes at most \(C\) edges by the entrance bound, or one if
it is a bridge. At its parent the same prefix can be extended
through this child component to the short label since that
component touches both ports by 3-connectivity. The extension is
simple because the child component is below its parent in the
block tree. Thus the prefix has length at most \(K+w\). Every
branch path has length at most \(L=K+w+C+1\).

## Distances between contacts in the retained component

Take any connected component \(D\) of the nonports. Use the
monochromatic-component argument in the one-crossing proof. If
there is a site \(u\) at which all components of \(D-u\)
are monochromatic, each proper path through \(D\) uses at most one
branch or direct link per side of \(u\), hence has length at most
\(2L\). This covers the one-site case. Otherwise take the
retained connected graph \(D'\), with the two poles \(s,t\) of
that proof. Every proper path through \(D\) starts and ends by
links of length at most \(L\) and between them uses a simple path
in \(D'\), since a deleted component has only one outlet in \(D'\)
and sees only one side. A one-site \(D'\) therefore suffices as well.

In \(D'\) call neighbors of \(s\) left contacts and neighbors of
\(t\) right contacts. Links on opposite sides have disjoint interiors
and avoid \(D'\) internally.

* For any left and right contacts \(u,v\), all simple \(u,v\)
  paths in \(D'\) have spread at most \(w\), by attaching fixed
  links. A trivial path is used if the contacts coincide.
* For two left and two right contacts the two sums of paired
  **distances in \(D'\)** differ by at most \(2w\). Take shortest
  paths and use the same four links for both sums. Their lengths
  cancel even if the labels repeat.

Every component after deleting any site of \(D'\) contains both
kinds of contacts, by 3-connectivity after adding the two poles
and edge \(st\).

Any two distinct cutvertices \(p,q\) of \(D'\) have distance at
most \(w\). Take a component of \(D'-p\) away from \(q\) and a
component of \(D'-q\) away from \(p\). Choose one contact of each
kind in each component. The crossed pairing has distance sum
equal to the four distances to the respective cutvertices plus
\(2\operatorname{dist}(p,q)\). The local pairing has sum at most
the same four distances, by the triangle inequality. Apply the
second observation.

In any nonbridge block \(B\) of \(D'\), project each contact to
its unique attachment in \(B\), leaving contacts of \(B\) in
place. In particular each cutvertex in \(B\) is a projection of
both kinds. There are at least two distinct projections of each
kind, since otherwise deleting the sole one strands part of
\(B\) without contacts of that kind.

Any two distinct left projections \(p,q\) have distance at most
\(w\) in \(B\). If a right projection \(r\) is distinct from
both, all paths from \(p\) to \(r\) in \(B\) have spread at most
\(w\), and likewise from \(q\). Fixed tails to original contacts
meet the block only at their projections and are disjoint for
distinct projections. The two-entrance cycle argument of the
[branch proof](port_variation.md) with root \(r\) now applies.
Otherwise both \(p,q\) carry right projections too. Use one contact
of each kind projecting to each. The crossed sum exceeds the local
one by at least twice the distance in \(B\), just as for two
cutvertices. Excursions outside the block cannot shorten that
distance since each outside component has only one attachment.
This proves the bound. For bridges it holds directly.

Therefore any two left contacts of \(D'\) have distance at most
\(3w\). If they do not share a block, go to the first and last
cutvertices of their block chain at cost at most \(w\) each,
then use the cutvertex bound. The same holds on the right.
By the distinguished-edge argument applied to the two poles,
some opposite contacts have distance at most \(N\) in \(D'\).
Thus all opposite contacts have distance at most \(N+6w\).
Adding the spread and the two terminal links proves the theorem.
Direct edges between ports also satisfy the bound.

## Consequence for terminal distance

For the [disjoint chain](separator_budget.md) in a dyadic-free
graph with \(b\le2d\), each \(B_i-A_i\le8-2(k-1)\)
since \(G_i\ge3A_i\). This bounds both the matching-sum and
individual spreads. For \(k=1\) we already have \(d\le4\).
For \(k=2,3,4\) one can always use
\(d\le2+kM(10-2k)\), by concatenating proper paths between
the actual consecutive ports. The values of \(M\) are respectively
4,030,691, 137,345 and 3,511. Thus **\(d\le8,061,384\)**
regardless of order or maximum degree in this class. The large
constant is an upper bound from the proof. No search through this
range has been done.

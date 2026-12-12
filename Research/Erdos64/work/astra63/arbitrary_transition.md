# A bound for transitions involving all four types

Use the finite simple cell \(X\) of the
[four-port estimate](cell_two.md) with ports \(a,b\) on the
left, \(c,d\) on the right. Edges \(ab,cd\) are absent, the
cap \(X+ab+cd\) is 3-connected, and \(X\) contains no square
or octagon. Keep the proper shortest and longest lengths
\(d_{ij},L_{ij}\) and unrestricted longest lengths \(M_{ij}\)
of that estimate. Put
\[
  M=\max M_{ij},\qquad
  A=\min(d_{ac}+d_{bd},d_{ad}+d_{bc}).
\]

If the minimum of \(L_{ij}\) is taken only over types
**omitted by some chart**, then
\[
                      M+\min L_{ij}\ge2A
\]
immediately. For the minimizing type, its own chart gives
\(M_{ij}\ge\sum d_{rs}-d_{ij}\). This is already in the
[individual estimate](moving_charge.md). A prescribed input
and prescribed output may require a type outside this family.

**Stronger result.** With the minimum taken over **all four**
types, the same inequality holds unless a single vertex of
\(X\) separates the ports of one cross type from those of the
opposite type. In particular the bound holds for 2-connected
\(X\).

## Localizing a short proper type

Rename ports so that the minimum over all types is
\(\ell=L_{ac}\), and put
\[
            u=d_{ac},\quad p=d_{bc},\quad r=d_{ad},\quad q=d_{bd}.
\]
Assume \(M+\ell<2A\). By the opening observation no chart
omits \(ac\), so there are charts omitting \(ad\) and
\(bc\) by [complementary omissions](chart_ports.md).
In particular
\[
 M\ge u+q+\max(p,r),\qquad
 \min(p,r)>\ell+|u+q-p-r|.
\]
This also gives \(q\ge\max(p,r)+\ell+1-u\ge3\).

The graph \(H=X-\{b,d\}\) is connected by the cap hypothesis.
Let \(T\) be the union of all simple \(a,c\) paths in \(H\).
This is the chain of blocks from \(a\) to \(c\), including
bridges. Indeed in a nonbridge block every site and edge lies
on a path between the entry and exit, by adding an edge between
them if needed and using a cycle through two edges. Thus each
component of \(H-V(T)\) has a unique attachment in \(T\).

Neither \(b\) nor \(d\) has a neighbor in \(T\).
At an internal site use a proper \(a,c\) path of length
at most \(\ell\) through the neighbor. Either incidence
would give \(p\le\ell\) or \(r\le\ell\). Direct
incidences at \(a,c\) are excluded by hypothesis or these
same inequalities. As \(bd\) is absent, there is a component
outside \(T\), and each such component \(W\) must see
**both** \(b,d\). Its only possible external neighbors in
the cap are these two and its attachment \(v\) in \(T\).

## Two different components suffice

Let \(W,W'\) be distinct such components. Take any path
from \(b\) to \(d\) internally in \(W'\), of length
\(q'\ge q\). Suppose first that the attachment \(v\)
of \(W\) differs from \(c\).

Choose a neighbor \(y\) of \(d\) in \(W\). There is a
simple \(v,b\) path through \(y\) internally in \(W\).
Indeed in the graph on \(W\cup\{v,b\}\), after any
one vertex deletion each component still meets a surviving
member of \(\{v,b\}\). Otherwise the same deletion together
with \(d\) disconnects the cap. Apply Menger from \(y\)
to those two targets.

Start from \(a\) along a path in \(T\) to \(v\) avoiding
\(c\), possibly trivial. Continue through \(y\) to \(b\)
as just constructed, then along the chosen path through \(W'\)
to \(d\). This is a simple unrestricted path. The portion
through \(y\) measured from \(a\) has length at least
\(r-1\), since appending \(yd\) instead would give a
proper \(a,d\) route. The portion from \(y\) to \(b\)
has length at least \(q-1\) by prepending \(dy\).
Thus
\[
                           M\ge r+q+q'-2.
\]
When \(v=c\), reverse the roles of the two sides and use
\(v\ne a\), obtaining the same bound with \(p\)
instead of \(r\).

Since \(A\le u+q\) and \(p,r\ge\ell+1\), this proves
\(M+\ell\ge2A-1\). Under strict failure of the desired
bound, equality is necessary and entails \(u=\ell\),
\(A=u+q\), and \(q'=q\). Since \(W'\) and its path
were arbitrary, every \(b,d\) path internally in **any**
one of the components has exactly length \(q\).

## The last unit

The graph on \(W'\cup\{b,d\}\) consists of a chain of
blocks from \(b\) to \(d\). Indeed after one deletion
every component has a surviving end, by also deleting the
attachment in the cap. Every nonbridge block is rigid between
its entry and exit by independent path substitution. Its
internal bivalents see the attachment of \(W'\), so this
contradicts the rigid case of the
[punctured graph lemma](apex_width_one.md). Thus the chain is
a simple path. All its internal sites see the attachment.
There are at most two such sites by square exclusion, so
\(3\le q\le3\). As \(q\ge\ell+2\), we have
\(\ell=1\) and \(T\) is the single edge \(ac\).

Each of \(a,c\) has to support a component by its degree in
the cap. Take a component on each side. A length-three path
\(b,i,j,d\) extends to a length-four path by replacing
\(ij\) by the two edges through its attachment. The two
resulting paths have distinct attachments and disjoint
interiors. Their union is an octagon. This finishes the
two-component case.

## The residual cut

The only remaining possibility has a single component \(W\)
outside \(T\), attached at \(v\). This is an internal site
of \(T\), since for \(v=a\), deleting \(a,d\) in the
cap disconnects \(c\) from \(b\), and the other case is
symmetric. Deletion of \(v\) separates \(a,c\) from
\(b,d\). Moreover \(T-v\) is connected. Indeed every
remaining site of \(T\) still reaches one of \(a,c\)
inside \(T-v\) by its occurrence on an \(a,c\) path.
If the two terminals there were separated, deleting \(v,b\)
would strand \(a\) in the cap.

## Why a unique attachment cannot be discarded

The following control realizes the one-component topology
with \(\min(p,r)>\ell\). It is **not** a counterexample
to the proposed inequality.

Start from any finite simple 3-connected graph \(Q\) of
girth greater than 16. For a direct finite construction, take
a cubic high-girth Cayley graph as follows.
On the words of length at most 16 in three symbols with no equal
successive symbols, let each symbol act by the involution
prepending it with cancellation, fixing a word if prepending
would leave this finite set. In the finite permutation group
they generate no nonempty reduced word of length at most 16
acts trivially, by evaluating on the empty word. The resulting
undirected Cayley graph is connected, simple, cubic and has
girth greater than 16.

To check 3-connectivity directly, suppose the minimum edge
boundary size \(\lambda\) of a nonempty proper set is below
three. Choose a smallest such minimizing set. It has size at
most half the order, so two overlapping translates have proper
union. By submodularity their intersection is minimizing, hence
the two translates coincide. Thus the stabilizer of the set
is transitive on it. All its vertices have the same positive
number of edges leaving it. Its size is at most \(\lambda\le2\),
impossible in a simple cubic graph. Consequently the graph
is 3-edge-connected. A cutvertex is impossible. A two-site cut
would have to be nonadjacent with two remaining components,
each having three boundary edges. Each component sees both
cut sites. Adjoining its twice-seen cut site to the component
leaves a two-edge boundary, also impossible.

Subdivide three pairwise disjoint edges once each, calling
the new sites \(b,d,y\). Take a disjoint triangle \(a,c,v\)
and add just \(vy\). These are the physical edges of \(X\).
Every cycle is the triangle or a lifted cycle of \(Q\).
Its cap adds \(ab,cd\) so that the triangle now has three
independent links to the subdivision sites.

To verify 3-connectivity of the cap, after at most two
deletions the surviving original vertices still lie in one
component. Indeed removing two subdivision sites costs two
edges in \(Q\), and removing one original vertex leaves a
2-connected graph in which one further edge may be deleted.
All surviving subdivision sites have access to this component
except possibly one whose two original ends were deleted.
The triangle retains at least one link to a subdivision
with access, and in the exceptional case also retains its
link to the isolated subdivision. This proves connectivity
after the deletions.

Here \(T\) is the triangle, \(u=1\) and \(\ell=2\).
The only component of \(H-V(T)\) is the subdivision graph
minus \(b,d\), and its only attachment is \(v\). Both
\(p,r\) are at least four. In fact choosing the three edges in order
along a path of length below one third of the girth, with
middle subdivision \(y\), makes the two distance sums differ
by three. Write \(L,R\) for the resulting distances along
the subdivided path from \(y\) to \(b,d\). The relevant
segments are geodesics by girth, so \(q=L+R\),
\(p=L+2\), \(r=R+2\). Both latter distances can grow
arbitrarily by increasing the word-length cutoff. Thus even
\(\min(p,r)>\ell+|u+q-p-r|\) need not give another branch.

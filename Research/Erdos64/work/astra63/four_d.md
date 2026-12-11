# A radius-four bound of 4d, allowing triangles

**Written theorem.** In a finite nonempty simple graph of minimum
degree at least three with no simple cycle of length four or eight,
every vertex \(r\) of degree \(d\) satisfies
\[
                         |B_G(r,4)|\ge 1+4d .
\]
Here the ball is closed. This is an unmarked statement. No minimality,
connectivity or exclusion of triangles is assumed. In particular a finite nonempty simple graph of minimum degree at least three
with \(|G|\le4\Delta(G)\) satisfies Erdős 64.

## Setup

Let \(S=N(r)\) and \(F=G-(S\cup\{r\})\). The matching in \(G[S]\) covers \(t\) vertices, leaving \(s=d-t\) isolates. Any further two-edge path there
would give a square. Vertices of \(F\) have at most one neighbor in
\(S\) by square exclusion. Those with such a label are called hosts.
The argument needs degree at least three in \(G\) only at distances one to three from \(r\). Thus within distance three, hosts have degree at least two in \(F\), all other vertices of \(F\) at least three there.
We will use the following rules for simple paths in \(F\) with host ends.

* At length two the labels differ. At length four they agree, since
  otherwise the labels and \(r\) supply a four-edge return.
* At length three with one label matched, the other is that label or its
  partner. At length two with both labels matched, they must be partners.
  Otherwise extend the four-edge return by one or both matching edges
  to obtain an octagon. Hosts with partner labels cannot be adjacent
  by square exclusion.
* If two hosts of one label both have host neighbors with labels other
  than their own, these external neighbors are distinct by square
  exclusion, have equal labels and are unique on each side. Different
  labels would give an octagon using the two contacts, the two-edge
  path via the common label, and the four-edge return via the other
  labels and \(r\). Fixing a choice at one end proves uniqueness
  at the other by square exclusion.

Choose one representative in \(F\) per matched label, giving \(M\).
Write \(R_i\) for the layer at distance exactly \(i\) from \(M\) within
\(F\). Choose two representatives per isolated label, giving \(U\),
minimizing \(h=|U\cap R_1|\). These choices exist by the degree bound.
Call a label of \(U\) exposed if a representative \(u\) meets \(M\).
At most one host of each isolated label meets \(M\) by the external
neighbor rule and the uniqueness of the representatives in \(M\).
Thus an exposed label has exactly two hosts in all of \(F\).

Put \(U_0=U\setminus R_1\). Denote the \(h\) other hosts of exposed
labels by \(P\subset U_0\), and the remaining \(q=s-h\) complete pairs
of representatives by \(W=U_0\setminus P\). Call two chosen hosts of
one label twins. Set
\[
 C=|R_1|+|R_2\setminus U|,\qquad
 X=(B_G(r,4)\cap V(F))\setminus(M\cup U\cup R_1\cup R_2).
\]
We will show \(C\ge 2t\) and \(|X|\ge 2h+q\). The second inequality
counts the exposed labels and the complete pairs simultaneously.

## The matched representatives

Two members of \(M\) sharing a neighbor have partner labels. Thus
\(F[M]\) has maximum degree two, no triangles and no path on four
vertices, since in such a path the ends would be nonpartners at
length three. A shared neighbor in \(R_1\) can only serve two isolated
partners. Any additional edge within \(M\) at one of them gives
a forbidden three-edge path. They share at most one neighbor.

Any site in \(R_2\) meets only one vertex of \(R_1\) by square exclusion
or a four-edge path between distinct members of \(M\). We can therefore
count the following sites without overlap.

* An isolated member with no sharing has at least two contacts in \(R_1\).
* Two isolated partners \(a,c\) sharing \(v\) have at least three contacts.
  If exactly three, denote their private contacts by \(x,y\), respectively.
  Any label at \(x\) must be that of \(a\), by \(x,a,v,c\) and square
  exclusion for partner labels adjacent at \(x,a\). Then \(x\) cannot
  meet \(v\) by a square through its label. The same holds on the other
  side. If both private contacts are labeled, they cannot meet each
  other either. An unlabeled \(x\) needs two further neighbors but cannot
  meet both \(v,y\) by the square \(x,v,c,y,x\). Thus some private contact
  needs a further neighbor. It cannot be in another block of \(R_1\)
  by the length-three rule, and is outside \(U\) by the four-edge
  path through that contact and the shared site to the opposite partner.
  This gives the fourth site.
* At a leaf \(a\) of a nontrivial component, with neighbor \(b\in M\),
  all contacts in \(R_1\) are private. A contact can only meet other
  \(R_1\) sites at the same leaf. Otherwise a three-edge path from
  \(a\) leads to its partner and prepending \(b\) is forbidden.
  Any other neighbor of a contact lies in \(R_2\setminus U\) by the
  three-edge path from \(b\). Thus each leaf supplies at least two sites.
  In a component \(a,b,c\) on three vertices the contacts at \(a\)
  are unlabeled. A label there would have to be that of \(a\) or \(c\)
  by the three-edge test from \(c\), but then the two-edge test from
  \(b\) fails. A single contact needs two further sites and two contacts
  each need at least one more. Hence the two leaves give at least six.

This proves \(C\ge2t\).

## Incidence trees

A member of \(U_0\) cannot meet \(R_2\setminus U\) by the three-edge
rule from \(M\). It has at most one neighbor in \(R_1\), by a square or
a four-edge path between distinct matched representatives. If it has
one, it has no neighbor in \(U_0\) by the three-edge rule, and each
of its contacts in \(X\) is private among \(U_0\) by the four-edge rule
from \(M\). Call a member of \(U_0\) active if it has any neighbor in
\(U_0\). Every member of \(P\) is inactive by the external-neighbor rule
at its exposed twin. All neighbors in \(F\) of members of \(U_0\) are
within distance three of \(r\).

The bipartite graph of incidences between \(U_0\) and \(X\) is a
forest. A six-cycle contradicts the two- and four-edge rules. A
six-edge alternating path starting in \(U_0\) forces its four members
of \(U_0\) to alternate between two distinct labels. The first and last
two-edge segments close through the two labels to an octagon. This
also rules out longer cycles.

Two active members of one tree must be adjacent in \(F[U_0]\), and
at least one must be a leaf there. At tree distance two, suppose both
have neighbors there other than each other. These are distinct by
square exclusion and twins by the four-edge path via the shared
incidence. Since they exhaust the two representatives of their label,
the external-neighbor rule forces the original two to have equal
labels, impossible at distance two. At tree distance four the original
members are twins. The middle member is inactive since otherwise it
would be adjacent to both by the distance-two case, giving a square.
Neighbors other than each other at the two ends would be distinct
twins by the external-neighbor rule. The route through those neighbors
and their label gives an internally disjoint four-edge return, an
octagon. Three active members would form a triangle with no leaf.

Give weight one to each isolate and each leaf of \(F[U_0]\), reduced
to one half for each end of an isolated edge. Give all other vertices
weight zero. For any subset of the members of \(U_0\), their contacts
in \(X\) suffice to pay all their original weights. Indeed restrict
the incidence forest to the subset and its contacts. An isolate with
an \(R_1\) contact has at least one private contact in \(X\). In any
other nontrivial tree, \(i\) originally inactive and \(a\) originally
active members require at least \(2i+a\) incidences, hence at least
\(i+1\) contacts in \(X\). The active members there have total weight
at most one by the pair assertion. Every positive-weight site requires
an incidence.

A complete pair has weight at least one if it has an isolate or two
leaves. With a leaf and a nonleaf of degree at least two, the two must
be adjacent, since otherwise the nonleaf has two external neighbors
despite the external neighbor at the leaf. Thus the leaf weighs one.
If both have degree at least two, they are adjacent and each has
one external neighbor. These neighbors are twins. They cannot be
adjacent by square exclusion and have no further external neighbors
by the same rule in reverse. They form a compensating pair of two
leaves of weight one each, used for only one such pair.

## Choosing marks for exposed labels

For each \(y\in P\), we mark in \(X\) one contact private to \(y\)
among \(U_0\) if possible. If none is private, \(y\) has no \(R_1\)
contact and has at least two contacts in \(X\). Mark two. The other
\(U_0\)-neighbors of the two marks are distinct twins by the four-edge
path through \(y\) and square exclusion. Fixing one shows that each
mark has exactly one such neighbor. These twins are in \(W\). In
particular all marks for different \(y\) are distinct. No vertex in \(X\) can
touch two marks since that would give a square for a common \(y\) or
a four-edge path between two different exposed labels. This last
argument applies also to candidate marks before making the choices,
provided each has just one contact in \(P\).

Every neighbor in \(F\) of a mark, apart from contacts in \(U_0\),
lies in \(X\). Indeed a contact in \(R_2\setminus U\) gives a four-edge
path from \(y\) to \(M\), and the radius bound holds since each mark
is at distance at most three from \(r\). If a neighbor of \(y\)
in \(X\) has a label, the external-neighbor rule at \(y\) and its
exposed twin \(u\) forces it to be the label of the unique
\(a\in M\) touching \(u\). Applying the rule to that neighbor and
\(a\) shows that its only contact in \(U_0\) is \(y\). Thus double
marks are unlabeled. A single mark of degree two in \(F\) is labeled.
Such candidates are unique at each \(y\) by square exclusion, and
have different labels for different \(y\) since \(a\) can have only
one external neighbor in this situation.

We can choose all marks so that **a single mark of degree two in
\(F\) touches no mark**. First take a maximal independent set of
the private degree-two candidates, retaining these as marks. Suppose
an unassigned \(y\) touches \(x\in X\) adjacent to a retained mark \(z\)
of \(y'\). Write \(u'\) for the twin of \(y'\), and \(a\in M\) for
the representative with the label of \(z\). Then \(y\) has no
neighbor \(b\in R_1\). For such a neighbor, a choice of \(c\in M\)
at \(b\) would give \(c=a\) by \(z,x,y,b,c\). We have \(b\ne u'\)
since \(u'\) already has the unique external neighbor \(a\). Thus
\[
                 z,x,y,b,a,u',\operatorname{label}(u'),y',z
\]
would be a physical octagon. So \(y\) has another neighbor \(v\)
in \(X\), private by extending \(z,x,y,v\) to any other member of
\(U_0\). It cannot meet a retained mark, by the four-edge path through
\(x,y,v\) or a square. Choose this private contact. Elsewhere make
the original choices freely. By maximality no further degree-two
single mark is chosen.

Reserve all marks. For each single mark \(x\) reserve also one
unmarked neighbor in \(X\), preferring one with no contact in \(W\).
This is possible by the selection just proved or because there are
at least two neighbors in \(X\) and at most one is marked. These
reservations are distinct by the one-mark-neighbor rule. So far
we have reserved exactly \(2h\) sites.

## Paying for the complete pairs in addition

We need \(q\) further sites. We deal first with every pair of \(W\)
that meets a reserved site. All payments below are unreserved, and
touch no member of any other pair of \(W\).

1. **A reserved neighbor of a single mark of degree at least three.**
   Suppose such a neighbor \(z\) of \(x\) meets \(w\in W\). Another
   neighbor of \(x\) in \(X\) cannot be a mark \(p\) of \(y'\), since
   \(y',p,x,z,w\) is forbidden. Thus there are at least two unmarked
   neighbors in \(X\), both touching \(W\) by the preference rule.
   Their contacts there are distinct twins by the four-edge path
   through \(x\) or square exclusion. Each of these two neighbors meets exactly one member of the pair. The other unmarked site is unreserved and pays for
   the pair. Both twins are inactive, since \(y,x,z,w\) cannot be
   extended to a neighbor of \(w\) in \(U_0\) by the four-edge rule.
   The same inactivity argument holds for a reserved neighbor of
   any single mark.

2. **A pair touched by double marks.** Ignore pairs already paid.
   Write \(w_1,x_1,y,x_2,w_2\) for the four-edge route. If both twins
   are active, they are adjacent by the incidence argument. The
   unlabeled \(x_1\) needs a neighbor \(z\) in \(X\). It cannot be a
   mark, by extending \(w_2,w_1,x_1,z\) to its exposed host. (This
   also works for \(y\).) It is unreserved, since it already touches
   \(x_1\). The same four-edge rule shows it can touch no member of
   another pair of \(W\). Use this \(z\). If instead \(w_i\) is
   inactive, it cannot meet \(R_1\) as its incidence with \(x_i\)
   is shared. It has a further contact \(v\) in \(X\), private among
   \(U_0\) by extending \(y,x_i,w_i,v\), or by a square. This
   contact cannot be a reserved neighbor of a degree-two single mark
   \(p\), since \(y,x_i,w_i,v,p\) has different end labels. A
   reservation by a higher-degree single mark was covered in step 1.
   So \(v\) pays for this pair.

3. **A reserved neighbor of a degree-two single mark.** For a pair
   still unpaid suppose \(w\in W\) meets the reservation \(z\) of
   such a mark \(x\) of \(y\). Then \(w\) is inactive by step 1.
   It has no neighbor \(b\in R_1\). Indeed \(x,z,w,b,c\) with
   \(c\in M\) touching \(b\) forces \(c=a\), the representative of
   the label of \(x\). Writing \(u\) for the twin of \(y\), we have
   \(b\ne u\) by the unique external neighbor rule at \(u\), and
   \(x,z,w,b,a,u,\operatorname{label}(u),y,x\) is an octagon.
   Thus \(w\) has a second contact \(v\) in \(X\), private among
   \(U_0\) by extending \(x,z,w,v\) and using the matched label
   of \(x\). It cannot be reserved by a second degree-two single mark
   \(p\), by the path \(x,z,w,v,p\) and distinctness of their labels.
   Step 1 already treated other possible reservations. Use \(v\).

Choose one payment for each pair in this order. The only proposed
payments that could meet no member of their own pair are the extra
neighbors of double marks in step 2. Those sites meet no other pair
and are distinct by the one-mark-neighbor rule. Thus the payments
are disjoint.

Every remaining pair has all its contacts in \(X\) unreserved and
unused. Apply the subset version of the incidence-tree count. No
compensating pair was removed, since such a pair consists of two
active, nonadjacent leaves, whereas every removed pair had an
inactive member or two adjacent members. The remaining pairs thus
have total weight at least their count. This proves \(|X|\ge 2h+q\).

Finally, counting distinct sites gives
\[
 |B_G(r,4)|-1
 = d+t+2s+C-h+|X|
 \ge d+t+2s+2t+h+q
 =4d.
\]
This proof uses only squares and octagons. It leaves the case of
larger balls open.

## Appendix. A prescribed edge and the sharp local loss

The proof only requires degree at least three at distances **one through
three** from the root. The labels are at distance one, their hosts at
distance two, and the only further degree tests are on contacts of hosts.
It uses no lower bound on the degree of the root itself.

Let \(G\) have minimum degree at least three, fix an edge \(rw\), and
suppose no simple square or octagon avoids it. Write \(d=\deg_G(r)\),
\(H=G-rw\), and \(j=\operatorname{dist}_H(r,w)\), allowing infinity.
Then
\[
 |B_H(r,4)|-1\ \ge\ 4(d-1)-\varepsilon,
 \qquad
 \varepsilon=
 \begin{cases}
 3 & \deg_H(w)=2,\ j=2,\\
 1 & \deg_H(w)=2,\ j=3,\\
 0 & \text{otherwise}.
 \end{cases}
\]
Only \(w\) can violate the local degree condition away from the root.
When \(j=2\) and it needs a further neighbor, attach one child to \(w\)
and two children to that child. When \(j=3\), one new leaf suffices.
These trees introduce no cycle and the new leaves are at distance four.
Apply the bound to the enlarged ball, then subtract the new vertices.
In particular \(|V(G)|-1\ge4d-7\), or \(4d-5\) when \(rw\) is on no
triangle.

### Both bounds are sharp for squares and octagons, even globally

**One block.** Take \(r=0\). For \(1\le i\le6\) include the edges
\(\{0,i\}\) and \(\{i,i+6\}\). Add the three edges
\(\{1,3\},\{2,5\},\{4,6\}\) and both paths
\(7,8,9\) and \(10,11,12\). At each of \(7,9,10,12\) attach a new child
with two new children of its own. This gives 24 nonroot vertices,
including eight leaves at distance four. In a deficient block omit
the child of \(7\) and its two children. This leaves 21 nonroot
vertices and six leaves, with \(w=7\) now of degree two.

Before the trees are attached, the two seven-vertex halves share
only \(0\), with one extra edge \(\{2,5\}\) between them. The first
half minus \(0\) is the pentagon \(1,7,8,9,3,1\) with a leaf \(2\) at
\(8\). No two of \(1,2,3\) share a neighbor there, so the half has no
square and is too small for an octagon. The other half is isomorphic.
A cycle crossing between the halves uses \(\{2,5\}\) and a path from
each endpoint to \(0\) inside its own half. The possible lengths of
each path are \(1,4,5\), using the direct edge or one of the two
pentagon arcs. No sum of two such lengths plus one is four or eight.
The attached trees add no cycles.

**Index graph.** Use a finite simple 16-regular graph of girth at
least eleven. One explicit choice uses the finite set of words of
length at most ten in sixteen letters with no identical consecutive
letters. Each letter acts by prepending itself, canceling an equal first
letter, and fixing the word if prepending would exceed the length bound.
These are sixteen distinct nonidentity involutions. The undirected
Cayley graph of the permutation group they generate is simple and
16-regular. No nonempty reduced product of length at most ten is the
identity because it moves the empty word. A simple cycle of length at
most ten would supply such a product.

For the marked example, choose one index and delete four edges from
it to distinct neighbors. Pair the four neighbors and insert an edge
in each pair. This creates no duplicate edge by triangle exclusion.
The chosen degree becomes twelve, and all other degrees remain sixteen.
The new girth is at least nine. Replacing each new edge of a simple
cycle by its two deleted edges gives a nonempty closed trail in the old
graph, even if it visits the chosen index more than once. Its edges
are distinct because the replacement pairs are disjoint and the old
edges in them were deleted. Such a trail contains a simple cycle and
has gained at most two edges.

**Joining the blocks.** Use one block per index, identifying all roots
and no other vertices. For the unmarked example use the original index
graph and intact blocks. For the marked example use the modified index
graph with a deficient block at the chosen index. In each block assign
exactly two incident index edges to each distance-four leaf, using each
incident edge once. For each index edge join its assigned leaves in the
two blocks. The resulting graph \(H\) is simple. Its nonroot degrees
are three, except at \(w\) in the marked version.

Any cycle using no joining edge stays in a single block. A simple cycle
using a joining edge but avoiding \(r\) gives a nonempty closed trail
of distinct index edges, so it has at least nine joining edges. A cycle
through \(r\) using a joining edge needs at least four edges to reach the
first such edge and at least four to return after the last, again giving
length at least nine. Hence \(H\) has no square or octagon.

With \(N\) indices, the unmarked example has root degree \(6N\) and
\(24N\) nonroot vertices. In the marked version add \(rw\) to \(H\)
to obtain \(G\). All degrees are now at least three, and no square
or octagon avoids \(rw\). Here \(d=6N+1\), and
\[
            |V(G)|-1=|B_H(r,4)|-1=24N-3=4(d-1)-3 .
\]
Thus the loss of three cannot be decreased for this marked conclusion.

**Scope of sharpness.** Both examples contain a simple \(C_{16}\)
even before adding the marked edge. From any distance-four leaf
follow joining edges for eight steps, each time avoiding immediate
reversal. This is possible since the joining edges give degree two at
each leaf. Their projection is nonbacktracking in the simple index
graph, hence visits nine distinct indices by girth at least nine.
The two endpoint leaves have four-edge paths to \(r\) inside their
distinct blocks. The paths have disjoint interiors and meet the
eight-edge path only at its endpoints. The resulting simple cycle
has length \(4+8+4=16\).

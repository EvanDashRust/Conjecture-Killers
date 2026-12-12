# Proper paths at four ports

Let \(X\) be finite, simple and undirected, with four distinct ports
\(A=\{a,b\}\) and \(B=\{x,y\}\). Assume \(ab,xy\) are absent and
the cap \(H=X+ab+xy\) is 3-connected. A proper path joins opposite
sides with no internal port. A single cross edge qualifies. As in
[the chart argument](chart_ports.md), all paths, cycles and their
lengths refer to the physical graph \(X\) unless stated otherwise.

**Zero variation is impossible.** If \(X\) has no square, there is a
pair of opposite ports joined by proper paths of different lengths.
No hypothesis on sums of lengths or on separators is required.

Suppose to the contrary that for each opposite pair all its proper
paths have the same length. The graph on nonports is a forest. In
fact, from an interior cycle there are three disjoint paths to three
distinct ports by Menger in \(H\). Trim to the first port and the last
cycle vertex preceding that port. The trimmed paths use only physical
edges. Two of the three ports are on the same side. From the third
port to either of those two, use the corresponding paths and either
arc of the cycle. Equality of the two lengths forces both same-side
contacts on the cycle to be antipodal to the third contact, impossible.

Let \(T\) be an interior tree component. It sees at least three ports,
since otherwise their deletion isolates it in the cap. Each port has
at most one neighbor in \(T\). Indeed, suppose \(a\) has distinct
neighbors \(p,q\) there. Every neighbor \(r\) of either right port in
\(T\) has equal distances to \(p,q\) by the two proper paths via the
tree. At least one such \(r\) exists. Therefore the tree path from
\(p\) to \(q\) has a middle vertex \(m\) and the two components of
\(T-m\) containing \(p\) and \(q\) have no neighbor of a right port.
Each contains a leaf of \(T\). Both leaves must see both \(a,b\)
by minimum degree three, giving a square. The other ports work
identically.

Writing \(n=|V(T)|\), we have \(3n\le 2(n-1)+4\), hence \(n\le2\).
A two-site tree sees all four ports, two at each site. It alone
supplies all four proper path types with lengths at least two, so
no direct cross edge exists.

* For a mixed split, say \(a,x\) at one site and \(b,y\) at the other,
  a second tree must see at least one of these pairs. Its proper path
  for that pair must have length two, giving a second common neighbor
  and a square.
* For a same-side split, all four lengths are three. A second tree
  cannot be a singleton or have a mixed split, since either supplies
  a two-edge proper path. A second same-side split gives a square
  through \(a,b\).

With no second tree, every port has degree two in the cap, impossible.
There remain only singleton components. Any two of them have two
common port neighbors, so at most one exists. If it sees all ports,
there are no direct cross edges and it is a cutvertex of the cap.
If it sees just three, the omitted port needs both direct cross
edges by minimum degree in the cap, giving a square through the
singleton. With no interior at all, all four cross edges are required,
again a square.

## Small positive variation with only square exclusion

For any integer \(h\ge1\), start with a tree consisting of \(xy\)
and four disjoint complete binary trees of depth \(h\), two attached
by a root edge to \(x\) and two to \(y\). Add \(a,b\), the edge \(ab\)
and edges from each of \(a,b\) to every leaf. The result is
3-connected. If both left ports are removed, the tree remains. If
at least one survives, every remaining tree component contains an
original leaf. Indeed a connected set of \(k\) original nonleaves
has \(k+2\) outgoing tree edges with distinct outside neighbors,
so at most two deletions cannot isolate it.

Expand each original leaf to a triangle, giving its three vertices
one outside incidence each, to the parent, \(a\), and \(b\),
respectively. This preserves 3-connectivity. If a deletion set of
size at most two misses the new triangle, lift paths through it.
Otherwise the exterior is connected after deletion by 3-connectivity
before expansion, and the surviving triangle vertices are connected
with at least one surviving outside incidence.

Delete \(ab,xy\) to obtain \(X\). Its interior consists of the four
trees with triangles at the leaves and has no square. Two distinct
neighbors of one left port are in different triangles, at distance
at least four in the interior if joined there. The two neighbors of
a right port are in different components. Thus no square uses just
one port, and no pair of ports has two common neighbors. The ports
are independent, ruling out all remaining squares.

The only separators of size at most two between the sides are the
two sides themselves. If one port survives on each side, the two
trees attached to a surviving right port each provide a path from
any surviving left port unless damaged internally. With one port
deleted at most one tree is damaged. With no port deleted at least
two of the four trees remain intact.

For every opposite pair the proper lengths are exactly
\(h+3,h+4\). One enters a single triangle, chooses one of the two
arcs to the parent contact, and then follows the tree to its attached
right port. All pair sums therefore have spread two while the shortest
proper distance tends to infinity. This rules out a distance bound
using square exclusion alone, even under the separator condition.
It does **not** work under octagon exclusion. Two triangles supply
internally disjoint four-edge paths between \(a\) and \(b\).

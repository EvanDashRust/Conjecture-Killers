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

## A distance bound under dyadic exclusion

Here is a different conclusion when \(X\) has **no** simple dyadic
cycle, at any scale. Keep the 3-connected cap. Fix an integer \(w\ge1\).
For each opposite pair, suppose that any two proper paths of that
type have lengths differing by at most \(w\). No relation between
different types is required. This hypothesis follows, for example,
from a bound of eight on the spread of sums for perfect matchings
when all types are present and the summands can be chosen independently.
Holding one summand fixed gives the hypothesis for \(w=8\). Put
\[
  N=(w+1)^2,\qquad C=N+2w,\qquad K=2^{2w+2}(2C+1).
\]
**At least one proper path has length at most \(2K+N\).**
No bound on the number of vertices is claimed. The binary tree
example above explains why a proof based only on the spread
assumption and square exclusion would fail.

### A bound on a 3-connected graph with a distinguished edge

We use this observation twice. Let \(J\) be a finite simple
3-connected graph with a distinguished edge \(st\). Give the edges
from \(s\) and into \(t\), other than \(st\), arbitrary positive
lengths and labels, and every edge disjoint from \(st\) length one.
Consider simple \(s,t\) paths avoiding \(st\), labelled by the labels
of their first and last edges. Assume the spread of lengths at
fixed labels is at most \(w\). Then some such path has at most
\(N\) internal vertices.

Choose a chordless cycle through \(st\) whose deletion leaves a
nonempty connected remainder. Here is an elementary justification.
Among cycles containing \(st\), maximize the order of one component
\(R\) off the cycle. This order can be positive since deleting a
third vertex leaves a 2-connected graph. At least three cycle
vertices have a neighbor in \(R\). On the open path obtained by
removing the edge \(st\), the interval spanned by the ends of a
chord, or by the contacts of another outside component, has no
such neighbor of \(R\) strictly inside. Otherwise bypass the
interval using the chord or a path through the other component.
The skipped neighbor joins \(R\), contradicting maximality.
Consequently every such chord or component attaches in a single
closed gap between successive neighbors of \(R\) in cyclic order,
including the gap through \(st\). Any gap with internal vertices
would have them isolated from \(R\) by deleting its two ends.
Thus every cycle vertex has a neighbor in \(R\). There is now
no chord by simplicity and no other outside component since it
would need at least three contacts.

Write \(P\) for the cycle less \(st\) and take another simple path
\(Q\) from \(s\) to \(t\) with interior in \(R\), using the contacts
at \(s,t\). For each internal vertex \(p\) of \(P\), choose a path
from it through \(R\) to an internal vertex \(q\) of \(Q\), stopping
at the first such vertex. Write \(c\) for its length and \(i,j\)
for the distances along the two paths from \(s\) to \(p,q\).
Switching paths once at this connector gives two simple paths on
separate occasions. The path taking the first edge of \(P\) always
takes the last edge of \(Q\), and conversely. For any two choices of
connector, compare the switched paths of the same orientation. The quantities
\[
                        i-j+c,\qquad j-i+c
\]
each vary by at most \(w\), since the other summands in their lengths
are fixed. Subtracting shows that \(i-j\) varies by at most \(w\).

Take every \((w+1)\)-st internal vertex on \(P\), starting with the
first. The chosen contacts on \(Q\) are strictly ordered by the last
inequality. Their connectors are disjoint. Indeed, if two intersected,
their union would also provide a connector from the second \(P\) contact
to the first \(Q\) contact. Take a simple path in the union, going
through an intersection and omitting any loops. Neither original
connector has an internal visit to either rail. Comparing this
connector and the first one now fixes \(j\), so their two \(i\) values
could differ by at most \(w\), impossible.

Select the largest even number of those connectors and switch at
each, alternating between the two paths. Both resulting paths are
simple by disjointness and ordering. Each keeps its original first
and last edge. They use each selected connector once apiece and
together use every edge of \(P,Q\) once. Their total gain, twice
the sum of the selected connector lengths, is at most \(2w\) by
the two individual spread bounds. Thus at most \(w\) connectors
were selected, and at most \(w+1\) were available in the spaced
list. This proves the observation.

### Bare paths and branches at one side

Color an interior vertex red if it sees a left port, blue if it
sees a right port, allowing both. A **left branch** here is a
nonempty connected set \(U\) of nonports with all external neighbors
in \(\{a,b,v\}\), where \(v\) is a nonport outside \(U\), called
its outlet. Require also a path from \(v\) to a right port avoiding
\(U\), with no other port. A right branch is defined symmetrically.
All three external neighbors are present by 3-connectivity. The
paths from either left port through the branch to \(v\) have spread
at most \(w\) for each starting port, by appending the fixed path
out of \(v\). We will prove that **one** such path has length at most
\(K\).

Root the ordinary connected graph on \(U\cup\{v\}\) at \(v\) and
use its block tree, counting a bridge as a block. At a current
vertex \(o\) look only below it, initially at all of \(U\).
Each child block corresponds to a component below \(o\), attached
only at \(o\) in the ordinary graph. Each such component has neighbors
at **both** \(a,b\) by 3-connectivity of the cap. For \(q=a,b\),
let \(S_q(o)\) consist of lengths of paths from \(q\) to \(o\) via
one of these components or a direct edge at \(o\). Omit any direct
edge at the initial outlet. These paths contain no other port.
To see that each menu has spread at most \(w\), fix a route from
\(o\) through the ancestor blocks to \(v\), disjoint from the
descendants, and append the fixed exit from \(v\).

Consider a nonbridge child block \(D\), with parent vertex \(o\).
Call a vertex of \(D-o\) an entrance if it sees a left port or has
a child block below it. There are at least two entrances. More
precisely adjoining one new vertex \(s\) adjacent to \(o\) and to
all entrances gives a 3-connected graph. After removing \(s\) use
2-connectivity of \(D\). If \(s\) survives, every component left in
\(D\) after at most two deletions must meet a surviving attachment
to \(s\). Otherwise it would also be isolated in the original cap,
since only the entrances and \(o\) have neighbors outside \(D\).
This proves the claim, including the lower bound on the degree of
\(s\).

Every entrance has path-length spread at most \(w\) to \(o\) inside
\(D\), by prepending one fixed entry from a left port and appending
the fixed exit. Use the preceding observation with distinguished edge
\(so\), unit lengths, different first labels for different entrances,
and one common last label. Thus at least one entrance has a path to \(o\)
of length at most \(N\).

Any two entrances \(e,f\) are at distance at most \(w\) in \(D\),
and their two length menus to \(o\) cannot both be constant. Take
a cycle of \(D\) through \(e,f\). If \(o\) is on it, or can reach it
first at a vertex different from \(e,f\), compare the two arcs from
each entrance to that contact using the same tail. Both entrances
are within \(w/2\) of the same antipodal point on the cycle, so
their distance is at most \(w\). For two constant menus they would
coincide. Otherwise \(o\) can reach the cycle first at each of
\(e,f\) by 2-connectivity. With the two access lengths \(u_e,u_f\)
and any arc of length \(d\) between the entrances, compare
\(u_e\) with \(u_f+d\), and \(u_f\) with \(u_e+d\). Adding the two
upper bounds gives \(2d\le2w\), or \(2d\le0\) for two constant
menus. It follows that **every** entrance-to-\(o\) path in \(D\)
has length at most \(N+2w=C\), by the triangle inequality for
shortest distances and the spread bound. Some entrance has at
least two different path lengths.

### The descent inside a branch

Start at \(v\). At every nonterminal step both menus have size between
one and \(w+1\). Make the following choices.

* Stop at a direct contact to a left port when allowed.
* If a nonbridge child block exists, select one and choose a varying
  entrance \(e\) as above. Stop via it if it has a direct contact.
  Otherwise descend to \(e\). For each \(q\), the old menu contains
  every sum of an element of \(S_q(e)\) and a path length from \(e\)
  to \(o\) in the block. Thus each menu size drops by at least one.
* Otherwise all child blocks are bridges. For each child \(e\)
  we have \(1+S_q(e)\subseteq S_q(o)\). Descend to a child
  where one of the sizes drops, if possible. When no such child
  exists, descend to any child.

The menus at a child reached by a bridge are nonempty even at a
leaf, by the two-port property of its entire component below the
parent. Each descent step adds at most \(C\) edges to a lifted path.
On stopping, some left port \(q\) has an available length at most
\(C+1\). Termination follows from finiteness.

Call a step ordinary if all children are reached by bridges, there
are at least two children and both translated menus are equal to
the old menus at **every** child. There are at most \(2w+1\) other
steps. Indeed the sum of menu sizes drops by at least two per
nonbridge step and at least one per strict bridge step, with total
drop at most \(2w\). A bridge with only one child and no drop can
occur only initially or immediately after a nonbridge step.
After a bridge the single parent incidence and single outgoing
edge would give degree two in the absence of a direct contact.
This accounts for the extra steps.

Fix the port \(q\) chosen on stopping. At an ordinary step the
minimum of \(S_q\) decreases by exactly one. Its value before the
step cannot be a power of two. Otherwise two distinct child
components supply internally disjoint paths from \(q\) to \(o\)
of that length, at least two since they both use bridges.
This is a physical dyadic cycle. Consequently, going backwards
over any consecutive run of ordinary steps increases the minimum
by a factor at most two because the next strictly larger power
is at most twice the starting value and cannot be reached. Each other
backward step increases it by at most \(C\) by lifting the
shorter path. With \(j\le2w+1\) such steps the initial minimum is at
most
\[
             2^{j+1}(C+1)+(2^{j+1}-2)C < K.
\]
This proves the branch bound. It is the only step in this distance
argument using dyadic exclusion. In fact exclusion through \(2K\)
suffices. In the backwards induction the first power that would
break a doubling bound is at most twice the current starting
minimum. The displayed estimate bounds even this doubled value
by \(K\), since at each stage there have been at most \(j\) exceptional
steps and at most \(j+1\) doublings.

### Recovering a cross path

A direct cross edge suffices, so take a connected component \(D\)
of the nonports. It contains both colors since it touches at least
three ports. Every component of \(D-u\) for \(u\in D\) touches at
least two ports by 3-connectivity. A component without blue is a
left branch with outlet \(u\), since one can reach a blue site from
\(u\) outside the component and take its spoke. Likewise a component without red
is a right branch. Call these the monochromatic components. They
may contain uncolored vertices.

If for some \(u\) all components of \(D-u\) are monochromatic,
choose a left and a right path to \(u\), each by a direct spoke
or through one of the corresponding branches. Both are available
since \(D\) contains both colors. They have disjoint interiors and
lengths at most \(K\), giving the result. This includes a singleton
\(D\).

Otherwise, for every \(u\) there is a component of \(D-u\)
containing both colors. Take all the inclusion-maximal
monochromatic components, with their respective outlets.
No such outlet \(u\) belongs to another of the chosen components
\(V\). To see this, let \(U\) be the chosen component at \(u\)
and suppose \(u\in V\) with outlet \(v\). A component of \(D-u\)
containing both colors meets the complement of \(V\), so it
contains \(v\), the only exit from \(V\) in \(D\). In particular
\(v\notin U\), and \(U\) is connected to \(u\) in \(D-v\).
Thus \(U\) is strictly inside \(V\), a contradiction. Consequently
the chosen components are disjoint. If two intersected, one
would be contained in the other because it avoids its outlet.

Remove the chosen components, keeping their outlets. The remaining
ordinary graph \(D'\) is connected and nonempty since a simple path
between retained sites cannot enter a deleted component. Adjoin
two new poles \(s,t\) and the edge \(st\). Join \(s\) to all retained
red vertices and outlets of deleted left branches, keeping just
one edge per neighbor. Join \(t\) symmetrically. Both have at least
one ordinary neighbor. Each such link represents a fixed path from
an actual port to that ordinary neighbor, by a direct spoke or a
deleted branch, of length at most \(K\). Label it by that port.
The chosen interiors are disjoint and outside \(D'\). Thus every
simple path from \(s\) to \(t\) avoiding \(st\) lifts to an actual
proper path of its assigned length.

If \(D'\) has just one vertex the two links there suffice.
Otherwise the new graph is 3-connected.

* Deleting both poles leaves \(D'\) connected. With both poles
  intact, any detached component after at most two ordinary
  deletions would contain neither a port contact nor a deleted
  branch outlet. It would have been trapped by the same deletions
  in \(H\).
* Delete \(s\) and an ordinary vertex \(u\). A component of
  \(D'-u\) missing all neighbors of \(t\) has no blue vertex.
  Its full component in \(D-u\) has none either, since the only
  removed pieces it can meet are attached at its own vertices
  and no such piece is a right branch. It is therefore contained
  in a maximal monochromatic component, contradicting its survival
  in \(D'\). The other pole works symmetrically. Deletion of just
  one pole is immediate from connectedness of \(D'\).

Apply the 3-connected observation to \(st\), with unit lengths in
\(D'\). The fixed-label spread condition follows by lifting each
path. The resulting path has at most \(N\) ordinary vertices.
Replacing its two terminal links gives the claimed bound \(2K+N\).

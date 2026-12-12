# Charging a turn by the number of external incidences

Let \(X\) be a finite, connected, simple dyadic-free
graph of order below the [one-defect minimum](detour_margin.md)
\(N\), allowing infinity. For **arbitrary** distinct
\(s,t\) define
\[
 k=(2-\deg s)_++(2-\deg t)_+
        +\sum_{v\ne s,t}(3-\deg v)_+ .
\]
Write \(d,b\) for the minimum and maximum lengths of
simple \(s,t\) paths. Then
\[
                     b\ge 2d+1-\lfloor3k/2\rfloor .       \tag{1}
\]
For \(k\le2\), either \(d=b=1\) or the gcd of
the differences of these lengths divides two.
**If \(k\le2\) and \(b=2d-2\) that gcd is one.**
These conclusions use [the detour estimates](two_spare_detour.md)
and for the last assertion
[the four-bivalent equality reduction](four_bivalent_equality.md),
so have computer-assisted dependencies.

In particular suppose a connected site in an ambient graph
of minimum degree three has \(p\) external incidences,
counted with multiplicity, and take \(s,t\) to be any
two distinct sockets. Then \(k\le p-2\). Indeed at each
terminal the number charged is at most its number of
external incidences minus one, and elsewhere the charge
is at most that number. Thus at four incidences every
turn gives \(b\ge2d-2\), even if sockets repeat, the
site has leaves, or the prescribed sockets have high
degree. The chorded hexagon of the equality reduction
shows the bound is sharp. Its order is below \(N\),
since on \(3\le n\le6\) vertices a one-defect graph
would have \(\sum_v\binom{\deg v}{2}\ge3n-2>\binom n2\)
and thus a square.

## The block chain

Keep the chain of blocks from \(s\) to \(t\),
including bridges. Every omitted component attaches
at a single vertex and contains a site of degree below
three in \(X\). Indeed, otherwise keep the component
and its attachment, deleting the latter if a leaf.
This gives a nonempty graph violating the order bound.
Thus we may pay one unit for each bivalent internal
vertex of the chain and each chain end that is a leaf.
Charge its own deficit if present and otherwise a
component hanging there. These payments use distinct
deficit units.

Set \(C(j)=\lfloor3j/2\rfloor\). A nonbridge block
with \(j\) internal bivalents off its chain ends has
maximum minus twice minimum at least \(1-C(j)\).
Use [the three-edge theorem](full_third.md) for \(j=0\),
[one spare](spare_detour.md) for \(j=1\), and
[the 2-connected estimate](two_spare_detour.md) for
\(j\ge2\), since \(2+\lfloor3j/4\rfloor\le C(j)\)
in this last range. Such internal bivalents are
bivalent within the chain. If there are \(a\) nonbridge
blocks there are at most \(a-1+e\) bridges, where
\(e\) counts the leaf ends of the chain and the junctions
between successive bridges. This includes the case of
bridges only. Since \(C\) is superadditive and
\(C(1)=1\), independent choices in successive blocks give
\[
           b-2d\ge1-e-\sum C(j)\ge1-C(k).
\]
This proves (1). The coefficient is realized, for example,
by a chain of \(a\) chorded hexagons joined through their
prescribed end pairs by \(a-1\) individual bridges.
Here \(k=2a,\ b-2d=1-3a\), and no cycle uses a bridge.
The order hypothesis holds when \(6a<N\).

## A fixed pair and two internal bivalents

In any finite simple 2-connected square-free graph
with roots \(a,b\) and at most two bivalents off the
roots, the difference gcd for simple root paths divides
**two**. No order comparison with \(N\) is needed.
Assume otherwise, taking a graph of least order with
a modulus \(g>2\) dividing every difference, including
the possibility of constant lengths.

Suppress the nonroot bivalents, recording the original edge
counts. The strands between remaining sites have disjoint
interiors. There are no loops by 2-connectivity. Parallel
strands would have lengths one and two, since one and
three or two and two give squares. The direct edge lies
on a simple terminal path by 2-connectivity, and replacing
it with the two-edge strand gives difference one. Indeed
that path could not also visit its bivalent, which would
force both its neighbors to occur consecutively with the
bivalent between them.

Otherwise the suppressed graph is simple and 2-connected.
Deletion of a remaining site preserves connectivity by
projecting routes in the original graph. There are at least
three sites since a graph with only two sites left after
suppression would have parallel strands. All nonroots
have degree at least three.
Use the [innermost-piece reduction](three_port_gcd.md#passing-to-an-innermost-piece)
there with a virtual root edge, denoting the new roots
again by \(a,b\). Every step preserves congruence of
the lengths avoiding the virtual edge, modulo \(g\).
Indeed the same two disjoint external links extend each
such path at a fixed cost. The result is a simple
3-connected graph \(R\). Every edge except the virtual
edge is an actual strand, and any cycle avoiding the virtual
edge lifts with the same physical edge count. Write \(F\)
for the set of nonvirtual edges of length above one.
Their total excess over one is at most two.

### Separating the two tracks

There are two internally disjoint \(a,b\) paths avoiding
\(ab\), by 3-connectivity. For **every** such pair of
tracks their interiors cannot even reach one another in
\[
                         R-\{a,b\}-F .
\]
Suppose a joining path there exists. Minimize its length
over all such track pairs. Its ends \(x,y\) are on
the respective track interiors and all other sites miss
the tracks. If it is a single edge, take the two simple
routes crossing in opposite directions using that edge.
Their summed length exceeds the original total by two,
giving \(g\mid2\), impossible.

Otherwise, as in [the crossing proof](three_port_gcd.md#a-crossing-edge-in-a-simple-3-connected-graph),
connect some internal site \(z\) of the joining path
to a track in \(R-\{x,y\}\), stopping at first
track contact and starting at last contact with the
joining path. This is possible by 3-connectivity, and
the contact may be a root. If it lies on the track at
\(x\), replace the portion between \(x\) and that contact
by the joining path up to \(z\) and this connection.
At a contact on the other track interchange the roles.
The new tracks still avoid \(ab\) and have disjoint
interiors. The connection itself may use \(F\), since
it belongs to a track. The unused portion of the joining
path, from \(z\) to the opposite end, still avoids \(F\)
and is shorter. This proves the assertion.

### The two sides

Since \(R-\{a,b\}\) is connected there are two or
three components after the further deletion of \(F\).
When there are two, both meet each root, since the two
tracks must each have their interior in a different one.
When there are three, the two edges of \(F\) join them
as a tree. Choose the two leaf components in this case.
They too meet each root, since otherwise deleting one
root and the outside end of the sole departing edge
would disconnect \(R\).

For each chosen component restore both roots and all
edges on those sites except \(ab\), including any
members of \(F\) with both ends there. Expand these
edges to their physical strands. Count one unit at the
endpoint in this side of each edge of \(F\) going to
another component, and one at each internal subdivision
site on the restored strands. Each unit of positive
deficit below three off the roots uses a distinct unit
at that site, since all original vertices had degree
at least three in \(R\). The converse need not hold at a
vertex of higher degree. There are at most two units on
the side, or at most one on each chosen side in the
three-component case.

In the chain of blocks between the two roots, every
internal bivalent either uses a unit at that site or
has a component off the chain attached there. Any
such component uses a separate unit, since it must
send an edge to some other component of
\(R-\{a,b\}-F\). Otherwise deleting its attachment
would disconnect \(R\). Here an attachment cannot be a
suppressed internal site on a strand, which would have
only its two chain edges, and a hanging component must
contain a site of \(R\) since there are no loops.
Thus any nonbridge block in the chain would be a smaller
square-free instance with at most two bivalents off its
chain ends. It is smaller because the opposite component
is omitted. All path lengths between those ends would
be congruent modulo \(g\) by fixing the other portions
of the chain. This contradicts minimality.

Hence the chain is a path with one or two internal sites.
Both sides have the same length, since the lengths are
two or three and are congruent modulo \(g\). Two
two-edge paths would give a physical square. Thus both
have length three and there are just two components. This
requires four units altogether. An edge of
\(F\) joining the two components contributes at most
two units, one in each, and restored subdivisions together
contribute at most two minus the number of joining edges.
Thus both members of \(F\) are joining edges of length
two.

There are no hanging components in either side. Such a
component would need both joining edges, since otherwise
deleting its attachment and at most one outside neighbor
would disconnect \(R\). This leaves no unit to pay
for the second internal site of the three-edge path.
Consequently each joining edge goes between the interiors
of the two paths. At positions \(i,j\in\{1,2\}\)
measured from \(a\), crossing by it in the two directions
gives lengths exceeding three by \(2+i-j\) and \(2+j-i\).
One of these differences is one or two. This last
contradiction proves the fixed-pair assertion.

## Recovering the gcd in the site

If \(k\le2\), every nonbridge block of the chain for
\(X\) satisfies the preceding fixed-pair conclusion.
Thus the whole spectrum has difference gcd dividing
two whenever such a block exists. If the chain consists
only of bridges, its two leaf ends already use two units,
so the chain is just an edge and \(d=b=1\).

Finally if \(b=2d-2\), equality in the accounting
requires \(k=2,\ e=0\), and both units in the same
nonbridge block since \(C(2)>2C(1)\). No ordinary
block can occur by its stronger three-edge bound.
Thus the chain is one 2-connected block with exactly
two internal bivalents. If there are at most three
bivalents in this block, it is nonbipartite by the
[order comparison](spare_detour.md#connected-graphs-and-three-exterior-incidences).
Two disjoint links of its roots to distinct vertices
of an odd cycle give both parities of terminal paths
using the two arcs. Therefore the gcd is one.

If the block has four bivalents, use
[the equality reduction](four_bivalent_equality.md).
The chorded hexagon gives lengths three and four.
In the other case the choices in either one-spare piece
have gcd of differences one by
[the connected corollary](spare_detour.md#connected-graphs-and-three-exterior-incidences).
Extend them by the same approaches on the two links.
This proves the claim for all extremal turns.

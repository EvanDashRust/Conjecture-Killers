# Two lengths at distance two through a fixed edge

**Written proof, 2026-12-11.** This strengthens the triangle-free
arm of [the step-two argument](steps.md). It is a statement about
the difference between two lengths. It does not specify either
length, its parity, or a common dyadic exponent.

**Theorem.** Let \(J\) be a finite simple 2-connected graph of
minimum degree at least three, let \(xy\) be any edge, and put
\(K=J-xy\). Suppose \(K\) contains no \(C_3,C_4,C_8\). Then \(K\)
has two simple \(x\)–\(y\) paths whose lengths differ by exactly two.
Equivalently two simple cycles through \(xy\) in \(J\) have lengths
differing by two.

All degrees including those of the two roots may be arbitrarily
large. A triangle through \(xy\) in \(J\) is allowed. Throughout,
lengths count original edges. The proof is self-contained apart
from standard connectivity facts such as the two-fan lemma.

## An auxiliary count

We will use the following observation. Suppose a connected subgraph
\(T\) of \(K\) has vertex set \(W\cup\{p,q\}\) with \(p,q\) distinct
and outside the nonempty \(W\). For some \(a\) outside \(T\), all
edges of \(J\) incident to \(W\) occur in \(T\) except possibly
edges leading to \(a\). Suppose these latter edges belong to \(K\),
and \(T\) contains no even cycle. Then \(W\) is a singleton.

Write \(n=|T|\) for the order, \(k\) for the number of cycles,
\(\ell\) for the number of leaves, and \(r=|N_J(a)\cap W|\).
There is no theta since two of its three arms would have the same
parity. Thus every nonbridge block is a cycle, since a chord or
extra ear would give a theta. All cycles have length at least five.
There are \(n-1+k\) edges. The only possible leaves are \(p,q\),
and all vertices outside these two sites and the \(r\) neighbors
of \(a\) have degree at least three. Summing degree minus two gives
\[
 n-r-2\le 2k-2+\ell,\qquad \ell\le2.
\]
The \(r\) neighbors of \(a\) have pairwise distance at least three
in \(T\), since a shorter connection would give a triangle or
square in \(K\). Each has degree at least two in \(T\), so their
disjoint closed neighborhoods yield \(3r\le n\). Building along
the block tree gives \(n\ge 1+4k+\ell\), since each cycle adds at
least four vertices and each leaf has a distinct incident bridge
as \(n\ge3\). Consequently
\[
 \tfrac23(1+4k+\ell)\le n-r\le 2k+\ell,
 \qquad 2+2k\le\ell.
\]
Thus \(k=0\) and \(n\le3\), proving the observation.

## 3-connected case and choice of the cycle

Assume first that \(J\) is 3-connected. The connected graph
\(J-\{x,y\}\) has an even cycle. To see this, if it had none,
every nonbridge block would again be an odd cycle of length at
least five. A cycle end block has at least three consecutive
vertices of degree two, each needing a neighbor in \(\{x,y\}\).
Some root then has neighbors at distance at most two within the
cycle, creating a triangle or square in \(K\). The same argument
applies to a lone cycle. Any leaf must be adjacent to both roots,
and two leaves would give a square in \(K\). Thus two end blocks
are impossible. An isolated vertex is excluded by minimum degree.

Use even cycles \(C\) disjoint from \(x,y\). Call the case
**connected** if some such \(C\) admits an \(x\)–\(y\) path in
\(K-V(C)\). In this case work only with such cycles. Put \(Y\)
equal to the component containing the roots in \(J-V(C)\), and
\(L\) equal to its 2-connected block containing \(xy\). This
block exists because of the exterior path. **First maximize the
order of \(L\)**, next maximize the order of \(Y\), and finally
minimize the length of \(C\). Enlarging \(L\) by an ear will
therefore suffice for a contradiction even if other exterior
vertices are lost.

Otherwise call the case **split** and use \(Y\) for the component
of \(y\) in \(K-V(C)\), not containing \(x\). Maximize the order
of \(Y\) and then minimize the length of \(C\).

Write \(|C|=2h\), so \(h\ge3\) and \(h\ne4\). The cycle has at
most one chord. Any chord has even separation or it gives a shorter
even cycle. Two sharing an end give a shorter even cycle by joining
their other ends along the arc avoiding that common end. Two
noncrossing independent chords replace two disjoint even arcs by
single edges. For crossing chords the two cycles using the chords
and opposite arcs are even, and their lengths sum to \(2h+4\),
so at least one is shorter. Each shortening preserves or enlarges
the chosen exterior structures.

We assume toward a contradiction that no two \(x\)–\(y\) paths
in \(K\) differ by two. A **link** is an edge from a cycle site
to an exterior vertex. Sites with links are **available**. On
these sites form an index graph \(F\) by joining sites at cyclic
separation \(h-1\). No adjacent pair in \(F\) has disjoint paths
in \(K\) to \(x,y\) whose interiors avoid \(C\). Otherwise the
same two paths joined along either arc of \(C\) give lengths
differing by two.

An unavailable site must be a chord end. Before deleting unavailable
sites, the index graph has \(\gcd(2h,h-1)\) components. When \(h\)
is odd, these are the two parity classes and both possible deletions
are in a single class. Thus \(F\) has at most three components. When
\(h\) is even the original order is cyclic and \(F\) has at most
two components. **There is no isolated site.** Its two neighbors
in the original order would have to be unavailable, hence joined by
the chord, yet their cyclic separation two would give a triangle.

We use the following parity argument. Given three links from a
connected region exterior to \(C\) onto three distinct sites,
join their exterior ends by a tree within that region and retain
the three links as pendant edges. Some two of the three sites have
the same path parity in the tree as on \(C\), by comparing the
two binary colorings. Join that tree path by either of the two
arcs between its ends to get an even cycle. In particular we can
omit any specified site other than the two ends.

In both cases every component \(A\) of \(K-V(C)\) containing
neither root would have at least three distinct contacts on \(C\)
by 3-connectivity. If it has four or more, take three missing a
fixed site linked to \(Y\), then apply the parity argument in \(A\),
omitting that site to enlarge \(Y\) while preserving \(L\) if
present. The same works with three contacts if a site linked to
\(Y\) differs from the two selected ends. This always holds in
the connected case, where \(Y\) itself has at least three distinct
contacts by 3-connectivity.

For **exactly three contacts in the split case**, the only remaining
possibility has a contact \(a\) of \(A\) also linked to \(Y\).
Let \(p,q\) be the other two contacts of \(A\). The graph induced
on \(A\cup\{p,q\}\) has no even cycle, since such a cycle would
avoid both \(Y\) and \(a\) and thus enlarge \(Y\). Apply the
auxiliary count with \(W=A\) and external vertex \(a\). This
forces \(A\) to be a singleton. Two of its three contacts have
the same parity, and their shorter arc and the two links give
an even cycle of length at most \(h+2<2h\) avoiding \(Y\).
This contradicts the choice of \(C\). Thus every exterior component
contains a root.

## Connected case

Here all exterior vertices belong to \(Y\). Project the exterior
end of each link to itself if it is in \(L\), otherwise to the
unique vertex of \(L\) where its component off \(L\) attaches.
Two distinct projections of links at adjacent sites of \(F\) give
the forbidden disjoint paths. To see this, subdivide \(xy\) in
\(L\), take a two-fan from the new vertex to the two projections
and remove the new vertex. This gives disjoint paths from \(x,y\)
to the projections in \(L-xy\), allowing paths with no edges.
Extend through the separate attached components when needed and
then along the two links. Because no site of \(F\) is isolated,
all links at a single site have the same projection and the
projection is constant on each component of \(F\).

Every vertex of \(L\) with a neighbor outside \(L\) occurs as a
projection, since an attached component missing \(C\) would give
a cut vertex in \(J\). At least three such vertices exist by
3-connectivity and \(|L|\ge3\), even if \(L\) is a triangle.
Thus there are exactly three projections, in bijection with
three components of \(F\). Necessarily \(h\) is odd and a chord
has both ends unavailable. Number the sites so both ends are even.
One class consists of all odd sites and two classes split the
remaining even sites.

**The two even classes interleave in the ordinary cyclic order.**
To check this, take one chord end to be zero and label even
indices \(i\) by residues \(-i\bmod h\). These residues give a
cyclic order for the step \(h-1\), since its addition advances
the residue by one. The missing residues are \(0,d\), leaving
classes \(1,\ldots,d-1\) and \(d+1,\ldots,h-1\). Each contains
at least two consecutive residues since \(F\) has no isolate.
In the ordinary cyclic order the even indices after zero give
residues
\[
     h-2,h-4,\ldots,1,\quad h-1,h-3,\ldots,2.
\]
Each descending list contains both classes in the same order.
In particular, for **any two sites of one class**, some open arc
between them contains sites of both other classes. For odd ends
this follows by interleaving. For two even ends of one class take
the arc containing a site of the other even class. It also contains
an odd site.

Consider any component \(W\) of \(Y-V(L)\), attached to \(a\in L\).
Its contacts with \(C\) lie in the single class projecting to \(a\).
It has at least two contacts, since along with \(a\) they separate
it. With three or more, apply the tree parity argument to three of
them. Choose the closing arc **omitting** an open arc containing
sites of both other classes. The resulting even cycle misses \(L\)
and leaves a new ear between the other two projections. Indeed
use the segment of that open arc between the two sites and their
links and tails to \(L\). Any attached components used by these
tails are separate from each other and from \(W\). Adding the ear
to \(L\) gives a strictly larger 2-connected subgraph through \(xy\)
in the exterior of the new cycle, a contradiction.

Thus \(W\) has exactly two contacts \(p,q\). The graph induced on
\(W\cup\{p,q\}\) has no even cycle, since such a cycle would also
leave the same ear between the other two projections. Apply the
auxiliary count with this \(W,p,q,a\). It forces \(W\) to be a
singleton. Its length-two path between \(p,q\) has the same parity
as their arcs on \(C\), since the sites are in one index class.
Once again choose the arc leaving the ear, a contradiction.

There are no such components. All odd sites now link directly to
one vertex of \(L\), and two consecutive odd sites together with
that vertex give a square in \(K\). This finishes the connected case.

## Split case

Let \(X\) be the component of \(x\) in \(K-V(C)\). The two
components \(X,Y\) each have at least two distinct contacts on
\(C\) by 3-connectivity, since \(xy\) is their only other exit.
Every component of \(F\) belongs entirely to one side. Indeed links
from opposite sides at adjacent sites of \(F\) give disjoint tails
to the roots, and every site has a neighbor in \(F\). This excludes
even a single site with contacts on both sides. In particular a
triangle through \(xy\) is impossible here, since the common
neighbor would have to lie on \(C\).

Each component \(W\) of \(X-x\) has at least two distinct contacts
on \(C\), since these sites and \(x\) separate it. Three contacts
would allow the tree parity argument in \(W\) with an arc omitting
a contact of \(Y\), a contradiction. For the two contacts \(p,q\)
the graph induced on \(W\cup\{p,q\}\) cannot contain an even cycle,
since it would avoid \(Y\) and all its contacts on \(C\). The
auxiliary count with \(a=x\) therefore forces \(W\) to be a
singleton \(w\). Its two contacts have opposite parity, since
otherwise the two-edge route via \(w\) and an arc omitting a
contact of \(Y\) would improve \(Y\).

Every \(X\)-site is therefore linked either directly to \(x\)
or via one such singleton. All these links have distinct sites.
Coincidence between a direct and an indirect link gives a triangle
in \(K\), and coincidence between links from different singletons
gives a square. In particular no two direct sites are at cyclic
distance two, by square exclusion.

**At most one singleton occurs.** If \(2h=6\), a chord of even
separation is impossible by triangle exclusion. Then \(F\) has
two parity classes, one on each side, so no singleton can contact
both parities. Otherwise \(2h\ge10\). Suppose there are two
singletons, giving two disjoint two-edge routes between pairs of
sites of opposite parity. When the pairs do not interleave,
replace the two disjoint bypassed arcs by those two routes.
Each bypassed arc is odd and has length at least three, since
length one would form a triangle. This gives a shorter even cycle.
When the pairs interleave, use both two-edge routes and either
pair of opposite arcs. The sums of opposite arc lengths are even
since each pair of route ends has opposite parity. The two even
cycles have lengths summing to \(2h+8<4h\), so one is shorter.
All these cycles avoid \(Y\), contradicting our choices.

If \(h\) is odd, number the sites with any unavailable ones even.
The intact odd class must lie on the \(Y\) side. Otherwise all but
at most one of its \(h\ge3\) sites would be direct neighbors of
\(x\), forcing two such sites at distance two. Consequently there
is no singleton on the \(X\) side and \(x\) has at least two
direct links to even sites. Of the two arcs between them one has
length divisible by four since \(2h\equiv2\pmod4\). Choose an odd
site one step from its midpoint. The two segments of the arc to
that site differ by two and each extends to the required path using
its direct link to \(x\) and a common tail in \(Y\) to \(y\).

Now \(h\) is even, hence \(h\ge6\). Both chord ends must be
unavailable since otherwise \(F\) is connected. Multiplication
of indices by \(h-1\) modulo \(2h\) changes the step order to the
ordinary cyclic order since \((h-1)^2\equiv1\pmod{2h}\), and it
negates even indices. Normalize the two deleted sites to
\(0,2h-2b\), choosing orientation and starting point so the
\(X\) class corresponds to the transformed interval
\(1,\ldots,2b-1\). Thus \(b\ge2\), and the physical sites of \(X\)
are precisely
\[
 h-1,h-3,\ldots,h-(2b-1),\qquad 2h-2,2h-4,\ldots,2h-2(b-1)
 \quad(\bmod 2h).
\]
At most one of the \(b\) odd sites can use a singleton, while two
consecutive terms in this list cannot both link directly to \(x\).
Thus \(b\le3\).

* For \(b=3\), the sites \(h-1,h-5\) both link directly to \(x\).
  The site \(h-2\) is available on the \(Y\) side since \(h\ge6\).
  The segments from the two direct sites to it have lengths one and
  three. Use the same tail from it to \(y\).
* For \(b=2\) a singleton \(w\) is necessary, with one contact
  \(p=2h-2\) and, after reflection if necessary, the other
  \(r=h-3\). Put \(j=h/2-2\), a \(Y\)-site strictly between \(0\)
  and \(r\). From \(x\) go via \(w,r\) down the indices to \(j\),
  or via \(w,p\) down to \(2h-4\), across the chord to \(0\),
  and up to \(j\). These simple paths have lengths \(h-1-j\)
  and \(5+j\), differing by exactly two. Extend each by the same
  tail from \(j\) through \(Y\) to \(y\).

All concatenations are simple because the part of each path on
the cycle is disjoint from the interiors of its exterior tails,
and the two tails are on distinct sides. This completes the
3-connected case.

## Passing from 2-connectivity to 3-connectivity

If \(J\) is not 3-connected, take a two-vertex cut \(\{a,b\}\)
and a component \(W\) of its complement avoiding both \(x,y\).
One exists since \(xy\) is an edge. Choose such a cut and component
minimizing \(|W|\). Each cut vertex has a neighbor in \(W\),
and \(|W|>1\) by minimum degree. If one cut vertex has only one
neighbor \(w\) in \(W\), replace that cut vertex by \(w\) in the
separator. A component in \(W-\{w\}\) gives a smaller eligible
choice. Thus \(a,b\) each have at least two neighbors in \(W\).

Form \(J_0\) from \(J[W\cup\{a,b\}]\) by adding \(ab\) if absent.
It is simple with minimum degree at least three. It is 2-connected,
since paths after any vertex deletion in \(J\) can replace any
excursion to the other side by \(ab\), and a simple path cannot
use such an excursion with only one cut vertex left. It has no
two-vertex cut. After any pair deletion other than \(a,b\), one
or both of \(a,b\) remain in a single component, and any other
component would be strictly smaller than \(W\) and separated by
the same pair in \(J\). Deleting \(a,b\) itself leaves \(W\)
connected. Thus \(J_0\) is 3-connected. Its edge-deleted graph
\(J_0-ab\) is a subgraph of \(K\), including when \(xy=ab\).
Apply the result above at \(ab\). In particular the proof allowed
a possible triangle created by this added edge.

If \(xy=ab\) the two resulting paths already suffice. Otherwise
\(J-W\) made complete on the pair \(a,b\) by adding \(ab\) if
necessary is also 2-connected by the same excursion argument.
It has order at least three. Take a cycle in it through \(ab\)
and \(xy\), which exists by subdivision and 2-connectivity.
Removing \(ab\) leaves a physical \(a\)–\(b\) path through \(xy\)
outside \(W\). Together with each of the two paths just obtained
it makes a simple cycle in \(J\), since the two sides meet only
at \(a,b\). Remove \(xy\) from each to obtain the claimed paths.

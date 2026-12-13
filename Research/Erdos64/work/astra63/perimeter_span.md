# A uniform span and pathwidth bound

Work with a path \(P\) and arbitrary chords between its sites.
Let \(u\) be the number of sites having **no** chord, counting
the two path ends if applicable. Suppose this finite simple graph
has no simple cycle of power-of-two length at least four.

**Theorem.** Every even simple cycle using at most two chords has
length at most \(C(u+1)\), for an absolute constant \(C\).
Consequently the graph has pathwidth \(O(u+1)\). There is no
maximum degree assumption or comparison against smaller graphs.
The constant obtained by this proof is ineffective.

Unlike the [span tightness](even_perimeter.md) for a typical
site, this is a worst-case assertion. A lone even-span chord
closes an **odd** cycle, so it takes a second chord to control
such spans. We localize to intervals supporting long even cycles,
retaining almost all chord incidences needed for minimum degree.

## Interval family

Count interval length by edges, size by sites. Take the following
intervals on the ordered path.

* The whole interval of an odd-span chord.
* For any two **even**-span chords joining disjoint intervals
  \([a,b],[c,d]\), \(a\le b<c\le d\), in either matching of
  their ends, take both intervals. An interval may be a point.

In the second case the two intervals and chords form a simple
even cycle of length \(b-a+d-c+2\). This uses distinct chords,
and the formula includes the case of a shared chord end. Equivalently
we use all pairs of even-span chords whose spans overlap in at
least one path edge. The pair of odd-span chords needs no separate
test: if they close a simple cycle using just path edges otherwise,
the length is at most the sum of their spans plus two.
Two chords of opposite span parity cannot give an even cycle.

Suppose the theorem false. On a sequence of examples the
largest interval length \(D\) has \(D/(u+1)\to\infty\).
Take an integer \(K\to\infty\) with \(K=o(D)\). Call a
member of the interval family large when its length is at
least \(K\). Take the union of all large members. Its components
are the maximal contiguous intervals therein, including together
consecutive occupied sites. A largest component has size \(M\ge D\).

## A bounded number of directions

Fix a component \(J\). Consider all even-span chords from \(J\)
to the right of \(J\). If the hull of their right ends has length
at least \(K\), it belongs to a single component \(J'\) to the
right, by using two chords to its extreme points. The two left
ends may coincide. Similarly on the left. Join two components
when even-span chords between them have ends of spread at least
\(K\) **on each side**. The resulting simple graph has degree at
most two by this observation. In fact for the right-going family
just considered, if the right hull has length at least \(K\)
then all its right ends lie in \(J'\). If its left ends also
have spread at least \(K\), this gives precisely such a link.

Start at a component of size \(M\). Select the components within
graph distance \(r\), with total size \(T\). We can arrange that
their number \(q\) satisfies \(qK=o(T)\) and their outermost
layer has total size \(o(T)\). Take \(R\to\infty\) with
\(RK=o(M)\). The cumulative sizes start at \(M\) and end
at most \((2R+1)M\), so for some \(1\le r\le R\) the ratio
of successive cumulative sizes is at most
\((2R+1)^{1/R}=1+o(1)\). Use that radius. There are at most
\(2R+1\) selected components and \(T\ge M\).

## Recovering local chords

Take the graph on the selected intervals, including just their
path edges and all chords between retained sites. Add also, for
each direction at each selected interval with opposite hull
of length less than \(K\) as above, the sites of that hull
and the chords to them. These extra sites number \(O(qK)=o(T)\).

All but \(o(T)\) selected sites still have a chord. Ignore the
outermost layer and the original \(u=o(T)\) exceptions. An
odd-span chord leaving a selected component has span below
\(K\), so costs at most \(2K\) possible sites per component.
For even spans, the small opposite hulls were added. In each
other direction, either the ends within the component cost at
most \(K\) sites, or the two components are linked, so the
opposite sites are already present.


The [span tightness proof](even_perimeter.md#why-chords-cannot-escape)
applies verbatim to the disjoint intervals with \(o(T)\) extra
sites. More explicitly, include the extra sites among the deleted
ones when choosing the degree threshold, marking contact with
the deletion. The marked packing test uses only dyadic exclusion
and the size of that deletion. All sites in the limit are on lines
since we have \(2q=o(T)\) path ends. Thus no marks remain,
the deleted degree sum is sublinear, and the splitting count
uses the ends of all surviving path segments. Each line in one
limit component is the same line, as proved there. A chord
between intervals counts as having infinite span for this argument.

Consequently for \(h=\lfloor\sqrt K\rfloor\), except at a set
\(Z\) of \(o(T)\) sites of selected components, every site has
a chord to a site of its own component at distance at most \(h\)
on the path. This is the sole limit assertion needed below.

## Charging the shorter side

Let \(c>0\) be the chordless fraction forced by
[even-perimeter closure](even_perimeter.md) on all sufficiently
large even cycles in a dyadic-free graph. Decrease \(c\) to at
most \(1/2\). On any interval in a selected component, every site
except those in \(Z\) or within \(h\) of an end has a chord of
the cycle whenever the interval occurs as a whole path section
of the cycle under consideration. Indeed the short chord stays
in the interval and cannot be an edge of that cycle at this
interior site.

Call an interval in a selected component heavy if at least
\(c/8\) of its sites belong to \(Z\). The union of the heavy
intervals has size \(o(T)\). Here and below we use the elementary
interval covering bound: take disjoint intervals greedily in
decreasing order of size. Each rejected interval is contained
in the triple of the interval rejecting it, so the union size
is at most three times the total selected size. For heavy
intervals the latter size is at most \(8|Z|/c\).
Call the contiguous components of the heavy union \(B\).


Consider a large generating interval \(I\) in a selected
component strictly inside radius \(r\). If generated by one
odd-span chord, it is heavy: at least \(c|I|\) cycle sites
lack chords, and at most \(2h+2=o(K)\) are lost at the ends.
Suppose it is generated by a pair of even-span chords and
is not heavy. Write \(I'\) for the opposite interval.
If \(I'\) lies in a selected component, then \(I'\) must
be heavy. Otherwise the total number of chordless sites is
at most
\[
               (c/8)(|I|+|I'|)+4h+4 < c(|I|+|I'|),
\]
impossible since \(|I|\ge K\).

If \(I'\) is not contained in a selected component, it has
length less than \(K\). Indeed otherwise it is in its own
component, which would be linked to the component of \(I\).
If both its ends are outside the component of \(I\) on the
same side, the opposite hull in that direction has length
less than \(K\) as well: the two ends on \(I\) are already
separated by at least \(K\), so a longer hull would have
been selected. Otherwise \(I'\) crosses a boundary of the
component of \(I\) and is contained within distance \(K\)
of that boundary. Here disjointness from \(I\) prevents it
from straddling the whole component.

Thus we have a list of intervals \(B\) of **total** size
\(o(T)\), after including also all small opposite hulls
and the \(K\)-neighborhoods of both ends of every selected
component. Every nonheavy \(I\) under consideration has its
opposite interval contained in some \(B\). We must allow
arbitrarily many \(I\)'s charging the same \(B\).


Fix one such \(B\). Whenever \(I\) is nonheavy and
\(I'\subset B\), even allowing every site of \(I'\)
as chordless gives
\[
                  c|I|\le (c/8)|I|+2h+2+|B|.
\]
Thus \(|I|\le 2|B|/c\) for large \(K\). All those
\(I\)'s meeting \(B\) cost \(O_c(|B|)\) sites in union.

For the \(I\)'s entirely to the left of \(B\), take their
joint hull \(H\), if nonempty. The two extreme ends have
even-span chords into \(B\). Hence \(H\) itself is a
generating interval, since these chords overlap in at
least one edge, possibly ending at a common site. Its
length is at least \(K\), so it lies in a single component,
necessarily selected since it contains one of the \(I\)'s.
Either \(H\) is heavy, already covered, or the same
inequality gives \(|H|\le2|B|/c\). Reflect for intervals
to the right.

Summing over \(B\), all the generating intervals of
selected components strictly inside radius \(r\) cover
only \(o(T)\) sites. They cover \(T-o(T)\) by construction.
This proves the theorem.

## Consequences

Put \(L=\lceil C(u+1)\rceil\), increasing \(C\) if
necessary. Every chord of span above \(L\) has even
span. For two such chords crossing the same path cut,
the sum of the separations of their respective left
and right ends is at most \(L\), by the two-chord cycle.
Thus at each prefix at most \(L+1\) left ends of long
chords have neighbors beyond the cut, in addition to
the last \(L\) prefix sites for short chords and path
edges. These prefix boundaries, each with the next
site added, are bags of a path decomposition of width
at most \(2L+1\). Every edge is covered at its later
endpoint, and each vertex stays until its last forward
neighbor has been introduced.


For an **odd** dyadic-free perimeter with \(u\) chordless
sites every chord has one odd arc. Cut the perimeter open
at any edge outside this arc and apply the theorem with
the same chords. Thus the odd arc has length at most
\(L\). In particular on growing odd cycles with \(u=o(n)\)
every chord eventually has odd shorter circular span,
bounded by \(C(u+1)+1\). The case of fully chorded odd
perimeters has absolute bounded circular bandwidth.
See [the finite obstruction](odd_trap.md) for the
remaining parity issue.

# Longest terminal paths at any bounded degree

**Written theorem.** The [longest-path gap theorem](longest_gap.md)
extends to **every fixed maximum degree**. In the local version
replace the first hypothesis by dyadic exclusion, \(|G|=O(m)\),
maximum degree at most a fixed \(\Delta\), and minimum degree
at least three except at \(o(m)\) sites. In conditions 2 and 3
replace “only cubic sites” by “only sites of degree at least
three”. The same proof applies if a further \(o(m)\) components
are exempt from conditions 2 and 3.

In particular, in the [least one-defect graph](terminal_comparison.md)
with maximum degree at most \(\Delta\), after a bounded number of
edge and site deletions, a longest path of length \(m\ge\delta|H|\)
between prescribed endpoints has a strictly shorter alternative
of length at least \((1-\epsilon)m\), for all sufficiently large
\(m\) depending on \(\delta,\epsilon,\Delta\) and the deletion
bound. Exempt components containing a site that lost an edge or
the possible defect. For every other component, deletion inside it
leaves each piece attached to the path by 2-connectivity of \(H\).
A component with a single foot would give a cut vertex. When the
apex construction is used all sites retain their degree and only
the new apex can be bivalent. Thus the same minimum comparison
applies. The result gives no uniform threshold as \(\Delta\)
increases.

## Sorting the feet

Suppose a sequence contradicts the theorem. Use the same notation,
bins, two geometric facts and three-rail lemma with longer arms as
in [the subcubic argument](longest_gap.md). Equal lengths within
each bin give at most two feet there, even with multiple incidences
at the same foot. Discard the exempt components, those with sites
of degree below three and those touching a path endpoint. They
touch only \(o(m)\) sites of the path. Omit chords at the path
ends as well. Every remaining component has at least two feet
and supplies an ear of power-of-two length in different bins.
Indeed two neighbors on the path of one component site give
length two. Otherwise use the apex hypothesis. As before take
length one for chords.

Components meeting at least three bins still account for only
\(o(m)\) sites. Repeat the paired selection in the subcubic proof:
among linearly many components of bounded size with fixed lengths
between the three bins, greedily keep linearly many with **disjoint
feet**, possible since each foot occurs in at most \(\Delta\)
components and each component has at most \(2K\) feet. Then
thin by spacing on the first bin and take one arm per component
in successive pairs. This gives the same forbidden three paths.

Thus only two-bin components and chords remain. Call each one
a connection. At each of its sites label it by the opposite
bin, allowing a site several labels. We use the following fact
for every fixed \(c\ge0\).

**Local agreement.** Only \(o(m)\) sites in a bin have a label
differing from a label at a site within distance \(c\) in that
bin, including at the same site.

Indeed suppose linearly many do. Select two witnessing connections
per site with common bins \(A,B,C\), where both sites are in
\(A\). They are different connections. Each connection occurs
in a bounded number of these witnesses by its bounded number
of feet and fixed \(c\). Keep linearly many witnesses with
bounded component orders by the total order bound. For either
connection we can use its power-of-two passage, with socket on
\(A\) at bounded distance from the original site. This is because
any two feet it has on \(A\) are separated by the length of a
passage through that same bounded component. Choose fixed arm
lengths and thin greedily so the two sockets of each column lie
in a short interval disjoint from all the other such intervals,
with successive intervals separated by more than twice the largest
arm length. Insist also on disjoint feet between columns, using
the degree bound. The crossing formula forces reverse order on
both outside paths. Both arms of each column are private, even if
their sockets coincide. The three-rail lemma contradicts this.

## Components with four feet

There are \(o(m)\) such components. Otherwise keep linearly many
of bounded order with two feet \(a<a'\) in one bin and
\(b<b'\) in another. The bin at \(a\) may be taken first.
All four cross pairs have multiple lengths by
[the equal-ear lemma](equal_ears.md), except for the single-edge
configuration there. Consider the site \(a+1\) strictly inside
the first pair. Apart from \(o(m)\) exceptions it has a
connection to the second bin by local agreement and the degree
hypothesis. It is a different connection. Take its passage
to any of its opposite feet \(y\). In the multiple-length case
either \(y>b\) or \(y<b'\). In the former case its coordinates
increase with those of \(a,b\), in the latter with those of
\(a',b'\). This would force a single cost for that cross pair.

In the edge case, the length-two passages must be reversed by the
crossing formula as in the subcubic proof. The same calculation
there excludes \(y\) strictly between the opposite feet or
outside them. If \(y=b\), use the increasing pair with
\(a+3,b+3\). Its required cost gives \(p=2\), where \(p\)
is the length of the new passage. If \(y=b+3\), the increasing
pair with \(a,b\) requires \(p=1\). These equalities also
require the new connection to be rigid at that pair. By the
equal-ear lemma it must be a chord or another edge configuration.
The chord to \(b+3\) makes a square with the length-two passage
from \(a\) to \(b+3\) and the edge to \(a+1\). An edge
configuration giving length two to \(b\) must have a second
opposite foot, necessarily \(b+3\) by the exclusions just proved.
But its other passage from \(a+1\) then has length three instead
of one. This finishes the four-foot case. Discard these components.

## Counting the cost of a repeated label at one site

Let \(R\) count the remaining connections. Select one power-of-two
passage per connection, including length one for chords. The sum
of lengths is \(O(m)\) by disjoint component interiors and bounded
degree. For a bin pair orient one bin in reverse. The selected
passages have weakly increasing coordinates in this orientation.
Indeed a strict inversion would require fixed costs in the original
crossing formula. A component always has multiple passage lengths
between any two opposite feet by the equal-ear lemma, and two
chords in the forbidden order are impossible by square exclusion.
The weak order in fact holds for **all** choices of opposite feet.

List the connections of each bin pair in this weak order. First count all feet of the connections,
including any second foot in the same bin. Within each bin
\(o(m)\) sites have no labels and only \(o(m)\) adjacent labels
differ. Thus the union of occupied sites has \(o(m)\) gaps for
each label. Passing to a single selected foot per side might
create extra gaps. We handle that issue by **keeping the full
coordinate span in each constant-label run** in the next count.

For fixed \(L\) a power of two at least four, omit passages of
length greater than \(L\) for the placement count. Use the sum
\(h_i\) of the two oriented coordinates, replacing \(2i\)
by \(h_i\) in the placements
\[
                        h_i+p_i,\quad h_i-p_i+4L .
\]
They are all distinct within one bin pair. The argument in
[the strip bound](reversed_rungs.md) works since the coordinate
difference sum between ordered passages is exactly the difference
of heights. One coordinate may agree. Its arc then has length zero
and the common foot occurs once on the cycle. If both coordinates
agree and the lengths agree, two different passages with these
ends give a dyadic cycle of twice the length. Two distinct chords
with both ends the same are impossible.

For precision, split each list of *all* selected passages wherever
either coordinate passes into a new contiguous run of sites having
that opposite label, before omitting long passages. There are
\(o(m)\) resulting lists, since each oriented coordinate is weakly
increasing and the count of runs follows from local agreement.
For each list the number of distinct placements is at most the
sum of its two coordinate spans plus \(4L+1\). Over all lists
these spans sum to at most \(m+o(m)\) since within each label run
of a bin the spanned intervals have disjoint interiors, and sites
with multiple labels contribute only \(o(m)\) by local agreement.
Consequently \(2R\le m+o(m)+O(m/L)\) for fixed \(L\), with the
constant on the last term independent of \(L\). Letting \(L\)
increase gives
\[
                               2R\le m+o(m).
\]

## Three feet would overfill this bound

Let \(D\) count connections with a double foot group, say
\(a,a'\) in one bin and just \(b\) in another. Charge that
connection to \(b\). Call a charged connection good if all
sites strictly between its double feet have at least one remaining
connection and every such connection goes to the bin of \(b\).
All but \(o(m)\) charged connections are good. Indeed for each
fixed size bound, local agreement within that bound and the
\(o(m)\) sites with no connection suffice, as each bad site can
spoil only boundedly many bounded spans. Above the bound the
total order estimate applies. Let the bound grow after taking
limits.

In a good span, any connection at an interior site can have
**only** \(b\) as its opposite foot. A different opposite site
would give a strict crossing with one of the two outer feet and
force a unique length there. Moreover if it has a second foot
on the first bin, that foot cannot lie strictly outside the
closed span. Two equal-length passages interlacing at
\(s<t<u<v\), with pairs \(s,u\) and \(t,v\), would give a
simple longer path by the reversal, gaining \(2(u-t)\).
Their interiors are disjoint since the components differ.

For each site \(b\) receiving a good charge, choose a shortest
good span charged there. Its interior has at least two sites.
A connection there cannot have a second foot in the first bin,
since this would give a shorter good span charged to \(b\)
(including the possibility that one end is shared). Thus at
least two **two-foot** connections also occur at \(b\).
If \(d_b\) counts all charges there, then the excess over one
of the number of connections incident to \(b\) is at least
\(d_b+1\). At a site with charges but no good charge the
excess is at least \(d_b-1\), losing only \(o(m)\) in total.
There are at least \((D-o(m))/\Delta\) sites with good charges.

The total foot count with multiplicities is \(2R+D\). There
are \(m-o(m)\) distinct occupied sites. Counting excess gives
\[
          2R+D\ge m+D+D/\Delta-o(m).
\]
Hence \(D=o(m)\) by the placement bound.

## Final strips

Now \(2R=m+o(m)\) and the total excess of incidences is
\(o(m)\). Delete every three-foot connection and every connection
touching a site of positive excess. Only \(o(m)\) are deleted by
bounded degree. The surviving two-foot connections form an exact
reverse matching in each bin pair. The number of constant-label
runs is still \(o(m)\). Split the ordered lists wherever either
coordinate skips a site. Every break costs an end of a run, so
there are \(o(m)\) full strips with \((m-o(m))/2\) positions
and bounded mean rung length. Even when length two occurs,
[the repeated halving proof](reversed_rungs.md#allowing-two-edge-rungs)
rules this out. This proves the theorem.

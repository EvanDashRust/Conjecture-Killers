# The step above a relative gap

Use the [one-sided comparison](modulus_gap.md#a-stronger-alternative-at-the-upper-end-of-a-gap)
with \(q=1\) or \(2\) and \(t=1\). Assume the shorter
alternative is missing. Thus there is no length in
\([m-\epsilon m,m)\) congruent to \(m\) modulo \(q\).
Use the same minimum or local comparisons and order bound.
All statements about linear or negligible families refer to
sequences tending to infinity with the comparison allowance
tending to infinity and \(o(m)\) low-degree vertices, as there.

There is a distinction between a progression starting **exactly**
at \(m\) and the following shifted step-two conclusion. The latter
asks for constants \(b<\infty,c>0\) such that
\[
                  m+2j,\qquad b\le j\le cm
\]
are all attained, for integral \(j\). Here are three partial
results.

* A linear family of bounded components supported entirely
  on one bin forces the shifted conclusion.
* A linear family of bounded, strictly lengthening crossing
  replacements on disjoint intervals with disjoint supporting
  connections between pairs would give the shifted conclusion
  if one member of every pair has a free choice of lengths two
  apart. The closing argument below excludes the case of an
  actual two-foot supporting component entirely.
* More generally a common divisor obstruction for bounded
  independent changes is given below. If the shifted conclusion
  fails even on subsequences, then either the feet of
  components of growing order cover a positive fraction of the
  path along a subsequence, or linearly many bounded components
  have **at least three** feet distributed across at least two
  bins, possibly including hubs. The step in general remains open.

## A weighted path lemma

Take a unit path \(I\) from \(x\) to \(y\), and a connected
nonempty \(W\) disjoint from the path. Add edges from \(W\)
to sites of \(I\), including both ends. Use only these edges
and those of \(W,I\). Every vertex in \(W\) has degree at least
three, and each component of \(W-z\) has a link to \(I\) for
each \(z\in W\). Assume square exclusion and that no passage
between sites of \(I\) through \(W\) is shorter than its span.

Then the gcd of the differences of simple \(x\)-to-\(y\)
path lengths divides two. In particular the lengths are not
all equal.

Suppose otherwise and choose an integer \(g>2\) dividing
all differences, taking \(g=3\) if all differences vanish.
No vertex of \(W\) sees two sites of \(I\). Indeed its two-edge
passage spans at most two. Span two gives a square and span
one gives a gain of one by substitution.

Suppress all internal vertices of \(I\) that have no neighbor
in \(W\), recording the actual positive lengths on the
remaining spine. The resulting weighted graph \(M\) is simple,
since every off-spine edge is internal to \(W\) or joins it to
the spine. Every nonroot has degree at least three. Completing
at \(x,y\) produces a 2-connected graph. Deleting a vertex of
\(W\) leaves every piece joined to the spine, and deleting a
spine vertex leaves each nonempty spine portion connected to
\(W\) at a surviving extreme. There are at least four vertices
by the nonroot degree bound.

Use the [3-connected piece construction](rigid_routes.md#suppression)
in this completion. If it is 3-connected set \(u=x,v=y\).
Otherwise choose a smallest component avoiding \(x,y\) after
deletion of a separating pair \(u,v\), keep it with its
incidences into \(u,v\), and add \(uv\) if needed. Here the
minimum is over all such pairs and components. The resulting
graph \(J\) has at least four vertices by the nonroot degree
bound. Completing the pair preserves 2-connectivity by
excursion replacement. A separating pair in \(J\) other
than \(u,v\) would leave a smaller component avoiding the
surviving boundary vertices, contradicting the choice.
Deleting \(u,v\) itself leaves a connected graph.
In either case the weighted lengths of all \(u\)-to-\(v\)
paths avoiding \(uv\) agree modulo \(g\). In the cut case,
take an \(x\)-to-\(y\) path in \(M\) meeting the chosen
component. Such a path exists by two disjoint links from
a vertex of the component to \(x,y\) in the completion.
Their union does not use a new \(xy\) edge. The path goes
through the chosen component between \(u,v\) exactly once,
so all the asserted paths can substitute there.

Take a cycle \(C\) through \(u\) in \(J-v\) maximizing the
component containing \(v\) off \(C\). As in
[the peripheral cycle argument](rigid_routes.md#a-cycle-in-the-completion),
every site of \(C\) sees that component. For each
\(i\in C-\{u\}\) continue from \(i\) to \(v\) in the component
after a single link. Either \(u\)-to-\(i\) arc gives a path
avoiding \(uv\). Therefore
\[
                  2d_C(u,i)\equiv w(C)\pmod g
\]
in a fixed cyclic direction. Subtraction for successive sites
shows \(g\mid2w(e)\) on every edge of \(C-u\). Since \(g>2\),
all these edges must be spine edges. The path \(C-u\) has at
least one edge, and both its ends lie on the spine. If \(u\)
belongs to \(W\), it sees two spine sites, impossible. Otherwise
all of \(C\) lies on the spine, again impossible. The artificial
edge \(uv\) was never used on \(C\). This proves the lemma.

## Choosing directions at the positive-savings test

For \(q=1,2\) we may orient all path bins by the original
direction of \(P\) at this step of
[the one-sided proof](modulus_gap.md#positive-savings-and-bounded-refinements).
More precisely, after the bounded refinements and deletions,
every pair of passages with four distinct feet and disjoint
interiors increasing on both bins satisfies
\[
                         u+v\le p+p',
\]
where \(u,v\) are the two coordinate gaps, and \(p,p'\)
are the passage lengths. For \(q=1\) this is direct. For
\(q=2\) modify the two-bin stabbing step. Use the supports
of **all increasing positive violations**, with their
connection indices on the auxiliary axis.

To bound their packing number, an arbitrarily large disjoint
family could be thinned to arbitrarily many in the same or
opposite orders. Opposite orders are excluded by even numbers
of swaps as in the original proof. In the same order, color
a passage at \(i,j\) of length \(p\) by \(i+j+p\) modulo
two. Every positive violation uses different colors, since
the ordinary reversal cannot give an even positive saving.
Keep four members with the same color on their first passages.
Let \(w_i\) be the sum of the coordinate gaps of member \(i\),
and \(p_i,p_i'\) its first and last passage lengths. Thus
\(w_i>p_i+p_i'\). For three of the members \(i<j<k\),
the two first passages at \(i,k\) have the same color, as
do the two last passages. Their respective gaps in coordinate
sums are at least \(w_i+w_j\) and \(w_j+w_k\). Hence
\[
        p_i+p_k\ge w_i+w_j,\qquad
        p_i'+p_k'\ge w_j+w_k.
\]
It follows that \(w_k>w_j\) and \(w_i>w_j\), impossible
for both consecutive triples of four members. This proves
bounded packing. The augmented transversal and the rest
of the positive-savings refinements now give the assertion.
The single-bin test is unchanged and excludes all positive
savings there after subdivision and discarding the selected
supporting connections.

## Combining the available gains

One may perform the positive-savings part of the one-sided
proof under the following weaker hypothesis on lengthening.
Either the shifted conclusion holds on a subsequence, or a
common divisor survives among the available gains. The
following argument specifies exactly which use of this
dichotomy is needed.

A bounded change is supported on one or two intervals of
bounded length on \(P\), uses boundedly many exterior vertices,
and reconnects each interval's ends as in
[the independent witnesses](modulus_gap.md#independent-witnesses-for-the-progression).
For the next paragraph also allow two intervals in two fixed
bins to have their ends **swapped**, in the following sense.
Orient the first bin forward, the second backward, and connect
the left end on each interval to the right end on the other.
For a family of these latter operations require disjoint,
consistently ordered intervals in those two directions,
and mutually disjoint exterior supports. Any subset yields
one path. Indeed the original segment between bins joins their
two right ends, so either parity of the number of swaps leaves
the two left ends joined in one path with no separate cycle.

In using gains from **different** pairs of bins it suffices
to take an even number of consecutive swaps per block, so the
ends of both block intervals are restored separately. For
a linear family of equal gains \(h>0\) this supplies a linear
family of bounded changes of gain \(2h\), by grouping successive
pairs and keeping bounded total span by averaging. For gains
from just **one** pair of bins we may use the individual
gains, including different choices within each repeated
operation, without doubling.

For clarity, take a fixed finite set of positive gains each
available on linearly many bounded changes of the first,
end-restoring kind, disjoint within its family. We can select
linearly many representatives of each with disjoint supports
also across families. Each choice removes only boundedly many
from any one family, by bounded total support size and internal
disjointness in that family. If the gcd \(d\) of the gains
divides two, all sufficiently large even increments up to
a positive fraction of \(m\) are available. Divide the gains
by \(d\), choose the first divided gain as modulus, and use
bounded nonnegative combinations of the others for one
representative of each residue. All larger values in the
same residue are obtained by adding the first gain repeatedly.
The length range can be chosen small enough that the available
multiplicities suffice. This proves the shifted conclusion.
The very same calculation applies to a single linear family
of consistently ordered swaps when each member offers all
of the listed gains and disjointness holds for their unions
of supports. Zero gains may be ignored. Conversely sums from
a fixed menu of gains with gcd \(d\nmid 2\) cannot give a
shifted step-two interval by themselves. Even a gcd of one
need not supply an increment of two at the start. For instance
the additive menu \(5,7\) misses two and four. This last
observation concerns arithmetic only.

## Consequences for a sequence

A detail about the order of the argument matters here. The
large-component tail in the general progression proof used
absence of *every* bounded-step progression. The shifted
step-two assumption alone does not provide that absence.
The first two consequences below concern the indicated
bounded components directly, with the positive-savings
refinements. For the final structural consequence we keep
possible failure of the tail estimate as an explicit alternative.

Carry out the bounded-order forest exposure in
[the one-sided proof](modulus_gap.md#bounded-radius-neighborhoods-in-the-exterior).
It uses only positive savings up to and including the
conclusion that each fixed-radius exterior ball has boundedly
many actual feet. For the positive-savings refinements,
set aside every selected supporting connection. At this point
we need not assume the path coverage of the discarded
components is negligible. The refinements still use only
boundedly many cuts and selected connections. Additional
singleton bins are as there.

If linearly many retained components of bounded order have
all feet on one path bin, discard the negligible number with
low-degree vertices and keep a common incidence pattern and
foot offsets on a linear family. The offsets are bounded
by the positive-savings test. The bounded comparison gives
the usual deletion condition and at least two feet. In the
interval of the extreme feet, all choices of terminal path
in the weighted path lemma have nonnegative gain. Indeed
all single passages are at least their span and the traversal
of the interval has net displacement its full length. A
linear family with disjoint intervals is needed here. It
exists because a bounded-cost one-bin component offers a
power-length passage by the apex comparison. At any fixed
leftmost foot there are boundedly many choices for the two
ends and length of that passage. Identical choices in two
distinct components make a dyadic cycle. Thus a greedy
selection of disjoint intervals retains linearly many.
The lemma and the gain calculation prove the first consequence.

For the second, suppose there are linearly many increasing
passage pairs with \(u+v<p+p'\), of bounded cost, with
disjoint interval supports on the same two bins and with
disjoint supporting connections between pairs. Suppose
at least one of the two passages in each pair belongs
to a component with exactly two feet in total. By the
[arbitrary-terminal theorem](general_steps.md#arbitrary-terminal-degrees)
it can take two lengths differing by two. The other passage
must have a different supporting connection, since it has
different endpoints. Keep a common pattern of gaps and
lengths, thinning to large fixed spacing on both bins.
The two possible gains are nonnegative by the positive test
and differ by two. Across pairs the two interval orders
must be opposite by spacing and the positive test. Thus
these are the consistently ordered swaps just discussed.
The gains have gcd dividing two and the shifted conclusion
follows. The argument also works whenever one passage
independently offers such a pair of lengths at the same ends.

## The residual alternatives

Test tightness after the bounded-order forest exposure, before
discarding the bounded list of supporting connections in the
refinements. More precisely, let \(F_L\) count distinct sites
of \(P\) touching a residual exterior component of order at
least \(L\). If
\[
                     \lim_{L\to\infty}\limsup F_L/m>0,
\]
we have the first residual alternative by diagonal selection.
The inner limit superior is along the sequence. A useful
sufficient condition for tightness is that the original
components off \(P\) have a uniform bound on their numbers
of feet. Another is uniformly integrable component orders,
that is, the total order above \(L\), divided by \(m\),
has iterated limit zero. Indeed the fixed-radius ball bound
at radius one gives a
uniform bound on the number of path feet per residual vertex.
Splitting the original components cannot increase the total
order above a given threshold.

Suppose instead the limit for \(F_L/m\) is zero. A bounded
number of discarded components cost \(o(m)\) path sites,
by taking the foot tail at high orders and the fixed-radius
ball bound at low orders. Discard also components containing
low-degree sites or exceeding the growing size allowance of
the comparison, with the same negligible loss. At each fixed
size the required comparisons hold eventually. One can restrict
to a cutoff growing sufficiently slowly while preserving path
coverage up to \(o(m)\) sites.

If the second residual alternative fails, then at every fixed
cost bound only \(o(m)\) retained components have three or
more feet distributed across at least two bins. The one-bin
consequence already disposes of the components entirely
in a single bin, and the usual one-neighbor deletion comparison
excludes a component with just one distinct foot. Thus, up
to \(o(m)\) lost path sites, we have only chords, edges into
the exposed singleton bins, and two-foot components between
different bins. Indeed at fixed cost all foot counts are
bounded, and the rest are controlled by \(F_L\).

Use now the
[degree-tail partition](unrestricted_gap.md#concentrated-incidences),
including the exposed singleton bins among hubs. The total
cost bound and the bound on incidences follow directly from
the positive test for chords and the order bound. Ignore
hub-only connections. Every active connection has one
ordinary foot and one hub, joined by a power-length passage
by the apex comparison. In the
[active and ordinary separation argument](unrestricted_gap.md#active-and-ordinary-sites-separate)
only weak ordering between strictly spaced copies is required.
This follows from the positive test. The ordinary excursion
has the required alternative at its ends by the two-apart
theorem, or is a chord. Thus for the active set \(S\) there
are only \(o(m)\) boundaries in the path bins. In the
[active count](unrestricted_gap.md#counting-on-the-active-part)
the same positive test gives concentration at a single hub
per target bin from almost all bounded windows. The fixed-site
bound gives twice the number of active connections at most
\(|S|+o(m)\). Since each covers just one ordinary site,
\(|S|=o(m)\).

On the ordinary part, at any fixed cost bound \(L\) there
are only \(o(m)\) connections involved in a strict inequality
\(u+v<p+p'\) for an increasing pair of cost at most \(L\).
Otherwise take one witness per offending connection. To
justify thinning at unbounded degree, a witnessing pair
has gaps at most \(2L\) in each bin. If a linear number of
the original connections use any site within \(2L\) of
ordinary sites of large degree, the degree-tail property would
fail as the degree cutoff grows. More explicitly the
number of ordinary sites of degree above \(N\) is \(O(m/N)\),
so their \(2L\)-neighborhoods have relative size tending
to zero uniformly as \(N\) increases. The sum of the
ordinary degrees there divided by \(m\) also tends to zero
by the tail property. Choose \(N\) large and discard these
witnesses. Fix the two bins and thin the rest greedily to
disjoint supporting connections and spaced interval pairs.
Each chosen interval can interfere with only boundedly many
remaining witnesses, since their designated feet are close
and have degree at most \(N\). Two chords cannot give a
strict inequality. The second step-two consequence therefore
applies, a contradiction.

A slowly growing cutoff now allows discarding the bad pairs
and all connections above the cutoff with only \(o(m)\)
lost sites. All increasing pairs among the remaining
ordinary connections satisfy exact equality. Apply the
[ordinary two-bin argument](hub_gap.md), with no doubled
groups to consider. The label agreement, placement count
and repeated halving give its contradiction. This proves
the residual dichotomy.

These alternatives describe what a failure of the shifted
interval would require. They do not establish that it can
fail. Neither one supplies a length exactly
two or four above \(m\).

## A stronger obstruction from a closing passage

Here is a restriction on the gains themselves, independent
of whether a shifted step-two interval exists. In particular
it actually excludes the two-foot crossing family described
above.

Use two disjoint oriented rails of total length \(O(n)\).
In \(n\) ordered columns there is a closing passage of a
fixed power length \(s\), allowing \(s=1,2\), from the first
rail to the second. In the same column there is a change
of fixed gain \(h>0\) of either of the following kinds,
using a common kind throughout.

* The change replaces a subinterval of the first rail only.
  Its support and the first closing contact lie in a column
  interval. These intervals are disjoint in order. On the
  second rail the closing contacts can be weakly ordered,
  including a constant site.
* The change replaces two subintervals, one on each rail,
  by two disjoint strands joining the left ends to the
  opposite right ends. On each rail the support and closing
  contact in a column lie in a column interval, with these
  intervals disjoint in order.

All closing passages meet the rails only at their ends.
Changes meet the rails only in the replaced intervals and
are disjoint from the unchanged rail parts except at their
joining ends. In either case all used vertices off the
rails are disjoint between columns. There is no disjointness requirement between
a change and a closing passage in the **same** column. A
dyadic-free sequence with \(n\to\infty\) requires
\[
                     v_2(h)>v_2(2s),
       \qquad\text{in particular}\qquad 4s\mid h.
\]

Indeed take alternate columns as marks for closure, reserving
the intervening changes. Between two marks use their closing
passages and both rail sections, with any subset of intervening
changes. This is a single simple cycle. In the two-rail case
the two through strands may exchange rails any number of
times, since a closing passage at each end joins them into
one cycle. In the one-rail case a common closing contact
is used only once. At each mark add the two rail coordinates
and take one common residue of this sum modulo \(h\).
These retained sums \(F_i\), translated to start at zero,
are strictly increasing. There are still linearly many marks
and their span is \(O(n)\). Between ranks \(i<j\) we therefore
have all cycle lengths
\[
                  F_j-F_i+2s+h u,\qquad 0\le u\le j-i.
\]
If \(v_2(h)\le v_2(2s)\), there are infinitely many powers
congruent to \(2s\) modulo \(h\), by multiplying \(2s\) by
powers of two congruent to one modulo the odd part of \(h\).
The [integer selection lemma](discrete_scales.md#integer-selection-lemma)
with \(a=h\) and correction \(2s\) gives a dyadic cycle,
a contradiction.

Apply this in particular to the spaced crossing family
above, respectively orienting the bins forward and backward.
If both passages are powers, take the longer as \(s\).
Then \(h=p+p'-u-v<2s\), impossible. If one supporting
component has just two feet, take its power passage for
closure and the two possible crossing gains differing by two.
All positive gains must be divisible by \(4s\), and zero is
also divisible by \(4s\). This is impossible. More generally,
any recurrent crossing pattern with a power passage between
the two rails in one of its supporting components has every
available gain divisible by \(4s\), for the length \(s\)
of that passage. Its closing contacts are within bounded
offsets since within-bin spans do not exceed the bounded
cost. The spacing may thus be enlarged by a bounded factor.

Likewise a repeated one-bin component from the weighted
path lemma cannot have a power passage to another bin
**near** it on a linear number of its disjoint intervals,
with bounded cost and bounded source distance. Here the
power passage uses a different supporting connection. Fix
the target bin, power length and one-bin component pattern,
and thin to sufficiently spaced source intervals. Bounded
cost gives only boundedly many uses of any one supporting
connection. The positive test gives weak order on the
target bin, or that bin is a singleton. The first kind
of change now forces every gain from the weighted path
lemma to be divisible by \(4s\), contradicting its gcd
conclusion. This separation and the two-foot crossing
exclusion use physical closures, so they hold even if the
length spectrum already has a shifted step-two interval.

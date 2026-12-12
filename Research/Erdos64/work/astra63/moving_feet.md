# Two moving groups and shared feet

This is the local argument for removing the degree restriction in
[the longest-path comparison](unrestricted_gap.md). It uses
minimality in the [one-defect class](terminal_comparison.md)
and the [crossing formula](longest_gap.md#geometry-and-the-supply-of-dyadic-lengths).
Suppose the path has the stated linear gap. We work along a
sequence with path lengths \(m\to\infty\). A power can include
one or two when describing paths, never when describing simple
cycles.

## The repeated configuration

Suppose linearly many different bounded components \(W\) have
the same finite pattern (isomorphic with all incidences and
relative offsets marked) and the following form.

* Each meets two distinguished bins at nonempty groups \(A,C\)
  of at most two feet each. Across copies the intervals of these
  feet are disjoint, strictly ordered on each bin (orient the
  bins separately). Within-group offsets are fixed.
* All remaining feet are in other bins, one per bin, at least
  one in total. In each such bin the contacts are weakly ordered
  across copies, allowing repeats. We assume no path of
  power length joins two such remaining feet using just the
  component and its incidences, even allowing moving feet
  internally, but no other remaining foot internally. This
  follows if the same tuple of remaining feet occurs in two
  copies, since two such passages would give a simple cycle of
  twice that power.
* All sites inside \(W\) have degree at least three counting
  their links to the feet. Each component of \(W-z\) still
  touches a foot for every \(z\in W\). All applications of
  minimality are on graphs of bounded size, smaller than the
  minimum under consideration.

In an individual copy identify the remaining feet into one
vertex \(b\), keeping only the components' own incidences.
There is no duplicate since it would give a two-edge passage.
A simple dyadic cycle created at \(b\) would open to a forbidden
passage between two remaining feet. Thus the graph so formed
is dyadic-free. A path ending at \(b\) opens to a single actual
foot, even when we do not prescribe which one.

**Claim.** If both \(A,C\) are singletons there is a power-length
arm from each to \(b\) with interior in \(W\). When one group
has two feet, **both** of its feet have power-length arms to
\(b\), with disjoint interiors in \(W\). Apply this separately
to each doubled group. We do not claim disjointness between the
two groups. All arms in this statement avoid other feet.

## Available changes on the two moving paths

Orient the two bin paths in their common column order. For every
passage from \(A\) to \(C\) through \(W\) record its length \(q\)
and the offsets \(x,y\) of its contacts on these paths, relative
to the contacts of a fixed reference passage of length \(q_0\).
Define the positive integer
\[
 g=\gcd\big(2q_0,\ \{q-q_0+(x-y),\ q-q_0-(x-y)\}\big)
\]
over all such passages. In particular \(g\mid 2q\) for every
passage. We use this implication:

> If an arm from either group to a remaining foot has length
> \(s\), with interior in \(W\), and \(2s\) modulo \(g\)
> contains arbitrarily large powers of two, the repeated
> configuration is impossible.

Here and below a residue containing arbitrarily large powers
contains them with bounded gaps in exponents, by eventual
periodicity modulo \(g\). This holds in particular when
\(2s\) is congruent to a power divisible by the full two-part
of \(g\).

To verify the implication, use the starting group of the arm
as center rail, the other as excursion rail, and the indicated
remaining bin as closing rail. The paired equal quadruples in
[the strip proof](chord_gap.md#a-variant-of-the-three-rail-lemma)
give independently repeated gains \(2q_0\). Use the arm of
length \(s\) at both closing marks. On an additional excursion
between two fresh columns, replacing just its first passage by
one of the recorded passages changes the baseline cost by
\(q-q_0+x-y\), and replacing just the last gives
\(q-q_0-x+y\). Interchanging rails only interchanges signs.
These are exact lengths since column intervals do not overlap.

Reserve \(2q_0\) extra excursions per generator just after
each mark before its switch columns, exactly as in the
[repeated contact argument](hub_gap.md#three-rails-when-the-closing-contacts-repeat).
The unmodified choices are part of the baseline. Groups are
still of fixed size, with linearly many of bounded span on all
rails. Take marks in one baseline residue modulo \(2q_0\).
The unadjusted cycles between these marks are congruent to
\(2s\) modulo \(2q_0\). The reserved changes at the first mark
can give any adjustment divisible by \(g\) modulo \(2q_0\),
using nonnegative coefficients less than \(2q_0\) by reduction
in this finite group. Thus every eligible target residue can be
matched with bounded signed cost. The limiting proof applies
with step \(2q_0\), choosing the largest eligible power below
the column count and descending by fixed exponent periods.
One may first pass to a residue class of exponents on an
infinite arithmetic progression of eligible exponents. This
gives the same positive normalized limiting scale and the same
strict interior margin as in the unit proof. Every choice uses
one passage per used column and a single closing arc, possibly
of length zero. This proves the implication.

## Consequences of avoiding that closure

There is a power passage among the feet by the apex argument of
[the path proof](hub_gap.md), applied before merging. Its ends
are not in the same bin, since that would close with the equal
bin distance. It is not between two remaining feet by hypothesis.
Thus it is either an arm to \(b\) or a passage between \(A,C\).
In the latter case \(g\) is a power of two, and an arm from
a moving group to \(b\) exists by connectedness.

Write \(2^v\) for the two-part of \(g\). Then \(v\ge2\).
Otherwise in the first case a power arm to \(b\) gives a
recurrent residue and in the second case \(g\mid 2\), both
impossible. Write \(\ell=2^{v-1}\). All moving passages have
length divisible by \(\ell\). Any power arm to \(b\) has
length **strictly less than** \(\ell\). When \(\ell=2\)
there can be no power arm to \(b\), so the power passage must
be between the moving groups, \(g=4\), and even a single
even-length arm to \(b\) is impossible.

## A doubled group supplies two private arms

Let \(A=\{a,a'\}\). All passages through \(W\) between them
have length \(d\) equal to the distance on the bin. Fix one,
\(Q=z_0\ldots z_d\), with ends \(a,a'\).
Call an internal index \(i\) accessible if there is a path
from \(z_i\) to a foot of \(C\) otherwise missing \(Q\) and
using only interiors in \(W\). There is at least one such
index by connectedness. If the access costs \(w\), the two
moving passages via this access have lengths \(i+w,d-i+w\).
Their source offsets differ by \(d\) up to sign and the
opposite offsets agree. Subtracting their two types of
generators shows that \(g\) divides both \(2i\) and
\(2(d-i)\). Thus every accessible index is at least
\(\ell\) from both ends.

Choose \(Q\) and an accessible index \(j\) **minimizing**
\(j\) over all such choices, measured from \(a\). An off-path
component inside \(W\) has at most two contacts on \(Q\),
including the ends, by the equal-distance tree argument. It
cannot have contacts at \(i,h\) where \(0<i<j<h\le d\).
Otherwise substitute its equal-length passage for that portion
of \(Q\). The old access from \(j\) misses the substituted
component, since that component cannot itself touch \(C\) by
minimality of \(j\). Thus \(i\) becomes accessible via the old
segment to \(j\), a contradiction.

Form a prefix with the sites \(z_1,\ldots,z_{j-1}\) and all
off-path components touching at least one of these sites.
Its only possible external neighbors are \(a,z_j,b\).
Indeed chords of \(Q\) would shorten it, and there are no
earlier accesses. Every off-path component in this prefix must
have a link to \(b\). Otherwise it has only its one or two
contacts on \(Q\). One contact strands it upon deletion of that
internal site, whereas two give passages of distinct lengths
by the [two-terminal theorem](general_steps.md#arbitrary-terminal-degrees),
impossible by equal distance. Completion at its contacts is
2-connected by the deletion hypothesis, since any remaining
piece must still reach a contact.

If \(j\ge3\), the prefix has at least two incidences to \(b\).
The third edges at \(z_1,z_2\) must go there directly or via
the off-path components, and no such component can touch both
adjacent sites. Keep the prefix and its three boundary vertices
with just their edges to the prefix. If \(z_j\) is a leaf,
strip it. Otherwise keep it as the one possible bivalent site.
Identify \(a,b\). A common neighbor already gives length two.
Otherwise this is a simple smaller comparison with merged
degree at least three, every interior degree still at least
three except for a possible loss from stripping the leaf.
A forced dyadic opens from \(a\) to \(b\). If it uses \(z_j\)
its length is at least \(j+1\), since any route to \(z_j\)
within the prefix before reaching \(b\) extends by the original
suffix to \(a'\). This is impossible since \(j\ge\ell\) and
a power arm must be shorter than \(\ell\). Hence this arm
uses only the prefix interior.

If \(j=2\), necessarily \(\ell=2\). Site \(z_1\) has either
a direct edge to \(b\) or a component linked only to it and
\(b\), since a second contact among \(z_0,z_2\) is impossible.
The direct case gives an even arm. In the latter case there
is an odd passage from \(z_1\) to \(b\). To see this, take that
component with its two feet. With no odd passage the graph is
bipartite. An odd cycle would give opposite parities via disjoint
access to the cycle in the 2-connected completion, trimming to
first contacts. The [capacity bound](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees)
added in the two directions requires total degree deficit
\(\sum_v(3-\deg v)_+\ge4\) in any nonempty bipartite
piece with an edge. Here a deficit of four would require both
feet to be leaves. Strip both in that case. If their neighbors
are distinct the remaining connected graph has deficit at most
two, impossible. If the neighbors agree, the remaining graph
is either a singleton of original degree two, or has a single
possible deficit of at most two, likewise impossible.
This argument applies also to a smaller dyadic-free graph on
merged feet. The capacity proof only requires the smaller-order
comparison. The odd passage preceded by one edge now gives an
even arm to \(b\), impossible for \(\ell=2\).

Apply the prefix construction independently from \(a'\) with
first accessible distance \(j'\). Then \(j+j'\le d\), by
considering any one access on any original passage. The two
prefix interiors are disjoint even though their chosen passages
need not agree. Indeed each interior is connected with a single
possible exit vertex in \(W\), namely its own boundary site.
Neither interior has a neighbor in \(C\) by first accessibility.
Each touches its own foot and not the other. If they intersected,
each boundary site would lie in the other interior by connectedness,
since each interior has a site outside the other. A path from the
first boundary site through \(W\) to a foot of \(C\) must then pass
the other boundary site on leaving the second interior, then
pass the first boundary site again on leaving the first interior.
This contradicts the existence of a simple access. This proves the two-arm claim.

## Two singletons

Write \(A=\{a\},C=\{c\}\). We first exclude a single
incidence from \(b\) to \(W\). If \(a,c\) have a common
neighbor then \(g\mid4\). A direct two-edge arm to \(b\)
is already impossible in that case. More generally with only
one \(b\) incidence, examine the chain of blocks between
\(a,c\) after dropping \(b\). There is at most one place on
this chain whose degree inside the chain can be below three
other than the ends. Indeed any branch hanging off the chain
must have a link to \(b\) by the deletion condition. A branch
at \(a\) or \(c\) is impossible by connectedness of \(W\)
and the presence of the other end. The sole edge to \(b\)
thus either touches the chain or serves one hanging branch.

All \(a,c\) lengths are even. Each nonbridge block on this
chain would be bipartite by disjoint access from its ports to
any odd cycle. Within the block only the two ports and at most
one other site can have degree two, and none has lower degree.
This contradicts the same capacity bound. Thus the chain
is a path with at most one internal site, necessarily of length
two via some \(z\). Now \(g=4\). Either \(zb\) is an edge
or a hanging component gives an odd passage between \(z,b\)
as in the preceding argument. Both give a forbidden even arm
from \(a\) to \(b\).

Consequently \(b\) has at least two incidences. Identify
\(a,b\), first stripping \(c\) if it has only one incidence.
If there is a common neighbor use the two-edge arm. Otherwise
the merged degree is at least three and at most one defect is
left. A forced power arm to \(b\) could in principle pass
through \(c\). In that case its length is \(D=q+s\), with
a moving passage of length \(q\) and a genuine arm from
\(c\) to \(b\) of length \(s\). Now \(g\mid 2q\), so
\(2s\equiv 2D\pmod g\). This power is recurrent since
\(D>q\ge\ell\). The closure implication forbids it.
Thus the arm from \(a\) avoids \(c\), and by symmetry the
same conclusion holds in the other direction. This proves
the claim.

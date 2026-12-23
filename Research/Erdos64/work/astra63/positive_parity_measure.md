# Positive measure for each attainable parity

Let G be a finite simple graph with no simple cycle of length
4,8,16,... and order below the [one-defect minimum](terminal_comparison.md)
N. For distinct connected s,t choose either attainable parity and
a longest simple s–t path P of that parity, with m edges. Suppose
along a sequence m→∞, the whole graph has only z=o(m) vertices of
degree below three, and along P we have

    the sum of degrees on every o(m) sites is o(m).               (UI)

In particular a fixed degree bound on P suffices. No order ratio
or degree bound off P is required. Then every Hausdorff limit A of

    { (m−length(Q))/m : simple s–t paths Q of the chosen parity }

has **positive Lebesgue measure**. This applies to the even path
problem after deleting the specified vertex in the cubic minimum
branch, conditionally on growing length. The possibly high-degree
defect branch still requires (UI) for this theorem.

This extends [ordinary positive measure](positive_terminal_measure.md)
in a different direction, using the [site comparison](site_deficit.md)
and [no linear packing](no_lines.md), with their computer-assisted
inputs. Neither a particular finite minimum nor an integer length
inside a limiting interval is settled by a measure assertion.

## If A were null

Take a subsequence with such a null limit. The number k of distinct
lengths of this parity is o(m), by the disjoint scaled integer grid
intervals in shrinking neighborhoods of A. Number the sites of P
from 0 to m. An ear is a chord or a path between two different
feet of a component W of G−P, with all interior vertices in W.
A foot is a P site with a neighbor in W. Its incidences to W may
be multiple. An ear has price equal to its length, span the
distance between its ends on P, and color the parity of span
minus price. An even ear has price at most span. Other prices
can exceed m. A connection is a W with its contact edges or
a single chord.

Each W has at most 2(k+1)=o(m) feet by the
[colored tree test](parity_length_count.md#sectors). Indeed
append one edge to each foot as a leaf of a tree in W. Give the
leaves colors by depth plus P index modulo two. Within one color
the tree paths all have even saving. The savings from the first
leaf to the others in index order increase strictly, by adding
the saving between successive leaves and twice the distance
from the middle leaf to the path between the other two.

After ignoring at most one connection, all negative-saving
ears go through a common cut in the sense that their closed
spans contain one fixed P site. They are odd. Two disjoint
such intervals from different connections would give a negative
even saving. If two disjoint intervals exist in the same connection,
all the other intervals from different connections must meet
both. Remove that one connection, at cost o(m) represented sites.
Otherwise use interval intersection. With no negative ears take
an arbitrary cut. Every ear on either open side now costs at
most its span, irrespective of parity.

Two restrictions will be needed at every fixed α>0.

1. The fraction of P sites with an **even** ear of span ≥αm
   and price ≤βm goes to zero as first m→∞ in limsup and then
   β↓0. Apply the [survival proof](surviving_ears.md#a-limit-consequence)
   to even ears only. The selected private ears together with P
   are bipartite, by alternating the P colors and extending on
   each ear. Hence every Q produced by that proof has the chosen
   parity, including when Q reverses sections or re-pairs missing
   ends. Ordinary longestness is unnecessary. A single W has
   o(m) feet and a positive atom at the opposite coordinate
   would already give a nonzero absolutely continuous part in A.
2. For any β>0, we can mark o(m) actual P sites. Then **no W**
   has three unmarked feet pairwise separated by ≥αm, with
   maximum price ≥βm on each pair. To prove this, partition into
   finitely many consecutive bins of diameter <min(α,β)m/4.
   Fix three bins and a choice of colors of the three witnessing
   ears. Any two triples in distinct components, differing in
   all three coordinates, would increase in some two coordinates.
   The corresponding two ears give an even reversal, whose two
   inserted prices together exceed the two omitted within-bin
   gaps. This contradicts maximality. For this choice of bins
   and colors take one representative triple if available and
   mark **all** feet of its component. A second component cannot
   give a witnessing triple avoiding the original three tips,
   and the representative itself has no unmarked feet. Each of
   boundedly many representative components costs o(m) sites.

The two-ear reversal compares ears in different components only.
Within a single W its three prices need not be simultaneously
realizable on disjoint paths.

## From arbitrarily many feet to at most twenty

We use (UI) both for the total O(m) incidence count at P and
to ignore all incidences at o(m) exceptional sites. For the
total bound, if the average degree on P were unbounded one
could take a vanishing fraction of highest-degree sites carrying
at least m incidences.

By a slow diagonal choose α↓0 and then β>0 small enough at each
stage that item 1 with price threshold 3βm costs o(m) sites.
Mark these sites, all the o(m) sites in the marking
of item 2 and the common cut. The other feet are called regular.
No W has six regular feet pairwise at distances ≥αm. On such a
six-set color pairs by whether their maximum price is ≥βm. There
is a monochromatic triangle, since one vertex has three edges
of the same color and either two of those neighbors agree in
that color or all three pairwise edges have the other color.
The large triangle is excluded by item 2. In the small triangle
take a tree in W with the three feet attached as pendant leaves.
Every tree passage is short and two leaves agree in depth plus
index parity, contrary to item 1's marking.

Thus the regular feet of a W lie in at most five intervals of
diameter 2αm, by a maximal separated set. Assign each foot to
one covering interval. Split each group further at the cut.
We have at most ten groups per W, each of span o(m) and on a
single open side. All within-group passages cost at most their
spans. Use the [nonexact group charge](parity_band.md#paying-for-nonexact-groups)
as follows. For each group of f≥2 feet write S for its span and
r for the largest saving between its extremes. Then

    2(f−2) ≤ r,          S ≤ 2r−1 + (3/2)(2+e_W+3z_W),

where e_W counts all contact edges of W and z_W counts deficient
vertices in W. The first bound follows by the tree walk with no
colors. For the second retain only W with the two extreme feet
and their incident edges, using the site comparison. All other
incidences, including those to marked sites, are charged to e_W.

For 0<r<εS with ε<1/4, sum the second inequality to get total
S=O(m) uniformly in ε, because W repeats at most ten times.
Hence total f=O(εm), using f≤5r/2. For r≥εS, fix the group
number among at most ten in each W. If their hulls covered
Ω(m) sites, a disjoint subfamily from distinct components
would have total span Ω(m) by greedy selection in decreasing
length. Use one maximizing passage per selected hull. Pair
the odd savings, dropping at most one, and take even savings
individually. These independent changes have maximum size o(m)
and total Ω(m), so their successive sums would put an interval
in A. Thus these hulls cover o(m) sites, and by (UI) their
total f is o(m). Let ε tend down to zero. All groups with r>0
together have o(m) feet counted with multiplicity.

Remove every W meeting a marked site, containing a deficient
vertex, or having a group with r>0. This costs o(m) covered sites.
Indeed the number of such W is o(m) by (UI), the defect count
and the charge just proved. Their marked and positive-r feet cost
o(m) altogether. Each remaining group in them has at most two
feet. Every surviving W is full and has at most twenty feet.
No full W has just one foot by the one-defect comparison.

## Close pairs and prices near powers

Here are two more consequences for these W. A fraction here
means the number of exceptional components divided by m. Each
component covers at most twenty sites.

* Apart from a fraction tending to zero as first m grows and
  then γ↓0, no pair in W at distance ≤γm has **any** passage
  of price different from that distance. Pairs straddling
  the cut touch its γm neighborhood and are negligible by (UI).
  For same-side pairs use the preceding charge, choosing one
  offending pair per W as the two-foot group. Explicitly if
  the assertion failed take γ→0 along a sequence of violations.
  The charge for spans o(m) then applies with one group per W.
* For any fixed λ>0, the fraction of W offering an even ear
  of price ≥λm and price within γm of a power tends to zero,
  in the same two limits. Take one such ear per W. In a fixed
  bin pair of diameters <λm/4 the tips cannot strictly increase
  together by the even reversal. There are only boundedly many
  powers of the indicated scale, since prices of even ears are
  ≤m. For one power the normalized spans lie in the γ-neighborhood
  of the normalized savings set translated by that power divided
  by m. Cover A by finitely many open intervals of arbitrarily
  small total length. For small γ and then large m these intervals
  translated by the scaled power cover the spans. In each span
  interval of width u the possible first tips have diameter ≤um
  by the reversed weak order. Thus the union of the possible
  first tips has vanishing fraction, and (UI) proves the assertion.

## Large components would have a forbidden passage

We claim only o(m) remaining W can have |W|>6e_W. Suppose instead
there are at least cm on a subsequence, for c>0. Extract a sequence
of such W with a fixed number of feet and convergent normalized
positions of all feet. Also make the maximum price between each
pair, divided by m and truncated at one, converge. We may impose
the following properties, writing *coordinate* for limiting
normalized position.

1. Pairs with the same coordinate have all prices exact.
2. Between different coordinates no even ear has price o(m).
3. No even ear of price Ω(m) has price within o(m) of a power.
4. No three feet at distinct coordinates have positive limiting
   maximum prices on every pair.

For precision, for item 1 exclude nonexact pairs at distance ≤γm
for a sufficiently small fixed γ. For items 2 and 3 use the tests
above at each threshold 1/j for span and price respectively, with
a sufficiently small fixed error per j. By (UI) the number of W
lost to item 1 of the first restrictions is small when its
exceptional site fraction is sufficiently small. Choose losses in
all these exclusions summing to <cm/2, for example <cm/16 for
the first and <cm·2^(−j−4) for each further test. For item 4
use the triple test with both thresholds 1/j, losing o(m)
components per fixed j. Impose the first j tests of each sequence
on sufficiently late examples, then use compactness to extract
limits. These properties prohibit the indicated price behavior
even on a further subsequence.

If only one coordinate occurs, the tree inequality gives at most
two feet. Exactness of all passages is impossible. A common
neighbor would give a square, and otherwise identifying the
feet forces a power price and a dyadic cycle with the exact
spine section. In any coordinate there are at most two feet.

With two coordinates, each double group has all its passages
exact of length ≥3. By the [exact chain argument](square_root_gap.md#exact-passages),
two double groups would give |W|≤6e_W. With one double group its
exact chain Y has at most 3e_W internal sites, and W therefore
extends outside it. Use an ordinary two-pole off Y leading to
the singleton, prefixing by the short access along Y. With two
singletons use the whole W as the ordinary two-pole. These
[parity prices](square_root_gap.md#removing-large-prices-without-charging-their-total-volume)
give an even ear with price within o(m) of zero or a power.
This contradicts item 2 or 3.

Suppose there are at least three coordinates. Group feet by
the relation that their maximum price is o(m), counting each
foot as related to itself. This is an equivalence. For any
three distinct feet, a maximum passage between two can be
reached from the third through W, stopping at first contact.
Both sections so obtained extend to passages with that third
foot. Hence the maximum satisfies the triangle inequality.
Equal coordinates are related. There are at most two groups
by item 4.

There cannot be three coordinates in one group. A tree through
such three leaves supplies a short even ear as before. Thus there
are exactly two groups, at least one with two different coordinates.
Moreover **no** ear across them has price o(m). Otherwise adjoin
to that short ear an access to a third distinct coordinate from
its group, through the same incident edge at the shared foot.
The union contains a tree with three pendant feet at distinct
coordinates and total length o(m), contradicting item 2.

Apply the [two-group core argument](terminal_difference_measure.md#a-long-passage-between-two-small-groups).
It uses only the short upper bound on all within-group prices,
as explained in [the passage-metric version](positive_terminal_measure.md#two-groups-in-the-passage-metric).
Intersecting cores or direct links would give a short cross ear,
just excluded. Thus there is an ordinary two-pole between them,
also when one group is a singleton. With disjoint multi-foot
cores choose just one connected component off the two cores
meeting both, with its two attachments and all incidences to
them. Its interior is full and connected. Choose the short disjoint
accesses to its two ends and then its price of the needed parity
within five of zero or a power. This supplies a cross ear of even
saving and price within o(m) of zero or a power, again impossible.
This proves the claim.

## Conclusion on actual blocks

Keep P, its chords and all surviving W of order ≤6e_W with all
their incidences. The resulting graph has order O(m) and only
o(m) sites of degree below three. In every full W each contact
edge belongs to a cycle using a nonempty P section, by choosing
any other foot and a passage to it. All these cycles are in one
block per W, as one can take passages to the extreme feet and
between them, or start with any two fixed contact edges at
different feet. A component of W outside that block could have
just one attachment and no remaining P incidence, impossible
by the order comparison. Thus W belongs entirely to that block.

Some nonbridge block contains Ω(m) consecutive sites on P. To
see this, full W with hull o(m) cover o(m) sites in the two-limit
sense by the close-pair assertion. Indeed at least one passage
must be nonexact in each full component by the same tree and
power tests as for one coordinate. Short chords cover o(m)
sites in the same sense, by greedy disjoint selection, since a
chord saves at least half its span and successive sums (pairing
odd savings) cannot fill a scaled interval. All but o(m) sites
of P need a connection, so some connection has hull Ω(m) and its
extreme ear with the spine witnesses the block assertion.

This block has only o(m) bivalents. A path meets a block in a
contiguous part. At an interior site of that part any connection
incidence is on a cycle through one of the incident P edges, so
belongs to the block. Sites off P retain all their degrees.
The two local tests in [no linear packing](no_lines.md) hold
through any fixed order eventually since m<N, as in the
[spread proof](parity_band.md#why-linear-total-order-now-suffices).
That theorem forbids this 2-connected block of order O(m) with
a path of length Ω(m), a contradiction.

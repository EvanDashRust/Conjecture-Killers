# A loss in aligned service even with direct edges

A dyadic is a power of two at least four. Use two disjoint physical
unit paths x_0,...,x_(n−1) and y_0,...,y_(n−1) in a dyadic-free
simple graph. Either path can be indexed in either direction. A
column i may have a private set of transits between x_i and y_i,
missing both rails internally. Supports of different columns are
disjoint. Hence for i<j and costs c,d supplied there,

    2(j−i) + c + d is not a dyadic.                              (1)

Only this arithmetic condition is needed for the first result.

## Counting lemma

Keep any served columns supplying menus of one of the following
types. Choose just one type at each served column. S is a power of
two strictly larger than all the powers p,q used here, with S≥8.

* U gives a unit cost.
* E gives a power p ≥ 4.
* B gives the two costs 2 and q+1 for some power q ≥ 4.

Write h for the number of unserved positions, including any discarded
columns. Then

    n ≤ 22h + 13S + 10.                                          (2)

With no B columns one can use n ≤ 14h + 8S + 6. There is no factor
for the number of different powers. Keeping the odd option at B is
important. Without it the [stationary ruler](spacing_mean.md#spacing-two-forces-diverging-mean-cost)
has no missing positions with finite but unbounded costs.

Write u for the number of U positions and e=n−u−h. The non-U set W
has size n−u. Unit positions cannot differ by 2^j−1 for any j≥1
by (1), including consecutive positions. Thus at most

    g = n−2u+1

members of W lack a unit neighbor immediately to their right, and
the same holds on the left. For instance all but possibly the first
unit have distinct predecessors in W.

At each of the e columns choose its even cost 2a_i. The following
2e images together are distinct integers in [0,n−1+S]:

    i+a_i,    i−a_i+S.

Like-sign collisions give (1) equal to twice the **larger even
cost**, and a mixed collision has the larger index on the plus side
since S > a_i+a_j. It gives (1) equal to 2S. The images cannot
coincide at their own index. Consequently

    2e ≤ n+S,      g ≤ 2h+S+1.                                  (3)

For type E, when i+1 is a unit, i+a_i cannot be a unit. Indeed the
distance a_i−1 is a positive power minus one. Likewise i−a_i is
not a unit if i−1 is one. Here and below positions outside the
window never count as units.

For type B we bound the number with i+1 a unit. Map each to

    j = i+q_i/2.

Position j is not a unit by the same positive displacement rule.
Nor is j−1 a unit, since using q_i+1 at i and a unit there gives
2(q_i/2−1)+q_i+2 = 2q_i. The map is injective. If i<k have the
same j, then k−i=(q_i−q_k)/2 ≥ 2. Use the unit at i+1 and the
price q_k+1 at k. Their total is

    2(k−i−1) + 1 + q_k+1 = q_i,

again forbidden. Thus at most g+S/4 such columns occur, charging
the consecutive nonunits at j−1,j or an overrun at the right end.
Reflection gives the same bound with i−1 a unit.

There are therefore at most 2g+S/4 plus images on unit sites
and at most 2g+S/4 unshifted minus images i−a_i on unit sites.
Shifting the latter list by S puts at most g+S/4 **additional** images
on units. Indeed if w=i−a_i lies inside the window, is not a unit
and w+S is a unit, then w+1 is not a unit by displacement S−1.
These w are distinct. Negative w cost at most S/4 additional
positions, since 2a_i ≤ S/2.

Count the union of images inside the window at nonunits, above the
window, and at units. The bounds just proved give

    2e ≤ n−u + S + 5g + 3S/4 ≤ n−u + 5g + 2S.

Substituting e=n−u−h and 2(n−u)=n+g−1 gives n ≤ 4h+9g+4S+1.
Use (3) for (2). With no B columns the two g+S/4 charges for
those columns vanish. Thus 2e ≤ n−u+3g+5S/4, giving
n ≤ 4h+5g+5S/2+1 ≤ 14h+8S+6.

## Ordinary columns in arbitrary degree

Let N be the [one-defect minimum](terminal_comparison.md), possibly
infinite. Suppose a column has a finite connected dyadic-free piece
of order below N, with x,y as ends, at least one incident edge at
each end, and every other site of degree at least three **in the
piece**. The piece meets the rails only at its ends. It supplies
one of the three types above with no cost bound imposed yet.

If xy is an edge, use U. Otherwise identify x,y, coalescing duplicate
edges. There is at most one common neighbor w by square exclusion.
If there is none, the comparison has at most one bivalent and
forces an E transit. A forced cycle has to use the merged site
and take an incidence from each side, since any other choice
would already give a cycle of that length in the piece.

With a common neighbor w the only degree loss away from the merger
is one at w. The case of both ends leaves is impossible. Deleting
the ends leaves w of degree at least one, all others of degree at
least three. If w is a leaf delete it too to get at most one
bivalent, a smaller forbidden graph. This pruning always leaves
a nonempty graph, since w had a remaining neighbor. Hence the
merged degree is at least two. If the sum of the two end degrees
is at least four or w had degree at least four, the comparison
again works. A forced cycle cannot use the coalesced edge, since
one could then lift using the same original end at both incidences.

It remains to consider an end x of degree two, y of degree one,
and w of degree three. Write v for the other neighbor of x and z
for the third neighbor of w. If v=z, deleting x,y,w gives the
same forbidden comparison with the single possible leaf v.
Otherwise delete x,y,w and join v to z by a two-edge path with
a fresh middle site. The comparison has just that one bivalent
and is smaller. Its forced dyadic opens to a simple v–z path
of length q−2 for some power q ≥ 4. Extend by xv and zwy to
give q+1, in addition to xwy of length two. This is B.

The **two-leaf** case, in particular an ordinary piece reached by
one external edge from each of two cubic rail sites, never needs B.

## Removing the price cutoff on optimal packings

For the [total-order optimizer](localized_perimeter_prices.md) with
threshold L, take any two such disjoint stretches on the packing,
even on the same rim. Suppose r of the n columns are served by
mutually private ordinary pieces or direct edges, with interiors
off all rims and the order hypothesis above. Then

    r ≤ (21/22)n + O(L+sqrt(n)).

Indeed choose T=max(8,L,ceil(sqrt(n))) and in every supplied menu
pick its largest indicated price. For k prices greater than T use
the largest even number of those columns. The two bins are the
rail stretches of total width 2(n−1), so by the physical exchange
for [localized prices](localized_perimeter_prices.md#preserving-every-exterior-gap-at-once)
at most 1+2(n−1)/T columns were expensive. Drop those. Take S to be
the least power strictly greater than T, so S≤2T. Apply (2).
The coefficient improves to 13/14 when B is absent.

For the [all-ratio optimizer](all_scale_perimeter_links.md), one
gets the following **aggregate** version. Use disjoint systems of
two rails on the retained rims, with ordinary pieces of order below N or direct edges,
disjoint column supports throughout and all interiors off all rims. Write J for the number of systems, n for their total
number of positions, m for the total rim order. All costs above
8L account for O(m/L) columns over all systems by the even-subset
price argument there. For integer L, use S the next power above 8L
and sum (2). The result is

    r ≤ (21/22)n + O(JL + m/L).

In particular, when n is a positive fraction of m, L grows and
JL=o(m), almost full aligned service is impossible, including
arbitrarily intermixed direct edges and ordinary pieces. If two
monotone lists of contacts have gaps, one can cut into runs wherever
either gap exceeds one, increasing J by at most the total number of
skipped sites. No assertion here makes the contact orders monotone,
or makes an arbitrary transit through a many-foot component an
ordinary column.

## A quadratic consequence and a stationary consequence

For an arbitrary finite aligned list of the three types with h ≤ n/88,
give each U column value 1, each E value p and each B value q+1.
Take n ≥ 416 and S the largest power at most n/52. Discard every
column of value at least S. Equation (2) shows that at least

    (n/2 − 10)/22

previously served columns were discarded. Since S>n/104, the sum
of the offered maxima is Ω(n²). With private interiors this also
costs Ω(n²) physical internal sites. In an arbitrary graph that
area requirement alone need not be a contradiction.

In a translation-stationary doubly infinite list satisfying (1)
with those types, allow random finite prices with **no integrability
assumption**. The probability of a hole is at least 1/22, or 1/14
without B. Indeed discard at S as above, take expected counts in
length n, divide by n, let n tend to infinity first, then send S to
infinity. In particular there is no full stationary list of ordinary
columns satisfying the indicated comparisons. This is the additional
input for treating two tracks sampled along the rails instead of by
physical volume. The [previous mean-cost test](spacing_mean.md)
allowed price two without its companion and required finite mean.

A separate reading checked the comparison cases, charge counts and
the constants. The accompanying arithmetic check uses
\`python3 mixed_aligned_check.py\`. No kernel verification is claimed.

The checker compares literal six-position enumeration with a recursive
forbidden-price generator (3,753 lists), then checks the injections
and inequalities on those and 35,063 eight-position lists over
empty, unit, 4, 8, (2,5), (2,9). Longer periodic samples exercise
the shift beyond the boundary. These are implementation checks, not
the justification for (2).

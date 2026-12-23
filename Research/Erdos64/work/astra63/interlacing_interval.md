# Interlacing large families force an interval

Here G is any finite simple graph. P is a longest simple path of
a chosen parity between its distinct terminals, with m edges, along
a sequence with m→∞. Number P from 0 to m. An ear is a chord or a
path between different P sites with interior off P. Use as color
its span minus its cost modulo two. An ear family below is
vertex-disjoint including at the ends. Different families need
not be disjoint.

Write A for a Hausdorff limit of the savings in this parity divided
by m. Along that subsequence suppose there are four disjoint
intervals A₁,B₁,A₂,B₂ in order on P, with Ω(m) ears from A₁ to A₂
and Ω(m) ears from B₁ to B₂. Then **A has nonempty interior**.
In fact it contains nontrivial intervals arbitrarily close to zero.
No assertion that an individual integer in such an interval occurs
is made. We first give two tools.

## Costly ears and the two parities

Suppose ears of a single color between two disjoint bins of diameter
at most λm/8 all have price ≥λm, with λ>0 fixed. No two in such
a family can be in strictly increasing order at both ends.
Otherwise the two-ear reversal has negative even saving.

Moreover **at most two** in the family come from any one exterior
component W. For large m these are not chords. Take three and
include their disjoint paths as subtrees of one tree in W with
their six tips appended as leaves, using just their designated
incidences. Such a tree exists by extending a forest in W.
Color leaves by depth plus P index modulo two. Two first tips
agree in this color, and hence their second tips also agree
since the original three ears had a common color. The tree
passages between the two first tips and between the two second
tips therefore both cost at most λm/8 by parity maximality.
Their sum is at least the sum of the two original ear prices,
by the unique link between the disjoint ear paths in the tree.
This is impossible. The two tree passages are alternatives and
need not be disjoint.

In particular any other ear with ends outside these two bins
can intersect at most two of these costly ears. Its interior,
if nonempty, belongs to a single exterior component.

## Two disjoint routes in any matching

Take two disjoint rail intervals on P with their four endpoints
as terminals. Add n private disjoint rungs (ears between rails)
of one color, n→∞, prices summing to o(m). Assume their first
tips are spaced at least r=ηm/n apart, for fixed η>0, and all
tips are at least r from the ends of their own rails. Take
r≥2. No spacing is required on the second rail. A routing is
a pair of disjoint paths in the union of just these rails and
rungs, pairing the four ends in **any** matching. Its saving is the original rail total minus the new
total. Every routing has even saving. Indeed the number of rungs
used is even by counting ends on either side, and summing path
parities using the P indices at their ends gives the assertion.

For each matching take the possible normalized savings. On
a subsequence take simultaneous compact limits, allowing empty
sets. All totals are bounded by the laid-out rail length plus
the sum of rung prices. **At least one limit has positive
Lebesgue measure.** Suppose the union is null. Choose a closed
interval [a,b] in (0,η/1000) of positive length missing from
the union and eventually absent in the finite routings. Fix
a routing of maximum saving at most am, over all matchings.
It has nonnegative saving since the original rails are allowed.
No further saving in (0,(b−a)m] is possible.

Repeat the [intact-tip count](surviving_ears.md#counting-physical-losses)
on the two rails. At most nr/500 rail edges in total are missing.
Both rails have their endpoints present. Each missing run starts
at a used rung, and a used rung consumes an intact neighborhood
on the first rail in the sense that its first tip is no longer
intact. Keep original rungs at intact first tips whose second
tips survive, and pair the other intact tips via consecutive
omitted second tips in each missing run. The same counts give
at least n/4 disjoint links of price <r/16 on the new routing,
each with a designated intact end. This end retains r/2 on
both sides, so has routing distance ≥r/2 from other tips on
its path and ≥r from all other intact ends on that path.

Partition each new path into a bounded number of successive
intervals of diameter at most (b−a)m/4. If a link joins different
paths, there cannot be a second of the same ordered interval
pair (designated end first). Otherwise remove both gaps between
their tips, one per path, inserting the two links. This pairs the
four resulting tails into two disjoint paths. The saving exceeds
r−r/8 and is ≤(b−a)m, impossible. On the same path any one link
has positive saving, hence span >(b−a)m. So Ω(n) links are on
the same path and same ordered pair of distinct intervals. As
in the one-path argument their tips are in reversed order and
their individual savings are pairwise separated by at least r/2.
Changing just that path gives Ω(n) points spaced by η/(2n)
in the normalized spectra. This contradicts nullity of the limit
by disjoint shrinking neighborhoods. This proves the assertion.

## A monotone list

We can always take one color in a large family. If there are
Ω(m) members increasing together in both coordinates x,y, the
conclusion follows already. For the prices p_i of consecutive
members, parity maximality gives

    p_i+p_{i+1} ≤ (x_{i+1}−x_i)+(y_{i+1}−y_i)

by the reversal, so the sum of prices is O(m). Keep Ω(m) of
bounded price. The scaled values (x_i+y_i)/m have a limit
support of positive measure after subselection, by their spacing
at least 2/m. Every positive difference from this support belongs
to A by the same two-ear reversal. This gives an interval at zero
by the Steinhaus theorem. The same argument works for increasing
pairs in the support of a limiting distribution when their prices
are o(m) and a positive mass of that law lies on a strictly
increasing chain. One uses different approximating rungs for
the two distinct points. The coordinate marginals of the limit
are atomless with bounded densities by distinct tips, so ties
can be ignored in a monotone chain.

## Removing high prices from the interlacing case

Suppose, to the contrary, some neighborhood of zero contains no
nontrivial interval in A. If a positive fraction of one family
has price ≥λm for some fixed λ>0 along a subsequence, fix that
color and take Ω(m) in bins of diameter at most λm/8. These
costly ears are in reversed order. In the other family take one
color and Ω(m) members in two bins of the same diameter bound.
If no two are reversed, the monotone argument applies. Otherwise
choose two reversed. They meet at most four of the first family,
by the tree argument. Use two remaining costly ears and these two
in the [four-ear trace](square_root_gap.md#reversals-and-four-ears)
1,6,7,4,5,2,3,8. The omitted gaps total at most λm/2 and the
inserted cost at least 2λm. This is a negative even saving,
impossible. Thus we may retain Ω(m) in each family, of one color
per family, with every individual price o(m) uniformly.

## Six small rectangles

Take limits of the interval endpoints after scaling by m, and
limiting probability laws of the two pairs of normalized
tips sampled from these families. Their coordinate marginals
have bounded densities. In each support there are three points
in strictly decreasing order, with both tips in the interiors
of their respective limiting intervals. Otherwise the interior
support is a union of at most two weakly increasing chains,
by assigning the maximum length of a strictly decreasing chain
ending at a point (first coordinates strictly increasing).
These sets can be taken measurable since existence of a strict
predecessor is relatively open. Some chain has positive mass.
Its x+y projection has bounded density since an interval of
width d permits x variation at most d, apart from ties in x
of zero mass. Positive differences from this projected support
are obtained by taking limits of strictly increasing pairs,
as in the monotone argument. This again gives an interval.

Choose a small open rectangle about each of the six points,
with all twelve projection intervals disjoint, and as short as
desired. For each use the corresponding pair of rail windows on
P, staying away from the window ends by a positive scaled amount
on a smaller rectangle of positive mass. We have Ω(m) rungs
for each rectangle. Thin to n→∞ as slowly as necessary for the
sum of all chosen prices to be o(m) and n=o(m). We can ensure
mutual vertex-disjointness across **all** rectangles, and first
tips separated by ηm/n per rectangle for fixed sufficiently
small η>0. Indeed each previous rung blocks at most its number
of vertices in any one originally disjoint family. Together
these exclude o(m) candidates per family. Spacing excludes at
most 2ηm+O(n) further candidates, so greedy choice works.

In each rectangle use the two-route conclusion. Fix the six
compact limits by further subselection and choose in each a
matching with positive-measure savings. On the two rail windows
in their original order, number the four ends 1,2,3,4. The
three matchings are

    S = 12,34       R = 13,24       C = 14,23 .

An S choice preserves the two rail connections. R gives a
reversal when used by itself. C by itself would detach a cycle.
The following choices of two rectangles always yield a **single**
simple path after gluing both routings to the unchanged P.

* If there are two S choices, use them.
* Otherwise ignore at most one S. If some C remains, take it
  together with either C or R from the other family. The windows
  then strictly interlace by family. With ends 1,...,8 in path
  order and the first rectangle of type C the traces are
  1,6,7,4,5,2,3,8 and 1,6,7,3,2,5,4,8 respectively. Reflect
  if C is second.
* Otherwise use two R choices from the same family. Their windows
  are nested. The trace is 1,7,6,4,5,3,2,8.

All routes used are disjoint away from the indicated gluing
sites. The total saving is even and is the sum of the two
local savings. Consequently A contains the sum of two compact
positive-measure sets. Such a sum contains an interval, by
positivity somewhere and continuity of the convolution of the
two indicator functions. The same elementary fact applied to a
set and its negative gives Steinhaus above. Since the sum is
nonnegative by parity maximality and bounded above by the total
length of the four chosen windows after scaling, the interval
can be forced inside any fixed neighborhood of zero. This proves
the theorem.

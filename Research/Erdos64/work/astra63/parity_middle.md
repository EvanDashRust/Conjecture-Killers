# The middle region between two extreme odd substitutions

Continue with [the growth lemma](length_growth.md) and its
[one-color version](parity_growth.md). G is finite simple
dyadic-free of order at most the one-defect minimum N.
P is a longest s,t path **of an attainable prescribed parity**,
with m edges and K actual path lengths of that parity. Number
the sites from 0 through m. A chord or an ear through a component W
of G off P has color the parity of its saving (span minus price,
possibly negative). All ears through W have distinct tips on P
and nonempty interior in W. A full W has no low site inside it.
Throughout, use \(L=1+\lceil\log_2(m+1)\rceil\) and
\(\Phi_e(q)=L^{C/e^2}q^{1+e}\) with a sufficiently large
absolute constant C, for fixed \(0<e\le1\).

Suppose there are odd ears. Let l be the least right endpoint of
an odd ear and r the greatest left endpoint, including chords.
Choose fixed odd anchors \([a,l],[r,b]\) with those tips, and
exclude their at most two components in this argument. Assume for this case that
\(l\le r\). Use the three intervals
\[
         I=[0,l),\qquad J=[l,r],\qquad T=(r,m].
\]
Every ear with both ends in I is even, and likewise in T.
If a W has one odd I,T ear then **every** pair of its I,T sites
has an odd ear. Indeed approach the interior of that ear from a
different I site through W, stopping at first hit. The continuation
to the old I site has even color. Thus the other continuation
has odd color, by cancellation of the common prefix modulo two.
Do the same for T. In this proof different choices at a single
W are alternatives.

## Matching estimate

Consider components W meeting all three intervals with an odd I,T
ear. Fix two of the three intervals. Take pairs of feet in these
two intervals with all paired sites different and the W distinct.
Then the number of pairs is \(O_e(\Phi_e(O(K)))\).
Third sites in the remaining interval may be arbitrarily repeated.
We prove this below. It is essential that the two intervals are
fixed and separated.

List a strictly nested subfamily as
\[
          x_1<\cdots<x_n<y_n<\cdots<y_1
\]
with the W distinct. Use one chosen ear at each pair,
all of the same color. The sites \(x_j\) and \(y_j\) are the two
rails, with order towards the middle as the rank j increases.
An inward traversal may move from left to right or right to left
on an ear, then advance on the arriving rail to a higher rank.
An outward traversal does the reverse. These are ordinary simple
paths because each rail moves in one order, the rail ranges are
disjoint, and no component is used twice.

The following count works when every other part of the route
is fixed and the traversal advances on one rail. In each consecutive
triple of available ranks choose two at which to cross and return,
or use neither. If \(p_i,p_j\) are their prices, the change for
\(i<j\), starting on the x rail, is
\[
           p_i+p_j+(y_i-y_j)-(x_j-x_i).
\]
For the other starting rail reverse the last two signs.
The formula is unchanged by reversing direction. In each triple
at least one choice has nonzero change. Otherwise adding the
answers for the two consecutive pairs and subtracting the answer
for the extreme pair gives twice the positive middle price
equal to zero. Each switch preserves parity. The switches in
separate triples are independent since they start and finish on
the same rail and use disjoint ranges on both rails. Their changes
therefore give at least one plus the number of triples in distinct
lengths by the integer sumset inequality. Thus \(n=O(K)\) if all
but a bounded number of ranks of such a traversal are available
in a physical path of the prescribed parity. The path containing
the traversal need not itself have maximum length.

### I,T

Take the rungs odd as above. For the first record choose a
third site z in J and fix a passage from z to \(y_1\) in its
component. Start on P from the left, weave inwards on ranks
2 through n and reach z on P from the arriving rail, then
use the fixed passage and finish on the suffix. In detail we
may advance on the left until \(x_n\), then continue to z, or
use the odd rung there and go back from \(y_n\) to z.
Only one of these two options is needed to have the right
parity. All ranks 2 through \(n-1\) are available for the
triple count. Neither the final segment to z nor the suffix
interferes with the two rail ranges.

### I,J and, by reflection, J,T

Choose an odd passage on each pair where possible. Split the
family by whether this is possible. With odd rungs the last
record supplies a fixed exit from \(y_n\) to a third site
in T. Reach \(y_n\) on P from \(x_n\), or on the opposite
rail after using the odd rung at \(n-1\). These alternatives
are of opposite relative parities. In either case the optional
pairs can use all ranks before \(n-1\). Use the fixed exit
and the suffix.

Otherwise every passage at a selected pair is even. Both
\(x_i\) and \(y_i\) have odd passages to the same chosen
site of T in their component. Indeed take an odd passage
from \(x_i\) to that site and approach from \(y_i\) to
first hit. The even color to \(x_i\) gives the odd one
to T.

Drop at most two ranks using a or l. Restrict to the larger
of the two sets with \(x_i<a\) or \(x_i>a\) and renumber.
If \(a<x_1\), take the prefix to a, the odd anchor to l, and
P backwards to \(x_n\). Weave outwards to \(x_1\), using
optional pairs among the ranks from n down to 2. Exit via
the first record to T and finish on P. If \(a>x_n\), weave
inwards to \(x_n\) from the prefix, through optional pairs
in ranks before n. Continue from \(x_n\) to \(y_n\) using
the anchor instead of its P interval. Exit through the last
record to T and finish on P. The anchor and the exit are
both odd. The anchor interior misses all rungs. The P
segments by the anchor lie outside the used rail ranges,
since \(x_n<l<y_n\) and a is on the stipulated side.

### Applying growth

Thus every strictly nested list in each selected family has
size \(O(K)\). Apply the distinct-tip version of the growth
lemma with this width and the menu of even answers retaining
the middle. This gives the asserted matching estimate.

Also, any I,T passage through one of these W has price at
most \(2m\). Approach it from a J label to first hit. The two
continuations give I,J and J,T passages. Each costs at most m,
by using it alone for even color or adding the opposite anchor
for odd color. A shared anchor endpoint is allowed and anchor
components have been excluded. The sum of these two prices
bounds the original one.

Take a maximal matching in each type, with W also required
distinct within a matching. Retire the matched components
and put the matched tips into a common set C. For every
other component in this class, all sites outside C are in
one group. Indeed a surviving cross pair outside C could
have been appended to the corresponding matching. In the
application each W has an odd **power** price between I and
T. For those with no free label in I or T, both tips of this
passage are in C. One per W costs \(O(L|C|)\) by the
equal-power projection and [price bound](large_odd_ear.md).

## A local observation for same-side pairs

Consider site-disjoint pairs on I from distinct W, each with
an exit towards J in its own component. In a strictly nested
list one can weave inwards from \(x_1\) to \(x_n\), exit via
the last W from \(x_n\) to J, and take the suffix, including
the right anchor if needed for parity. The exit can end at r,
since the anchor may start at that very site. Thus these lists
also have size \(O(K)\). The same assertion holds on T by
reflection. This alone does not sum over subintervals of I,
since the physical exit may lie outside the subinterval.

More generally, with no available anchor but an even-saving
exit to a later region, the same traversal works. If just
the exit via \(y_n\) is known to be even, continue on P from
\(x_n\) to \(y_n\) before exiting. The argument only needs
the rungs of ranks below n to have a common color.

# The high-modulus windows require many private three-contact interiors

30 December 2026 UTC. This treats the alternative left by
[subpower windows](subpower_windows.md). Here large means
larger than every fixed constant along the sequence, with no
prescribed lower rate. Only the **last** restoration in a spare
arm can cause the obstruction described below.

## 1. Result

Take the same sequence, deletion and subpower d, and suppose the
proposed far returns do not exist. For any sufficiently small
fixed \(\lambda>0\) there must be \(\Omega_\lambda(m)\) private
three-contact interiors U in that opening with all the following
properties.

* U is connected, misses the marker ends and meets the rest of
  the logical graph only at three actual outside sites \(x,y,z\),
  through at most four incidences. There are one or two at x,
  one each at y,z. The sites x are distinct, on the bare through
  cores of the successful windows. They need not all be on the
  same choice of traversals. Both y and z are among the sparse
  labels H.
* These U are mutually disjoint and nonadjacent. Their original
  incidences and internal slots are intact. Identifying y and z
  on each retained restoration separately is dyadic-free with
  no duplicate.
* Some proper physical passage through U from x to one prescribed
  label has price at least \(m^{1-\lambda}\). In fact we may
  require the corresponding final price plus a nonnegative
  bare prefix of length at most \(4J^2\) to be an actual power.
  The prefix is in the bare through network and avoids all labels.

There is no bound on the number of times one pair of labels may
occur. These are the three-contact structures charged in
[the compression lemma](three_contact_bill.md). No passage
through the common labels of two such ears has been assumed
independent of further uses of those same labels.

## 2. Near-total power service when the gcd grows

We first give the local verification. In a clean through piece
of maximum t with all lengths congruent modulo \(g>2\), use
[large-gcd service](large_gcd_service.md) on a maximizing path.
We may choose the maximizing alternatives so the negative images
of two stations using one unused parallel alternative are always
distinct, at cost
\[
                            O(t\log(2g)/g)                     \tag{1}
\]
unserved internal sites, including the original losses.

At exact parallel decisions use
[the choice of one full sign](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign).
The alternative supplies a power from each end, missing the far
pole in each test. A shared negative image would prescribe the
ordered difference of the two prices to be the positive common
length. This determines the two powers uniquely, and both
alternatives cannot have the same two powers available this way:
equal powers from one pole via the two alternatives would give
a dyadic. These powers are at least two since the unused-side
offers go through its interior. The choice can be made before
descending through the selected branch, since that branch's
own through lengths are exact.

At variable parallel decisions keep the maximizing choice. A
conflict with equal negative images would imply that the selected
length l is the difference of two powers. Also \(l\ge g+1\),
since it is the maximum price of a variable piece. For each fixed
l there are at most \(t/l\) relevant decisions. Indeed their
intervals on the maximizing passage are laminar in edges, and
nested parallel decisions have strictly nested ends. Each
alternative has just one incidence at each of its poles by
[the clean pole bound](large_gcd_service.md#through-expansions-and-their-pole-incidences).
In a dyadic range \(D\le l<2D\), a difference of two powers
requires the larger power in \((D,4D)\) and the smaller a
positive power below it. There are only \(O(\log(2D))\) such
lengths. Summing the counts over dyadic ranges from \(g/2\)
up gives (1). Ignore both members of every such collision pair.
Unused alternatives at all other decisions need no deletion.


Now consider a window of J sites with its first and last
\(d+2\) positions possibly marked, and every proper rail return
of span below d. Assume the window rail is maximizing and its
through lengths agree modulo g. As in the
[damaged-window proof](direct_window_powers.md#2-two-damaged-ends),
consider the terminal block chain. Cut at marked joints and at
the ends of blocks with interior marks. The other runs are clean,
so (1) applies on each, charging also the cut positions.
Marked blocks of rail length below d cost \(O((1+d)^2)\)
positions even by number of marks.

A longer block with interior marks has top rigid decision and
each selected link has rail length below d by the bypass argument
there. In the ordered bands the number of selected skeleton links
in a block of maximum t is \(O(1+t/g)\). For completeness, each
internal link has maximum at least \(g/2\), independently of marks,
by the band identity on the through graph. A terminal passage
crosses each two-link seam once. If two successive bands are
each visited at only one site, replace the intervening seam
by joining inside both connected bands to the opposite seam.
The resulting passage is simple and spends at least g across
the two internal joins, so the old seam cost at least g by
maximality. Charging visited internal links and these seams
proves the count as in
[the selected link bound](large_gcd_service.md#how-many-links-can-one-rigid-passage-use).
Ignore the skeleton junctions and every dirty link with an
interior mark, charging \(O(1+t/g)\) sites plus d per such
mark. All remaining selected expansions are clean, so apply
(1) in each. These choices preserve the original rail length
and have disjoint open supports. Thus the number of uncovered
positions per window is at most
\[
                    O\big((1+d)^2 + J\log(2g)/g\big).          \tag{2}
\]
Each served site uses a power from its own restoration or a
bare prefix in an unused alternative followed by one complete
restoration. The prefix costs at most \(4J^2\) by
[the through bound](residue_prefix.md#a-through-network).
The selected arms are private off the labels except for the
stated pairs with distinct negative images.

## 3. Which stations can defeat the summed cap?

In the sequence of §1, take all exact middles and all variable
windows without an offer as in
[subpower windows §2](subpower_windows.md#2-positive-density-of-windows-with-offers).
The direct final-slot argument covers those middles up to the
stated losses, using only D,T restorations. By the bounded-gcd
exclusion there we may discard \(o(m/J)\) more windows and take
the remaining variable windows to have true gcd tending uniformly
to infinity, by a slow diagonal choice. Use (2) on these. On
the resulting single real terminal route there are
\(n=m+O(T+1)\sim m\) physical sites on the new X, with only
\(o(n)\) unserved. T now denotes the nonbare slot threshold of
the narrow opening.

For a station whose final restoration has logical interior U,
choose the actual outlet used by its power. Regard as its menu
the bare prefix followed by **all** physical choices through U
to that fixed outlet avoiding the other, and denote by P the
maximum on the final restoration alone at this choice of outlet.
These are exactly the menus of [three-contact pricing](three_contact_bill.md#1-physical-prices).
If the final restoration is just one slot, likewise use that
slot and its maximum P. Ignore the bounded number of stations
ending on exceptional single slots of maximum at least T.

Call a station large if its final restoration has logical
interior U and the **price actually used** in that restoration
is at least \(m^{1-\lambda}\). Suppose along a subsequence only
\(o(n)\) stations are large and discard those. A retained P can
still be much larger than the indicated power. In particular
we shall not use a bound on an entire menu merely because its
one powered price is small.


Choose \(\alpha=\lambda/128\), with \(\lambda\) small enough that
\(T,w,|H|+1\le n^{1-64\alpha}\). Every retained station power c is
then at most \(n^{1-64\alpha}\) for all sufficiently large n.
Powers up to \(J^4\) require no supplementary prices and pay at
most \(|H|J^4\) in cap sum. For the others \(P\ge c-4J^2\ge c/2\)
and all the three-contact price assertions hold. P is at most
\(O(b^2)\), for example by the [physical path bound](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness)
in B. Thus the actual maxima and all used powers each require
only \(O(\log n)\) dyadic classes.

As before take sections of \(N'\sim n^{1-\alpha}\) physical sites,
omitting a negligible remainder and trimming to logical endpoints.
Treat the two colors of the station conflicts separately. On any
simple route in one section plus these stations, every used
three-contact restoration is used between its assigned base and
label. Its open interior is private and does not meet the rail.
The path after compression of the used U is indeed simple.
In particular [the path bound](three_contact_bill.md#3-the-path-bound)
charges \(O(1+w/D)\) uses from any class \(D\le P<2D\) above
the fixed lower threshold, even if the selected price is much
smaller than P. This applies also to paths with station
prefixes, outside their final restorations. The other type of
nontrivial station uses an ordinary nonbare slot of maximum
below T, with the usual \(O(T)\) summed bill. No simplicity
property is needed for the **union** of multiple path tests.

### Eliminating high powers ending on the section

In each section use the stations with \(c>J^4\) ending on
that section. Use first **only the power options**, together
with the existing section rail. The end-to-end menu has all
its prices \(O(N')\). Indeed the total paid by the ordinary
station slots, including their prefixes, is \(O(T)\). For
the three-contact stations, sorted by used power c, the total
paid on any one path is
\[
              O\left(\sum_{c>J^4} c(1+w/c)\right)
                           = O(n^{1-64\alpha}+w\log n).
\]
This follows from the path bound with threshold \(c/2\),
without summing over the potentially much larger P.
Each nonempty section with r such stations has ordinary
cardinality minus one at least \(\Omega(r/\log n)\), by
[short changes](short_path_changes.md#1-bounded-changes-at-distinct-positions)
on the most numerous common power and orientation. Every
single change is nonzero, since an equal span would close
a dyadic.

We may not assume gcd one on these restricted menus. Each
nonempty section separately has two actual options differing
by one using just one station at its full menu, since
\(P\ge c/2\to\infty\) and the prefix stays fixed. Those two
options may cost far more than \(N'\), but have diameter one.
Pair sections in decreasing order of their station counts,
using the power-only menu at the first of each pair and
this unit option at the second. A last singleton costs
\(O(N')\) stations. Each pair costs diameter \(O(N')\)
and has difference gcd one. These section choices are
legitimate simultaneously on the terminal route. All their
actual labels are in their own sections, and all their open
supports are private. Uneven interpolation now bounds the
summed excess cardinalities by \(O(N'+w+1)\) as in
[the sparse calculation](direct_window_powers.md#5-pricing-a-sparse-list).
Thus only \(O((N'+w+1)\log n)=o(n)\) stations are lost
globally in this step.

### Label caps for the other high powers

All remaining labels at powers \(c>J^4\) are exterior to
their respective sections. Group by the **actual maximum P**
at the specified real label, not by the station power.
The dyadic classes \(D\le P<2D\) below \(n^{2\alpha}\)
cost at most \(O(|H|n^{2\alpha})\) in caps on the used
powers per section. At larger D set \(D'=\min(D,n^{1-64\alpha})\)
and divide the section into bins of
\(\lfloor\gamma D'/16\rfloor\) sites for a sufficiently
small absolute margin \(\gamma\).

As in [the label projection](rigid_width_exit.md#4-the-weighted-cap-on-all-other-incidences),
there are \(O(1+N'/D'+|H|)\) occupied bin-label pairs at this
scale. Indeed each representative arm's full menu including
the fixed prefix has diameter, excess cardinality and margin
at least a constant times D, and has a unit change. A simple
projected circuit uses all choices independently. The bin
turns are short enough to keep positive relative margin, so
uneven interpolation bounds its length by an absolute constant.
This argument uses the actual untruncated D, which can be
larger than the section itself.


Remove all singleton bin-label pairs at this cost and take a
maximal matching of the remaining pairs. Insert two arms per
matched bin through its matched label into one simple path on
the section. The centers and supports are private, and the
matched labels are distinct and exterior. By the two kinds of
path bound there are \(O(1+(T+w)/D)\) matched pairs. Charge
all the starts in matched bins at cost \(O(D'+T+w)\).
The remaining labels must be matched labels, hence the
sum of their caps on the actual **powers** also costs
\(O(D'+T+w)\), since \(c\le P+4J^2\) and
\(c\le n^{1-64\alpha}\). This is the reason for using
\(D'\), not D, to measure the bin length.

Summing over \(O(\log n)\) classes and both colors gives
\(o(n)\) lost stations over the rail, with cap sum at most
\(n^{1-60\alpha}\) per section, increasing this bound to
include the \(J^4\) allowance if necessary. In each section
use only the powers, satisfying
[single-power service](single_power_cap.md#1-conclusion)
at exponent \(\alpha\) with on-section price cutoff \(J^4\).
The negative-image condition of §2 is unaffected by the
partition and deletions. A fixed fraction must be unserved,
contradicting the coverage up to \(o(n)\) sites.

This proves that a positive fraction of stations were large
in the original sense. Keep just one per possible conflict pair.
The final U, x, y, z of each have precisely the properties of
§1 by [the three-contact verification](three_contact_bill.md#4-particular-use-with-hanging-arms).
In particular there is a true high passage from x to a specified
one of y,z in U even if other prices to the merged apex would
have used the other outlet. This proves the result.

Consequently if the indicated large U are already excluded,
the far-return alternative holds even at some polynomial
threshold \(d=m^\epsilon\) for sufficiently small fixed
\(\epsilon>0\), with the fixed count exponent \(\delta\)
and its regime of deletion. Otherwise one could take a
diagonal sequence of failures with \(\epsilon\to0\).
No unconditional exclusion of those U has been assumed here.

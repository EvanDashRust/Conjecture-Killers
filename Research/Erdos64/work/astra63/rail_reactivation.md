# Many separate switch stations on a long return

30 December 2026 UTC. Written amplification of [long activation](long_activation.md).
It retains a number of contacts proportional to a growing prefix
length **on each** of linearly many old returns. A repeated receiver
at the start of its own old return can be eliminated. The proof
does not treat a repeated site on the original source as a free
exterior vertex.

## Setting and alternatives

Let finite simple dyadic-free graphs have orders at most the
one-defect minimum N. Let A be the union of a maximum-order
packing of at most h paths, or a path longest between its ends
among paths of its parity. Write \(m=|A|\to\infty\). Let X be a set
of \(o(m)\) sites including all those of degree below three.
Suppose we have \(q\ge\delta m\) vertex-disjoint A-returns in
\(G-X\), where \(\delta>0\) is fixed. A return has two different A
ends and no internal A site. Name their ends \(x_i,y_i\) and take
as rail \(B_i\) the first \(r_i\) internal sites from \(x_i\), with
\[
                   R\le r_i\le C R,\qquad R\to\infty.
\]
The rails need not cover the rest of the returns. All their **full**
lengths can differ by arbitrarily large factors. Put \(B=\bigcup B_i\).
At an adjustable record the same two endpoints admit lengths differing
by one or two. Two choices on one record may overlap. Different
records have private supports, except at expressly shared labels.

Pass to a subsequence. At least one of the following holds.

1. There are \(\Omega(m)\) adjustable returns to A with distinct
   tips, also having a price \(\Omega(R)\) on each. All supports
   are disjoint and avoid A internally. New endpoints can be
   different from the old ones. No avoidance of X is asserted.
2. In \(G-(A\cup X)\) there are \(\Omega(mR)\) disjoint cycles of
   length less than \(T=2^{48}\), each touching B at least twice.
   For each different rail touched consider its **first** contact
   on that rail. No two such contacts from different rails give
   complementary cycle arcs differing by one or two.
3. On each of \(\Omega(m)\) rails there are \(\Omega(R)\) adjustable
   chords with disjoint closed rail spans. Each chord support meets
   \(A\cup B\) only in its two rail tips. The portion of the original
   return **after** that rail hits the interiors of all but perhaps
   the last of those chords. Its last hits occur in **reverse** order
   of the chord spans, reading the original return from \(x_i\)
   to \(y_i\). The chord supports are disjoint even across rails.
4. There is \(Y\subset A\) of size \(o(m)\) and there are
   \(\Omega(m)\) rails with both old endpoints outside Y, each
   having at least \(\Omega(R)\) stations at distinct sites at
   distance \(\Omega(R)\) along the rail from \(x_i\). Each station
   has an adjustable arm to an actual label in Y, avoiding
   \(A\cup B\) elsewhere. All these arms are private off Y.
   Every used label can be required to have \(\omega(R)\) arrivals
   from \(\omega(1)\) different rails simultaneously.

In particular alternative 3 vanishes when the rails use all
interiors, possible when the old lengths are comparable. With
those full rails one may require in alternative 2 that no two
**distinct extreme contacts**, first or last on their rails, give
such an arc change. This now includes the first and last of
one rail. In particular on every such cycle at most half its
sites are extreme contacts. If there
is a positive fraction of single-contact or zero-contact targets
in the flow below, alternative 2 is unnecessary. The statements
are asymptotic and their constants can depend on \(\delta,C\).
The growing embedded source hypothesis of
[long private returns](long_private_returns.md) supplies the
initial family in its setting.

## 1. An internal switch before an uncontrolled suffix

We use a routing observation. On \(\Omega(m)\) different old
returns let disjoint connected regions \(D_i\) contain
\(x_i\cup B_i\) (here and below a site in a union means its
singleton). They meet A only at \(x_i\), and \(D_i-x_i\) is connected.
Let \(v_i\) be the **last** site of \(D_i\) on the old return
from \(x_i\) to \(y_i\). Suppose the \(x_i,v_i\) passage in \(D_i\)
has a one- or two-step change and an option of length \(\Omega(R)\).
Then alternative 1 follows.

Continue from \(v_i\) toward \(y_i\), stopping at the first other
selected region or at \(y_i\). These continuations have disjoint
interiors by the original return disjointness. They miss all
selected regions internally, and cannot arrive at the A site of
another region. A positive fraction going to \(y_i\) suffices
immediately. Otherwise color the indices independently red and
blue, retaining a positive fraction from red regions to blue regions.
Inside each blue receiver use a spanning tree of \(D_j-x_j\)
with \(x_j\) appended by **just one** edge at the root. Apply
[the protected tree sweep](source_activation.md#2-turning-arrivals-in-an-actual-tree)
with threshold 16. At most one unfinished arrival reaches \(x_j\),
so this root is never a repeated receiver. The number of output
records is linear in m. A turn between two arrivals gives a return
between two red A ends, and an arrival at the root gives a return
to \(x_j\). All other records are arms ending **off A**, at newly
chosen hubs each used at least 16 times. Each retains the original
red switch and the long price. For a pair one may fix the other
arrival while making the change.

By [the private-arm count](private_arms.md#a-parity-detail-in-the-arm-estimate)
such arms number at most four times the number of hubs plus \(o(m)\).
Consequently there are \(o(m)\) of them. This proves the observation.
There is no need to keep the old suffix disjoint from unused parts
of other regions by a bound on its length.

Here are useful instances. All indicated arm or chord bases used
as starts lie at depth at least \(\epsilon R\), for a fixed
\(\epsilon>0\). Always include the edge from \(x_i\) to the rail.
The old return hits the rail for the last time at its last site.

* **Two self-arms.** Take two adjustable arms from different
  stations to \(x_i\), otherwise private and off A and B. Add them
  to the rail to form \(D_i\). If \(v_i\) is the end of the rail,
  use one arm from \(x_i\) and proceed along the rail. If \(v_i\)
  belongs to the interior of one arm support, take the **other**
  arm from \(x_i\), join its station to the first station along
  the rail and continue in the first support to \(v_i\) avoiding
  \(x_i\). The long option goes directly along the rail to that
  first station, or to the end of the rail in the earlier case.
  We keep only the paths giving the stated options on an arm.
  Deleting either endpoint from this union leaves the remainder
  connected because all paths share the other endpoint.
* **Two arms to one off-rail hub.** Suppose instead the common
  terminal is \(z\notin A\cup B\). For a last hit inside one
  arm take the prefix from \(x_i\) to the other station, extend
  on that adjustable arm to z and continue to the hit within
  the first arm off B. The same construction works when the hit
  is z. For the rail end replace the gap between stations by
  the two arms through z. These routes retain a long prefix.
* **Two chords on the same rail.** Let their tip intervals be
  \([a,b]\), \([c,d]\) in increasing coordinates on the rail.
  All tips are distinct, except that a shared receiver tip is
  permitted if the intervals extend from it in the same direction.
  A last hit at the rail end permits insertion of either chord,
  with the original rail supplying the long option. For a last
  hit inside the first chord, the second supplies a change provided
  \(c<b\). Take the prefix to c, the second chord to d, then the
  rail from d to b in whichever direction applies and a path inside
  the first support from b to the hit. For a last hit inside the
  second chord the condition is \(a<d\). In either case one has
  a long option by going directly from \(x_i\) to a deep station
  of the hit chord and then into that chord. An interior site of a
  union of the two option paths is reachable from either end without
  passing the other end. These same checks apply when \(b=d\) or
  \(a=c\). All original chord supports meet B only at the two tips.

Consequently any two strictly overlapping chord spans qualify.
If a list of disjoint spans in increasing order has no qualifying
pair, the last suffix encounters must be strictly decreasing,
assigning a missing encounter time zero. Indeed an earlier span
can supply the change for any later span hit last. Two misses also
qualify by insertion before the rail end. This proves the reversal
condition, including its qualification on the possible last miss.

There is a further restriction when the two options for a chord are
a common lead, either arc of one cycle from a to b, and a common
exit. If the last hit lies on a lead or exit (including a or b),
approach the hit through the switch from the opposite rail tip.
This alone gives the required adjustable passage. If the hit is
inside an arc, the two arcs to it from either a or b must each
fail the one- or two-step test, since either pair extends by the
corresponding fixed lead from the rail. The long option in these
tests can use the deep station and any path into the chord from
there. Thus, after removing \(o(m)\) more rails or obtaining
alternative 1, every encountered switch in this form must have a
last hit strictly inside the cycle, away from both sets of positions
at arc imbalance one or two. A triangle switch cannot survive,
and at a pentagon switch the hit must be the midpoint of the
short arc. The cycle here is the actual switch cycle, which need
not be the bounded cycle used in the flow.

## 2. From many internal sites to records

Use an inclusion-maximal packing of cycles shorter than T in
\(G-(A\cup X)\) and let W be its union. Apply the source-to-cycle
flow of [long activation §2](long_activation.md#2-many-hits-on-cycles-of-bounded-size)
with sources the individual sites of B. It gives at least
\(\gamma mR\) disjoint accesses to different cycles for an absolute
multiple \(\gamma>0\) of \(\delta\), allowing trivial accesses.
Indeed a cut of value f pays with at most Tf actual sites. After
their deletion any component meeting a remaining source misses W,
by trimming a supposed surviving connection to the segment from
its last source to first target. That region has girth at least T
and all its exterior neighbors lie in the cut or \(A\cup X\).
The [large-girth bound](explicit_girth.md) gives
\[
        qR\le (C_*+1)(m+|X|+Tf),\qquad C_*=2^{2^{39}} .
\]
Each target and its access are disjoint from other chosen targets
and accesses. If a reached target meets B use a trivial access
at one of its contacts.

If a positive fraction of the count is made up of multiple-contact
cycles, examine the first rail contacts described in alternative 2.
Should linearly many on scale \(mR\) have the indicated pair
from two different rails, discard cycles meeting any of the first
\(\epsilon R\) sites of any rail, with \(\epsilon>0\) sufficiently
small. This loses at most \(q\lceil\epsilon R\rceil\). Each remaining
cycle meets fewer than T rails. Each rail is on at most \(CR\)
cycles. Greedy thinning for pairwise disjoint **sets of rail indices**
therefore leaves \(\Omega(m)\) cycles. Take the prefixes from the
two A ends to their respective first contacts and use either arc
between these contacts. The prefixes miss the cycle before their
ends, and all these transits are private even if an arc uses
additional rail sites. This is alternative 1. Otherwise alternative
2 holds.

For full rails discard targets touching either end collar of
\(\epsilon R\) sites. One can approach an extreme contact from
the corresponding A end without meeting the cycle earlier. This
works for any two different rails, or from opposite ends of the
same rail to its distinct extreme contacts. Thus the same selection
proves the strengthened exclusion. At odd cycle length n the step
\((n-1)/2\) and at even length the step \(n/2-1\) would give the
required change. The extreme set and its translate by this step
are disjoint, proving the half bound.

It remains to consider a linear count on scale \(mR\) of cycles
having at most one contact each. Apply
[source activation](source_activation.md#finite-statement), now
with B as the source and \(A\cup X\) as the label set. There are
no holes. With its threshold fixed at 16 this gives
\(\Omega(mR)\) adjustable records. Each has a distinguished starting
station in B and possibly a second such ordinary tip. The ordinary
tips are all distinct and are not repeated receivers. The open
supports miss \(A\cup B\cup X\), and disjointness can fail only
at a common receiver. Delete all records whose starting station
has depth below \(\epsilon R\) on its own rail, decreasing
\(\epsilon>0\) as necessary. Only \(O(q\epsilon R)\) records are
lost. The total number of remaining records per starting rail is
at most \(CR\). We require no lower bound on their prices here.
Retain the union of two actual variable options for each record.

## 3. Separating destinations

Consider successive subsequences as needed. In the following
reductions a category of size \(o(mR)\) can be discarded. A
positive fraction means \(\Omega(mR)\). For several categories
we use the same elementary selection. Picking one record per
starting rail in a positive fraction gives \(\Omega(m)\) starts.
If the destinations are all outside A and B, and among at most
\(\tau m\) labels with \(\tau\) sufficiently small relative to the
retained fraction, this is impossible. Indeed prepend the rail
prefixes from \(x_i\) to the selected records. The resulting
private arms have the step and also prices at least \(\epsilon R\);
the private-arm count is at most \(4\tau m+o(m)\). This handles
in particular destinations in \(X-A\).

**Receivers on a different rail.** Color rails red and blue,
retaining at least one quarter of the records from a red to a
different blue rail. If these were a positive fraction, keep one
per red rail. Extend by the red prefixes to obtain the long
option. Use the whole blue rails as free trees with their
individual original \(x_j\) sites appended as single leaves.
Use the same protected-root sweep as in §1. The interiors of all
records miss the rails, so this gives alternative 1, whether or
not blue receivers were repeated.

**Receivers outside \(A\cup B\cup X\).** These were new hubs in
the source-activation construction and had at least sixteen
arrivals before the initial depth deletion. The total lost to
that deletion was at most \(q\lceil\epsilon R\rceil\). We may
also drop singleton remainders at these hubs at no greater cost.
If this category is a positive fraction, choose a large fixed K
after fixing that fraction. Hubs of load above \(KR\) occur at
most \(Cq/K\) times. If they receive half this fraction we have
the contradiction from the start of §3 with \(\tau\le C/K\).
At every other hub with at least two arrivals choose any two,
keeping that hub's whole load available for charging the greedy
selection. After taking the two, remove the hub and all hubs'
arrivals from the one or two represented starting rails. Drop
new singleton remainders too. Each such step removes at most
\((K+4C)R\) records, counting each dropped singleton against a
deleted arrival. This yields \(\Omega(m)\) pairs on distinct
hubs and mutually disjoint sets of starting rails. Pairs on
different rails immediately supply adjustable long returns
via their common hub. Pairs on one rail use the second test
in §1. Thus either case gives alternative 1 on a subsequence.

**Own rail as receiver.** Here every record is an adjustable
chord, including when one receiver is shared. If linearly many
rails on scale m have a usable pair from §1, we have alternative 1.
Discard the \(o(m)\) such rails otherwise. At any remaining receiver
on its own rail at most two records arrive from that rail:
three would include two on the same side of the receiver.
Keep one per receiver when necessary. The tips of the resulting
chords are distinct, since the shared labels never occur as
ordinary tips. Overlapping spans or a failure of the reversed
suffix order would have qualified the rail in §1. Consequently
a positive fraction of these records gives alternative 3, with
\(\Omega(R)\) on each of \(\Omega(m)\) rails by the upper bound
\(CR\) on each rail.

**Receivers in A.** Two self-arrivals on the same rail qualify
that rail in §1. A positive fraction of self-arrivals thus gives
alternative 1. For the remaining records form the incidence
graph between the starting rail indices and their actual A labels.
A matching of size \(\Omega(m)\) gives alternative 1. Indeed if
one matched receiver equals another selected \(x_i\), forbid this
pair of matches. The conflict graph has maximum degree two, so
a third can be retained. The extended rail prefixes and chosen
records are then disjoint. No self-pair survived.

Otherwise take the ends of a maximal matching, with both sides
of cardinality \(o(m)\). Discard the records of all matched
rail indices. This loses only \(o(mR)\), leaving all receivers
in the set Y of matched A labels. Discard also every rail with
either old A end in Y. Again the loss is \(o(mR)\).
If a positive fraction remains, prune labels of current load
below \(R\sqrt{m/(1+|Y|)}\), and rails of current load below
\(\epsilon' R\) with \(\epsilon'>0\) small enough. Repeat to
stability. The total loss to labels is \(o(mR)\) by charging
each at its removal, and that to the rails is at most
\(q\epsilon' R\). Each surviving label is seen on
\(\omega(1)\) rails by the bound \(CR\) per rail. This proves
alternative 4.

These reductions do not prove that the last three alternatives
are impossible. In particular two arbitrary contacts of one
short cycle need not give a one- or two-step change, and a
reversed suffix may be very long. No use of a shared on-source
label as a free internal contact of a path comparison was made.

[Finite checks](check_rail_reactivation.py) and [receipt](check_rail_reactivation.txt)
test 6,130 last hits inside explicit two-switch regions, the
order test on 46,232 permutations, and the triangle and pentagon
hit restrictions. These are local routing checks without any
formal verification claim.

# Which old offers can survive inside a small stable window?

30 December 2026 UTC. This records two transfer checks for
[virtual rail marks](virtual_piece.md). The first one is
a through-graph test for new cut outlets, and the second
is an angular pricing test for old virtual positions.
It is not an assertion of the small-price assumption
for every remote wing.

## 1. A hanging side with a new outlet

Use consecutive scales of [the ratio windows](ratio_windows.md)
or the same local decomposition with a different cut.
Inside the earlier bare parent through graph retain
a rail in order and disjoint fine through windows,
whose traversals extend in the parent. Suppose the
parent and tested fine window have the same true
difference gcd g, \(g>2\). Old labels are off the
parent comparison. New labels are cut sites of the
parent graph, each belonging to just one parent.
A cut site on the rail retains only the two rail
incidences there except at an end. It cannot start
a station. All uses concern the genuine logical
opening, with the original three-neighbor property.

At a fine through site x keep a real hanging side
with logical interior, all incidences at its
interior and successful fold to a single apex.
Use distinct bases and private supports apart from
the outside label sites. This restoration has
exactly two label neighbors, one physical
incidence at each, by the
[three-contact argument](three_contact_bill.md#4-particular-use-with-hanging-arms).
Suppose one label y is new. The base and y lie
in the earlier bare parent. Every x,y passage
through this side, omitting the other label,
belongs to that parent. Indeed an old hanging
side meeting the parent at a single site cannot
be part of an open passage between two older
sites. In particular these x,y routes are bare.

Except at most one incidence per new label y,
all such passages have length **two**. To see
this, by [the fixed-last-edge test](pendant_unit.md#a-unit-change-with-one-fixed-exit)
at the prescribed label y we have a genuine
unit change unless the only route there costs
two. That proof uses just the interior degree
condition and the one-defect tests, not a
circumference bound. A unit change is impossible
if y is on the parent rail. In the rail with all
fine through windows retained, link its terminals
disjointly to x and y and use either passage.
The approaches exist by adding the parent edge
for connectivity. The whole open restoration
avoids these windows and the parent rail.
If y is off the rail and a second site \(x'\)
uses y, link the parent ends to x and \(x'\).
Continue both to y on their private restorations,
varying just the first. Again the unit step
contradicts the inherited congruence. Here the
two sites need not be in the same fine window.

The two-step case is rigid. The logical side has
just the one interior vertex w on \(x,w,y\)
and **one** further slot from w to the other label h.
Indeed that path is unique by square exclusion.
A component of the side off it can attach at
only one of its three sites, since otherwise it
gives another simple x,y path. Its only possible
further neighbor is h. The original three-neighbor
condition excludes any such logical component.
Finally h cannot also be new, since the three
edges would then be bare and the two y,h edges
would duplicate after the fold. The true w,h
slot is nonbare for the same reason.

Thus for the old h there is only the fixed bare
step to w followed by that one whole slot.
These arms can be paid as **direct slot arms
with one extra prefix step**. They do not cost
an arbitrary maximum at h merely because the
other label y can have unbounded multiplicity.

## 2. Eliminating bounded virtual powers on varying windows

Write m for rail order. Suppose H is an old set
of at most \(m/U\) labels, with
\(U=m^{o(1)}\) and \((\log J)^2=o(\log U)\).
Use fine windows of J sites with \(J=m^{o(1)}\)
growing faster than every fixed logarithm power.
Suppose \(\Omega(m/J)\) disjoint fine windows
on the original maximizing bare sections have
one fixed positive true difference gcd g.
All through choices are simultaneous between
windows, giving paths on the original rail
with the same exterior. For this test require
\(g>2\). At one position x of the original
traversal of each indicated window suppose:

* An arm to an actual H label of price c a power
  with \(2^{\nu_2(g)}\mid 2c\) is available.
  It costs at most a fixed power of J.
* Its open support misses all the retained
  window material and the original rail except
  for at most one further rail site at original
  separation at least \(4U\). It visits no
  H site internally. The other site, if any,
  lies in no fine material except its own
  rail window.
* The arms can be thinned to private open
  supports at loss a fixed power of J. For
  instance [the shared-forward count](wing_load.md#2-how-often-an-unavoidable-forward-visit-can-recur)
  suffices when the only additional meetings
  are the indicated forward sites or opposite
  partners within a two-contact component.

These data are impossible. Before thinning take
one parity of the windows and alternate station
windows with change windows. Keep the stations
at their actual old traversal and the changes
on their own windows. Use \(2J\) change windows
per packet after spacing as in
[the step-packet calculation](direct_window_powers.md#4-power-stations-and-step-packets).
Each packet gives a true g-step. One may instead
group one station followed by \(2J\) change
windows from the start. This still leaves
\(m/J^{O(1)}\) stations. Thin the stations
for privacy, one common power c and one
coordinate residue modulo g on the realized
baseline. This still leaves \(m/J^{O(1)}\)
stations with at least one g-step available
in each gap. All remaining windows outside
the packets use their unchanged passages.


Cut into complete pieces of
\(\lfloor U^{1/4}\rfloor\) physical sites on that
baseline, dropping cut sites of H and pieces
containing them. Trim at fine window boundaries,
losing \(O(J)\) positions per boundary. One
can first discard the at most
\(O(m^{1-\xi})\) nonbare steps of the original
path and the pieces they meet, in the narrow
setting for fixed \(\xi>0\). The total losses
are \(o(m/J^b)\) for every fixed b. Any
additional rail visit of a retained arm is
outside the original interval represented by
its own piece: even a total shrinkage by a
factor J cannot collapse a \(4U\) separation
to \(U^{1/4}\) here. Color the pieces
independently red or blue and keep stations
in red pieces whose extra visit, when it
belongs to another piece or its fine material,
is in blue. A fixed positive fraction remains.
The trimming ensures there is just one such
color restriction at the extra site.

There are at least \(m/(U^{1/4}J^{O(1)})\)
red pieces with station density at least
\(J^{-O(1)}\), by averaging. On each such
piece use the [integer test of Vivian 439](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#1-a-variable-correction-integer-selection-lemma)
between two arms and the intervening packets.
The correction is \(2c\) and the step g, as
in [the sparse test](direct_window_powers.md#6-the-angular-test-at-the-actual-power).
The \(\Omega_g(\log U)\) eligible levels exceed
the \(O((\log J)^2)\) possible losses. One true
power per piece already contradicts the fixed
power projection on H, because their number
exceeds \(O((m/U)\log m)\). All extra visits
are private off H and miss all the red pieces
of this test.

Consequently for fixed \(q=2^{\nu_2(g)}\) a
virtual power remaining after eliminating such
windows must be at most \(q/4\), **or** above
the indicated price class, or fail one of the
specified support conditions. In particular
when \(q\le4\) and all the virtual powers are
at least two, the bounded-price case is absent.
The argument also works replacing the old x
passage in a station window by one other genuine
traversal containing the station and avoiding
its open arm; the intervening unchanged windows
can be left to ensure the spacing estimates.
This does not assume that controlling visits
to an on-rail receiver by itself bounds the
largest price there.

# Linear ordinary length count for a two-track movement

30 December 2026 UTC. Written argument using the
[linear terminal count at arbitrary degree](linear_terminal_unbounded.md),
[power rungs](ordinary_repeated_vines.md),
[ordinary tripod linkages](ordinary_track_blocks.md),
[weighted rails](dense_weighted_rails.md) and
[weighted repeated targets](weighted_repeated_vines.md).

## 1. Statement

Use exactly the
[physical two-track comparison](signed_two_tracks.md).
In the simple 3-connected skeleton of a genuine rigid opening
below the one-defect minimum N, mark the incoming edge e and
a nonbare slot g. Assume all other nonbare slots individually
compatible with these two on a logical cycle. Delete e,g,
keeping the entire remaining physical expansion F. Let V
be the ordinary total lengths of two disjoint paths joining
the ends of e to the ends of g in either pairing. An end in
common uses a trivial track. Put
\[
                             t=\max V,\qquad f=|V|-1 .
\]
Then
\[
                             t=O(f+1).                          \tag{1}
\]
All counts are of actual totals, not signed expressions.

If the marks have a common end, its one other incident
slot is bare by incompatibility with a common cycle.
Deleting that end leaves a single terminal problem with
at most three low sites, as in the
[local reduction](polynomial_logical_prices.md#the-two-track-local-theorem).
Use the ordinary terminal count. Thus suppose the marks
have four distinct ends and choose maximum tracks P,Q
oriented from e to g. These are actual physical unit paths.
Changing just one without meeting the other gives a valid
alternative linkage, in particular that track is then longest
for its fixed ends.

Every off-rail component W in F has full internal stars,
including its incidences at the rails. Each of the four sites
which could have lost degree is on a track. For physical
connections between the rails we use the following lifting
facts, also used in [the signed count](signed_two_tracks.md#counting-connections).

* Every physical linkage runs through whole logical slots,
  since these have only their two logical poles as outside
  contacts. A physical cross passage with no other rail
  contact has both tips at logical sites, since an unused
  portion of a slot traversed by a rail has access only to
  that same rail.
* A physical component off both tracks supporting crossings
  corresponds to a logical off-rail resource or an unused
  slot between rail sites. Indeed the expansion of a logical
  off-rail component stays connected off the rails, including
  slots incident to it with only one end deleted, by the
  series and block convention. A single unused slot with
  both ends on the rails may have more than one physical
  component, but then the contacts can only be the same
  two logical sites. In particular physical crossing components
  with three different contacts correspond to different
  resources. Also, crossing passages in **different physical
  components** with distinct P stations correspond to
  different resources. Direct rail edges are treated the
  same way.

These facts continue to hold after changing to any actual
linkage, even at nonmaximal prices.

## 2. Initial charges on P

An internal P site has at least a third incidence. Same-rail
chord ends on P cost \(O(f)\) by the
[ordinary chord bound](power_ear_count.md) with Q fixed.
Direct edges between the rails cost \(O(f+1)\) distinct
P tips by [the power-rung count](ordinary_repeated_vines.md),
using one representative per tip. Assign each remaining
internal P site to an incident component W. By the
[ordinary tree estimate](tree_normalization.md#an-ordinary-terminal-count)
with Q fixed, if b different components were used there are
at most \(4b+O(f)\) assigned sites. Indeed append the
assigned sites as leaves of separate trees and take the
first, third and fifth in each five consecutive assignments
of a tree, giving the strict triple by longestness.

Keep just one assigned P site x per used W. Such sites are
distinct. As in [the one-path proof](linear_terminal_unbounded.md#2-keep-the-assigned-foot-and-every-powered-tip)
each W offers a power-priced proper passage between two
rail sites by merging its feet. A single foot is impossible
by the one-defect comparison. Proper means that the open
path is in W.

If some such power goes from P to Q, take it. If its P
foot equals x, count this case by the ordinary power-rung
test as above. Otherwise join x inside W to a first internal
hit on the power passage. This is a tripod with assigned
P foot x and powered crossing pair. Its number is
\(O(f+\log(2+t))\) by
[the mixed linkage test and its monotone charge](ordinary_track_blocks.md#3-the-powered-pair-crosses-the-two-tracks).
If a power goes between two Q tips, join x to it in the
same way. The [other tripod orientation](ordinary_track_blocks.md#2-the-two-feet-on-the-same-rail-form-the-powered-pair)
gives \(O(f+1)\) such occurrences. Each crossing test uses
only the single indicated tripod per component and keeps
the linkage ends in their original roles, allowing either
pairing.

## 3. The powered hull and private service

All remaining W have every power passage between P feet.
On P take their closed intervals I of length S spanned by
the assigned x and all powered tips. Keep every ordinary
contact of W in I. The records having a single proper
passage between such contacts saving at least \(\epsilon S\)
cost \(O_\epsilon(f)\) by
[the cut and divisor proof](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records)
with Q fixed. Its actual tests need neither off-track
full degree nor access to Q once those powered witnesses
and the savings have been supplied.

For the other records apply the
[narrow restriction and the price at a prescribed exit](linear_terminal_unbounded.md#5-narrow-records-and-a-safe-joint-fold)
with all of Q and every P contact outside I as exterior
labels. The fold inside W is safe since any new dyadic
or duplicate would give a power touching such a label.
One P endpoint of I can also be redirected to the fold
with its original first edge kept as a leaf at a separate
copy. There is still no power between merged labels.
All through tests extend to ordinary P substitutions
with Q fixed. The same marking and one-sided clipping
therefore apply. Take \(\epsilon>0\) sufficiently small
for all the thresholds below.

In particular on each such W we have a replacement R of I
through W with the same ends, of length between
\((1-\epsilon)S\) and S. At \(\Omega(S)\) distinct
internal positions it offers power spokes to P outside
the open I or to Q. Their open supports are mutually
disjoint and miss R and both old rails elsewhere. Every
one has a last decoration with an **actual transit**
at its chosen exit of length at least \(cS\). The
spoke may include a prefix in an unused free side.
With these same tips each spoke offers a power, a unit
step and fixed relative diameter, precisely as in
[the terminal price argument](linear_terminal_unbounded.md#4-a-consequence-of-narrow-service-at-the-actual-last-edge).
Constants are absolute.

We record two further facts from this construction.

1. With just this one W substituted and Q unchanged,
   different Q spokes of this family are in different
   physical off-rail components. To see this, a selected
   unused free side has all its internal bare stars still
   present. Any lost direction at a split would have been
   marked. A free side has no such mark, and its only
   possible bare through-core contacts outside are the
   two poles, both on R. Its attached parts omitted from
   that core have only one joint there. Their only other
   contacts can be at the original exterior labels, which
   are still on the rails, including a possible redirected
   leaf. No site inside such a part has a missing star:
   the initial restriction charged every lost contact
   at a retained site and all those marks were on the
   original through path. Restore all those parts for
   this check, even if their prices were not used.
   Thus the open unused sides are separate off-rail
   supports in the original F, not just in a graph with
   inconvenient extra edges removed. At most one request
   was kept from each unused side. A decoration at an
   actual R bivalent is already a private off-rail part
   by the same argument. The test includes no assumption
   about full star preservation at the two sides' poles.
2. At any one of the selected spokes we can instead choose
   a through path in W that visits its **last decorating
   base** r. A base on R needs no change. Otherwise take
   a transit of its unused side visiting r, possible by
   the through property. The fixed remainder and suffix
   stay outside that open side. Again the resulting
   replacement length belongs to \([(1-\epsilon)S,S]\).
   The last decorating interior is an entire component
   with its complete actual incidences, at r and at one
   or two original exterior labels. Its actual edges to
   these labels and its root were never rearranged.
   This follows from using the whole hanging part at a
   through-core bivalent. It has one or two incidences
   at each terminal before unfolding by the one-defect
   test. Neither a direct edge nor the exceptional
   two-edge price alone can be its large terminal transit.

## 4. Replacing intervals and changing a route

Select disjoint closed I greedily in decreasing length. The
number of remaining records is at most \(4\sum S\) over
the selected intervals by the assigned positions and
threefold enlargement. Separate those selected intervals
where at least half of the certified spokes end back on P.
These cost \(O(f)\) in summed S by
[the single-path conclusion on a different rail](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path).
Namely choose the replacements with probability one half,
keeping only those arms whose P target does not disappear
under another replacement. Use the weighted-free ordinary
ear count with unit steps and relative diameter on the new
rail. Q is always unchanged.

At each other selected interval there are \(\Omega(S)\)
certified cross spokes to Q. First we have the **individual**
bound
\[
                             S=O(1+f).                         \tag{2}
\]
Indeed change only this one interval to R. By fact 1 in
§3 the actual powered cross spokes are in separate physical
components and have distinct stations. Their logical
resources are therefore distinct by §1. Apply
[the ordinary rung count](ordinary_repeated_vines.md#1-statement)
in its nonmaximum version. This separate use is why we
do not need compatibility of a particular designated
nonbare transition for one isolated extreme record.

At each such interval choose just one last decoration with
its large Q transit, and choose the alternative replacement
visiting its base r by fact 2. Our price menu now starts at
r itself. Select these replacements independently with
probability one half, keeping a record only when its interval
was selected and both its possible actual exterior labels
remain on the rails. They are in Q, in the complementary P
sites or at the retained endpoint of this interval. Since
at most one **additional** P label can be lost to another
interval, the probability of retention is at least one
quarter. Fix an outcome retaining at least this fraction
of the summed S. Make all the selected replacements to
produce actual tracks \(P',Q\). Each retained base r is
a different internal site of its own replacement. The
closed replacement segments along \(P'\), in its actual
cost coordinates, are disjoint intervals of lengths at
least \((1-\epsilon)S\).

Use weight S and designate the r-to-Q passage of the chosen
decoration. Its actual open interior is a connected component
off the new tracks since its only external sites, the
base and all actual labels at the other end, are still on
the tracks. Distinct decorations are in different such
components. Each designated crossing is at logical sites,
and a possible extra contact t' is also logical: connect it
inside the open component to the opposite rail without
any other rail visit. Thus the resource and menu data of
[weighted repeated targets](weighted_repeated_vines.md#1-data)
apply, once we check the richness condition. In a crossing
slot between two rail sites the physical interior may be
one of several pieces in that slot. No third contact
can then exist, and distinct designations still have
distinct resources by the distinct r sites.

For any two contacts among the at most three, the component
interior with the incidences to those two contacts alone
has at most four low sites. Indeed only the two contacts
themselves and at most two neighbors of the omitted one
can have lost degree. Let p be its maximum through cost.
By [the linear theorem](linear_terminal_unbounded.md)
the ordinary menu has size at least \(c_1p\) for sufficiently
large p, absorbing the four low sites. This uses a smaller
physical subgraph of the original dyadic-free graph, with
no marker cost. For the designated pair p is at least \(cS\)
by construction. If there is a third contact, join it to
the first interior hit of a maximizing passage of this pair.
At least one of the two other pairs now has a proper
passage of length at least \(p/2\). This gives richness
for the required additional pair as well. Since \(S>1/\epsilon\)
we can assume those menus each have at least two prices.

The weighted bound therefore pays the retained total
S by \(O(f+\max S)=O(f+1)\), using (2). This proves
the same bound for the whole last selected class before
the thinning, without any assumption that all the earlier
armed passages persist at once in \(P'\). In particular
one did not retain every unused side while deleting some
of its possible contacts. The only resources needed in
the final rail test are the individually chosen full
last decorations, with all their label contacts present.

## 5. Conclusion and ordinary movement menus

We have proved
\[
                  |P|=O(1+f+\log(2+t))
\]
and the same holds for Q by reflection. As their sum
is t, absorption proves (1).

For the nonplain movement through a fixed maximizing child,
use [the decomposition of the advance](signed_two_tracks.md#at-a-nonplain-step).
When all other nonbare directions are compatible, add the
independent flanks to the two-track menu. On the flanks
every raw term has a unit step and at most two low sites,
so the ordinary linear estimate controls its maximum by
a constant times its excess cardinality. The unit leads
and joins cost at most the number of those terms plus two.
With an incompatible nonbare alternative use instead the
independent raw terms and up to two nonsingleton turns.
Each turn has just one further possible spare, with a
unit pair and hence the same ordinary cardinality bound.
The parallel case omits these turns. Ordinary independent
sums add their excess cardinalities at least. The nonplain
comparison has a change of one or two, absorbing an
absolute additive cost. Thus for such a movement U
\[
                             \max U=O(|U|-1).
\]
No signed price is counted as a possible single price.
These are written arguments with unevaluated constants,
not a numerical bound on the logical circumference.

The [direct finite checks](check_ordinary_two_tracks.py)
and [receipt](check_ordinary_two_tracks.txt) cover the
online correction, its signed shift recurrence, stable
weighted displacements, the variable suffix routings
including endpoint and own-bypass positions, and the
clearance for a later guard. They do not replace the
selection and graph-comparison arguments.

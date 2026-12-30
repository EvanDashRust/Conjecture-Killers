# Ordinary linkage totals of the repeated-tip tripod tests

30 December 2026 UTC. This changes the two-track part
of [one repeated orientation](repeated_power_tripods.md)
and [the mixed orientation](mixed_power_tripods.md) to
count ordinary linkage totals themselves. We distinguish
the combinatorial test from its application at the
3-connected logical comparison.

## 1. Two tracks on three disjoint rails

Use tripods between three disjoint rails X,Y,Z as in
[the three-rail test](repeated_power_tripods.md#3-three-rails-with-one-distinct-coordinate).
Thus x tips are distinct, and the passages between y and z
have power prices. Their host is simple and dyadic-free.
The tripods have private interiors; y,z may repeat in
either or both coordinates.

Count the total lengths of pairs of vertex-disjoint paths
from first X and first Y to last X and last Z, in either
pairing and allowing a trivial path. **No** connecting
edge between Y and Z is used in this test. There are
at least \(\delta n\) different totals for n tripods,
with absolute \(\delta>0\).

Induct on n. A common y or common z across r records
gives r different totals directly. Keep X straight and
take one of the powered passages to change from Y to Z.
The lengths are distinct by the common-tip power test,
including repetitions of both ends. Thus in a putative
counterexample take four separated groups of size
at least \(\eta n\) as in
[the order selection](repeated_power_tripods.md#2-tools).
Order by X. If either Y or Z ranges decrease over groups,
the pivot in [the split test](repeated_power_tripods.md#4-a-split-family-for-two-tracks)
gives an actual linear count already. Explicitly, if
Y decreases use a fixed Y-to-X pivot in the last group
and use the first group's three-rail X-to-Z paths in
the remaining track. If Z decreases use an X-to-Z
pivot in the first group and the last group's Y-to-X
paths. In both layouts the differing order leaves the
whole other group available, with the fixed connectors
missing the pivot and its two occupied rail portions.

If both increase, use the first group inductively for
linkages of the same type. Their exits are on X and Z.
Use Z straight over the remaining groups. The X continuation
can use all the joins between X and Y on those three
groups, since their Y ranges have not been touched.
Thus the linkage totals contain a translate of \(A+B\)
with \(|A|\ge\delta\eta n\) by induction and
\(|B-B|\ge c_0\eta n\) by
[the signed guard estimate](repeated_power_tripods.md#2-tools).
Ruzsa's triangle bound \(|A+B|^2\ge|A||B-B|\)
contradicts the proposed failure for sufficiently small
\(\delta\). The single-crossing linkage suffices for all
bounded initial sizes.

## 2. The two feet on the same rail form the powered pair

In the two-rail setting of
[repeated power tripods](repeated_power_tripods.md#5-two-rails-with-a-powered-pair-on-the-repeated-side)
there are \(\Omega(n)\) **ordinary** two-track totals
from the two first sites to the two last sites, in
either pairing. Apply the ordered displacement selection
there on the whole family. It uses no prescribed Y
terminal direction. The two local classes with a common
Y site, or with both Y feet before the pivot, give
ordinary totals as proved there. For the class split
at one position of Y, apply §1 on X and the two Y
portions, leaving the middle Y connection entirely
unused. This gives the ordinary count in place of its
difference-set version. Each block also has at least
two actual totals by one powered Y substitution or none.
All choices concatenate in the ordered rectangles.
Their excess cardinalities add, proving the assertion.

## 3. The powered pair crosses the two tracks

Use the setting of [mixed power tripods](mixed_power_tripods.md).
There are X feet \(a_i,b_i\) with the a feet mutually
distinct, Y feet \(c_i\), and the \(b_i,c_i\) path of
each tripod has a power price. Use fixed first-to-last
directions on both rails. Let T be the size of a largest
subfamily in which b,c are nondecreasing together with
ties allowed. Write A for all ordinary two-track totals.
Then
\[
                              n=O(|A|+T).                       \tag{1}
\]
The monotonicity term concerns the **actual powered pair**
and is needed for this calculation.

Use the [ordered blocks](mixed_power_tripods.md#5-ordered-blocks-in-a)
on this entire family. Since the b,c ranges in different
blocks are strictly ordered, the blocks number at most T,
and the deletion cost of ties at either pivot coordinate
is \(O(T)\). In strict blocks with both X feet after the
pivot use the same free crossing by the ordinary mixed
two-rail result. Singleton-total blocks cost \(O(T)\)
records in this class. Indeed the zero-exchange calculation
there puts all their corresponding b,c pairs in a single
weakly increasing list, also after local reversal.

In the remaining split class orient both ranges together
so the a feet of a larger half lie in the first X portion U,
the b feet in the second V. Reversal lets us exchange both
beginnings and ends and traverse both paths backwards, so
this local orientation suffices. We must connect the left
ends of U,Y to the right ends of V,Y. If a fixed positive
fraction shares b or shares c it costs \(O(T)\) globally
over such blocks. Otherwise take four ordered separated
groups on U,V,Y as in
[the mixed split selection](mixed_power_tripods.md#4-a-split-family-for-the-a-calculation).
If either of the two X portions decreases in the group
ordering by Y, the old pivot and three-rail test gives a
linear ordinary count. The three-rail test works no matter
which two ends must be connected, even when neither is on U.

If all three increase, work in the first group with
**U as the common rail** in §1, taking the two other
roles to be Y and V. The resulting exits are on U and V.
Extend V straight. Extend U to a fixed crossing from
U to Y in the last group, then use the remaining Y
suffix. These are disjoint since this last crossing
does not visit its third foot on V. Thus here too we
have a linear ordinary count. When putting back the
block's fixed portions, the unused central X connection
can be left out. The two-track totals of the blocks
add with loss at most one per block, absorbed by T.
This proves (1).

## 4. A monotone powered list with both endpoints allowed to repeat

For this part use a genuine maximum linkage as in
[the signed movement](signed_two_tracks.md), of maximum
total t and menu V with \(f=|V|-1\). Take any n prescribed
rungs from distinct logical resources in the sense of
[the ordinary vine calculation](ordinary_repeated_vines.md#1-statement).
Assume their P and Q coordinates x,y are weakly increasing
together and the prices are powers, with both endpoints
permitted to repeat. Then
\[
                        n=O(f+\log(2+t)).                      \tag{2}
\]

First group by y. Of those groups using at least two different
x sites, take every other separately. Their positive X ranges
have disjoint interiors in order and now have no common site.
For the other groups, each with just one x site, regroup
by x and exchange the rails. The old y's are disjoint between
these new groups. It thus suffices to work with strict order
between the ranges of different groups, allowing any repetitions
at common x **within** a group. Each group has its own y
and there are \(O(f+1)\) such groups by the
[strictly increasing bound](monotone_track_bands.md) on
one representative of each. Choose physical witnesses
on whole slots. At a common y the two price lists
\(x+p\) and \(-x+p\) are both injective, including
for equal x by the double-power test.

Here are the details of the modifications for these tied
prices. First remove records inverted by any original
resource as in [the inversion-anchor count](repeated_vines.md#2-removing-the-inverted-records).
The one-anchor test omits at most one conflicting resource.
All detours between different groups have strict X and Y
order. Within a varied group the only fact used is the
injectivity just proved. Small uncovered intervals cost
at most three records per group by the suffix rule. The
selected disjoint list intervals meet disjoint groups,
since each inversion interval takes a suffix in any group
where it is partial on X and has no partial cut on y.
This gives cost \(O(f+1)\), and the reflected test is
identical.

For groups covered by Q bypasses, the usual P detour
through a common y works when there are two different x.
If one fixed x is taken for the guard, vary all other x
and then vary the records at that fixed x against a
second guard at a different x. The possible single
resource in the bypass itself is omitted. If this leaves
only one x for a group, keep these remaining records
instead of claiming a detour. The tests on covered groups
in disjoint bypass intervals compose as in
[Q bypasses](repeated_vines.md#3-q-bypasses). The remaining
groups therefore either have no Q bypass or one x.
Keep these two kinds separate.

For groups at unbypassed y use the P vines and the
[ordinary online correction](ordinary_repeated_vines.md).
The changes needed for ties are these.

* The equality of prices at a single coordinate is still
  impossible, as noted above. Therefore any group portion
  used in a test gives its entire size up to the constant
  in the online correction. No test uses two x's of the
  same group at once.
* Do not drop records at vine endpoints by counting
  positions. Instead assign \(b_{j-1}\le x<b_j\) as in
  [the endpoint convention](weighted_repeated_vines.md#4-a-chain-of-bypasses).
  For an overlap with several groups pay the records
  including the left stub attachment \(a_{j+1}\) when
  present, as this is strictly inside \((a_j,b_j)\).
  The disjoint adjacent-group detours and the two
  index parities work just as for open overlaps. In
  particular a guard from one group does not reuse
  a tied position of another. A moving group stopped
  exactly at its guard contact can be paid by the
  Q detour at that site with a strict P bypass.
* The number of bypasses in the selected chains is
  \(O(f+1)\) by [the consecutive pair test](repeated_vines.md#4-the-spans-on-p).
  Discard one record for each such resource if necessary,
  not all records at its endpoints. A guard resource
  likewise costs at most one individual record, since
  every different record here has a different resource.
  All these costs, and the additive losses per group
  and round, are \(O(f+1)\). At x,y both first or
  both last allow an additional exception as below.

This pays the unbypassed groups.

It remains to count the bundles of powers with **both**
positions fixed in each bundle, the different bundles
being strictly ordered on both rails. Use the singleton
part of [the weighted guard proof](weighted_repeated_vines.md#6-obtaining-the-guards),
with the size of a bundle as its weight. We specify
why no density or three-contact assumption is needed
for this particular use. In either orientation, a
single bypass freeing two or more different groups
allows detours between consecutive groups on the
other rail. The chosen bypass resource itself costs
at most one individual record. Independent choices
of either rung give the full size of its remaining
bundle up to one for passage to excess cardinality.
If the lost one leaves only one group in a covered
interval, either that group can still be tested using
a record at the other position or it is kept for the
next step. More directly one may discard all bundles
of size below four in advance at cost \(O(f+1)\).
Then the one-record exclusion cannot remove a group
used in the charge. The disjoint tests over a greedy
selection of covered intervals use just these single
bypasses. As in the cited proof the list intervals
are ordered in both coordinates. A resource with
two contacts on the bypass axis that is used over
one such interval cannot supply a rung of a different
strictly separated interval, because we always use
its extreme contact span.

Take the open P and Q components of bypass unions for
the remaining bundles. Over both, the number of resources
needed for minimal covering chains is \(O(f+1)\), by
the consecutive pair test on each rail separately and
one last uncovered bypass per needed component, of which
there are \(O(f+1)\). Delete the possible single record
of each such resource. Groups falling below four can be
paid as before. The chains remain present as auxiliary
resources. In a component meeting several bundles use
the disjoint adjacent-guard tests of
[the weighted proof](weighted_repeated_vines.md#5-groups-with-a-guard),
then the isolated two-boundary comparisons of its §6
when just one remains on each side. Here any tested
variable bundle is a single coordinate. Its true price
choices give all the distinct lengths directly, and a
guard outside the chains can conflict with at most
one of its records. There is no need for a variable
price at a chosen guard or for the online step inside
one bundle. For tests on different vine components a
guard with a rail contact strictly inside a component
cannot be a record in another such test: all its contacts
on that rail lie in the same closure. When necessary
take every other tested component to avoid boundary
equalities. The end exceptions are a bounded number of
bundles. Every individual bundle has \(O(\log(2+t))\)
members: if there are two, every price is at most
\(7t\) by closing with the other rung and using
[physical open circumference](two_track_circumference.md#physical-consequence),
and the powers are different. This completes (2).

## 5. Scope of the monotone charge

In (1) only an increasing b,c subfamily of the original
powered rungs is charged. It can be tested by (2) when
different records use different logical resources.
For the physical application of that case a crossing
resource with a third rail tip does project to an off-rail
logical component. A single unused slot with both ends on
the rails has only those two contacts. Removing the two
rail vertex sets leaves the expansions of each logical
off-rail component connected, since the part at an incident
slot after deleting one outer end stays connected to its
other end. The physical crossing therefore cannot acquire
several feet on one rail within a single unused slot.
This is the same distinction as in
[the signed linkage argument](signed_two_tracks.md#counting-connections).

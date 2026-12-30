# A unit anywhere in a short close-pair tripod

30 December 2026 UTC. This extends
[the direct-rung reduction](five_rung_windows.md)
and [the two-turn argument](ordered_donor_turns.md)
under one additional privacy hypothesis about **whole**
components. It is for a unit leg in any of the three roles,
including the difficult case where the unit belongs to the
close pair.

## 1. Statement

Use the stopping rail A and preliminary cut of
[the direct-rung case](ordered_donor_turns.md#1-result).
Take \(d=2^{(\log_2 m)^a}\), fixed \(0<a<1\), and
\(F=2^{(\log_2 d)^{1/10^8}}\).
Suppose a family of vertex-disjoint genuine bare tripods
has the following conditions.

* Their interiors are off A and the preliminary cut.
  They have contacts \(x,y,z\) with y,z at distance
  at most F and x at distance at least d from both.
  All leg lengths are at most F, and **one** is one.
* In the logical domain off A and the preliminary cut,
  every one connected component contains the open
  interiors of at most F of the tripods.

Then their number is less than \(m/F\) eventually.
In particular any surviving family of at least
\(m/F\) must allow repeated contact with the **same**
off-path component, at multiplicity growing faster than
every fixed logarithm power.

Drop the tripods meeting protected steps or cut sites
in the close interval and thin to distinct components
and to disjoint y,z intervals as in
[the isolated-unit proof](isolated_unit_tripods.md).
Do not change the rail. There remain at least
\(\Omega(m/F^3)\) tripods. We may use bins of
\(B=\lfloor d/4\rfloor\) consecutive bare sites of A,
discarding any meeting protected steps or cuts.
The y,z intervals meeting bin breaks lose at most
\(O(m/B)\) records since these intervals are disjoint.
The X contact x is in a different bin from the
two Y contacts y,z. Take \(y<z\) for the chosen rail
orientation in a bin, interchanging their names
when reversing the rail below.

## 2. The local changes

Treat each tripod as a rung with X position x and
Y footprint \([y,z]\). These footprints are disjoint.
Write \(p,q,r\) for the genuine prices \(xy,xz,yz\)
on this tripod and \(\Delta\) for the rail distance
from y to z. All paths between two contacts miss the
unused contact. The following local menus have
difference gcd one or two.

1. In either fixed row of the
   [five-rung table](five_rung_windows.md#1-a-four-port-calculation)
   use the x,y routes on every rung at first. At rung
   4 in order 13452 one obtains \(2p\) as a signed
   combination of differences. In each of the two
   positive entries S,U one may change just that
   crossing to x,z. These give
   \((q-p)+\Delta\) and \((q-p)-\Delta\) in some
   order, since the middle Y site is a first and
   a second deleted-gap end in the two entries.
   When the double footprint is on the unnumbered
   rail of 13452, use V of each row to traverse
   the middle footprint without using its tripod.
   When it is on the numbered rail, use T there
   instead. In both cases replace the intervening
   Y segment by the y,z turn to give
   \(r-\Delta\). The landing signs are valid on
   the numbered rail too: in the first row
   its S,U lists put rung 4 in positions four
   and three, in the second row in positions
   two and three. These are separate choices
   of the **same** pairing. In particular the
   gcd divides
   \[
                   2p,\qquad q-p+r,\qquad p-q+r.
   \]
   The last two equal twice the two Y legs, so
   together these integers generate a subgroup
   containing twice every leg. This includes two.
   Exchanging the rails or reversing either order
   gives the other cases.
2. In a single moving path with three ordered
   rungs take the available straight option and
   the three two-rung detours on the other track.
   Their gains give \(2p\) at the middle tripod.
   In the first and last adjacent-pair detours
   change the middle crossing to get the two
   signs of \(q-p\) plus or minus the Y gap as
   above. When the moving path is on Y its
   straight option permits \(r-\Delta\).
   When it is on X the extreme-pair detour uses
   Y through the entire middle footprint with
   the middle tripod unused, giving the same
   option. This proves the assertion in either
   direction.

Each of these asserted menus fits in actual length
intervals of diameter \(O(d+F)\) for a five-rung
bin and for a moving triple anywhere in that bin.
For a moving path the arbitrary costs before or
after the triple are fixed. We only use **one**
choice at each tripod on each layout.


## 3. Ordering and cutting

Set \(F'=2^{(\log_2 d)^{1/10^6}}\). Apply
[the one-foot concentration estimate](one_foot_signed.md#1-statement)
with isolated role x, \(h=\lfloor B/(F')^{2000}\rfloor\),
counting both other roles in their one bin. The signed
criterion holds by the unit leg. The logarithm condition
holds since \((F')^{.2}\gg\log m\). The pairs with at
most h records cost \(O(m/(F')^2)\). As in the
[five-rung selection](five_rung_windows.md#3-a-ratio-scale-consequence)
we have \(\Omega(m/(BF'))\) disjoint occupied bin
pairs with multiplicity greater than h.

For either row of each five-pattern use the menu of §2.
All simultaneous choices in the row selected against
the current exterior are legal. Disjoint patterns
therefore number \(O(w+d+1)\). Indeed use the more
numerous of the gcd-one and gcd-two menus, fixing
the others. When the number exceeds a large constant
times d, normalize by the respective common gcd and
apply [uneven interpolation](uneven_sumsets.md).
The resulting interval has width a positive fraction
of the number. At gcd two the reserved unit fills
the other parity. Thus the price also covers that
case. The same statement applies later to any bank
of the second type of menu in §2 with fixed exterior.

The number of bin pairs discarded for a five-pattern
is negligible. Use the same plateau proof as before
and obtain the two bounds on count and size in
[five rungs (3)](five_rung_windows.md#3-a-ratio-scale-consequence).
Trim the rails to include the full contact footprints.
Within a ladder give each x and both corresponding
Y tips the integer rank of their tripod, making rank
constant on that Y footprint and interpolating in
the gaps. The closed footprints are still disjoint.
Rank buckets and excessive local costs are counted
as before. A rail site is in the prescribed constant
number of rank neighborhoods, independent of its
own footprint size.

Here are details needed because the rungs have
interiors. Take extra A links in the domain after
the preliminary cut; their open supports are off A.
For a vertex-disjoint system with starts at separated
ranks, each link can meet the open part of **at most
one** bank tripod. This follows from the component
condition and the thinning in §1. A link consisting
of a single edge between A sites has no such meeting.
At most \(3F\) links can hit one tripod, though that
bound is not needed in the following argument.

* For same-ladder links retain one per used ladder.
  The links might hit a tripod of a different used
  ladder. Draw an arrow in that case. Since outdegree
  is at most one, three colors suffice; keep a largest
  class. Each retained ladder loses at most one tripod
  to its own link. Both choices in the
  [ordered-link test](five_rung_windows.md#4-cutting-the-exterior-of-ordered-ladders)
  still have a spare before the source and at least
  four usable intermediate tripods. Allow rank margin
  32 and separation at least 32 for convenience.
  Use one turn through a tripod as a rung if a switch
  of rails is needed. Three other untouched consecutive
  tripods in the *retained order* give the second
  variation of §2. Their whole footprints are inside
  the free moving portion. This pays for
  \(O(d(w+d+1))\) original same-ladder links.
* For other links retain the random active-ladder
  subfamily as before. In the radius-twenty rank
  neighborhood of every selected source reserve
  twenty nearby tripods **before pairing sources**,
  ten on either side, using rank spacing 128.
  These reserves are disjoint. A retained link can
  hit the open part in at most one reserve. Draw
  an arrow toward that source if different from
  its own and again retain a largest of three
  independent classes. In each surviving reserve
  at most one tripod is then lost to the own link.
  Passive tips are outside the active ladders, and
  there are no other active-link visits to the rails.
  In particular every strip about a consecutive
  pair of sources has unhit rungs on the outside
  and at least four on the inside. Use only the
  reserves on active ladders. Pair passive gaps
  and apply the connected even selection as in
  [the earlier cutting proof](five_rung_windows.md#4-cutting-the-exterior-of-ordered-ladders).
  The six-port argument uses the second menu of
  §2 in the moving portion of each of its four
  rows, so (4) there holds with the same bound
  in order of magnitude.

Use as fixed names for the even selection **only**
the active ladders still having a source after
the conflict thinning, and start the passive gap
pairing on that reduced active set. Every passive
destination of a retained link is still passive.
If a fixed ladder loses every source to pairing
or the subsequent even selection, it still has
its unhit reserves at the original surviving
sources. They suffice for the cap pairing.

Apply the bucket Menger test with source spacing
256, end margin 128 and tested distance at least
33 to allow the same one-unit rounding in rank.
This gives the same common sparse cut and number
of damaged rank buckets. Also mark any bucket
whose selected rung has an interior hit by the
cut. There is at most one such rung per cut site.

## 4. The two-turn proof

Use [ordered donor turns §§2–7](ordered_donor_turns.md#2-local-supports)
with fixed safety margins enlarged by a factor of ten,
so each used E has all surviving contacts on its ladder
within 33 ranks of the chosen start. The formal local
cost parameters P and \(B_0\) there both dominate every
fixed power of F. The same individual H folds, end
tests and two-core extraction work, without requiring
that E avoid a bank tripod's open interior. If E
uses one of those interiors, the uncut bank tripod
belongs to E and all three of its contacts lie in
the same local neighborhood. If a cut had touched
that tripod its bucket would already have been
excluded. Thus all arm supports used as endpoints
miss the more remote assigned rungs. The bypass
of the possible second visit works for the same
reason, since that whole resource is local. No
resource joining the strict sides of a boundary
pair may be omitted from the crossing test. The
only extra issue of a path inside a nontrivial
rung is covered by having included **all** proper
links in the cut after the preliminary deletion.
The designated rung itself is now such a link,
not an excluded edge.

In the angular proof give each assigned rung i
its actual x,y price \(p_i\le2F\). Thin the
candidate list once more, now to a common price
\(p_0\), as well as one parity of combined rail
coordinate. Formula (5) of the two-turn proof uses
\(2p_0\) in place of two at the two outer turns.
This is a fixed additive term in the error and
does not change parity.

We justify the interior two-step choices at the
new density. For a candidate gap use
\(\lceil P^4\rceil\) unused records with their
local three-rung tests, taking one candidate out
of every \(\lceil P^4\rceil+1\) records. The
whole rails in each such triple are within the
good rank neighborhood of its unused record, so
the local prices have diameter \(O(P+F)\).
Use the more numerous gcd in §2 and uneven
interpolation. This supplies a genuine step two
on one moving path, with the same end sites.
The unused local choices are pairwise disjoint.
All these gaps have fixed baselines chosen
before thinning by price and parity.
For the cumulative deviations, just
\(O(P)\) of the auxiliary triples in each gap
need be used, with a sufficiently large absolute
constant by uneven interpolation at diameter
\(O(P)\). The rest can be kept straight.
The absolute baseline deviation per gap is then
\(O(P^2)\). Each unthinned candidate gap has
combined coordinate length at least \(P^4\)
by distinctness and the reserved record count.
Thus an interval of combined coordinate length
W between candidate boundaries has cumulative
absolute deviations \(O(W/P^2)\), sufficient
for (4) of that proof.

The mark density of the retained candidates is
at least \(P^{-6}\). Use \(P^{-6}\) instead of
\(1/P\) in the discrepancy proof and \(D/P^9\)
for the eventual lower bound on the rank difference
of the two central candidates. The child size
\(D/P^{20}\) still suffices. All candidate order
and discount thresholds used there remain valid.
Finally the embedded-loss conclusion uses the
actual bare strips with all their internal stars,
including any internal rung sites when a component
is retained. None is a virtual substitution.
This proves the claim.


## 5. Removing the component multiplicity condition

We give the extension in the same ratio regime at smaller
fixed exponents. This time put
\[
       D(t)=2^{(\log_2 d)^t},\qquad F=D(10^{-20}).
\]
Use the same statement as §1 **omitting** its second
bullet entirely. Thus the open parts of distinct
tripods are disjoint but can belong to the same
component off A. We claim again that there are fewer
than \(m/F\) records. The hypotheses on the unit
leg, the two close tips and the far tip remain.

Suppose otherwise. First eliminate any whose isolated
leg is a unit by [the isolated-unit theorem](isolated_unit_tripods.md),
at its larger cutoff, at negligible cost. Call X the
rail of the isolated contacts and Y the rail carrying
the two other contacts. Every remaining tripod has
a unit at a Y foot. In this argument call its **stem**
the arm from its center to X. Choose the other
Y arm besides the designated unit as the second Y arm.

Repeat the selection of §§1–3 through the ordered ladders,
using \(F'=D(10^{-16})\) and \(T=D(10^{-12})\).
Do not thin by off-path component at the initial step.
The one-foot estimate and the five-rung identities
use only the original private tripod supports.
The logarithm conditions still hold. In the long
plateau case take \(V=\lfloor T/2\rfloor\), and in
the running-maxima case take \(V=\lfloor D(10^{-9})\rfloor\).
For either case we can ensure one fixed orientation
of the unit Y foot along each ladder, since one of
the two classes retains at least half the tripods.
Use only those tripods, renumbering rank. Indeed
in the first case the total is at least
\(\Omega(m/(F')^{2001})\); in the second it is at
least \(\Omega(m/(T(F')^{2001}))\) and each ladder
still has \(d^{1-o(1)}\) records. Thus (3) of
[five rungs](five_rung_windows.md#3-a-ratio-scale-consequence)
holds with precisely these V. All Y footprints are
closed intervals and are disjoint.

We give a replacement for the component restriction
in the proof of (4) there. Put
\[
                   W=D(2\cdot10^{-9}),\qquad
                   U=D(5\cdot10^{-9}).
\]
Discard as possible source buckets any within 300
ranks of ladder ends and any whose radius-100
neighborhood on either rail has length greater than W.
The number is \(O(p+m/W)\) by bounded overlap. In
particular \(V=o(W)\), \(W=o(U)\) and
\(U=o(D(10^{-8}))\). These discarded source buckets
are included as damaged at the end.

### A link blocking its own reserve

Consider vertex-disjoint proper A links in the
surviving domain after the preliminary cut.
Require one selected source per link, with source
spacing at least 256 in common rank on each ladder.
Near each source use as its reserve ten tripods
on either side, at strict rank distance between
two and twenty. These reserves are disjoint even
in their rail hulls. If a source will be tested
against a destination in the same ladder, require
rank separation at least 33. The used incoming
and outgoing reserves can be chosen strictly before
that destination in the orientation from source to
destination.

We first show that the number of links meeting
the **open tripod interiors** of two or more
members of their own reserve is \(o(m/V)\).
For each such link take two successive visits
to different reserve tripods with the intervening
open segment missing their interiors. More precisely
read only the visits to their two interiors and
choose consecutive different symbols. This gives
a simple connecting path with no rail meeting,
including at its two ends. All paths of this test
are disjoint. Thin at a cost \(O(F)\) to ensure
that no selected path touches any other selected
reserve tripod. To verify this cost, direct
conflicts from the held tripods to all links
meeting them. Each reserve has \(O(F)\) sites,
and the initial links are vertex-disjoint.
The underlying graph is \(O(F)\)-colorable by
peeling a vertex of at most twice the outdegree
bound. The same estimate applies to every
subfamily being tested.

There are two cases at the connecting path's ends.

* Suppose at least one meeting is at a center
  or in the open second Y arm. At that center
  retain its original unit Y leg and its X stem.
  For the third leg go to the meeting site by
  the second Y arm, use the connecting path and
  continue by the other tripod to its X foot.
  This is a genuine bare tripod, private across
  records, since the connector itself is part
  of a surviving bare return. Its two X tips are
  at distance at most W in the bare rail X. The
  unit foot is at logical distance at least
  \(d-W\) from **both**, by the original spacing.
  If the new leg has price below U, this is
  exactly the isolated-unit case. Apply that
  theorem at \(\sqrt d\) (or at
  \(2^{(\log_2 m)^{a'}}\) with \(a'<a\) sufficiently
  close to a). Its cutoff dominates U and V
  times every fixed power of F. The number of
  these records is therefore \(o(m/(VF))\).
  If the new leg has price at least U, the
  cheapest pair consists of the unit and the
  short old X leg, and this pair spans at
  least d. Use [one-foot signed projection §5](one_foot_signed.md#5-a-longest-rail-consequence-even-at-disparate-prices)
  at threshold U. The size condition in that
  proof is \(\log_2(2Bt)\le(B/h)^{.0001}\)
  with \(B/h\ge\sqrt U\), \(Bt=O(m\log^{O(1)}m)\).
  This holds since \(\log m=U^{o(1)}\);
  the remaining counting terms there have
  no polynomial lower bound requirement on U.
  The cost
  \(O(m U^{-.0005}\log^{O(1)}m)\) is also
  \(o(m/(VF))\).


* Otherwise both visits are in open stems.
  The two centers are joined through the two
  initial stem segments and the indicated path,
  without using either Y leg of either tripod.
  Orient the Y rail so the unit is the **first**
  Y foot at both records. Call the two tripods
  i,j in this order. Start at the first Y foot
  of i and make a detour through the two centers
  to either Y foot of j, ending the test always
  at the second Y foot of j. Let b be the length
  of the second Y leg of j and let \(\Delta\)
  be the gap between its Y tips. The price
  difference of these two options is
  \(b-1-\Delta\). The direct shortcut over that
  last gap, with the earlier Y track left straight,
  has change \(1+b-\Delta\). Their difference is
  exactly two. Each path uses the unit only in
  the specified physical test. The intervening
  rail, and every detour separately, cost at most
  \(O(W)\) by the genuine same-rail comparison.
  All these sections are simultaneous on A by
  the thinning above and the disjoint rail
  neighborhoods. They have the exterior unit
  still available. Thus their count is
  \(O(w+W+1)=o(m/(VF))\) by the same
  normalized interpolation as in §3.

This proves the assertion on links blocking two
members of their own reserve, including after
undoing the thinning. It does not require a
length bound on the original extra link.

### Cutting despite foreign visits

Discard those links. Thin once more at cost
\(O(F)\), now holding the entire twenty-rung
reserve of each remaining source. The directed
conflict count above uses only the **held**
supports to bound the outdegree. There may be
arbitrarily many earlier visits by a link to
**other**, unreserved tripods. After the
thinning every used reserve is missed by other
links and loses at most one member to its own
link.

In the same-ladder test use one source per
used ladder, taking its available spare before
the source and its intermediate rungs just after
the source. These are strictly between source
and destination when required. In the other
test all the needed rungs can be taken from
the reserves of the two sources of the six-port
strip, including for switches between contact
sites on opposite rails. Keep only ladders with
a surviving reserved source as fixed names for
the even selection, as at the end of §3.
All variations use the genuine menus of §2.
The width argument gives the total estimate
\[
         O\big(F(p+d(w+d+1))\big)+o(m/V)
                    =O(Fm/V)
\]
on the original link matching, adding back the
self-blocking losses. Taking the bucket cuts
therefore costs \(O(F(m/V)\log m)\) sites and
damaged buckets. This is \(m/V^{1-o(1)}\).

### The local use of tripods after the cut

All uses of component confinement in §4 remain
valid. In detail if a surviving whole tripod
meets an open component E used in the end-arm
test then its open vertices are in E and its
contacts are all in the local rank neighborhood,
since every proper link was included. Mark every
bucket of a tripod hit anywhere by the cut before
choosing the local neighborhoods. A truncated
tripod with more distant original rank cannot
consume a remote reserved turn, since each such
turn itself uses an uncut **whole** tripod.
Both the possible second-visit bypass and the
separate horizontal switches can therefore use
the stated private pieces. Every additional
factor \(O(F\log^{O(1)} m)\) in the cut and
the incomplete blocks is negligible compared
with \(V^{1/4}\). The entropy selection, physical
sweep and final full-star loss of §4 thus give
the contradiction, completing the extension.

This assertion does not require distinct off-rail
components. It still uses the actual unit and
the genuinely close pair. A price-two arm
without a unit in the original tripod is not
being assigned a unit-priced crossing.

[The signed controls](check_five_rung_windows.py)
and [receipt](check_five_rung_windows.txt) check
which footprint survives in the unused row of
the local table, the signs of its two landing
changes, and the price identities for 45,025
small coordinate and arm choices. They do not
verify the sparse-cut or density argument formally.


## 6. Remaining arithmetic at a two-edge leg

For clarity the following is a limitation of this proof,
not a physical counterexample. For arbitrary integer legs
\(a,b,c\), the exact calculation in §2 gives a bound
\(2\gcd(a,b,c)\) on the difference gcd. With one
power-two leg of length **two**, this only forces a
divisor of four. When all the legs are even and
the double-foot gaps are multiples of four,
a congruence obstruction cannot be
excluded just by the identity. For example take
the isolated leg four, the Y legs two and six,
and the gap eight at every position. Space all
corresponding Y intervals and all X contacts by
multiples of four. The two-leg changes in a paired
detour are multiples of four: each crossing contributes
two modulo four, every rail change is zero modulo
four, and the same-Y substitution has price eight.
In each fixed row of the local five-rung table the
number of crossings is even and all prices agree
modulo four. This tests the identities, without
asserting the absence of a dyadic in the example.
The protected exterior unit alone cannot force
overlap of all four classes by addition to such a
progression. Any additional step-two option on a
disjoint retained part of the same terminal path
would remove this arithmetic obstruction. It would
still need its own support proof, including at
occupied labels. The proof of §5 also uses the
isolated-unit result in its reserve check, a
separate requirement from the residue correction.

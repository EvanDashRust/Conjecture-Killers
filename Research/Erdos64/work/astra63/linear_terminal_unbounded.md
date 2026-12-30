# A linear count of ordinary terminal lengths at arbitrary degree

30 December 2026 UTC. Written proof using the
[unequal-price rail theorem](power_rail_count.md), the
[two](repeated_power_tripods.md) [tripod orientations](mixed_power_tripods.md),
[tree counting](tree_normalization.md#an-ordinary-terminal-count),
and [narrow through pieces](narrow_decorations.md).
The argument does not use a raw interval assertion. For a
last decorating leg we use just a proportional spread from
the two-rail argument, avoiding the quantitative site estimate.

## 1. Statement

Let G be a finite simple graph with no simple cycle of length
\(4,8,16,\ldots\), of order at most the
[one-defect minimum](terminal_comparison.md) N. Let z count
the vertices of degree below three. Specify distinct connected
vertices and let P be a longest simple path between them, of m
edges. Let K be the set of all **ordinary savings**, m minus
the lengths of simple paths with these same ends, including
zero. Write \(k=|K|-1\). For an absolute unevaluated C,
\[
                           m\le C(k+z+1).                    \tag{1}
\]
There is no bound on the number of different components
meeting a given site of P, nor the number of incidences
from a component to a single site. In particular the menu
of any ordinary body below N has positive linear cardinality
at growing maximum. This does not by itself give a consecutive
interval or resolve a finite minimum.

A full component W of \(G-V(P)\) has degree at least three at
all its sites in G. Its feet are the different P vertices
adjacent to W. A proper passage has two distinct feet as ends
and all its internal vertices in W. Its length is at most the
distance along P by longestness. We prove the following more
precise assertion.

> Select different full W and assign to each one of its
> feet, denoted \(x_W\), with all those assigned sites distinct.
> Then the number of selected components is \(O(k)\).

This suffices for (1). The [unit chord count](power_ear_count.md)
pays for all chord ends in \(O(k)\) sites by using one
per left tip and reflecting. Outside the two terminals,
the z possible low sites and the chord ends, assign every
remaining P site to one component touching it. Each used
full component now has a distinct representative. The
nonfull ones number at most z. For any b components,
the number of sites assigned to them is at most
\(4b+O(k)\) by the [tree bound](tree_normalization.md#an-ordinary-terminal-count).
Indeed connect the assigned sites in each component as pendant
leaves by a tree with open interior there. In disjoint groups
of five assigned leaves in one tree, take the first, third and
fifth. Every pair among the three has a strictly shortening
tree route, since the two routes via an intervening leaf
overcount by at least two. The tree result charges the sum
of the numbers of five-groups, irrespective of overlapping
tree paths in each component. This step needs only the
previous grouped result, not (1).

## 2. Keep the assigned foot and every powered tip

Every selected W has a power-priced proper passage, allowing
price two. In fact a one-foot component would violate the
one-defect minimum on adjoining the one foot and pruning a
possible leaf. Merge all feet, keeping just W and its
incidences. A duplicate gives price two. Otherwise this is
a strictly smaller simple graph with at most one bivalent
and minimum degree at least two. A forced dyadic opens to
a power between distinct original feet. Here m is at least
two if there is a proper passage, so there is order slack.

Let \(I_W=[l_W,r_W]\) be the closed P interval spanned by
\(x_W\) and **every** end of **every** power-priced proper
passage in W. Use all the feet in \(I_W\) as retained feet,
including any intermediate nonpowered ones. Denote its length
by S and let s be the greatest saving on a single proper
passage using retained feet. Both depend on W. One has
\(s\ge1\), since a price p equal to its span for a power
passage would close a cycle of length \(2p\).

The remaining feet, outside \(I_W\), can be folded together
on this W at a single new vertex v. Retain all edges in W
and all their incidences to these exterior sites, and no
edges of P in this test. A duplicate or a new dyadic here
would itself supply a power passage between exterior feet,
contrary to the definition of \(I_W\). No simultaneous
fold for different W is being made. A later application
of this observation will use only ordinary sites of W
and the two extremal retained feet, keeping those two sites
as **leaves on fixed end edges**, which cannot create a
cycle. In particular this observation does not assert
safety of putting every retained foot with all its edges
back into the same fold.

Fix a sufficiently small absolute \(\epsilon>0\) to be
specified in §5. Call the records with \(s\ge\epsilon S\)
wide in the following argument. For the others §5 will
produce a different actual rail carrying many private
passages back to P. The roles of the two selections are
separate.

## 3. A cut and a divisor for the wide records

For any nonempty subfamily of wide records take P, their
whole W interiors and the edges of W to the retained feet
only. Write Q for its end-to-end savings set, \(q=|Q|-1\),
\(M=\max Q,\ g=\gcd Q\), and \(g_0=g/\gcd(g,2)\).
These are well defined with \(q\ge1\). All single retained
ear substitutions are allowed, regardless of their other
contacts in the same W.

At a cut between consecutive P sites, every straddling
\(I_W\) has some powered tip on the side opposite \(x_W\).
Choose one such power passage. If it uses \(x_W\), use
[power rails](power_rail_count.md) in the corresponding
orientation. Otherwise link the assigned foot to its first
interior hit on that passage through W. This makes a tripod
with the powered pair and distinct assigned third foot.
According as the powered pair itself crosses the cut or not,
apply the [mixed](mixed_power_tripods.md) or
[same-side](repeated_power_tripods.md) count. Separate the
two possible sides of \(x_W\) throughout. Thus
\[
                      \#\{\text{straddlers}\}=O(q).          \tag{2}
\]
The power passage may be chosen **after** seeing the cut.
This is why an interval larger than the retained hull,
even if it contains other original contacts of W, has not
been used for this argument.

We next prove
\[
                 \#\{\text{records in this subfamily}\}
                           \le C_\epsilon M/g .               \tag{3}
\]
Identify P sites with increasing integer coordinates. For
two passages from different records with strictly interlacing
ends \(a<b<c<d\) and pairs \(a,c\) and \(b,d\), use the
central reversal. The sum of their separate savings minus
the reversal saving is \(2(c-b)\). Consequently
\[
                              c\equiv b\pmod {g_0}.           \tag{4}
\]
This uses strict interlacing only.

### A local coordinate count

Consider records with at least three retained feet, all their
intervals inside a common interval of length H. We claim there
are \(O(1+H/g)\) such records. For any three feet \(a<b<c\)
in a record take a tree through them with those feet pendant
and the open tree in W. If the three arm lengths are
\(u,v,w\) respectively, then the saving on a,c minus those
on a,b and b,c is \(2v\). Thus \(v\ge g/2\) and both adjacent
spans are greater than \(g/2\) by longestness. In particular
any two distinct retained feet of a record are more than
\(g/2\) apart.

If the assigned site is not extreme, use it as the middle
of such a triple. A pair of such middles at distance
less than \(g/2\) is impossible. Indeed the earlier one's right route and
the later one's left route then strictly interlace at these
two middles, so (4) applies. Thus the count here is
\(O(1+H/g)\).

For leftmost assignments x choose two other feet \(y<z\)
to the right. Project \(x,y\) to ordered bins of width
\(g/8\) on the containing interval. There are no loops.
Each projected pair has at most two records. Otherwise
order three starts \(x_i<x_j<x_k\) in the same bin pair.
We have
\[
             x_i<x_j<y_i<z_j,\qquad x_i<x_k<y_i<z_k,
\]
by the two gap lower bounds. Equation (4) gives
\(x_j\equiv x_k\bmod g_0\), impossible. The individual
prices on \(x,y\) play no role in this step.

For records with \(g_0\nmid y-x\) there are no three
pairwise strictly interlacing \(x,y\) chords. In fact for
the order \(x_1<x_2<x_3<y_1<y_2<y_3\), applying (4) to
the three crossings forces \(y_2\equiv x_2\bmod g_0\).
This property persists for strict crossings of bin pairs.
The [Capoyleas–Pach bound](https://www.sciencedirect.com/science/article/pii/009589569290003G)
gives at most four times the bin count in distinct such
pairs. Together with multiplicity two this suffices.

Here is the count for the remaining chords, also useful
below. For **any** family of selected chords from distinct
records with one assigned end each, with the assigned sites
distinct, both ends congruent modulo \(g_0\), and obeying
(4), there are \(O(1+H/g)\) chords in an interval of length
H. Draw the chords on a circle and group them into connected
components by strict crossings and actual shared endpoints.
All endpoints in one component have a common residue by
(4). Thus distinct endpoints in a component lie in distinct
bins. The number of its chords is at most its endpoint count
by the assigned-site condition.

Draw the boundary edges of the convex hull of each such
component's endpoints, taking just one edge for a two-point
hull. Different hulls have no strictly crossing edges. Indeed
two disjoint connected drawings in the disk cannot join
alternating boundary points, as in
[the bin argument](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor).
Projecting to bins creates no strict crossings and no loops.
Nor can an edge from one hull coalesce with an edge from
another. Their physical lengths, as differences in P
coordinates, are multiples of \(g_0\), and would differ
by at most \(g/4\). Equal lengths with both ends in the
same two bins and no shared endpoint give strict interlacing,
already excluded. Thus these projected edges give a simple
noncrossing graph of at most twice the bin count in edges.
The endpoint count summed over the hulls is at most twice
that many. This proves the asserted congruent-end count.
Reflect for rightmost assignments. The local coordinate
count for three or more retained feet follows.

### When only two retained feet remain

Here the interval ends are the two feet, one assigned, and
a power passage is available. Use the same congruent-end
count when their gap is divisible by \(g_0\). For the
remaining records use the
[laminar argument with repeated final tips](repeated_power_rank.md#a-divisor-bound).
We include the details to specify the charge, which is global
in this subfamily.

Orient to have the assigned tip on the left, by handling the
two possible orientations separately. Keep at least a quarter
by coloring all sites independently in two colors and requiring
left tips in the first color, right in the second. The strict
crossing graph of these spans has no triangle by (4).
It is a circle graph: separate ties of right tips in decreasing
left-tip order, without changing any strict crossing or creating
one. Thus it has a
[five-coloring by Kostochka's theorem](https://kostochk.web.illinois.edu/docs/2016/book13-m.pdf#page=2).
This ordering device is only for the crossing graph. Use the
actual positions for all length tests.

In each color take one power passage per record. The closed
spans are disjoint or nested, including nesting at an equal
right end. In the inclusion forest the immediate children
have disjoint closed spans. Their local end-to-end savings
sets add by actual substitutions. The enclosing ear's own
saving cannot be in that sum: the corresponding path would
close to twice its power against that ear, since its open
support is in a different component. This holds also when
an inner passage ends at the same right site. Thus each node
contributes at least one new value over the sum of its
children. Adding over disjoint roots shows that the number
of ears in this color is at most q. These noncongruent
two-foot records therefore cost \(O(q)=O(M/g)\) overall.

### Finishing the normalization

In the remaining records greedily take disjoint closed intervals
in decreasing length. A selected interval of length S accounts
for itself and the intervals it discards, all inside its
threefold enlargement. We have \(S\ge g\) since the power
passage in it saves a positive multiple of g. By the two
local counts at most \(O(S/g)\) records are charged there.
The single savings of size at least \(\epsilon S\) can be
taken simultaneously over the selected intervals. Thus
their S sum to at most \(M/\epsilon\), proving (3).

The [median and residue induction](power_ear_count.md#the-two-halves)
with (2) and (3) gives \(O_\epsilon(k)\) wide records. For
clarity, assume a smallest violation of \(n\le Fq\) on n
records with F sufficiently large compared to the constants
in (2) and (3). Cut at the median assigned site, placing
each of the two halves within one record of half the total.
The cut charge leaves at least \(.48n\) records wholly on
each side. Their savings sets A,B add in Q and have excess
sizes at least \(.48n/F\) individually. Put
\(a=\max A\ge b=\max B\) by exchanging the two. Reduce
their sum modulo a, with stabilizer H. If the projection
of B lies in H, then \(a/|H|\) divides B and
\(q\ge |H|\ge b/(a/|H|)\ge .48n/C_\epsilon\) by (3).
Otherwise Kneser's estimate as in the cited argument gives
\(q\ge (|A|-1)+3(|B|-1)/2\), again a contradiction.
Both the savings and the independence used here are for
the same retained contacts. The possible power witnessing
(2) at a two-foot interval need not be its cheapest option.

## 4. A consequence of narrow service at the actual last edge

We record the form of
[narrow through service](narrow_decorations.md) needed for
the other records. In its setting with maximum b, spread h
and d marked interior sites, there are absolute positive
\(\delta,c\) and an absolute threshold such that when b
exceeds the threshold and \(h+d\le\delta b\), the following
holds. There is an actual bare terminal passage R of length
at least \(b-h\), with at least \(cb\) interior stations
offering genuine power paths to the common apex. The paths
are private off the apex, miss R except at their respective
stations, and each one's **actual final decorating transit**
costs at least \(cb\). A spoke may have a prefix in a
private unused side between its station and that transit.
Such a prefix can separately be replaced by a path of
length at most b to the same decorating joint, preserving
all the indicated privacy.

Here is the check for the stronger last-transit wording.
Use the near-total service path of §2 of that proof.
In a denying sequence \(h+d=o(b)\), take its high stations
with at most one per matching conflict, as in §3 there.
Write t for the selected passage length, \(Q>t/100\) for
one of the supplied actual powers and p now for the
**chosen terminal cost**, not its maximum or a price at
a different contact. If no fixed proportion of stations
has such cost a fixed fraction of b, delete a vanishing
fraction along a diagonal sequence to get \(p=o(t)\)
uniformly on the retained high stations. This is precisely
what the second version of §3 needs: with D the supplying
unused-side maximum or zero, \(Q\le4D^2+p\), and the
shortening modulo H preserves this very last transit at
cost at most \(4HD+p\). The nested-list and bounded-step
argument of §§4–5 is unchanged and gives the same dyadic
contradiction. Neither a maximum price nor terminal omission
was needed in this use of the proof. The short alternative
approach follows by using a through path in that unused side
through the decorating joint and stopping there before its
far pole. Different chosen unused sides have disjoint open
interiors. This proves the stated form by contradiction.

Restore the actual outside label at the final edge of each
chosen spoke. We obtain per station a private menu with
**the same two actual ends** containing the chosen power,
a unit step, and of diameter at least \(c' P_0\), where
\(P_0\) is its maximum and \(c'>0\) is absolute.

Indeed the last decoration has one or two incidences at
each terminal by the one-defect comparison. Remove the
apex and use the inward neighbor of the prescribed final
edge as the exit. By the
[fixed-exit argument](pendant_unit.md#a-unit-change-with-one-fixed-exit)
there is a unit step for this particular final incidence
unless that incidence permits only the price two, excluded
for large b. In detail the base is
retained when it has two incidences and otherwise pruned.
Should its inward neighbor then have degree one, prune it
as well. The nontrivial case leaves distinct roots of
degree at least two and at most one additional bivalent,
as in that argument, so [the unit theorem](spare_unit.md)
applies. Restore the fixed initial leads and the prescribed
last edge. Let P be the maximum terminal price at this
exit and h' the diameter. In the graph before restoring
the at most three fixed edges, the terminal through core has
at most one internal bivalent. Indeed every component off
that core attaches at a single joint and must contain the
sole possible spare, or its joint comparison would violate
N. Thus at most one joint can acquire a loss, charged to
that same spare instead of counting the spare on the core.
Apply the [undecorated spread inequality](folded_spread.md#3-a-free-split-and-its-leads)
to this through core. It gives \(P-3\le96h'+9\).
In particular \(P\ge cb\) gives \(h'\ge P/200\)
eventually. Only the elementary auxiliary inequality of
that proof, not its conclusion about particular types of
restoration, enters here.

For the whole spoke allow those prices at its original
prefix of length u and at the shorter of that prefix and
the approach of length at most b. The new maximum is
\(P_0=u+P\), and the diameter is at least
\(P/200+\max(0,u-b)\). This is at least \(c' P_0\) uniformly
by \(P\ge cb\). The unit step and the original power both
remain available. The two prefix choices miss all other
chosen supports and every part of R except their own
station. Only one realization of each spoke is ever used.

## 5. Narrow records and a safe joint fold

Consider \(s<\epsilon S\), so \(S>1/\epsilon\). We will
replace the P portion from \(l=l_W\) to \(r=r_W\)
through W and obtain \(\Omega(S)\) separate private arms
as in §4. Their starts are distinct internal sites of
this replacement. Their other ends are original P sites
outside the **open** interval \((l,r)\). Either endpoint
is permitted. There are no other meetings with P outside
the replaced interval, or with the replacement.

Take a longest proper l,r passage R in W of length b.
We have \(S-s\le b\le S\). Use coordinates \(0,\ldots,b\)
along R. We retain its edges and selected chords and off-R
components in W. Ordinary P edges are never included in
this local test. A bypass is a chord or a path with two
ends on R, no other R sites, and open interior in W off R.
Each bypass has saving between zero and s against its R
span. Indeed it can be substituted on R, which is longest
among the proper passages, and every resulting passage has
price at least \(S-s\). If two bypasses use different
open components, counting chords separately, and interlace
strictly, twice their overlap is at most their summed savings,
by reversing the middle on R. In particular their overlap
is at most s.

First omit components off R in W seeing an old P site
strictly between l and r. Omit also all ordinary incidences
to such interior P sites. Only \(s+1\) internal R sites at
most can lose an incidence this way. To see this, use
[the contact estimate](terminal_difference_measure.md#a-fixed-fraction-on-the-hull-of-any-full-component).
An approach from such a label j to internal index i on
R with length w and otherwise off R satisfies
\[
                  w\le j-l-i\le S-b-w .
\]
These follow from the proper passages to l and to r.
Choose the smallest available label per index. Approaches
from different chosen labels are disjoint off their ends,
since at a meeting the smaller label could be used at
the other index by joining and simplifying. Between two
different labels the ear formed by those approaches and
the R segment then shows that \(j-l-i\) increases strictly
in label order. The values are distinct also at different
indices assigned one label. This bounds all affected indices.

We must control the two old **extreme** feet as well.
Folding the exterior contacts while retaining all incidences
of both old extrema need not be safe, since a new cycle
might use an extremum internally. Here is the restriction
that avoids this problem. Fix a small absolute
\(\alpha>0\), then take \(\epsilon\) sufficiently small
in terms of \(\alpha\) and §4. Test bypasses in the original
R system, before any omissions. For the two rules below
the other end of the bypass must be **internal** to R.

* If no bypass from l or from r reaches a site at distance
  at least \(\alpha S\) from that end, use all of R, with
  both ends leaves at their indicated single R edges.
  Discard all other contacts at l,r, dropping each off-R
  component touching either, and mark any affected internal
  R sites. Such sites lie in the first or last \(\alpha S\)
  edges. A component meeting just l,r and no internal site
  can also be dropped. Fold only the original exterior
  labels at v.
* Otherwise reflect as necessary for a bypass from l to
  internal index p with \(p\ge\alpha S\). Use the prefix
  \([0,p]\) of R. Keep l as a **leaf** on its first R edge.
  Its other retained incidences will go to v, so that v
  represents l together with the exterior labels. We specify
  which parts to drop before making this fold.

In the prefix case discard the component of the selected
bypass, or just the bypass if a chord. There are at most
\(3s\) of its contacts strictly inside the prefix. Indeed
the prefix and this bypass are internally disjoint l,p
paths of summed length at least \(2p-s\). The maximum
l,p length in their graph together with that component
and its incidences to the prefix is p: any improvement
would extend by the fixed suffix to a longer proper l,r
passage. Every further internal contact from the component
to the prefix can reach the open bypass at a first hit
inside the component. These are rung contacts, so the
[rail contact bound](rail_spread.md#counting-contacts-without-an-order-assumption)
gives the asserted estimate. No disjointness of approaches
in this argument is assumed.

Drop every other off-R component meeting R strictly beyond p,
as well as chords to those sites. Any affected index i
strictly inside the prefix satisfies \(p-i\le s\), by the
interlacing of an i-to-beyond-p bypass with the selected
one. This uses the different-component condition. The site
p itself is a terminal, with no degree condition. Mark the
affected internal indices and the previous losses from the
old interior P labels. Keep all other internal stars,
including the original exterior incidences and the remaining
incidences to l redirected to v. The initial R edge at l
is **not** redirected or duplicated.

The resulting local graph in either case is simple and
dyadic-free. Apart from leaf ends, it lies in the fold of
a subgraph on W with exterior contacts or with exterior
contacts and one old extremum. A duplicate or a dyadic
from that merger would open between two distinct labels.
At least one would be exterior, since just one old extremum
was included in the merger. Its open interior is in W,
so this contradicts the definition of \(I_W\). This
argument also excludes any accidental use of an interior
P site in a comparison. At most two sites besides W and
the possible new vertex v have been kept, so all these
comparisons are strictly below N.

Delete v temporarily, or use the local graph as is if v
is absent. Retain the through core between the indicated
ends. All its terminal prices lie between \(b'-s\) and
\(b'\), where \(b'=b\) or p: they extend by the unused
suffix, if any, to a proper l,r passage. The retained R
portion witnesses the maximum. All marked sites are on
this portion. At every other internal bivalent of the
core take a direct edge to v or one entire hanging part
with its incidences to the joint and v. Every hanging
part is at one joint and contains no mark. Such a part
cannot miss v by the smaller one-defect comparison,
even when pruning a possible joint leaf. Thus these
are the data of §4, with the same order qualification.
If there is no apex, no restoration is required and
one may use an isolated apex for this test. All open
arms are private off the common vertex.

The marks cost at most \(s+1+2\alpha S+2\) for the
whole-R test, or \(5s+4\) for the prefix. Choose
\(\alpha\) so \(2\alpha\ll\delta\) of §4, then choose
\(\epsilon\ll\alpha\delta\). Since \(S>1/\epsilon\),
the spread plus these counts is at most \(\delta b'\),
and \(b'\ge\min(1-\epsilon,\alpha)S\) exceeds the
required threshold. Section 4 therefore certifies
\(\Omega(S)\) arms of its stated kind. In particular the
case without a usable apex cannot actually occur.
Extend the selected through path by the untouched R suffix
in the prefix case. Every supported choice avoids the
open suffix by construction. Unfolding the final edges
reaches true labels, possibly the initial leaf l itself
in the prefix case, with no path using its fixed first
edge as a spoke. This proves the replacement assertion.

## 6. Charging all the new arms on one genuine path

Take a maximal disjoint family of **closed** narrow intervals
greedily in decreasing length. As the assigned sites are
distinct, the total number of narrow records is at most
four times the sum of the selected S, by the same threefold
enlargement, now in ordinary coordinates. Make the choices of
§5 separately on all selected intervals, but do not yet install
any replacement. Independently select each interval with
probability one half. Keep the arms of selected intervals
whose true targets are not strictly inside another selected
interval. A target is never strictly inside its own interval
and belongs to at most one other. Thus every arm is kept
with probability at least a quarter. Fix a choice retaining
\(\Omega(\sum S)\) arms.

Make the selected replacements in P. This gives a genuine
simple path \(P'\) in G with the original prescribed ends,
using different open components on its disjoint intervals.
Every kept arm is a system of paths between two different
sites on \(P'\). Its assigned site is in an open replacement
and is distinct from every other such station. Its other
site is still present by the selection of targets. The open
support misses \(P'\), and different arms have disjoint
open supports and share no edge. Their real endpoints may
repeat at the targets. Retain at least half in one orientation,
so that after possible reflection the left tips are all
distinct.

We recall why the [ordinary power ear count](power_ear_count.md)
applies with a fixed positive **relative diameter**, even
though \(P'\) need not be longest. On any path with such
arms of §4, let \(q'\) be the number of attainable lengths
minus one in this union. Every crossing subfamily at a
cut has size \(O(q'+1)\) by
[the power rail theorem](power_rail_count.md), using the
specified actual powers. Any nonempty subsystem has a
unit step among its actual savings relative to the path:
replace just one ear using its two consecutive choices.
Thus its difference gcd is one and its count has positive
excess over one.

On a span of length L with price maximum \(P_0\) and
diameter at least \(c'P_0\), some choice differs from
L in absolute value by at least
\(\min(1/2,c'/4)L\). Use the bound \(P_0<L/2\) directly,
and otherwise take one of the extremes. Take disjoint
closed spans greedily in decreasing order. At most \(4L\)
left tips are charged per retained span. All its selected
positive changes can be made together over those spans,
and independently all its selected negative changes can
be made together. Therefore the diameter of the whole
ordinary menu is at least a fixed positive multiple of
the number of arms, in every subsystem. No sign condition
on individual changes is needed.

Translate local savings to minimum zero. On splitting into
disjoint sides, a translate of their sum is still available,
and both widths and difference gcds are preserved. The
median and residue induction of §3 therefore applies
unchanged, just as in [short changes](short_path_changes.md#1-bounded-changes-at-distinct-positions).
It bounds the number of retained arms by \(O(q')\).
But these are paths in G between the original terminals,
so \(q'\le k\). This bounds all narrow records by \(O(k)\).
Together with §3 and the first reduction it proves (1).

## Scope

All constants in the proof are absolute but have not been
evaluated. The local reductions use the earlier graph-theoretic
and additive arguments. The [local checks](check_linear_terminal_unbounded.py)
and [receipt](check_linear_terminal_unbounded.txt) test the bin
multiplicity, contacts of weighted prefix bypasses, the final
diameter calculation and the nonconstant nested gains in the
service argument. They do not replace those proofs.
The signed identities in the
rail tests and divisibility calculation do not assert paths
of those signed prices. No new formal verification, numerical
graph-order ceiling, or proof of the unrestricted conjecture
is claimed.

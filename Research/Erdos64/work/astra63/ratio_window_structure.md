# Serving the retained windows under a ratio bound

30 December 2026 UTC. Local graph argument for
[the ratio-window test](ratio_windows.md#4-selecting-a-level-and-paying-for-the-actual-stations).
All changes of traversal made here keep the maximizing bare
length. We use the actual original rail P in each fine window
for the long-return matching comparisons. Write
\(H=H_i,\ h=|H|,\ r=D_i\) at this fine level, and \(H_-\)
for the preceding labels. Only the windows retained in §4
of the cited test are used. A fine window's through graph F
consists entirely of bare edges. The order of its rail is
\(J=\lceil r^3\rceil\). Each nonrail incidence at a deleted
rail label has been separated from that label's rail copy.
Recall the classifications below.

* Each window is exact, or has gcd \(g>G\), or has a **stable**
  gcd \(3\le g\le G\) which is also its parent's gcd. Set
  \(q=2^{\nu_2(g)}\) on a stable window.
* In a stable window there is **no** passage with an
  off-passage arm of power c satisfying \(q\mid2c\)
  consisting of a bare prefix in F followed by one direct
  slot to \(H_-\). These are the old offers of
  [the preceding calculation](ratio_windows.md#3-eliminating-a-direct-offer-to-an-older-label).
* Every new cut site belongs to one preceding window's
  through graph. Each edge to a new cut site, when it is
  separated as an external incidence, is a **bare edge** of
  that preceding through graph. An old label may have
  arbitrary actual slots.
* Outside the damaged sites in F each interior bare
  bivalent has a direct label slot or a full private
  restoration hanging just there with all its label
  incidences. All missing interior stars have been
  included among the damage. The total damage and h
  are at most \(O(m/r^{c'})\) for a fixed \(c'>0\).
  This includes every occurrence on P of a label in H.
  The smaller scales satisfy
  \(\log L'=o(\log L)\), \(\log L=o(\log r)\),
  and \(\log\log m=o(\log L')\).

The outcome will have actual powered arms at all but
\[
                 O(m\log(2G)/G)+o(m)                          \tag{1}
\]
sites of the retained rails, with absolute leading constant.
The supports of different arms are private except for labels
and possible pairs using one omitted branch. Within every
such pair the two negative images are different. Some
auxiliary labels Y on the original rail will be used,
of total number at most \(m/(L')^{c''}\) for fixed
\(c''>0\). They have only bounded power offers, with
bound allowed to depend on G. A station arm ending at H
uses a bare prefix of at most \(4L^2\) followed by just
one direct slot or one whole three-contact restoration as
in [the three-contact bill](three_contact_bill.md#4-particular-use-with-hanging-arms).

## 1. Sparse exceptional sites and clean expansions

At each eligible interior bivalent choose one restoration.
An unsuccessful individual fold gives a genuine H-to-H power
path avoiding H internally, possibly length two from a duplicate.
These losses number \(O(h\log m)\) by
[fixed-power projection](direct_split.md#two-elementary-counts).
Every such opening uses actual edges in the body of
polynomially bounded path lengths. At a successful fold
there are at most two incidences at either end. If there
is a logical vertex in the open restoration there are two
different exterior label sites, one edge to each, by
original 3-connectivity as in
[three-contact compression](three_contact_bill.md).
Otherwise the restoration is a direct slot. It may be
classified as D, W or T as in
[the clean lemma](direct_window_powers.md#1-a-clean-piece).
In particular T is always a direct slot to an **old** label.
The restoration gives a real power arm at that bivalent
by identification of its two terminals. One records the
label actually reached, without equating different labels
in any eventual service test.

Root the reduced series, parallel and rigid decomposition
at the two window ends. Every subexpansion is a through
piece with all original interior bare stars. In addition
to original damage and individual failures make the following
sparse exceptions. Their number in total will be at most
\(O_G((h+1)\log^{O(1)}m)+O(m/r^{c'})\).
In particular any fixed power of L times their number is
\(o(m)\).

### 1a. Failed interior folds

For every expansion with no original damage or individual
failures internally, fold the restorations of its internal
bivalents to one common vertex, using **no** restoration
at either pole. An external incidence reaching a pole
which itself belongs to H is kept separate from the
bare pole for this test. We can make a sparse additional
set of marks so every expansion with mark-free interior
has a successful test.

Indeed take the inclusion-minimal failed expansions.
A unit edge cannot fail. Their open interiors are mutually
disjoint and no pole of one lies in the open interior of
another, by the decomposition. On translating a failure
back to the original graph one must avoid a repeated
real vertex of H if an original pole was itself a label.
Here are details which also pay for repeated poles.
Take a maximal disjoint matching of pole pairs among
the failures with neither pole in H. Their opening paths
give \(O(h\log m)\) by projection, since they are disjoint
off H. Adjoin these matched poles to H to get a set Z
hitting every pole pair. None of the new sites lies in
any tested open interior.


For every remaining failure with exactly one pole in Z, fold
that pole **together** with H, keeping the other pole x.
The original failed expansion supplied at least two
incidences to H from its restorations. With the merged
pole the new apex has at least three incidences. A duplicate
gives a two-edge opening between different real labels.
Otherwise all sites except possibly x are full. Prune x
if a leaf, losing at most one degree. The one-defect
comparison forces a dyadic, necessarily opening at the
merged apex since no old cycle is dyadic. Thus keeping one
failure per distinct x charges \(O(|Z|\log m)\) such sites
by projection. Adjoin all these x to Z. We may now omit
both poles of every minimal failure and identify all its
boundary contacts including the poles to one apex. Discard
a possible direct edge between the poles first. There is
a nonempty open interior containing the failed incidences.
Every open component has all its internal degrees restored,
and the one-defect comparison, or a duplicate, again gives
a power opening. The original graph has no duplicated
real edge or dyadic returning to one real label.
The openings are now private off the enlarged Z. There
are \(O((1+h)\log^3 m)\) minimal failures altogether.
Mark one **interior** site of each. Descendants with an
internal mark need not be tested again. Every failed
expansion contains one of the minimal failures and
therefore contains an interior mark.

### 1b. Local consequences of a common fold

Some small configurations below use several clean expansions
together, without having their common parent clean.
Fix a sufficiently large bound depending on G for the number
of bare vertices needed in any indicated local test. Allow
a chosen restoration at each of the included original bare
bivalents. Mark a maximal family of disjoint failures
of the common fold on such configurations disjoint from
all the preceding marks. Include **every** bare site of
each selected configuration as a mark. Their number is
\(O_G(h\log m)\), since distinct bare supports have private
restorations off H. Thus any subsequent marked-free use
with this bare size bound is a legitimate common fold.
The order slack for the bounded fresh comparisons of
[short strands](unbounded_group_strands.md) comes from the
other windows. The same principle covers a local path
through several expansions with clipped power arms: include
all bare prefixes in the test, with the original restoration
at each last bivalent. We never count a large restoration's
order as its number of marked sites.

### 1c. New direct exits in an inner parallel factor

In stable windows with \(q\ge16\) we require one further
deletion of marks. Call an exact parallel factor vulnerable
if its length is below \(q/2\) and some interior bivalent
d has chosen D to a new label y in \(H-H_-\). Mark one
interior site per inclusion-minimal such factor. It suffices
to consider factors with mark-free interiors. These marks
number \(O(h)\). The following argument is in the parent
through graph, **before** y was deleted.

First, if the length is l, a passage through d and the
other full alternative give, from either specified pole to d,
two path lengths differing by \(2a\) for some \(0<a<l\).
Indeed use either the direct portion of that passage or
the opposite alternative followed by its reverse remainder.
These are genuine paths in the factor. Their difference
is nonzero modulo q.

Keep in the parent just its original rail and the through
graphs of all the fine windows under consideration. Call
the resulting graph A. It is a through piece. No new
label y is an interior site or a pole of a vulnerable
factor. A retained y on the rail has no nonrail
incidences in the fine graph. A parallel pole has at
least two incidences in the factor and at most one
of these can lie on the traversing rail, even if the
factor was not chosen. A label off the rail is absent
from A.

Suppose two different minimal factors use this y.
Their open interiors are disjoint and they cannot have
the same two poles. Indeed different child links of
a series or rigid node have different pairs of ends.
At a parallel node each child with further descendants
is series or rigid, in which no descendant can retain
both outer ends. Different fine windows are disjoint.
Name the two interior D sites \(d_1,d_2\) and the
terminals of A s,t. The edges \(d_i y\) can be restored
separately or together in the preceding through graph.

If \(A-y\) has disjoint approaches from s,t to \(d_1,d_2\),
trim each at the first hit of its own factor. Neither
approach uses the open interior of the other factor
since that would consume both its poles. Among all
pairs of disjoint approaches to the two pole sets
missing both open factors, choose minimum combined
length, allowing either assignment. Each approach
ends at its first pole of the target factor. For
**at least one** factor its other pole is free
of the opposite approach. Indeed if both were
occupied, swap the assignments and truncate the
approaches at the opposite poles. At least one
shortens since the two pole pairs differ.
Vary the path from the assigned pole to the D
site in a factor with its other pole free. Use an
ordinary direct portion from the second pole set
to its own D site, avoiding its other pole.
Connect through y. This gives two simple terminal
paths with lengths incongruent modulo q, impossible.

It remains that these approaches in \(A-y\)
do not exist. This requires y on the rail: A becomes
2-connected on adjoining the terminal edge, and in
a linkage from both terminal sites this extra edge
cannot be needed. If y is itself a terminal, take
a shortest approach from the other terminal to the
first pole of one factor, avoiding y. Such access
exists by a through passage containing the target.
Vary as before, finishing by the D edge to y.
Otherwise a single site z separates both targets
from both terminals in \(A-y\), by vertex Menger
allowing endpoint cuts. Each site of \(A-y\) can
be reached from at least one terminal there by
truncating a through passage. Take a factor whose
interior misses z. Its open interior and both
poles except possibly z are on the cut-off side:
they can reach its D site without z, as the factor
itself is 2-connected. Take disjoint approaches in
A from s,t to z,y. Trivial approaches are allowed
here as well. They cannot enter the cut-off side
before their ends. Extend from z toward this D
site in \(A-y\), stopping at the first hit of its
factor, possibly z itself. The other pole is free,
so the two variations followed by the D edge to y
again contradict the inherited congruence. This
handles also a shared pole of the two factors.

Each new y belongs to a single parent window,
so there is at most one minimal factor per y.
Every vulnerable mark-free factor from before
the deletion contains one of the newly marked
ones. This proves the claim.

## 2. Clean structure at a stable modulus

We use the above marks throughout. A clean expansion here
means that it has no **interior** mark. Its two poles may
have missing exterior incidences. If \(q\le8\), no undamaged
internal bivalent can be T. Its own power would be at least
four and hence eligible at an old label, on a through
passage containing that site. Thus every clean expansion
is a path of length at most three by
[short strands](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path).
In particular this includes the case of odd g.

For \(q\ge16\), every clean expansion is exact, of bounded
length depending on G. To see this, repeat
[the clean proof](direct_window_powers.md#1-a-clean-piece).
The only uses of the no-offer assumption there are on
power arms in exact child expansions of length at least
five and on the D or T powers where indicated in smaller
children. At a bivalent any noneligible D price is one,
and every T is to an old label. In an unused parallel
side, the common through length l is below \(q/2\) by
the deepest-violation order of the proof. A high power
at least \(q/2\) ending in a D to a new label would require
the bare approach to have length at least \(q/2-1\).
In this exact side there is a single incidence at each
pole. Its top series list consists of edges and exact
parallel factors. An interior bivalent outside all those
parallel factors is a joint of successive edges. A simple
prefix from the near pole to that joint avoiding the far
pole has length at most \(l-1\), since the joint separates
the two poles and all completed factors are exact.
A bivalent strictly inside such a factor would give
a vulnerable factor of §1c. The prefix issue is exactly
[the distinction in label valuation](label_valuation.md#3-the-high-valuation-case-and-the-localization-of-spare-arms).
Thus every used internal power is at most \(q/4\). All
the old-offer exclusions are on actual passages in the
whole fine window by extension through the ancestors.
The cyclic proof gives exactness. On an exact expansion
of length l at least five use both placements on a path.
The conflicting pairs cost at most one image each and
different groups cannot collide. Thus
\(3(l-1)/2\le l+q+1\), a fixed bound on l.

We will also use the following consequences for a **path
in a rigid skeleton** of a stable window. Its traversed
links, when clean, have the lengths and internal arm
bounds just proved. A hole is a link with an interior mark.

* For \(q\ge16\), every internal band link which is not a
  hole has exact length at least \(q/2\) and excess at least
  \(5/2\) in the placement count of the clean proof. There
  cannot be a simple chain of twenty such internal links
  with no marked skeleton vertex on it. In fact the selected
  passages together have length at least \(10q\). The
  internal placements from each link number at least
  \(3(l-1)/2\). This exceeds the capacity of their combined
  path, namely its length plus \(q+1\). The common-fold
  use is legitimate by §1b with a sufficiently large fixed
  bound: all twenty links have bounded selected length and
  the bare prefixes of their used powers are bounded by
  \(q/4\). In two successive middle bands without holes or
  marks including their incident links and their endpoints,
  join the seam ends by an internal path in each band.
  Both paths have fewer than twenty links, and give a
  cycle of length at least q. Their two or more internal
  links have combined excess at least five. The two seam
  links lose at most four in all by the short-link count
  of the same clean proof. Again §1b gives a genuine
  contradiction. Interior marks of expanded links are
  never allowed in these tests.


* For \(q\le8\) every clean link is a literal path of
  length at most three. Here and below a stretched link
  means length two or three. At an unmarked skeleton
  vertex at most two clean stretches can meet, by the
  [three-neighbor rule](unbounded_group_strands.md#three-elementary-rules)
  applied to their first bivalents. For this test the far
  poles need not be included. Each clean internal band
  link has length two if \(g=4\), or three if \(g=3,6\).
  Otherwise an internal link must be a hole. As in the
  [short strand argument](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path)
  an unaffected middle band (no marks or holes, including
  the incident links and adjacent bands) must consist of
  two vertices with one internal rung. Indeed lengths
  three cannot meet, and in the length-two case a path on
  t vertices needs \(t+2\) exterior incidences. A cycle
  needs t, hence has length three or four before expansion.
  A four-cycle gives an octagon. A triangle yields an
  impermissible change of two between different entrance
  and exit sites, with fixed outside approaches. The four
  available exterior incidences are precisely the two
  neighboring seams.
* In a consecutive list of such middle bands the two
  links on any intervening seam have equal lengths. Compare
  the two-rung detour through the other seam link, using
  \(g\mid2l\) on the common rung length l. The alternative
  prefixes and suffixes can be fixed in the respective
  exterior shores. Equality follows since allowed lengths
  lie between one and three. With length-three rungs the
  seams cannot have length three by the common-end rule,
  and a unit seam gives an octagon. Consecutive length-two
  seams violate the three-neighbor rule. With length-two
  rungs a length-two seam gives an octagon and two adjacent
  unit seams give an octagon using the two outer rungs.
  Two adjacent length-three seams violate the three-neighbor
  rule. We check that a length-three seam adjacent to a
  unit seam is impossible too.

For that last check, on either rail at the three-seam write
the segment \(u,a,b,v\). The adjacent rung at u has a single
internal bivalent e. At least one of a,b is D. If a is D,
e is W by the common-neighbor rule. If b were W, a would
have W contacts at distances one and two on disjoint arms,
impossible by the [additional theta test](unbounded_group_strands.md#an-additional-theta-test).
The same proof from v shows that both a,b are D. Apply it
on both rails. At the end abutting the unit seam the two
near D sites, one on each rail, are at the ends of a
six-step path: go to the end of this seam, across the
unit seam on one rail, along the next rung, back on the
other rail and out to the other D. This closes an octagon.
All these D,W arguments use bounded bare configurations
and their restorations, so §1b applies.

It follows that in a traversed rigid occurrence having k
hole links and a local marks (marks on interior skeleton
vertices of that occurrence), the number of bands is
\(O_G(k+a+1)\). Exempt the two end bands and a bounded
number around each affected band. At high q each band
contributes only a bounded number of consecutive selected
clean internal links at a time, even in an affected band,
as soon as holes and marked vertices are paid. Thus the
number of selected vertices is \(O_G(k+a+1)\) at high q.
At low q the same bound holds **except** for selected
vertices with a clean incident link to a real terminal
of this occurrence. Indeed a visited unmarked skeleton
vertex needs such a link, a hole or a seam incidence
because at most two of its clean internal links can meet
there. The two real terminals themselves cost just two.

## 3. Paying for sparse long bypasses and repeated tips

Here is a useful observation on a family of proper P
returns arising in the decomposition. Suppose they have
mutually disjoint open supports, and spans at least M
where \(M=L\) or \(L'\). For the applications each support
is an unused expansion at a parallel decision or a link
between two visited sites of a rigid skeleton, together
with its internal restorations. Take a maximal matching
of the tip pairs. Its size is at most \(k(M)\) by the
ratio hypothesis. Its tips form a cover Y of the pairs.
Use the original P for the comparison. Ignoring positions
in Y and all labels and damaged sites as starts, each
unpaid incident position x has a return in this family to
a member y of Y.

Suppose first the unused expansion has maximum at least
three. A path has at least two internal bivalents, and
a nonpath at least three by the
[fixed-pair step](fixed_two_spare_step.md) applied to
a block in its chain, since g exceeds two or the window
is exact. The open expansion misses P and contains no
original damage apart from any missing restorations
already charged in §1. For clarity one may always use
the original restoration at an off-P bivalent even if
an individual fold failed. The failure is itself available
for the payment. No off-P site in F lost a bare incidence
without access to a full restoration. Fold y together
with H in that unused expansion, retaining x. At least
two label incidences and at least one at y give a full
merged vertex. Just as in §1a there is a power opening
between different members of \(Y\cup H\). Taking one
record per distinct x uses disjoint supports off
\(Y\cup H\), so this loses only
\(O((|Y|+h)\log m)\) such positions. No claim that
the powers occur at a common price is required.


Otherwise an unused expansion supplies a direct power one
or two to y. If needed it is taken literally as a station
arm. The single-edge option is not a rail edge since the
span is long. There is no need to identify a real label
in this arm. Distinct unused expansions supplying arms
have disjoint open interiors and they avoid all other
sites of P.

Apply this observation at \(M=L'\) to the following
returns simultaneously.

1. For every traversed parallel decision with selected
   length at least \(L'\), choose one unused alternative.
2. At stable rigid occurrences take the omitted clean
   links to the real terminals from visited skeleton
   sites when their P span is at least \(L'\), except
   on occurrences to be treated as stationary in §5.
   It is enough to choose such links on the occurrences
   outside the stationary parts. In this choice a clean
   link refers to §2. For the first case there is no
   need for cleanness of the unused side.

These are all off-traversal expansions in the original
rooted tree, and their open parts are disjoint. Mark the
cover sites as unserved and put them in Y. The other
stations considered here are assigned power arms or are
charged by the observation. We will not apply the sparse
mark counts of §2 anew with Y. Estimates on long expansions
and small ones are kept separate. If an assigned endpoint
belongs to an excluded window it can just be dropped.

In particular \(Y\cap H\) is empty. A cut site of H
retained on P has only P incidences in F, and every
return tip used here has an extra incidence. The same
applies to \(Y_0\) in §5. More generally **no visited
vertex of a traversed rigid skeleton** can be in H,
including either of its real poles. An interior vertex
has at least three incident links. A pole has at least
two in that expansion and uses only one of them on P.
Unvisited bare vertices of F are outside H as well.
These observations refer to H, not to all additional
marks made for the decomposition.

## 4. Small parallel decisions and the large-gcd count

The following argument applies to the original maximizing
traversal, with possible reselection **inside small
expansions only**. At an internal bivalent on the traversal
outside the exceptions use its own power arm. We also
supply every remaining parallel pole on the traversal
with the losses specified below. At an available joint
take only one source. We can ignore earlier assignments
whenever they are not needed.

Work first at the maximal traversed parallel decisions of
length below \(L'\), taking their full expansions. They
are disjoint except possibly for poles. Drop those with
an interior mark, charging at most \(O(L')\) positions
per such mark. Also omit their outer poles as potential
station starts if those sites are marked. On a clean
such expansion use its successful fold from §1a.
For exact expansions take the
[full-sign choice](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign)
recursively. For variable expansions in the high-gcd
windows retain the maximizing passages with the
[variable-collision correction](unbounded_window_moduli.md#2-near-total-power-service-when-the-gcd-grows).
A clean parallel expansion in a stable window is exact
by §2. This covers all its internal sites up to the
losses (1), and offers either pole as well if productive.
One may arrange the sign at the outer poles in the
exact case by the same choice of alternative. Any
unproductive decision or variable conflict at the root
is included in the estimates below. Every powered
prefix needed here costs at most \(4(L')^2\).

For the high-gcd windows, we include details of the
count of the other rigid vertices and unproductive
parallel decisions because the full windows need
not have a common fold. For an exact window there
are no rigid decisions and no unproductive parallel
decisions. Every variable window of maximum t
and \(g>G\) has \(O(t/g)\) traversed rigid skeleton
links and \(O(t/g)\) traversed parallel decisions
with unused maximum one or two **and no other unused
alternative used for service**. In the latter count
it suffices to include decisions having even one
such short alternative. The assertion follows from
[the selected-tree proof](large_gcd_service.md#the-selected-tree),
with the following checks.


Use the inclusion tree of traversed variable nonseries
occurrences. Each has length at least g, the leaves are
disjoint in edges and branching counts have total
\(O(t/g)\). At a unary step a parallel node can now have
zero advance when its whole selected child is rigid.
This is harmless. Successive **parallel** nodes down a
unary run still have strictly decreasing lengths: with
no intervening rigid node there is an intervening genuine
series with another positive step, and a rigid passage
itself uses at least two links. A parallel node with a
short unused alternative has length one or two modulo g,
and is variable by simplicity or square exclusion.
Every three such nodes down a run spend at least \(g-1\)
between first and last. Their total count is \(O(t/g)\).
The [rigid unary calculation](large_gcd_service.md#a-rigid-unary-step)
used only the skeleton, congruence and maximizing choices.
It still forces any rigid unary advance below \(g/2\)
to have a single internal link of length divisible by g.
Those particular link lengths still decrease strictly
along each run since the later rigid node itself has a
strictly shorter continuing link than its passage. Thus
the rigid count is \(O(t/g)\), and the
[band-seam count](large_gcd_service.md#how-many-links-can-one-rigid-passage-use)
gives \(O(t/g)\) traversed links. In the summation there,
each counted link with a variable descendant spends
one outgoing tree edge **at a rigid node**, so extra
unary parallel nodes cause no loss.

All variable negative ties that must be settled in the
small, clean folds cost \(O(t\log(2g)/g)\), by disjointness
at each fixed length which is a difference of powers,
as in [the high-modulus argument](unbounded_window_moduli.md#2-near-total-power-service-when-the-gcd-grows).
This completes the large-gcd and exact cases. The only
possible unserved positions beyond the stated losses
in stable windows are now skeleton sites in traversed
rigid occurrences and the window ends. Indeed every
incidence missed by a through path occurs first at
a rigid or parallel decision in its expansion tree,
since a series operation omits no link.

## 5. Dirty rigid occurrences on a stable window

All rigid nodes on a stable window have interior marks,
since a clean expansion is exact. Retain all nodes with
interior marks, whether or not visited. A local mark
means a marked vertex introduced at that node, not a
recount at its descendant poles. Write a for the total
mark count including all of §1 in the stable windows.
In this forest a branching node or one with a local
mark costs its number of marked child links plus one.
Their total cost is \(O(a)\) by the rooted-tree count.
The number of remaining unary nodes whose only marked
child is unvisited but which are themselves traversed
is \(O(a)\) as well, since each drops a disjoint
subtree with a mark.

By §2 each such special rigid occurrence with k marked
children and j local marks costs at most
\(O_G(k+j+1+L')\) unserved sites. At low q use §3 for
the possible extra clean links from real terminals to
visited sites. The selected terminal links reach at
most two visited neighbors, and omitted links of span
less than \(L'\) have their visited endpoint within
\(L'\) positions of a terminal. Longer omitted links
are included in §3. At high q no such extra provision
is needed. Thus special rigid occurrences lose at most
\(O_G((1+L')a)=o(m)\) positions besides §3.

Consider a remaining traversed unary rigid node with
selected marked child link f. The interval of f on the
old rail is positive. Those with f length at most L
number \(O((1+L)a)\), since down the ancestor list of
each individual mark the selected f lengths decrease
strictly from one such rigid node to the next.
These, too, can be paid at the indicated
\(O_G(1+L')\) cost each. Recall that \(aLL'=o(m)\).
In particular no fresh marking cost proportional to
the number of §3 cover sites was introduced here.

At the other nodes f has length greater than L. It
has a proper P bypass of span at least L whose two tips
lie in the closed advance intervals between the outer
node's poles and the matching ends of f, one on each
side. To see this take a route in the skeleton between
the ends of f missing f and the marker. The opened
skeleton remains connected on deleting one link.
Take consecutive visits to the selected skeleton path
on opposite sides of f. The intervening linkage uses
only unselected links and sites off the selected path.
This gives the stated proper return. Its open support
is disjoint from such choices at other traversed rigid
nodes, since the latter choices use only nontraversed
branches in their own skeletons.


When neither end of f is an outer pole, both advances
are positive. The two advance intervals of all such
nodes have disjoint edge sets, as descendants are
inside f or disjoint. More precisely this applies to
the nodes in question: all further traversed rigid
nodes with marks below a unary node lie in its sole
marked child. Thus every tip of the bypasses is used
at most twice. Greedy matching and (1) of the
[ratio test](ratio_windows.md#1-scope-and-conclusion)
give \(O(k(L))\) such nodes, hence
\(O_G((1+L')k(L))=o(m)\) further losses by the same
bound as before.

### One stationary pole

Suppose f and its parent have one common pole y.
The other terminal of the parent is v and the other
end of f is u. They are different since the opened
rigid skeleton has no edge parallel to its marker.
The bypass just constructed has y as one endpoint
and its other endpoint on the positive closed
advance from u to v. All such positive advance
intervals again have disjoint edge sets. Thus there
are \(O(k(L))\) **different** stationary y sites:
keep one bypass per y, then each site occurs at most
once as y and at most twice as the other endpoint.
Adjoin these y to the short-price label list.
Call just this stationary set \(Y_0\). Each y is
an actual P site outside H because it is an endpoint
of a proper return. We may charge the occurrences
whose advance intervals including endpoints meet
\(Y_0\), at most \(2|Y_0|\), at the usual
\(O_G(1+L')\) loss per occurrence. Pay any long
omitted terminal links of these exceptional occurrences
by §3, as on the other nonspecialized rigid nodes.

At every other such occurrence delete y from the
rigid skeleton. The remainder is 2-connected,
including its vertices u,v, by 3-connectivity.
Expand all its links. This gives a nonbridge through
network B between u and v, with full interior access
to the retained decorations and the missing incidences
toward y. In particular every expanded link is clean
since the only hole was f. The original through
segment on \([u,v]\) is maximizing in B and every
through length there has the same residue modulo g:
enter via the fixed f through path and substitute
the B traversal, reflecting the orientation if needed.
No alternative in B has to cross y.

For a bivalent of B with lost incidence to y, a
deleted link to y supplies that restoration,
with any interior original decorations on it.
If the link is nontrivial its open interior is
logical and sees at least two original labels
including y. This follows either by the separate
three-neighbor test or by the internal bivalent
in a nonunit clean link. Keep all original incidences
from the open restoration to the labels. In particular
in a successful fold this cannot be T. A bare deleted
edge gives D. An original interior bivalent keeps
its own restoration as before. The resulting full
restorations are private outside the label set.
The only poles not requiring a restoration of B
are u,v.

Test the fold onto one vertex, including y as a label.
These tests are on disjoint open materials outside H and
\(Y_0\), except possibly at u,v between neighboring
advances. Indeed descendants have their supports in f
and every other branch of the occurrence is clean.
A station in \(Y_0\) on the old rail was excluded from
the closed advance. The old unreplaced pole y itself
is used only as an exterior endpoint. The only possible
extra meetings are the shared joints of the positive
advances. Three colors of the intervals suffice for
separating them. Thus there are at most
\(O((h+|Y_0|)\log m)\) failed tests by fixed-power
projection. These cost \(o(m)\) at the usual
\(O_G(1+L')\) price in positions, using §3 for
their long omitted terminal links.

In a successful test B cannot have a T giving
an eligible offer to an old label. Any such offer
extends by f and through the ancestors. The same
holds of all the old offers from §2. At \(q\le8\)
there is no T at all, so the nonbridge B is
impossible. At \(q\ge16\) the following extra
check is needed, since deleting y gives a new
decomposition of B.


If an interior D from a vulnerable factor of B goes
directly to the newly used pole y, this already gives
an impermissible change in the old window. Take a
passage in B traversing that factor, in the direction
from v toward u. Its portion up to the first pole
avoids the opposite pole. Take the two variations
inside the factor to the D site, then the direct edge
to y. Both paths extend by the original outside
terminal approaches to v,y. Their terminal lengths
differ by a nonzero amount smaller than q.
If instead the D goes to a member of \(H-H_-\),
do the same calculation in the **preceding** window
with all these disjoint advance replacements. In
detail use the parent's old rail with the B's inserted
at the advancing intervals and with no other branches.
It is a through piece and each factor meets its exterior
only at its poles before the D edges are reinserted.
For a given new label on or off the parent rail
there is at most one advance containing a vulnerable
factor using this D, by the two-factor argument of
§1c. There cannot be two identical pole pairs across
advances since their intervals have disjoint edge sets.
Here the stable gcd in both levels is essential. This
costs at most h further occurrences, which are treated
as the preceding exceptions. We need no assertion
about how the decompositions of F and B compare
internally.

On the remaining advances B is now exact by §2's
clean proof, since the whole B has a successful fold
and the additional D possibilities were just accounted
for. Its length is at most \(2q+3\) or below five.
It is itself a nonbridge and the root is parallel.
The unused-side argument in that exact decision gives
power arms even at u and v, so one can cover the whole
closed advance including its ends. Choose its exact
route and its internal alternatives by the negative
image rule. No W is present at any internal bivalent
of B by [exact one lead](exact_one_lead.md), also at
the possible length three by the six-cycle test.
A length-four nonbridge with two private equal
passages would be an octagon. Thus every arm ending
at y is a D after a bare prefix of bounded length
depending only on G. All other final restorations
are original ones to H. This covers the stationary
occurrences except for their stationary poles, whose
distinct count was already paid.

For clarity, the selection of return covers in §3
can be made **after** classifying the stationary
exceptions. Form \(Y_0\) solely from the original
long stationary bypasses. Use §3 on long parallel
decisions and on all indicated rigid links except
those internal to a successful short exact advance.
These link choices in exceptional advances are
still unselected links with disjoint open supports.
No estimate of a failure count in this section
used the possibly larger set of cover sites at
threshold \(L'\).

## 6. Compatibility of the assignments

The stationary exact advances have bounded positive
length and disjoint edge interiors. They do not
contain a traversed parallel expansion of length
at least \(L'\) since each is part of a stable
occurrence outside the unique continuing link.
A traversed small parallel expansion cannot contain
a stationary occurrence, whose continuing link is
long. Within a stationary exact advance use only
its own selection of alternatives, superseding
the §4 short decisions inside it. Its endpoints
may keep either of two available offers. All
choices are made in actual through networks, with
the intervening rail retained. Any fixed-end tie
that has to be settled for negative images has
been settled on the **unshifted** passage length.
Substitution into the full rail translates both
positions of a possible conflicting pair equally.

The long returned paths assigned in §3 were from
omitted alternatives or omitted skeleton links.
Their endpoints are poles or visited skeleton
positions not internal to any of the changed short
parallel decisions. Open interiors of omitted
expansions never enter another visited expansion.
For safety, discard a stationary short replacement
meeting an extra site of Y on its closed interval,
keeping the original rail there and counting all
its positions as losses. The cost is \(O_G(|Y|)\)
since these intervals have bounded length and
only consecutive ends can meet. This includes an
omitted link of another decision making u or v
a cover site. Neither u nor v is a cut site of H,
by the rigid pole and vertex observation in §3.
No site of \(Y_0\)
needs to be omitted inside a changed short parallel
decision: it is a pole of a long rigid occurrence,
and all the latter decisions are strictly local
to the other branches. Thus all used auxiliary
labels are genuine designated sites, not aliases
inside other arm supports. Exclude all of Y from
the station starts. The same convention applies to
H positions, which were marked. In particular no
change to a clean expansion bypasses a marked H
site. Positions of H in the original order remain
on the rail.

All arm materials from the original direct
restorations remain outside the through graph
except at their bases. The only possible open
interference between selected station arms is a
pair drawn from one unused parallel branch.
The costs of the exceptional site sets, including
the extra auxiliary labels and the \(L'\) factors
on charged rigid occurrences, are \(o(m)\),
since \(L' \log^{O(1)}m=o(L^c)\) and
\((L')^c\) dominates every fixed logarithm power.
This proves (1) with the required simultaneous
real-rail interpretation.


## 7. Finite controls

The [Python controls](check_ratio_windows.py) and
[receipt](check_ratio_windows.txt) test two equal-length
parallel factors substituted for distinct edges in
through charts of order up to five, restored targets
on and off the chart, stationary rigid deletions through
order six, the three-band D,W cases and the cyclic
placement count. In particular these tests require the
**other pole** to be free on the factor where the route
to the D site is varied. Simply finding disjoint
approaches to two interior sites and trimming at their
first factor hits would not ensure this by itself.
The tests are finite illustrations and do not verify
the asymptotic or structural claims formally.

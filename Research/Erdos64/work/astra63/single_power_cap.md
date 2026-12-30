# Summed-cap service with no requested variation at any station

30 December 2026 UTC. This extends
[paired service](paired_cap_service.md). Two elementary modular
spacing observations remove the need for unit changes at the
arm ends. The ambient rail need not be longest.

## 1. Conclusion

Keep the finite simple dyadic-free host of order at most the
one-defect minimum, the actual rail of n sites and power prices
\(a_i\) at distinct stations i, each leading to its actual label
\(y_i\). Station starts are not labels. Open arm interiors avoid
the rail and all labels. A price-one arm reaching the rail is a
chord. As before, supports of distinct groups of size one or two
are private except possibly at their labels, with no other
requirement inside a pair except distinct negative images
\(i-a_i\). Let \(D_y\) count the largest power actually used at y.
For some fixed \(0<\alpha<1\) suppose
\[
              \sum_y D_y\le n^{1-\alpha},\qquad
                     D_y\le n^{\alpha/4}
                     \quad\text{at labels on the rail}.
\]
There is \(c_\alpha>0\) such that for all sufficiently large n
at most \((1-c_\alpha)n\) stations can be present. No unit option
is required at **any** station. In particular one can raise the
polylogarithmic singleton allowance of the earlier note to a
small fixed power of n.

We give the changes to the earlier proof, using
\(L=\lceil\log_2(2n)\rceil,\ \eta=\alpha/10\).

## 2. A mixed-price divisor bound for low on-rail labels

Consider one rail bin with B sites. Use any family of internally
private power chords in the sense of paths between sites of this
bin, with no conflicts, distinct assigned starts, repeated targets
allowed, and no target a start. Suppose the actual end-to-end
menu of this graph has diameter at most \(3B\), and all its
savings are multiples of g. If a chord exists the menu varies,
because replacing just its span cannot leave the price unchanged.
Then the **total** number of assigned starts is \(O(B/g)\),
without a factor for the number of different prices.

Here are details to isolate the non-longest use of
[repeated power rank](repeated_power_rank.md#a-divisor-bound).
Choose one orientation and reflect if necessary so all left
tips are distinct, at loss at most two. Let q be the menu
cardinality minus one of the original bin. Thus \(q\le3B/g\).
The laminar count and modular reductions of
[power matching](power_matching.md#2-laminar-and-modular-reductions)
are independent of the signs of the savings. In a noncrossing
family the entire savings sum on the children of an interval
misses the single saving from its enclosing power, since otherwise
there is a dyadic of twice that power. A direct unit is safe
in this argument since no other single edge joins its ends.
A shared right end only nests the spans, and disjoint siblings
still have disjoint intervals. Thus each laminar family has at
most q members. Triangle-free families cost \(5q\) by the circle
coloring result there, splitting tied right tips in reverse
left-tip order.

Put \(g_0=g/\gcd(g,2)\). The reversal on two strictly crossing
spans forces the earlier right and later left tips congruent
modulo \(g_0\). Hence the chords of price not divisible by \(g_0\)
form a triangle-free family. On the rest connect by strict
crossings or shared tips. All tips of a component have a common
residue modulo \(g_0\). There are at most q components, by taking
a representative of each. After dropping left tips at the two
extremes of their own component the remaining left tips are
globally separated by \(g_0\). Indeed all tips of a different
component lie in one circular gap between successive tips of the
first, by the [gap proof](power_matching.md#2-laminar-and-modular-reductions).
An interior retained tip in that gap has a tip of its own
component at least \(g_0\) away on either side. Disjoint hulls
give the same conclusion. This also follows with shared right
tips since a component shares no tips with a different component.
The count is at most \(7q+1+B/g_0=O(B/g)\), as desired.

Use the two aligned grids and the expensive-bin deletion of
[paired service §2](paired_cap_service.md#2-payments-for-collisions-between-groups).
On bins of size \(B\ge n^{\alpha/3}\) where the sum of label
caps in the bin exceeds B, delete the stations starting in such
bins at total cost \(O(Ln^{1-\alpha})\). Split stations once
into two colors to avoid paired conflicts within each color.
Within a color use **all** original on-rail chords internal to
each nonexpensive bin of the indicated sizes. Their end-to-end
prices are at most \(3B\) by charging at most two arm uses per
label. In each grid and color take maximal such bins whose
nonempty chord menu has gcd greater than a fixed large G.
Remove the starts of the internal chords there from consideration
at total cost \(O(n/G)\) by the mixed-price bound. Retain the
original menus for variation. Any remaining low chord lying in
a test bin of its color at these sizes now certifies gcd at most
G for the original menu in that bin. The removed stations need
not be deleted in a different test.

## 3. A uniform normalization for exterior stars

In the [exterior star count](summed_cap_service.md#2-a-local-menu-from-several-stars-on-the-same-path)
take the same exterior stars with \(r_y\ge100D_y\) leaves at
each y, all arms of one common power E. No supplementary options
are used. On any nonempty subfamily of whole stars let M be the
diameter of its ordinary savings set and g the gcd of its savings.
We have
\[
                      g\mid2E,\qquad \sum_y r_y=O(M/g).       \tag{1}
\]
Indeed the three pair savings on any three leaves of a star
give \(2E\) up to sign. Its leaves therefore all agree modulo g.
Connect stars if two leaf-pair spans, one in each, strictly cross.
A two-star reversal forces the same congruence between those
stars modulo \(g_0=g/\gcd(g,2)\) as in §2. Each component has
all leaves in one residue modulo \(g_0\). For the gap argument
one can draw all pair chords in each star, joining chords by
crossing or shared leaf. This gives precisely these components,
since distinct stars have disjoint leaves. The same argument
as in §2 gives global \(g_0\) spacing after omitting the extreme
two leaves of each component. At least \(98\%\) of all leaves
remain.

Take disjoint closed extreme spans greedily in decreasing order
of length. The retained spans of lengths s pay at least \(s/2\)
each in simultaneous savings since \(s\ge100E-1\). Every leaf
lies in a threefold enlargement of one such span. Each enlargement
contains \(O(s/g)\) remaining leaves by spacing and \(g\le2E\).
This proves (1). The crossing charge of
[the shared final arm argument](volume_spectrum.md#a-shared-final-arm)
uses only the common price E. Hence the
[mark induction](volume_spectrum.md#an-induction-on-marked-positions)
still gives linear ordinary cardinality with an absolute constant.
There is no loss even for E growing polynomially. The menu gcd is
a power of two, and on a B-site bin with at least \(c B/L^b\)
retained leaves it is \(O_c(L^b)\) since \(M\le2B\).


## 4. Finishing the collision argument

Use [the same two collision tests](onrail_cap_service.md#3-collision-test)
at prices \(D\ge E\) and distance \(S-D-E>0\), where S is a
dyadic in \([2D,Dn^\eta]\) and at least four. To make the
scales explicit, suppose that for a fixed \(b\ge1\) there are
\(\Omega(n/L^b)\) pairs at these exact prices, one assignment
of the prices to the two orientations, and different station
groups. Thin to avoid conflicts and use one color of the lower
stations throughout, as in [paired service](paired_cap_service.md).
These thinnings have constant cost, since each group meets at
most four pairs. Write \(W=\lceil S n^{2\eta}\rceil\).

If neither endpoint has an on-rail label within W, use the random
selection of macrointervals as in
[the exterior case](onrail_cap_service.md#3a-neither-station-has-an-on-rail-label-within-w).
Apply the two fixed-power projections to the high labels and
localize all remaining low stars as in
[summed-cap service §3](summed_cap_service.md#3-a-collision-at-its-own-scale).
This argument used only the actual powers. Use §3 here on the
resulting \(B=16S\) bins with at least \(c B/L^b\) retained
leaves. Each has linear ordinary cardinality in those leaves,
gcd a power of two of size \(O_c(L^b)\), and maximum at most
\(2B\). Keep one gcd over the bins. In particular \(g\mid 2D\)
since \(g\mid2E\) and the prices are powers.

If a label is on the rail within W, counting integer sites at
distance W from the labels forces
\[
                   D\gtrsim n^{\alpha-3\eta}/L^b .
\]
Thus the high station is exterior by the on-rail price bound,
and so are all labels of cap at least D. Use the original low
chord menu of its color in B-bins of the two grids at the first
dyadic size \(B\ge32W\). Now \(B\ge n^{\alpha/3}\), as needed
for §2. The three sites, namely the two stations and the local
label, lie in a common bin in at least one grid. For this
orientation retain one grid, ignoring incomplete bins and
using a positive fraction of the pairs. Each occupied full bin
has original menu gcd at most G. With r pairs its menu has
excess cardinality \(\Omega(r)\), using only the r different
low stations of price E for the cardinality estimate. This is
the [one-price divisor and cut argument](short_path_changes.md#1-bounded-changes-at-distinct-positions),
which works for either sign of change. Each change is nonzero
by the doubled-power exclusion and simplicity at price one.
For this application discard one orientation of these r chords
if necessary to have distinct left tips. The full same-color
menu, not just the r chords, gives the bounded gcd. Its prices
are at most \(3B\). Use the bins with at least \(c B/L^b\)
pairs for a small fixed c. Keep one gcd. A chosen high endpoint
could conflict with a low menu in another bin. Designate a high
station per good bin before thinning the bins, and draw one
outgoing arrow if its partner is a proposed high station or is
used in such a low menu of another bin. The same-color low
menus have no internal conflict and their stations are disjoint
across bins. Each bin has at most one outgoing arrow. Three
colors suffice by degree-two peeling. This is precisely the
conflict rule of [paired service §2](paired_cap_service.md#2-payments-for-collisions-between-groups).

For clarity we spell out the parameter check common to both
cases. There are \(n/(B L^{O_b(1)})\) good bins after taking
one index class modulo three and one gcd. In the exterior case
\(B\gg L^b\) because all the localized pairs are on at most
\(n^{1-\alpha}\) low labels with at most B starts per label.
In the local case the displayed lower bound on D suffices.
Between every two designated high stations take
\(\lceil L^{2b+6}\rceil\) intermediate good bins, unused as
station bins. The sum of the intermediate menus after dividing
differences by g contains an interval of width at least B by
[uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test).
Indeed their total excess cardinality dominates \(3B\) times
any fixed constant, each normalized diameter being at most
\(3B\). The chosen station bins stay straight. The resulting
station baselines have gaps at least B and total at most \(3n\).
They allow increments of step g and width at least B per
intermediate group.

Use groups of \(U=\lfloor n^\eta\rfloor\) such stations within
each macrointerval in the exterior case, or on the one line in
the local case. Incomplete groups in the exterior case cost
\(O(Un/W)=o(n/(B L^{O_b(1)}))\), with any fixed log exponent.
A fixed positive fraction of all groups have span
\(O(UB L^{O_b(1)})\), by total baseline cost. There are
\(\Omega(n/(UB L^{O_b(1)}))\) of them. In each, take one
residue of the baselines modulo g. It retains at least \(U/g\)
stations. The scaled coordinates \(\lfloor F_i/B\rfloor\)
have density at least \(L^{-O_b(1)}\) on a containing dyadic
interval. The [angular test](onrail_cap_service.md#3b-one-station-has-an-on-rail-label-within-w)
therefore applies unchanged, with the discard allowance
\(\lceil2\epsilon P\rceil\) used there. In the exterior case
the spacing g is a power of two dividing \(2D\) and BP for
all the tested upper powers P, since \(g=O(L^b)\) and B is
a larger dyadic. Thus no exponent thinning is necessary.
In the local case \(g\le G\) and the odd part costs only
bounded exponent gaps. The absolute constant in \(3n\) and
the additional powers of L in density do not affect the
\(\Omega_G(\log n/\log\log n)\) successive rounds. This gives
a genuine fixed-power opening per group. There are at most
\(O((n^{1-\alpha}/D)L)\) such groups by projection on high
labels, impossible since \(B=O(Dn^{3\eta})\).

Thus after the one initial \(O(n/G)+o(n)\) deletion, every
indicated collision count across distinct groups is \(o(n/L^b)\)
for every fixed b. Use
[the one-sign block count](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign)
unchanged. The few translations excluded within one pair are
paid by averaging there. The number of price blocks is bounded
in terms of \(\alpha\) alone, so choosing G sufficiently large
absorbs the initial deletion. This proves §1. The argument
counts actual powers on genuine paths, without assigning
simultaneous positions to any pair of conflicting arms.

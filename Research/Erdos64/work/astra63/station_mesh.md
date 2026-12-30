# The signed prices have vanishing mesh at comparable scale

30 December 2026 UTC. Two additional reductions on the
[remaining long-period records](station_reflections.md#6-the-remaining-large-power-price-in-a-whole-folded-region).
Here mesh of a nonempty subset of residues means the
largest number of consecutive **absent** residues in
cyclic order.

## 1. Statement

Use the full restored crossing and successful individual
fold in [the finite folded lemma](folded_residues.md#1-a-finite-folded-lemma).
Write b for the largest through price, and g for the
full-menu modulus. Let C be fixed. Suppose \(g\to\infty\)
and \(b\le Cg\). Let S be the full signed set in
[station projection with arms](station_price_gcd.md#4-the-full-record-test-in-signed-coordinates),
using all genuine prices to the apex. Write P for
the greatest proper price from either tip to the
apex, not using the opposite tip.

* If \(P=O(g)\) then the mesh of S is \(o(g)\).
* More generally suppose \(P=o(g^2)\) and the mesh
  is at least \(\epsilon g\) at fixed \(\epsilon>0\).
  On one maximizing through path there are
  \(\Omega_{\epsilon,C}(g)\) private stations with
  bare approaches of length \(o(g)\) to original
  bivalent restorations whose respective maxima
  \(p_i\) and minima \(d_i\) satisfy
  \[
                     p_i/g\to\infty,\qquad
                     d_i\ge c_\epsilon g .
  \]
  On a subsequence the approach bound and both
  price estimates hold uniformly. The restorations
  can be arbitrary complete two-terminal graphs,
  with no hypothesis of more than one apex edge.
  The stations may be taken disjoint off the apex.

The first assertion follows from the second, since
any through bivalent belongs to a simple through
passage, so \(p_i\le P\). The proof is on an
individual fold. The counts on the rail in §4 use
the projections of **different** records at their
original actual labels.

## 2. A hole and the nearest bare approaches

Choose a maximizing through passage, with coordinate i
from one end. If its position i has any off-passage
arm of price s, missing the passage after i, then
\[
                       s+i,\ s-i\in S\bmod g .
\]
Indeed \(b+p=0\bmod g\) for every crossing choice
p in the full menu. Since \(2b\ge g\), the residues
\(\pm i\) of the internal positions cover all but
at most two classes modulo g, one representative of
each sign sufficing. A missing interval of length
at least \(\epsilon g\) therefore gives
\(\Omega_\epsilon(g)\) positions i at which **every**
such arm has price at least \(\epsilon g/3\).
Use the first half of the missing interval, choosing
one representative per class and discarding redundant
positions when both signs were chosen.

By [power service](large_gcd_service.md) all but
\(100b/g=O_C(1)\) internal positions have a genuine
power \(Q_i\) of the required kind. Retain one
per matching conflict. Their paths use one final
restoration each, and if reaching it through an
unused parallel branch, miss the other pole of
that branch. That branch has some maximum through
price \(D_i\le b\). Use zero for \(D_i\) at an
original bivalent. We have
\[
                 \epsilon g/3\le Q_i\le P .
\]
We claim that for all but \(o(g)\) of the retained
positions, \(D_i=o(g)\), in the uniform subsequence
sense. Here the **unused** side need not be exact
and its price can be strictly below the price on
the chosen path.


## 3. The common subtraction in a nested list

Suppose instead that \(D_i\ge\delta g\) at
\(\Omega(g)\) stations for some fixed \(\delta>0\).
For each take the parallel decision on the maximizing
path that supplied the unused branch. Its closed
interval is \([x_i,y_i]\) in passage order. We took
only one station per such decision. All interior
incidences remain in their expansions, and congruence
gives
\[
                     y_i-x_i = D_i + a_i g,\qquad
                     0\le a_i\le C .
\]
The integer \(a_i\) is nonnegative by maximality.
Restrict to one value a. No congruence of the
entire physical power arm to its bare branch maximum
is used.

The intervals are laminar, with strictly nested
ends when they overlap in edges. Indeed a parallel
decision has one inward edge at each pole in each
branch by the clean pole test. Some point of a
fixed grid of \(O_{C,\delta}(1)\) edge interiors
hits \(\Omega(g)\) selected intervals, so those form
a nested chain. Keep a fixed orientation of the
selected stations, say at the left poles. Number
the chain so \(x_i\) strictly increases and \(y_i\)
strictly decreases. Its size w satisfies
\(w=\Omega(g)\), and the total decrease in lengths
is at most \(Cg=O(w)\).

The proof of [the nested gain test](exact_decorations.md#6-closing-a-power-with-two-real-endpoints)
applies with the following changes. For each consecutive
pair \(i<j\) inside an intermediate block, leave
the left segment unchanged or take the unused branches
at their maxima \(D_i,D_j\) and the intervening right
segment of length \(y_i-y_j\). The gain is
\[
 D_i+D_j+y_i-y_j-(x_j-x_i)=2(y_i-x_j)-2ag .
\]
Thus it is at least \(2D_j\ge 2\delta g\),
at most \(2Cg\), and decreases strictly on ordered
disjoint pairs. The subtraction is common throughout
the block. The choices on disjoint pairs remain
simultaneous because all the unused alternatives
are disjoint off their poles, while the two rails
at left and right are disjoint.

For detail, divide the chain into J almost equal
blocks for a large fixed J. At least three quarters
have length decrease \(O(w/J)\), with constant
independent of J. Pair consecutive indices within
each such good block. Its \(n\sim w/(2J)\) gains
have range \(O(n)\), with the constant independent
of J, and \(n^2/g\to\infty\). Hence by
[the bounded-step argument](exact_decorations.md#5-a-bounded-step-for-the-long-gains)
their sums include all multiples of some
\(h\le h_0\) in \([o(g^2),\Omega(g^2)]\), where
\(h_0\) is independent of J. Fix H the least common
multiple through \(h_0\) and take \(J>16(H^2+1)\).

Pick endpoint indices i,j from different good blocks,
with a whole intervening good block, so that
\((x_i,Q_i)\equiv(x_j,Q_j)\bmod H\).
This is possible by taking one candidate from
every other good block. Use the **unchanged** power
arms at the endpoints and the horizontal segment,
adding the indicated variable gains. These are
simple cycles through the folded apex. The base
price is \(Q_i+Q_j+x_j-x_i=o(g^2)\), because
\(P=o(g^2)\), and it is congruent to \(2Q_i\)
modulo h. This is a dyadic whose two-part exceeds
that of h. The bounded odd part of h has bounded
doubling period. The interval of multiplicative
range tending to infinity in this residue therefore
contains a dyadic. This contradicts the successful
fold and proves the claim in §2.

Now take a through path in each retained unused
branch to the same last bivalent, stopping on first
arrival. Its bare prefix length is at most
\(D_i=o(g)\). All new approaches remain private,
and the minimum \(d_i\) of the last restoration
is at least \(\epsilon g/4\). If \(p_i\le Kg\)
for a fixed K, its terminal menu has an interval
with upper end minus twice lower end at least
\(c_\epsilon g\) for large g by
[the signed estimate for a whole slot](short_route_agreement.md#1-the-cost-of-a-circuit-union).
The estimate on a slot there uses only the ordinary
block chain, including its possible unit leads.
An arbitrary restoration here has just such a chain
by [the one-defect comparison](two_lead_spread.md#which-arms-require-the-charge).
Choose the tolerance in that estimate below
\(\gamma\epsilon/(16K)\), with its absolute
coefficient \(\gamma\). The bare prefix subtracts
only \(o(g)\) from the surplus. Two such sites within
\(c_\epsilon g/2\) of each other would give a cycle
interval of positive surplus via the apex, impossible.
Since \(b\le Cg\), only boundedly many have this
fixed K. Diagonal selection proves §1.


## 4. Consequences for widths on the crossing rail

Use the price and privacy hypotheses of
[the whole-record rail consequence](folded_residues.md#2-consequence-on-a-rail).
Fix \(C,\epsilon>0\). Up to
\(O(m/F+(1+|H|)\log(2m))\) records, no full crossing
with \(b,P\le Cg\) has even one interval of consecutive
residues of length \(\epsilon g\) in S. Here length
means cardinality. More generally the statement still
holds when \(b\le Cg\), the signed mesh is below
\(\epsilon g/2\), and the signed set contains such an
interval, with no other ratio bound on P.

To check this, dispose of failed folds and bounded
moduli by the cited rail consequence. The first case
then follows from §1 and the second case. For the
latter, use the [station construction](station_reflections.md#3-light-bin-pairs)
with common p and g. In either orientation, any two
retained signed sets, including repeats, sum to the
whole group. Indeed a translate of one of the intervals
can never be disjoint from the other's reflected set.
For light bin pairs choose any dyadic in the common
window and thin to endpoint roles and prices as before.
For heavy pairs take whole signed sets at the central
markers. Every test in
[the angular choice](station_reflections.md#5-all-displacements-in-one-red-piece)
is successful in the residue group, so the same proof
works directly. This uses no recurrence of small powers.

Consequently in the comparable case \(b,P=O(g)\),
after the stated losses, even the **union** S has
largest occupied and empty cyclic intervals of size
\(o(g)\). One can use the sequence reading with
\(m/F\) losses: the projection argument for every
fixed \(\epsilon\) gives a count below \(m/F\)
uniformly with that fixed \(\epsilon\) for large m.
Let \(\epsilon\) tend to zero slowly. In particular
every genuine terminal arm whose menu translates
into the signed set has largest interval of width
\(o(g)\). Without any comparability hypothesis, a
single full arm interval of width at least \(g-1\)
already covers all residues, excluded by the
same test. Thus if an actual terminal arm has
maximum \(p_i\ge g^{1+\eta}\), its interval width
has the power saving at most \(p_i^{1/(1+\eta)}\).
This inference applies also to a single raw block
in the arm, by fixing the other terms, with the
maximum threshold imposed on that block.

The near-full mesh is an asymptotic statement.
It alone does not imply the residue count needed
for the half-density test.

## 5. With no cap on the true terminal price

When \(b\le Cg\) and P is arbitrary, a hole of length
\(\epsilon g\) still implies \(\Omega_{\epsilon,C}(g)\)
private positions whose last restoration maxima
satisfy \(p_i/g\to\infty\) uniformly. One gets bare
approach \(\ell_i\le b\), hence \(\ell_i=o(p_i)\),
with \(\ell_i+d_i\ge \epsilon g/3\).

Indeed, among the positions of §2 having
\(p_i\le Kg\) at any fixed K, repeat §3 on the
ones with \(D_i\ge\delta g\). At the chosen end
indices use
[residue-preserving shortening](residue_prefix.md#a-through-network)
inside each unused side at modulus H, with the
same final bivalent and restoration. The arms
still have their original residues and miss the
other poles. Each now costs at most
\(4HD_i+p_i=O_{H,C,K}(g)\).
This gives the required \(o(g^2)\) baseline even
without a cap on P. Thus all but \(o(g)\) of
the fixed-K list have \(D_i=o(g)\) uniformly.
The surplus argument then makes this whole list
\(o(g)\). Increase K slowly and take the direct
bare approaches to the remaining last restorations.
This proves the assertion. No small bound on the
bare part relative to g was used after increasing K.


## 6. No bound on b and no bound on P

The following strengthens the mesh reduction without
using a rate of convergence in the surplus estimate.

> Suppose \(g\to\infty\) in the full folded setting,
> with a cyclic hole of \(\epsilon g\) residues in S.
> There is an **exact** expanded piece of common length
> \(t\ge c_\epsilon g\), and on one through path in
> this piece there are \(\Omega_\epsilon(t)\) different
> stations with private approaches to the folded apex.
> Each ends in one original restoration of maximum
> \(p_i\) with \(p_i/g\to\infty\) uniformly. Before
> that restoration the approach is bare and costs at
> most g. The approaches can be chosen disjoint off
> the apex. No assumption that \(b=O(g)\) is required.

Consequently an \(O(g)\) bound just on the terminal
maxima of the chosen original bivalent restorations
already gives mesh \(o(g)\). In particular §4 applies
to this regime. This does not require any cap
on the portions of arms in unused alternatives.

### Locating an exact piece and a fixed outside route

Take exact coordinates along any particular through
path from x to the other tip, retaining both exterior
sections when varying a subpiece. Every occurrence
in the rooted decomposition extends in this way
since a passage through its skeleton link can be
chosen. A length-preserving change of route inside
an exact occurrence keeps the coordinates of its
ends. Mark coordinates \(i\) for which either
\(+i\) or \(-i\) is in the first half of the hole
modulo g. At every such interior position, every
off-passage arm to the apex must cost at least
\(\epsilon g/3\). This applies at **any** chosen
through price \(b'\), because \(b'+p=0\bmod g\)
for the fixed crossing representative p.
Any interval of \(t\ge g\) consecutive steps has
\(\Omega_\epsilon(t)\) marked interior coordinates,
by partition into complete groups of g, allowing
one endpoint loss. When the whole through graph
is exact and \(t=g/2\), the same follows from
the two signs as in §2.

We seek an exact piece with \(\Omega_\epsilon(t)\)
marks in which every **internal parallel decision**
has length below g. If the decomposition contains
an exact parallel decision of length at least g,
take a deepest one, then take one of its two
alternatives as the piece. This has the same
length t, but every parallel decision within it
has length below g by the choice of depth.
This handles even a very long interval with
many levels of nested decisions. Otherwise the
parallel requirement holds in all exact subpieces.

The case of an entirely exact through graph is
now immediate. For a variable one, take a deepest
variable occurrence. Its children are exact and it
is not series. Take a maximizing traversal inside
that occurrence and extend it through the ancestors.
Its length a inside the occurrence is at least
\(g+1\) by congruence. In parallel take the maximizing
child as the exact piece. In a rigid occurrence
the number of visited skeleton links is at most
\(41a/g\) by [the skeleton-link estimate](large_gcd_service.md#how-many-links-can-one-rigid-passage-use)
on this occurrence alone. It has the original
interior stars and decorations and the same
congruence, so that proof applies. Hence ignoring
the link boundaries costs only \(O(a/g)\)
marked positions. Discard also links of length below
\(\delta_\epsilon g\), for sufficiently small fixed
\(\delta_\epsilon>0\). This costs at most
\(41\delta_\epsilon a\) marks, leaving
\(\Omega_\epsilon(a)\). One remaining exact link
has marked fraction bounded below in terms of
\(\epsilon\), as required.

### Using the small parallel decisions

Inside the selected piece every interior bivalent
keeps its original restoration. Use the exact
power service there, and retain one marked position
per conflict pair. The resulting \(\Omega_\epsilon(t)\)
private powers \(Q_i\ge\epsilon g/3\) end in original
restorations with maxima \(p_i\), after prefixes in
unused alternatives of through length \(D_i<g\)
or at their own sites with \(D_i=0\).
These powers need not be jointly usable on one
terminal passage, but every two can be used via
the folded apex and their intervening rail segment.

For any fixed K we show there are only \(o(t)\)
such positions with \(p_i\le Kg\). If a positive
fraction of that list in units of t has
\(D_i\ge\delta g\), with \(\delta>0\) fixed,
an edge-interior grid with \(O_\delta(t/g+1)\)
points hits all their parallel intervals. These
intervals are of the same lengths \(D_i\) on
the chosen path by exactness. At some point
there are \(\Omega_{\epsilon,\delta,K}(g)\)
intervals, and they are nested. The upper bound
g on their lengths gives total variation at most
g. Repeat the good-block choice and gain proof
of §3, with common subtraction \(a=0\).
The inputs of that proof are exactly the
comparable lengths, number \(\Omega(g)\),
strict nesting and \(Q_i\ge\epsilon g/3\).
At the two endpoint arms apply the shortening
of §5. The shortened baseline is \(O_{H,K}(g)\)
since the distance between the two selected
left poles is at most g as well. This is again
a contradiction in the successful fold.

Thus all but \(o(t)\) of the fixed-K list have
\(D_i=o(g)\) uniformly. The direct prefixes through
those alternatives give minima \(d_i\ge\epsilon g/4\)
in their last restorations. The signed calculation
at the end of §3 now bounds this sublist by
\(O_{\epsilon,K}(1+t/g)=o(t)\). Letting K
increase slowly proves the asserted large maxima.
For all surviving sites use the direct prefixes
of length at most \(D_i<g\) to their last bivalents.
The arms are still private. A possible long prefix
inside a variable decision **outside** the exact
piece has not been used or charged.

In the logical setting of
[large labels](station_large_labels.md), the
one-lead test on the exact piece makes each last
restoration a direct whole slot to one true label,
with common-end incidences treated only inside the
fold. On the rail this statement can use
[the label projection](station_large_labels.md#3-lifting-a-cycle-on-the-actual-labels)
without a loss depending on t by using a single
piece of t between constant multiples of g when
available. In general the piece above may be much
longer than g. In that case divide the chosen rail
into consecutive g-site cells and a shorter end.
Some cell has \(\Omega_\epsilon(g)\) of the indicated
approaches. On just this cell all positions are
within g and the prefixes are also bounded by g,
so their cost is \(o(p_i)\). The same projection
works directly on this cell with one cell per
record. Thus outside \(O(|H|\log(2F))\) losses,
one true label receives \(\Omega_\epsilon(g/\log(2F))\)
such slots in one dyadic class of maximum, uniformly
much larger than g.


## 7. A periodic hole forces a jump down to cheap slots

This is a further consequence of §6 with no fixed
ratio of b, P and g. For every one of its
\(\Omega_\epsilon(t)\) private last restorations,
there is an actual ordinary rigid descendant
with maximum \(m\) satisfying all of the following
uniformly as \(g\to\infty\).

* \(m/g\to\infty\), but **every immediate slot**
  has maximum \(O(g)\). No exceptional slot is needed.
* The raw menu misses a cyclic interval of
  \(\epsilon g\) consecutive residues modulo g,
  possibly translated separately for each descendant.
* On every simple terminal route even the **total**
  of the maxima of its nonbare slots is \(O(g)\).
  A maximizing traversal therefore has
  \(m-O(g)\) bare steps. Its longest full integer
  interval has width less than g.

The selected descendants are disjoint since the
counted last parts are private and, by the
[one-lead exclusion](exact_one_lead.md#1-statement)
on the exact piece, their ordinary blocks have
unit leads separating them from both the base
and the common apex. In particular
if a last part has an actual interior ordinary
body that body is counted only within this last
part. There is no requirement that the selected
descendants be immediate children of the original
opening.

To see this, keep a fixed approach along the chosen
passage from x and along the prefix to the final
restoration. Its entire menu translates into S.
This incidence chain has the ordinary decomposition
with unit joins and at most two leads. For **every**
ordinary term in the chain the entire menu still
translates into S, by fixing the other choices.
This property is inherited by every ordinary
descendant: fix a parent traversal using the slot
and all other choices on that traversal. The
translation can change with the descendant.

Here is a useful bound for any independent sum
of actual ordinary terms of maxima below \(2g\),
with arbitrary fixed unit costs, whose menu
translates into S. Each term has all internal
gaps \(o(g)\) by the
[physical gap theorem](vanishing_gaps.md), uniformly
even at bounded price. So does the sum, by increasing
one coordinate at a time. Its diameter must be below
g for large g. Otherwise a monotone list of attainable
prices with jumps \(o(g)\) would cross a complete period
and meet the prohibited interval. More explicitly, among
any g consecutive integers a whole interval of at least
\(\epsilon g/2-1\) consecutive ones is prohibited, by
using the longer part if split at an endpoint.
The sum of maxima of the terms is \(O(g)\) by their
ordinary margins. Its number of terms is also \(O(g)\).

Consequently the chain of maximum \(p_i\gg g\)
in the sense \(p_i/g\to\infty\) has some ordinary
term of maximum at least \(2g\), since all of its
unit costs together are at most its number of
terms plus one. Descend to a deepest such ordinary
body. Its maximum m must have \(m/g\to\infty\):
otherwise the 2-connected form of vanishing gaps
includes the initial distance from zero and gives
mesh \(o(g)\) from zero through at least \(2g\),
again impossible. Its immediate children all have
maximum below \(2g\).

A parallel opening is therefore impossible, since
each alternative is a single chain and has total
maximum \(O(g)\) by the independent sum bound.
In the rigid opening, on any one terminal route
the ordinary terms of all used slots are simultaneous,
again giving the bound \(O(g)\). Each nonbare slot
uses at least one ordinary term and at most one
more unit than its number of terms. Thus charging
its unit costs preserves the \(O(g)\) bound.
Each individual slot lies on some such route.
The signed-residue omission precludes even one
interval having g consecutive integers.
This proves the claims.

For example, if these jumps satisfy
\(m\ge g^{1+\eta}\) at fixed \(\eta>0\), they
are genuine power-small width examples in their
own prices. The argument does not give this rate
when \(m/g\) grows arbitrarily slowly.


## 8. One lattice bounds the sum of errors on every independent list

A periodic hole imposes a common quantitative condition
even on large signed changes. Fix \(\epsilon>0\). There
are integers \(H=H(\epsilon)\), \(C=C(\epsilon)\)
independent of g, the record and the family, as follows.
At any one descendant from §7, let \(A_1,\ldots,A_s\)
be arbitrary finite menus whose independent sum, up to
a fixed translation, is contained in its terminal
menu. Then
\[
       \sum_i\ \max_{a,b\in A_i}
        \operatorname{dist}\left(a-b,(g/H)\mathbb Z\right)
                                \le Cg .                       \tag{2}
\]
In particular all independent changes with absolute
value below \(g/(2H)\) have summed absolute value
\(O_\epsilon(g)\). Larger ones are controlled relative
to this **same** lattice in every test. One example
is a family of mutually private bypasses of disjoint
sections of the chosen bare traversal, keeping the
outside route fixed. This does not claim coexistence
of the maximizing choices on two different lists.

Here is an elementary proof. On the unit circle
write \(\|x\|\) for distance to an integer. Choose
an integer \(J\ge2\) with
\(J\sin^2(\pi\epsilon/4)>4\), reducing
\(\epsilon\) to at most \(1/2\) if necessary.
Set \(H=\mathrm{lcm}(1,\ldots,J)\).
Any probability measure supported on the translates
of allowed sums divided by g misses a circular arc
about some point y of radius \(\epsilon/4\)
for all sufficiently large g. It has a Fourier
coefficient at some frequency \(1\le h\le J\)
of absolute value at least \(1/(4J)\).
Indeed
\[
      \frac1J\left|\sum_{r=0}^{J-1}
                  \exp(2\pi\mathrm{i}r(x-y))\right|^2
\]
is below \(1/4\) on the support by the geometric
sum formula, while its constant coefficient is one
and its fewer than \(2J\) other coefficients have
absolute value at most one.

Choose arbitrary offered pairs in the menus and
write \(d_i=(a_i-b_i)/g\). All their binary choices
are allowed. We show some \(1\le h\le J\) has
\(\sum_i\|h d_i\|\le A_J\), with \(A_J\) a sufficiently
large fixed constant. Suppose otherwise. Assign
each i uniformly and independently to one of J
lists. With positive probability for every h its
own list has sum of \(\|h d_i\|\) at least
\(A_J/(2J)\): the mean exceeds \(A_J/J\) and
variance is at most the mean, so use Chebyshev
and sum the J failure probabilities.

Within list h interchange each pair's two names
if needed so \(h d_i\) has a representative in
\([0,1/2]\). Group consecutive indices until these
representatives total at least \(1/8\), then start
again. Each full group has sum in \([1/8,5/8]\),
and a last unfinished group can be fixed arbitrarily.
For each full group select all first or all second
choices with equal probability, independently across
the groups and lists. In the h-th Fourier coefficient
of the resulting allowed sum, each full group in
list h gives a factor of magnitude at most
\(\cos(\pi/8)<1\). Every other factor has magnitude
at most one. There are at least \(A_J/(2J)-1\)
such groups at every h. With \(A_J\) sufficiently
large this contradicts the preceding Fourier bound.

Therefore \(\sum_i\|H d_i\|\le H A_J\), since H
is a multiple of the successful h. Choose the pairs
maximizing each summand for this predetermined H,
and multiply by \(g/H\) to get (2).
For bounded g, if desired, one can include every
integer below the fixed cutoff in the lcm as well.


The [finite checks](check_station_mesh.py)
and [receipt](check_station_mesh.txt) test the nested
gain formula, cutting a cyclic hole, grouping angles
and the label-cycle and two-slot calculations in
[the companion note](station_large_labels.md).
The asymptotic, comparison and decomposition steps
are written arguments.


## 9. A single nondecreasing function on a real terminal path

Here is a way to use (2) on many overlapping tests.
In an ordinary descendant of §7 fix one physical
simple terminal path R numbered \(0,\ldots,l\).
Fix a list of its proper ears with mutually disjoint
open supports off R. Allow repeated tips. On any
closed interval I of positions we may replace
\(R[I]\) by **any** simple path between its ends
in the union of \(R[I]\) with all listed ears
having both tips in I. Call the greatest distance
of a resulting price change to \((g/H)\mathbb Z\)
the number \(v(I)\). Then there is one
nondecreasing function f on the positions, with
\(f(0)=0,\ f(l)\le Cg\), satisfying
\[
                      v([a,b])\le f(b)-f(a)
                          \quad(0\le a\le b\le l).
\]

Indeed put f at b equal to the maximum total of v
over intervals in the prefix ending at b that are
disjoint in edges. Shared endpoints are allowed.
All the listed choices realizing one such total
concatenate to a genuine terminal path because their
ear interiors are disjoint and no ear has both tips
in two of the chosen intervals. Thus (2) with a
choice versus the identity bounds the total,
and appending \([a,b]\) proves the inequality.

For example with crossing spans \([a,c],[b,d]\)
where \(a<b<c<d\), the old rail length between b and
c satisfies
\[
             \operatorname{dist}(2(c-b),(g/H)\mathbb Z)
                                 \le 3(f(d)-f(a)).
\]
In fact subtract the two single changes from the
combined change using the first ear, the rail in
reverse from c to b, and the second ear. The
result is \(2(c-b)\). This is an assertion
about a **fixed private family**. It is not a
joint replacement assertion for competing off-path
components with intersecting support.


As one concrete local consequence take R maximizing
physical length, and put \(L=\lfloor g/(4H)\rfloor\).
Every listed proper ear of span at most L with
**strictly positive** saving is covered by at most
\(Cg\) marked unit gaps of R. Indeed f must increase
by at least one across its interval, since the
positive saving is at most L. Mark gap
\([j-1,j]\) whenever \(\lfloor f(j)\rfloor\)
increases. Two strictly crossing listed ears of
combined span at most L, even if both have zero
saving, likewise have a marked gap in their
joint hull: use both on the combined interval,
where an increase of \(2(c-b)>0\) with no
offset is impossible by maximality. Thus at
least one singly saves in this case.

More strongly, the union of **all** intervals of
chords of span up to L has order \(O_\epsilon(g)\),
hence \(o(m)\) in the notation of §7. All chords
can be put in one private list, and their savings
are at least half their spans by simplicity.
Select disjoint closed intervals greedily from
longest to shortest. Their summed savings and hence
summed spans are \(O_\epsilon(g)\). Every interval
is contained in the threefold enlargement of one
selected interval. The same estimate holds for
private ears whose saving is at least a fixed
positive fraction of their span.


## 10. Almost every position needs a component of long span

In a descendant of §7 let R be a longest physical
terminal path. All but \(O_\epsilon(g)\) internal
positions have the following property: **every**
non-path incidence goes into a component of
\(G-V(R)\) whose distinct feet span at least
\(g/(16H)\) on R, or is a chord at least that
long. At each internal position at least one
non-path incidence exists by degree. The component
assertion allows arbitrary overlaps among the
available paths inside one such component.

Indeed take disjoint consecutive intervals of
\(L=\lfloor g/(4H)\rfloor\) edges of R, with
shared endpoints permitted and including any
shorter remainder. For each interval take the
full rail there, every chord with both tips
there, and every off-R component with all its
feet in the interval, retaining its full incidences
to those feet. Each such component has at least two
different feet by 2-connectivity, and is full
since the only possibly deficient sites of G
are its two terminals on R. Thus these tests in
different intervals are independent. The old rail
segment is maximizing in each. Every diameter of
the attained length menu is at most L, so (2)
bounds their **sum** by \(O_\epsilon(g)\).

In each interval apply the
[ordinary linear count](linear_terminal_unbounded.md#1-statement)
in its assigned-foot formulation. Assign each
full component one representative foot whenever
possible with all representatives distinct.
Equivalently take one incident component per
position seeing any, and group those assignments
by component, using one representative in each
used group. The theorem bounds the number of
used groups by O(k), where \(k+1\) is the actual
number of attained terminal lengths in this
interval. The same proof's five-leaf count bounds
the total assigned sites by four times the number
of used groups plus \(O(k)\). The chord theorem
there likewise pays all chord ends by \(O(k)\).
These charges do not count the unretained rail
stars as defects. Since k is at most the menu
diameter the total charge is \(O_\epsilon(g)\).

Repeat on the grid shifted by \(\lfloor L/2\rfloor\)
edges, keeping both shortened boundary intervals.
Every hull of length less than \(g/(16H)\)
lies in one interval of one grid for large g.
This proves the assertion. It does not assert that
incidences to the long components can be routed
simultaneously.

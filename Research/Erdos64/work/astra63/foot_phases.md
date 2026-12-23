# Isolated positions and extreme prices on a longest line

We use the **first** line law without localization on proper
passages. Use the following inputs in a locally finite simple
dyadic-free graph, as in [line closure](line_closure.md#the-first-bound-on-speed).

* Finite connected components W off L have extreme feet a≤0≤b,
  n=b−a tending to infinity. Every foot is an actual line site.
  All W sites have degree at least three counting foot incidences.
* Every proper ear between feet, internally in W, has physical
  length at most its span on L. Ambient distances between line
  sites in this interval equal v times their spans plus o(n),
  uniformly. Use a fixed \(0<v<1/2\).
* Every interval of span S of order n has substitutions realizing
  all integers in \([vS+\epsilon n,S-\epsilon n]\), avoiding W
  and otherwise missing the rest of L, for each fixed positive
  \(\epsilon\) and sufficiently large n. In a bipartite graph
  just the span parity suffices since every ear then has that parity.
* Additionally use (9) of [weighted crossings](weighted_crossing.md#application-to-proper-crossings)
  for W with all foot incidences. Its comparison hypotheses hold
  at every finite order when \(N=\infty\), for example.
  Alternatively impose that estimate directly.

Translate by a and divide positions and lengths by n. Pass to
a subsequence on which feet converge in Hausdorff distance to
a compact F in [0,1] containing 0 and 1, normalized dyadics
converge locally away from zero to \(\mathcal D=\lambda 2^{\mathbb Z}\),
\(1\le\lambda\le2\), and the closed sets of achievable triples
of foot positions and prices converge. Include both orientations
and append diagonal triples of price zero. All triples are in
the compact unit cube.

**Theorem.** Isolated points are dense in F. Every isolated point
x has a distinct isolated partner y with
\[
       (1+v)|y-x|\in\mathcal D,\qquad
       \mathcal P(x,y)=\{v|y-x|,\ |y-x|\},                     \tag{1}
\]
where \(\mathcal P\) is the set of limit prices. Both endpoints
of this gap occur as limits and no intermediate normalized price
can occur. See [the middle window](mixed_window.md) for the exclusion of
such pairs with the physical comparisons.

## Continuity and cuts

For \(S=|y-x|>0\) every price p satisfies
\[
             vS\le p\le S,\qquad
             (p+vS,p+S)\cap\mathcal D=\varnothing.            \tag{2}
\]
A dyadic strictly inside gives a physical cycle by using the
actual ear and a substitution on L of exactly the required
length. The interiors are disjoint. Price sets are nonempty by
connectedness.

The menus are 1-Lipschitz in each foot for Hausdorff distance.
To replace x by another foot x' take a path from x' to the internal
part of the ear, staying in W and stopping at first hit. This
approach and the old section back to x give a proper ear of length
at most the displacement of x. Replacing that section therefore
changes the price by at most the displacement. For x'=y use
the span bound directly. This works both ways and passes to
the limit. In particular **any** approximating feet for a fixed
pair realize its entire menu in the limit. Approximate each desired
triple by Hausdorff convergence and move its two feet successively.

Write \(m(x,y),M(x,y)\) for the least and greatest prices.
For a clopen nontrivial partition \(F=X\sqcup Y\) and continuous
real functions on the respective parts we have
\[
  \max_{X\times Y}(M/2+\alpha(x)+\beta(y))
  \ \ge\ \min_{X\times Y}(m+\alpha(x)+\beta(y)).              \tag{3}
\]
Partition the actual feet by their nearest limits, assign costs
by the same rule, add constants on the two sides to make them
nonnegative and round in the original units. The constants cancel.
Use (9) of the cited proof with length bound n and at most
\(n+1\) labels. The loss divided by n goes to zero. Compactness
and menu continuity give (3).

Call a pair mixed if it satisfies (1). At the indicated resonance
these are the only possible prices by (2). At slightly larger spans
a price near the lower endpoint would have the old resonant dyadic
in the interval (2), since \(p+S'\ge(1+v)S'\). At slightly smaller
spans a price near the upper endpoint would do so since
\(p+vS'\le(1+v)S'\). Both ends of a mixed pair are therefore
isolated by continuity.

## A dyadic common to the entire menu

At a nonmixed pair there is a unique \(D\in\mathcal D\) such
that all prices satisfy
\[
       D\le p+vS,\qquad p+S\le2D .                            \tag{4}
\]
For nonresonant S, D is the greatest dyadic less than
\((1+v)S\), by (2) and \(p+vS\le(1+v)S\le p+S\).
At resonance use the lower or upper dyadic interval according
to the single price. This choice is locally constant amongst
nonmixed pairs away from the diagonal by passing (4) to a
limit and using uniqueness. Hence
\[
    M/2 \le \min(S/2,D-S/2)\le D/2
                \le \max(vS,D-vS)\le m .                    \tag{5}
\]
Equality at \(M/2=D/2\) forces \(M=S=D\). Equality at
\(m=D/2\) forces \(m=vS=D/2\). They cannot both hold at
one pair. Hence if x is isolated and has no mixed partner,
apply (3) with \(X=\{x\}\) and
\(\beta(y)=-(M(x,y)/2+m(x,y))/2\). The strict separation
is uniform by compactness, a contradiction.

Here is a bound on jumps of D with one foot fixed. Take
\(x,x'\) on the same side of y and suppose
\(S'=|x'-y|<|x-y|=S\). If their dyadics differ, the larger
one D belongs to S, and at \(S'\) we have \(p'\le D-S'\).
At S we have \(p\ge D-vS\). By the menu bound
\(S-S'\ge S'-vS\). Thus
\[
             |x-x'|\ \ge\ c S',\qquad
             c=\frac{1-v}{1+v}>\frac13 .                     \tag{6}
\]

## Small internal gaps force equality

F contains no nontrivial interval. Otherwise take y in one and
let x vary continuously on one side up to y in the interval.
There are no mixed pairs there, so D stays constant but must
tend to zero.

Use compact clusters X consisting of all F points in a closed
interval with ends in F, separated by positive distance G from
the nonempty remainder Y. A gap of X is an open complementary
interval between its endpoints. Suppose X contains no isolated
points of F. If all its gaps have length strictly below cG,
then for each y outside X there is just one \(D(y)\) on X.
Indeed the locally constant function there has finite range,
and a change would occur across a gap. To see this take the
first point with value different from the left endpoint and
the last preceding point with the original value. This would
violate (6).

We then have some \(y\in Y,\ x,x'\in X\) with
\[
        M(x,y)=|x-y|=D(y),\qquad
        m(x',y)=v|x'-y|=D(y)/2.                             \tag{7}
\]
Otherwise \(\max_{x\in X} M(x,y)/2 < \min_{x\in X}m(x,y)\)
for every y by (5). These are continuous functions of y, so
we can again take their negative midpoint for \(\beta\) with
\(\alpha=0\) in (3). In particular x and x' in (7) are distinct.

## Equality forces an interval of saturated pairs

Let \(M(x,y)=|x-y|=D\) as in (7) and orient so \(y<x\).
Take actual long ears P converging to this triple. Use rescaled
length coordinates on P from y. For every z in F sufficiently
near x on either one side we can approach P from a foot tending
to z with a first-hit path having limiting price zero. For
\(y<z<x\) join this approach independently to both parts of P.
Since the two span bounds sum to D, the approach has price
tending to zero and the contact coordinate tends to \(z-y\).
For \(z>x\) close enough put \(h=z-x\). By (4) the y,z
price is at most \(D-h\), while the x,z price is at most h.
Again the bounds sum to D and the contact tends to \(D-h\).
These arguments use just proper ears in W. They apply to fixed
z and leave the sequence of long P unchanged.

For two distinct such z on the **same side**, the approaches
have distinct limiting contacts. Their interiors are disjoint
eventually. Otherwise the two feet would have ambient distance
o(n) in the original units. Use the P interval between contacts
and both approaches. We obtain a price equal to the displacement
of the two feet. Thus on either open side near x every pair is
saturated, meaning \(M(s,t)=|s-t|\). As x is nonisolated in
the clopen set X, there is a nonempty relatively open part of
X with every pair saturated.

## A compact difference argument

We give details of the thickness argument needed twice below.
In any relatively open nonempty part O of F without isolated points
there are arbitrarily small nondegenerate clusters wholly inside
O. Use complement points on both sides of two nearby points,
since F contains no interval. There is also the following
version with gaps under control. Separate F at all gaps of length
at least g for \(g\downarrow0\). The largest diameter of any
remaining cluster tends to zero. Otherwise limiting distinct
endpoints enclose an interval without any open gap. The cluster
containing a chosen point of O will therefore be inside O with
all internal gaps shorter than g and exterior separation at
least g.

Suppose that throughout O every sufficiently small cluster has
a gap of length at least c times its exterior separation. Choose
such a small cluster I by the last construction. Split I at a
largest gap of length l, and repeat on both children, always
retaining the F points on each side. The two child clusters
have exterior separation l, since all earlier splitting gaps
are at least as large. Each has a gap of length at least cl.
Both have positive width because there are no isolated points.
All descendant gaps at depth j have length at least \(c^j l\).
Consequently each child's width exceeds l, since even the sum
through a sufficiently large finite depth is at least
\[
                     cl\sum_{i=0}^k(2c)^i > l
\]
for suitable k, using \(c>1/3\). This holds at every node.

Take a positive \(s<\operatorname{diam} I\) with
\((1+v)s\in\mathcal D\). Start with two copies of the hull
of I. Repeatedly split whichever copy has the larger current
maximal gap. The other hull has width greater than this gap.
This is true initially and remains true since every new hull
has width greater than the splitting gap and the splitting gaps
never increase. The two new intervals of possible differences
of real positions in the hulls thus overlap in their interiors.
Choose a child keeping s strictly interior to the difference
interval. Both copies must shrink to points since an infinite
nested descent has gaps tending to zero and no interval survives,
while a fixed nondegenerate hull has a positive gap and would
be chosen eventually. We have obtained a pair of points of F
at distance s approximated by pairs with spans strictly larger
and strictly smaller than s, using endpoints of the chosen hulls.
This is impossible by (2) and menu continuity. The approach
from below excludes the upper price and that from above excludes
the lower, and resonance permits no other price.

## Conclusion

If some nonempty relatively open O has no isolated points, the
compact difference argument gives a cluster X in O all of whose
gaps are shorter than c times its exterior separation. Apply
(7) and the first-hit construction to find a nonempty relatively
open saturated part inside O. Take a nonempty relatively open subset whose closure stays
inside that part. Every sufficiently small cluster there must have
a gap of length at least c times its exterior separation. Otherwise
apply (7) to clusters there with diameter tending to zero. Indeed
\[
        |x-x'|=D(y)(1/(2v)-1)
\]
by (7), so y would also be in the saturated part eventually.
But at \(S'=|x'-y|=D(y)/(2v)>D(y)\), (4) requires
\(M(x',y)\le2D(y)-S'<S'\). This contradiction provides the
required gap condition on the smaller open part. Apply the compact
difference argument there once more. This proves the theorem.

For \(v=1/2\) with the full three-neighbor condition of the
line application, [the unspecified-exit mesh](some_exit.md)
already precludes the law. Apply it with coordinates half the
line indices and error o(n), using [the logarithmic exit estimate](terminal_losses.md)
for the components off each vertex with their actual labels.
The feet are then dense on the normalized interval, contrary to
(2) and continuity as above. This separate endpoint argument
does not require a second path law.

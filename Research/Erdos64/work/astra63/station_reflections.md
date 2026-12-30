# Consecutive powers without a period assumption

30 December 2026 UTC. This is an alternative to the
order hypothesis of [station projection with arbitrary
prices](station_price_gcd.md). Its input is the number
of different **signed station residues**, rather than
recurrence of a particular one. No lower bound on the
power of two dividing an individual arm is required.
The argument uses only elementary operations on finite
sets of residues and entropy on the physical rail.

## 1. Many signed residues

Use precisely the label set, disjoint private records,
opposite-tip visit rule, prices and scales
\(m,d,B,F,U\) of [station projection](station_projection.md)
and [the full menu test](station_price_gcd.md#1-statement).
For each pair \(x,y\) with through menu M, choose
\(p\in M\) and put
\[
 g=\gcd(2p,\{b-p:b\in M\}),\qquad
 q=2^{\nu_2(g)},\qquad u=g/q,\qquad
 k=\lceil\log_2(2u)\rceil .
\]
In \(\mathbb Z/g\mathbb Z\) put \(S=X\cup(p+Y)\),
where X and Y are the available prices of actual
H-arms from x and y. A tip can have no arm.
The two orientations of a record differ just by
translation of S by p, since \(2p=0\) in this group.

Suppose each record satisfies
\[
                    |S|\ \ge\ g/2-u/(100k).                   \tag{1}
\]
Then for large m there are fewer than \(m/F\) records.
The odd part u can have arbitrary doubling period.
When \(g\) is odd or has bounded two-part, the permitted
deficit has order \(g/\log(2g)\).

There is a stronger form even for large q. For
\(j\in\mathbb Z/q\mathbb Z\) write \(a_j(S)\)
for the size of S in class j. In place of (1)
one may use
\[
       |S|\ge g/2-g/(10000k),\qquad
       \sum_j\min(a_j(S),a_{-j}(S))\ge g/100 .                 \tag{1a}
\]
This too is orientation independent since \(2p\)
is a multiple of q. A family satisfying either rule
can use one common rule at loss at most two.

## 2. A short list of required tests

Write \(t=u/(100k)\).
Take sets \(S_*,S_0,\ldots,S_{k+1}\) satisfying (1)
in the same group of order g. For any dyadic R divisible
by q put \(D_j=2^jR\). At least one of
\[
 \begin{split}
     D_j&\in S_*+S_j &&(0\le j\le k+1),\\
     D_j&\in S_j+S_{j+1} &&(0\le j\le k)
 \end{split}                                                   \tag{2}
\]
holds, with tests in the group.

Indeed set \(T_D(S)=\overline{D-S}\) there.
This is an isometric involution for the distance given
by the size of the symmetric difference. If a pair
\(S',S''\) misses D in its sumset, \(S''\subseteq
T_D(S')\) with distance at most \(2t\).
If all tests fail, reflecting twice at the same D gives
distance at most \(4t\) from \(S_*\) to each
\(S_{j+1}\). The first line then gives
\[
                 |S_*\triangle T_{D_j}(S_*)|\le 6t
                          \quad(1\le j\le k+1).
\]
Composing consecutive reflections bounds the distance
from \(S_*\) to its translate by \(D_j\), \(1\le j\le k\),
by \(12t\). Their subset sums give every multiple of q,
since \(2R/q\) is coprime to u and \(2^k\ge u\).
Thus all these translations cost at most \(12kt\).

On the subgroup of multiples of q the first reflection
bound forces \(a=|S_*\cap q\mathbb Z/g\mathbb Z|\)
to satisfy \(|2a-u|\le6t\). The average symmetric
difference on just this subgroup, over its translations,
is \(2a(1-a/u)>u/3\), contradicting \(12kt=0.12u\).
This proves (2), including the case of identical sets.

Under (1a) repeat with \(t=g/(10000k)\).
The first approximate reflection at \(D_1\)
implies
\(\sum_j|a_j+a_{-j}-u|\le6t\) for \(a_j=a_j(S_*)\).
Thus
\[
       \sum_j\min(a_j,u-a_j)\ge g/100-6t.
\]
The average distance over translations by multiples
of q is \(\sum_j2a_j(1-a_j/u)\), at least this
last lower bound. Again this exceeds \(12kt\).

## 3. Light bin pairs

Use [the original bins](station_projection.md#2-initial-bins)
and fix p and g. All such thinnings cost fixed powers
of F. In the common price window
\([K D_0/z^{.001}, K D_0/2]\) of the light case there
are \(k+2\) consecutive dyadics \(D_j=2^jR\) with
\(q\mid R\), since \(k=O(\log(2F))=o(\log z)\).
Apply (2) to the same S at every entry. For each record
fix a successful target, the two endpoint roles, and
the actual arm prices realizing the test as in
[the signed-coordinate rule](station_price_gcd.md#4-the-full-record-test-in-signed-coordinates).
Thin to common such choices, again losing only a fixed
power of F. This can be done before the bin orientation
and multiplicity split. Choose the orientation for the
light termination, fixing p and g throughout.

If the records of multiplicity at most \(B/z\) in the
thinned family have at least half the remaining mass,
use [the light-chain proof](station_price_gcd.md#2-bins-and-the-light-case)
with this target already chosen. The period hypothesis
was used there only to find a target in that window.
Both the extra whole crossing for an opposite finish
and the true menu changes for the correction modulo W
are unchanged. Thus this case is excluded.

## 4. End record and two spare crossings at a heavy pair

Follow the [heavy-pair construction](station_price_gcd.md#3-heavy-pairs).
In particular keep the two bin colors and coordinate
classes modulo \(2p\) on each bin, take a matching of
heavy bin pairs, keep complete pieces of length
\(W=\lfloor\sqrt U\rfloor\) away from H, and use red
pieces with active bins and disjoint blue pieces with
the corresponding passive bins. Choose any seven
retained links per selected bin pair. The five-link
gain test uses the common p and all true through choices
of the relevant links, so gives difference gcd g and
a nonzero gain of a common sign \(\sigma\) after a
constant thinning.

Use the middle one of the seven links, in active order,
to mark an active site x. Retain its **whole** signed
station set S. We do not require the heavy finish to
use an arm from the earlier thinning. For an interval
between two such markers at positions \(x_i<x_j\),
each endpoint can independently take any element of
its S as a terminal charge modulo g.

* For an X choice use the actual arm from that x, with
  its possible visit to its own y on the blue bin.
* For a \(p+Y\) choice use, toward the terminal label,
  a crossing at price p from a **different** one of
  the seven links, a passive turn to the marked link's y,
  and its actual Y arm. Choose the spare active site
  strictly after x at the left end and strictly before x
  at the right end. Shorten the red interval to start
  or end at that spare site. The optional x visit
  in the Y arm is therefore outside the shortened
  interval. Both the passive turn and the displacement
  on the red interval are zero modulo \(2p\).

The two endpoint pairs use separate blue bins, also
distinct from those for all intermediate marks. Their
arms and crossings are on separate private records.
The achieved price before any intermediate changes is
\(x_j-x_i+C_{ij}\), where \(|C_{ij}|\le4B+4F\) and
\(C_{ij}\) has the chosen sum residue modulo g.
For interior marks we still have, simultaneously, all
increments
\[
          \sigma g a,\qquad C_1 B^2\le a\le(j-i)/4,\quad
                         a\in\mathbb Z                         \tag{3}
\]
once the marker rank gap exceeds \(C_0B^2\),
by the signed interpolation in the heavy-pair proof.
All markers kept in a red piece are thinned to one
coordinate residue modulo \(2p\), as before. There
remain \(\Omega(m/(WB^2))\) different red pieces with
at least \(W/B^3\) retained marks each, since the
initial losses are fixed powers of F and \(F=B^{o(1)}\).
Here and below all comparisons are among the retained
marks. We can fix their common active orientation even
if this interchanges the two roles of an original pair.

## 5. All displacements in one red piece

Enclose one such red piece in a half-open interval of
dyadic length between W and \(2W\). Put
\[
   l=\lceil10\log_2 B\rceil,\qquad
   L=2^l,\qquad \theta=2^{-\lceil6\log_2 B\rceil},\qquad
   \delta=1/(1000(k+3)).
\]
There is a dyadic parent of length
\(T\in[W^{1/3},W^{2/3}]\) with at least \(T/(8B^3)\)
marks and discrepancy at most \(\delta\) in total
variation across its L equal children.

Indeed take successive levels separated by l inside
that range. If every sufficiently dense cell at each
level were discrepant, the relative entropy increment
under each subdivision would be at least \(c\delta^2\),
since at least half the original mass is in cells of
that density. The total increment is \(O(\log B)\)
by the initial density and distinct integer coordinates,
as in [the one-pair calculation](ordered_donor_turns.md#6-choosing-the-turns-without-a-price-regularity-assumption).
Here \(\log W\asymp(\log B)^5\) and
\(k=O((\log B)^{.01})\), so
\(\delta^2\log W/l\gg\log B\).

Write \(e=T/L\) and \(R=T/2^{k+4}\). Then \(q\mid R\)
and
\[
               R\ge T/B,\qquad \theta R\gg e,\qquad
                          e\gg B^4 .
\]
Let \(D_j=2^jR\) as in §2. Choose a child with index b
in the first quarter (zero based) and also take children
with indices
\[
               b_j=b+(1-\sigma\theta) D_j/e
                         \qquad(0\le j\le k+1).
\]
These are integers and within the parent. We can
select b so every indicated child has a mark and
every pair in (2) has **at least** \(D_j/(32B^3)\)
marks strictly between its two child cells.

Here are details to account for small displacements
as well. The sum of deficits of child probabilities
below \(1/L\) is at most \(\delta\), so at most
\(\delta L\) children are empty. For any of the
\(2k+3\) indicated pairs the child displacement is
\(a=(1-\sigma\theta)D_j/e\). Average the sum of
deficits over the \(a-1\) intervening cells as b moves.
The total over all b in the first quarter is at most
\(a\delta\), since a given cell occurs in at most a
such intervals. Fewer than or equal to \(4\delta L\)
choices can have this sum greater than \(a/(4L)\).
For every other b the intervening cells carry probability
at least \(D_j/(4T)\) for large m, since \(a\to\infty\).
The claimed count follows by the parent density.
The exclusions for empty children and all these pairs
together cost less than \(L/4\), as required.

Take one mark from each chosen child and apply (2)
to their respective signed sets. For the resulting
pair of mark positions \(x_i,x_{i'}\), and target
\(D_j\), one may fix its two endpoint charges so
\(D_j-(x_{i'}-x_i+C_{ii'})\) is divisible by g.
Furthermore
\[
    \frac{\theta D_j}{2}
    <\sigma(D_j-(x_{i'}-x_i+C_{ii'}))<2\theta D_j
\]
because the child rounding error is at most e and
the entire endpoint correction is at most \(4B+4F\).
After division by g these bounds fit (3), since
\(g\le2F\), \(D_j\ge T/B\), and the marker rank gap
is at least \(D_j/(32B^3)\). This realizes a genuine
dyadic in the required physical test.

Either we already have a dyadic cycle at one label
or these red pieces give actual power paths between
distinct labels. Their supports are disjoint off H
because all blue bins were matched and are off the
red pieces. Their number is much larger than
\(O(|H|\log(2m))\), contrary to fixed-power
projection. This proves §1.

## 6. The remaining large-power price in a whole folded region

Use [the fully restored two-ended region](folded_residues.md#1-a-finite-folded-lemma)
and the price and privacy conditions of
[its rail application](folded_residues.md#2-consequence-on-a-rail).
In particular all H incidences of each open region
are recorded, and every proper passage between distinct
contacts there costs at most \(F/2\). Use all relevant
true through prices and terminal arms in M and S.
After the failed folds, (1), (1a), and the short-period
projection, leave aside
\(O(m/F+(1+|H|)\log(2m))\) records.
On every remainder
\[
              \operatorname{ord}_u(2)>(\log_2 B)^{.1},
                          \qquad u\to\infty .
\]
Let b be its largest through price. There is a maximizing
through path with the following property:

* At \(\Omega(b/\log(2u))\) different positions there
  are private off-path arms to the folded apex of
  actual power price **greater than \(g/2\)**. They
  may be taken mutually disjoint off the apex.
  After unfolding these are real arms to H at those
  same prices and different arms may reach different
  actual labels.
* More locally, choose power offers with the permitted
  conflict matching as below. In **every** interval of
  \(\lfloor g/2\rfloor\) consecutive internal positions,
  the number unserved or having chosen power above \(g/2\)
  exceeds \(g/(20000k)\). The same holds if an outer
  endpoint is included and counted as unserved.

Here is the verification. Work in the through core
on removing the apex. Supply one restoring arm at
each internal bivalent as in the folded lemma.
The [large-gcd service proof](large_gcd_service.md)
applies with modulus g, since all through prices
are congruent modulo g. It loses at most \(100b/g\)
internal positions and supplies the others by
restoring arms or by spare offers in unused parallel
alternatives. We use a maximizing path chosen with
the following refinement. In each parallel decision
of length below g (maximum terminal length there),
every through path has exactly that length, by
congruence. Choose the unused side so its two
positive images do not coincide, then recurse on
the traversed side. This is possible by
[the positive choice](folded_residues.md#the-positive-images).
The decisions and continuations in the exact pieces
stay at their maximum. No length at least g can
support a collision of the two positive images
at prices both at most \(g/2\), since the poles
are that far apart on the chosen path.

Consequently the integer images \(i+c_i\) of
**all** served positions with price \(c_i\le g/2\)
are distinct. Private arms cannot have such a
collision, by the dyadic at twice the larger
power. We do not assume that both images for
a conflicting pair are independently usable.
Each individual offer gives both \(c_i+i\)
and \(c_i-i\) in S as in
[the signed rule](station_price_gcd.md#4-the-full-record-test-in-signed-coordinates).
In fact the two approaches along the chosen path
are genuine and in this use do not even visit
the opposite pole.

Write \(l=\lfloor g/2\rfloor\). Suppose an l-position
interval has at most \(g/(20000k)\) unserved
positions and prices above \(g/2\) together. All
remaining positive images lie in an integer interval
of length less than g, so they are different even
after reduction modulo g. This gives
\(|S|\ge g/2-g/(10000k)\) for large u.
At least \(g/8\) remaining positions have price
**at least q**. Indeed for q above one, sites of
smaller price have the two integer placements
\[
                          i+c_i,\quad i-c_i+2q .
\]
These are distinct at each site. Different private
arms cannot have coincident placements, by the two
dyadic tests at twice the larger power and at \(2q\).
In the opposite-sign test \(c_i+c_j\le q\) implies
a strictly positive intervening distance. Within
a conflicting pair there are at least three
different placements because their two sums are
\(2i+2q\) and \(2j+2q\). Thus at most
\((2/3)(l+2q)\) sites can have these smaller prices.
Here \(q=o(g)\). For \(q=1\) there are none.

For each j modulo q let \(r_j\) count the positions
in class j of the interval with \(q\le c_i\le g/2\).
These powers are divisible by q. Each gives a positive
image in class j and a negative image in class
\(-j\). On this interval the negative images too
are in an integer interval of length below g.
At worst each occurs twice, since only a conflicting
pair can collide. Consequently \(a_j(S)\ge r_j\)
and \(a_{-j}(S)\ge r_j/2\). Summing proves (1a),
which was excluded. This proves the local assertion.

Finally \(g\mid2b\) ensures \(b\ge g/2\). Partition
the first b positions into full intervals of l
positions, dropping any last remainder. There are
at least \(b/g\) full intervals. Their unserved
loss is at most \(1+100b/g\) in total, negligible
against \(b/(20000k)\). A further factor two
suffices to keep just one site per conflict.
The claimed arms are therefore genuinely simultaneous
off the apex. In particular a fully folded case with
**all** these powers at most \(g/2\) is eliminated
without any bound on the odd doubling period.

This is a reduction to a large number of individually
costly restorations or unused-branch powers. The
argument does not exclude those costs or grant an
upper price bound at an arbitrary occupied receiver.


The [finite checks](check_station_reflections.py)
and [output](check_station_reflections.txt) cover the
forced reflection chains for half-size sets up to
modulus sixteen, translation identities in a wider
range, and sample angular coordinates and signs.
They do not check the graph hypotheses or asymptotics.


## 7. At least three power prices in a quantitative sense

Take the selected passage on any surviving record
of §6. Among its internal positions take the open
interval \(ag/2<i<(a+1)g/2\), for any nonnegative
integer a with \((a+1)g/2\le b\). Its number of
integer sites differs from \(g/2\) by at most one.
In **each** such interval at least \(g/(50000k)\)
sites are unserved or have their chosen power
outside any two prescribed powers. One may even
prescribe the two separately in each interval.
This conclusion uses the two signed prices at
a fixed actual station, not independence of its
two approaches.

Indeed in the interval the images \(c+i,c-i\)
of all occurrences of a fixed power c are mutually
different modulo g. Equality of opposite signs
would require \(i+j\equiv0\bmod g\), whereas
\(ag<i+j<(a+1)g\). For \(c\ge q\) their class
counts modulo q are symmetric under negation.
Thus if this power occurs r times then
\[
                       r<g/4-g/(20000k).
\]
Otherwise \(|S|\ge2r\) and
\(\sum_j\min(a_j(S),a_{-j}(S))\ge2r\), giving
(1a).

For a fixed \(c<q\), two occurrences at separation
\(2c\) would close to \(4c\), unless their offers
are a permitted conflicting pair. For the following
count that exception can be handled without any
independent-use assertion inside a pair. Such a
pair is at the ends of a traversed parallel
factor of length \(2c<g\), because u is large.
That factor must be exact by congruence.
Its two genuinely private alternatives of length
\(2c\) would themselves give a forbidden cycle
of length \(4c\). Hence the separation is excluded
even in this case. Along each residue class modulo
\(2c\), at most half of the sites, rounded up,
can carry price c. The count is at most \(g/4+1+c\).
In particular one such small price and one price
at least q together still leave the claimed deficit,
since \(q=g/u=o(g/k)\). Two prices below q satisfy
the stronger two-placement bound
\((2/3)(\lceil g/2\rceil+2q)\) from §6. Two prices
at least q satisfy the first count twice. This
proves the assertion.


## 8. Increase the modulus to the true maximum

The large-power conclusion of §6 admits the following
stronger form. Discard another \(O(m/F)\) records.
Each remaining record has a **single maximizing
through passage of length b** with
\(\Omega(b/\log(2b))\) mutually private power arms
off that passage of price **strictly greater than b**.
The same designation can be used for §6. Thus its
expanded interior alone has order
\(\Omega(b^2/\log(2b))\). Its proper arm maximum over
both tips is greater than \(3b/2\), by taking the longer
approach followed by one such arm. These are claims
about actual prices, not just maxima in an abstract
decoration. The larger power may include a prefix
in an unused branch.

For the proof use **only** the price b in the crossing
test of §1, keeping the actual arms available at both
tips. Write
\[
 G=2b,\quad Q=2^{\nu_2(G)},\quad u'=G/Q,\quad
 K'=\lceil\log_2(2u')\rceil .
\]
In §6 we have \(g\mid G\), so \(u\mid u'\), in
particular \(u'\to\infty\). Both station tests
(1),(1a) at modulus G cost \(O(m/F)\) more records.
The new signed set uses \(b+Y\) in place of \(p+Y\).
The two signed coordinates for every arm on a
maximizing through passage are still exactly right,
since one approach has length i and the other
\(b-i\). No station on a shorter traversal is used
for this assertion.

The service proof itself still uses the full-menu
modulus g. Remove both offers of any conflicting
pair with *equal positive integer images* in a
parallel decision of length at least g. These cost
\(O(b\log(2g)/g)\) offers. Indeed the length is the
difference between two powers. In a dyadic range
\([D,2D)\) there are \(O(\log(2D))\) such lengths
and at most \(b/D\) decisions of each length on the
route by strict nesting and disjointness. Sum from
the dyadic range containing g, as in the
[variable tie correction](unbounded_window_moduli.md#2-near-total-power-service-when-the-gcd-grows).
At all smaller decisions we already ensured the
positive choice. The total omissions, including
unserved sites of §6, are
\[
          O(1+b\log(2g)/g)=o(b/K').
\]
Here \(K'=O(\log(2F))=O((\log B)^{.01})\)
and \(g\ge u>(\log B)^{.1}\).
This is why we first used the complete price menu.

Now use the local argument from §6 with modulus G
on all b positions, including the left endpoint as
unserved. Its only inputs after the choice of offers
were positive injectivity at small prices, the
conflict matching and the two signed images. We
obtain at least \(G/(20000K')\) omissions or
positions with power above \(G/2=b\), so the latter
occur at \(\Omega(b/K')\) positions even after
thinning to exclude paired conflicts. The arms
contribute their actual internal vertices off both
the passage and the folded apex, proving the order
bound after unfolding.

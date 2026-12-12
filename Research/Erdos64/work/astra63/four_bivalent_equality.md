# Equality in the four-bivalent estimate

Use [the two-spare theorem](two_spare_detour.md) with
exactly four bivalents and with \(s,t\) two of them.
In particular \(X\) is simple, 2-connected, dyadic-free and
of order below the [one-defect minimum](detour_margin.md).
The two other bivalents are called spares.

**Reduction.** Suppose that the simple \(s,t\) lengths
have minimum \(d\) and maximum \(b=2d-2\).
Then one of the following descriptions holds.

* The chorded hexagon \(0,1,\ldots,5,0\) with chord
  \(02\) and terminals \(1,4\), up to isomorphism.
* Two disjoint 2-connected graphs \(Y_1,Y_2\) each
  have two specified ends of degree at least two and
  exactly one further bivalent, all other degrees at
  least three. Their two simple end-path spectra \(L_i\)
  have **the same** minimum \(r\ge7\) and maximum
  \(2r\). Join one end of each graph through \(s\)
  and the other ends through \(t\) using disjoint links
  as follows. Each link either has two edges with its
  terminal in the middle, or is a triangle containing
  the terminal, with a single edge from each other corner
  to its respective graph end. These are all the edges
  outside the two graphs.

In the latter case, with \(j\) of the links using a
triangle, \(d=r+2+j\). Every sum
\[
                L_1+L_2+\{4+j,\ldots,4+2j\}             \tag{1}
\]
is realized by a simple cycle. In particular these sums
avoid the dyadics. Conversely, two such dyadic-free pieces
for which the sums avoid dyadics produce equality by the
indicated construction, subject to the order bound.
Indeed an \(s,t\) path takes exactly one piece, using
one to two edges more at each triangular link than at a
two-edge link. A simple cycle outside a piece is either
a triangle or uses both pieces in full end-to-end passages.
The construction preserves 2-connectivity by the one-deletion
test. This is a reduction to a pair of simultaneous
[one-spare equalities](spare_detour.md), without a claim
that large pairs satisfying (1) exist.

The proof uses computer-assisted dependencies of the detour
theorems. It requires no assumption of cubicity and no
leastness among graphs attaining equality.

## Private pieces and the alternatives before the chain

Use the private two-contact surplus \(\sigma=B-2m+1\)
for maximum \(B\) and minimum \(m\). The bounds with
zero, one and two spares inside are respectively zero,
minus one and minus three. Ordinary nonedges have surplus
at least two. These apply on every proper piece directly
by the proved results and the
[block count](two_spare_detour.md#debiting-the-spares).
Two cases of equality in that count will be useful.

* A piece with one spare and surplus minus one is either
  a two-edge path or a single nonbridge block \(Y\)
  between two leaf edges. The block contains the spare
  off its ends and has maximum twice its minimum.
* A piece with two spares and surplus minus three
  likewise has a single block with both spares off its
  ends, between two leaf edges. Its minimum is at least
  five since in the block equality \(b'=2d'-2\)
  requires \(d'\ge3\). Indeed \(d'=2\) would force two
  internally disjoint two-edge paths and a square.

For the first assertion an ordinary block would contribute
at least two extra units, and for the second, splitting
the spares between blocks or bridge junctions would cost
at most two units. With no nonbridge blocks, only chains
of edges separated by the spares are possible.

As above \(d\ge3\). If \(X-\{s,t\}\) is disconnected,
each component sees both terminals and needs at least
one spare since each transit has minimum at least \(d\)
and maximum at most \(2d-2\). Hence there are two and
both have surplus minus one at minimum \(d\).
This gives the two pieces with \(j=0\).

Otherwise prune the arms as in
[the main reduction](two_spare_detour.md#reduction-to-the-separator-chain).
There are exactly two marks on each side by bivalence of
the terminals. The arm notation there gives for each
crossing of length \(h\)
\[
               z_{ij}=d-a_i-b_j,\qquad
               z_{ij}\le h\le2z_{ij}-\sigma_i-\tau_j .
\]

### Two common marks

At a common mark \(x\) we have \(z_{xx}\le0\) and
at least one of its arms contains a spare. Otherwise both
arms would be bare, contrary to distance. With two common
marks \(x,y\), each gets one spare and its other arm
must be bare. Applying the upper bound both ways to any
positive path between them gives \(2h\le2\), requiring
an edge, both spare-arm surpluses minus one, and both
common \(z\)'s zero. Thus the edge is a bridge. Deleting
\(x\) or \(y\) leaves a connected core since each
remaining component has to contain the surviving marks.
Hence these are the only two sites. The two nonbare arms
have minimum \(m=d-1\). They cannot be on opposite sides,
since their two maxima with the central edge would give
\(4m-3>2m=b\). Thus there is a terminal triangle on
one side and two equal-minimum pieces on the other.
At \(m=2\) this is the chorded hexagon. Otherwise this
gives \(j=1\).

### Exactly one common mark

Use \(x\) for the common mark and \(i,j\) for the other
left and right marks. The [two orders](spare_detour.md#pruning-and-the-common-marks)
\(x,i,j\) and \(x,j,i\) give
\[
             2z_{ij}+2\le2z_{ij}+2z_{xx}-\Sigma
\]
for total arm surplus \(\Sigma\). Thus \(z_{xx}=0\)
and \(\Sigma\le-2\). All ordinary arms must be bare.

If both arms at \(x\) contain spares, each has surplus
minus one and \(i,j\) are bare. The two-order estimate
is tight, so \(xi,xj\) are edges and the \(i,j\)
legs each cost \(d-2\). Now \(4\le d\le4\) by the
two minima at \(x\) and the two-edge route via \(x\).
This gives a square with either leg.

Otherwise let the right arm at \(x\) be bare. The
\(x,i,j\) route costs at least two, at most
\(2(1-b_j)-\sigma_x-\tau_j\). Thus the left arm at
\(x\) must contain both spares, since a single one
gives at most one with bare \(j\), and a nonbare \(j\)
would have \(b_j\ge2\) if its surplus is negative.
Now both other marks are bare. The route cannot cost
two, by square exclusion with \(t\). Hence it costs
three and \(\sigma_x=-3\), forcing \(a_x\ge5\)
and \(d=a_x+1\ge6\). But its final \(i,j\) leg
gives \(d\le4\).

### Disjoint marks

In the cutvertex or no-interior-pair case the
[four-port comparison](spare_detour.md#the-interior-pair)
gives \(\max(p,q)\le-\Sigma\le3\).
The larger matching sum is at least three by square
exclusion. Thus a single arm has surplus minus three
and minimum at least five, and all others are bare.
A proper path between opposite bare marks costs at most
two, giving \(d\le4\). But a positive crossing from
the long arm then has length at most
\(2(4-5-1)+3<1\).

## The budget at equality

Use the [listed steps](core_budget.md#the-steps-and-the-numbers)
of a maximal chain with an interior pair. Retain
\(f_i,F_i,U_i,Z,H,\Phi,\Psi,I,O\) and the
[ordinary approach estimates](spare_detour.md#budget-and-ordinary-approaches)
there defined, with no new minimality assumption. Both
sides have exactly two marks, so only the local two-mark
parts of those estimates are used. At a pair sharing
only its two sites,
\[
 \begin{aligned}
       O_L+I_R+2(Z_L+Z_R-2d)&\le-4,\\
       \Psi_L+H_R+2(Z_L+Z_R-2d)&\le-4 .
 \end{aligned}                                           \tag{2}
\]
These follow by joining clean with unrestricted approaches
in the two orders, and \(Z_L+Z_R\ge2d\).

First rule out concentration of both spares in a single
piece. The opposing approaches used here are ordinary.
They have \(I\ge-1\) before a step, and \(I\le0\)
there implies \(H\ge-2,\ f_i\le4\).
After a listed step \(O\ge-1\), and \(O\le0\)
there requires a bare terminal triangle or
[the exceptional prefix D](ordinary_short_prefix.md).

* In an active overlap or disjoint interval, either input
  with \(I\ge1\) gives \(O'\ge-2\) after the cost
  of three, contradicting (2). Otherwise both \(H\)'s
  are at least minus two, and \(\Psi'\ge H+3\)
  also contradicts (2). These are the comparisons of
  [transport with spares](two_spare_detour.md#transport-at-cost-ci).
  A rung never needs a charge.
* In one whole rail of a private gap, both ordinary
  estimates after the adjacent steps must have
  \(O\le0\) and at least one must equal minus one,
  by the sum with the actual rail surpluses. Thus one
  side is a bare triangle, the other a triangle or D,
  and the opposite rail is stationary or a bare edge.
  Two triangles give \(d\le3\), yet following the
  longer rail and using both two-edge approaches gives
  at least six. With D one has \(d\le5\), yet its
  unrestricted seven-edge approach, the nonbare rail
  and the clean triangle approach give at least ten.
* In a raw arm, no initial rung would give \(H\ge-5\)
  before an ordinary interval, hence \(O'\ge-3\)
  and \(\Psi'\ge-1\). Either the opposite \(I\ge1\)
  or the opposite \(H\ge-2\) contradicts (2).
  With a rung the other arm must be bare and the charged
  arm must have \(\sigma\le-2\) by
  \(O'\ge H+1\) and \(I_R\ge-1\).
  Also \(O'\ge-4\) so \(I_R\le0,\ H_R\ge-2\).
  For its minimum \(m\), maximum \(B\) we get
  \(\Psi'\ge2B+1-2(m+1)\ge-1\).
  Indeed at surplus minus two one has \(m\ge3\),
  and at minus three \(m\ge5\). Again (2) fails.

Thus at most one spare can be charged to each piece.
The total loss is at most two. Since \(-1-1-2=-4\)
both losses must occur. No spare can be an unused
boundary vertex or inside a rung. Every nonbare arm
and every nonbare moving rail must have exactly one
spare and surplus minus one. In particular all other
arms and moving rails are edges. An approach having
used \(i\) spares has precisely
\[
          I=-1-i\quad\text{before a step},\qquad
          O=-1-i\quad\text{after a step}.               \tag{3}
\]
Indeed any gain at a gap or listed step propagates to
contradict (2), using the corresponding estimate from
the opposite side. For the initial arms use
\(I=H+1\) with \(H=\sum\sigma_i-2\).

## No ordinary disjoint interval

Take such an interval with input pair \(a,b\), output
pair \(c,d\). In this section \(d\) denotes an exit.
Use the notation of [the strict interior proof](critical_interior.md).
The two incoming values satisfy \(I_L+I_R=-4\) by (3).
The ordinary estimate \(O'\ge H+2\) and (2) give
\(H_L\le I_L-2\), and likewise on the right.
Thus \(\Phi=I\) on both sides.

Normalize each long approach length by subtracting
\(Z\) on its side and adding \((1-I)/2\).
Call the normalized unrestricted maxima \(h,k\), attained
at \(a,c\), respectively. On either side the two
normalized clean maxima sum to at most minus one.
Their minima are \(1-h,1-k\) respectively, so
\(h,k\ge3/2\). As the two shifts added sum to three,
the total normalized length of any compatible concatenation
is at most \(A+1\), using the two short joins of the
minimum matching of weight \(A\).
Thus for \(\ell=L_{ac}\), the proper maximum of that
type, one has
\[
  \ell\le A+1-h-k,\quad M\le A-1+h+k,\quad
  R_a\le A+k-h,\quad S_c\le A+h-k.                      \tag{4}
\]
Here \(M\) is the overall maximum, \(R_a\) avoids the
other input and \(S_c\) avoids the other output. These
are the same separate physical joins as in the cited
argument. When \(h,k\ge2\), equations (1),(2) of that
proof follow directly, the latter when a chart omits
\(ac\) so \(M+\ell=2A\). The remainder of that proof,
including [the case without omission](critical_no_omission.md),
only uses those bounds and the local interval hypotheses.
In particular the no-omission comparison allows \(L_{ac}\)
without requiring it to be smallest. This is impossible.

By half-integrality the only other possibility, up to
reflection, is \(k=3/2\). Then \(M+R_a\le2A+2\).
The [two-unit inequality](unprotected_plus_two.md) forces
[equality](input_equality.md) there for prescribed \(a\).
Both listed graphs have \(A=3\), so \(\ell\le1\).
In the first graph each proper maximum from \(a\)
is at least three by using the triangle. In the second
graph the only possible selected type is the edge
\(ac\) in that file's labeling. But \(R_a\ge3\)
and \(S_c\ge4\) by \(c,a,y,k,b\) in the same
labeling, contrary to (4). This excludes the interval.

## One spare in a disjoint interval

We first give a local observation. Under the usual cap,
separator and square hypotheses of
[the prescribed-input argument](unprotected_input.md),
allow one spare inside the interval and ordinary
two-contact spread at least nine. Nonedge two-contact
pieces with the spare have surplus at least minus one.
If the prescribed-input bound of \(2A+1\) fails
for \(a\), then **the opposite pair \(c,d\)
admits paths of lengths two and four**.

Follow that proof through its first junction \(v\),
first block \(C\), first contact at \(h\in C-v\),
and maximum \(t\) from \(a\) to \(v\) in the
trimmed chain \(H\). Keep the proper minima
\(u,r,p,q\) for \(ac,ad,bc,bd\) respectively.
Write \(\delta=|u+q-p-r|\). The traversal bounds
and first-junction calculation give
\[
 \begin{aligned}
 r\le R_{ad}\le u-\delta,\qquad
 u\le R_{ac}\le q-\delta ,\\
 2(p+r-A)+(u-r)+t+\sigma_h\le0 ,
 \end{aligned}
\]
where \(\sigma_h\) is the actual contact surplus.
In particular \(p+r=A,\ u-r+t\le1\). Thus \(a\)
is \(v\) itself or joined to it by a bridge of \(H\),
since a nonbridge would give length at least two.
The last block \(D\) at \(d\) has junction \(y\)
and \(a\notin D-y\).

Contacts exist in both \(C-v,D-y\), by the two
traversals there. Every choice of one in each, say
at \(h,j\), can occur on a simple \(a,d,b,c\)
traversal by the same leaf routes. Its excess over
\(r+q+p\) is at most \(u-\delta-R_{ad}\le1\).
Consequently each contact in these two interiors is
an edge or contains the spare, so at most one is a nonedge.

Suppose \(D-y\) has a direct contact at \(j\).
An \(a,d\) path through \(j\) in the last block
gives \(R_{ad}\ge q+\operatorname{dist}_H(a,y)\)
by replacing its part from \(y\) to \(j\) with \(bj\).
Hence
\(u=q=R_{ad}=R_{ac},\ y=a,\ \delta=0\).
In particular \(aj\) is an edge since any longer
prefix inside that block gives strict inequality.
If a direct contact occurs in \(C-v\), then
\(t=0,\ u=r,\ p=q\) by the first comparison and
the matching equality. Similarly \(ah\) is forced,
a square through \(b\). So \(C-v\) has just the one
contact, a nonedge with the spare. The block \(C\)
is rigid between \(v,c\) since \(R_{ac}=u\).
Every internal bivalent off \(v,c\) in that block
must be the unique contact site, since the spare is
in the nonedge contact and only that site loses incidences.
Thus \(C\) is a bridge by
[the rigid-block lemma](apex_width_one.md), using a
fresh apex joined just to an exceptional site if needed.
Now \(u=1+t\), and the contact at \(c\) gives \(p\ge2\).
If \(t=0\), also \(u=r=p=q=1\), impossible. If
\(t=1\), then \(u=r=q=2\). The last block \(D\)
would have every \(a,d\) path of length two, impossible
by square exclusion and the bridge alternative.

Therefore \(D-y\) has just one contact, a nonedge,
and all contacts in \(C-v\) are direct. This gives
\(t=0,\ u=r,\ p=q\). Every \(a,d,b,c\)
traversal is tight, so the nonedge contact has no
variation. Its minimum is two since its maximum is
at least twice its minimum minus two. The estimate at
\(D\) now gives \(R_{ad}\ge q-1\), whence
\(p-u\le1\). Each direct contact at \(h\) in
\(C-a\) gives \(R_{ac}\ge p\), hence equality
and \(ah\). Such a contact is unique by square
exclusion. All other interior sites of \(C\) off
\(a,c\) have degree at least three within the block.
Its \(a,c\) lengths vary by at most one, so \(C\)
is a bridge or triangle by
[the width-one lemma](apex_width_one.md).
A bridge gives \(p=1\) and is impossible since
\(q=p\) and the sole contact in \(D-y\) costs two.
For a triangle \(a,c,h\), the contact is at the
internal site \(h\), since a direct contact at \(c\)
would give \(p=1<R_{ac}\). Here \(u=r=1\)
and \(R_{ad}=1\), so \(ad\) is the last bridge
and \(d\) has its two-edge contact to \(b\).
Now \(c,a,d\) and \(c,h,b\) followed by this
two-edge contact give the asserted lengths.

To apply the observation, approach a disjoint interval
containing one spare from the end without any earlier
spare. Such an end exists because only one spare
remains. By (3) and the ordinary estimates no earlier
ordinary interval can occur. Thus the input is two raw
bare arms or a bare triangle followed by zero, one or two
moving edges. Another unit rung after such a triangle
would make a square, and a longer ordinary rung is too
costly. In every case \(H=-2\).
We need \(O'=-2\) by (3), whereas
\(\Psi'\ge H+3\). Thus the reversed prescribed-input
bound of \(2A+1\) must fail at the output minimizing
\(F'\), or else \(\Phi'\ge H+1\). Consequently
the two actual inputs have interior routes of length two
and four. Outside the interval they have a two-edge route
with raw arms or with at most one move from the triangle,
and a four-edge route with two moves. This closes a square
or octagon.

## Rungs and the first active interval

No disjoint interval remains. We detail all possible
initial rungs and gaps of a prefix using at most one
spare, up to its first active interval if any.
After a bare terminal triangle no bare gap to a unit
rung is possible by square exclusion. Ordinary nonunit
rungs have length at least fourteen. The estimates below
will keep \(H\ge-4\) on these prefixes, excluding such
a rung by \(O'\ge H+14\) and (3).

Two raw arms give \(H\ge-3\). If the spare is in
one of them, a first rung must be unit. Write \(m\)
for the nonbare minimum, \(B=2m-2\) its maximum.
Here \(m\ge3\) by square exclusion using the terminal
and rung. The data just after the rung are
\[
          f=(m,1),\quad F=(B,1),\quad U=(B,B+1).
\]
**No nonempty bare gap** can follow within this prefix.
If only the short side moves then \(Z'\le4\) by using
the rung for the short approach to the stationary site,
and \(\Phi'\ge B+2+2-8\ge0\). Moving only the long
side gives \(H'\ge 2B+2-2(m+2)=2m-6\).
Moving both gives \(Z'\le5\) and \(H'\ge2B+3-10\).
Each violates \(I'=-2\).

The other way to use one spare before the first interval
is the gap after a bare terminal triangle. Let the nonbare
rail have \(m,B=2m-2\), and put \(e=0,1\) according
as the other rail is stationary or moves one edge.
At the next pair
\[
 f=(m+1,1+e),\quad F=(B+1+e,2+e),\quad
 U=(B+2,2+e),\quad H=-3.
\]
With a unit rung there, \(U\) becomes
\((B+2,B+2+e)\). These formulas use the stationary
rail's unrestricted approach as clean if the other
site is fresh. Using the new rung visits both sites,
so cannot change the clean values.

If another bare gap moves just the short side,
\(Z'\le4+2e\) and \(H'\ge B-3-3e\). For (3)
we require \(H'\le-3\), so \(m=2,e=1\).
Moving just the long side gives
\(H'\ge2B+4+2e-2(m+3+e)=2m-6\ge-2\),
impossible. Moving both gives
\(Z'\le5+2e,\ H'\ge2B-4-3e\ge-3\)
and cannot end at a unit rung by square exclusion.

Thus the only continuation to another rung uses
\(m=2,e=1\) and the short-side move. The data at its
end are \(f=(3,3),F=(4,4),U=(4,6)\), with
\(H=-4\). A unit rung raises the first unrestricted
value to five. One further bare gap then has \(H'\ge-4\).
Indeed with one move the short sum is at most seven
and both clean maxima are at least five, and with
two moves the corresponding bounds are eight for
the sum and six on both maxima.
It cannot end at another unit rung, since two bare
moves between rungs give a square, and two successive
single moves between unit rungs give two triangles
sharing an edge and hence a square. This completes
the prefix analysis.

If any active interval occurs, approach an outermost
one from an end using at most one spare **including
the interval**. With at least two intervals the two
outermost approaches have disjoint charged interiors.
With one interval the assertion follows since at most
one spare is in it. If the interval holds a spare its
input therefore has \(H=-2\), giving \(O'\ge H+1\)
by [one-loss active transport](spare_detour.md#transport-across-an-interval-containing-the-spare).
If ordinary, [strict active transport](strict_active.md)
gives \(O'\ge H+3\). In the latter case \(H=-2\)
with no previous spare and \(H\ge-4\) with one.
All these bounds exceed the required values in (3).

## Only rungs

Both terminal pairs have unit rungs. Indeed their
\(H\) values start at least minus four. If both spares
are in arms at one end, the other end has a bare terminal
triangle, with no way to reach a further rung through
bare moves. The same applies to any end having no spare
in its arms or first gap. Thus each end has a spare
in one arm or in a rail of its first gap.

Suppose a spare is in an arm. The no-bare-gap conclusion
above forces the first gap to contain the other spare.
Consequently it is also the first gap from the opposite
end, which is a bare triangle. If the nonbare rail
lands at the nonbare arm, then \(d\le3\) using
the opposite rail, whereas the two nonbare transits
plus the other terminal approach give at least seven
edges. If it lands at the bare arm, call the arm and
rail minima \(m,n\) respectively, with \(m\ge3\).
Now \(d\le n+2\), yet the long arm, terminal rung,
long rail and one further edge give
\(b\ge2m+2n-2>2n+2\), impossible.

Both ends therefore start with bare triangles and
both spares belong to rails. If these are in the same
gap there can be no other gap. With rail minima \(m,n\)
we have
\[
          d=2+\min(m,n),\qquad b=2+2\max(m,n).
\]
Indeed a terminal path uses just one rail and one or
two edges at each triangle. Thus \(m=n\). At
\(m=2\) the two rails and two two-edge returns make
an octagon. Otherwise this gives \(j=2\).

It remains to exclude two distinct gaps using spares.
If just one rung lies between them, on one side use
the prefix after that rung and on the other the
approach up to it. The former gives
\(\Psi=2m-4-e\) and the latter \(H=-3\).
By (2), \(m=2,e=1\), in either orientation.
But each side then has a four-edge return between
the sites, using the two rails and the terminal rung,
giving an octagon. If more rungs intervene, the
prefix analysis shows there are just two intervening
rungs and the gap between them moves just the short
side, with \(m=2,e=1\) on each end. At the second
intervening rung use the data immediately after it
from the first end, with \(Z_L=6\), and immediately
before it from the other, with \(Z_R=5\).
By (2),(3) one needs \(Z_L+Z_R=2d\), impossible.
This exhausts the chain.

## Scale of the remaining pair

For all three paired constructions each \(Y_i\)
obeys the stated degree and order bounds, with
minimum \(r\) and maximum \(2r\) by the private-piece
classification. If \(r<7\), [the short theorem](spare.md)
gives just \(r=1\) with all lengths one and two, or
\(r=3\) with all lengths three through six. In the
first case (1) gives eight using two twos and offset
four, or two ones and offset six. In the second case
it gives sixteen using two sixes and offset four, or
two fives and offset six. Thus \(r\ge7\).

The reduction is for a prescribed pair of four bivalents.
The terminals of a remaining \(Y_i\) have their actual
degrees there, and may include a degree larger than two.
No assertion that every one-spare equality is small
has been used.

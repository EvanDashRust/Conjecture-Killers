# Geodesic contractions and two terminal comparisons

Suppose \(H\) attains the [one-defect minimum](terminal_comparison.md)
\(N<\infty\) with a bivalent vertex \(q\). Use \(s,t\)
for its neighbors and \(B=H-q\), writing \(d,b\) for
the shortest and longest simple \(s,t\) lengths in \(B\).
Then \(B\) is connected with just \(s,t\) bivalent and
all other degrees at least three, by minimality of \(N\).
In particular \(b\ge2d+3\) by [the three-edge margin](full_third.md).
A dyadic means a power of two at least four. Paths and
cycles are simple. The \(s,t\) lengths omit every dyadic
minus two, by closure through \(q\).

Assume \(d\ge3\). Fix an \(s,t\) geodesic \(P\) in \(B\)
and any \(r\le d-3\) of its edges on no triangle of \(B\).
Call this edge set \(A\). Consecutive edges are allowed.
This extends the [matching contraction cube](../shore_push/ContractionCube.md)
to overlapping contractions and simultaneous shifts.
There is no block-decomposition hypothesis.

## The comparison family

For \(S\subseteq A\) contract every edge of \(S\) in \(B\)
and discard the contracted loops. Denote the result by \(B_S\).
In separate tests, close the terminals by length \(2-w\)
for \(w=0,1,2\), respectively a fresh two-edge path,
a direct edge, or identification. A *witness* is the lift
of an actual dyadic cycle in one of these comparisons.

All contractions give simple graphs. A geodesic has no
chord, and the contracted parts are intervals in \(P\).
A vertex off \(P\) with two neighbors in one such interval
would have them at distance at most two on \(P\), giving
an excluded triangle or a square. There is at most one
edge between two intervals. At each contracted part only
the internal edges of the path interval have disappeared,
so a nonsingleton part containing \(k\) vertices has degree
at least \(3k-1-2(k-1)=k+1\). It contains at most one
terminal. All other degrees are retained. The terminal
distance in \(B_S\) is \(d-|S|\ge3\). Indeed the projected
geodesic gives that upper bound, and lifting any path
through each contracted part by its unique internal path
adds at most \(|S|\) edges. Thus each closure is simple
and has at most one bivalent vertex, all other degrees
at least three. Every comparison except \((\varnothing,0)\)
has order below \(N\), so forces a dyadic. The exception
is \(H\).

For each dyadic of length \(D\), opening the closure if
used and then lifting the contracted intervals gives
one of two objects.

* An internal cycle \(C\) of \(B\) with
  \[
     |C|-D=|S\cap E(C)|>0 .
  \]
* A terminal path \(Q\) of \(B\) with
  \[
     |Q|+2-D=|S\cap E(Q)|+w>0 .
  \]

At a terminal identification, using two incidences from
the same side gives an internal cycle. Otherwise opening
gives a terminal path. Each interval is visited at most
once in the quotient. Lift between its actual incident
vertices or, at a terminal, between the terminal and
the incident vertex. A trivial lift within a part is
allowed. These lifts are simple since the parts are
disjoint. Positivity follows from absence of dyadic
cycles in \(H\). Counting only actual witnesses avoids
any converse assumption about paths that might revisit
a contracted part.

For an internal cycle, \(D\) is the unique power immediately
below \(|C|\). Indeed the first and last vertices of \(P\)
on \(C\), taken in \(P\)-order, bound a subpath containing
all its traversed geodesic edges. Both arcs of \(C\)
between them are at least that long by geodesicity in
\(B\). Hence \(|S\cap E(C)|\le |C|/2\).

For a terminal path there may be several target powers.
For every witness,
\[
 \max(4,d-r)\le D\le b+1,\qquad
                   D-1\le |Q|\le D+r.                     \tag{1}
\]
In particular for a fixed physical \(Q\), all its targets
are in \([|Q|-r,|Q|+1]\). There are at most
\[
  1+\left\lfloor\log_2\left(1+\frac{r+1}{d-r}\right)\right\rfloor
                                                                  \tag{2}
\]
such powers, since their largest-to-smallest ratio is
at most the expression inside the logarithm. Thus each
\(Q\) has a unique target if \(2r+1<d\), even if the
overall range in (1) contains several powers.

## Distinct signatures with two paths in the original fusion

A signature records the type (cycle or path), the support
\(U\) of traversed edges in \(A\), and the positive integer
\(j=|C|-D\) or \(j=|Q|+2-D\), respectively. Count each
signature once, even if several physical witnesses or powers
give the same data. For a stronger *labelled* version, also
record the first edge at \(s\) on **each** terminal signature.
One may instead use the last edge at \(t\).

**Claim.** One can assign distinct signatures to all \(r\)
chosen edges and to two more slots, numbered one and two.
For an edge \(e\) there is a realizing witness obtained
with \(e\in S\) that traverses \(e\). For slot \(i\)
there is a realizing terminal witness from the original
test \(S=\varnothing,\ w=i\). Thus these last paths have
lengths a dyadic minus one and a dyadic, respectively.
In the labelled version there are **\(r+3\)** representatives,
with slot two replaced by a pair of slots, one for **each**
of the first edges at \(s\) in the original fusion. The
assignments need no simultaneous vertex disjointness.
There is no joint prescription of first and last edges.

To prove the claim, use the indicated realizability
conditions as the adjacencies in Hall's theorem. Fix any
subset \(T\subseteq A\) of edge demands and any subset
\(I\subseteq\{1,2\}\) of slot demands. Restrict the tests to
\(S\subseteq T,\ w\in\{0\}\cup I\).
Every signature seen is adjacent to one of these demands.
Indeed a traversed contraction gives such an edge. With
none, the witness is a terminal path with \(j=w\in I\)
and it also works in the original \(w\)-test. A simple
\(s,t\) path closes by the new edge or by fusion to a
simple cycle at the stated dyadic length.

For each distinct signature seen, take one linear factor
over the rationals, using the indeterminates \(x_e\)
for \(e\in T\) and \(w\):
\[
       j-\sum_{e\in U\cap T}x_e
                  -\mathbf1_{\text{terminal path}}w.
\]
The product vanishes on
\(\{0,1\}^{T}\times(\{0\}\cup I)\)
except at the origin, taking \(x=\mathbf1_S\). It is
nonzero at the origin. Its degree is therefore at least
\(|T|+|I|\). Indeed reduction modulo each variable's
monic grid polynomial cannot increase total degree,
and the unique representative of degree less than the
grid size in each variable is a nonzero multiple of
\[
         \prod_{e\in T}(1-x_e)\prod_{i\in I}(1-w/i).
\]
Uniqueness follows by univariate interpolation successively.
This proves Hall's condition. The degree argument even
counts signatures only once if they agree after restricting
their supports to \(T\).

For the labelled version let \(I\) be any selection of
the three slots, so that \(2\) may occur twice. Use all
distinct labelled signatures adjacent to \(T\) or one
of the demanded slots for the product. Keep repeated
factors when the labels differ. At \(w=0,1\), when used,
the same proof gives the required vanishing off the origin.
For \(w=2\), each \(x=\mathbf1_S,\ S\subseteq T\), gives
a root of multiplicity at least the number of fusion slots
demanded, as follows.

* An internal hit in \(B_S\) gives a factor independent
  of \(w\) vanishing at \(x\). Its signature is adjacent
  to a traversed edge in \(S\), via the direct-edge test.
* Otherwise neither \(s\) nor \(t\) belongs to a
  nonsingleton contracted part, since then \(B_S\) itself
  would have at most one bivalent vertex and force an
  internal hit. The fusion therefore has degree four at
  the merged site and all other degrees at least three.
  Deleting either of the two \(s\)-incidences leaves at
  most one bivalent vertex. The forced dyadic opens to
  a terminal path beginning with the **other** incidence.
  It lifts to a path with that first edge in \(B\).
  This supplies a separate signature for each demanded
  first edge. With no traversed contraction such a path
  realizes its own demanded slot at \(S=\varnothing\).

Use the grid polynomial \(w\prod_{i\in I}(w-i)\),
including repetitions. At each Boolean \(x\) the reduced
univariate polynomial is specified by its values and,
at the repeated point, its derivative. Indeed the
difference of two representatives with the same data is
divisible by the entire grid polynomial. Thus the same
product formula for the reduced representative holds with
repetitions in \(I\). This proves the stronger Hall bound.

## How many witnesses at one scale?

For \(T\subseteq A\) let \(h(T)\) count distinct internal
cycle signatures seen for \(S\subseteq T\), restricting the
recorded support to \(T\). They can be counted entirely in
\(B_S\), since the edge closure retains every cycle of
\(B_S\). Set
\[
                      k=2+\max_{T\subseteq A}(|T|-h(T)).
\]
There are at least \(k\) distinct terminal signatures and
at least \(k+1\) distinct labelled terminal signatures,
by the degree arguments on \(T\) with all slots, and
\(k\ge2\). Here one applies those arguments with
\(T\) itself as the chosen edge set in place of \(A\),
so no internal hits from tests outside \(T\) are counted.
If the range in (1) contains \(a\) dyadics, at least
\(\lceil (k+1)/a\rceil\) **different physical terminal paths**
occur at one common target \(D\). In fact choose one
realization per signature, then group by target. Within
each group the length, support and first edge of a physical path fix
its signature. Across groups use (2) if counting distinct
paths. The argument gives no equality of the two slot
targets unless additional information confines them.

In particular take a dyadic \(D_0\) such that
\[
            d-r>D_0/2,\qquad b+1<2D_0 .                    \tag{3}
\]
Then all terminal signatures belong to **one** scale \(D_0\)
and give at least \(k+1\) distinct paths with lengths in
\([D_0-1,D_0+r]\), including \(D_0-1\) and two paths of
length \(D_0\) with different first edges.

For the size of this window, write \(b=2d+3+c\), \(c\ge0\).
The conditions (3) are equivalent to
\[
  d\le D_0-3-\lfloor c/2\rfloor,\qquad
  r\le d-D_0/2-1.
\]
For example, the numerical regime \(c=0,\ d=3D_0/4\)
allows \(r=D_0/4-1\) for \(D_0\ge16\). This is an
illustration of the inequalities only. For a minimizer
also minimizing edge count, at least \(\lfloor d/3\rfloor\)
edges of \(P\) are eligible. Three consecutive triangular
edges on a geodesic would force the two inner vertices
to have degree at least four, as consecutive triangles
must be different and cannot share an edge by square
exclusion. An edge between such vertices could be deleted
at fixed order. If all vertices other than \(q\) are cubic,
already two consecutive triangular edges are impossible.

## More shifts by deleting a terminal

The grid can be enlarged. Keep all previous demands,
and label **every** terminal signature by its first edge.
Write \(u\) for the largest shift in the grid.

* If \(d-r\ge4\), take \(u=3\).
* Suppose \(s\) lies on a triangle \(sac\)
  with \(a,c\) cubic in \(B\), and no edge in \(A\)
  touches \(a,c\). For \(d-r\ge4\) take \(u=4\),
  and for \(d-r\ge5\) one may take \(u=5\).
* With no extra conditions take \(u=2\) as before.

For each new shift \(w=3,\ldots,u\) add two slots,
each prescribing a first edge on a terminal path of
length \(D+w-2\) in the original graph \(B\). For a
nonempty \(S\), allow terminal witnesses from the new
tests below with
\[
                j=|Q|+2-D=|S\cap E(Q)|+w .
\]
In the new tests we only seek terminal paths when
\(B_S\) has no internal dyadic. In this case both
terminals are still singletons of degree two.

For \(w=3\), prescribe a first edge \(sa'\) in \(B_S\).
Delete \(s\), then identify \(a',t\). Their distance
before identification is at least three, as any path
would extend by \(sa'\). The merged degree is at
least four and only the other neighbor of \(s\) can be
bivalent. A forced dyadic opens to an \(a',t\) path of
length \(D\), giving a terminal path of length \(D+1\)
with the prescribed first edge.

For \(u\ge4\) the triangle survives in every \(B_S\).
At \(w=4\), delete \(s,a\) and fuse \(c,t\). Their
distance is at least three using the original edge \(sc\)
to extend. Even with \(c\) reduced to degree one the
merger has degree at least three. Only the outside
neighbor of \(a\) can still be bivalent. Prepending
\(sac\) to a forced \(c,t\) path of length \(D\) gives
length \(D+2\). Interchange \(a,c\) for the other
first edge.

For \(u=5\) another test supplies **both** \(w=4,5\).
Let \(x,y\) be the respective outside neighbors of
\(a,c\) there. They are distinct by absence of
squares in this internally dyadic-free \(B_S\), and
neither equals \(t\). Delete \(s,a,c\). Fuse \(t\)
with either \(x\) or \(y\), separately. Again the
distance before fusion is at least three, by extending
back to \(s\) with two edges. The only possible other
bivalent vertex is the unused outside neighbor. A
forced dyadic therefore gives an exterior path of
length \(D\) from the chosen site to \(t\). At \(x\)
prepend either \(sax\) or \(scax\), giving terminal
lengths \(D+2,D+3\) respectively. At \(y\) the two
first edges are exchanged. Thus both first edges occur
for **each** of \(w=4,5\).

All auxiliary graphs just used have smaller order.
The completed terminal paths in \(B_S\) are simple,
so lift through the contracted parts as before. The
first edges lift to the prescribed physical incidences.
Use the Hall proof with the enlarged grid. A contracted
internal hit still contributes a zero factor independent
of \(w\), and otherwise each demanded first edge at
each shift \(w\ge2\) gives one vanishing factor.
If the path uses no contraction, it already realizes
the original length and first-edge slot in \(B\).
The new slots are defined by these lengths and first
edges. We include all such paths in the original slots'
families, with no additional conditions on their exterior
paths.

There are therefore **\(r+2u-1\)** labelled representatives.
With \(h(T)\) as before, at least
\[
                2u-1+\max_{T\subseteq A}(|T|-h(T))
\]
of the available labelled signatures are terminal.
The common-scale test and bounds on individual targets
become
\[
 \begin{split}
      d-r+2-u>D_0/2,\quad b+1<2D_0,\\
      |Q|-r+2-u\le D\le |Q|+1 .
 \end{split}
\]
Thus (2) uses numerator \(r+u-1\) and denominator
\(d-r+2-u\) in the fraction. In the common-scale case
the original slots alone force all lengths
\(D_0-1,\ldots,D_0+u-2\), the last \(u-1\) lengths
each with both first edges. The tests with \(u>2\)
are not needed for the earlier bounds (1)–(3).

### A single additional shift at a high neighbor

With \(u=3\), one also gets **one** slot at \(w=4\)
under either of these separate conditions.

* \(s\) lies on a triangle in \(B\), with or without
  the cubic and incidence hypotheses above.
* \(s\) has a neighbor of degree at least four in \(B\)
  and \(d-r\ge5\).

Indeed, if \(B_S\) has no internal hit, the two neighbors
of \(s\) cannot both be high, since deleting \(s\) would
leave only \(t\) possibly bivalent. An original triangle
at \(s\) survives. Whenever \(s\) is on a triangle in
\(B_S\), including one formed by contraction, apply
the preceding \(s,a\) deletion for a cubic neighbor
\(a\), leaving \(c\) of degree at least one. If there
is no such triangle in \(B_S\), an original high
neighbor remains high, so the other
neighbor \(a\) is cubic. Delete \(s,a\) and fuse \(t\)
with one of the two remaining neighbors of \(a\).
Their distance is at least three by \(d-r\ge5\).
The high neighbor of \(s\) stays of degree at least
three and only the unused neighbor of \(a\) can be
bivalent. Prepending two edges gives length \(D+2\)
as required. These arguments use a single slot without
prescribing its first edge, so the same grid proof gives
\(r+6\) labelled representatives. Its scale bounds use
\(u=4\).

## Exact restrictions from overlaps

For \(L\) an internal cycle or a terminal path of \(B\), write
\(U=A\cap E(L)\). List the vertices of \(P\) on \(L\)
in their order along \(P\). Take each subpath of \(P\)
between successive vertices in this list, omitting a single
edge traversed by \(L\). If all the edges of this subpath
belong to \(A\), put its edge set in \(\mathcal G(L)\).
These nonempty sets are disjoint and avoid \(U\).
This includes a single untraversed edge between two
visited vertices.

A set \(S\) may realize \(L\) as a lift only if
\[
                  G\not\subseteq S
                   \quad\text{for all } G\in\mathcal G(L).    \tag{4}
\]
Indeed a lifted object meets each contracted part along
a single interval, possibly just a vertex. Conversely
(4) ensures exactly this property. Between any two
visited vertices of a contracted part, every successive
gap on the geodesic must then be a traversed edge.
Consequently contraction gives a simple projected path
or cycle whenever the desired length is dyadic after
one of the three original closures. For internal cycles this assertion
is about \(B_S\) itself. In the fusion test an internal
cycle visiting both terminals could be lost at the final
identification, so we count those internal hits in \(B_S\)
before the closure. For terminal paths, closure gives
a simple cycle in all three tests. Conversely all these
projections lift back to their original object, since
the contracted intervals are trees.

Here is a count applying simultaneously to every choice
of \(k\) edges of \(A\) and every shift. Put
\[
 F_L(x)=(1+x)^{r-|U|-\sum_{G\in\mathcal G(L)}|G|}
              \prod_{G\in\mathcal G(L)}
                \big((1+x)^{|G|}-x^{|G|}\big),\qquad
 M(L,k,l)=\binom{|U|}{l}[x^{k-l}]F_L(x)
\]
with zero for invalid indices. Exactly \(M(L,k,l)\)
choices of \(S\) of size \(k\) satisfy (4) and
\(|S\cap U|=l\). For each \(k=0,\ldots,r\) and
\(w=0,1,2\) except \((0,0)\) we therefore need
\[
 \binom{r}{k}
   \le \sum_C M(C,k,|C|-D_C)
         +\sum_{Q,D}M(Q,k,|Q|+2-D-w),                       \tag{5}
\]
where \(D_C\) is the largest dyadic below \(|C|\)
and the terminal powers are restricted by (1).
Omit cycles too short to have such a \(D_C\).
In each sum one may keep just one copy for each identical
triple of support, gap family and positive signature
integer. Indeed all copies would cover precisely the same
sets. Formula (5) uses the implication that in the absence
of any internal hit, the given terminal shift must work.
It never assumes that different witnesses can be used
as disjoint subpaths.

For \(w=2\) the same inequality holds separately using
only terminal paths beginning with a specified first
edge, since both are required whenever there is no
internal hit. It extends in this form to each of the
double slots at \(3\le w\le u\), using the enlarged
target range there. In these extra inequalities one
only needs the necessary projection condition (4).
The formula for \(M\) counts sets satisfying that
condition and the specified intersection size, regardless
of any additional requirements in a comparison.

## When individual lengths are forced

Suppose (3) holds and some \(T\subseteq A\), of size
\(m\), has \(h(T)=0\). Thus every \(B_S\) for
\(S\subseteq T\) is dyadic-free. For each
\(j=1,\ldots,m+2\), write \(j=k+w\) with \(0\le k\le m\)
and \(0\le w\le2\). **For every** \(S\subseteq T\)
of size \(k\), some terminal path \(Q\) satisfies (4)
and
\[
              |Q|=D_0-2+j-|S\setminus E(Q)| .
\]
In particular, if each terminal path of length in
\([D_0-1,D_0+m]\) misses at most \(v\) of the edges of
\(T\), the terminal spectrum hits every interval
\([D_0-2+j-v,D_0-2+j]\) in this list. With \(v=0\)
it contains every length from \(D_0-1\) to \(D_0+m\).
Conversely a missing interval forces a witness avoiding
at least \(v+1\) of the specified \(k\) edges for each
choice of those edges.

One further test is available when \(k\ge3\). In \(B_S\)
join the terminals by one edge each to distinct corners
of a fresh triangle. The graph has at most one bivalent
and order \(N+2-k<N\). With no internal hit, a forced
dyadic uses both joins. Its target lies in
\([d-r+3,b+4]\). Under (3) and the additional
\(b+4<2D_0\), this gives a path satisfying (4) with
\[
           |Q|=D_0+|S\cap E(Q)|-i,\qquad i\in\{3,4\}.
\]
In particular the span \(b\ge2d+3\) allows a common
scale under extra length bounds, but does not supply
those bounds. Nor do these comparisons ensure that
internal hits vanish, or force \(D_0-2\) itself.
The one-defect obstruction remains open.

## The cubic minimum and both signs of a change

Now suppose the [order, size and defect tie-break](terminal_comparison.md#exact-reduction)
selects a cubic \(H\) without a defect. In particular a
dyadic-free graph with a single bivalent vertex and the same
order and size as \(H\) is impossible when all other degrees
are at least three.

First, for any two distinct edges \(e,f\) with \(f\) on no
triangle, one of the following holds.

* A cycle of length \(D+1\) uses \(f\) and avoids \(e\).
* A cycle of length \(D-1\) uses \(e\) and visits at most
  one endpoint of \(f\).

Contract \(f\) and subdivide \(e\) once. This is simple even
for incident edges by triangle exclusion at \(f\). It has
the same order and size as \(H\), a degree-four vertex
and a single bivalent. A dyadic is forced. In lifting it,
the two changes cannot both contribute, since their length
changes would cancel. Thus exactly one contributes. If it
is the subdivision, the contracted site lifts to at most
one endpoint of \(f\), giving the extra restriction.

For the simultaneous result take \(e=st\) and redefine
\(B=H-e\), with \(d,b\) its terminal extremes. It is
connected by minimality and \(b\ge2d+3\) by the
three-edge margin. Take \(d\ge3\) and use the same
geodesic and edge set \(A\) as before. This time close
\(B_S\) with length \(1-w\), where \(w=-1,0,1\).
All tests with \(S\ne\varnothing\) force a dyadic, by
smaller order or, at \(w=-1,\ |S|=1\), the tie-break.
At \(S=\varnothing\) the fusion \(w=1\) also forces
a dyadic. The test \(w=0\) gives \(H\).

Internal signatures are unchanged. The terminal integer is now
\[
               j=|Q|+1-D=|S\cap E(Q)|+w .
\]
Zero is excluded by closing through \(e\). Thus either
\(j=-1\), giving an original \(D-1\) cycle through \(e\),
or \(j\ge1\), giving \(D\in[d-r,b]\). For a fixed
physical \(Q\), all its targets lie in \([|Q|-r,|Q|+2]\).
Hence (2) holds with numerator \(r+2\) inside the logarithm.
The positive integers alone use the shorter range
\([|Q|-r,|Q|]\).

Use the parameter \(u=2,3,4,5\) from the enlarged grids
with the same hypotheses there. The positive shifts in
the cubic notation are now \(w=1,\ldots,u-1\), with
two first-edge slots at each shift. The additional tests
work unchanged, as they only use graphs smaller than
\(B\). For the enlarged set of tests, replace every
lower target bound \(|Q|-r\) by \(|Q|-r+2-u\)
and \(d-r\) by \(d-r+2-u\). In particular (2) has
numerator \(r+u\) and denominator \(d-r+2-u\)
in its fraction if both signs are allowed.

**If some \(D-1\) cycle uses \(e\)**, there are again
\(r+2\) distinct signatures with realizations assigned
to the \(r\) contracted edges and both original closure
tests, now \(w=-1,1\). The enlarged labelled version
gives \(r+2u-1\), with a separate slot for each first
edge at each positive shift and one slot at \(-1\).
The same Hall proofs apply on these signed grids.
Every factor has nonzero constant term, which suffices
regardless of sign.

**If no \(D-1\) cycle uses \(e\)**, each eligible
singleton contraction forces an internal cycle by the
two-edge comparison above. Nevertheless one still
gets \(r+2u-2\) labelled representatives, using the
positive slots and the grids \(w=0,1,\ldots,u-1\)
with all positive points repeated as before.

In this last case there is a dichotomy.

* There are exactly \(2u-2\) labelled terminal signatures,
  one for each first edge and each \(j=1,\ldots,u-1\).
  Then \(h(T)\ge |T|\) for every \(T\subseteq A\),
  by the labelled degree bound applied to \(T\),
  restricting the supports to \(T\).
* There are at least \(2u-1\) labelled terminal signatures.
  Then one may assign **\(r+2u-1\)** labelled representatives.
  In addition to the edge and all positive slot demands,
  allow an extra demand for any terminal signature from
  any test, with no constraint on its first edge.

For this last assertion it remains to check Hall for edge
demands \(T\), any multiset \(I\) of demanded positive
slots (each shift at most twice) and the extra demand.
Form the product \(P(x,w)\)
as before over all labelled signatures adjacent to the
demands. In particular **every** terminal signature gives
one factor. For each nonzero Boolean \(x=\mathbf1_S\)
it vanishes at \(w=-1,0\), since every witness there
traverses a selected edge. At each \(i\in I\) it
vanishes to at least the demanded multiplicity for
every Boolean \(x\). Put
\(p(w)=P(0,w)\). All constants \(j\) are positive and
\[
       \frac{p(-1)}{p(0)}
           = \prod_{\text{labelled terminal signatures}}
                          \frac{j+1}{j} > u^2 .
\]
Indeed two factors with each \(j=1,\ldots,u-1\)
come from the original slot families. Their ratios give
\(u^2\) by telescoping, with at least one more factor
strictly increasing the ratio. Reduce in \(w\) modulo
\(w(w+1)\prod_{i\in I}(w-i)\). The remainder of \(p\)
has degree \(|I|+1\), since a lower degree would force
\(p(0)\prod_{i\in I}(1-w/i)\), with ratio at most \(u^2\).
Reducing also on the Boolean cube, we therefore get
\(\prod_{i\in T}(1-x_i)\) times a polynomial of degree
\(|I|+1\) in \(w\), giving the required \(|T|+|I|+1\)
factors.

For this branch with no \(D-1\) cycle through \(e\), the
common-scale test is \(d-r+2-u>D_0/2,\ b<2D_0\).
The two original fusion paths then have the **same** length
\(D_0\) and different first edges. Other assigned
signatures can still be interior cycles. In particular
none of these conclusions forces the missing
terminal length \(D_0-1\) in the cubic setting.

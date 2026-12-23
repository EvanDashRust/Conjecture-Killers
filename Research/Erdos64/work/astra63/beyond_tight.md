# Strictly beyond doubling on a path with tight exterior sizes

Take a sequence of finite simple dyadic-free graphs G of bounded
maximum degree. Take any simple s–t path P of length m→∞. Suppose

1. G is a subgraph of a 3-connected simple H, and o(m) sites of G
   miss an H incidence.
2. Let a_K be the number of sites of P adjacent to a component of
   G−P of order greater than K. Assume the tightness condition

       lim as K→∞ of limsup a_K/m = 0.                     (T)

3. Use the finite comparison hypotheses of
   [critical speeds](critical_speeds.md), namely those of
   [tight interpolation](tight_interpolation.md#statement-of-the-interpolation-result)
   and the ordinary three-edge test there. As before, working
   below the [one-defect minimum](terminal_comparison.md) N
   supplies these tests at each fixed order eventually. The
   [site estimate](site_deficit.md) has computer-assisted inputs.

**Theorem.** Prescribe any o(m) vertices or edges of P to retain.
There is a constant γ>0 along this sequence and, for all sufficiently large m, attainable lengths
l≤m≤u retaining these items, with

    u ≥ 2l + γm,

such that **every** integer congruent to m modulo two in
[l+o(m), u−o(m)] is attained by a simple s–t path retaining them.
The ends l and u need not have parity m. The constant is ineffective
and no bound on total exterior order or on the longest s–t path
is required.

Consequently for **any** positive integer r=o(m) with m+r even
one of the lengths is D−r for a power of two D≥4, for all
sufficiently large m. Indeed add r to the interval. Its upper
end exceeds twice its lower end by a positive multiple of m.
A power of two in it has the required parity after subtracting r.
With a physical return of length r internally outside G, this
gives a simple dyadic cycle. In particular an even path with
r=2 in the deleted-root problem cannot obey these hypotheses
along a growing sequence.

## Reduction to the critical line

Use the construction of [tight interpolation](tight_interpolation.md)
on subsequences, keeping the prescriptions. Suppose it gives
u−2l=o(m) on a subsequence. Pass to a uniform P-root limit and
assume l/m→a, so 1/2≤a≤1. Almost surely there is one line and
all components outside it are finite by [localization](tight_exteriors.md).
There is no nonempty finite set with at most two outside neighbors.
Indeed every fixed ball is unmarked in the limit by the bounded
degree and o(m) assumption. A finite set as above would transfer
to H with the same boundary and sites remaining beyond it.

We recall exactly what is used from the critical-line argument.
For any finite interval I of the line take its edges, internal
chords and all whole exterior components having their feet in I.
Let d(I), b(I) be shortest and longest simple passages between
its ends in this finite graph. Almost surely the graph is one-ended,
and for some v in [1/2,1], uniformly for I in [−n,n],

    d(I) = v|I| + o(n),       b(I) = 2v|I| + o(n),         (1)

where |I| counts edges. Moreover for fixed ε>0 all lengths of
the parity of |I| between v|I|+εn and 2v|I|−εn occur using only
components of order at most a fixed bound depending on ε and
the realization.

Here are the dependencies for this use, since the original
critical statement assumed a missing target and no prescriptions.

* In [the expectation argument](critical_speeds.md#passage-from-the-finite-intervals)
  only l/m→a, u/m→2a are needed after the first paragraph.
  The o(m) extra cuts at prescriptions lose o(m) sites for
  every fixed window size, and each prescribed edge is set
  aside. The same disjoint-window bounds give limiting speeds
  v,w with E v≥a and E w≤2a, and the local site comparison
  on intervals gives w≥2v. Thus w=2v almost surely.
  These rates satisfy v≤1≤w by the original path.
* [One-endedness](critical_speeds.md#why-the-equality-case-has-one-end)
  uses only these rates, localization and the listed local tests.
  The guard costs in the two-ended alternative are integrable
  by disjoint interval summation there. A cut vertex can also
  be excluded directly here, since three such cuts would give
  a finite side behind two of them, and a nonempty finite set
  of cuts on the stationary line is impossible.
* [Uniform flanks and exact passages](critical_attachments.md#uniform-passages-avoiding-a-large-component)
  now give (1) and the stated interior interval by finite bounded
  menus and the ergodic theorem. Only the parity of the interval
  is needed. In particular a specified exterior component of
  diverging order can be avoided. We will not need the two-band
  theorem or the earlier three-location conclusion.

## A large component must touch every macroscopic subinterval

By one-endedness there are exterior components W with first and
last feet x≤0≤y and span n=y−x tending to infinity. Indeed join
the distant line tails outside a growing central interval. Take
successive visits of opposite sign. Long bare chords across that
interval are impossible by the positive-speed estimate in the
[one-line argument](line_speed.md) (or by (1) on their spans).
Every such W is finite and has all feet in [−n,n].

Write k for its number of edges to the line. Almost surely
k=o(n). First bound the number of sites in [−n,n] adjacent
to components larger than a fixed cutoff by stationarity and
the ergodic theorem, and let that cutoff grow. Conditional
frequencies tend to zero by finiteness of every exterior component.
The order of W diverges by (1) applied to the two extreme feet,
since an ear through W is a permissible passage in their hull.
Degrees are bounded, so the incidence count also has the stated
bound.

Give a foot at index i the label vi. Every ear through W between
different feet at i<j has length p satisfying

    v(j−i) − o(n) ≤ p ≤ 2v(j−i) + o(n).                       (2)

For either comparison flank the ear by the corresponding passages
on [−n,i] and [j,n]. Neither flank can use W, since at least one
of its feet lies outside that flank. Concatenation gives a passage
in the enclosing interval, and (1) proves (2), uniformly even for
small separations. The finite hereditary comparisons pass to the
limit by countability. Thus [the mesh bound](exterior_mesh.md)
applies with h=o(n), taking also h≥5(k+2). Every nonempty
subset of W has at least three outside neighbors, as established
above. It follows that the largest gap between labels is o(n).

## A parity obstruction at seven feet

Let D be the largest power of two at most vn. Choose seven feet
with labels within o(n) of

    vx + j·7D/60,         0≤j≤6.

They exist by the gap bound, since 42D/60≤vn. At each of these
feet fix one actual incidence into W. For any pair with label
difference S the shortest ear using the fixed incidences has
length S+o(n). Indeed apply the site comparison in W between
the two inner neighbors. The deficit is O(k). All such paths
extend by the two fixed edges, and (2) bounds their maximum
by 2S+o(n). Coincident neighbors would violate (2) for large n.

Join successive selected feet by these short ears and take a
spanning tree of their union. The feet are leaves because the
same incidences were used. The total length of the tree is at
most the total label span plus o(n). The path between the outer
feet already uses that much up to o(n) by (2). More explicitly,
the tree path between any two selected feet has length S+o(n):
only o(n) tree edges are off the outer path. The projections of each leaf
onto the outer path are at distances from the left end at least
its left label separation minus o(n), and from the right end
at least its right separation minus o(n), by (2) for its tree
paths to those ends. This pins the projection within o(n) of
its label coordinate, proving the assertion.

Color each foot by its tree bipartition bit plus its original
line index modulo two. Pairs of indices j differing by 3 or 4
form a 7-cycle, so one such pair has equal colors. Between
those feet the physical tree path of length p=S+o(n) has the
parity of the original line interval. For some absolute c>0,

    2S + cn < D < 3S − cn,

since S/D approaches 21/60 or 28/60 and D≥n/4. Thus the line
interval has a passage of length D−p of its own parity by the
exact passage assertion, omitting W. It meets the tree path
only at its ends. This is a simple dyadic cycle, impossible.

## Uniformity and scope

This excludes the equality subsequence. Suppose no common γ
worked with vanishing relative endpoint losses. Then for every
integer j there would be a fixed positive ε_j and arbitrarily
late instances failing the conclusion with γ=1/j and endpoint
loss ε_j m. Indeed if for some j every fixed relative loss
worked eventually, one could let that loss decrease in stages.

For **each j** take a separate limit along its arbitrarily late failing
instances. The interpolation construction there gives attainable
endpoints with γ<1/j in the sense u−2l<m/j eventually, since
its relative losses tend to zero. Select one such instance
with cuts and reserved intervals covering o(m) such that
the number of cuts plus the length reserved is ≤m/j,
the component cutoff on unreserved pieces is at least j, and
u−2l≥−m/j. Take increasing indices. Take a further P-root limit with l/m convergent.
On this diagonal the expectation proof for every fixed window applies exactly as
above, since it only uses the cuts, the reserved length,
the diverging component cutoff and the two actual extrema.
It gives the impossible equality case. This proves the theorem.

All bounds concern sequences with (T) and the indicated local
tests. In particular, replacing (T) by a mere bound on the
number of components, or assuming a 3-connected host exists
for every one-defect minimum, is not justified.

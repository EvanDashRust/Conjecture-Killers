# Ambient shortest paths on a stationary longest line

Take a random connected locally finite infinite simple graph with
one distinguished oriented double ray L and root on L. Assume
stationarity along L, maximum degree ≤Δ, minimum degree ≥3,
one end, 2-connectivity and dyadic exclusion. Assume also that
no finite section of L can be replaced by a longer simple path
missing the rest of L. No restriction on components off L.

Write L_i for the line at index i, with the root at 0. By the
[one-line speed theorem](line_root_one_end.md#speed-and-the-problem-with-finite-multiplicity)
there is an invariant speed 0<v≤1 and, almost surely,

    dist(L_i,L_j) = v|i−j| + o(n)      uniformly for |i|,|j|≤n.     (1)

There is **no restriction** on the distance in (1). We show

* v<1 almost surely.
* On intervals [a,b]⊆[−n,n] of span S at least cn with fixed c>0,
  every length of the parity of S in

      [vS+εn, S−εn]                                             (2)

  is attained by a substitution missing the rest of L for each fixed
  ε>0 and sufficiently large n. One may require it to avoid any one
  chosen component W off L having o(n) feet in [−n,n], allowing
  W to vary with n.
* If finite graphs with distinguished paths of m→∞ edges converge
  locally at uniform path sites to such a law, then for each ε>0
  they realize **all** lengths of the path parity in

      [(E v+ε)m, (1−ε)m]                                       (3)

  for all sufficiently large m, even retaining o(m) specified path
  edges or vertices. The limit must have exactly one visible path
  line and the stated properties. The finite graphs have the same
  fixed degree bound.

## A disjoint supply of changes

Use the [stationary ingredients](line_speed.md#stationary-ingredients)
on L. Some finite section has two interchangeable passages differing
by one or two. If one, combine two disjoint occurrences in order,
with unchanged line between them, to get a difference of two.
Any finite occurrence recurs with positive frequency at some fixed
support bound by the ergodic theorem and stationarity, and a finite
support can intersect only finitely many starts of bounded supports.
All subsequent assertions use countably many bounds, and can use
the invariant conditional frequencies.

Thus for some fixed bound in the realization there is a positive
frequency of sites starting a section with two choices differing by
two, avoiding L outside that section, with the entire support
in a bounded ball. For bounded supports we may thin greedily for
disjointness, losing a bounded factor. In particular the shorter
choice saves at least two from the line by maximality. Applying
these substitutions between 0 and n and using (1) shows v<1.
The same local test at one fixed bound has positive probability
under the law and hence gives a linear supply in finite approximants.

## Tiling without a common exterior

For 0<τ<1/4 take k large, g=⌈τk⌉. A tile starts at i, has k
line edges and has inner endpoints i+g and i+k−g. Use a shortest
ambient path between those inner endpoints. The following test
at a start is finite for fixed k and integer R≥10.

1. All decorated path sites within graph distance 4k of i are
   within Rk steps in line order. Require the indicated window
   of order radius 2Rk to exist on both sides.
2. There is a number w in [8/R,1] such that for all pairs of
   line sites in that window their distances differ from w times
   their index separation by at most e k, where e=τ/R.

All distance tests are bounded since the path provides upper
bounds. For each realization and fixed R>10/v, by (1) the root
passes for all sufficiently large k. This also uses (1) with
n=|j| to exclude very distant returns to the ball.

At a passing start the shortest inner path avoids all path sites
at or outside the two boundary positions. If it hit such a site
then within the tested window the sum of the two distances via
that site would be at least 2wg−3ek larger than the shortest
distance. Join by the two original end parts and erase loops
to get a simple substitution in the tile of cost at most

    a_i = 2g + dist(i+g,i+k−g) ≤ k.

Most importantly the inner paths of two passing tiles with
disjoint interiors cannot meet. For earlier i and later j, a
meeting implies dist(i,j)≤4k, so the first check at i puts j
within Rk in order. Using just the w at i, the distance from the
first inner start to the second inner end would be at most the
sum of the two inner lengths, contradicting the second check by
at least 2wg−3ek. End parts of different tiles cause no conflict
either. All other tiles may be left unchanged. Adjacent tiles
can share their single boundary site.

## Costs and exactness

Charge a_i/k at a passing start and 1 elsewhere. On L for any
fixed R>10/v, as k grows these charges converge at the root to
v+2τ(1−v). On the space of laws one can first fix a large R so
that {v≤10/R} has small probability. The mean charge for suitable
fixed R,k and small τ is therefore at most E v plus an arbitrarily
small error. In each realization the same conclusion with v in
place of E v holds for the invariant mean after choosing R,k,τ.
Indeed on each invariant event v>10/R the nonnegative suprema
of the tail errors decrease to zero, and so do their conditional
expectations. Use rational τ.

For (2) apply the ergodic theorem to the charges. Subtraction of
prefix sums on the two tails gives the same upper bound for the
average, uniformly on every interval of the stated sizes, with
o(1) error. For (3) use local convergence at a fixed test size.
In either case reserve ⌊√n⌋ (respectively ⌊√m⌋) disjoint sections
with the two-edge changes, including their entire line intervals
and both options. A positive density of bounded witnesses works
in every interval as above by the same prefix subtraction. Avoid
the prescriptions and W. To justify the latter, a fixed-radius
ball at a line site can hit W only via a foot. For each fixed
radius the fraction of starts in [−n,n] whose ball meets L
beyond any growing order radius tends to zero, by stationarity,
local finiteness and uniqueness of the line. First use a fixed
large radius in line order, allowing bounded end effects, then
increase it. The remaining starts meeting W in that ball number
o(n) by bounded degree and the count of feet. This also gives
the needed avoidance for the tiles.

Tile by consecutive k-edge intervals using the best of k offsets.
The expected cost over offsets is bounded by the sum of the
charges plus O(k) at the ends. Disallow tiles meeting reserved
intervals or any reserved support, W or prescribed items, leaving
the original line there except for the reservations themselves.
For fixed k, disallowing costs o(n) or o(m) by bounded degree and
the preceding estimates. Thus the sum of cheaper choices is at
most vS or (E v)m plus an arbitrarily small relative error. The
upper choices using the unchanged tiles have total S−O(√n) or
m−O(√m), regardless of the positions of the runs in the reservations.

The reserved choices give a step-two interval of diverging width.
If necessary use the original line instead of both choices on
one reservation to correct parity for the upper total. This works
when the sum of the reservation changes is odd, since one of the
changes is then odd. Take the optional tile savings singly if
even, in pairs if odd, omitting at most one. Each combined change
is at most 2k and preserves parity. Translations of the reserved
interval by successive partial sums overlap on its grid. The
discarded cost is bounded. Choosing the preceding errors smaller
than ε proves (2) and (3).

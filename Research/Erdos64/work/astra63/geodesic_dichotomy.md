# A degree-free obstruction on geodesics

Let G be a finite connected dyadic-free subgraph of a finite simple
3-connected graph H. Use s,t distinct and a geodesic P of d edges
indexed by 0 through d. Suppose

    |G| ≤ N,           z ≤ C d^(1−δ),

where z counts the sites of G missing any incidence of H, N is the
[one-defect minimum](terminal_comparison.md), infinity allowed, and
C,δ>0 are fixed. There is **no** degree or longest length bound.
The conclusions for large d use the computer-assisted physical
comparisons and the written structural results cited below. As in
the [terminal comparison](terminal_comparison.md), the arguments
only need exclusion of the stated comparisons under their embeddings
in each instance. They do not posit a sequence of distinct minima.

Fix ε>0 and integer K≥1. A site of P is good if for every interval
I containing it of edge length L≥K, and every x<y in I, S=y−x,
both of these tests pass.

1. Every simple path x to y avoiding P outside [x,y] has length
   at most 2S+εL.
2. For each ear of length p≤3L with ends x,y, internally off P,
   with p+S even, there is no power of two ≥4 in
   [p+S+εL,p+2S−εL].

Test 2 follows if the substitutions in
[the bounded-degree argument](geodesic_margin.md) can be made.
A violating power would use a positive even extra length,
and the disjoint substitution plus ear would itself be a simple cycle.

**Theorem.** For ε sufficiently small depending on δ, and each
fixed K, the fraction of good sites is o(1) as d tends to infinity.

## A gap and what it costs to cross

Take any connected induced W off P with all its incidences into P.
Use the distinct feet as labels. Let L be their span, and r the
number of sites in W missing an incidence of H when only W and
its contacts to P are used. Take

    0<η<1 with log base (1/η) of 2 less than δ.

Suppose L≥K and some good site is within distance L along P of
the label hull. Enlarge that hull just enough to contain the site,
giving length at most 2L. All ears through W have lengths in
[S,2S+2εL], with S their respective spans. For ε<1/2 they also
pass the power test with error 2εL.

As in [the color argument](geodesic_margin.md#a-gap-on-every-fixed-relative-scale),
each subinterval of length ηL in the hull contains an open interval
of length at least ηL/40000 missing every label. Attach each label
once as a leaf of a spanning tree of W. Color it by its tree
bipartition bit plus its index modulo two. If on an interval of
length T one color leaves no gap, including ends, greater than T/100,
fix its first point x and scan the other points y of that color.
Tree distance p from x plus 3(y−x)/2 starts at zero, ends above
2T and changes by at most .035T+2εL at each step. At the first
crossing of a power in [T,2T), S≥(T−2εL)/3.5, and that power
lies between p+S+2εL and p+2S−2εL, impossible. Use this with
T=ηL and again inside the gap with T=ηL/200, choosing 2εL≤T/100
in both and K large. Shrinking the open gap slightly is harmless.

Use the [unspecified-exit mesh lemma](some_exit.md) with f equal
to distance from s in G and

    h = 2εL + C₀(1+r+log₂(2L))

for a sufficiently large absolute C₀. Isometry gives the lower
bounds on all tails and ears. For each vertex a of W and component
of W−a seeing the labels use (6) of [terminal losses](terminal_losses.md)
on the component plus a with the edges from the component to its
labels. The only possible losses in the component are among the r.
There are at most L+1 distinct labels. All passages between distinct
labels in this application are ears of length at most 3L. Adding a
merged terminal still gives order strictly below N since the graph
omits all of P before that addition. Some tail then attains the
required lower bound at its own label. There is no factor involving
the number of contacts of a single label.

Choose ζ>0 and ε sufficiently small, and then K large enough,
that r≤ζL implies 1000h<ηL/40000. One proves the theorem for
these large K, since smaller K only strengthen the tests. Delete
simultaneously all vertices of W without a fan to three different
labels. By the mesh lemma each surviving component has label span
less than ηL. Otherwise its contacts straddle one of the old gaps
just proved. By [the fan deletion count](distant_rails.md#cleaning-off-the-geodesic)
the new total number of losses in the surviving components and
the number of distinct P sites adjacent to deleted sites together
are at most 2r. Apply the count on W plus P with only the r sites
marked. Each nonempty set off P behind at most two neighbors must
contain a mark by 3-connectivity, since a site of P survives. The
strict shrinkage necessitates a deletion, so every surviving child
has at least one loss by connectivity of W.

## Tight balls at good sites

Fix an integer R≥1. Start with each component W of G−P with at
least one loss. Track the **feet** within index distance R of
some good site. Drop any piece with none. On each remaining piece
stop if L<max(R,K) or r>ζL. This charges O_(R,K,ζ)(r) feet
since r≥1. Otherwise apply the previous step, charge deleted
contacts, and continue in the children. At depth j the total
losses are at most 2^j z and spans at most η^j d. Thus the
number of tracked feet of all initially damaged components is

    O_(R,K,ζ)(z d^(log base (1/η) of 2)) = o(d).

A foot accounts for at most 2R+1 good sites in question. Losses
on P itself affect o(d) good sites in the same way.

Every undamaged initial component with a foot so tracked has
span <max(R,K). Otherwise every vertex has a three-fan by
3-connectivity and Menger, so the required shrinkage is impossible.
For each fixed good site take **all** undamaged components with
a foot within R. Their feet lie in a common P interval S of size
O(R+K) containing that site. Enlarge it to length at least K if
needed. Each vertex of their union is on a proper ear by its fan,
and test 1 puts it within distance at most 3|S| of S inside the
union with S. Apply [bounded radius](radius_N.md) to that union
with boundary S. Its sites have all incidences and pass the fixed
tests when d is sufficiently large. The union has bounded order
depending only on R,K. In particular except for o(d) good sites,
the entire R-ball around a good site has bounded order, contains
no losses, and any exterior component touching P within R is
undamaged and bounded. This uses isometry also for the last P
site of any path from the center of length ≤R.

## Sampling on the good sites

Suppose there are at least c d good sites on a subsequence for c>0.
Take a local limit at a uniform **good** site with the good flags
and P orientation retained. This is possible by the last paragraph.
There is a unique oriented isometric P line by isometry and loss of
the endpoints. Consecutive good gaps to right and left are tight
with finite limiting means bounded by 1/c. Indeed their sums in
each direction in the finite graph, omitting the one absent gap,
are at most d. The law is invariant under shifting to the next
good site, by counting on the finite paths (truncate the shift
first and then use tightness). Bias by the next gap and shift
uniformly from 0 to one less than that gap. This probability law
is stationary under unit shift along P by telescoping. It has
good sites in both directions, each at finite distance.

All sites have degree at least three, and there is no dyadic
or finite nonempty set behind at most two outside neighbors.
These are finite tests under disappearance of losses and
3-connectivity of H. Every component off P is finite by the
fixed-R conclusion for all R. Any such component straddling
a good site has span <K. Its entire finite incidence list and
the intervening good site transfer, and it has no losses, so
the shrinkage proof applies at R=1. There are no chords.
Removing the line interval of radius K around a good site
therefore separates the two line tails. They are the only ends
by finiteness off the line and local finiteness. There is no
cut vertex, since each would have to separate the tails, and
three would trap the middle behind the outer pair. Stationarity
rules out a nonempty finite set of such vertices.

We give the remaining invocation precisely. Use the
[two-end proof with finite mean passages](geodesic_margin.md#two-ends-and-finite-mean-passages)
from its paragraph beginning “One more consequence”. At any
good o the needed bound on substitutions for every finite J
containing o with |J|≥K is 3|J| by test 1 and finite transfer.
No moment of ball orders enters this step. In detail the bounded
connected guards there have bounded hit range by isometry and
positive intensity after thinning. In the stationary guard law
the next gap is integrable, by sending each line site to its
preceding guard. Each through passage used in a comparison
installs in the line between a fixed number of consecutive
guards, with the exterior untouched. Separated installations
are simultaneous. Thus in any list of n successive comparisons
the sum of the maxima is at most a fixed multiple of the
enclosing line length extended to contain o and have length ≥K.
Apply the ergodic theorem to truncated maxima and to the gaps
then monotone convergence, as there. This supplies the integrable
passages required by [the two-track and three-track arguments](line_root_two_ends.md),
with the finite two-pole hypothesis vacuous. The same recurrent
through menus and even closures yield a simple dyadic, impossible.
This proves the theorem.

## A simultaneous alternative

If the maximum s,t length b is O(d), choose K→∞ so slowly that
the proportion passing both tests still tends to zero. On a
subsequence one failure type occupies at least a third of the
sites. Choose one witness per such site. Give the witness a
real interval about the site of radius 5 max(L,p), using p
for its path length in either case. These radii are O(d),
since any witness path can replace its interval on P. Greedy
disjoint selection in decreasing radius has triples covering
the original centers, hence sum of radii Θ(d). Each witness
is contained in the corresponding graph ball, disjoint by
isometry. There are o(d) chosen intervals. Thus either

* simultaneous substitutions have Σ(p−2S)=Ω(d), since for
  test 1 the surplus exceeds εL and p≤2L+(p−2S), or
* there are simultaneous ears with ΣS=Ω(d), each with a
  specified dyadic D such that e=D−p−S is even and
  εL≤e≤S−εL. No substitution of length S+e can avoid the
  ear internally. Here S≥2εL and p≤3L.

The first alternative alone gives no credit for doubling the
untouched portions of P. The second exhibits the particular
lengths and avoidance that must be justified. The degree-free
analogue of the [isolation grid](geodesic_isolation.md) would
eliminate both if b≤2d+o(d). It has not been established here.

# Exact powers unless linearly many paths escape to unbounded distance

Use a sequence of finite simple dyadic-free graphs G of degree ≤Δ
inside 3-connected hosts H. Take paths P of length m→∞ between
specified ends, **longest in their own parity**. Suppose o(m)
sites of G miss any H incidence. Require the following local tests
eventually at every fixed order, as in the earlier line arguments.

* Every connected subgraph up to that order passes the
  [site inequality](site_deficit.md) at all terminal pairs.
* No nonempty simple dyadic-free graph up to that order with
  minimum degree at least two and at most one bivalent becomes
  a subgraph of G upon deleting at most two vertices.

Both tests hold for test orders below the one-defect minimum N,
with computer-assisted inputs. In particular the results are
asymptotic, with no explicit threshold on a finite minimum.
Write B_R for the set of sites of G at graph distance ≥R from P.
Write p_R for the greatest number of vertex-disjoint paths with
distinct ends on P, interior off P and a visit to B_R.

**Theorem.** Suppose

    lim as R→∞ of limsup p_R/m = 0.                             (E)

For some γ>0 along the given sequence, for each small fixed η>0 and all sufficiently large
instances one can realize every length of the parity of m in

    [(1/2−γ)m, (1−η)m]

between the ends of P while retaining any prescribed o(m) edges
or vertices of P. Thus a length D−r occurs for any positive r=o(m)
with m+r even, where D is a power of two at least four. Choose
η<2γ and the greatest D≤(1−η)m+r. A return of r edges internally
outside G closes a physical dyadic when it is disjoint from the path
except at its distinct ends.

Condition (E) concerns simultaneous disjoint access to **graph
distance** R. It follows from [tight exterior order](beyond_tight.md),
but does not limit the number of feet of a component or require
the typical component to be small. No assertion is made here
that (E) always holds.

## Obtaining finite portions with small boundary

For each fixed η>0 there are subgraphs F containing all of P
of order at most C_η m with at most O_Δ(ηm)+o(m) sites missing
incidences of H **including** losses outside G. The coefficient
in the loss bound is independent of C_η.

Choose R≥2 so that eventually p_R≤ηm. Use
[Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2)
with A the P sites and B=B_R. These sets are disjoint. An A–B–A
path is exactly an ear in the count defining p_R. Taking k=p_R+1
gives a set X of at most 2p_R vertices hitting every such path.
Delete X restoring P with just path edges at deleted path sites.
There remain no P-ears visiting B_R. Indeed an ear visiting a
restored site would need an off-path incidence there. The changed
graph G' has O_Δ(ηm)+o(m) lost sites. Discard components disjoint
from P.

Now remove all sets off P having just one outside neighbor as
in [the first cleaning step](distant_rails.md#cleaning-off-the-geodesic).
The union of the maximal sets can be removed together. Each had
to contain a lost site by connectivity of the host after one deletion,
so the resulting F has no more lost sites. Every surviving site off
P was on some P-ear in G' by Menger for two arms. Thus F has no
site at original distance ≥R from P. The degree bound proves
the claimed order bound.

## What a path root sees

Pass to a subsequential local limit at uniform P sites. Keep the
oriented path decoration and the choices below for a sequence
η↓0. There is mass transport between line sites by double counting,
first on bounded tests and then by extension. The marked paths
become disjoint oriented double rays. Every fixed ball misses
losses to H with probability tending to one by bounded degree.
Thus throughout the connected limit component there is no finite
nonempty set with at most two outside neighbors. This follows by
transferring a finite witness back to H, where distant path sites
survive deleting the neighbors. Likewise there is no dyadic and
the fixed-order comparison tests hold throughout. Any finite
induced subgraph can be placed in one of the finite hosts with
losses only where it has neighbors outside in the limit. Transfer
its ball one step farther, including all incident edges at its sites.

For each η, make further cuts inside F at cost O_Δ(ηm)+o(m)
to leave components of bounded order depending on η. This is
the [fragmentation proof](tight_exteriors.md#fragmentation-paid-for-in-path-sites)
with |F|≤C_η m and the sites losing incidences marked. Specifically
choose the cut profile parameter small enough to pay ≤ηm for
the recursive splitting of F. The large blocks in the parts have
sum of orders O_Δ(ηm)+o(m) by the absolute bivalent tolerance
of the [physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md)
and the block forest charge there. A direction off a block without
a mark would be trapped behind one vertex in H, so no auxiliary
marks are needed. The bounded-block remainder is cut with ≤ηm
further edges by choosing its final size bound sufficiently large
after the profile and block bound. Mark both ends of each cut
in F as well. Call the resulting set M. The actual count

    |M| ≤ O_Δ(ηm)+o(m)                                      (4)

is important. Regard all edges outside F as cut also. Because P
was retained, a line root sees any cut within fixed radius r only
if within r+1 of M. This has probability O_(Δ,r)(η) in the limit.

The limit has at most two ends. Moreover **every component off
the lines has at most two ends**. We detail this second application
of the [finite charge for ends](tight_exteriors.md#ends-and-lines).
If a component off the lines has three ends with positive probability,
with positive probability a fixed-radius neighborhood of a line root
sees a finite connected set off all lines whose deletion from its
own exterior component leaves at least three infinite directions.
Indeed use a large enough connected ball within the component
and then enlarge the viewing radius at the root. Make one choice
per eligible root with independent labels, then thin to roots with
disjoint viewing balls by local priorities. Require no marks or
cuts in those balls or one step farther. The root probability stays
bounded below for small η, by bounded degree and (4).

In a bounded uncut component C meeting lines take its induced
off-line graph with only the uncut edges. In each connected part,
contract the chosen finite sets. Every one separates three branches
with marks in them, by following each infinite direction to its
first cut edge and using its near endpoint. Other contracted sets
are connected and cannot join branches. Use a spanning tree and
prune it to the images of the marks. Each contracted set still has
degree at least three. Their total count in C is therefore at most
the number of marks of C. Every selected root belongs to the same
uncut C as its witness. Distribute these roots and the marks of C
uniformly over its line sites. The expected receipt of roots is
their root probability by line transport. The expected receipt
of marks is O_Δ(η) by finite counting and local convergence, since
for fixed η the component size bound is fixed. This contradicts the
lower bound. For the whole limit the same proof uses connected
balls without removing line sites.

As in [geodesic isolation](geodesic_isolation.md#the-law-sampled-along-the-paths)
there is no cut vertex. A cut vertex would separate two infinite
sides. In a two-ended graph all lines are longitudinal by the
[guard argument](line_root_two_ends.md#what-is-integrable), so it
is on a unique line. Three such vertices would trap a nonempty
finite set behind the outer two. A finite nonempty set on that
line is impossible by stationarity. The two-ended theorem now
gives a single line in the two-ended case. The two-site hypothesis
is available by transfer. In the one-ended case the
[one-ended theorem](line_root_one_end.md) also gives a single
line, using the small local cut probabilities just proved.

On this single line there is no lengthening substitution, even
one of opposite parity. Otherwise there is a bounded witness of
positive root probability, by stationarity and countable exhaustion.
The witness is tested in a graph ball checking membership in the
entire path. It gives linearly many occurrences in approximants.
Two disjoint occurrences of the same type, including the intervals,
lengthen P
while preserving its parity. This contradicts the choice of P.
The two-ended case is therefore excluded by the same two-ended
theorem, which gives a local lengthening on a single line.

## Back to finite lengths

The [sparse ends argument](sparse_ends.md) gives v<1/2 almost
surely in the remaining one-ended case. Hence E v<1/2. Apply
[ambient tile interpolation](ambient_tiles.md) to attain all
lengths of the stated parity between (E v+ε)m and (1−ε)m
for each fixed ε>0.

For uniformity consider **all** subsequential limits with just
the path decoration. Each has the preceding properties by a
further extraction with cuts, and the set of such limits is
compact by bounded degree. The expectation of v is the infimum
over k of the mean distance from the root to the site k steps
ahead divided by k, by stationarity and subadditivity. Each mean
is continuous on these laws by the k-edge path bound. Thus the
supremum of E v is attained and strictly below 1/2. Choose γ
smaller than the slack and use any contrary subsequence to get
the asserted uniform finite conclusion.

## Scope

In particular, in this setting a growing sequence of parity maxima
missing the D−r target must, along a subsequence, have at least
ρm vertex-disjoint ears each reaching graph distance R_m→∞ from P,
for some fixed ρ>0. Their interiors alone contain Ω(mR_m) sites.
A longest even cycle opened at one of its edges in an otherwise
intact bounded-degree 3-connected host gives such a test after
removing the edge and taking r=1. At a deleted root take r=2
on an even maximum, subject to the host hypotheses.

The result needs neither a bound on the longest path of the
opposite parity nor a bound on the ambient order. Excluding the
linear disjoint escape alternative, justifying degree and host
requirements in general, and dealing with finite exceptions are
different problems.

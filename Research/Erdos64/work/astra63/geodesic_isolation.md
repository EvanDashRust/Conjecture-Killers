# A shortest path separates from every disjoint long linear forest

**Theorem.** Let G be a finite connected dyadic-free subgraph of a
finite simple 3-connected graph H. Let P be an s–t geodesic of length
d tending to infinity, and let b be the greatest simple s–t length
in G. For fixed Δ,C,δ>0 suppose that

    maximum degree in G ≤ Δ,    b ≤ Cd,    z ≤ C d^(1−δ),

where z counts sites of G losing any incidence of H. Let Q be a
family of o(d) disjoint simple paths off P of total order O(d).
Then there are **o(d)** vertex-disjoint paths joining P to Q,
including the requirement that all tips be distinct. Thus one may
separate the two sets of vertices with o(d) vertices, permitting
deletions on the two sets.

No restriction by the one-defect order is needed. This uses the
[partition](geodesic_partition.md) and the earlier proofs for
[one-ended](line_root_one_end.md) and [two-ended](line_root_two_ends.md)
graphs with mass transport on the line sites. We spell out the
limit and the scope of those inputs. Constants are ineffective.

## Finite regions with small total boundary

For fixed ε>0 the partition gives disjoint connected sections
meeting P in intervals covering all but εd+O(1) of its sites
and having at most εd sites in total missing incidences of H.
Take lengths at least three. In each section keep just the chain
of blocks between its two ends, bridges included. This still
contains the interval on P. Any component discarded has a sole
attachment to the chain, hence contains a marked site by
3-connectivity of H. Charging the attachment to that mark keeps
the sum of mark counts at most εd. We use the retained sections
with these new marks.

Each has bounded order depending on ε and the fixed constants.
Indeed every vertex of a retained section is on a simple terminal
path in it. In a nonbridge block take a path through a prescribed
site between its entrance and exit by two disjoint links, and
concatenate across the chain. Thus every site has distance at most
the terminal maximum W of the partition from the first vertex.
Apply the degree bound. Write V_ε for the resulting common order
bound, independent of d. Mark also the property of belonging to
a retained section by a vertex flag, and distinguish its retained
edges and marked sites, separately for each ε.

In particular if a positive multiple of d disjoint paths connect
P to Q, then for some fixed ε and at least a positive multiple of
d distinct sites of P there is a Q site at distance at most V_ε.
Choose ε sufficiently small. A path starting on a retained
interval that uses any nonsection edge must meet a marked vertex
of that section. Each such vertex can block only one path.
This proves the assertion. The same argument bounds the number
of disjoint very long P-ears by 2εd+O(1) for prices above V_ε.

## The law sampled along the paths

Orient the paths, keeping different labels for P and Q. Sample
uniformly among all their sites, with the graph visible, and pass
to a subsequential local limit including the section data for
a sequence of ε tending to zero. Bounded degree gives compactness
by diagonal extraction. Root mass transport to other path sites
holds by counting, first for bounded local tests of finite radius,
then by extension to all nonnegative measurable transports.
No root law on off-path vertices is used. Every path site in
the root component now lies on an oriented double ray, a line,
since the number of finite ends is o(d). Every site has all its
incidences and degree at least three, and the limit admits no
dyadic cycle or nonempty finite set behind at most two outside
neighbors. These statements hold throughout the component by
fixed-radius transfer, since an o(d) exceptional set affects
o(d) roots in any fixed radius. A finite unmarked trap with
at most two neighbors would violate 3-connectivity in H for
large d.

On the invariant event that a P site occurs, there is exactly
**one** P line. Indeed any two P sites seen in a fixed ball
are joined on P in the finite graphs by a subpath of bounded
length, by geodesicity. This line is isometric. Conditioning
further on a P root gives precisely the uniform-P limit,
stationary under its shift. An invariant conclusion there holds
throughout the event with a P line, by transport to a nearest
P site. Under the alleged failure of the theorem there is
positive probability of seeing **both** a P line and a disjoint
Q line, by the fixed-distance assertion just proved.

## No other direction to infinity

In the P law, almost surely every infinite component after
deletion of any finite ball centered on P contains a tail
of P. To prove this, fix an integer radius r≥1 and call a
P center bad if after removing this ball some infinite component
misses P. As P is isometric the deleted P sites form exactly
its interval of radius r. The infinite components in question
therefore include every possible extra infinite component.

In the limit the chosen sections for any fixed ε remain finite,
of order at most V_ε. Their P intervals are disjoint. A P site
is uncovered with probability at most ε. For each covered P
site put on it the number of section marks divided by the
number of P sites in its section. This has expectation at
most ε from the finite counts. These are bounded tests for
each fixed ε.

Count bad centers in any one retained section. For a center
whose radius-(r+1) ball is not contained there as a vertex set,
the center
is within r of a mark by taking the first missing edge.
One mark accounts for at most 2r+1 such centers by isometry.
For every other bad center choose one of the infinite components
off its r-ball that misses P. The component meets the section,
since it has a neighbor in the ball and the (r+1)-ball is
present. It contains a mark of this section, by following it
out of the finite section.

The components so used by two centers separated by more than
2r on P are disjoint. Their balls are disjoint and connected.
Each ball lies in a component of the complement of the other
which meets P. A component missing P therefore avoids that
other ball. It can be joined to its own center avoiding the
other ball, so it misses every component chosen for the other
center. This proves disjointness. Each mark can again serve
at most 2r+1 centers, since these indices have diameter at
most 2r. Hence the number of bad centers in the section is
at most (4r+2) times the number of marks. Redistributing their
indicators equally over its P sites, stationarity gives

    Pr(bad at the root) ≤ ε + (4r+2)ε.

Let ε decrease and use all integer radii. Any finite separator
is in such a ball, so there are at most two ends. Indeed three
infinite components after a finite deletion would persist as
at least three upon enlarging it to a ball by local finiteness.

There is no cutvertex. Removing one could leave no finite
component and so must separate the two tails of P, putting
the vertex on P. Three cutvertices in their order on P would
put the middle one in a component behind the outer pair
missing both tails. Such a component is finite, which is
forbidden. At most two cutvertices remain possible, and
stationarity rules out a finite nonempty subset of P.

## Applying the line results with these hypotheses

Condition on both kinds of lines occurring, using the law with
mass transport between all line sites.

* With one end use the [two distinguished lines argument](line_root_one_end.md#speed-and-the-problem-with-finite-multiplicity).
  P is already distinguished. Even with infinitely many Q
  lines one can choose another one invariantly on an event of
  positive probability, as in [the finite-list argument](line_root_one_end.md#ruling-out-infinite-multiplicity).
  In detail, sites of one Q line within some fixed distance R
  of P have positive frequency, using all R and stationarity
  along the line. The zero-frequency event with even one such
  site is null at a line root and hence everywhere by transport.
  For any fixed positive frequency threshold only boundedly
  many lines qualify, since their sites of index −n to n in any
  finite list reach a P interval of length O(n) for all large n,
  by isometry, and degree is bounded. Fix R and a rational
  threshold giving a nonempty list with positive probability
  and choose uniformly. The two-line alignment and repeated
  two-path substitution of the linked proof give an actual
  dyadic. The additional cut hypothesis in that proof is only
  for the case **without** a distinguishable finite family.
* With two ends use [the line-rooted guard argument](line_root_two_ends.md#what-is-integrable).
  All lines are longitudinal, and two lines give finite mean
  total passage across successive selected guards by counting
  only line sites. There is no nontrivial finite two-pole
  expansion, by absence of finite traps behind two contacts.
  For three disjoint longitudinal tracks this makes the local
  expansion hypothesis of [the three-track proof](three_tracks_unit.md)
  vacuous. For just two tracks use the [finite cells](../shore_push/VertexPairStripCells.md)
  at end-separating pairs. Choose bounded connected pair hulls
  thinned to mutual distance at least ten as there. Anchor at
  the first hit on P in guard order. Two disjoint lines traverse
  every such pair, one site each, so the baseline in each
  band can be taken from their own two passages, of integrable
  total by the line-site transport. A recurrent bounded band
  has a cell giving a through menu of difference gcd one or
  two by the [unmarked argument](one_hub.md#unmarked-components).
  In such bounded bands use the cell proof’s fixed baseline
  with its spanning-tree caps and this through menu. Elsewhere
  use the two line passages. Costs still have finite mean.
  The usual parity closing at two copies
  and the stationary sum argument give a dyadic. No comparison
  on a finite two-pole or moment of the off-line volume is
  required in either case.

Both possibilities contradict dyadic exclusion. This proves
the theorem.

## Keeping the two sets of paths

A separating set X of size o(d) may include P or Q sites. Delete
X off those paths, retaining the sites of X on them with just
their own path edges. Then the component containing P misses
Q, since a first passage between the sets would have to avoid
X. The P component keeps at most z+O_Δ(|X|) sites missing any
incidence of H. It has all its original P edges. All other
components together have the same bound on missing sites.
One may thus vary P while freezing all of Q. The new losses
are o(d), with no power saving asserted. One cannot automatically
invoke the polynomial-loss integer theorem again on this component.

## An exact grid surviving prescribed substitutions

Keep the hypotheses of the theorem, with all constants fixed. On P
take o(d) disjoint intervals of total length h≥αd for fixed α>0.
Keep Q fixed as above. For any fixed ε>0 and all large d there
are **simultaneous disjoint** replacements of the intervals,
avoiding Q, using no other P sites and realizing every combined
increment of even size from K to

    (R−1)h − εd.

Here K is a constant, R=17/16, and R=2 is allowed at order at
most N by the same computer-assisted comparison as in
[the integer theorem](geodesic_integers.md). Extra marks or
prescribed vertices of total number o(d) outside the closed
intervals can be avoided as well. This assertion holds uniformly
in the subsequence sense for the stated little-oh bounds.

Use the partition with a fixed loss η much smaller than ε and α,
and minimum length 100. Trim to the bounded-order sections of
the first paragraph, retaining their marked-site bounds. Drop
those that straddle interval ends or contain a forbidden vertex.
These cost o(d) sites in all since their orders are bounded.
Every section touching Q yields a physical path from P to Q.
Since the sections are disjoint, only o(d) more are dropped by
the theorem. On the remaining sections inside the intervals use
the gcd test in the integer proof. The attainable maximal increments
sum to at least (R−1)h−O(ηd)−o(d), by the spread or site estimate.
Each bounded proper section must miss some incidence since H is
connected, so the number of sections is at most ηd. This absorbs
the additive one per section in the elementary bound.
Sum their bounded menus as in the initial interval argument there.
Adjustments consume only these sections. The rest of the prescribed
intervals stays unchanged, yielding the conclusion.

In particular let a new simple s–t route of length l=O(d)
use any o(d) excursions from P and otherwise retained subpaths
of P of total length h. Chords count as excursions. Cut the
retained subpaths at any isolated prescribed sites. Use its
off-P pieces as Q, including singleton sites when needed. Then

    b ≥ l + (R−1)h − o(d).

This follows by letting ε decrease, with the case h=o(d) immediate.
The same length grid is available on an actual simple cycle
composed of those retained subpaths and o(d) excursions of
total order O(d). The order of traversal need not agree with P.
The argument does not combine separately chosen paths that may
intersect.

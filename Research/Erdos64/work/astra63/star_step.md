# Four-edge star obstructions and eight-edge transfers

30 December 2026 UTC. Here a donor is a nonempty simple graph of
minimum degree at least two with at most one bivalent. A model at
price \(p\) replaces each donor edge by a path of exactly \(p\)
physical edges. All path interiors must be disjoint and avoid the
donor vertices. In a cubic host every donor site is cubic except
possibly the one bivalent. At the [one-defect minimum](terminal_comparison.md)
any such model at a power \(p>1\) is forbidden, since its smaller
donor has a dyadic cycle which lifts with that multiplier.

The [earlier uniform-price examples](uniform_price.md) already
exclude prices two and four as consequences of any fixed short
cycle cutoff. Here we locate the failures on smaller controls and
give a sufficient condition at price eight with arbitrary orientations
of the seven-site pieces. In particular:

* Of the four order-24 and 23 order-26 Markström controls without
  squares or octagons, exactly one at each order misses a price-four
  model. Both also miss price two. There is a short local description
  of each failure.
* Among the 48 admissible orientations of the 78-site Petersen
  construction below, all miss price two, twelve miss price four,
  and **all have a price-eight model of \(K_4\)**. In fact this
  last conclusion holds for every orientation, even dropping the
  cycle avoidance requirement and allowing the symmetric alternative
  at any of the nine smaller pieces. The same conclusion holds on
  every Heawood expansion by the two seven-site pieces.

The controls have longer dyadic cycles. The claims concern literal
uniform models, without allowing alternative local lifts.
See also [the incidence-price converse](turn_converse.md) for
models with fixed turn prices and no prescribed tripod.

## The small star tests

The input is mathematical graph data from the [24-site list](https://raw.githubusercontent.com/oaustegard/experiments/main/erdos-gyarfas/data/order24_markstrom.g6)
and [26-site list](https://raw.githubusercontent.com/oaustegard/experiments/main/erdos-gyarfas/data/order26_markstrom.g6).
The [replay](check_star_step.py) specifies each graph by a Hamilton
cycle with a matching of chords, in the order of the lists starting
at one. Isomorphisms to the listed graphs were checked separately.
In these orders the possible price-four donors are very restricted.
With \(b\) sites and \(\epsilon\in\{0,1\}\) bivalents the model
uses \((11b-3\epsilon)/2\) physical sites. Thus the donor at 24
can only be \(K_4\), and at 26 the additional possibility has five
sites with one bivalent. In the latter case the other four sites
induce \(K_4\) minus an edge, whose ends are the two neighbors of
the bivalent.

For the four cubic sites enumerate all disjoint closed stars, with
all twelve neighbors distinct and off those four centers. For a
fifth, bivalent center choose a free site and two still free neighbors.
This permits its unused neighbor to serve elsewhere. A potential
edge between two centers needs one free middle adjacent to a chosen
leaf of each star. Every leaf has to be used exactly once and every
middle at most once. The check searches the full assignments using
these conditions, and the following early failures suffice.

* At order 24, entry **2** has 285 disjoint four-star placements.
  In every one at least one of the six pairs has no potential edge.
* At order 26, entry **22** has 656 four-star placements. Only
  36 admit all six pairs individually and only two give every leaf
  some possible partner, with **no** overlap between those events.
  There are 6,030 placements including the bivalent fifth center.
  All seven spare sites must then be used as middles. Just eight
  placements give each a potential pair, and in each some leaf
  has no partner.

The price-two count enumerates independent center sets as in
[variable-role projections](cap_dynamic.md). With all incident edges
of the centers used, each outside site must see zero or two of
them. At most one outside site may have odd count if one incidence
can be omitted, with the omitted edge chosen there. Two adjacent
centers are impossible because at least one would have to use the
edge into the other. Square exclusion prevents parallel projected
edges.

## A price-eight transfer at a two-edge model

Use the three-port pieces \(H,H',F\) of the
[square-base paper, §1](https://hexagonmath.org/pdf/2612.08077v1#page=1).
These use the construction of [Exoo](https://arxiv.org/abs/1403.5636)
and the notation of [Garcia, §3](https://arxiv.org/pdf/2609.04686#page=4).
Here \(H'\) is called J in the code. The three ports of \(H\) and
\(F\) have one distinguished short port. A turn using that port
is short, and the other pair gives a long turn. The following prices
count **internal edges only**. A tripod consists of a site and three
paths to the ports, meeting only at that site. An arm of length zero
is allowed when the center is that port.

| Piece | Internal turn prices | Tripods used in the sufficient criterion |
|---|---|---|
| \(H\) | \([2,6]\) short, \([3,6]\) long | \((0,2,2),(2,1,2),(2,2,1)\), short port first |
| \(H'\) | \([2,6]\) for every pair | \((1,1,1)\) |
| \(F\) | \([3,14]\) short, \([5,14]\) long | used only for a relay |

Take a cubic base containing a price-two model of a simple donor.
At its donor sites place \(H\) or \(H'\), and at its private
middle sites, called relays, any of the three pieces. Join ports
with one physical edge for each base edge. Assume for now that all
\(F\) relays use a short turn. There is no restriction on the
roles of the unused pieces outside the model.

Mark the donor edges whose relays use a long turn of \(H\) or a
short turn of \(F\). Remove from the marked graph all edges incident
with an \(H'\) donor site. If each remaining marked component has at
most one cycle, the expanded graph has a price-eight model of the
same donor.

Indeed assign each remaining marked edge to a different endpoint.
On a tree use the child of each edge after rooting. On a unicyclic
component orient the cycle cyclically and the attached trees away
from the cycle. At each \(H\) donor use the displayed tripod that
shortens the assigned arm to at most one, choosing any of the three
if there is no assignment. Every \(H'\) arm already has length one.
Drop unused arms at a bivalent donor. For a pair of arm prices \(a,b\)
we need internal relay price \(6-a-b\) because the two seams supply
the remaining two. We have \(a+b\le4\) always and \(a+b\le3\) on
every marked edge, as required. All relays were private, and at a
donor the arms meet only at the tripod center. Thus the resulting
paths of length eight can be used simultaneously.

## Sharp local obstruction with all turns marked

For this paragraph fix a **cubic** donor, place \(H\) at every
donor site, and prescribe one relay per donor edge as above. Suppose
each relay has minimum internal price three and contains the whole
interval \([3,6]\). Restrict to realizations by a single tripod in
each branch piece and the prescribed relay turns. Then \(a+b\le3\)
is necessary everywhere. Such a realization exists precisely when
the donor is bipartite and has a perfect matching whose incidence
on every vertex of one shore is its short port and whose incidence
on every vertex of the other shore is a long port.

To see this, call arms of length at most one small. Enumeration of
the tripods in the seven-site graph gives the following possibilities
with all arms at most three, allowing interchange of the two long
ports:
\[
              (0,2,2),\ (0,2,3),\ (0,3,3),\
              (1,1,3),\ (2,0,3),\ (2,1,2),\ (2,1,3).
\]
On \(b\) cubic sites at least \(b/2\) must have two small arms,
since every edge needs a small end. Each of these sites has type
\((1,1,3)\), and the three requires a zero opposite. Each of the
other sites has at most one zero. Hence there are exactly \(b/2\)
sites of each kind, every edge has exactly one small end and all
zeros are used against threes. No further three is possible. The
remaining sites are of type \((0,2,2)\). Thus the two kinds are
opposite shores and the zero-to-three edges give the required
matching. Conversely the designated tripods at that matching
realize every required sum.

For \(K_4\) with four \(H\) branches, six marked turns are
therefore impossible on this fixed pattern. Four or fewer always
work by the preceding sufficient criterion. Assume a marked relay
offers \([3,6]\) and nothing smaller, while an unmarked relay offers
\([2,6]\) and nothing smaller. For **five** marked turns there is
also an exact finite rule. Point each donor vertex along its short incidence, and let
\(uv\) be the unique unmarked edge. Failure occurs if and only if
all three other vertices point to \(u\) or all three point to \(v\),
or the four pointers form two opposite pairs. The finite test
enumerates all 81 pointer words against all 64 marked subsets, using
the tripod lists and the two exact upper bounds on arm sums.
For a fixed five-edge subset nine of the 81 words fail. This local
obstruction does not exclude a different selection of branch pieces.

## Choosing the pattern on two bases

View the Petersen graph as the disjointness graph on two-element
subsets of five symbols. For each symbol \(i\), the four pairs
containing it give a price-two \(K_4\). Each of the other six pairs
acts as one relay. A given \(H\) relay produces a long turn on just
one of the five patterns, because its designated neighbor is a
disjoint pair and only one symbol is in neither pair.

Replace one site by \(F\) and the other nine independently by \(H\)
or \(H'\). Two of the five patterns put \(F\) at a short-turn relay.
They are the patterns corresponding to the two symbols of its
short neighbor. If one of these two patterns has an \(H'\) branch,
deleting the edges incident to it leaves a subgraph on just three
vertices, so the sufficient criterion applies. If any \(H'\) exists
and none is a branch in either pattern, there are in total at most
nine marked turns across the two. Indeed one ordinary site belongs
to both sets of four branches, contributing none. Of the eight
remaining ordinary sites at least one is \(H'\), and the other
seven can contribute at most one each. Together with the two \(F\)
turns this gives the claimed bound, sufficient to have a
pattern with at most four. Thus every mixed assignment works.

With nine copies of \(H\) enumerate the \(3^{10}\) short-port
assignments. Only 18 have at least five marked edges on **both**
short-\(F\) patterns. The remaining pattern with \(F\) a relay
uses it on a long turn. For these 18 cases the [replay](check_star_step.py)
uses the full tripod table, imposing \(a+b\le1\) at this relay and
the usual bounds elsewhere. Each succeeds. For each of the 18 it
constructs six paths in the actual 78-site host and verifies the
edges and all vertex disjointness requirements.

To isolate the physical controls with no 4-, 8- or 16-cycle, a
pentagon needs minimum total price at least 17, counting a seam
per turn. Every longer base cycle already has minimum at least
18. The elementary interval test leaves 48 orientations, agreeing
with [the source, §3](https://hexagonmath.org/pdf/2612.08077v1#page=7).
The smaller marked count of the two short-\(F\) patterns is one,
two or four in respectively 24, 18 and 6 orientations. The checker
again constructs all 288 individual eight-edge paths and verifies
the six paths in each host simultaneously.

On the Heawood graph, the incidence graph of the Fano plane,
take the four points off any one line. They give seven price-two
\(K_4\) patterns as the omitted line varies. At a relay line any
designation of the short incident point gives a long turn for
exactly two of these patterns. Indeed the omitted line must be one
of the two other lines through that point. With arbitrary \(H\)
or \(H'\) therefore there are at most fourteen marked turns over
the seven patterns. Some pattern has at most two.

## Further finite checks

For the 48 valid Petersen assignments the small-price counts use
a direct frontier calculation. Label a half-edge zero when unused,
and by \(1,\ldots,L\) otherwise, opposite positive labels adding to
\(L+1\) on a physical edge. At a cubic site allow permutations of
\[
 (0,0,0),\quad(1,1,1),\quad(1,1,0),\quad
                   (j+1,L-j+1,0)\quad(1\le j<L).
\]
The third triple costs one defect. These rules trace every used
edge to donor sites after exactly \(L\) edges per path. No extra
loop or parallel-pair test is needed here since their physical
lengths \(L,2L\) are forbidden or two. For each boundary assignment
count extensions with zero and one defect. Compose the two-entry
counts by truncated polynomial multiplication, first inside each
piece and then over the ten-site base. Subtract the empty assignment.

| Number of orientations | Price 2 models | Price 4 cubic models | Price 4 models with one defect |
|---:|---:|---:|---:|
| 12 | 0 | 0 | 0 |
| 6 | 0 | 0 | 2 |
| 12 | 0 | 0 | 3 |
| 6 | 0 | 0 | 624 |
| 12 | 0 | 10 | 451 |

Run `python -B check_star_step.py` with assertions on. The
[receipt](check_star_step.txt) is separate from the written
arguments. No external graph package or SAT solver is needed for
this replay. These finite results leave open whether all sufficiently
restricted hosts admit a uniform donor at some dyadic price.

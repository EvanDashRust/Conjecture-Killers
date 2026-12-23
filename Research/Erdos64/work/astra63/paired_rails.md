# Separators for two disjoint rails with either through pairing

Use a finite simple graph F with two disjoint paths A,B each
of positive length, oriented left to right. Call b the maximum
**total** length of two disjoint simple paths in F from the
two left ends onto the two right ends. Either matching is allowed.
In particular each simple passage all the way along A avoiding B
has length at most b, and likewise for B. The vertex bound on
degrees in F is Δ.

Mark z sites such that every nonempty set off A and B with at
most two outside neighbors contains a mark. First remove all
sites off the rails without a three-fan to their union, using
fans in F before removal. The [cleaning proof](distant_rails.md#cleaning-off-the-geodesic)
applies word for word to their union. Each component considered
meets a rail, and the one- and two-neighbor counts concern only
sets off both rails. At most 2z marked sites suffice afterward,
including those losing incidences and old surviving marks.
One can discard any component missing both rails.

Take a family of vertex-disjoint ears in this cleaned graph,
including distinct tips. Ears are off the rails internally.
Fix L≥3. The size of the family is

    O_Δ((1+b/L)^4)                                         (1)

in either of the following settings.

* Every ear goes from A to B. Between each of its two **fixed**
  tips even the original F has no ear of length less than L.
* A is a geodesic in F−B. Every ear goes from an interval of A
  to a later interval of A separated by distance at least L
  along A.

The results also hold in the second case with no B, using
ordinary terminal maximum on A. We may choose any of the
subintervals for the tips in the first case. All through
path comparisons below are in the original F.

## Cross ears

Choose a subfamily with its two tip orders monotone, in either
relative direction, and denote its size by h. Give the rungs
indices 1 to h in A order. For the following description read
B in the order giving the same ranks as A, reversing the
description of B if needed. Give each rung including its tips
the corresponding coordinate, interpolating between on the
rails with constant outer tails. Call the two rails and just
these rungs the ladder. Put K=⌈2b/L⌉+10.

An additional path from a rung **interior** to any other ladder
site, meeting the ladder only at the ends, has coordinate span
at most K. To see this, if necessary reverse the description
of both rails so the connection goes forward. Use it as a jump
on one rail. Use a partial rung at the first end, choosing
the rail of the other end if that end is a rail site. At an
interior other end use a partial rung to this same chosen rail.
On the opposite rail, between the two coordinates use every
strictly intermediate rung to switch, omitting one if necessary
to make their number even. The advancing rail portions of
this zigzag meet neither the jump nor its two outer portions.
An intermediate visit to the jump rail lies strictly between
its two vacated sites. Thus we have two disjoint passages,
each joining the ends of its own rail, whatever the original
directions. For span greater than K the zigzag alone exceeds b.
This proves the assertion. We will not require a bound on
additional edges having both ends on rails.

For each rung i construct a same-rail return near i as follows.

1. If another rung interior is reachable from its interior off
   the rails, take a first connection between different rungs.
   Its ends have index difference ≤K. The two returns through
   this connection obtained by following the subrungs out to
   either rail have combined length at least 2L. Use the longer.
2. Otherwise the component W off both rails containing the rung
   interior meets no other rung interior. All its rail contacts
   have coordinates within K of i by taking an approach to the
   rung. Write a,c for the rung tips. In W with just a,c and
   their edges into W restored they are at distance ≥L. Take
   a site v of the rung at distance ⌊L/2⌋ from a in that graph,
   hence at least that far from c too. The original fan at v
   has two arms to different sites of the same rail. Say that
   rail contains a. If the two-arm path uses a, use it. Otherwise
   go from a along the rung to the first hit of the two-arm path
   and follow it through v to the other end, taking either
   direction if v is hit first. This is a simple return from
   a through v, of length at least ⌊L/2⌋. The same argument
   applies on the other rail with c. The prefix to v is entirely
   inside W after the first edge. The distance used here is to
   one fixed tip, as required by the hypothesis.

Every return has rail tips and rung sites at coordinates within
K of its index. Returns selected with index gaps greater than
4K have disjoint interiors. In case 1, if two joining paths
met off the ladder, a component off the ladder would connect
their rung interiors, violating the additional-path bound.
Case 2 uses a whole isolated component and cannot interfere.
Use the separated returns on their respective rails in place
of their intervals. The two paths are disjoint and of the
original matching. Greedy selection gives

    h ≤ (8K+1)b/⌊L/2⌋ = O((1+b/L)^2).                      (2)

## Ears on one rail

Use a monotone subfamily again. If tips on the two portions
of A have increasing orders along the original A, one can
switch between those portions at consecutive rungs in order,
using the largest odd number possible, to go from the first
end of A to its last. Keep B. Hence h≤b/L+1.

Otherwise the rungs are nested. Orient the two portions of A
from their respective outer ends, so the tips now have matching
orders. Use this ladder **in F−B**. The portions can be extended
to the corresponding outer endpoints of A. Every cycle in
F−B meeting A at least twice has length at most 2b, by using
its longer arc between the first and last A sites on it with
the outer parts of A and keeping B unchanged. Consequently
the [ordered ladder argument](distant_rails.md#ordered-rungs)
gives the additional-path span bound K for **all** additional
paths off the ladder in F−B, including between rail sites.

When two rung interiors communicate in F−B off the two
portions, use the paired-rung return as before. Among isolated
rung components omit the one, if any, meeting the intermediate
segment of A. The remaining isolated components W have contacts
just on the two portions of A, except for possible edges to B.
When W has no edge to B its original three-fan at a midpoint
cannot use B. The same construction as in the cross case gives
a return of length ≥⌊L/2⌋, using geodesicity in F−B.

There are only O(b/L+Δ) remaining exceptions, the isolated
components W with an edge to B. For each choose a link from
a rung interior through W to a B site, touching its rung just
at its start. These links otherwise miss the ladder and the
rest of B. At most Δ choices can use the same site of B.
For i<j in this list with distinct B sites, a through system
can use all j−i−1 intermediate rungs:

* Send one outer A end up to rung i, by a partial rung and
  its link to B. Send the other A end along the opposite
  portion, switching at every intervening rung to reach
  either tip of rung j. Use its partial rung and link too.
* Use the two outer B tails up to their respective links.
  The B site earlier in the orientation of B must be joined
  to the right end of A and the later to the left end of A.
  This dictates which A end takes rung i, a free choice.

The terminal pairs are crossed and the routes are vertex-disjoint.
Thus j−i−1≤b/L. Compare all indices to the first one, withholding
at most Δ with its same B site. This proves the exception count.

For all other indices select returns with index gaps greater than
4K. As in the original ordered case omit indices within 2K of
either end and install the returns on the cycle of the outermost
rungs and the two rail portions. It is a simple cycle in F−B
meeting A twice, of length at most 2b. This gives the same
order bound (2) with dependence on Δ. In either case
Erdős–Szekeres on the original family gives (1).

## From disjoint ears to cuts

For the two specified subsets of rail sites take the vertices
off both rails together with those tips, removing all rail
edges and all nonrail edges between tips on the same side of
this particular cut. A path from one side to the other can
be truncated to an ear by taking successive visits on opposite
sides. Thus the bound on disjoint ears gives a vertex separator
of the same order by Menger, with deletions on the tips allowed.
The hypothesis on fixed tip prices in the first case is needed
for each possible tip pair when making this deduction. These
separators may be computed for every cut after the **same**
initial cleaning.

# Two-site pentagon replacements with controlled socket pairs

30 December 2026 UTC. This is a conditional descent for arbitrary
triangle adjacency. We spell out why two separate visits to a
pentagon cannot be priced as two independent choices of a long arc.

Take disjoint physical pentagons P and triangles T with unit seams
between different pieces, at most one per socket. At P use exactly
four of the five sockets, numbered 1,2,3,4 in order after the
omitted socket 0. A matching of P–P seams supplying one deletion
per pentagon is one way to get this arrangement. The site 0 stays
available inside its pentagon. Call 2 and 3 near, and 1 and 4 far.
Assume no used P–P seam joins two near sockets. Form J by putting
one vertex in place of each T, and an edge between the two groups
\(12\mid34\) at each P. Keep the selected seams on their groups.

In the absence of physical dyadics, J is simple. A repeated pair
would have two adjacent contacts at each endpoint and yield a
square. We prove that **every dyadic cycle of J forces a physical
dyadic except possibly a single pattern**. That pattern is a
four-cycle on a T, the two groups of one P called B, and one
group of a second P called C. The used contacts at B are 2,3.
The contact from C to B is far and the contact from C to T is
near. Thus a matching or other socket selection avoiding this
pattern yields a dyadic-free J, a strict descent if its degrees
meet the relevant comparison.

A sufficient local condition is that every T receive at most one
near contact, since the exceptional pattern needs two. If the
surrogate has full degree, a single exceptional pattern can instead
be handled at the **two-defect** comparison alone. Delete its
retained B–C seam in J. Every cycle in the smaller subgraph was
already tested in J, and the deletion leaves two bivalents. This
does not by itself give the one-defect comparison.

## First reductions

Let k denote the dyadic length. Write t for the number of T's,
g for crossings of a P edge using 23, d for the other crossings
and u for visits at just one corner of a P. Hence
\(k=t+2g+2d+u\). Count a seam in each turn price and subtract
twice its logical cost. A T gives \(0,1\). A crossing of type g
gives \(-2,1\), and a crossing of type d gives \(-1,0\).
Every same-side visit can use its one physical edge for zero
deviation, including when **both** such visits to the same P occur.
There is no other form of a repeated P.

There are \(g+d+t+u\) used exterior seams. Each supplies at most
one near incidence. The demand is \(2g+u\) plus one for each 13
or 24 crossing, so \(g\le d+t\). If \(3\mid g\) the g turns
cancel. At residue one modulo three they can give 1 or minus two,
so either \(d\ge1\) or \(t\ge2\) suffices. At residue two they
can give minus one or two, so either \(t\ge1\) or \(d\ge2\)
suffices. The inequality leaves only
\[
                          g=t=1,\qquad d=0 .
\]

## Two directed arms

Now each exterior seam uses exactly one near incidence. Orient
the seam from that end, counting a T end as far. Every same-side
visit is entered at its far and left at its near socket, so the
two chains from the unique 23 crossing B to T are directed in
that order. The arms can meet only at repeated pentagons, each
using both same-side passages.

Take the short turn at B for deviation minus two. At a repeated
P the pairing 12,34 may instead use the far-to-far path 104 and
the near-to-near edge 23, for an increase of one. These paths
are disjoint. If the two visits lie on the same directed arm,
this replacement preserves one cycle: the exterior middle pairs
the first near to the second far. Take the further increase of
one at T. If two repeated P's lie on opposite arms in reversed
orders, switch at both for the required increase of two. The first
switch separates the B and T portions, with one visit of the other
P in each portion. The second switch rejoins them into one cycle.
All choices elsewhere stay on the short arcs.

It remains that the y repeated P's are on opposite arms in the
same order. The following calculation uses this ordering explicitly.

## Ordered repeated visits

For \(y>0\), cut the two arms into strips at these y pentagons.
Each consecutive pair of levels from B to T gives a genuine
simple circuit of physical pieces. At the lower end toward B
take the 23 crossing, and at the upper end toward T take 14
if a repeated P, or the T itself at the last step. Within one
strip the intermediate pentagons are distinct and each uses
adjacent sockets. Arcs in different strip tests need not coexist.
Writing \(n_i\) for the numbers of piece visits in these \(y+1\)
circuits gives
\[
                         \sum n_i=k-1 .
\]
Each repeated P was counted twice on both sides, and B is only
one physical visit.

For the first y strips of length n the prices are the sum of
\(\{3,4\}\) and \(n-1\) copies of \(\{2,5\}\). At the last strip
use \(\{2,3\}\) instead of \(\{3,4\}\). Direct addition through
nine shows that each of the first y lengths is five or at least
ten. The last is three or at least nine.

No three consecutive strips among the first y have length five.
Otherwise follow the two arms over these three strips, with only
the first and last levels turned. The two intervening repeated
pentagons use their original disjoint 12 and 34 edges. On the
resulting single circuit there are fourteen adjacent visits
with augmented price two, plus the one 14 turn with price
four. This gives 32.

Thus \(k\ge 5y+5\lfloor y/3\rfloor+4\), implying
\(k\ge6y+8\) for \(y\ge9\). For \(1\le y\le8\) round the
same lower bound up to a dyadic. Only \(y=2,k=16\) would
violate the desired bound. But a total of 15 is impossible:
two fives and a three give 13, and any increased length adds
at least five.

Return to the original circuit. There are \(k-2\) adjacent
P visits and one T. The short choices cost \(2k-2\). Increase
by one at T if \(2k+2\) is one modulo three and by zero otherwise.
These are the only two residues since k is dyadic. Increase
\(\lfloor(2k+2)/3\rfloor\) unrepeated P visits by three each,
reaching \(4k\). There are enough since \(k\ge6y+8\) and
there are \(k-2-2y\) such visits. Repeated P visits still use
disjoint edges. This last calculation also works for \(y=0\),
\(k\ge8\). At \(y=0,k=4\) the two arms use just one intermediate
P visit in total. Neither can both be direct, and this is exactly
the stated TPP pattern.

[Finite controls](check_p_dimer.py) and [receipt](check_p_dimer.txt)
test the switch topology on all placements up to five repeated
pentagons, the small strip arithmetic and the dyadic rounding
through one thousand repetitions. The result does not assert a
socket selection with the stated conditions in every assembly.

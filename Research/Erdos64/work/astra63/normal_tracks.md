# Normal routes through the chorded sites

Use the sites and turn names of hexagon_defects.md. The graph is
subcubic with a hexagon factor and has no dyadic cycle. Let \(H_0,R_0\)
count the plain and chorded sites, \(B_H,B_R\) their missing sockets,
and \(e\) the number of seams between the two types.

**Additional bounds.**

* Put \(p=(B_R+e)/2\). Then \(R_0\le p(p-1)\). In particular an
  entirely chorded connected example with four holes has at most
  two sites, and the two-site example in the defect checker is sharp.
* If there is one plain site or there are two plain sites, there must be at least
  **six** holes. Consequently a connected example with exactly four
  holes and more than two sites needs at least three plain sites.

No longest-path assumptions are needed for these two bounds.

## Pairing all R sockets

At each R pair its two sockets \(1,4\) to its two sockets \(3,5\)
by a bijection. Pair all four sockets, including missing ones. Choose
the bijection to avoid pairing two seams to the same neighboring site.
Indeed, any offending normal pair must be a at R, and its two ends
at the other site must be opposite at H or the s pair at R, by the
two-site prices. At most one such pair can occur since both candidate
a pairs use socket 4 and a socket has at most one such opposite.
Choose the other matching if necessary.

Follow seams through the paired R sockets. Stop at any hole or H
socket. A route cannot repeat an R, since a first repetition would
close a circuit normal except at the pivot. The only possible miss
from the R-return lemma is an immediate return, forbidden by the
chosen pairing at the intermediate site. The same reasoning excludes
closed R routes and a route from H back to that same H with no other H
inside. Thus the R sites are traversed by p paths whose ends are
holes at R or contacts to H. A paired pair of holes at one site is
a path with no seam. Each R occurs on two different paths. Each path
uses a different set of physical seams.

## Two paths share at most two R sites

For two of these paths consider successive common R sites along the
first path. Join the two intervening segments, using the corresponding
segment of the other path. The first segment has no internal site on
the other path, so this is one simple quotient circuit. Its internal
turns are normal, and only its two endpoint turns are undetermined.

For a circuit of order at least three, both endpoint turns have to be
nonnormal by the R-return lemma. In fact they must both be s. Two w
turns fill the interval and give slack at least minus two. For s,w
the interval is also full. A single a inside would give slack at least
minus two. With just r inside, the minimum minus one is divisible by
three and cannot be a power, whereas slack minus four requires that
power for a miss. A circuit of order two must use one a and one s.

Suppose \(u,v,w\) are three consecutive common R sites along the first
path. Both associated circuits cannot have s at \(v\), since both edges
of the first path there would then use sockets 1 and 4, a nonnormal
turn. Nor can both circuits be two-site circuits, since each such
parallel pair at R uses socket 4 and the two double connections are
edge-disjoint.

Hence one circuit is a double, say between \(u,v\), with a at \(v\)
and s at \(u\), and the other circuit uses s at \(v,w\). At \(v\)
the a and s pairs share socket 4. It cannot be the first path's edge
toward \(u\), as the second circuit uses the first path's other edge
there and its remaining edge belongs to the other path. Thus the
second circuit uses the second path's parallel seam \(vu\). Replace
just this seam by the first path's seam \(vu\). This does not change
the site sequence of that longer circuit. At \(v\) the new turn is
normal because both edges are now on the first path. At \(u\) the
second path's other edge uses 3 or 5, since the two parallel seams
use 1 and 4 and its old turn was normal. Hence the new turn at \(u\)
is normal too. Only the turn at \(w\) may be nonnormal. This contradicts
the R-return lemma. The count is therefore
\(R_0\le2\binom p2\).

## At most three routes between two H sites

Include direct H–H seams as routes in this paragraph. For a fixed pair
of distinct H sites A and B, take the routes joining them without
another H inside. We claim that at most three exist. At either end,
the following restrictions hold for two different routes.

1. If their socket distance is two at A, they cannot share an R.
   Otherwise close at the first common R along one route. The other
   route to that contact is internally disjoint. A normal closure at R
   is ruled out by the R-return lemma, and an s or w closure with the
   angle two always hits. If one route is indirect, the two disjoint
   routes must then have angle three at B.
2. If their socket distance is one at A and they meet at R, their first
   common R must immediately follow A on both routes. The turn between
   the two arriving seams at this R is s or w. Indeed a normal turn
   would hit by the R-return rule. A nonnormal turn together with H
   angle one hits whenever there is another intervening normal turn.
3. For internally disjoint routes at distance one at A, if either is
   indirect the opposite distance must also be one and there is exactly
   one normal turn, of type a, in their two interiors combined.

Here are the price checks. With at least one interior r all the sums
in question are full. The endpoint pairs \(11,12,13,22,1s,1w,2w\)
give slack at least minus two. For \(2s\) the slack is minus four
before any a is added, and the minimum minus one would be divisible
by three. With only a inside, for \(k\ge9\) copies the slack is at
least ten and the interval from six above the minimum is filled.
For \(0\le k\le8\) the only misses are one a with 11 and zero a with
12, 13, 1s or 1w. See check_normal_tracks.py.

If there are at least three routes, case 2 is itself impossible. At
that first common R the two incoming sockets are in one part of the
normal \(K_{2,2}\), and the two outgoing ones in the other. Exchange
the continuations. The new pairing still avoids immediate returns,
since both incoming seams come from A and neither continuation starts
by returning there. Both routes stay indirect, and their B sockets
are interchanged. A third route has a socket of the same parity at A
as one of these two routes, hence at distance two from it. Rule 1
would require the B socket of that third route to be opposite two
different sockets, impossible.

Suppose four routes exist. Any indirect one has at most one of the
other three at distance two at A by rule 1, and at most one opposite.
Therefore it has a distance-one partner. Rule 3 now says the indirect
route uses just one R of type a. Two such indirect routes cannot share
an R, since two a pairs would need the same socket 4. If disjoint they
give a circuit with two a turns and two H turns, which hits for every
choice of the latter by the small menu calculation.

Thus at most one of the four is indirect. With four direct seams the
four sockets on each side must have two of each parity, or three
same-parity sockets would need three sockets pairwise of different
parity on the other side to avoid a distance-two double. Four sockets
with two of each parity admit a matching by two unit rim edges.
The matchings at A and B differ since a pair of seams adjacent at both
ends would yield a square. Together they give a single octagon.

Finally suppose just one route is indirect. At least one direct route
is adjacent to it on each side. By rule 3 the same direct routes are
adjacent on both sides. There cannot be two of these since they would
have distance two from one another on both sides, giving an octagon.
Thus the remaining two direct routes have distances two and three from
the indirect one, interchanged at the other end by rule 1. A socket
two away and the opposite socket are adjacent on each side, giving a
square on the two direct seams. This proves the claim.

With just one H site, each of its six sockets is already a hole or
reaches a distinct R hole. With two H sites at most three routes can
join them, so at least \(12-2\cdot3=6\) sockets cost distinct holes.
This proves both assertions.


The six-hole bound for two plain sites is sharp. Use three seams with
successive endpoint pairs \((0,0),(1,2),(2,5)\) on their two rims.
Each seam pair has different distances at its two ends. Every crossing
cycle must use exactly two seams and therefore misses every power.

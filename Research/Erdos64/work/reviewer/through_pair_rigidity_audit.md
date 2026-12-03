# Two disjoint through paths cannot have rigid total length

Let $K$ be finite, simple, cubic and 3-connected, with edge $lr$.
Suppose $B=K-\{l,r\}$ contains no 4- or 8-cycle. If $K\ne K_4$,
there are two systems of disjoint paths between the two left and two
right tips whose sums of lengths differ. The matching of endpoints
may vary. A tip common to both pairs uses a path of length zero.
Equivalently, $K-lr$ has simple cycles containing $l,r$ of two
different lengths.

Select two internally disjoint $l$–$r$ rails $P,Q$ not using $lr$,
which exist by 3-connectivity. Assume all such selected pairs have the
same total length. Every internal rail site has one unused incidence.
An unused chord along the same rail would shorten it, and there are
no unused incidences at either $l$ or $r$.

## Unused components and the four-tip step

Each component $C$ off the two rails has at least three edges to them
by 3-edge-connectivity. Each endpoint on the rails is distinct. If
three attachments on one rail were at positions $i<j<k$, then the
distance in $C$ between the interior neighbors of positions $i,j$
would have to be $j-i-2$, by rerouting the fixed rail. The formulas
for the other two pairs violate the triangle inequality. This counts
distance zero correctly when interior neighbors coincide. Consequently
there are three or four attachments, with at most two on either rail.
A singleton necessarily has two on one rail; the two-edge detour must
equal a two-edge rail interval, yielding a square in $B$.

For three attachments, a nontrivial $C$ has distinct attachment sites
inside $C$: repeated contact at a site would leave at most two edges out
of the rest after moving that site across the cut. Nor does $C$ have
a bridge, since each side would require at least two external edges.
Thus $C$ is a 2-connected three-pole (subcubic and bridgeless).
Between the two attachment sites on the same rail it has paths of
different lengths: for a triangle this is immediate; otherwise use
[Chiba, Ota and Yamashita, Theorem 3](https://arxiv.org/pdf/2008.09783#page=3)
with the third degree-two site exceptional. Either choice can replace
the same rail interval, contradicting rigidity.

If a four-attachment component contains a bridge, the bridge splits
the attachments two and two. A nontrivial side would be the genuine
three-pole just described, counting its bridge incidence. If its two
old feet are on one rail, vary the path between them. If on different
rails, vary a path from one foot to the bridge site and append the
bridge and a fixed continuation to the same rail on the far side.
Hence such a component must consist of one edge. Each of its ends
attaches once to each rail; two feet on one rail at the same end would
again give a square. The two feet on either rail are at distance three
along that rail by rerouting through the edge.

The only remaining possibility is a bridgeless, hence 2-connected,
four-attachment component. Its four tips are distinct degree-two sites
$a,b$ (to one rail) and $c,d$ (to the other). Every simple $a$–$b$
path has the same length $D$; likewise all $c$–$d$ paths have length
$E$. Every vertex $z$ of $C$ is on some $a$–$b$ path by 2-connectivity,
so $d(a,z)+d(z,b)=D$. Therefore

$$E\le\min(d(a,c)+d(a,d),\ 2D-d(a,c)-d(a,d))\le D,$$

and by symmetry $E=D$. Select two internally disjoint $a$–$b$
geodesics. An external connector of length $h$ between their interiors
would yield two simple $a$–$b$ routes summing to $2D+2h$ (crossing the
connector in opposite directions). There is no such connector, so the
interiors belong to different components of $C-\{a,b\}$. The degenerate
case $D=1$ itself contradicts 2-connectivity and equal path lengths.
Since $a,b$ both have degree two, and 2-connectivity forces every
component to attach to both, there are exactly two components.

If $c,d$ lay in the same one, take two disjoint links from $\{c,d\}$ to
$\{a,b\}$, truncating each at its first target. Both remain on that
side. Between the ends $a,b$ use the geodesic on the other side. The
resulting simple $c$–$d$ path has length at least $D+2$, contradicting
$E=D$. Thus the separations cross: $a,b$ are on different sides after
deleting $c,d$, and conversely. A component after deleting all four
tips can neighbor at most one of $a,b$ and at most one of $c,d$,
by the two different separations. It has no other neighbors in $K$.
These at most two *vertices* therefore separate it from $l,r$ in $K$,
which is impossible. There are just four vertices in $C$; as a
connected graph of degree two it is the forbidden square.

## Eliminating the resulting permutation

The unused incidences now give a bijection of rail sites. Each rung
is either a direct edge of length one, or a length-two path whose
middle pairs to another such middle via one edge. Number each rail's
sites from $l$ to $r$, writing $\pi_i$ for the opposite site of rung
$i$ and $\lambda_i$ for its length. If $i<j$ but $\pi_i>\pi_j$,
switch the prefix of each rail to the opposite suffix via these two
rungs. Total length is preserved only if

$$j-i+\pi_i-\pi_j=\lambda_i+\lambda_j.$$

The two rail intervals and the two rungs form a simple cycle of
twice this common value in $B$. Equal-type inversions would give a
square or octagon. Each inversion is therefore mixed and its index
gap plus value gap is three.

The permutation is a direct sum of singletons and triples $231,312$.
To see this locate the value $1$. If first, remove its singleton. If
second then the first value is $3$, and the inversion of $3$ with
$2$ forces $2$ to be third. If third, the preceding values must be
$2,3$. No later occurrence is possible. Repeat after removing this
prefix. In a triple, the consecutive pair not inverted relative to
each other has equal rung type because both invert with the third.
Two short rungs there would give a square. Thus the pair consists
of two long rungs.

Take any matched pair of long middles. Its positions on $P$ and on
$Q$ each differ by three. Replace the three-edge $P$ interval by its
route along the two middles. The two old internal rail sites now
lie in one unused component. If either old site had a long rung, its
old middle is a third unused vertex, distinct from the two now-used
middles. The classification for the newly selected pair of rails
rules this out. Both intervening rungs must therefore be short.
Two long rungs do not invert, so the two members of each matched
pair have the same displacement $\pi_i-i$.

The consecutive long pair has displacement $+1$ for $231$ and $-1$
for $312$. These are the only occurrences of those respective
displacements. At the earliest triple of a given type its first long
rung cannot have an earlier partner of its displacement, while a later
partner at distance three would have the next long rung in its strict
interior. No triple exists. For the identity permutation any surviving
long pair would have consecutive short intervening rungs, yielding a
square. All rungs are short and there can be only one, also by excluding
a square. That is precisely $K_4$.

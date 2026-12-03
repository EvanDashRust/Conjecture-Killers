# Dyadic path avoidance at a high geodesic bottleneck

In a minimum pole $H$ as in `UnrestrictedPoleCuts.md`, suppose the two
terminals $s,t$ have distance $d\ge3$. Identify them into $w$, forming
a simple graph $J$ of order $|H|-1$ and minimum degree three with $d_J(w)=4$.
For every edge set $E_0$ such that $J-E_0$ has total deficiency at most
two, $H$ has a dyadic $s$–$t$ path avoiding all corresponding edges.
Indeed minimality forces a dyadic cycle in $J-E_0$ (a possible leaf can
be discarded first). It must visit $w$ by avoidance in $H$. Its incident
edges there must come from different old terminals by the same avoidance.
In particular, this works for every individual edge.

## Distances four and eight at arbitrary interior degrees

If $d=4$ or $d=8$, $H$ has an $s$–$t$ path of dyadic length at least
$2d$. Form the directed layer graph of shortest paths from $s$ to $t$.
If there is an obligatory edge, the single-edge avoidance lemma suffices.
Otherwise two edge-disjoint shortest paths exist by directed Menger.
Two such paths meet shared vertices in the same layer order. Between
successive shared vertices they form two disjoint-interior equal-length
arms. The common arm length is at least three and cannot be dyadic:
length one is excluded by simplicity, and dyadic arm length gives a
dyadic cycle. At distance four there cannot be a single bubble of
arm length four, nor two bubbles each of length at least three.

At distance eight there is a common internal vertex $v$ on every
shortest path by vertex Menger, since two internal-vertex-disjoint
geodesics would give a 16-cycle. Both its prefix and its suffix have
two edge-disjoint directed choices: an obligatory edge on either side
would be obligatory globally. The preceding argument shows neither
segment can have length one, two, or four. Their lengths sum to eight
so they must be three and five. Reverse the terminals if needed so the
prefix has length three. In particular $v$ has at least two different
incoming and two different outgoing edges, hence degree at least four.

Let $a,b$ be the two neighbors of $s$. A predecessor of $v$ in these
prefixes cannot meet both $a,b$ (a square through $s$); likewise
neither $a$ nor $b$ can meet two predecessors (a square through $v$).
The prefix choices therefore are exactly $sapv,sbqv$, with $p\ne q$.
Deleting the opposite edges $wa,qv$ in $J$ makes at most $a,q$
deficient, since each of the distinct high vertices $w,v$ loses only
one incidence. No geodesic survives both deletions. The avoidance lemma
now supplies a dyadic terminal route of length at least sixteen.
The same two-edge argument applies at any distance when an obligatory
vertex is at geodesic distance three from a terminal and there is no
obligatory edge.

## A fixed-cutoff obstruction to the common-edge assertion

For every fixed $R\ge16$ there is a genuine ordinary two-pole with
3-connected completion, just one interior vertex of degree four,
all other interior sites cubic, no dyadic cycle of length at most
$R$, and no common edge of all its shortest terminal paths. Indeed its
only terminal length at most $R$ is eight.

Take $C_6,C_{10}$ sharing exactly a vertex $v$. The vertices $s,t$
opposite $v$ in their respective circles are the terminals. Use also a
disjoint cubic cage $X$ of girth $g>12(R+10)$. Such a cage is 3-connected
by the cubic case of [Fu, Huang and Rodger](https://doi.org/10.1002/%28SICI%291097-0118%28199702%2924%3A2%3C187%3A%3AAID-JGT6%3E3.0.CO%3B2-M).
On one shortest $g$-cycle choose twelve edges whose nearest endpoints
on the cycle are all more than $R$ apart for distinct chosen edges.
These endpoint distances hold in $X$, since every shorter arc of a
shortest cycle is a geodesic. Subdivide the edges by $z_1,\ldots,z_{12}$
and join these vertices bijectively to the twelve ring sites other
than $s,t,v$. Any ring-to-ring excursion via $X$ uses a path between
distinct $z_i$ of length greater than $R$. A cycle confined to $X$
has length at least $g$. The only remaining cycles are the rings
themselves, of lengths six and ten. The four short terminal paths
independently use one of two three-edge and one of two five-edge
arcs, sharing $v$ but no mandatory edge.

After adding $st$, the ring core is 2-connected: deleting $v$ leaves
the two surviving ring paths joined by $st$, and deleting another
single ring site leaves both rings connected to $v$. With one deleted
ring site and at most one deleted cage site both sides remain connected
and a joining edge survives. With two deleted ring sites every surviving
ordinary ring vertex still has a cage link. Of the unlinked sites,
$v$ has four linked ring neighbors, and each of $s,t$ reaches a linked
neighbor or its surviving mate with both mate-neighbors intact.
With no deleted ring site, all surviving original cage sites are
connected after the corresponding at most two vertex/edge deletions in
the 3-connected cage. A surviving subdivision vertex with both ends
deleted still reaches the intact ring core via its link. Thus the
completion is 3-connected. This construction only avoids the prescribed
finite set of lengths, and makes no assertion of global minimality.

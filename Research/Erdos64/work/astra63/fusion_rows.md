# Distinct arrivals, a forced exponent and a simultaneous control

Use the least graph \(H\) in the [one-defect comparison](terminal_comparison.md).
Write \(g\) for its girth and \(p\) for the largest power of two
strictly below \(g\), allowing \(p=2\). Dyadic path and cycle lengths
start at four. These are written consequences. The finite control
below has a separate exhaustive checker.

## A long path from a fusion

Fix \(x,y\) at distance at least three in \(H\). If there is a
bivalent site, require it to be \(x\). In the full cubic case there
is no restriction beyond the distance.

1. Two dyadic \(x\)–\(y\) paths can be chosen with different first
   edges and different last edges.
2. At least one such matched choice contains a path of length
   **at least \(2p\)** unless the following happens. The unique
   shortest path has dyadic length \(d\) with
   \[
                         g-p\le d\le p/2 .
   \]
   It lies on a simple cycle through \(x,y\) whose two arcs have
   lengths \(d,p\). In fact *every* matched choice either has a
   path of length at least \(2p\) or exhibits this exception.

In particular all distances other than the listed dyadics force the
larger exponent. If \(g>3p/2\), there is no exception. For example
when \(9\le g\le15\), only distance four with \(g\le12\) can escape
the length bound sixteen.

Fuse \(x,y\) to a site \(z\). There are no loops or parallel edges.
The new degree is at least five and all other degrees are at least
three. Even after deleting any one prescribed incidence of \(z\)
the smaller graph has at most one bivalent site. The forced dyadic
cycle opens to a dyadic path between the two preimages. Otherwise
the cycle would already be present in \(H\). In the bipartite
relation of first and last edges, no single endpoint covers every
pair. Consequently the relation contains a matching of size two.
This uses the incidence idea in [the two-pole minimum](terminal_fusion.md)
in the one-defect class.

Traverse the two matched paths, reversing the second. The walk
is cyclically nonbacktracking by the two distinct incidences at
each end. If both lengths are less than \(2p\), each is at most
\(p<g\). A repeated vertex around this cyclic walk would split
it into two positive nonbacktracking closed segments. Each would
contain a simple cycle, contradicting total length below \(2g\).
Thus the two paths form a simple cycle. Their lengths must differ,
since two equal powers would give a forbidden cycle. The larger
must be \(p\), since two lengths at most \(p/2\) give total length
below girth. This proves the inequalities. The shorter path is
the unique geodesic, as two distinct paths of length at most \(d\)
give a cycle of length at most \(2d<g\).

## The two terminal rows

In the genuine defect case put \(x=q\), \(N_H(q)=\{s,t\}\), and
\(B=H-q\). For every interior \(y\) adjacent to neither terminal,
the [two near-power paths](interior_saturation.md) of lengths
\(D_1-1,D_2-1\) from \(s,t\) can therefore be chosen with
**distinct final edges**. Outside the distance exception at least
one of the two powers is at least \(2p\). The paths may still use
the other terminal. When the two powers agree, every such pair
intersects away from \(y\).

There is also a restriction on the predecessor vertices. Call
an interior vertex covered when it has a path of length \(D-2\)
from either terminal in \(B\). Every common nonneighbor \(y\)
has at least two distinct covered neighbors. Indeed the two
predecessors above are interior, as \(y\) is adjacent to neither
terminal. Delete the last edge of the respective paths.

More generally a vertex \(v\) of \(H\) has at most
\(\deg_H(v)-2\) uncovered interior neighbors, provided \(v\ne q\).
For a direct argument, suppose there are at least
\(\deg_H(v)-1\) such neighbors. Join \(q\) to all these neighbors,
then delete \(v\). The joined neighbors have degree at least three
and at most one other neighbor of \(v\) can be deficient. The
degree of \(q\) is at least three even when \(v\) was a terminal.
A dyadic cycle is forced. One new edge alone would certify
coverage of its interior endpoint. Two new edges would give
a path in \(B-v\) of length \(D-2\) between two neighbors of
\(v\), closing through \(v\) to a forbidden cycle in \(H\).
In particular in the cubic interior case the uncovered sites
have pairwise disjoint open neighborhoods, so there are at most
\((|V(H)|-1)/3\) of them. Indeed each has three neighbors, all
different from \(q\). By the [high-neighbor restriction](interior_saturation.md),
the same disjointness holds in general unless \(H\) has just one
high vertex, of degree four. In that exceptional case it is the
only possible common neighbor and can be shared by at most two
uncovered sites.

## An unbounded control for alignment and intersections

There are arbitrarily large triangle-free, 2-connected dyadic-free
graphs \(H_0\) with a bivalent \(q\) and nonadjacent cubic neighbors
\(s,t\) satisfying the following simultaneously. Write \(B_0=H_0-q\).

* In **each** of \(H_0,B_0\) every nonedge has a simple path of
  length seven between its endpoints. Every distinct pair without
  a common neighbor has a simple path of length eight, and every
  distinct pair involving \(s,t\) or the surviving \(q\) has a path
  of length eight whether or not it has a common neighbor.
* At every common nonneighbor of \(s,t\) in \(B_0\), the two
  length-seven paths can be chosen with different final edges.
  Thus the powers can agree in every row at once. Every such
  pair intersects away from the endpoint. At each of two cubic
  endpoints there are even two choices of matched pairs, avoiding
  the opposite terminals, whose sets of intersections away from
  the endpoint are disjoint.
* Both graphs are 2-connected. The two high vertices are
  nonadjacent with no common neighbor. Every interior site is
  covered, already by a length-six path in \(B_0\).
  The graph does have **additional bivalent vertices**, so this
  does not test the full minimum-degree assumption.

Start with vertices \(0,\ldots,17\), where \(q=0,s=1,t=17\).
Use the following edges with unordered endpoints.
~~~
0 1     0 17    1 2     1 14    2 3     2 6     3 4
4 5     4 17    5 6     6 12    6 16    9 10    9 15
10 11   10 16   11 12   11 14   12 13   13 15   13 17
~~~
Between 6 and 9 add \(r\ge3\) internally disjoint three-edge paths,
using 7 and 8 inside the first and fresh vertices for the others.

The [checker](check_fusion_rows.py) exhausts all simple paths between
each pair in both graphs for \(r=3\). It checks connectivity after
deleting each site, all the length and incidence conditions, and the
disjoint intersection sets at 10 and 12. Both graphs have cycle
length set
\[
                  \{5,6,7,9,10,11,12,13,14,15\}.
\]
Coverage also follows by removing the first edge of a length-seven
path from \(q\) to any interior site. Run
`python3 -B check_fusion_rows.py` in this directory.

Every pair of vertices for larger \(r\) lies in an induced three-arm
instance. An absent edge or absence of a common neighbor persists
there. For the distinct-arrival requirement, take a three-arm
instance containing the designated endpoint. The two fixed cubic
sites retain the witnesses from the first three arms. Adding ears
preserves 2-connectivity. A simple cycle uses at most two arms,
since any arm used is traversed in full and all meet the same
two vertices. Thus the cycle set stays unchanged. Finally two
length-seven paths disjoint except at their common end would close
through \(sqt\) to a simple cycle of length sixteen, impossible.
The example isolates the need for more information than endpoint
saturation, even with a common exponent and distinct final edges.

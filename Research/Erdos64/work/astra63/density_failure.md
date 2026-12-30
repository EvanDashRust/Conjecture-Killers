# The edge count alone fails at eight vertices

30 December 2026 UTC. All graphs here are simple and finite. Dyadic
cycles have lengths 4, 8, 16, and so on. Write
\[
                       f(G)=2m-3(n-1).
\]
The proposed implication from connectedness and \(f>0\) to a dyadic
cycle fails. Call a site high when it has degree at least four.
Even a 2-connected graph with independent high vertices,
all of them outside triangles, can have unbounded positive \(f\),
average degree tending to \(22/7\), and circumference 14. Its vertices
of degree two matter. None of these examples refutes Erdős–Gyárfás.

## Exactly two examples of minimum order

Take a triangle \(abc\) and a fourth site \(z\) with the three
two-edge spokes \(zxa,zyb,zwc\). Add a single site \(t\) adjacent
to \(w\) and to one of \(z,c\). Call the examples \(F_z,F_c\)
respectively. Both have order eight, size eleven and \(f=1\).
Their only bivalents are \(x,y,t\). The high vertex has degree four
and lies on one triangle in the first example, two in the second.
These are the two eight-site examples already appearing in
the three-port tests of [critical tile doubling](critical_tile_doubling.md).

All cycles except the added triangle project to a cycle before the
addition, with an optional one-edge increase along the augmented edge.
The old cycles are \(abc\), or two spokes with a one- or two-edge
arc of the triangle. The possible new lengths are \(3,5,6,7\).

Here is a hand classification. Choose a positive-\(f\) dyadic-free
graph of least order, then least size. We may allow disconnected
graphs in this comparison since a disconnected example would have a
smaller qualifying component. It is 2-connected, by additivity at a
cut vertex, and has minimum degree at least two. Deleting one edge
gives \(f\le2\) for the original. Hence there is a bivalent, and
deleting that vertex shows \(f=1\). Thus \(n\) is even. Two adjacent
bivalents could be deleted together, losing three edges and retaining
\(f=1\). So all bivalents are independent.

Let \(q\) count bivalents and \(k=n-q\) the other sites. Here \(q\ge2\)
since the total degree deficit from three is two. Suppress the bivalents.
The resulting unit edges \(U\) and two-edge routes \(D\) are simple
individually, the latter by square exclusion. A pair in \(D\) has no
common neighbor in \(U\). In particular
\[
             |U|=(3n-2)/2-2q,\qquad |D|=q.
\]
These restrictions exclude orders two and four. At six, \(k\le4\)
and \(|U|=2k-4\). For \(k=4\), four square-free edges on four sites
give a triangle and a leaf, leaving just one eligible pair in \(D\)
where two are needed. For \(k=3\) the two unit edges preclude one of
the three required pairs. Smaller \(k\) cannot accommodate \(D\).

At eight we have \(4\le k\le6\) and \(|U|=2k-5\).

* For \(k=4\) the star or triangle leaves fewer than four pairs for
  \(D\). A four-site path permits just its three edges and the pair of
  its ends. Taking those four pairs gives a physical octagon.
* For \(k=5\), \(U\) is connected since four sites carry at most
  four square-free edges. A pentagon would have three doubled routes
  along its edges, giving an octagon. In a triangle with two leaves
  on the same vertex there are only two eligible pairs. With the leaves
  on different vertices the third corner has no eligible pair and
  stays bivalent in the supposed core. Thus the triangle has a two-edge
  tail \(cwz\). The only eligible pairs are \(cw,wz,za,zb\). The last
  two are compulsory for the degrees of \(a,b\), giving exactly
  \(F_c,F_z\).
* For \(k=6\) the core is cubic. No square-free subcubic graph on
  five sites has six edges. Indeed two vertices of degree three must
  be adjacent and have exactly one common neighbor. The two remaining
  sites each contact a different one of them. Any sixth edge creates
  a square. Hence \(U\) with seven edges has no leaf or isolate and
  is connected. It has two vertices of degree three. Either two
  triangles are joined by one edge, or it is a theta with three
  lengths adding to seven. In the former case \(D\) must match the
  other two sites of one triangle across to the other two, giving an
  octagon through both triangle centers. In the latter case simplicity
  and square exclusion force lengths \(1,2,4\). The internal site on
  the two-edge arm can only be paired with the middle of the four-edge
  arm. The two remaining sites have a common neighbor, impossible.

This proves minimum order and the classification there. A graph at
that order with more than eleven edges would, after deletions, contain
one of the two examples. No edge can be added to either, since every
nonedge has a three- or seven-edge path between its ends. The last
finite check is included below.

## A two-hub family with no high vertex on a triangle

Use hubs \(X,Y\). In each of \(k\ge4\) private copies put the path
\(XqpY\), a triangle \(abc\), the edge \(pa\), and the paths \(Yrb,Ysc\).
Only the hubs are shared. Both hubs avoid triangles and are nonadjacent.
All other sites have degree two or three. The graph is 2-connected
since each branch lies on a union of \(X,Y\) paths covering all its
sites and another branch always supplies an independent return.

Within a branch take the ordinary triangle, a cycle through \(Y\)
using two of the three triangle approaches of lengths two (including
\(Ypa\)), or no cycle. Hence the internal lengths are \(3,5,6\).
The \(X,Y\) paths have lengths exactly \(3,6,7\). Any other cycle
uses two branches and has length in \(6,9,10,12,13,14\).
In particular the circumference is exactly 14. Here
\[
               n=7k+2,\qquad m=11k,\qquad f=k-3.
\]

At \(k=4\) every proper nonempty induced subgraph has \(f\le0\).
To check this, prescribe the subset \(T\) of hubs retained. In each
branch keep \(j\) of its seven internal sites. The maximum contribution
\(2e-3j\), including edges into the prescribed hubs, is as follows.

| \(T\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| empty | 0 | −3 | −4 | −3 | −4 | −5 | −6 | −7 |
| \(X\) | 0 | −1 | −2 | −3 | −4 | −3 | −4 | −5 |
| \(Y\) | 0 | −1 | −2 | −3 | −2 | −1 | 0 | −1 |
| both | 0 | −1 | 0 | −1 | −2 | −1 | 0 | 1 |

This table takes only \(4\cdot 2^7\) subset tests. Add \(3-3|T|\)
once for the hubs. The only positive nonempty case uses both hubs and
all four complete branches. Consequently even the proposed proper-set
inequalities survive. On suppressing the bivalents, each proper nonempty
set \(S\) of core sites has \(2e_1(S)+e_2(S)\le3(|S|-1)\) by restoring
exactly the bivalents represented within \(S\). The whole set exceeds
the bound by one. The example has arbitrarily many independent
triangle-free high incidences as \(k\) grows, although strict minimality
is asserted only at \(k=4\).

Another control uses hubs \(A,B,C\). For each cyclic pair \(i,j\)
insert a private triangle with two separate two-edge leads to \(i\)
from distinct corners and one edge to \(j\) from the third. Keep
two direct hub edges. The result has order 18, size 26 and high
vertices outside triangles. The three long choices each have prices
\([4,5]\). A cycle visiting all three hubs uses one, two or three
long choices, giving respectively \([6,7],[9,11],[12,15]\). The
remaining cycles have lengths \(3,5,6\). The highs are adjacent here.
Adding the third direct hub edge adds only a possible triangle length
to this list and gives average degree exactly three.

## Actual comparisons in a minimum host

Now and only now take a dyadic-free host minimizing first order and
then size in the minimum-degree-three class, or separately in the
minimum-degree-two class allowing at most one bivalent. High sites
are independent by edge deletion. Thus each bivalent of the two-hub
family has at most one exterior incidence in the host, being adjacent
to a high hub. At most one lacks that incidence. The family has no
intrinsic guarantee that these new routes can be supplied.

In fact no proper exterior path of length at most five joins two
distinct bivalents of the family. Between \(q_i\) and \(r_j\) or
\(s_j\) in different branches the only possible exterior length
through 27 is twelve. These local checks use the actual internal
paths on four branches, available for every \(k\ge4\). In the last
case their prices include \(3\) and \([5,19]\). A prohibited completion
uses one such simple path and just its own exterior return. In
particular the external neighbors of the bivalents are distinct.

One also gets a direct order loss. Every such minimum containing the
two-hub graph has at least \(17k+2\) vertices in the minimum-degree-three
class and at least \(17k-2\) in the one-bivalent class. Here is the
contact check. The sites \(p_i\) have all their incidences used since
they are cubic next to a high hub. At every port \(q_i,r_i,s_i\)
the internal paths to each other core site except the \(p_j\) forbid
any chord, any two-edge exterior route to a nonneighbor, and any
three-edge exterior route. For chords and two-edge routes the test
is only needed at nonneighbors. The finite check uses the first
branch for the port and either that branch or the second one for
the target, plus the two hubs.

Take any port \(P\), then its exterior neighbor \(u\) if present.
The only other core contacts of \(u\) can be neighbors of \(P\).
It cannot see both since that closes a square. Thus unless \(P\)
or \(u\) is the original defect there is an exterior continuation
\(Puv\). At \(v\), unless it is the defect, two more neighbors
other than \(u\) lie outside the core by the three-edge test. This
gives four distinct new sites for each \(r_i,s_i\). Retain just
\(u,v\) for each \(q_i\). The sets are pairwise disjoint since an
intersection gives an exterior connector of length at most five
or, between ports of type \(r,s\), at most six. Six is also excluded
for those pairs. At most one port can lose its payment to a defect
since the first two layers are disjoint. The resulting lower bound
is \(7k+2+10k\) with at most four sites to deduct.

Here are four smaller physical comparisons for the eight-site
examples. Use a row only when the displayed ports are the only
potential exterior contacts, with the listed numbers of exterior
incidences. Upper-case letters are fresh private sites. Lower-case
letters are the same original contacts. Edges are written by their
two ends. Interchanging \(a,x\) with \(b,y\) is allowed.

| Piece | Exterior incidences | Replacement edges |
|---|---|---|
| \(F_z\) | at most one each at \(x,y,t\) | AB BC AC Ax By Ct Fx Fy Ft |
| \(F_z\) | at most one each at \(x,y,t\), one at \(a\) | AG At Ax FG Fa Fy Gt Gy ax |
| \(F_c\) | at most one each at \(x,y,t\), one at \(c\) | AF AH Ay FH Fx Gc Gx Gy Ht ct |
| \(F_c\) | at least two each at \(x,y\), at most one at \(t\), at least one at \(c\) | EF Ex Ey Fc Ft ct |

Each row is impossible in the corresponding minimum. The internal
replacement has respectively seven, seven, eight and six sites,
with just ten edges in the third row. The new degrees meet the
required lower bounds at the sites with exterior incidences and at
all fresh sites. If a bivalent was present at a port, that port
still has two internal edges. The replacement introduces no parallel
edge and is internally dyadic-free.

For the crossing test enumerate every system of one or two
vertex-disjoint positive-length paths in the replacement with
distinct ends among the displayed ports. Every such system has an
old system on the same ends with equal **total** length, with the
same pairing or with both other pairings available. In the latter
case the actual exterior pairs the four ends in one way, so at
least one old pairing makes a single cycle. In the last row the
test also requires that any of \(c,x,y\) used in the old system
was used in the new one. This protects even exterior paths going
through those sites on two exterior incidences. Any other unclaimed
port has at most one exterior incidence, so cannot be visited by
the exterior alone. These checks cover all crossing cycles, hence
a forced dyadic in the earlier comparison would lift. The comparisons
leave open several other incidence patterns.

## Verification and scope

* [Small checks](check_density_failure.py) and [receipt](check_density_failure.txt)
  cover the suppressed possibilities, cycle counts, subset tests and
  sample higher orders. Run the script without arguments for the
  intrinsic checks.
* [Path-system checks](check_density_lifts.py) and [receipt](check_density_lifts.txt)
  check all 124 replacement systems and the five port-pair types of
  the two-hub graph. These are finite Python tests, with no formal
  verification claim.
* Optional independent enumeration used nauty geng 2.9.3 linked
  with [the added cycle filter](dense_enumerate.c) and compiler flags
  `-DWORDSIZE=32 -DPREPRUNE=denseprune`. For orders \(n=4,\ldots,17\)
  run the resulting program with arguments `-Cvfd2 n m:0 setN.g6`
  using the actual n for N and \(m=\lfloor3(n-1)/2\rfloor+1\).
  Pass the containing directory to the small-check script for the
  optional replay. The square-free flag handles length four. Each
  vertex augmentation is rejected if its new vertex completes an
  eight- or sixteen-cycle. The enumeration found that every
  2-connected positive-\(f\) dyadic-free example through order
  fifteen contains \(F_z\) or \(F_c\). At sixteen there were 304
  examples with neither and every proper induced subset sparse,
  including 112 with independent high vertices. The adjusted
  count in the receipt replaces the degree at triangle vertices
  by its minimum with three. Although this test survives through
  seventeen, both controls above show why it fails in general.

This disproves the density shortcut, including its independent-high
and triangle-discount variants. All constructions need several
bivalents. Passing from a density witness to a minimum host still
requires actual exterior incidences and compatible paths.

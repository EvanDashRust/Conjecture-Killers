# Edge density in a least counterexample

Suppose there is a finite simple graph with minimum degree three and no
power-of-two cycle. Choose such a graph G minimizing its number n of
vertices and then its number e of edges. Then

    2n − e ≥ n/10.

This argument concerns a hypothetical smallest counterexample. It does not settle
whether such a graph exists.

## Two auxiliary graphs

Let H consist of the h vertices of degree at least four. H is independent:
otherwise deleting an edge of G[H] would contradict edge minimality. Every
remaining vertex has degree three. No cubic vertex can have three high
neighbors, since deleting it would preserve minimum degree three. Write
L_i for the cubic vertices with i high neighbors, and l_i for their number.
Counting all high degrees by their cubic neighbors gives

    q = 2n − e = 2h + l_0/2 − l_2/2.

Contract the two-edge path through each L_2 vertex to an edge between its
two high neighbors. The resulting graph E on H is simple, since parallel edges
would lift to a 4-cycle. It is 2-degenerate, since any dyadic cycle lifts to
a dyadic cycle, and any subgraph of minimum degree at least three would be
a smaller counterexample. In particular l_2 ≤ 2h, and q ≥ h + l_0/2.

Let D be induced on L_1 and L_2. It has maximum degree two. In each component
of order s, take floor(s/3) disjoint 3-vertex paths. Each path gives a
four-edge route between high neighbors of its endpoints. A common high
endpoint would give a 4-cycle; two routes with the same pair of high endpoints
would give an 8-cycle. Their auxiliary graph F is thus simple and 2-degenerate
by the same smaller-order argument. Write p for its number of edges (p ≤ 2h)
and p_c for those from cycle components. A cycle component has only L_1 vertices.

For path components, s ≤ 3 floor(s/3) + 2, including isolated vertices. Their
two units of deficiency from internal degree two are paid by edges to L_0 and
the contribution of L_2 vertices; there are at most 3l_0+l_2 units altogether.
For cycle components, s ≤ (7/2)floor(s/3) except at s = 5 and 11, which
have excesses 3/2 and 1/2; the lengths 4 and 8 are forbidden. This follows
from writing s=3t+r: the excess is r−t/2. Let c_j count the order-j cycle
components. Consequently

    n ≤ h + 4l_0 + l_2 + 3p + p_c/2 + 3c_5/2 + c_11/2.   (1)

## Witnesses for cycle components

A cycle component C of D consists of cubic vertices with a unique high
neighbor each and no cubic neighbors outside C. Deleting the whole component
would therefore preserve minimum degree three unless a high vertex w loses
at least deg(w)−2 neighbors. Choose one such witness for each C_5 and C_11.
Any one witness assigned two components must have degree exactly four with
exactly two attachments on each of those components. No witness gets three.

For C_5, the witness has exactly two adjacent attachments, since attachments
at distance two give C_4. Take the three consecutive vertices outside those
attachments. For C_11, attachment positions have no differences ±2 or ±5
modulo 11 (arcs of length 2 and 6). Every such position set is contained,
up to rotation or reflection, in {0,1,4,8}. Here is a short exhaustive
check for the last finite assertion, including sets of arbitrary cardinality.

    from itertools import combinations
    orbit = [{(e*x+t)%11 for x in (0,1,4,8)}
             for e in (-1,1) for t in range(11)]
    for m in range(1 << 11):
        S = {j for j in range(11) if (m >> j) & 1}
        if all(j-i not in (2,5,6,9) for i,j in combinations(sorted(S),2)):
            assert any(S <= T for T in orbit)

The disjoint triples starting at 0, 3, 7 have only one endpoint in {0,1,4,8}.
Make these choices in F, so each assigned 5-cycle uses zero witness
attachment edges and each assigned 11-cycle uses at most one. When selecting
the terminal high neighbor at any L_2 endpoint of a path in F, choose one
outside the set of witnesses of 5-cycles if possible. These choices are
independent, and a common high endpoint is always excluded by C_4.

## Two counts on witnesses

First take W to be the set of witnesses of 5-cycles, of size m ≤ c_5.
Count F edges with weight 1 and E edges with weight 1/2. Edges entirely
in H excluding W have total weight at most 3(h−m) by 2-degeneracy.
An F edge incident with W can be charged to one endpoint incidence. Its
L_1 incidences and those of E are disjoint. For a given L_2 vertex with only
one high neighbor in W, the E charge is at most 1/2 and F uses the other
high neighbor if this low vertex is a path endpoint. If both high neighbors
are in W, the E charge is at most 1 and F charges at most 1, within the
two available actual high-to-low incidences. All vertices of W have degree
four. The two witness attachments from each assigned 5-cycle are unused.
It follows that

    p + l_2/2 ≤ 3(h−m) + 4m−2c_5 ≤ 3h−c_5.                 (2)

Next let W be all witnesses of 5- and 11-cycles. Count only the cycle-derived
F edges and all of E, each with unit weight. They use disjoint actual
incidences because the former use only L_1 and the latter only L_2.
Away from W they use at most 4(h−|W|) edges. A witness of a single assigned
C_5 has at most 2 charged incidences, since all its attachments there are
unused and deg(w)−|N(w)∩C| ≤ 2. For a single assigned C_11 the bound is 3.
If it witnesses two cycles, it has degree four entirely devoted to those
cycles, hence permits at most one charged incidence for each assigned C_11.
In every case, relative to a budget of four at that witness, the saving is
at least two per assigned C_5 and one per assigned C_11. Thus

    p_c + l_2 ≤ 4h − 2c_5 − c_11.                           (3)

Insert half of (3) and then half of (2) in (1):

    n ≤ 3h + 4l_0 + l_2/2 + 3p + c_5/2
      ≤ 9h/2 + 4l_0 + l_2/4 + 5p/2
      ≤ 10h + 4l_0
      ≤ 10q.

All statements cover h=0 directly. The cycle-avoidance hypotheses used in
the elementary charging are only C_4 and C_8; the degeneracy of the
auxiliary graphs uses avoidance at all dyadic scales and order minimality.

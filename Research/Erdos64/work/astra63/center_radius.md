# A self-contained finite proof through radius four

31 December 2026 UTC. This is the shortest dependency route to the finite radius result. It uses the descent team's extension by paths flowing to different destinations and the trace verifier, here extended to four starting eccentricities. A minimum-order argument **inside this finite-radius problem** removes the need to assume any smaller-radius theorem, even for a one-attachment piece. It does not assume minimality in the unrestricted problem.

## 1. Claim

Let G be a finite simple graph on at least two vertices, with a vertex o from which all vertices have distance at most four. Suppose every vertex other than o has degree at least three. Then G has a simple cycle of length **4, 8 or 16**. The degree of o is unrestricted.

Assume a failure of least order. Let e be the greatest distance from o, so \(1\le e\le4\). In \(F=G-o\) mark the neighbors of o. Marks have degree at least two in F, unmarked vertices at least three. The graph F has no cycle of length 4, 8 or 16, and no simple path of length 2, 6 or 14 between **different** marks, since either end could be joined to o by its real edge. Set
\[
             h(v)=3-\operatorname{dist}_F(v,\text{marks})
                  =4-\operatorname{dist}_G(v,o).
\]
All levels are in \([4-e,3]\). Adjacent levels differ by at most one, and any vertex below level three has a neighbor one higher. Take one shortest path from a level \(4-e\) vertex to a mark. This is the seed on e vertices, with consecutive increasing levels.

## 2. Why a deficient site has one of the listed extensions

At any point keep a connected subgraph K of F with levels, not necessarily induced. If a site x of level a in K lacks an incidence toward its required degree, take an unused incident edge in F. If its other end lies in K, that missing edge is an allowed extension. Otherwise let U be the component outside K at the other end.

Choose, consistently for every unmarked site in U, one edge to a neighbor one level higher. Stop on reaching a mark in U or any K site. Each site of U thereby has a single destination. Give each site of K itself as destination also. Consider edges with at least one end in U.

Some such edge goes from destination x to a different destination y. Indeed if no such edge exists, all sites of U have destination x by the initial edge and connectivity. No other site of K can be adjacent to U, and U has no mark. Each vertex of U has degree at least three in \(F[U\cup\{x\}]\), and its chosen route reaches x in at most \(a-(4-e)\le3\) steps. This is a strictly smaller failure of §1 with center x, since o is omitted. This contradiction is the only use of the chosen minimum.

Take an edge whose ends have the two different destinations, allowing one of its own ends in K. Traverse the first chosen route backwards from x, then this edge, then the other chosen route forward to y. The routes have no vertex in common since their destinations differ. We have obtained a simple path with fresh interior, ending at a different old site or at a fresh mark.

Write b for the target level (three for a new mark). The levels along the path descend and then ascend by unit steps, allowing two consecutive sites at the lowest level. Indeed the edge joining the two routes changes level by zero or one in either direction. For a path of length l the whole list is
\[
       \max(1,|a-b|)\le l\le a+b-2(4-e)+1,\qquad
                h_j=\max(a-j,b-l+j)\quad(0\le j\le l).
\]
Equivalently choose a bottom level from \(4-e\) through \(\min(a,b)\), appearing once or twice, and discard the zero-edge option. A direct old edge already present cannot be added again. No other condition on unused incidences is imposed.

## 3. Finite certificate and independent replay

The [C proof generator](check_radius_four.c) chooses a deficient x at each node and gives a binary proof stream. The [Python verifier](check_radius_four.py) independently checks the deficiency, generates every possible target and level sequence by bottom level and multiplicity, and requires one of the following for **every** option.

1. For an old target, an old simple x,y path whose length together with the proposed extension is 4, 8 or 16.
2. Two vertex-disjoint old paths from x and y to marks, their lengths together with the extension totaling 2, 6 or 14. For a fresh y use just the path from x to an old mark. A path already at a mark can be trivial.
3. A verified child on the graph obtained by adding this very path with fresh internal vertices, also creating its last site if it is a fresh mark.

The first two entries exhibit forbidden simple paths or cycles. Distinct ends, edge membership, exact lengths and disjointness are checked on the actual old subgraph. The third preserves the required embedding if the option exists in the supposed graph. Every node has to exhibit a degree shortage. No leaf can be certified by a space limit, a time cutoff or absence of a deficient vertex. By §2 an embedding would have a further embeddable child at every stage. The four finite proof trees exclude this.

| e | Nodes | Max sites | Greatest depth | Cycle exclusions | Marked path exclusions |
|---|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 1 | 0 | 1 |
| 2 | 18 | 14 | 6 | 83 | 106 |
| 3 | 631 | 21 | 10 | 11,823 | 7,328 |
| 4 | 25,036 | 54 | 17 | 1,029,216 | 497,143 |

Reproduce [the four runs](check_center_radius.txt) with assertions enabled.

~~~sh
cc -std=c11 -O3 check_radius_four.c -o check_radius_four
for e in 1 2 3 4
do
  python -B check_radius_four.py ./check_radius_four "$e" || exit 1
done
~~~

The generator's statistics go to standard error during verification. The certificate is regenerated from source, so the large binary streams need not be stored. The files also keep the default eccentricity-four invocation. The conclusion is computer-assisted, with a written reduction and independent checks of all search branches. There is no proof-assistant verification.

## 4. A local form without further search

Take a finite marked graph F with the same cycle and marked-path exclusions of §1. Suppose within distance 103 of some site v every mark has degree at least two and every unmarked site has degree at least three and is at distance at most three from some mark. This too is impossible.

At the current site, starting at v, take \(e=1+\operatorname{dist}_F(v,\text{marks})\), using the current site in place of v after a move. Let \(B_e\) be the max sites in the table and put \(R_e=B_e+2(e-1)\). If there is a site of strictly greater distance from the marks within \(R_e\), move to such a site. The values of e strictly increase. These inspections stay within the asserted ball since
\[
                        \sum_e R_e=2+16+25+60=103 .
\]

At the stopping site use the seed of size e and the true levels as in §1 within the inspected ball. The site has a shortest route of length \(e-1\) to a mark and no site in the ball is farther from the marks. Each reached K lies within \(B_e-1\) steps of the seed's first site by connectivity. For §2, choose the rising parent of each site off K that needs one in this ball. Every site flowing to x is within \(e-1\) steps of x. Every adjacent site on a crossing edge is at most one step farther, with room for another \(e-1\) steps to a destination, since
\[
                       B_e-1+(e-1)+1+(e-1)=R_e.
\]
Thus the crossing test is local, including the case in which the unused edge from x is itself the crossing. If there is no crossing, the set flowing to x is closed off except at x. Its sites are unmarked and full and have radius at most three from x. The **already proved finite claim** applied to this set with x excludes that possibility, with no circular use of the local assertion. The same four verified searches now prove the local result.

## 5. One marked seed and a 24-step local test

A second certificate starts with **just one mark**, allowing all four levels from the outset. This also proves the finite claim on its own, using exactly the smaller-failure argument of §2. Run

~~~sh
python -B check_radius_four.py ./check_radius_four mark
~~~

The [single-seed replay](check_center_mark.txt) verifies 148,598 nodes, including 7,309,143 cycle refusals and 5,202,449 marked path refusals. For this test the verifier also measures the distance in the current support K from the seed to each selected deficient site x. The maximum is **14**.

Consequently the radius 103 in §4 can be replaced by 24. Start at any mark at distance at most three from v. Every selected x is within 14 steps of that mark in the ambient graph via K. All comparisons in §2 are within seven steps of x as in §4, hence within \(3+14+7=24\) of v. Previously added sites also lie within this ball by induction. All existing levels and new levels therefore remain legitimate, and a part with no further destination is excluded by the finite claim. This proves the smaller local test independently of the deepest-level selection in §4.

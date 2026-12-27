# All roots at once on a subdivided Petersen graph

These are physical controls with extra bivalents. They do not assume any comparison is minimal. A dyadic D is a power of two at least four. All lengths count edges of finite simple graphs. Exponents may vary across witnesses.

## Simultaneous conditions

The cubic branch of the minimum in finite_rotations.md forces the following tests.

1. Every nonedge xy has simple paths of length D−1 with at least two first edges and at least two last edges.
2. Every distinct pair x,y has a simple path of length D avoiding any common neighbor. When they have no common neighbor there must be at least two first and two last edges, even for adjacent x,y.
3. Each turn x,z,y with nonadjacent ends is on cycles of length D+1 and D'+2.

For test 2 identify x,y, suppressing a loop or duplicate. There is at most one common neighbor by square exclusion. A duplicated edge is unusable by a forced dyadic since it could lift at the same length onto either side. The common neighbor becomes bivalent, so the opened path avoids it altogether. Without a common neighbor the merger has degree six or four, according to adjacency. Delete any one prescribed surviving incidence of the merger, leaving the opposite end bivalent. This forces a path of length D avoiding that incidence. These are strictly smaller comparisons. In test 3 delete z and either join or identify x,y. They have no other common neighbor. The third neighbor of z is the only bivalent. Opening the dyadic gives the claim. Test 1 uses the bivalent tie-break at equal order and edge count.

## A physical graph with all-root coverage

Take a pentagon on the vertices u_i, i modulo five. Add spokes u_i v_i and paths v_i w_i v_(i+2) with all five w_i distinct. This is a Petersen graph with one of the disjoint pentagons subdivided on every edge. Use labels u_i=i, v_i=5+i and w_i=10+i. Call this graph P. It is 2-connected and cubic except for the **five independent bivalents** w_i. A common new apex at them makes a 3-connected graph but creates octagons.

The following facts are finite computations with no cutoff on the graph.

* The cycle lengths with counts are 5 (1), 6 (5), 7 (10), 9 (5), 10 (11), 11 (5), 12 (15), 13 (5). All 35 turns pass test 3.
* All 85 nonedges pass test 1. Exactly 20, 20, 20, 25 pairs have 3, 4, 5, 6 paths of the required lengths, respectively. For **all 35 nonedges between cubic sites** one can even choose two length-seven paths with distinct first and last edges. The same holds for all ten pairs of bivalents and twenty of the forty mixed pairs.
* All 105 pairs pass test 2 with the unavoidable relaxation at an adjacent bivalent end, where there is only one incidence other than the edge to the other end.
* Even among cubic sites the alternatives can lack compatibility. For 5 and 7 the entire odd witness list is
  ~~~
  5 0 1 6 14 9 12 7
  5 13 8 3 4 9 12 7
  5 13 8 11 6 1 2 7
  ~~~
  Every two meet internally. The prescriptions of avoiding 5,13 at one end and 12,7 at the other are separately possible but not simultaneously.

## What the missing incidences cost

Any completion within the given fifteen sites adding a new edge creates a dyadic by test 1. Joining any pair of ports through a common neighbor produces an octagon since each pair has price six. More generally, write S for a pair of w-indices differing by ±2 and T for a pair differing by ±1. An exterior return includes the two joining edges and otherwise avoids P. In an arbitrary dyadic-free completion, a single return of length z must avoid all D−c with c in the appropriate row.

| Pair | Internal prices c | Necessary lower bound on z |
|---|---|---|
| S | 2 and 5 through 13 | 12 |
| T | 4 through 14 | 13 |

For **two disjoint** exterior returns on four distinct ports, use their total z. Both alternative internal pairings that form one cycle are allowed. The union of their possible totals is as follows.

| Exterior pairs | Internal totals c |
|---|---|
| SS | 6 through 12 |
| ST | 4 and 7 through 13 |
| TT | 4 and 6 through 13 |

These tables are exact. In a cubic completion there are only five exterior edges and any cycle crossing the boundary uses two or four. Consequently, along with dyadic-freeness inside and outside, these matching exclusions suffice for dyadic-freeness. The *individual* return prices do not substitute for the simultaneous returns.

There can be no simple cycle made from disjoint P pieces and otherwise disjoint joining paths of lengths one through three between their ports, even if just one piece is visited. Use within each piece the common price interval [5,13]. Each such contribution with its next join of length j ranges from 5+j through 13+j, with upper end at least twice the lower. Thus the total interval hits a dyadic and the choices are independent. In particular there is no cubic completion consisting solely of disjoint copies with all missing incidences paired by edges.

In a cubic minimum every restored incidence is constrained further. A witness for either new turn through that incidence must give one of the two rows of return systems at that port. More precisely, with c the internal total it uses and h=1 or 2, the corresponding total exterior price is D+h−c. Necessarily c−h is missing from that matching's table, or the very same exterior closes at D. For h=1 the only single-return possibilities are c=2,5 on S and c=4 on T. A double return must have c=6 on SS, c=4,7 on ST or c=4,6 on TT. The turn can restrict these further.

## Verification

Run python -B check_petersen_incidence.py from this directory and compare check_petersen_incidence.txt. The code checks every simple path by depth-first search and independently counts multiplicities by subset, endpoints and incidences. It counts cycles directly and checks those counts by opening at each edge. The two-return numbers use actual disjoint paths in P.

The example has five bivalents. The separate construction in petersen_ball.md restores all five and allows the tested cubic region to have arbitrary prescribed radius, while leaving independent bivalents farther out.

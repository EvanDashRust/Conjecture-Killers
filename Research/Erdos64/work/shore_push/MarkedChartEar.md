# A physical route through the second mate outside a three-lane chart

In a triangle-free marked-edge chart let the branch vertices be s,t,v,y, with root mate st. Four sites are branches of a K4 subdivision. The stem sv has length L, ty has length R. Write A,B,C for the physical edge lengths on the paths s–y, y–v and v–t, respectively. These paths have disjoint interiors, and A,C include the singleton parents. Suppose the chart avoids the other mate f. All its edges apart from st belong to the bipartite crossing graph. Let D be the crossing distance from s to t. In particular B≥D−L−R. The suppressed physical shore has only two inserted exposed sites, so L+R≤4.

If a path E containing f has one end on the interior of A and the other on the interior of C and is otherwise disjoint from the chart, there are four actual two-mate cycles whose lengths have range at least B. Write a,A' for the distances from the first contact to s,y, and c,C' for the distances from the second to t,v. In addition to the common cost |E|+1 of the ear and root edge, their lengths are

    a+c,      a+R+B+C',      A'+R+L+C',      A'+B+L+c.

All four are simple by the distinct chart branches. The sum of the second and fourth minus the sum of the first and third is exactly 2B. Their range is therefore at least B≥D−4. No independent path compatibility is presumed here.

If E has both ends on the same lane, replace that lane segment by E. The resulting chart has one direct s–t route using f and two avoiding it. Completing the direct route and the full chart traversal with st gives two genuine two-mate cycles; their length difference is the sum of the two f-free direct lengths minus twice each double-parent stem length. In particular the longer-minus-shorter difference is at least 2D−8 whenever this bound is positive.

If E joins A to B, take its B-contact at distance b from y and B' from v. The three simple routes through st between the contacts have lengths, after dropping the common root and ear cost,

    a+R+b,       a+C+B',       A'+R+L+B'.

They can all coincide when 2b=B+C−R and 2a=A+R+L−C. For instance L=R=1, A=7, B=8, C=5, a=2, b=6 realizes equality nine in all three formulas. This weighted chart has internal degree-two sites and only tests this local implication. It gives a precise obstruction to inferring a range from an arbitrary single adjacent-lane ear. Disjoint outer lanes and adjacent lanes are different cases.

In the 2-connected physical shore an ear of the chart through f always exists if f is outside it. With f disjoint from the chart, subdivide f and use a two-fan from that vertex to distinct chart sites. When one endpoint already lies on the chart, leave by f and take a first return at a different chart vertex by 2-connectivity after deleting the first contact. With both endpoints on the chart, f itself is the ear. At saturated branch sites there is no spare incidence. The existence of an ear does not select which pair of lanes it meets.

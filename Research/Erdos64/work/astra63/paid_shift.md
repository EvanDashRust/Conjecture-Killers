# A real-defect comparison using the ten-site piece

Use the graph with triangle X,Y,Z, three arms U,B,A,X and U,C,Y and U,D,Z, and the path C,P,Q,D from joined_triangles.md. This note treats the genuine one-bivalent minimum of order N, not merely the cubic case. Assume all ten sites cubic except possibly A. The only possible exterior incidences are at A,B,P,Q. The three other ports B,P,Q have their exterior edges. The internal graph is induced by the old price table. The three exterior ends of B,P,Q are distinct as every one of these pairs affords internal price six. The same holds including A when attached. No bound on degrees farther out is needed.

Use the donor on 0 through 7 with edges

                  04 05 12 16 27 36 37 45 47 56.

Attach the three exterior edges from B,P,Q at 0,1,2 respectively, leaving just site 3 bivalent in the donor. Its cycle lengths are 3,5,6,7. The prices for 0 to 1 and 0 to 2 are [3,7], and for 1 to 2 they are 1,4,5,6. These are contained in the old BP,BQ and PQ menus, respectively. Every exterior-to-exterior simple path using this donor enters and exits only once. The same is true for every crossing cycle. It follows that the inserted graph is dyadic-free and paths with ends outside lift exactly, with no use of the omitted A attachment. This last conclusion only asserts avoidance of the attachment edge. A lifted passage may use A inside.

* **A cannot be the defect.** In that case the insertion immediately gives a smaller one-defect graph.
* Suppose the defect q is outside, and let I be the exterior neighbor of A. If I is cubic and nonadjacent to q, there is a q to I path of length D−1 avoiding AI. Indeed after dropping AI and inserting the donor the bivalents are q,I and site 3. Add qI. A dyadic is forced by the strict order decrease, and opens at the added edge. Lift the resulting path.
* If I has degree at least four, every exterior x distinct from q and nonadjacent to q has a q to x path of length D−1 avoiding AI. Here only q and donor site 3 were bivalent after insertion, so use the same comparison with qx.
* If I=q, its other neighbor s is outside this piece, since A has price six to each other port. Remove q as well as the old piece and insert the donor. The only bivalents are s and site 3 since s was cubic. Every exterior x distinct from q,s and nonadjacent to s then has an s to x path of length D−1 in the original graph without q, by adding sx and lifting. This case does not concern coverage from q itself.

In the cubic-neighbor case with I adjacent to q, adding qI would duplicate an edge. No conclusion is claimed there. The arithmetic of the donor is checked by python -B check_paid_shift.py, importing check_joined_triangles.py.

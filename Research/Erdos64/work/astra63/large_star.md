# A four-port obstruction to suppressing more than one turn

A limitation of the proposed large-center repair in [FourteenPoints, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/incidence/FourteenPoints.md) holds even for one exceptional center, at every sufficiently large dyadic target. The same example illustrates why the [conditional owner rule](charged_owners.md#projection-rule-with-a-conditional-internal-vertex) requires a genuine test of the exterior incidences.

Fix a power of two \(D\ge8\). Put \(m=2(D-2)\) terminals on a ring, numbered \(0,\ldots,m-1\). Join consecutive terminals cyclically by private paths of length four. Add a single center and join it to ports \(0,2,4,D\) by four private paths of length two. All interior sites are distinct and outside the named vertices. In particular **any one** of the six port pairs is available as a four-edge label.

The physical graph has no dyadic simple cycle. A cycle missing the center is the rim, of length \(4m\) strictly between \(4D\) and \(8D\). A cycle through the center uses two arms and an arc of the rim, so its length is \(4(j+1)\) with \(j\) positive and even. The odd factor is at least three.

Now represent each rim path by an edge and **any perfect matching** of the four ports by two additional edges. Every such graph contains a simple cycle of length \(D\). The two disjoint arcs from 0 to 2 and 4 to \(D\) have total length \(D-2\). The complementary two arcs also have total length \(D-2\). Their endpoint matchings differ. Choose an arc pair whose matching differs from the proposed added matching. The arcs and two new edges together give the required cycle. Its proposed physical lift visits the center twice. No choice of the matching corrects this.

[Enumeration](check_large_star.py) and [receipt](check_large_star.txt) check all thirteen physical cycles, all six one-pair additions and all three matchings for each of \(D=8,16,32,64\). Run `python -B check_large_star.py` with assertions enabled. The argument above covers arbitrary \(D\).

The physical control has bivalents. It refutes a local simultaneous-lifting rule. It does not refute the density target, the existence of a better terminal test, or the conjecture.

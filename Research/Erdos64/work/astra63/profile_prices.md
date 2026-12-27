# A simultaneous price test for the rank obstruction

This is an arithmetic and degree-relaxed physical control for [the intact-piece theorem](intact_rank.md). It adapts the [separated-scale construction](universal_exterior.md) to sums with arbitrary named multiplicities. It does **not** construct ordinary pieces satisfying all their degrees or show that projections at the actual minimum can realize these menus.

## A finite dichotomy on all profiles at once

Fix a finite nonempty set of names I and a finite list of profiles to be preserved. Each prescribed profile consists of a nonempty **set** of names S and an integer \(t_S\ge1\). The test on arbitrary inputs is
\[
                        t+\sum_{i\in I} n_i L_i
\]
for \(t\ge0\) and nonnegative integer multiplicities \(n_i\), not all zero. The sum uses independent choices even when a name is repeated. Fix finite bounds on t and \(\sum n_i\), of any size.

There are finite positive integer menus \(L_i\) such that every prescribed profile misses all powers of two and **every other tested profile** hits a dyadic of length at least four. Include all the prescribed profiles when choosing the test bounds. Each menu can contain a power and a power minus one and two if these singleton tests are not prescribed. In the rank setting all the singleton tests through two are available: a logical circuit has either the extra true marker cost or at least three slots, and the total cost of joins in a cycle with k named pieces is at least \(k+2\) there. The latter inequality follows directly from \(\sum z_e\le1\) in the cubic obstruction.

In addition the maxima can be arbitrarily large, say of order \(B^2\) for a common power B, with cardinalities \(\Omega(B^2)\), minimum and largest gap from zero \(O(B)\), consecutive runs of length \(\Omega(B)\), and maximum minus twice minimum tending to infinity. Constants can depend on the fixed list and bounds. The menus are actual terminal path-length sets of finite simple 2-connected subcubic graphs with bivalent terminals and extra bivalents inside. Each graph is dyadic-free. These graphs can therefore be installed, with their degree limitation, in the original realization of the rank theorem: all its through cycles have prescribed profiles and are avoided.

## Point choices

List the nonprescribed tests. Enlarge the bounds to include all zero-offset singleton tests. Drop a test using just two copies of the same name and t zero: using the singleton power twice already answers it. Write h for the maximum of three, the size of I and the bound on the number of occurrences per test. Let \(m_0\) be a power of two greater than \(64h\). For a test of q occurrences and offset t, choose its own dyadic D and assign the occurrences prices
\[
            3D/m_0\quad(q-1\text{ times}),\qquad
                  D-3(q-1)D/m_0-t\quad(\text{last}).
\]
Offer the assigned price at that occurrence's name. Identical prices for one name need be recorded only once. The test sum hits D.

For later use let Z exceed the largest tested or prescribed t, the number of all tests and h. Choose the first D greater than \(100m_0 Z^2\), and subsequent powers at least \(64m_0\) times the preceding one. A nonempty proper subcollection of the principal prices of any one test, before the final adjustment by t, stays at distance at least \(D/m_0\) from every power. Without the last price the coefficient is a positive multiple of three. With it the subtotal exceeds \(3D/4\) and is at most \(D-3D/m_0\). The sum of the lower tests' principal prices is below \(D/(64m_0-1)\).

In a prescribed sum made just from these point choices, take the highest test present. Its chosen prices can be read from distinct occurrences there, because each prescribed name is used at most once. A proper subcollection cannot give a power by the preceding bounds, even including all final adjustments and the prescribed t. A full highest test plus any lower price puts the total strictly between D and \(2D\). With no lower price a hit would require exactly the highest test's offset and multiplicities, contrary to its being nonprescribed.

For two **different** point choices p,q at the same name, we will also need that
\[
                           p+q-4l
\]
misses the dyadics for \(0\le l\le Z\). In the preceding argument, if the highest test contributes just one price and it is the whole test, the lower price still outweighs both subtractions. With two distinct prices from one highest test, their selection is either proper or the whole test. In the latter case the offset must be positive by the dropped self-pair exception. This gives a value strictly between \(D/2\) and D. The separation bounds cover all proper selections as before.

## Dense choices and actual graphs

Take a power of two \(b>64h\). For a sufficiently large power B divisible by b, give every name also the same set
\[
                  \{jB+r:1\le j\le B,\quad B/b\le r\le2B/b\}.
\]
Choose \(B/b\) greater than ten times the sum of all point choices and of all prescribed offsets, and greater than \(100(1+\log_2 B)\). Any prescribed sum using at least one dense choice is greater than B and has nonzero residue modulo B: the sum of the dense remainders is positive, at most \(2hB/b\), and the other terms cost less than \(B/(10b)\). Hence no such sum is dyadic. The size, gap and interval claims follow since each of B successive blocks contains a run of width \(B/b\). These runs lie strictly above their own width, so they do not supply a proportional interval of positive excess.

For each name build two copies of the same rooted binary tree with one leaf per distinct price and with two branches at each nonleaf. One side at the root holds the point choices, the other holds the dense choices. Use a balanced tree on each side. Corresponding leaves at depth d are joined by a path of length \(p-2d\), for their price p, with all new interiors private. All these path lengths exceed two by the chosen scales. Depths on the point side are at most Z, and on the dense side at most \(2\log_2 B+2\). The roots are bivalent. Branching sites other than the roots are cubic, and the additional bivalent sites on the paths and their ends are the important degree limitation.

Each simple path from one root to the other uses one listed price, by the recursive parallel composition at the two roots and then at the corresponding descendants. Every cycle crosses the two children of the least common ancestor of two leaf labels, of prices p and q. In each child it uses just one passage, by the same recursion. At common depth l, each passage saves l edges at both ends, so the cycle length is \(p+q-4l\). This is the preceding point-price test for two point prices. For dense choices, any loss is at most \(8\log_2 B+8\); the nonzero residue check is unchanged. A mixed pair has common depth zero. The construction is simple and 2-connected: take two root-to-root paths choosing the opposite root branches as an initial cycle, then append each new leaf-pair path as an ear between its first previously used ancestors on opposite sides. All internal cycles are thus covered by the stated tests.

## Consequences and the bound on the test family

For the cubic caps with at most one identification in [the rank theorem](intact_rank.md), fix any finitely bounded family of proposed earlier trials. A trial with a dyadic among its ordinary edges already fails. Assume the cyclic end-block condition there and use the **nominal** degrees and fixed orders/sizes of the pieces in the test. An earlier trial cannot have all its crossing circuits prescribed, by that theorem. Include all actual profiles used on any such circuit in the bounds above. The menus simultaneously give a dyadic against every such trial. This consequence allows selecting the trial after seeing these menus. The order and size lower bound applies for any choice of piece orders and sizes, since it compares the same complete collection whenever every circuit is prescribed.

There is a uniform version for all trials using each name at most once and **any forest of ordinary edges**. With k named edges, b ordinary edges and v formal sites, \(v\ge b+1\) and \(3v-1\le2b+4k\) by the degree requirement. Thus \(b\le4k-2\). In this case take bounds \(|I|\) and \(4|I|\), independently of the final prices or the final orders of their degree-relaxed realizations. The same argument works with any fixed multiplicity cap, increasing both budgets. It does not handle unbounded extra prices in arbitrary ordinary helper graphs by this argument.

### Signed changes at the root

In particular all integer shifts of total join counts within their permitted ranges can be tested. If any changes are nonzero, there is a circuit with changed total. For an edge of the simple 3-connected cap, take two internally disjoint paths between its endpoints with the edge deleted, and compare the two cycles using the edge with the cycle made by those paths. The corresponding linear combination of cycle sums is twice that edge's change. Give the marker change zero. In the marker-deleted G, when one incident join count at s is strictly decreased, neither of the two incident counts at s can increase. The two neighbors of s lie on a common cycle in \(R-s\). The same comparison with the two arcs and the path through s detects the nonzero sum at s **in G itself**. Reflection applies at t. A changed circuit has an unprescribed new price: its names determine its sole prescribed price by the forest hypothesis. Taking the finite budgets large enough answers each such changed price while keeping every original circuit safe. Thus merely adding these required tests to the independent menu data does not overcome the obstruction.

## Limits

No actual degree-complete counterexample is asserted. In particular the terminal graphs realizing the choices have additional internal bivalents, so they cannot be substituted as valid full donors in a one-defect descent. The construction addresses the arithmetic of the tests. It neither imposes a uniform positive interval-excess bound above a fixed threshold nor supplies path or degree information after opening the insides of the donors.

## Verification

The [replay](check_intact_rank.py) checks a finite sublist with the complete bipartite cubic cap, four different names, a spanning bare tree including the marker, and one identification. It explicitly sums all 8,503,055 protected combinations of the point menus, verifies 100 requested tests and 80 signed changes, and checks the residue ranges for extending to the dense choices. Independent small two-tree graphs verify the root passage and internal cycle formulas by direct enumeration at ordinary sizes, without a dyadic-avoidance requirement on those small examples. Run `python -B check_intact_rank.py` and compare the [receipt](check_intact_rank.txt).

# Paying two pentagon corners through a longer run of triangles

30 December 2026 UTC. A finite mixed-factor comparison with no bound on the number of shared triangles or the number of seams between triangles. The key resource is that some pairs of end triangles cannot be adjacent.

## Statement

Use the full [triangle and pentagon assembly](pentagon_supplies.md), and suppose each P has at most two direct P–P seams. Select some T vertices of the quotient with the following properties.

* Each selected T has only one P contact.
* No two selected T sites are joined by a seam.

Call a P contact strong if it goes to a selected T and weak if it goes to any other T. There is no restriction at a P with exactly one direct seam. Require the following elsewhere.

1. At a P without a direct seam, at least two contacts are strong.
2. At a P with two direct seams, at least two contacts are strong, or there is one strong contact and the two weak contacts are adjacent on the pentagon.

Then no dyadic-free assembly of this type exists at order at most \(N_3\). A sufficient special case is that the direct seams are a matching and each isolated P has at least two contacts to triangles with just one P incidence, with no adjacency among those triangles serving isolated sites. In particular no condition is needed on how the other contacts are shared, including on triangles with three P incidences.

## Choosing passages

Suppose no physical dyadic occurs. Use the replacements in [the signed comparison](pentagon_supplies.md#1-a-local-certificate), omitting **every** direct seam. Thus for zero, one and two original direct seams the logical replacement is respectively a three-vertex path, a two-vertex dimer and a triangle. Collapse every T to a single vertex. The resulting J is nonempty, simple and cubic with smaller order, by the same local square test.

At a three-vertex path pad the weak set up to three sockets if necessary just to choose the center. For three consecutive sockets \(0,1,2\) choose 0 as the center, so the other two belong to one end. In the other case write the three as \(0,1,3\) up to symmetry, and choose 3. The remaining two are adjacent and on opposite ends. Thus no diagonal pair of weak contacts crosses the entire path.

Give strong contacts charge \(3/2\) and weak contacts charge \(1/2\). Use charge zero on dimers instead. For a simple logical cycle, sum the charges on all used contacts of one replacement to give w there. Let q count the used logical vertices of the replacement, and p the physical price of the corresponding passages, including one outgoing seam per passage. The menu of \(p-2q\) has minimum at most zero and maximum at least \(-w\), with consecutive gaps at most three.

Indeed for one visit a pentagon has prices 2 and 5 on an adjacent pair, 3 and 4 on a diagonal. At \(q=1\) the pair is adjacent. At \(q=2\) the bounds follow immediately. At \(q=3\) a diagonal needs two units of charge and an adjacent pair only one. The choice of center and condition 2 ensure every diagonal of this kind uses a strong contact. With two visits a dimer uses its two disjoint unit arcs at combined deviation zero. A path replacement can similarly use two unit arcs when its center is unused. Otherwise take the unit arc at the end visited alone and use the remaining three physical sites for the other passage. The total price is four or five at \(q=3\), and four contacts give charge at least two. No pair of long arcs on one pentagon is required.

## The actual T runs

Take a logical dyadic. It cannot be internal to a single replacement. If it uses only T sites take the short triangle arcs for exact doubling. Otherwise, between successive P visits every run contains at least one T. The sum of its two endpoint charges is bounded by the number of T sites on that run. It is at most one with no charged strong contact. With one such contact the run needs at least two T sites, since the selected triangle has only one P incidence. With two, the two selected triangles are distinct and nonadjacent, giving at least three T sites.

If there are \(t\ge2\) triangle visits, they supply the full interval of extra costs from zero through t. The stated menus then sum to a full interval across zero. This gives a simple physical cycle of twice the logical length.

With one T site the logical cycle must pass between two contacts of one P attached to that same T. Both contacts are weak. They must be diagonal by square exclusion. At the path replacement they cannot use opposite ends by the chosen rule, or the same end by diagonality. They use the center and one end. At a dimer they also use exactly two logical sites. They cannot occur at the triangle replacement by condition 2. Thus the logical length would be three, impossible. This proves the comparison.

This argument uses the additional price unit once per long T run, independently of its orientation. It does not assert that the required selections exist in an arbitrary factor.

## Allowing partial charges

The same proof allows more flexible assignments, including the case of four private contacts at an isolated pentagon with unrestricted adjacency. On dimers retain zero charge. At every other P contact going to a T, use a charge from \(\{1/2,1,3/2\}\). Use \(1/2\) whenever the T has multiple P contacts. For any two contacts whose T sites are distinct and adjacent require their sum to be at most two. At a path replacement require a center choice so that each diagonal between opposite ends has charge sum at least two. At a triangle replacement require that sum on every diagonal. These tests imply exactly the menu and run bounds above. In particular on a one-T circuit the two contacts have charge sum at most one, so any diagonal crossing the entire path or using the triangle is still excluded.

For example, if the direct seams form a matching and every isolated P has at least four contacts whose T sites have just one P contact, give these contacts charge one. Give any other nondimer contact charge one half, putting that contact at the center of its path. There is no constraint on adjacencies among the T sites in this version.

The [local checker](check_triangle_run_charges.py) and [receipt](check_triangle_run_charges.txt) test all ten choices of a pair of strong contacts and all half-unit assignments in the path and triangle passage tests. The shared [menu checker](check_five_socket_orientation.py) treats simultaneous visits. These finite checks are supplementary to the proof.

The local test has a concrete limit. If four contacts at an isolated P go to T sites with multiple P incidences, all four have mandatory charge one half in this version. Any choice of center leaves at least three of those four on the two ends. One end then has two and the other has at least one. Only one pair across the ends can be adjacent, so a diagonal crossing receives total charge one where the long logical turn needs two. Thus extending this calculation to such a P requires different transfers or a restriction on which turns can actually occur.

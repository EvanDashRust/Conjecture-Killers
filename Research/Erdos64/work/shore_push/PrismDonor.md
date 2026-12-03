# The marked triangular prism occurs in a genuine six-port crossing end block

There is a simple triangle-free, square-free cubic graph on 50 vertices whose exhibited bridge-minimal maximum cut has a 34-vertex six-port crossing end block. The binary four-port decoder produces the marked triangular prism exactly. Its short edge is 01 and its long edge is 25. The regular incidence matrices have codimension three on both sides, all seven nonzero labels occur on both sides, each port triple has independent labels, and all six ports form an independent set in the crossing graph. The host has an explicit crossing octagon, so this is an obstruction to the proposed marked-lift argument, not an Erdős–Gyárfás counterexample.

## Data and direct verification

Use `python work/shore_push/verify_prism_donor.py` with `prism_donor_17.json`. It uses only Python's standard library and checks the actual edges, both incidence ranks, both nonzero label assignments, the regular-subset expansion on both sides, square- and triangle-freeness of the full cubic host, the two cut certificates, the syndrome support and every simple cycle in the marked prism. The candidate was found by fixing the prism locally and filling the remaining degrees; the finder's search is not required to verify it. A smaller 22-vertex square-free donor with a mate triangle is recorded in `prism_donor_11.json`.

Write X sites as 0,…,16 and the Y site with index j as 17+j. The Y-neighbor lists of the X sites, in order, are

    02 | 13 | 017 | 245 | 346 | 568 | {10,14} | {3,8,13} |
    {11,12,14} | {11,15,16} | {4,10,15} | {10,12,16} |
    {0,5,9} | {7,12,13} | {1,2,9} | {6,14,15} | {9,13,16}.

The first six groups use single-digit indices. The X ports are 0,1,6; the Y-index ports are 7,8,11. Add the mates (0,1),(24,25); the exposed sites are 6,28. Every site deletion leaves the crossing graph B connected. Both 14-column regular maps have rank 14; on each side any s≥2 regular sites have at least s+3 neighbors. Exhaustively checking this property requires only the subsets of 14 elements, independent of any graph catalogue.

For the maximum-cut certificate use four edge-disjoint paths of B (with physical labels):

    0–17–2–18–1,       24–13–30–7–25,
    6–31–8–28,         6–27–10–32–9–28.

The first two close with their mates to give edge-disjoint pentagons; the latter two have odd lengths. Every coloring of the shore P therefore costs at least two defects, or at least four if the exposed sites have equal colors. The exhibited cut costs two, with opposite exposed colors.

For the opposite shore take two eight-cycles A and C (indices mod 8), their site colors (i\bmod2) and (1-i\bmod2), respectively. Add the edge C0–C4, and the joins A_i–C_{f(i)} for i=1,2,3,5,6,7 with f the transposition (2 6) fixing all other eligible indices. Its exposed pair is A0,A4. It costs at least one defect on the pentagon using C0–C4; if the exposed colors differ, the two even arcs on A separately cost a further defect each. Its indicated coloring has equal exposed colors and just one defect.

Join sites 6 and 28 to A0 and A4, respectively. In any optimum both shores must retain their preferred parity: changing either costs at least two, and can save at most the sole joining defect. The displayed global defect total is 2+1+1=4 of the 75 edges. Exactly one seam crosses in any optimum. Each displayed crossing shore is biconnected, so the displayed crossing graph attains the minimum of one bridge among all global maximum cuts. The full graph has no triangle or square. The crossing cycle (1,18,2,24,13,30,7,20) has length eight.

## Why switching cannot lift a cycle on these fixed physical routes

Choosing the two deficient X columns 0,1 and the two deficient Y rows 7,8 gives the six selected columns 0,…,5. They collectively meet exactly rows 7,8 oddly and meet each there once, at columns 2,5 respectively. Independence of the regular columns certifies the uniqueness of this syndrome support after fixing the deficient columns. The ordinary selected pairs are

    02,12,03,14,34,35,45.

Their seven row midpoints are distinct, and the long edge 25 routes using both singleton Y rows and their mate. Together with the short edge 01 the nine edges are exactly a triangular prism. Its three squares use exactly one marked edge each. Its complete simple physical cycle-length set on these selected routes is {5,6,7,9,10,11,12}; there is no local simple dyadic. For any signing defining a double cover of the prism, a square with even voltage lifts to two squares and a square with odd voltage lifts to an octagon. A once-projected square has incorrect physical length, while a twice-projected square repeats physical vertices. This applies to every ordinary signing and every change of sheet labels, with cover order 12 smaller than the physical order 50. It limits decoding along these exact routes; the ambient host has other edges and indeed contains a crossing octagon as shown above.

An extra incidence hypothesis can exclude this precise support size. Suppose the full cubic bipartite incidence matrix H is obtained by restoring three deleted edges matching the port triples. Assume rank m−3, independent Y labels on the port triple, and that its right kernel is given by linear functions of seven nonzero three-bit X labels, each occurring the same number s of times. Then any compatible four-port support is a codeword of H. In fact its syndrome in H is the symmetric difference of two two-element subsets of the same Y-port triple (the desired singleton pair and the restored neighbors of the selected X-port pair). Each column of H sums to zero in the three-bit row labels. Their independence forces this symmetric difference to be empty. A nonzero full-kernel word selects four label classes, so its size is 4s, which excludes a six-vertex prism. The stronger coherent-completion assumption is essential to this reasoning, and this observation gives no signed lift for all other cubic kernels.

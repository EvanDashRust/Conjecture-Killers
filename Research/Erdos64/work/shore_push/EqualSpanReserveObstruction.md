# Equally long shores with many terminal lengths at incompatible locations

For every fixed positive integer M, the following finite graphs give two shores with exactly equal, arbitrarily large longest terminal-path lengths. Each shore has a positive-density progression of terminal lengths and a private dyadic ear on its longest spine. For each shift a from 0 through M its terminal spectrum plus a contains a power of two. The complete joined graph has no dyadic cycle. Its minimum degree is two. This is a counterexample to synchronization from those auxiliary conditions and retains the third-incidence obligation in the original problem.

Choose powers of two r>M, p>4r+2, and D sufficiently large with D/2 a multiple of p. A star block has a spine of pq edges with a hub joined to positions 0,p,...,pq by private r-edge paths. Its two ends are the terminals. A simple terminal path either stays on the spine or uses the hub exactly once between two feet and keeps the prefix and suffix. The full terminal menu is

    {pq} union {pk+2r : 0<=k<q}.

The full cycle menu is {pd+2r : 1<=d<=q}. Every such cycle is longer than p and nonzero modulo p. Relative to one end foot the losses pd−2r are an arithmetic progression. The physical component of the hub outside the spine supplies length-2r ears.

Use two choices of low target L, namely D and 2D. In each shore set pq=L−p and Δ=5D/2−L. Attach the following modules in series to the star block by identifying successive terminals.

* A fixed physical path of length p−2M−2.
* Two internally disjoint paths of lengths 2 and 2+Δ between their terminals.
* M triangles, each with terminal paths of lengths 1 and 2.

All pieces are otherwise disjoint. Their additional length menu is [p−M,p] union [p−M+Δ,p+Δ], with integer intervals. The additional simple cycles have lengths Δ+4 and 3. For sufficiently large D the first is strictly between consecutive powers, whether Δ=3D/2 or Δ=D/2. No simple cycle crosses a series joint inside a shore.

The two longest paths have length 5D/2. Choosing the bare star spine gives the two short intervals ending at L and 5D/2; in particular all L−a occur for 0<=a<=M. Their residues modulo p lie in [−M,0]. All hub-using choices have residues in [2r−M,2r]. On the unique longest spine the unused short arc of the second module is a physical length-two ear, and each triangle supplies a unit chord.

Join the two disjoint shores with two unit edges matching the corresponding terminals. Every simple crossing cycle uses both edges and one simple path in each shore. Its length exceeds p. If at least one path uses its hub, the length modulo p has a representative between 2r−2M+2 and 4r+2, strictly between zero and p. If neither uses the hub, the length is the sum of two interval upper endpoints plus an offset in [2−2M,2]. Since the upper endpoints are multiples of p, a dyadic requires the offset zero. The four candidate sums are 3D, 7D/2, 9D/2 and 5D. None is dyadic. This proves exact exclusion at every possible length.

The graph is finite, simple and connected. Each terminal has degree at least two inside its shore and the terminals are distinct and nonadjacent. Many internal vertices are bivalent. Their missing incidences are precisely the reason the example does not supply a counterexample to Erdős #64.

**Independent finite check.** Run `python work/shore_push/equal_span_reserve_check.py` with the Python standard library. It builds the unit-edge graph, suppresses bivalent chains with their exact measured lengths, and traces simple paths and cycles. It handles parallel links and a returned chain to the same site, retaining every edge by an explicit coverage count. For M=2, r=4, p=32, D=128 the shore spectrum sizes are 24 and 33, and both maxima are 320. The joined graph has 682 vertices and 698 edges, with degree histogram {2:660,3:16,4:5,8:1}. Enumeration gives 13,032 cycles, 187 distinct cycle lengths and no dyadic cycle. The program compares the two complete enumerated terminal spectra with the formula above.

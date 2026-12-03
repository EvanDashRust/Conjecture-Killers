# Two layers around a minimum cycle above a power

An integer s≥3 is good when [2s,3s] meets the powers of two. Suppose a finite simple graph H with minimum degree at least three has no good cycle. Let P≥32 be a power of two and let C be a shortest cycle of length L>P. Then |V(H)|≥2L.

Call a C-ear proper when its positive length is strictly smaller than both cycle arcs between its endpoints. A proper ear of any length c gives the shorter cycles of lengths c+s and c+L−s. The interval calculation in `outputs/TriangleExpansionProof.txt` puts both in [A,B], where A=P/2+1 and B=⌊(2P−1)/3⌋. In particular, writing s=L/2+d, one has |d|≤(B−A)/2.

Let a vertex of C be active if it begins a proper C-ear of length at most four. At most half the vertices are active. Indeed, if there were more, two starts would differ by x=⌊(P+L−2B)/2⌋, as in the simultaneous-ear proof. Their four endpoints alternate. Suppose the two ears met in their interiors. Joined subpaths to a common internal vertex contain an ear between the two starts of length at most six; choose any simple path in that union, whose internal vertices lie outside C. For P≥32 the two arcs between these starts are longer than six since x≥P−B≥11 and L−x>L/2≥16. This ear is proper, contradicting |x−L/2|≥B−A+1. Thus the active ears are disjoint, and the simultaneous-ear proof gives a good cycle as before. Write U for the inactive vertices, so |U|≥L/2.

Each i∈U has a neighbor v_i outside C, adjacent to no other C vertex. A shorter cycle chord or proper two-edge ear would activate i. A two-edge ear with cyclic separation one or two gives a triangle or square. Thus the v_i are distinct.

Fix i∈U. Away from i, v_i has at least two neighbors. Any such neighbor touching a j∈C disjoint from i produces a three-edge ear from i to j. It cannot touch i, which would create a triangle. Its two ends must have shorter cyclic separation two, as separation one or three gives a good 4- or 6-cycle and every larger separation makes a proper ear. Therefore each such neighbor gives a pentagon through i−v_i.

Two distinct pentagons cannot share an edge. The graph has girth at least five, so between two common vertices the shorter arcs on both pentagons, each of length at most two, agree. The intersection of distinct pentagons with a common edge is therefore a path. Their symmetric difference is a good cycle of length four, six, or eight. It follows that at most one neighbor away from i can touch C. All other such neighbors have distance two from C. Denote this nonempty set by W_i.

If w∈W_i∩W_j, the path i−v_i−w−v_j−j is an ear of length four. Since i is inactive, its shorter cyclic separation is at most four. Separations two, three and four give good cycle lengths six, seven and eight. Thus i and j are consecutive on C, and the new pentagon contains i−v_i. Since L>4, pairwise consecutiveness implies that any w occurs in at most two sets W_i. If |W_i|=1, then the degree bound at v_i supplies a distinct neighbor touching C, hence a pentagon through i−v_i. The preceding sharing would give another pentagon through that edge, impossible. The sole element in this case occurs only in W_i.

Give each occurrence of w in a set W_i the reciprocal of its number of occurrences. Every i receives at least one unit, from a unique w if |W_i|=1 and from at least two vertices charged at least half each otherwise. The union of the W_i has at least |U| vertices at distance two from C. Along with the |U| distinct vertices v_i at distance one, this gives |V(H)|≥L+2|U|≥2L.

If the circumference h has largest strictly smaller power P≥32 and is bad, then P<h<4P/3. Thus |V(H)|≥2L>2P>3h/2. In particular h≥2|V(H)|/3 suffices for a good cycle throughout this range.

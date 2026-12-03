# A five-identity obstruction at the distinguished G40 root

Let Q be the archived cubic graph with edge 20–23 deleted. A pure midpoint representation selects physical branch sites, uses private length-two physical paths for all abstract edges, and connects each of the two physical ports to its respective distinct abstract terminal by a private tail of length zero or one. After restoring one abstract joining incidence at each terminal, allow at most one missing degree relative to three. These hypotheses alone are inconsistent on Q.

Write A for the adjacency matrix of Q over the binary field, x for the branch indicator, and H=A+diag(20,23). Every incidence of a selected branch is consumed by a routed edge or a tail, except for at most one incidence in total. A physical edge between two branches would waste two incidences, so branches form an independent set. At every nonbranch site the number of consumed incidences from branches is even except for a tail, where it equals one. A port is a tail precisely when it is not a branch. An optional unused branch incidence has its other end at a site z. These facts give

    Hx = e20 + e23 + ez,

where the final summand may be absent. These are necessary even for disconnected candidates. In a cubic cap, the producer's remaining local choices select the retained branch incidence at each tail, choose the omitted incidence at z, pair the remaining two incidences at every used middle, and test distinct terminals and abstract simplicity. For the exact equation A(Q)⊇2A(R) obtained by this specific uniform embedding, exactly one tail is needed. Zero or two tails change the charge by minus or plus one, respectively.

Here are row sets whose XOR in H equals respectively the four specified unit rows and zero.

| Result | Rows |
|---|---|
| e26 | 12,14,23,24,25,26,27 |
| e27 | 0,3,11,12,14,20,21,22,24,26,27 |
| e36 | 5,8,10,16,18,20,30,31,32,33,35,36,37,38,39 |
| e37 | 10,18,20,36,37,38,39 |
| 0 | 0,3,4,7,11,16,20,21,22,23,25,29,30,31,32,33 |

Each of the first four row sets contains one original root. Without a spare this forces all four branch coordinates to one. With a spare, to avoid selecting both ends of 26–27, z must lie in the union of the first two sets. To avoid selecting both ends of 36–37, z must lie in the union of the next two. The two unions intersect only at 20. The last row sum contains both roots and site 20, so z=20 contradicts its zero left-hand side. Both edges are present in Q. This certificate uses no enumeration of routed graphs.

The independent check in `verify_root_offsets.py` verifies the five identities directly and also solves the full matrix system from scratch. H has rank 37. Only the choices z absent, 1,6,26,27,36,37 are consistent, with eight solutions each. None selects independent branches.

## Exact spectral replacement

The unrestricted odd simple path lengths between 20 and 23 in Q are exactly 7,9,…,39. All seventeen have realizations using exactly one monochromatic edge of the archived cut. The verifier checks all 5,162,795 simple path prefixes stopped on reaching 23. The missing lengths 3 and 5 also follow directly. The port-neighbor sets are {10,21} and {12,22}, with no edge between them. The possible second sites of a simple path out of the two ends are {0,11,38,39} and {2,11,24,25}, again with no edge between them. Length one is excluded by deletion and a simple path has at most 39 edges.

Consequently, for any rooted graph R, the charged inclusion A(Q)⊇2A(R) holds exactly when every simple terminal path in R has length in [3,19]. For the archived Seven A graph (`FANTO`), pick terminals 1 and 2. Their path lengths are 3,4,5,6, and the internal simple cycle lengths are 3,5,6,7. This gives a seven-vertex dyadic-free donor despite the physical midpoint obstruction. Ports 1 and 2 have degree two, as does the spare at vertex 0. The other four degrees are three. When it is paired with an exact donor T, wedging two copies of their joined graph at that spare restores minimum degree three if 2(7+|T|)−1 is below the least-counterexample order. Pairing two one-spare donors leaves two defects after joining, outside this argument. At scales 4 and 8, the triangle with any terminal pair also qualifies, since its physical targets are respectively {7,11} and {15,23}, with one spare. These are terminal-spectrum statements. The physical cap itself contains internal dyadic cycles.

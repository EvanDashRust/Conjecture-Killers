# Pass 203 addendum — arbitrary-degree small rank-four patches

December 26, 2026 UTC. We extend the patch census in [Pass 203](Pass-203.md) beyond the subcubic restriction. All statements still concern triangle-free simple 2-connected graphs with no power-of-two cycle, not the unrestricted Erdős #64 conjecture.

A rank-four graph suppresses to a loopless 2-connected multikernel of k+3 edges, minimum degree three, hence 2≤k≤6. The six-site case is cubic already handled in Pass 203. For k<6 we enumerate multiplicities of each unordered branch pair totaling k+3, require each degree≥3, test connectivity after deletion of each branch and canonicalize the multiplicity matrix by every branch permutation. There are respectively 1,2,5,4 inequivalent kernels for k=2,3,4,5 (raw labelled counts 1,7,54,255). Together with the five cubic types this is 17 kernels. A branch-pair multiplicity cannot exceed floor(k+3−3(k−2)/2), since the other k−2 branch vertices require at least 3(k−2) ends on the remaining edges.

Positive physical length assignments sum to n+3. Enumerating all through order 13 for the noncubic kernels, with ordering only of lengths on parallel edges, gives 55,745 assignments, 383 valid, and 347 adjustable. Each candidate's weighted kernel cycle screen was independently compared to literal physical DFS for validity; **all 383 surviving physical path-gcd classifications** agree between DFS and the independent endpoint-mask DP. Combining with Pass 203's subcubic results gives:

| n | noncubic valid | noncubic adjustable | cubic valid | cubic adjustable |
|---:|---:|---:|---:|---:|
| ≤10 | 0 | 0 | 0 | 0 |
| 11 | 16 | 15 | 0 | 0 |
| 12 | 62 | 56 | 134 | 134 |
| 13 | 305 | 276 | 292 | 290 |

The sole bad pattern at order 11 is five parallel strands (2,3,3,3,3). At order 12, the six bad assignments comprise the two five-strand patterns (2,3,3,3,4) and (3,3,3,3,3), plus four K4-with-one-doubled-edge weight assignments in the listed kernel order [01,02,03,12,13,23,23], forming two isomorphism types represented by (3,1,1,2,2,3,3) and (3,1,2,1,2,3,3). In the first, one degree-three branch has both unit edges to the degree-four branches; in the second, one degree-four branch has both unit edges to the degree-three branches. Swapping symmetry-equivalent endpoints gives the other two assignments. All four are listed literally in the receipt. Every candidate extra chord on each of these seven bad graphs was screened: none survives. Every two-edge ear with one new interior site and distinct ends on the order-11 bad graph was also tested: none survives.

**Consequent classification (without degree bound).** Any 2-connected triangle-free dyadic-free graph of rank ≥4 has order at least 11. At order ≤12, it is adjustable except for the explicitly enumerated bad rank-four patterns. Proof: take a rank-four subgraph by an open-ear sequence. Its order is 11 or 12; if adjustable, monotonicity implies the whole graph is adjustable. If bad, it cannot acquire any chord, nor (at order 11) any single new-site ear without introducing a forbidden cycle. A strict 2-connected extension must admit an open ear. Hence a bad rank-four subgraph must already be the entire graph in the stated order range. In particular at order 11 or 12 **all rank≥5 examples are adjustable** if any exist.

Each of the good patterns supplies the same conditional linked-patch obstruction described in Pass 203, without an assumption of subcubic degree. This finite catalogue does not establish that such patches occur in sufficient number on actual private linkage routes. The order-27 auxiliary closure and the unrestricted OPEN status are unchanged.

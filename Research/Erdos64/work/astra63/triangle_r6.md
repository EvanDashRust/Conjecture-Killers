# Arbitrarily joined triangles with R4, R5 and R6 pieces

30 December 2026 UTC. A finite comparison extending [Vivian 247 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md) by R6. No restriction on triangle adjacency, quotient connectivity or the number of double seams is needed. The surrogate for a doubled pair needs two **different** possible reconnections of four used boundary edges.

## Statement

Use a nonempty assembly of T, R4, R5, R6 with disjoint physical pieces. The following are the ordinary edges and the ports of the pieces. Each port receives at most one seam, an actual edge to a port of another piece. Ignore extra host edges.

| Piece | Edges | Ports |
|---|---|---|
| T | 01 12 20 | 012 |
| R4 | 01 12 20 13 34 45 50 46 63 | 256 |
| R5 | 01 12 20 13 34 45 50 26 64 | 356 |
| R6 | 01 12 20 13 34 45 50 56 67 73 | 2467 |

Let b count the unused ports, \(0\le b\le2\). A dyadic-free assembly admits a strictly smaller dyadic-free simple graph of minimum degree at least two with at most b bivalents. For \(b=0\) it has minimum degree at least three. Thus the assembly is excluded at the respective minimum orders \(N_3,N,N_2\) of [the six-type proof](six_types.md). The new graph may have a vertex of degree four. These are order comparisons in the named classes.

We first construct a smaller simple graph J, then lift any dyadic cycle in J to a physical dyadic. A passage price counts its internal edges and one outgoing seam per visit. Internal paths inside a piece need not avoid unused ports.

## 1. The doubles

The actual augmented prices are as in [the physical turn table](six_types.md#2-the-only-dangerous-simple-cycles), here with all options kept. Write \([a,b]\) for all integers in that interval.

| Piece | Ports | Physical prices |
|---|---|---|
| T | any | 2,3 |
| R4 | 25,56 | [3,7] |
| R4 | 26 | [4,7] |
| R5 | any | [3,7] |
| R6 | 24 | 4,5,7,8 |
| R6 | 26,27 | [4,8] |
| R6 | 46,47 | 3,4,6,7,8 |
| R6 | 67 | 2,5,6,7 |

Suppose the host has no dyadic. If two pieces are joined twice, their prices cannot sum to four, eight or sixteen. By the table the only possibility is R6 against R6, joining ports 24 to ports 67 in either orientation. Three seams to one partner would force a triangle in the graph of such pairs, impossible. No R6 lies in two doubles. At a central R6 use disjoint paths \(2,0,5,6\) and \(4,3,7\), totaling five. The two other pieces would offer five and four respectively on 67 and 24. With the two additional seams this gives one simple cycle of length sixteen.

Combine the two pieces of each double into one block F. Call the leftover 67 of the first piece u and the leftover 2,4 of the second piece v,w respectively. There are four ports, two at u. No seam is left internal to this block. Other blocks are the individual undoubled pieces.

## 2. The smaller graph and the one-visit table

Keep all seams between blocks. Replace each T by one vertex. Replace each R4 or R5 by a triangle with one port per vertex. Replace each undoubled R6 by a triangle with ports 6,7 on one corner u, 2 on v and 4 on w. Replace F by the **seven-site R4 drawing** from the first table plus a leaf u joined to its port 5. Put both u ports on that leaf and put v,w at the R4 ports 2,6 respectively. The pole 5 now has degree three internally.

This defines J. It is simple. For duplicated edges after identification, two seam ends on **each** side would have to coalesce at a T or at a 67 corner. Those two physical sites on either side are adjacent, giving an original square. No chosen replacement contains an internal dyadic cycle, by the small drawings. With all ports present the degrees in J are three or four. In general its total deficit below three is at most b. Its order is strictly smaller by the decrease on every block.

The following additional table gives the augmented logical prices q of turns, with their true physical options p. For the one-visit rows, a visit is a passage from one external seam to a different external seam. A passage between coincident logical contacts costs one including its outgoing seam.

| Block | Contacts | q | p |
|---|---|---|---|
| T | any | 1 | 2,3 |
| R4 or R5 | any | 2,3 | as in §1 |
| R6 | 67 | 1 | 2,5,6,7 |
| R6 | any other | 2,3 | as in §1 |
| F | both u | 1 | 2,5,6,7,9,10,12,13,14,15 |
| F | u,v | [4,8] | [7,16] |
| F | u,w | [4,8] | [6,16] |
| F | v,w | [4,7] | 4,5,7,8,11,12,13,14,15,16 |

Both orientations of the double have the same entries. The [local enumeration](check_triangle_r6.py) computes all entries by visiting every simple path in the drawings. This test and the two-visit computation below are finite computational inputs.

## 3. Two visits and reconnection

A projected simple cycle visiting a block twice must be using four external seams there. Thus it is an undoubled R6 or F, and the two coincident u contacts must meet directly. The other visit is from v to w in the remainder of the replacement. Count both augmented costs together. The following physical sums include the two outgoing seams.

| Block | Logical sum q | Physical sum, same pairing | Physical sum, either other pairing |
|---|---|---|---|
| R6 | 3 | 6,7 | 7,8 |
| F | [5,8] | 6,7,[9,15] | [14,16] |

For each pairing the test takes two **vertex-disjoint** physical paths. A pairing change is meaningful even in the presence of many such blocks. Process all visited blocks one at a time, maintaining a single cycle. On removing two passages of the current block, the rest of this cycle pairs the four distinct incident seam ends. Either internal pairing different from this exterior pairing preserves one cycle. In particular, whenever the last column is needed we can use at least one of its two physical pairings. Each desired price in that column is attained on **both** of them. The portions already changed do not use the interior or the vertices of the current block. All unprocessed blocks keep their initial transits, possibly with reversed directions. Thus all the numerical choices permitted by this table can be used simultaneously. No common exterior pairing is fixed for different stages.

## 4. Arithmetic around a simple dyadic cycle

Take such a cycle of J of length k. It cannot be contained in one block. Index by the different blocks visited and use their combined logical q and physical p, so \(\sum q=k\). In each block regard \(p-2q\) as a deviation. Exactly two entries fail to offer zero.

* An undoubled R6 using just 24 with \(q=3\) offers \(-2,-1,1,2\). Call it A.
* An F using just v,w with \(q=5\) offers, among others, \(-3,-2,1,2\). Call it B.

With at least two exceptions, partition their count into twos and threes. A pair can cancel by \(-2,2\), and a triple by \(-2,1,1\). There is nothing to check with zero exceptions.

With one A, every other block except a single visit using just 67 or just the two u ports offers \(+1\) or \(-1\), allowing cancellation with A. If they are all these single visits, call their number \(j=k-3\). The case \(j=1\) would use two seams between the 24 of this **undoubled** R6 and a single original 67 pair, contrary to §1. Thus \(k\ge8,\ j\ge5\). Take price eight at A and price two at every remaining visit, with possible increases \(0,3,4,5\) at each. The target **\(4k\)** requires an increase \(2j+4\). Every integer from three to \(5j\) is available, by taking the union of the intervals \([3i,5i]\) for \(1\le i\le j\). This realizes the target.

With one B, any other block providing \(-1,+2\) or \(+3\) cancels against a true B choice. Every other zero-capable entry except T has at least one of these three deviations, using the alternative reconnections of §3 when necessary. If only T remains, their number is \(k-5\ge3\). Take \(+1\) at two and \(-2\) at B.

We have a physical simple cycle of length \(2k\) or \(4k\) in every case, a contradiction. Thus J is dyadic-free. Since its deficit is at most two, it has no isolated vertex. If it has a leaf, deleting the leaf leaves a nonempty graph with at most one bivalent and minimum degree two. Otherwise use J directly. This proves the comparison.

The [receipt](check_triangle_r6.txt) records the table and local tests. The argument permits adjacent T pieces and arbitrary contact arrangements within the four indicated types. It does not establish the same conclusion with the P, X or R2 types added freely.

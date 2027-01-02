# Zero-reversal inversion components have at most three records

2 January 2027 UTC. This removes the complete-component hypothesis from [Vivian 841](https://github.com/EvanDashRust/Conjecture-Killers/blob/8e85bca6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-841.md) in the actual longest-path setting. The stronger conclusion uses longestness on **four** ears together. See the [logarithmic price theorem](inversion_log.md) and [holes and headroom](inversion_holes.md). It applies even with arbitrary holes, nonuniform rail lengths and nonpowered ear prices. The subsequent price application uses the powers and dyadic exclusions.

## 1. Physical statement

Use a longest simple path Q between prescribed terminals. On Q take two disjoint rails, with their coordinates both increasing toward the intervening middle. Thus the path runs along the first rail in increasing and the second in decreasing order. Take any matching of different sites of the first rail to different sites of the second by simple ears, with private open interiors off Q, allowing chords. Let \(p_i>0\) be their true prices. In particular these may be **one chosen price per separate component**, with no other price hypotheses.

In the [notation of Vivian 840](https://github.com/EvanDashRust/Conjecture-Killers/blob/8e85bca6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-840.md), an inversion is a pair with first coordinates \(x_i<x_j\) and second coordinates \(y_i>y_j\). Write
\[
                  s_{ij}=x_j-x_i+y_i-y_j-p_i-p_j .
\]
If all inversion savings are zero, every connected component of the inversion graph has at most three vertices. Consequently every nontrivial component is a complete bipartite graph, in fact \(K_{1,1}\) or \(K_{1,2}\). The proof also holds when Q is opened at an edge of a longest cycle, using only the remaining edges for the test and closing again with the omitted edge.

All these comparisons use a genuine simple path keeping the middle. They do not assert a constraint on permutations subject only to the pairwise arithmetic tests.

## 2. One four-ear path

For four matched records name the selected sites in the two increasing orders \(X_1,\ldots,X_4\) and \(Y_1,\ldots,Y_4\). Write \(x_i,y_i\) for these **sorted** coordinates, and \(\pi_i\) for the rank matched to \(X_i\). In the following table \(p_i\) refers to the ear at \(X_i\). Put \(a=x_3-x_2,\ b=y_3-y_2\), both positive. Keep the outer flanks of Q through \(X_1\) and from \(Y_1\) onward. Keep also the middle path from \(X_4\) to \(Y_4\) in the indicated direction or its reverse. Use all four ears and just the rail intervals \(X_2 X_3,\ Y_2 Y_3\) between the indicated sites. Here M means that entire middle path forward, and \(\bar M\) backward.

| Target order | One traversal from \(X_1\) to \(Y_1\) | Saving |
|---|---|---|
| 2413 | \(X_1 Y_2 Y_3 X_4\ M\ Y_4 X_2 X_3 Y_1\) | \(s_{13}+s_{24}-2a\) |
| 3142 | \(X_1 Y_3 Y_2 X_4\ M\ Y_4 X_3 X_2 Y_1\) | \(s_{12}+s_{34}-2b\) |
| 3412 | \(X_1 Y_3 Y_2 X_4\ M\ Y_4 X_2 X_3 Y_1\) | \(s_{13}+s_{24}-2a-2b\) |
| 4123 | \(X_1 Y_4\ \bar M\ X_4 Y_3 Y_2 X_3 X_2 Y_1\) | \(s_{12}+s_{14}-s_{13}-2p_3\) |
| 2341 | \(X_1 Y_2 Y_3 X_2 X_3 Y_4\ \bar M\ X_4 Y_1\) | \(s_{14}+s_{34}-s_{24}-2p_2\) |

Each row visits each selected tip once. All unused intermediate rail vertices on the two retained intervals stay on just those intervals. Neither these intervals nor the middle or flanks meet the interiors of the ears. This verifies simultaneous simplicity even if other **unchosen** ear tips occur on the retained pieces. The saving is
\[
       (x_2-x_1)+(x_4-x_3)+(y_2-y_1)+(y_4-y_3)-\sum_i p_i .
\]
Substitution of the indicated inversion savings gives the last column, with the second-coordinate difference for \(s_{ij}\) always \(y_{\pi_i}-y_{\pi_j}\). At zero savings the table is strictly negative throughout. Longestness forbids every row.

A decreasing triple is already impossible, since \(s_{13}=s_{12}+s_{23}+2p_2\) there. In particular the inversion graph is bipartite, with every nonisolated site always the earlier or always the later member of its inversions. If a connected component had order at least four, grow a connected set of four vertices along a spanning tree. Their induced inversion graph remains connected and their relative order has no decreasing triple. For completeness, a permutation on four with connected inversion graph cannot preserve any proper initial segment as a set, and its first term is not 1. If the first term is 2, the 1 must be in place three or four, giving 2413 or 2341 after excluding a decreasing triple and a preserved prefix. If it is 3, the 1 precedes the 2, and the 4 must be among the first three, giving 3142 or 3412. If it is 4 the rest are increasing. These are exactly the table. This proves §1.

## 3. Consecutive powered strips

Assume every site in the two equal-length lists of positions is matched, the graph is dyadic-free and each indicated price is a power of two, allowing 1,2. The components are consecutive in both rank orders, in the same order. For an inversion every intermediate source rank also inverts with one of its ends, and apply the same argument in the target order. The connected case follows by taking unions.

A two-record component would have price sum two by zero reversal. Its two ears and the rail steps give a square. For a three-record component, the relative ranks are 312 or 231. In 312 the first ear inverts with each of the others with coordinate-distance sum three. The two later prices are equal, and each is one or two. Price one on the two later ears gives a square, so the prices are \(1,2,2\) in that order. The inverse has \(2,2,1\). Thus the **only** possible blocks are singletons and these two triples. Every triple has genuine turn prices including \(3,5,7\) at either end. For 312 the two one-ear choices at the first end give 3 and 5, and the price-7 turn in local increasing ranks is \(X_1 Y_3 Y_2 X_3 X_2 Y_1\). Swapping rails gives 231, and reversing both rails interchanges orientations. All these turn paths are made wholly in the block.

Consequently [Pass 841 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/8e85bca6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-841.md) now applies without the complete-component restriction for such actual longest paths. The [explicit finite version](inversion_flux.md) below only needs the three block types just proved. There is no implication that every dense pair of arbitrary numerical lists obeys the four-ear inequalities.

## 4. Headroom

If every inversion in the matching instead satisfies \(0\le s_{ij}\le W\), the same table bounds a by W in 2413, b by W in 3142, and \(a+b\le W\) in 3412. It gives \(p_3\le W\) in 4123 and \(p_2\le W\) in 2341.

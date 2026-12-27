# What the boundary codes miss

**Finite reduction and explicit countermodels to intermediate claims.** The [physical four-coordinate proof](tight_two.md) uses more than the minimum distances of two binary spaces. This note records the distinction and a failed route to a general high-degree contradiction. No example below purports to be a dyadic-free graph of minimum degree at least three.

## Two codes on the same positions

Consider the maximum cut at the two-defect minimum M in the case of three monochromatic edges. Use the elementary consequences in [incidence packing](incidence_packing.md), before any high-count exclusion. Write A,B for the sides of the **crossing graph**, H for the sites of degree at least four there and R for its eight bivalent sites. All other sites are cubic. High sites have disjoint cubic neighborhoods and no common edge. Delete H. The graph J on the two remaining parts \(A',B'\) is subcubic. Its bivalent sites are R and one block \(N(h)\) for each \(h\in H\).

Select any subset X of \(A'\) meeting every cubic site of \(B'\) evenly in J. Record its bits on bivalent sites of \(A'\) and its parity of contact at every bivalent site of \(B'\). The words form a binary linear space C. Exchange A and B to get D on the same positions. The two spaces are orthogonal, by counting incidences between two chosen subsets modulo two. Each selection is determined by its word. A nonempty zero-word selection would use only full cubic branches, hitting every middle evenly, with all cycles lifting at twice their length. This is a smaller forbidden comparison. The dimensions of C and D are at least \(|A'|\) minus the number of cubics on \(B'\), and the reverse quantity. Their sum is therefore at least the number of positions. By orthogonality equality holds and \(D=C^\perp\). This generalizes [the subcubic boundary code](four_projection.md#the-boundary-codes).

Give a word of C these costs, writing k for the weight within a block.

* Every one in R costs one.
* At a high site of A charge one if \(k=1,2\), otherwise zero.
* At a high site of B charge zero for \(k=0,2\), one for \(k=1\), and \(k-2\) for \(k\ge3\).

Every nonzero word has cost at least three. To verify this, use the selected ordinary A sites and all their incidences in J. At a high site of A use the indicated contacts to eliminate odd row counts at its neighboring bivalent sites in J. All the corrected counts are zero or two. At a high site of B, restore its edges to the selected ordinary sites up to two, retaining just a pair if there are at least two and none otherwise. The remaining missing incidences are exactly the stated costs there. At each bivalent of \(B'\) in R with odd contact drop the single incidence. The bivalents of \(A'\) in R already account for one missing incidence each.

Project each used middle to its edge, which gives a simple graph by square exclusion with exact doubling on cycles. Remove any selected high branch of degree one, losing at most one incidence elsewhere. Two such branches cannot be adjacent in the projection since their middle neighborhoods are disjoint. Count a high branch of degree two by one. Total remaining deficit is at most the cost, even if two losses hit the same site. At least one ordinary branch was originally selected and is retained for this count. A cost of at most two would allow the usual final leaf pruning to a nonempty graph in the comparison class on strictly fewer than M vertices. The reverse costs apply to D.

## A dual pair that survives the distance test

Give the two classes one high vertex each of degree four, and take eight individual positions in R. Both sides would have equal order by the two equalities of [the cut calculation](tight_two.md#application-to-a-maximum-cut-at-m) and equal excess. Thus the two dimensions would be eight. Label the remaining eight positions by four bits for the high site in A followed by four bits for the high site in B. Encode these as low then high nibble of one byte. The rows of the following 8-by-8 matrix L are given in decimal by
\[
                  17,\ 34,\ 68,\ 136,\ 247,\ 251,\ 253,\ 254.
\]
Take \(C=\{(r,rL)\}\) and \(D=\{(xL^{\mathsf T},x)\}\), with row vectors. The [literal check](check_tight_codes.py) tests every word including all pairings between the two codebooks. They are orthogonal complements and obey both distance requirements. Yet the physical incidence case is impossible by the one-high argument in [the main proof](tight_two.md#one-high-branch). This example isolates what is lost if only the codes and displayed costs are retained.

## Why dimension and three low blocks alone also fail

For h high branches with disjoint middle neighborhoods in a two-free equality as in (1) of [the main proof](tight_two.md), assume \(h\ge2\). Map the direct sum of their binary incidence spaces into W by the neighboring row labels. Its kernel has dimension at least \(2h-4\) by the dimension formula there. Every nonzero word must have at least three blocks of weight one or two. Otherwise fill out the ordinary triples and project. There are at most two exceptional branches, nonadjacent by disjointness of the neighborhoods. The same two-free comparison rules this out. In fact the dimension is exactly \(2h-4\), since on a larger kernel the quadratic tests except at two free high branches would force a forbidden nonzero word.

This abstract condition permits arbitrarily many blocks. Here is a family. Take \(k\ge1\), put \(h=k+2\), \(d=\max(4,k+1)\), and use k input blocks of length four, with two further blocks of length d. Identify words of length d with even subsets of \(0,\ldots,d\) by adding a parity bit at 0. A bad block, of weight one or two, is then just an edge. At each input use a two-bit variable represented in its first two coordinates. Its three nonzero values are ordered 1,2,3. For \(j=2,\ldots,k+1\) map these to the ordered triangle
\[
                          (01,0j,1j).
\]
For the second output cyclically shift this list to \((0j,1j,01)\). For both outputs sum all contributions by symmetric difference. Each map is linear because the three edges sum to zero. Keep the input blocks unchanged.

A word with one active input has three bad blocks. At two active inputs of distinct indices the first output fails to be an edge precisely for the ordered value pairs \((1,1),(2,3),(3,2)\). The cyclic shift gives a disjoint forbidden list. Thus one output is an edge. Three active inputs already suffice. This gives dimension \(2k\) and the required property. Neither the subspaces nor the dual pair above supply physical rows, private interiors or actual graph embeddings. They refute only the proposed inferences from abstract binary restrictions.

See the [receipt](check_tight_codes.txt).

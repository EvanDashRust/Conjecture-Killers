# Pass 228 addendum — The A-anchor graph in the small branch is a short-path forest

**Status: OPEN.** This is a further consequence of the physical prism exclusion in [Pass 228](Pass-228.md). All local comparisons retain the principal's [balanced five-edge hypotheses](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/five_profiles.md), with u<=24. This gives an additional structural bound on its short representatives, not an unrestricted proof.

## 1. The overlap-four A union cannot fit

The two rooted A-overlap possibilities in the principal's [pair catalogue](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/pair_patterns.txt) are precisely those in Pass 228. The overlap-four union is the seven-column A0 plus the three columns

    (6,12,13), (0,12,14), (13,14,15).

Retain the ten columns and all thirteen rows of degree at least two relative to this union (drop the three leaf rows, regardless of whether they are real or virtual in the actual graph). The resulting physical crossing subgraph H has parts of order ten and thirteen, and three and twelve bivalent sockets respectively. Its other sites are cubic. This is an actual physical subgraph, since the drop of leaf rows is just a choice to omit their incident edges. New incidences can enter only at its sockets.

Literal path enumeration inside H gives the following property: for every pair of distinct sockets, *every* exterior return of length at most six with the parity prescribed by their colors closes a physical dyadic, with the sole exceptions of six unit paths whose endpoint pair is already an edge of H. An added exterior edge of length one at such a pair is impossible in a simple graph. The accompanying replay checks all 315 appropriate combinations, with the six existing-edge exceptions identified by actual adjacency. Thus there are no additional crossing chords inside H, and no other short exterior return through sites outside H.

Let p of its three column sockets and q of its twelve row sockets be filled by crossing edges to exterior vertices. In the entire crossing graph there are only six bivalents of each color, so q>=6. The numbers of bivalent sites outside H, in the column and row parts respectively, are 3+p and q-6 (subtract the remaining original prism-shell sockets from six). The total outside column count is u-10. From the filled sockets, form the first three exterior layers. No two distinct sockets' layers can meet within this depth, by the exact no-return test through six. Within one root, third-layer children are distinct by square exclusion; there are no sibling edges because this is the bipartite crossing graph. There are q first-layer columns, 2p-d_1^R second-layer columns, and 4q-2d_1^C-d_2^R third-layer columns, where d_i^C,d_i^R are bivalent column/row counts at that layer. Therefore

    u-10 >= 5q+2p-2d_1^C-(d_1^R+d_2^R)
          >= 5q+2p-2(3+p)-(q-6)
          = 4q >= 24.

So u>=34. In particular the overlap-four case is impossible anywhere in the small branch, without requiring further hexagons or saturation. This strengthens the local calculation of Pass 228: only the overlap-six option survives for two A's at one anchor.

## 2. The A graph has no component longer than a three-edge path

Make a graph F_A on the hexagons that anchor at least one A, placing one edge for each A joining its two anchor hexagons. Each A has exactly two distinct anchors, with disjoint column sets. An anchor has at most two A's. The rooted overlay catalogue now shows that two A's at the same anchor have **different other anchors**, which share exactly one column (the overlap-six case). This proves simplicity and maximum degree two of F_A. The shared column between the two other anchors lies on both of their hexagons, so has hexagon multiplicity at least two.

There is no triangle in F_A: the neighbors of any degree-two anchor overlap in a column, whereas two adjacent anchors of an A have disjoint column sets.

There is also no four-cycle. Label an existing A0's two anchor triangles H=(1,2,3) and H'=(4,5,6). If there is a second A at H it must be the overlap-six case, adding the column 7=(0,9,12). Its other anchor is (0,5,7). If there is a second A at H', reverse the first template by its automorphism exchanging 1 with 5, 2 with 6, 3 with 4, and fixing 0. This interchanges the two anchors and extends to the padded incidence graph (the two-column rows follow the projected edges and each port has one leaf). The unique overlap-six choice at H' therefore has its other anchor of the form (0,1,new column). The names of the new columns may depend on their actual identification but **both other anchors contain the old center column 0**. They cannot be adjacent by an A. These would be the other two vertices of a four-cycle through the original edge, proving its exclusion.

Finally F_A has no simple path of four edges. Suppose H_0,H_1,H_2,H_3,H_4 were five different anchors along such a path. At H_1 its two partner anchors H_0,H_2 share a column; at H_3 its two partner anchors H_2,H_4 share a column. These two shared columns in H_2 must be distinct: otherwise that column would lie on three distinct hexagons H_0,H_2,H_4, impossible for an A anchor column (all anchor multiplicities at most two by the principal's local rules). They are not the unique root column of H_2, whose multiplicity is one. Thus H_2 is an anchor of two A's with each non-root column on an additional hexagon. By the simultaneous extra-hexagon replay of Pass 228 section 5, it contains P, contradicting the order-at-least-50 physical theorem of that pass. This eliminates a four-edge path, and also all cycles of length at least five.

Consequently every component of F_A is a path of length one, two or three (there are no isolated vertices by its definition). If n_A counts A representatives and H_A distinct anchored hexagons, then

    H_A >= n_A + ceil(n_A/3).

Substitution in the refined unit budget (1) of Pass 228 gives

    L <= 2u - floor((n_A+ceil(n_A/3))/2).                         (2)

In particular L=2u forces n_A=0; more generally the A graph cannot supply a dense long saturated chain or any cyclic component in the small branch. This does not itself force the number of A representatives or the total triple count to reach a contradictory threshold. It also does not constrain the large branch u>=48 where the prism and overlap-four order bounds alone no longer exclude embedding.

## Verification

`APathForest228.js` constructs the overlap-four physical core and independently enumerates all simple socket paths to verify the 315 parity-compatible short-return tests and the six existing-edge exceptions. It checks the A0 reflection on projected edges and the shared center column of the two overlap-six partners. The other local ingredients are the principal's complete two-A overlay classification and the explicit simultaneous extra-hexagon replay of Pass 228. No additional exhaustive search or Lean certification is asserted. The unrestricted Erdős #64 remains open.

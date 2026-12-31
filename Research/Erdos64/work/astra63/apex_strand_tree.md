# A finite obstruction for tree-decorated strands at one apex

31 December 2026 UTC. Computer-assisted finite lemma for [the high-girth density proof](degree_free_girth_density.md). The input is a system of actual tree paths and independent inequalities on numbers of marked sites. It does not require any comparison-order hypothesis. All distances in the statement are tree distances. In the application a marked site has an edge to a common apex, or to one of several actual sites allowed by a separate path projection.

## 1. The two assertions

Mark any subset A of the sites of a finite tree T. Require that no two different marked sites are at distance
\[
                                  2,\quad 6,\quad 14.             \tag{1}
\]
For any set U of sites let \(F(U)=2|U\cap A|-|U|\).

**Tree bound.** One always has \(F(T)\le2\). In particular a graph formed by attaching a single new site to a forest of s vertices, with its edges going to the marked sites, and containing no cycle of length 4,8,16, has at most \(3s/2\) edges. Indeed, summing the bound over the c components gives at most \(s/2+c\) added edges, while the forest had \(s-c\).

**Binary tree bound.** Take a rooted complete binary tree of height five, i.e. with five edges on every root-to-leaf route. Replace each edge by a path of positive length, called a strand. No strand length is a power of two, including one and two. At every strictly internal position of a strand allow an arbitrary number of pendant trees, joined by one edge each to that position. Attachment sites of different pendant trees are allowed to be the same position. All their open parts are disjoint. Marks at the original branch vertices or leaves, if present, can be ignored. Suppose for every nonempty interval J of the strictly internal positions of any one strand, including its pendant trees in full, one has
\[
                                 F(J)\ge-1 .                     \tag{2}
\]
Then (1) is impossible. In fact a single strand under (1),(2), even without the nonpower hypothesis, has at most **19** internal positions.

No degree bound on a tree is needed. A successful test of the binary tree assertion would be a finite **subtree** of a larger graph. Other paths of the larger graph do not invalidate a marked-site contradiction on that subtree.

## 2. Recording pendant branches

Use sets of integer distances in \([0,14]\), represented as bit masks with bit i denoting distance i. Write \(A+d\) for adding d to every entry and discarding values above 14. Two sets at a common base are compatible if no sum of one element from each belongs to \(\{2,6,14\}\). This test is exact for two arms of a tree meeting only at their base, when all the marked sites under consideration are in different arms. One set can be the singleton zero for a marked base. Distances above 14 play no further role.

It suffices to use only **positive** pendant trees, with F strictly positive on every descendant subtree hanging towards its root. Indeed delete a whole nonpositive descendant subtree whenever present. Its deletion increases or preserves each relevant F containing the affected pendant and creates no new marked pair. This reduction is valid both for maximizing F of a tree rooted at an arbitrary site, and for a decorated strand, where no interval uses only part of a pendant tree.

A positive pendant is recorded by the distances to marks from its parent **outside** the pendant, keeping the largest achieved F for a given mask. From a list of available pendants construct a set of symbols as follows.

1. At a new base start with empty mask and weight zero. Close the table under appending any available compatible pendant, using mask union and addition of weights. Repeat to a fixed point. This uses no upper bound on the number of children.
2. Leave the base blank and subtract one, or, if compatible, mark it and add one and include zero in the mask. Keep again the largest weight at each resulting mask. These are the symbols of a single position with its pendant attachments.
3. For a positive-weight symbol shift the mask by one and keep the weight. This is an available pendant at one further parent. Add all such pendants and repeat from step 1, starting at the empty pendant list.

The [implementation](check_apex_strand_tree.py) reaches a fixed point with eleven pendant masks. The full table, written as mask followed by largest weight, is
\[
\begin{array}{c|r@{\quad}c|r}
 \{1\}&1 &\{1,2\}&2\\
 \{2,3\}&1&\{2,3,4\}&2\\
 \{3,4,5\}&1&\{2,3,4,5\}&2\\
 \{1,4,5,6\}&2&\{3,4,5,6\}&1\\
 \{2,5,6,7\}&1&\{3,4,6,7,8\}&1\\
 \{2,4,5,7,8,9\}&1&&
\end{array}
\]
There are 19 symbols with maximum weight two. For an upper bound it suffices to verify closure starting with this displayed table: induction on tree height covers every possible positive pendant, and arbitrary trees use a last symbol after the nonpositive descendants are removed. In particular the tree bound follows. Keeping a higher weight at a fixed mask never obstructs any future use because every inequality on decorated intervals is a **lower** bound.

## 3. Contiguous intervals on a strand

After k internal positions record two masks L,R and an integer u. The masks are views from positions 0 and \(k+1\), respectively, with no mark at either of those terminals. Write u for the minimum of the weights of all suffixes, including the empty suffix. Thus u is zero or minus one. Start at \(k=0\) with empty masks and \(u=0\). To append a symbol \((A,w)\) require that R and A are compatible and \(u+w\ge-1\). Update to
\[
                   \big(L\cup(A+k+1),\ (R\cup A)+1,\
                                             \min(0,u+w)\big).
\]
All old marks reach the new symbol through its base, so the test of (1) is exact within this strand. Any newly completed interval ends at this position, so the suffix test is exactly what (2) needs. Every admissible system survives these transitions after the §2 reductions. The numbers of states at \(k=1,\ldots,20\) are
\[
 19,65,143,211,239,249,249,224,181,141,
                 103,66,39,25,16,8,3,2,1,0 .
\]
This proves the length bound. For a strand of length \(d=k+1\) keep the possible pairs \((L,R)\), forgetting u.

## 4. Combining branches

We use the full list of nonpowers up to twenty. For the alternative application in [the one-apex proof](degree_free_girth_density.md) we also check each sublist of lengths divisible by one fixed odd prime p in \(\{3,5,7,11,13,17,19\}\). For each list start at height zero with just the empty mask. Given the masks at the root of a height-\(j-1\) subtree, do the following.

* Attach a strand of any allowed length d at the near root, leading to that old subtree at the far root. With \((L,R)\) as in §3 and old root mask A require R compatible with A. The view from the new root is \(L\cup(A+d)\).
* Make two such choices independently. If their new masks are compatible, take their union for height j. This tests precisely the forbidden pairs in different branches.

At both stages one may discard any mask containing another available mask. Shrinking a mask preserves compatibility, and unions and shifts are monotone. Thus if a tree actually exists, some retained mask is contained in its root mask. This pruning is used only after the weights and interval tests are complete. The numbers of retained root masks, starting at height one and stopping upon first emptiness, are

| p | Counts |
|---|---|
| 3 | 8, 8, 4, 2, 0 |
| 5 | 6, 1, 0 |
| 7 | 5, 0 |
| 11 | 2, 0 |
| 13 | 2, 0 |
| 17 | 2, 0 |
| 19 | 0 |
| all nonpowers together | 8, 10, 9, 6, 0 |

This proves the binary tree assertion. In particular one cannot repeat the two branches of an allowed local arrangement indefinitely. The complete arithmetic is in [the script](check_apex_strand_tree.py) and [the receipt](check_apex_strand_tree.txt), reproducible with Python 3.10 or later. The finite tabulation is part of the proof; there is no proof-assistant verification.

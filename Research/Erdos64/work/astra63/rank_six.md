# A sharp binary bound at weights four and eight

30 December 2026 UTC. A local statement on **arbitrary** binary spaces, followed by a limitation at length 21 and a rigidity test for adjoining this extremal space. These arguments use Hamming weights of physical edges when applied to graphs.

## 1. Sharp bound

Every binary even-weight space of dimension at least six on at most 20 coordinates contains a word of weight four or eight. Thus every binary space of dimension at least seven on at most 20 coordinates has such a word, by passing to the kernel of the weight parity.

In a finite simple graph with no triangles such a word of the cycle space is a **single** square or octagon, or includes a square. In particular if the graph has girth at least five, a subgraph with at most 20 edges and cycle rank at least seven forces an octagon. For a bipartite subgraph the rank-six test already suffices. With triangles present, absence of squares and octagons forces an edge-disjoint triangle and pentagon in each qualifying subgraph. These conclusions hold in arbitrary maximum degree by partitioning an even set into simple cycles. An independent realization of every tested edge by a path of the same dyadic length gives the corresponding scaled test.

### Proof

Restrict to a six-space L and append permanent zeros up to length 20 if necessary. Suppose there is no weight four or eight. Put \(q(x)=|x|/2\bmod2\). Its alternating polar form is
\[
                B(x,y)=q(x+y)+q(x)+q(y)=|x\cap y|\bmod2 .
\]
Write R for the radical and \(2s\) for the rank. Call a vector singular if q vanishes. Every nonzero singular vector has weight at least 12. There cannot be a three-dimensional subspace of singular vectors. Its seven nonzero words would have total weight at least 84, whereas each coordinate is active at most four times, giving at most 80.

When \(s\le1\), the radical has dimension at least four, and q on R is linear, contradicting this observation. When \(s=2\) and q vanishes on R, the two-dimensional radical can be enlarged by a further singular vector. Indeed in any complementary four-space take a nonzero vector and an independent orthogonal one. Either one is singular or their sum is. When \(s=2\) and q is nonzero on R, choose two independent orthogonal vectors on the complementary four-space and adjoin them to R. This gives dimension four with B identically zero, so the kernel of the linear restriction of q again has dimension at least three.

It remains that \(s=3\). For each linear functional f on L put
\[
                   H(f)=\sum_{x\in L}(-1)^{q(x)+f(x)} .
\]
Its square equals 64, by writing the second summation variable as \(x+y\) and summing first over x. The inner sum vanishes unless \(B(x,y)\) vanishes identically in x, so only \(y=0\) contributes. Thus the number S of singular words including zero is 28 or 36. At any nonzero coordinate f the difference between its zero and one counts among them is \(H(f)/2=\pm4\). The number of ones is at most \((S+4)/2\), also valid at zero coordinates. This contradicts
\[
                      12(S-1)\le 20(S+4)/2
\]
for either choice of S. This proves the bound.

## 2. Exact threshold in both dimensions

Use the 21 edges of \(K_7\) as positions. Its binary **cut** space has dimension six and nonzero weights \(6,10,12\), all even. Adjoin the all-ones word for a seven-dimensional space A with nonzero weights
\[
                             6,9,10,11,12,15,21.
\]
Thus neither threshold can be extended to 21 coordinates. A is of length exactly three times its dimension, uses every coordinate and has distinct nonzero coordinate forms. It has no dyadic weight of any kind. This is a binary example, with no assertion that A is the entire cycle space of an ordinary graph. In particular the density relevant to a connected cubic graph of cycle rank r is \(3r-3\) edges, on the shorter side of this example.

## 3. Rigidity against extensions of the example

Call a word minimal if its support is nonempty and contains no smaller nonempty word of the space. For a full binary cycle space these are precisely the simple circuits.

Suppose a binary space C has some distinguished blocks of 21 coordinates such that the subspace of words supported on their union is **exactly** a direct sum of copies of A there. Project away the blocks. For any minimal word outside in this projected space write d for its weight, and k for the number of blocks on which its lift is in a nonzero coset modulo A. This number is well defined. Then

* If \(k\ge1,\ d\le2k+1\), C contains a minimal word of dyadic weight.
* For \(k=1,d=4\) the same holds except possibly at a coset represented by a single coordinate.
* In particular a space obtained by extending a direct sum of these blocks by **one** new independent word, with at most two new coordinates, necessarily has a minimal word of dyadic weight. This last statement includes extensions on the original coordinates.

The proof uses the finite menu verification below. For a coset \(y+A\), consider the weights of its supports containing no nonempty word of A. For the zero coset the menu is just zero. For a nonzero coset these are precisely the inclusion-minimal supports within that coset, since subtracting another word of the coset gives an A-word. Each independent choice from the menus in the distinguished blocks gives a **minimal** lift of the projected word. A smaller support in C would either project to zero, or project to the same word. In the latter case subtract it from the lift. In both cases this gives a nonzero word supported in the blocks inside the chosen support, which is impossible. For a one-dimensional extension supported entirely in the blocks, use the nontrivial coset of the old direct sum. The same argument applies with \(d=0\), since any smaller support outside the old space would be in that same coset.

For a single nonzero coset the menu shifted by d hits a power of two for each \(d=0,1,2,3\), also for \(d=4\) outside the specified exception. A sum of any two or any three nonzero menus contains a complete interval of the form \([a,2a+2k]\), with k the number of terms here. Any integer \(k\ge2\) is a sum of twos and threes, so the same interval conclusion follows for every such k by adding intervals. When \(d\le2k+1\), an interval \([a+d,2a+2k+d]\) reaches at least \(2(a+d)-1\) and therefore contains a power. If k is zero in the one-word extension and \(d=1,2\), that minimal support is itself dyadic.

### Finite verification of menus

The [checker](check_rank_six.py) and [receipt](check_rank_six.txt) enumerate all \(2^{21-7}=16384\) cosets by scanning supports in increasing binary order and marking their translates. For a support F, absence of a nonzero A-word inside F is equivalent to the graph of **omitted** edges being connected and nonbipartite. Disconnection allows a cut in F, and a bipartition allows a complement of a cut in F. Conversely either kind of word gives the indicated property of the omitted edges. The checker uses direct containment against all 127 nonempty words and independently checks the identity by traversing omitted edges.

There are twelve distinct nonzero menus. The exceptional menu at shift four is \(\{1,5,8,9,10,11,14\}\), occurring in exactly 21 cosets. These are exactly the single-coordinate cosets. The interval assertions use all unordered pairs and triples of menu types, with repetition. This is a finite computational component of §3. The threshold in §1 and sharpness in §2 are separate written proofs.

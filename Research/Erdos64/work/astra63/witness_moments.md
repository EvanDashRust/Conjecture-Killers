# A moment bound for power-sized even supports

Use the hypotheses and notation of [dyadic support](dyadic_support.md#prescribing-intersections-and-generating-every-even-length-word). In particular p is a power of two at least two. The binary space L consists of even edge sets whose **cardinality** is even. The bilinear form B is intersection parity, alternating on L. Use the weight cap below \(3p\) whenever identifying nonzero multiples of p with sizes p and \(2p\). The moment calculation itself works without that cap.

## Counting in an affine fiber

Take a nonempty affine subspace F of L of dimension m. In its direction space choose a nondegenerate subspace W of even dimension \(2q\ge p-2\). Set
\[
                    h=q-(p-2)/2 .
\]
The number of members of F having cardinality divisible by p, **including zero if in F**, is at least
\[
      2^{m-2q}
       \left(2^h\binom qh+2\sum_{j=0}^{h-1}2^j\binom qj\right).       \tag{1}
\]
For s consistent affine binary tests on L one has \(m\ge\dim L-s\), and any \(2q\le\operatorname{rank}(B)-2s\) in this range is allowed by the restriction argument of the cited proof. For \(h=0\) this recovers one per coset. At \(h=1\) the factor in parentheses is \(p+2\). In particular at rank at least p there are at least
\[
                         (p+2)2^{\dim L-p}-1
\]
nonempty witnesses in L. The rank here is that of B.

It suffices to count on each coset \(a+W\) separately. Choose symplectic coordinates on W, ordered into q pairs with B equal to one on mates and zero on all other basis pairs. Let X be the points of this coordinate cube whose translates have weight divisible by p. All following sums of bits are in the binary field. For a coordinate set I write \(x^I=\prod_{i\in I}x_i\). Then
\[
 \sum_{x\in X} x^I =
 \begin{cases}
 0,& |I|<2h,\\
 1,& |I|=2h\text{ and I is a union of entire pairs},\\
 0,& |I|=2h\text{ otherwise}.
 \end{cases}                                                       \tag{2}
\]
Indeed this is the parity of X on the face fixing the I bits to one. With more than \(p-2\) free coordinates the indicator of degree at most \(p-2\) from [the affine formula](dyadic_support.md#prescribing-intersections-and-generating-every-even-length-word) sums to zero. With exactly \(p-2\) free coordinates the sum is the determinant of B on their span. This is one just when no pair has been split. This proof also handles \(p=2\).

Here is a stronger matrix form of (1). For \(0\le j\le h\), let \(r_j\) be the binary rank of the zero-one matrix with rows the j-subsets I of the \(2q\) coordinates, columns the \((2h-j)\)-subsets J, and ones at precisely
\[
                  I\cap J=\varnothing,\qquad
                  I\cup J\text{ a union of whole pairs}.
\]
Then the factor in parentheses in (1) can be replaced by
\[
                          r_h+2\sum_{j<h}r_j.                       \tag{3}
\]

To prove this, select a basis of rows for each j. Evaluate each selected monomial \(x^I\) on X as a vector of length \(|X|\). All these vectors together are independent. In a putative relation take the largest degree j actually present and take inner products with the evaluations of every monomial of degree \(2h-j\). Lower degrees vanish by (2). The rest give just the designated independent rows, since repeated bits reduce the degree, a contradiction. The span from degrees strictly below h is orthogonal to the entire selected span by (2). Their dimensions therefore sum to at most \(|X|\) in the ordinary nondegenerate dot product on binary vectors. This proves (3).

Finally \(r_j\ge2^j\binom qj\). Take all rows picking j distinct pairs and one position in each. For any such row use a column consisting of its j mates plus \(h-j\) entire other pairs. This column detects just the given row, since the missing mates must be supplied by any successful j-subset. This proves (1). The stronger (3) gives for instance 28 per six-dimensional nondegenerate coset at \(p=4\), compared with 26 from (1).

## A 2-connected cubic bipartite obstruction at every large scale

Even this increased supply and the spanning property do not force a simple cycle at either of the two tested sizes. For **every** power \(p\ge16\) put \(t=\lfloor(p-1)/6\rfloor\). Take two vertices a,b and three disjoint branches between them. In each branch use t copies of \(K_{3,3}\) minus one edge. Call the two ends of that missing edge the sockets. Join the exit socket of one block to the entry socket of the next by one edge. Join a and b to the two free sockets by one edge each. No other identifications or edges are used.

The resulting graph is simple, cubic and bipartite, since the two sockets of a block are on opposite sides and each branch changes sides. It is 2-connected. Deleting an outer vertex leaves all branches attached to the other. Deleting a block vertex leaves the rest of that block connected, and at least one of its sockets remains. The unaffected branches still connect a to b and thus join all remaining pieces. The order and cycle rank are
\[
                     n=18t+2,\qquad r=9t+2 .
\]
Since \(p=6t+2\) or \(6t+4\), we have \(p\le r<2p\) and \(n<3p\). No trimming is needed. Local cycles have length four or six. A cycle leaving a block must traverse two entire branches, each of cost from \(4t+1\) through \(6t+1\) in steps of two. In particular
\[
                        p<8t+2\le |C|\le12t+2<2p
\]
for every such cycle. Thus the only simple dyadic cycles in the entire graph are its **local squares**.

Here L is the full cycle space. Its alternating rank is exactly
\[
                              \rho=6t+4\ge p.
\]
In one block the local three-dimensional cycle space has rank two. For example two squares, one through each socket and sharing one edge, have pairing one. The middle \(K_{2,2}\) square is a cut in the block, separating each socket together with its two neighbors from the other three vertices. It is the nonzero radical generator. Every socket traversal therefore meets it oddly. The \(3t\) local spaces are mutually orthogonal. Add two through cycles using respectively branches 1 and 2, and 2 and 3. They pair independently with the middle squares in one block each of branches 1 and 3. More explicitly, split off the local nondegenerate planes and subtract their components from the through cycles. The latter still pair by the identity matrix with those two radical generators, giving four additional nondegenerate dimensions. Adding only two vectors cannot increase rank by more than four. This proves the rank claim and independence. By [the spanning assertion](dyadic_support.md#prescribing-intersections-and-generating-every-even-length-word), the power witnesses of orders p and \(2p\) span all r dimensions.

For a direct count put
\[
         A(z)=1+5z^4+2z^6,\qquad B(z)=4z^3+4z^5.
\]
These count local even words, and words odd exactly at the two sockets, respectively. In the latter case an open path has at least four vertices, leaving no room for a disjoint cycle. Each connector has one common selection bit along its branch, by summing the local parity equations, and exactly zero or two branches have that bit set. Hence the ordinary enumerator is
\[
                  A(z)^{3t}+3z^{2t+2}B(z)^{2t}A(z)^t .
\]
At \(p=16\) we have \(n=38,\ r=20,\ \rho=16\), with 10,575 witnesses of weight sixteen and 190,320 of weight thirty-two. None is a single circuit. The example has 2-vertex cuts and contains squares. It neither rules out the conjecture nor tests a hypothesis excluding all smaller physical powers.

[Independent checker](check_witness_moments.py) · [receipt](check_witness_moments.txt). The finite tests inspect 5,718 moment values, compute the exact block polynomials and check connectivity, ranks and counts at four scales. The 38-site trial also constructs twenty independent words of the two specified weights.

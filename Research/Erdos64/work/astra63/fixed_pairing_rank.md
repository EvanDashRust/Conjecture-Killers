# A linear chain of switch changes keeping one outside pairing

31 December 2026 UTC. This is a finite circuit result with no comparison or forbidden-length hypothesis. When a collection of two-pairing switches has high binary rank, it gives a **linear number of nested connected states with the same pairing of a bounded number of outer strands**. At most four switches change at a time. The common pairing need not be the original one. This last flexibility matters for the all-ones blocks.

## 1. Statement

Use a single reference circuit as in [the circuit count](turn_switches.md#circuit-count-from-a-binary-matrix). There are binary switches, each visited twice. Changing a switch means using one fixed other pairing of its four ports. Let A be the binary circuit matrix and r its rank. Thus a set S of switches in the changed state gives one circuit exactly when \(A[S]\) is nonsingular. The empty selection is allowed.

Designate h disjoint nonempty outside strands of the reference tour carrying no switch visits, \(h\ge1\). A point in the interior of each is enough. Upon cutting them, a connected selection of switches pairs the \(2h\) named ports by paths, with no additional closed component. Set
\[
                             f=2(1+\tbinom h2).
\]
There are sets
\[
                       S_0\subsetneq S_1\subsetneq\cdots
                                  \subsetneq S_l
\]
giving one circuit and **the same port pairing** at every step, with
\[
              l\ge r/(16f^2)-1,\qquad |S_{i+1}-S_i|\le4.        \tag{1}
\]

For positive savings per switch at most H this supplies a list of prices in one boundary pairing of successive gaps at most \(4H\), and diameter at least l times the minimum saving. A negative sign throughout works by reversing price order. The theorem is about the selected transitions alone. To infer physical cycles the corresponding supports must still be mutually private, and each pairing must be realized by disjoint paths within its support.

## 2. Recording the outside connections

Use extra **test** switches on the outside strands, only in the abstract circuit calculation. Order the reference strand 0 in a fixed direction and any other strand in an arbitrary fixed direction. For each other strand x introduce two tests, each with one visit on strand 0 and one on x. Keep all first tests before all second tests along 0 in the designated direction, and keep every visit distinct. At each test permit, as its other state, one fixed nonoriginal pairing such as joining the two designated starts to one another and the two designated ends to one another. Make subdivisions of abstract edges as necessary. Consecutive visits causing a loop are harmless by a degree-two subdivision. No lengths are ascribed to any test.

Given an ordinary connected state, all tests unchanged, the principal circuit matrix on the tests determines the pairing of outside ports. Orient this tour in the designated direction on 0.

* The diagonal of a test for x determines the direction at x relative to 0. Joining the designated starts and joining the designated ends pairs incoming with incoming and outgoing with outgoing exactly when the two directions agree with their designations.
* The off-diagonal between the first test for x and the second for a different y is one precisely when x comes before y upon departure from strand 0. The order of the two visits on 0 is known. Thus these entries tell the entire oriented order of the strands. The exit of one is joined to the entrance of the next. This also handles \(h=1,2\) with the unnecessary comparisons omitted.

Write the initial extended symmetric matrix as
\[
                      \begin{pmatrix}A&B\\ B^\top&D\end{pmatrix}.
\]
After switching a nonsingular principal set S, freeze it. For the remaining switches, including all tests, the new circuit matrix is the Schur complement on S. Indeed the determinant identity gives all indicators of connected selections in the new reference circuit. Over the binary field those on one and two indices already determine the symmetric matrix, since a two-site determinant is the product of the diagonals plus the off-diagonal entry.

Consequently it is enough to find a chain on which
\[
                        B_S^\top A[S]^{-1}B_S                  \tag{2}
\]
is constant, where \(B_S\) uses the rows of S. In every new reference word, the rows of the updated B take at most \(1+\binom h2\) values. The two visits of an ordinary switch fall into the h gaps between outside strands. Their unordered pair of distinct gaps determines which tests alternate with them. Two visits within one gap give the zero row. This assertion concerns the **current** gaps, even if their original portions have been reversed.

## 3. Removing immediate changes

In the current reference, give each ordinary index the colour consisting of its row of B and its diagonal entry. There are at most f colours.

If two members of one colour with diagonal one have zero mutual entry, switch them together. Their matrix is the identity. If two of one colour with diagonal zero have entry one, also switch them together, using the nonsingular two-site alternating matrix. In both cases (2) vanishes by equality of the two rows. Freeze them and repeat, updating the whole matrix. These are nested changes with constant test matrix. Each step reduces the ordinary rank by exactly two by Schur elimination.

If at least \(r/4\) such steps occur we are done. Otherwise stop at the first state allowing neither move. The remaining ordinary rank is at least \(r/2\). The square block of each colour is now identically zero or identically one according to its diagonal. The sum of their ranks is at most f. We may assume \(r\ge4f\), the other case of (1) being immediate. By subadditivity of rank over the remaining rectangular blocks, there are two distinct colours X,Y whose mixed matrix M has rank
\[
                               p\ge r/(4f^2).
\]
We need only a chain among these two colours **after** the frozen changes. The resulting constant test matrix may differ from that of the frozen state. The initial changes are included in every set of this new chain.

## 4. A nonzero diagonal colour

If possible let X have diagonal one. Write \({\bf1}\) for an all-ones column and J for an all-ones matrix of the required size. Keep \(p-1\) independent columns of M such that appending \({\bf1}\) yields rank p. This is possible by extending the nonzero vector \({\bf1}\) using columns of M. Restrict to p rows making this augmented matrix invertible. We have a rectangular submatrix F of size \(k+1\) by k, initially \(k=p-1\), with \([F,{\bf1}]\) invertible. As long as k is positive, delete one F column and one row preserving this property, by determinant expansion on that column.

At each stage the principal matrix on the selected indices is
\[
                          \begin{pmatrix}J&F\\ F^\top&bJ\end{pmatrix},
                \qquad b\in\{0,1\}.
\]
For right side \((u{\bf1},v{\bf1})\), the first equation forces the Y coordinates of the solution to be zero and the X sum to equal u. The second equation then determines the X coordinates uniquely together with that sum. This includes trivial kernel at zero right side, and when \(k=0\) it is just a singleton. Thus the inverse, summed over each of the four rectangular parts, gives the two-by-two matrix with one in the XX position and zero elsewhere (use zero for empty sums). As B is constant on each colour, (2) is constant. Read in increasing order, this gives \(p-1\) steps of size two.

## 5. Two zero diagonal colours

Choose a nonsingular p by p submatrix F of M. Now the principal matrix has zero diagonal blocks and opposite blocks \(F,F^\top\). Invertibility follows from F, and the only datum needed for (2) is
\[
                                q={\bf1}^\top F^{-1}{\bf1}.
\]
We give a decreasing chain of nonsingular square submatrices with q unchanged, deleting one or two rows and as many columns each step until the order is at most one. Reverse it, obtaining at least \((p-1)/2\) steps of size at most four.

Write \(U=F^{-1}\). A row set I and column set J can be deleted from F leaving a nonsingular matrix exactly when \(U[J,I]\) is nonsingular, for equal set sizes. The new inverse is the Schur complement on that submatrix of U (permute rows and columns separately). Consequently the change in q equals
\[
              ({\bf1}^\top U)_I\, U[J,I]^{-1}\,(U{\bf1})_J .
\]
For example the formula follows by subtracting \(U[:,I]U[J,I]^{-1}U[J,:]\) from U. The selected rows and columns become zero and the remaining entries are the new inverse.

If any row or column of U has even sum, take any one in that row or column as a single pivot. The change vanishes. Otherwise all rows and columns have odd sum. With order at least two, two rows have the same number of ones, since there are fewer possible odd weights than rows. They are distinct. Take a column of each difference direction, giving a two-by-two permutation matrix at the intersection. The change again vanishes, since its inverse has even total. This proves the chain assertion and (1).

[Controls](check_fixed_pairing_rank.py) check all 20,335 nonsingular binary square matrices of orders one through four for the last step, with additional larger samples. They also test mixed blocks and the actual external pairings on 600 rings. The [receipt](check_fixed_pairing_rank.txt) concerns local algebra and topology. Two independent reviews checked the probe order, the mixed blocks and the parity-preserving deletion. The full result is a written argument.

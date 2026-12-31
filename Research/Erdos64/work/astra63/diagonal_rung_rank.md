# Rung selections from arbitrary low-rank diagonals

31 December 2026 UTC. This is a finite algebraic criterion for [the two ordered rails](complementary_rungs.md). It applies to general binary adjacency matrices as well. There is no prescribed endpoint, price or degree assumption in the linear algebra. In the rail application both of the complementary traversal tests are obtained. The bound is useful for rank up to a fixed fraction strictly below two thirds, including on an induced subset. It does not bound the minimum diagonal rank in general.

## 1. The selection theorem

Let A be the adjacency matrix of an arbitrary graph on n vertices. All arithmetic except sizes is over the binary field. Write
\[
       H_S=I+A[S]+\operatorname{diag}(A[S]\mathbf1)
\]
for any induced set S. Take any diagonal completion \(B=A+\operatorname{diag}(t)\), of rank r. Let L be any list of c linear homogeneous conditions on the indicator of S. There is a subset S with
\[
                 |S|\ \ge\ n-r-c-\lfloor r/2\rfloor,\qquad
                L\mathbf1_S=0,\qquad \det H_S=1.                 \tag{1}
\]
Here S may be empty when the count is nonpositive. One can replace \(n-r-c\) by \(\dim(\ker B\cap\ker L)\). In the rung problem take the inversion graph of the two orders. Imposing just even size costs at most one, and the [matching factorization](complementary_rungs.md#2-a-factorization) gives both the P-end and Q-end traversals separately.

### Proof

Restrict the selector x to \(V=\ker B\cap\ker L\). For the support S of x, \(A[S]\mathbf1=t|_S\), so \(H_S=I+B[S]\). Write X for the diagonal matrix of x and \(B=U J U^{\mathsf T}\) with U of full column rank r and J symmetric invertible. For example take U a basis of the image, then \(J=W B W^{\mathsf T}\) for a left inverse W of U. The identity follows by applying the projector UW on both sides of B, and its rank gives invertibility. On V one has \(U^{\mathsf T}x=0\).

Sylvester's determinant identity, or block elimination on the two identity blocks, gives
\[
        \det H_S=\det(I+BX)=
            \det J\ \det(J^{-1}+U^{\mathsf T}XU).
\]
The first equality follows by expanding at the identity columns outside S. The second determinant on the right is symmetric with **constant diagonal** on V: the j-th diagonal of the update is \(\sum_i U_{ij}^2x_i=0\). Its other entries are affine in x. In the determinant expansion terms from noninvolutions cancel with the terms for their inverses. Each transposition contributes a squared entry, which equals the entry on Boolean coordinates. Thus the displayed function has multilinear degree at most \(\lfloor r/2\rfloor\) in any linear coordinates on V, including the case \(r=0\).

Take free coordinates on \(\dim V\) actual indices, possible by row reduction. The determinant function is nonzero since it is one at zero. Replace each free variable y by \(1+y'\), and choose a nonzero monomial of least degree. Set its variables to one, the others to zero. Only that monomial contributes, so the original coordinates are one except possibly on at most \(\lfloor r/2\rfloor\) of the chosen indices. This proves (1).

## 2. A direct incidence version

Suppose a current path contains disjoint top blocks wholly in their original internal orders or their reversals. There are disjoint unused bottom blocks, missing the path, and n private rungs between the two lists with distinct contacts. Their interiors miss the path and the blocks. Read the top list in the current order along the path. Order the bottom blocks arbitrarily, using each block's own order or its reverse. In (1) require an even selection within **each** top and bottom block, with at most p conditions when there are p blocks altogether.

If the bound \(n-r-p-\lfloor r/2\rfloor\) is positive, a nonempty selection is possible. In every top block remove the open subintervals between the first two selected contacts, the next two and so on. In every bottom block use exactly the subintervals prescribed by the same pairing there. Insert all selected rungs. The P-end test ensures a single path between the original ends. Indeed uncut sections connect top blocks in the current order, while no matching ever needs to go from one bottom block to another. This keeps all portions outside the affected blocks and uses either zero or at least two rungs at each affected block. All intervals used for the actual turns are disjoint. No order of unvisited bottom blocks is needed for the physical assembly.

A more precise form uses \(V=\ker B\cap\ker L\) and changes the arbitrary order of whole top or bottom blocks when testing the rank alone. Inversions caused by permuting whole blocks add all-ones rectangles between these blocks. These matrices annihilate \(\ker L\). The dimensions of V are thus unchanged, though r in (1) need not be. The actual activation needs the determinant in the actual top order. To use a reordered rank one can instead apply the next refinement directly.

## 3. Loss measured on the constrained domain

Suppose \(B-C=L^{\mathsf T}D L\), where C is the symmetric comparison matrix on a different block order. The desired determinant still involves \(B[S]\), and the second determinant above can involve the extra rows of L. Here are two rank savings. Take any full column basis U for the image of B as before. Put
\[
                         R=\operatorname{span}\{U_{i,*}: i\in T\},
             \quad T=\{i:\exists x\in V,\ x_i=1\}.
\]
One can replace \(\lfloor r/2\rfloor\) in the proof by \(\lfloor\dim R/2\rfloor\). Indeed after changing the basis all entries of the update outside the first \(\dim R\) rows and columns are zero. Only transpositions entirely in this range can cost one degree.

Also \(r\le\operatorname{rank} C+\operatorname{rank} L\). In particular this gives a charge of at most half the number of block constraints, rounded up, beyond the reordered rank loss when passing back to the original order. If only one line's blocks are reordered, one can also use \(\operatorname{rank} C\) itself as a bound on the degree. To see this let W be the span of the indicators of the blocks on that line. Then \(\operatorname{im} B\subseteq\operatorname{im} C+W\). Choose the columns of U to start with a basis for \(W\cap\operatorname{im} B\). The remaining columns number at most \(\operatorname{rank} C\). The update has an identically zero square block on the initial columns because the blocks are disjoint and x meets each evenly. Each degree-contributing transposition therefore touches a remaining column. These comparisons do not replace the determinant of the actual order by one on the new order.


[The checker](check_diagonal_rung_rank.py) and [its receipt](check_diagonal_rung_rank.txt) enumerate the Boolean degrees for all adjacency matrices and diagonal choices through five vertices. Further sampled permutation tests check parity constraints and both matching traversals. They do not certify the open unrestricted selection problem.

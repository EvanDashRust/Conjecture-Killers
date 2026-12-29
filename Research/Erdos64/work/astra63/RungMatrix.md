# A sufficient matrix test for arbitrary rungs

29 December 2026 UTC. This concerns the exact [two-rail setting](permutation_rungs.md), with arbitrary order and arbitrary lengths. It is a sufficient certificate, not a count of all successful selections.

Order the chosen rungs by the first rail \(P\) and independently by the second \(Q\). Form a graph on these rungs with an edge when the two orders disagree on a pair. Work throughout over \(\mathbb F_2\). Let \(A\) be its adjacency matrix, \(D=\operatorname{diag}(A\mathbf1)\), and \(H=I+A+D\).

**Test.** If the number \(n\) of chosen rungs is positive and even, and \(H\) is nonsingular, then a simple path through all of them joins the two ends of \(P\). It need not use any unchosen rung.

**Proof.** Match the chosen rungs consecutively in \(Q\) order starting with the first two. In \(P\) order use pairs \(2,3\), \(4,5\), and so on, closing with the last and first formally by the two end segments and one new edge. Each pairing is physically supported by mutually disjoint segments. A single alternating circuit in the union of the two matchings gives the desired path after removing the new edge.

Let \(x\) be any binary vector constant on each component of this union. For an order \(T\) let \(L_T\) send a vector to its strict prefix sums in that order. In \(Q\) order every complete pair cancels, hence
\[
 (L_Q+\operatorname{diag}(L_Q\mathbf1))x=0.
\]
In \(P\) order the first entry starts unpaired and the even-position entry pairs with the next one. Writing \(a\) for the value at the first rung,
\[
 (I+L_P+\operatorname{diag}(L_P\mathbf1))x=a\mathbf1.
\]
Since \(L_P+L_Q=A\), we obtain \(Hx=a\mathbf1\). Also \(H\mathbf1=\mathbf1\). Nonsingularity forces \(x=a\mathbf1\), so the union is connected.

## A complementary low-rank case

Now begin with **any** number \(N\) of rungs and let \(H\) be formed on all of them, of rank \(r\). There is an even selection of at least \(N-12r-2\) rungs passing the test if this lower bound is positive. More precisely one may discard a single representative per odd multiplicity class of identical columns of \(H\).

For a selected set \(S\) consisting of pairs of identical columns, put \(B=H[S,S]\). Symmetry gives identical rows in these pairs as well. Consequently \(B\mathbf1=0\) and \(B^2=0\), by summing in pairs. The test matrix recomputed on \(S\) is \(I+B\), since it must have the same off-diagonal as \(B\) and row sums one. Its square is the identity. This step **recomputes** all degrees on the selected set.

To count column types let \(\partial_T\) take consecutive differences in order \(T\), omitting wraparound. The matrix \(\partial_P H\partial_Q^{\mathsf T}\) has at most six nonzero entries per column. Indeed the sum of rows at two consecutive \(Q\)-positions, viewed in \(P\) order, is the indicator of an interval with possible changes at the two individual positions. This follows immediately by writing \(H=L_P+L_Q+I+D\). Its consecutive differences have at most six nonzero entries. By symmetry this describes the columns in question. A basis of at most \(r\) columns covers every nonzero row of the differenced matrix. Thus except at at most \(6r\) adjacent pairs in \(P\) order, the adjacent rows of \(H\) agree up to adding the all-ones vector. There are at most \(6r+1\) runs and at most \(12r+2\) different rows. Symmetry gives the same bound on columns.

This handles low rank, full rank, and restrictions that pass after a small number of omissions. Intermediate rank and singular high rank remain open by this method. No density bound for the full permutation problem follows from these criteria alone.

[Finite replay](check_interior_contacts.py) checks all permutations of even size through eight against direct pairing traversal, and checks the equal-column construction. [Receipt](check_interior_contacts.txt).

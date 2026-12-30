# Symmetric binary cycle tests need almost full degree

30 December 2026 UTC. Finite negative result for a graph-independent polynomial strategy. The proof uses cycle lengths near a common dyadic and the determinant of a matrix that is close, in its low-degree coefficients, to a matrix of rank one. It is independent of all minimum orders.

## 1. The obstruction

Use one binary variable per possible edge on n sites. Suppose a polynomial over a field of characteristic two is invariant on Boolean inputs under all permutations of the **vertices**. It is to be 1 on the empty support and 0 on every nonempty support that consists of vertex-disjoint cycles of nondyadic lengths plus possible isolated sites. Write D for its degree.

Let N be a power of two and take k distinct integer offsets \(a_1,\ldots,a_k\) with span \(s=\max a_i-\min a_i<N/2\), \(k\ge2\), \(N\ge8\), \(kN\le n\). In this note alone N is a numerical power and has no minimum-order meaning. Then
\[
                         D\ge(k-1)N-s.                          \tag{1}
\]
It suffices to demand the zero evaluations only when **every** cycle length is among the numbers \(N+a_i-a_j\), \(i\ne j\). They are strictly between \(N/2\) and \(2N\), and differ from N. In particular we may restrict to unions of **even** cycles of large girth by using even offsets.

For large n, let N be the least power at least \(2\sqrt n\), put \(k=\lfloor n/N\rfloor\), and use \(a_i=2i\). Then \(s<N/2\), all the tested lengths exceed \(\sqrt n\) and
\[
                     D>n-2N-s>n-9\sqrt n.
\]
The degree scale is sharp up to this lower-order error, since the empty-support indicator on unions of cycles is given by the sum of all squarefree edge monomials of degree at most n. Indeed every nonempty such support has at most n edges and it has an even number of subsets.

## 2. Encoding all low-degree orbit sums

Replace every positive exponent in an edge monomial by one. The resulting multilinear polynomial is unique on Boolean inputs by evaluation on subsets in increasing size. Its coefficients must therefore be constant on vertex-permutation orbits. No group averaging is used.

On a union of cycles, an edge subset is a union of nonempty paths and whole cycles, up to isolated vertices. The lengths of these components and n determine its orbit. Count a subset of e edges with monomial
\[
                    u^e\prod_{\rm paths} y_{\ell}
                              \prod_{\rm cycles} z_{\ell}.
\]
Use indeterminates \(y_1,\ldots,y_n,z_3,\ldots,z_n\), set \(y_0=1\), and take coefficients modulo two. Let \(F_\ell\) be the sum of these monomials over all subsets of the edges of **one fixed** cycle of length \(\ell\). A product of these series encodes all orbit evaluations on the corresponding disjoint union. In particular the coefficient counts subsets, with no choice of isomorphism for a given subset. Isolates require no variable.

There is a **single** power series \(\alpha=1+O(u)\) such that
\[
                   F_\ell=\alpha^\ell+O(u^\ell)
                         \qquad (3\le\ell\le n).               \tag{2}
\]
All series are over the polynomial ring in y and z. The order symbols denote divisibility by the stated powers.

To prove this take the matrix T on states \(0,\ldots,n\), with transition \(j\to0\) of weight \(y_j\) and \(j\to j+1\) of weight u for \(j<n\). All other entries are zero. A nonfull subset has a unique cyclic state sequence with a fixed origin on the labeled cycle. A chosen edge raises the run length, and a missing edge closes its preceding run and resets the state. A closed walk cannot consist entirely of increasing transitions. Consequently
\[
                    F_\ell=\operatorname{tr}(T^\ell)+u^\ell z_\ell .
\]

Choose \(\alpha\) uniquely by
\[
                    \alpha=1+\sum_{j=1}^n u^j y_j\alpha^{-j}.
\]
Each successive coefficient is determined by the previous ones. A right eigenvector v of T with eigenvalue \(\alpha\) has \(v_0=1\) and \(v_j=(y_j+u v_{j+1})/\alpha\) for \(j=n,\ldots,1\), starting at \(v_{n+1}=0\). The defining equation is exactly its row-zero condition. The columns \(v,e_1,\ldots,e_n\) form a basis. In this basis T is block upper triangular with first block \(\alpha\) and all entries of the remaining diagonal block divisible by u, since \(T e_j\) is divisible by u for \(j\ge1\). Taking the trace of its \(\ell\)-th power proves (2).

## 3. A cancellation in all orbit counts

Form a matrix B with diagonal 1 and \(B_{ij}=F_{N+a_i-a_j}\) for \(i\ne j\). Its determinant is a sum over permutations, each giving one support. Fixed indices give no cycle. For the moved indices take one disjoint cycle of length \(N+a_i-a_{\pi(i)}\) apiece. The offsets telescope on the moved indices, so the sum of their lengths is at most kN. Pad to n sites. Only the identity permutation gives the empty support.

Write \(B_{ij}=\alpha^N\alpha^{a_i}\alpha^{-a_j}+E_{ij}\). By (2) each error is divisible by \(u^{N+a_i-a_j}\), **also on the diagonal** since \(\alpha^N=1+O(u^N)\) by Frobenius. In the row expansion of the determinant two or more rows from the separated first term give zero by proportionality. With all error rows the order is at least kN by telescoping. With a single separated row i, in column j, the other rows of that permutation have total order at least
\[
                       (k-1)N-a_i+a_j\ \ge\ (k-1)N-s .
\]
Thus every orbit count in degree below (1) sums to zero over this family. So does the evaluation of any invariant polynomial of that degree. The required evaluations sum to one, proving (1).

For arithmetic offsets \(a_i=ri\) equality holds for the lowest order of the determinant. The coefficient on \((u^{N-r}z_{N-r})^{k-1}\) is one. The only way to choose \(k-1\) complete cycles of length \(N-r\) is to use every arrow \(i\to i+1\) for \(1\le i<k\). The remaining arrow is forced, and its edge set in the probe is empty.

## 4. Relevance to a cubic counterexample

For a connected cubic host on n sites the binary cycle space has dimension \(n/2+1\). Each word is a union of vertex-disjoint simple cycles. If a separator of degree below this dimension worked on all such nondyadic supports, restriction to that linear space would give a contradiction by summing over the space. Every monomial in free coordinates would omit a coordinate and sum to zero, while only the empty word could contribute in a counterexample. Formula (1) rules out the proposed universal vertex-invariant separator for large n, even when only long even nonempty components need be handled.

The supports in the determinant need not be subgraphs of a **common cubic graph**. Host-dependent coefficients, nonsymmetric polynomials, degree reduction upon substitution and tests charging several supports jointly remain open possibilities. Compare [the edge-local obstruction](local_trace_barrier.md), which uses different hypotheses. This construction is a limitation of a proof strategy and supplies no counterexample.

The [checker](check_symmetric_degree.py) and [receipt](check_symmetric_degree.txt) use direct subset shapes and determinant expansion at small sizes. The finite proof itself requires no enumeration.

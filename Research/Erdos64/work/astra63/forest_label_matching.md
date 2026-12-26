# A stricter bound on repeated labels of forest columns

Use exactly the forest hypotheses and dimensions \(u,v\) of [the double-cover label inequality](double_cover.md#an-inequality-for-columns-inducing-a-forest). The ambient graph for the role test is subcubic and dyadic-free. The comparison is the **two-defect** test at the stated order, or its degree-sum replacement inside a two-defect rank minimum. Write T for the forest induced by the selected columns U. In the private-row extension keep the same physical T, add the private-row count to v in the final inequality, and disallow a deficient column on a path witnessing equal labels.

For a tree H write \(n_H=|V(H)|\). There is a computable bound \(d(T)\) on the number of repeated pairs with
\[
  1+v-d(T)\le 2^{v-u},\qquad
  d(T)\le \sum_{H\text{ component of }T,\ \operatorname{diam} H\ge3}
                \left(\lfloor n_H/2\rfloor-1\right).             \tag{1}
\]
This removes at least one potential duplicate pair per long component from the earlier bound, often more. This deduction uses the original column independence and distance argument. The refinement itself is elementary.

## Testing the side branches

If physical rows i,j have equal labels, there is a selection S of columns whose sum is their pair. By [the forest argument](double_cover.md#an-inequality-for-columns-inducing-a-forest), \(T[S]\) consists of the entire i,j path P and isolated vertices, and \(|E(P)|\ge3\). In particular every neighbor just off P is *unselected*. On the physical forest the indicator vector satisfies
\[
                        A_T{\bf 1}_S=e_i+e_j
\]
over the binary field. The coordinates of U with no neighbor in U give zero rows here. When private rows have been added, none can be one of the repeated labels or be used by the selection.

For every directed edge \(a\to b\) of T define a bit by
\[
           m(a,b)=1
          \quad\Longleftrightarrow\quad
           m(b,c)=0 \text{ for all }c\in N_T(b)-\{a\}.           \tag{2}
\]
This recursion terminates at leaves. The bit equals one precisely when the kernel of the adjacency matrix of the b-side of that edge contains a vector nonzero at b. Indeed prescribe that value to be one. In each child branch with root c we must solve \(A z=e_c\). By symmetry this is possible exactly when every kernel vector vanishes at c. Moreover any solution satisfies \(z_c=z^\mathsf T A z=0\), since the adjacency form is alternating. The equation at b is therefore automatic. Induction proves the interpretation.

For \(a\in P\) and \(b\notin P\) adjacent, restricting the selection to the b-side gives \(A z=e_b\) since a is selected and neither odd row is in that branch. Consequently
\[
               m(a,b)=0 \quad(a\in P,\ b\notin P).              \tag{3}
\]
This test is exact for the internal forest equations. Conversely set the path bits to one and use any such solution in each outside branch. Every neighbor of P outside it has bit zero. The remaining selected vertices are independent, since their induced forest would otherwise have a leaf with odd selected degree. This converse omits the other physical rows, so (3) alone does not certify equality of the two labels.

Form the eligibility graph on U by retaining pairs at tree distance at least three satisfying (3). In the private-row version we can additionally remove pairs whose paths contain a deficient column. Set \(d(T)\) equal to the maximum matching number of this graph. Equal-label pairs give a matching by the median argument. Counting the resulting distinct nonzero binary labels gives the first inequality in (1).

## An upper bound without a matching calculation

Let \(V_s\) consist of the vertices having exactly s outgoing bits equal to one. On a path \(x_0,\ldots,x_l\) satisfying (3), the bit \(m(x_i,x_{i+1})\) equals one just when \(l-i\) is odd, and \(m(x_i,x_{i-1})\) just when i is odd. This follows directly from the two ends by (2).

* **Odd distances.** All path vertices lie in \(V_1\). A vertex of \(V_1\) points to a vertex pointing back, since the two recursions exclude every other outgoing bit at either end. The resulting edges give a perfect matching of the forest induced by \(V_1\). Eligible odd paths alternate on and off that matching, beginning and ending on it. In one component H of this forest, contract the matched pairs, and orient every remaining edge from its white end to its black end in the original bipartition. Read an eligible pair from its black endpoint to its white one. Its path gives a directed path of positive length in the contracted tree. Thus the chosen matching of eligible pairs gives arcs between distinct contracted sites in the transitive closure of this directed tree. Each contracted site has at most one outgoing and at most one incoming arc because the original endpoints were disjoint. No directed cycle is possible. This pays at most \(|H|/2-1\) pairs.
* **Even distances.** The path vertices alternate between \(V_0\) and \(V_2\), with both ends in \(V_0\). For each site of \(V_2\), join its two outgoing neighbors, both in \(V_0\) by (2). This gives a simple forest Q on \(V_0\), since each such edge has its own distinct middle site in T. The endpoints of an eligible even path are in one component of Q and at distance at least two there. A component of order s can pay at most \(\lfloor s/2\rfloor\) pairs and pays none for \(s\le2\).

Sum these two bounds separately in each original tree. If the first part has a nonempty component, two original vertices' worth has already been saved there. If an even pair occurs, its Q component consumes at least two different \(V_2\) sites which cannot be endpoints of either kind of pair. With neither kind the bound is immediate. This proves the second inequality of (1).

## Controls and limitations

[The independent check](check_cover_audit.py) compares (3) with literal binary selections on the 201 unlabelled trees through ten vertices, over 140,229 nonempty masks. The maximum matching saves more than the displayed component bound on 32 of the trees. [Receipt](check_cover_audit.txt).

There are actual double labels of **even** distance, and there can be two repeated pairs in one component. Both examples below are 2-connected subcubic dyadic-free graphs, with the ten cubic sites numbered 0 through 9. Start with the indicated path, and for each listed pair add a distinct new bivalent adjacent to both its sites.

* Path 0 through 8, with site 9 otherwise isolated before the additions. The pairs are 08, 09, 19, 29, 36, 45, 78. The sole repeated label is 08.
* Path 0 through 9. The pairs are 04, 07, 18, 23, 59, 69. Repeated labels occur at 09 and 27.

The checker enumerates their simple cycles and computes their actual quotient coincidences. These examples have seven and six bivalents respectively, so they are controls on the forest lemma. They are not examples in either minimum class. Their local order test is below M by [the ordinary terminal calculation](extended_terminals.md), since ten is below 24. The forest hypothesis remains essential to this argument.

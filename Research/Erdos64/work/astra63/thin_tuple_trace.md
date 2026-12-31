# A connected set of thin pairs controls the whole tuple

31 December 2026 UTC. This uses [trace counting with records exposed](tuple_trace.md). It changes the numerical hypothesis. A power cost on one cyclic order is no longer needed. In particular the arithmetic permits a **signed** expression of the given prices to be a power of two, although every physical price used in the proof is positive.

## 1. Scope

Use K physical labels and m private records on q distinct roles per record, \(2\le q\le K\). The same role within different records can have different actual labels. All labels in an individual tuple are distinct. Choose a fixed connected graph on the roles and allow finitely many price entries on its pairs. For each such entry with price \(1\le p\le P\), each record supplies a path of exactly p between its labels in those two roles. Each path misses the whole label set internally, and records have pairwise disjoint interiors and no common edge, as in [the earlier setup](paid_tuple_walks.md#1-setup-and-bound). Only one entry of a record will be used. Extra entries may be ignored.

Suppose the common gcd of all the price entries is a power of two, allowing one. Also suppose some spanning tree of the role graph consists of **thin pairs**. For any one of those tree edges and any fixed two actual labels for those roles, at most h records have those labels in those positions, \(h\ge1\). Other role pairs have no multiplicity bound. Put
\[
       L=1+\lceil\log_2 K\rceil,\qquad B=L^q,\qquad
       \Gamma=8qB,\qquad U=(2q+5)P .
\]
Then
\[
                   \boxed{m\le32768 q^q B\Gamma^3 L^2 U^4 hK .}      \tag{1}
\]
In particular this is \(O_{q,P}(hK\log^{4q+2}(2K))\). Prices in the statement are fixed over all the records. A bounded list of different profiles can be counted separately.

On three roles with a single price per pair it suffices that two of the three pairs be thin and the prices have power-of-two common gcd. The conclusion therefore covers the numerical hypothesis of [two thin pairs](TwoThinPairs.md), when the contacts are **actual** shared labels with fixed prices as here. A bin with several distinct contacts is not automatically such a label. A turn through that bin can cost a separate price depending on both of its contacts. This proof does not ignore that issue.

## 2. Preparation and a power word

Color the K labels at random by the q roles, keeping a list of \(m_0\ge m/q^q\) records with all roles separated. We can assume \(m_0>2qhK\), since otherwise (1) holds. Every label frequency at a fixed role is at most \(hK\) in this list, by any incident tree edge. Discard tuples using a label of frequency less than h at its role, losing at most \(qhK\). Group what remains by the intervals \([h2^j,h2^{j+1})\) of the **original** frequencies, in every role. Some group has at least \(m_0/(2B)\) records.

At role i write \(s_i\) for the selected lower endpoint. Peel labels of current degree below \(s_i/(4qB)\), with their records. This loses at most \(m_0/(4B)\) since at most \(m_0/s_i\) labels occur at that role. For the remaining \(M\ge m_0/(4B)\) records let \(n_i\) be the support size at role i and let \(\pi_i\) be the label distribution of a uniform record. As \(M\le2s_i n_i\) and \(s_i n_i\le m_0\le4BM\), each mass lies in \([1/(\Gamma n_i),\Gamma/n_i]\).

Choose a smallest role j and fix one price on every edge of the thin tree. Build the following list of walks from j to j.

* For each selected price entry traverse it once, preceded by the tree path from j to its start and followed by the tree path from its end back to j. If the initial or final tree path is empty, use instead a two-step trip to a tree neighbor and back. Thus both the first and last steps are thin.
* For each tree edge at the fixed price, also take the walk with its central crossing traversed three times in alternation instead of once.

These walks have positive prices at most U. The common gcd of their prices is a power of two: any odd prime dividing them all would divide the difference of twice each fixed tree price, hence each such price. Subtracting the initial and final tree costs would then show divisibility of every selected entry, impossible.

Therefore some concatenation has dyadic cost \(W\le2U^2\). Indeed use the first dyadic at least \(U^2\). After dividing all generators by their common gcd g, take one divided generator a and obtain every residue modulo a by at most \(a-1\) additions, since the residues generate and a shortest route has no repeat. Representatives are at most \((a-1)U/g\), so the divided target \(W/g\) is reached by further copies of a. The walk of cost W has step count \(\ell\le2U^2\).

Within any concatenation of this word and its reverse, a nonempty section from a role i back to i has a thin edge incident to i, or a thin edge incident to the smallest role j. Indeed, if neither endpoint step is thin the section must pass through a junction between walks, since each walk has at most one non-tree transition. Also a whole period always contains a thin edge incident to j. No step is required to use the same actual labels in different traversals of a given role pair.

## 3. The trace with the new transition bounds

Use the orthonormal-row matrices of [the normalization](tuple_trace.md#2-inputs-and-normalization), again writing \(d_i(u)=M\pi_i(u)\). Put
\[
                                  \rho=h\Gamma^3 K/M .
\]
If \(\rho\ge1\) the bound follows directly. Otherwise a thin transition from a to c has conditional entries at most \(h\Gamma n_a/M\). After that step the distribution is dominated by \(h\Gamma^2 n_a n_c/M\) times its marginal, and this domination is preserved. At a final role i this gives entries bounded by
\[
                         h\Gamma^3 n_a n_c/(M n_i).
\]
In particular the bound is \(\rho\) when the step is incident to i or to the smallest role. Hence label-to-same-role sections have diagonal entries at most \(\rho\), by §2. Any label-to-label product containing a whole period has every row and column norm at most \(\sqrt\rho\), since in both directions its conditional probabilities are bounded by \(\rho\).

Write H for the product of the normalized word and its transpose, and take
\[
                   t=\text{first power of two at least }8\log_2 K .
\]
As in [the collision proof](tuple_trace.md#3-collision-estimates-on-a-closed-walk), \(T=\operatorname{tr}(H^t)\ge1\), and any positive term with distinct labels and distinct records gives a physical dyadic cycle of length \(2tW\). The label collisions each have mass at most \(2\rho T\) by the identical interpolation, using \(K^{8/t}\le2\).

For the record collisions we include the detail that keeps the logarithm independent of h. At a record a let
\[
                           w_i(a)=1/d_i(u_i(a)),
\]
where \(u_i(a)\) is its label at role i. These weights are at most \(\rho\), and their sum over records is \(n_i\le K\). They are precisely the squared norms of the rows leaving a record for a label, or the columns arriving at it from a label.

Split at two occurrences of a record and use the same aligned middle periods and exponents \(\lambda_1,\lambda_2\) as in the trace proof, with \(\delta=1-\lambda_1-\lambda_2\in[0,8/t]\). In the diagonal estimate for segment j retain the two actual squared norms of the endpoint factors instead of their common bound. Their exponents are each \((1-\lambda_j)/2\). The remaining operators are contractions. For a short segment, \(\lambda_j=0\), use Cauchy–Schwarz just on the two endpoint factors. The four weight exponents sum to \(1+\delta\). Use their uniform bound to extract one factor \(\rho\), leaving nonnegative weight exponents of total \(\delta\). Hölder on these weights and the trace terms from both segments now gives total collision mass at most
\[
                         \rho K^\delta T^{1-\delta}\le2\rho T .
\]
Here the sums of the weights, instead of the number of records, give K. No support or endpoint is treated as fresh merely because a different price is asked of it.

Summing as in the earlier proof yields \(1\le8\ell^2t^2\rho\). Use \(\ell\le2U^2,\ t\le16L\) and \(M\ge m/(4q^q B)\) to get (1). All actual prices are positive. Even where a signed combination justified the gcd hypothesis, no negative transit was used.

The [price-list control](check_tuple_trace.py) tests the coin step, tree-edge differences and separated non-tree entries on all three-role lists with prices through ten and the required gcd, using each possible root. The [receipt](check_tuple_trace.txt) includes 2,892 such lists. This is a finite arithmetic check.

# A linear total budget for width supported by repeated boundary names

1 January 2027 UTC. Combine [terminal majority](expander_terminal_majority.md) with the [all-boundary-name estimate](../../astra63/all_boundary_names.md), using the guarded path input below. At the scale of the concentration alternative, every robust test now charges **its whole width** to a global pool of distinct labels or to genuinely deficient private sites. A label common to arbitrarily many tests is paid for just once in that pool.

## 1. Statement

Work in a simple dyadic-free graph X of order \(n\le2N\) under the strict numerical one-defect test, with the hypotheses and fixed exponent \(\eta>0\) of [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative). Fix C. Consider any finite list of 2-connected physical subgraphs \(F_i\) of X on \(m_i\) vertices. Let Y be actual labels such that

* the sets \(U_i=V(F_i)-Y\) are pairwise disjoint, and
* no edge of any \(F_i\) has both ends in Y.

Missing edges to the rest of X are allowed. Let \(d_i\) count sites below degree three **in \(F_i\)** and \(e_i\) count just those in \(U_i\). Suppose
\[
            w_i=1+\operatorname{tw}(F_i),\qquad
            d_i\le C w_i,\qquad m_i\le C w_i^{2+\eta}.
\]
Then
\[
                  \boxed{\quad\sum_i w_i
                         \ll_C |Y|+\sum_i e_i+n/N.\quad}       \tag{1}
\]
As usual \(n/N=0\) when the cutoff is infinite. The term \(n/N\) may be replaced by 1 under the current order guard. A stronger reading of the proof gives \(O_C(|Y|+\sum e_i)\) on any list consisting solely of sufficiently large-width tests. The test widths may differ. There is no hypothesis that the sets of labels used by two tests are different.

For example let Y be any deletion in an ambient minimum. Take disjoint open sets whose stars are complete in their respective closures by labels of Y, omitting edges between labels. For the 2-connected closures of the stated size with \(d_i\le C w_i\) the bound is \(O_C(1+|Y|)\), even when the sum of the individual boundary counts was not known to be small. For a cubic minimum this count also follows from degrees. Here it applies at unrestricted degree. If one takes a single block of a non-2-connected closure, new low joints in that block count in \(e_i\). They are not automatically covered by its exterior labels.

## 2. What the common name bound needs

We only need the following qualitative consequence. For simple dyadic-free J of order \(u\le 2N\) with \(z=o(u)\) actual sites below degree three, at \(u\to\infty\), and any set \(Z\) of \(o(u)\) sites,
\[
                  \sum_{W\ {\rm component\ of}\ J-Z}
                     |\partial_J W|=o(u).                       \tag{2}
\]
This is [all boundary names](../../astra63/all_boundary_names.md) with [guarded paths](radial_uniform_all.md#1-statement-and-order-convention) replacing the earlier all-scale input. To make the comparison explicit, set \(V=\min(N,u/(1+z+|Z|))\to\infty\). In the cited proof use \(R=\lfloor V^{1/500000}\rfloor\), \(B=\lceil C_0 R^{1000}\rceil\), \(\sigma=1/3000\). The [fragmentation](../../astra63/polynomial_fragmentation.md#1-result) is at \(R<N\). All one-pole, spare and individual fold tests for the [small sets and heavy trees](../../astra63/real_star_cover.md#4-small-sets-with-one-other-contact) have order at most \(B+2<N\). These steps give \(O(u/B^\sigma)\) bins and the stated assignment reduction there, with distinct assigned names in each bin. The links themselves need not be bounded in count by this last expression.

In the [projection by colors](../../astra63/all_boundary_names.md#4-projecting-one-longest-passage-per-bin), the total price of projected bridges is \(O(B^2|Z|)=o(u)\). Removing the shared sites on the other chosen paths gives \(O(u/B^\sigma)\) disjoint fragments, all in actual nonbridge blocks of J by lifting an individual circuit at a time. Their total length is \(o(u)\) by the guarded estimate with the order, z and N of J. The [collinear estimate](../../astra63/collinear_points.md#1-data-and-statement) is order-free, and costs this length plus
\[
                 O(u B^{1/10000-\sigma}+B^{101}|Z|)=o(u).
\]
This is the only all-scale substitution needed for (2). No minimality is claimed for J and no coefficient is obtained by absorbing all orders through an unknown N.

## 3. Extract the small majority graphs before counting

Suppose (1) fails with a diverging ratio. Set \(H=\sum_i w_i\). For fixed bounded width each \(w_i\) is paid either by \(e_i\ge1\), by a test of order at least \(N-1\), or by a power opening. To check the latter, when \(e_i=0,\ m_i<N-1\), all ordinary degrees are full. With no incidence into Y this contradicts the strict comparison. A single incidence can be dropped leaving at most one bivalent. Otherwise fold all label ends of \(F_i\) into one vertex. A duplicate or a forced dyadic opens to a path of power length at least two between different actual labels with nonempty interior in \(U_i\). At each fixed power the projection is simple and dyadic-free and costs \(O(|Y|)\) by the linear edge bound used in [the component count](../../astra63/all_boundary_names.md#2-selecting-actual-assignments-before-fragmentation). For bounded w the price is bounded by the stated order bound, so these contributions are \(O_{w,C}(|Y|)\). For tests of order at least \(N-1\) with bounded width, one may instead use the following direct count when N is small. Each test has a private site by the edge condition, so their number is at most \(n=O_{w,C}(n/N)\) since \(N\le m_i+1\). Consequently on the contrary sequence \(H\to\infty\), and we may omit total weight \(o(H)\) so that \(w_i\to\infty\) uniformly, by a diagonal choice. For \(H\to\infty\), each graph originally needs either \(e_i\ge1\), a label or, if neither occurs, at least N private sites. This also prevents a diverging ratio with bounded H.

Use in each remaining \(F_i\) the [width-to-terminal criterion](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) at \(h_i=\lfloor w_i/3\rfloor\). Its deletion hypothesis holds for these actual terminals. Both the order and low allowance of terminal majority hold with constants depending only on C and the fixed inputs. Thus there are \(Q_i\) of size \(o(w_i)\) and a component \(P_i\) of \(F_i-Q_i\) with
\[
              c_C w_i\le |P_i|\le C' w_i,\qquad
        |\{v\in P_i:\deg_{F_i}v<3\}|\ge c_C w_i .                \tag{3}
\]
All small errors are uniform along this sequence. These are low sites in the original test, not new losses from cutting \(Q_i\).

Take the graph J which is the **edge union** of the induced portions \(F_i[P_i\cup Q_i]\), on their union of sites. Keep common labels identified with their one original physical vertex. No other incidences are added. Write \(u=|J|\). Clearly \(u=O_C(H)\). At least \(c_C H-o(H)\) of the occurrences in the second inequality of (3) are labels because \(\sum e_i=o(H)\). In each \(P_i\) every such label has a private neighbor in \(P_i\), by connectedness, \(|P_i|>1\), and the prohibition on label-label edges. In fact \(u\gtrsim_C H\). For each i the closure \(F_i[P_i\cup Q_i]\) has bag size \(\Omega_C(w_i)\) by the [majority centroid argument](expander_terminal_majority.md#6-an-induced-terminal-core-instead-of-an-assumed-volume), since \(P_i\) retains \(h_i-o(h_i)\) terminals. Any graph with no edges between labels has a decomposition using all its private sites in one bag and adjoining one label at a time. Hence the closure must have \(\Omega_C(w_i)\) private sites, disjoint over i.

The actual low count in J is bounded by
\[
                          |Y|+\sum_i(e_i+|Q_i|)=o(H).
\]
Indeed every private vertex of \(P_i\) keeps all its \(F_i\) neighbors. The graph J lies inside X and now has order \(u\asymp_C H\), which is essential for applying (2). Apply it with \(Z=Y\cap V(J)\). Each component off Z belongs to one private list i because edges were retained only in the displayed portions. Each of the \(\Omega_C(H)\) original low-label occurrences of (3) gives at least one distinct pair (component, label), by taking one of its private neighbors there. Different i have different components even if the same label is used. This contradicts (2).

## 4. Limits

The use of \(O(w_i)\) order in (3) is essential. Applying (2) on the original union of tests of order \(O(w_i^2)\) would give an error measured at the wrong scale. The result controls all tests with the stated low allowance, including labels that are low inside several separate tests but high when those tests are combined. It leaves open families with a large private defect count, a nontrivial number of lost joints on passing to a block, or orders above the majority threshold. No simultaneous use of two through paths at one physical label occurs.

For the [repeated-contact application](shared_tree_contacts.md#1-removing-the-harmless-part-of-the-boundary), suppose the disjoint open sets also miss all exterior labels, the closures after dropping exterior-exterior edges are 2-connected, their orders are \(O(h^{2+\eta})\), their actual low counts are \(O(h)\) and their bag sizes are at least h. If \(t\gtrsim n/h^2\) and \(h\to\infty\), use \(Y_D\) from that proof alone as Y here only if all remaining sites are private. In general take Y to be the whole union of the exterior sites. This theorem forces \(\Omega(th)\) **distinct** exterior sites when the interior stars are full. Since at most \(O(th)\) exterior occurrences occur if each list has size \(O(h)\), a fixed proportion of the occurrences must then be on labels of bounded multiplicity. When the tree moment is available, (1) of the repeated-contact calculation simultaneously requires a fixed positive proportion on labels of growing multiplicity. This leaves a possible mixture. It excludes paying the entire width by repeated low labels from a pool of size \(o(th)\), provided the physical order, low allowance and connectivity conditions hold.

The [finite controls](shared_tree_carriers_check.py) and [receipt](shared_tree_carriers_check.txt) exercise the edge union, one-contact repetitions and exact low counts. These check the combinatorial transfer separately from the majority input.

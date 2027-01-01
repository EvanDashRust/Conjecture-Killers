# A computable linear packing of short physical paths with many independent changes

1 January 2027 UTC. This uses the [effective prescribed-site bound](shared_mark_effective.md), [weighted finite path transfer](shared_mark_finite.md), and [computable leaf score](shared_mark_scores.md). It requires no bound on the sizes of the original two-contact regions and no marked slot loss.

## 1. The statement

Let X be simple and dyadic-free of order \(n\le N\) under the one-defect comparison. Let Z contain all its sites of degree below three. For every \(r\ge1\) one can compute \(C_r,D_r\) such that
\[
                            n\le C_r(1+|Z|+t)
\]
for **any maximal packing disjoint on closed supports** of the following candidates off Z, with t members.

* A simple physical path, with its order and the order of its entire support each at most \(D_r\).
* The path traverses r pairwise vertex-disjoint copies of one and the same ordinary full two-port body. All sites of every copy, including both ports, are in the support. All its open stars are genuine. Replacing any or all of the r through passages independently, keeping the displayed exterior fixed, gives a simple path with the same ends. Hence the menu contains a consecutive interval of width r.

The body type is allowed to depend on the candidate. Its order is bounded by an **absolute** computable constant independent of r. The endpoints of the path are not prescribed. No exterior return is assumed, and this theorem by itself is a path packing, not a packing of cycles.

## 2. Prescribed sites and a short path alternative

During the proof enlarge the marks arbitrarily to Y, padding to at least three if possible. Every unmarked nonempty connected open set behind at most two outside sites has exactly two. Indeed the unmarked degrees are full, and keeping a possible sole joint and pruning it if a leaf gives a comparison on fewer than N sites. Call a connected such set a shore. Use the [minimal-shore calculation](shared_mark_groups.md#3-placing-one-site-in-each-minimal-shore) and select one interior site per inclusion-minimal shore, calling the set M. It meets every shore. The interiors of different minimal shores are disjoint and none contains another one's contact. At each of the two contacts the incidence count into the open set is exactly two.

With the contact edge omitted, each minimal shore and its contacts give a full 2-connected body. The two contacts are bivalent and a cutvertex would either have a forbidden hanging part or separate the two contacts, giving a smaller nonempty open shore on one of the two sides. More explicitly, the full block chain between the contacts has no branch, no lead at either extreme and only nonbridge end blocks. A nontrivial chain gives a smaller shore on the open interior of its first nonbridge block. Every proper unmarked subset of the interior behind at most two sites is excluded by minimality. The embedded-loss coefficient \(A_0\) of [the rooted induction](shared_mark_depth.md) therefore bounds its closed order by \(D_*=3A_0\), marking just the contacts. All these bodies have order at most \(n-1<N\). There are at most \(J=\sum_{j=2}^{D_*} j(j-1)2^{\binom j2}\) oriented isomorphism types by counting labeled graphs with two ordered vertices.

Put \(k=2rJ+2\) and \(B=(k-1)b_{k-1}\) using the [score recurrence](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound). Every shore of order greater than B has some through path visiting at least k sites of M. Indeed the sum of leaf scores in its ordinary chain is at least k by the open-site count in that note. Each leaf has nonempty open interior, with all incidences there inherited from X and no marked site. Some connected component of that interior is a shore and contains a minimal one. One can take a leaf traversal through its chosen site by 2-connectivity. These choices are simultaneously available on the same terminal route, so this route has at least k **different** prescribed sites internally.

Use the off-mark coefficient \(A=B_{k-1}\) of [the prescribed-site bound](shared_mark_effective.md#3-recurrence-and-growing-count) and choose
\[
             \eta=1/(16A),\qquad
             R\ge16A
\]
at least the threshold of [the weighted finite path transfer](shared_mark_finite.md#1-uniform-threshold) for B and \(\eta\). Increase R to at least B.

Here is a useful consequence for a graph F of order \(v<N,\ v>R\), marks L covering its low sites with \(|L|\le v/(4R)\), whose unmarked shores have order at most B. Take any prescribed sites M meeting every such shore. A maximal family of disjoint simple paths off L, each with at least k members of M, has size at least \(v/(4R)\). Otherwise the total path mass is at most \(\eta v\) by the weighted finite transfer. Adding all these vertices to L leaves no path off the new marks visiting k prescribed sites. The three-neighbor premise of the prescribed-site bound holds because every remaining unmarked shore already met M. Thus
\[
                       v\le A(1+v/(4R)+\eta v)<v,
\]
a contradiction. At least \(v/(8R)\) paths have at most \(8R\) sites by disjointness. This argument uses only a bounded-contact property of F.

## 3. Removing the original size restriction

Suppose \(n>16R(1+|Y|)\). If a shore of order greater than B exists, take an inclusion-minimal such U. For \(|U|\le16R\) the through route from §2, after deleting the two contacts, gives a simple path off Y of order at most \(16R\) containing k prescribed sites. If \(|U|>16R\), work in \(F=X[U\cup\partial_X U]\) and mark its two contacts and any one internal site. It has strict order below N, its three marks cover all losses and their fraction is less than \(1/(4R)\). Every unmarked shore there is a **proper** shore inside U, hence has order at most B and meets the original M. Section 2 supplies a path with at least k prescribed sites entirely in U, of order at most \(8R\).

If no large shore exists, use §2 directly on X when \(n<N\). At \(n=N\), use the following additional boundary argument. If every nonempty V with closed neighborhood off Y has \(|V|\le16R|\partial_X V|\), apply [the boundary program](../../astra63/boundary_certificate.md) at rate \(1/(32R)\). Its conclusion gives \(n\le C(1+|Y|)\) with C computable, using the finite tests through the returned threshold if n exceeds it, and the threshold itself otherwise. For sparsity at equality, every proper subgraph on fewer vertices is 2-degenerate. A degree at most three exists by deleting a vertex from a graph of minimum degree four. Deleting a minimum-degree vertex gives the whole edge bound \(2n\), and the equal-power projections have fewer sites. Otherwise take V violating the displayed inequality. The graph on V with its actual boundary has order less than N since it misses Y. Its boundary is nonempty by the strict full-star comparison, so it has order greater than \(16R\) and mark fraction below \(1/(4R)\). Mark only this boundary. All unmarked shores in it retain their actual X stars, so §2 once more gives the desired short path.

Thus for a computable \(C_*\) one has either \(n\le C_*(1+|Y|)\) or such a path on at most \(16R\) sites, even at equality. The boundary argument uses no assertion that deleting one high marked site preserves the remaining degrees.

## 4. Using the path as a physical support

Fix a path supplied in §3. Discard a minimal shore if it contains a path endpoint internally, losing at most two selected sites. Every other visited minimal shore is traversed between its two distinct contacts by simplicity. In particular both contacts are on the path and avoid Y. The resulting passages have disjoint interiors. On the actual simple path only consecutive passages can share a port. At least \(2r\) passages have the same oriented body type, by the count J. Retain every second such passage. They are pairwise disjoint including endpoints, and the full body interior meets the fixed exterior nowhere. Thus arbitrary replacements are genuinely simultaneous. Each chosen body has a [unit change](../../astra63/spare_unit.md). Take \(D_r=16R+rD_*\).

For a maximal packing put all its closed supports into Y together with Z, padding to at least three when possible. The construction of minimal shores is made **after** this marking. Any resulting candidate would be disjoint from the entire earlier family. Hence \(n\le C_*(4+|Z|+D_rt)\) after covering orders below three, which gives the result. These computable bounds use the cited termination arguments and have not been evaluated.

The [local controls](shared_mark_checks.py) include independent substitutions on full synthetic pieces with adjacent shared ports. The [weighted controls](shared_weighted_check.py) verify the cut and endpoint accounting used to obtain the numerical inputs. They do not certify the asymptotic dependencies or run the order-threshold procedure.

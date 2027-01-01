# A summable tail for the cycle space at the actual minimum

1 January 2027 UTC. The fixed-length lower bound of [the rank theorem](radial_rank.md) has an opposing upper bound, with an exponent strictly greater than one. The argument uses [the physical partition](expander_partition.md#1-partition-statement) only to localize a logarithm. The gain over exponent one comes from applying [all-scale paths](../../astra63/all_scale_paths.md#1-the-result) to **a subgraph of high girth**, even when that subgraph has many bivalents. Paths are charged in the original host.

## 1. Uniform conclusions

Let G be an actual ordinary minimum or an actual [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), of order n. We allow arbitrarily large degrees. Use any \(0<\delta\le1/4\) no larger than the exponent in all-scale paths, and put \(p=1/(1-\delta)>1\). For every integer \(L\ge3\) and every subgraph H of G of girth greater than L,
\[
      \operatorname{rank}(H)=|E(H)|-|V(H)|+c(H)
                  \le C n\left(\frac{\ln(2L)}{L}\right)^p .       \tag{1}
\]
Forests have infinite girth. Here and below C can increase by an absolute factor and is unevaluated.

For the binary cycle space let \(\tau_L(G)\) be its codimension loss when spanned only by cycles of length at most L. Then
\[
             g_L(G)\le\tau_L(G)\le C n(\ln(2L)/L)^p .            \tag{2}
\]
Here \(g_L\) is [the short-class incidence rank](radial_rank.md#1-statements). Choose a basis \(\mathcal B\) by processing simple cycles in nondecreasing order and retaining each independent one. This is a minimum total length basis. For every \(1\le q<p\),
\[
       \sum_{C'\in\mathcal B,\ |C'|>L}|C'|^q
              \le C_q n L^{q-p}\ln^p(2L),\qquad
       \sum_{C'\in\mathcal B}|C'|^q\le C'_q n .                  \tag{3}
\]
In particular a vanishing share of all physical sites can support all the long members of this basis as L grows. This estimate permits overlap and counts lengths with multiplicity.

## 2. The part of H that costs rank

Drop all isolated vertices and all edges of H lying on no simple cycle, then any resulting isolated vertices. The remaining graph F has the same rank r and minimum degree at least two if nonempty. Suppose \(r\ge1\). Writing \(b\) for its number of vertices of degree at least three, we have
\[
   b\le 2r,\qquad \sum_{\deg_F v\ge3}\deg_F v\le6r.
\]
Delete those vertices. What remains consists of paths, singletons and separate cycles. At most \(3r\) path components including singletons arise, by their two end incidences apiece. At most r separate cycles arise. Every nonsingleton path is **in a block of G**. A cycle in F through one of its edges must continue through every degree-two site on that path. Open the separate cycles at a single edge. The resulting at most \(4r\) paths are disjoint on actual vertices. Applying the all-scale estimate to them in G uses at most one original low site, with \(n/N\le2\). Thus for \(v=|V(F)|\)
\[
                  v\le5r+C n(r/n)^\delta
                     \le C' n(r/n)^\delta .                    \tag{4}
\]
For the last step \(r\le 2n\) suffices. Indeed any graph on fewer sites than the ordinary minimum and contained in G is 2-degenerate. The whole graph also has at most twice its order in edges, by adding the edge estimates \(2(n-1)-3\) over its one-site deletions. These arguments require no secondary edge tie-break.

## 3. Localizing the girth estimate

A simple graph J of order at most s and girth greater than L has
\[
          \operatorname{rank}(J)\le C_0|V(J)|\ln(2s)/L           \tag{5}
\]
when \(s=L^9\) and \(L\ge3\), provided every subgraph has at most twice its order in edges. To see this, remove leaves and isolates. If the remaining order is h and average degree a, then \(2\le a\le4\). Start with a uniform directed edge and extend it without backtracking, choosing uniformly, for \(m=\lfloor L/2\rfloor\) further steps. Each directed edge is marginally uniform by summing over its possible predecessors. Conditional on the initial edge, the endpoint distinguishes all extensions. Two distinct extensions meeting again would give a cycle of length at most \(2m\), and a repeated vertex on one extension would also violate the girth. Hence
\[
  \ln s \ \ge\ \frac{m}{ah}\sum_v d_v\ln(d_v-1)
            \ \ge\ m\ln(a-1)\ \ge\ m(a-2)/3 .
\]
The first comparison is the entropy chain rule, the second is convexity of \(x\ln(x-1)\) at \(x\ge2\), the last follows by integrating \(1/x\) on \([1,a-1]\). Each surviving component has at least \(L+1\) sites. This bounds \(h(a-2)/2+c\) as in (5). An empty remainder has rank zero.

If \(s\ge n\) use (5) directly on F. Otherwise partition **G** at s, allowing the original low site as a mark. The actual separator Y and repeated labels \(A_i\) of groups \(I_i\) cost
\[
        B=|Y|+\sum_i|A_i|
           \le 2^{340000}\left(n s^{-1/3}\ln(2s)+(n/s)^{1/6}\right)
           \le C n L^{-3}\ln(2L) .
\]
The second inequality uses \(n>s\). Split F into the edge groups incident with each \(I_i\) and the edges within Y. The former can be viewed on the incident vertices alone. Their total order is at most \(v+\sum_i |A_i|\). Their disjoint union has rank bounded by (5) summed over them. Identifying copies of one vertex increases rank by at most one per extra copy. Reinstate any unused Y sites as isolated and pay at most \(2|Y|\) additional edges within Y. There is no degree factor at a repeated label. Consequently
\[
              r\le C\big(v\ln(2L)/L+n L^{-3}\ln(2L)\big) .
\]
Together with (4) this gives (1). Indeed either the second term pays half of r, or \((r/n)^{1-\delta}\le C\ln(2L)/L\). The exponent \(p\le4/3\) makes the former case sufficient as well.

## 4. From rank to a basis and actual labels

Take a matrix over the binary field whose rows are an independent basis of the short-cycle span. Delete from G the edges of a full set of pivot columns. No nonzero short-span vector is supported on the remainder H. In particular H has girth greater than L. Removing each edge costs at most one unit of cycle rank, so \(\tau_L(G)\le\operatorname{rank}(H)\). This proves (2) by (1). The greedy basis has exactly \(\tau_L\) members longer than L at every threshold, since it retains a basis of the short span before proceeding. Every cycle basis must have at least that many. This proves length minimality and the same tail counts for any minimum total length simple-cycle basis. Sum (2) at \(2^j L\) with weights \((2^{j+1}L)^q\) for \(j\ge0\). The series with coefficients \(2^{-(p-q)j}(1+j)^p\) converges. The possible length-three members cost at most \(3^q\cdot 2n\) in total. This proves (3).

An actual site v can belong to \(k_v\) classes of the edge-overlap relation generated by simple cycles of length at most L, counting singleton edges as classes. In a 2-connected host every two edges incident with v occur together on a simple cycle, by joining their other ends off v. For an even edge set take, for each incident class separately, the parity of its selected incidences at v. This linear map onto the even vectors on the \(k_v\) classes has rank \(k_v-1\), by the pairs just constructed. All short cycles map to zero. At least \(k_v-1\) long basis members change class at v. Thus
\[
 \sum_v(k_v-1)\le \sum_{C'\in\mathcal B,\ |C'|>L}|C'|+
               {\bf1}_{G\text{ has a cutvertex}}
          \le C n L^{1-p}\ln^p(2L)+{\bf1}_{G\text{ has a cutvertex}} .    \tag{6}
\]
The extra unit combines [two lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex), since cycle bases and edge classes split there. In particular the **total** number of actual contacts with multiplicity among classes with shared sites is at most twice the right side, counting just the shared sites. A site off the long basis supports has its entire star in one class, except possibly the single articulation.

## 5. What would close the contradiction

At every fixed L, the [effective lower bound](radial_rank_cutoff.md) gives \(n\le D_L(1+g_L(G))\) under the edge tie-break. Therefore a single L with
\[
                      C D_L(\ln(2L)/L)^p<1
\]
would give a ceiling. Neither this inequality nor a growth estimate on \(D_L\) implying it is supplied here. Conversely if considering arbitrarily large compatible orders, the lower constants would need to satisfy \(D_L\ge c(L/\ln(2L))^p\) at every L. The finite programs in the lower estimate are much larger than that test. A basis with summable length tails need not have bounded maximum length, and (6) is a statement about shared vertices, not about distances from them to the rest of their class.

[Checks](check_basis_moment.py) and [receipt](check_basis_moment.txt) verify the pivot subgraph, branch count and class changes on biconnected atlas graphs, and the [simultaneous witness argument](crossing_packing.md) for four rings with a choice of triangle detours. Those rings have low sites. They test path coexistence, not eligibility as ordinary bodies.

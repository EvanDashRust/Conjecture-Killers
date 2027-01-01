# Expansion at a minimum preserving a prescribed family of physical supports

1 January 2027 UTC. This improves [weighted extremal selection](shared_extremal.md) by retaining the multiplicative gain on the old exposure bill. The [expansion escape theorem](expander_escape.md#1-result) then applies whenever internal expansion reaches its threshold. The argument permits connected physical supports of any order.

## 1. Weighted scope

Use a dyadic-free physical graph G of order at most \(2N\), with N the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), and the exposed-site count b from [the extraction](shared_extremal.md#1-extraction-preserving-a-prescribed-density), including any additional marks. Fix a family of connected physical supports in G, each given a weight between zero and one. A support is a nonempty vertex set connected in G, possibly with prescribed data fixed in G. For each set U let \(w(U)\) be the maximum total weight of a vertex-disjoint subfamily contained in U. Singletons give the earlier arbitrary site weights. A prescribed matching of deep edges or disjoint physical regions each allowing several actual traversals can also be used. Containment cannot create a new occurrence that was invalid in G.

Fix \(0<\beta\le1/4,\ 0<\mu\le1/2,\ 0<\theta\le\mu/8\), writing \(\nu=\mu/2,\ f(s)=1/(1+\ln s)\). Put
\[
 Q(U)=w(U)-\mu |U|+\nu |U|f(|U|),\qquad
 F(U)=|U|^{-\beta}Q(U)_+ .
\]
Suppose V is inclusion-minimal with \(Q(V)>0,\ b(V)\le\theta F(V)\), and set \(m=|V|,\ d=b(V),\ X=G[V]\).

At \(\beta=1/4\) the [existence and packing conclusion](shared_extremal.md#1-extraction-preserving-a-prescribed-density) holds unchanged under its stated input conditions. Indeed in a maximum family on the whole graph at most \(|Y|\) supports hit the partition cut. Every other support is contained in one private part by connectivity. Hence \(\sum_i w(W_i)\ge w(G)-|Y|\). Inside a selected V, dropping the supports meeting any exposed site costs at most d. Thus weight at least \(3\mu m/8\) remains in wholly private supports. The selections on different private interiors are vertex-disjoint. This statement needs no bound on the support diameters.

## 2. Internal vertex expansion pays the actual bill

The graph X of order \(m\ge2\) satisfies
\[
 \boxed{\quad
 \operatorname{exp}(X)\ \ge\
   \frac{\beta\theta F(V)}{6m}+
   \frac{\theta\mu\ln 2}{6m^\beta(1+\ln m)^2}
      \ \ge\ \frac{\beta d}{6m}+
   \frac{\theta\mu\ln 2}{6m^\beta(1+\ln m)^2}.
 \quad}                                                          \tag{1}
\]
At a set A of size \(s\le m/2\) let \(Y=\partial_X A,\ y=|Y|\). If \(y\ge s/2\) the bound already holds. Otherwise \(W_1=A\cup Y,\ W_2=V-A\) both have size at most \(m-s/2\). A maximum family in V loses at most y supports meeting Y, and every other support stays on one side. Thus
\[
 \begin{aligned}
 d+2y
   &\ge\theta(F(W_1)+F(W_2))\\
   &\ge\theta (m-s/2)^{-\beta}
           \big(Q(V)+\nu s(f(s)-f(m))-(1+\mu)y\big).
 \end{aligned}
\]
We used monotonicity of \(x f(x)\) and of \(-f(x)\), lowering the coefficients before dropping the positive parts. Now \((1-s/(2m))^{-\beta}\ge1+\beta s/(2m)\). Move the y terms to the left with total coefficient at most three and use \(f(s)-f(m)\ge\ln2/(1+\ln m)^2\). This proves (1), in particular connectivity. The first term applies even when the total selected weight is only just above the prescribed threshold.

## 3. Paying hanging parts by minimality

Let \(\alpha=\operatorname{exp}(X)\), \(t=1/\alpha\). Suppose \(m\to\infty,\ t=o(m)\) and \(\beta\) is fixed. Then X has a 2-connected block K satisfying
\[
            |K|=(1-o(1))m,\qquad b(K)\le d .                    \tag{2}
\]
Here b still counts lost **ambient** stars in G. The graph of a block is induced on its own vertices.

By the [central block argument](ambient_extremal.md#2-an-almost-spanning-genuine-block), every cutvertex has a unique component of order above \(m/2\) after deletion. Otherwise every component has size at most t and taking a union first crossing t gives a contradiction. The union of all the other components has size at most t. Direct cutvertices of the block tree toward their large side. From a block there is at most one neighboring cutvertex pointing away, since its away side exceeds half. Follow such choices to a terminal block K. Each nonempty hanging group \(P_x\) at \(x\in K\) has order at most t and meets the rest of X just at x. This also allows a tentative central bridge.

Each \(P_x\) contains at least one old exposure of V. Otherwise retain it and x, pruning x if a leaf. This gives a nonempty one-defect example of order at most \(t+1<N\) for large m, impossible since \(m\le2N\). Write \(d_x\) for the number of original exposures in \(P_x\). Thus there are at most d such groups. The new exposures of K are confined to the hinges x, and \(b(K)\le d-\sum_x d_x+\#\{x:P_x\ne\varnothing\}\le d\).

If there are groups, K and each \(P_x\cup\{x\}\) are proper subsets. The latter subset has exposure at most \(d_x+1\). Writing \(k=|K|\), minimality gives
\[
 Q(K)\le d k^\beta/\theta,\qquad
 Q(P_x)\le Q(P_x\cup\{x\})+\mu
         \le(d_x+1)(t+1)^\beta/\theta+\mu .
\]
A maximum disjoint family on V loses at most one member per hinge when restricted to the separate pieces K and \(P_x\). Since f decreases, \(Q(V)\le Q(K)+\sum_x Q(P_x)+d\). Therefore
\[
 \frac{d m^\beta}{\theta}\le Q(V)
     \le\frac{d k^\beta}{\theta}
               +\frac{2d(t+1)^\beta}{\theta}+(1+\mu)d .
\]
As \(d>0\) when groups occur, division gives \(k/m\to1\), excluding a central bridge. If there are no groups the conclusion was already true. This proves (2), with order loss \(O_\beta(m((t+1)/m)^\beta)\). The argument includes \(d=O(1)\).

## 4. Escape at all subcritical powers

Use \(a=1/(3-\sigma)>1/3\) for any fixed \(\sigma\) in the [escape theorem](expander_escape.md#1-result). Along **every** growing sequence of these minima at fixed \(\beta\), allowing the other parameters to vary in the indicated ranges,
\[
  \boxed{\quad
       d=o(m^{1-a}),\qquad
       \frac{\theta F(V)}m=o(m^{-a}),\qquad
       \theta\mu\,\frac{m^{a-\beta}}{(1+\ln m)^2}=o(1).
        \quad}                                                   \tag{3}
\]
In fact \(\alpha=o(m^{-a})\). Otherwise on a subsequence \(\alpha\ge c m^{-a}\) for fixed \(c>0\). We have \(t=o(m)\), (2), \(d\le\theta m^{1-\beta}=o(m)\) and at most d low sites in X. The escape theorem on X with this large block forces the number of low sites divided by \(\alpha m\) to diverge. This contradicts (1), which bounds that ratio by \(6/\beta\). The constants from this invocation are unevaluated. For fixed \(\theta,\mu,\beta\) it follows that **every** such weighted minimum has bounded order, regardless of the marked set or support family.

If \(Q(V)\ge\xi m\) for some fixed \(\xi>0\), the middle estimate in (3) gives \(\theta m^{a-\beta}=o(1)\) without logarithms. A high absolute weight by itself need not imply this positive slack.

## 5. High incidences with bounded exposure

Take the physical precursor of [the shared-label test](shared_extremal.md#2-the-single-apex-test) with \(\alpha_0>0\) the prescribed incidence fraction and \(\mu=\alpha_0/8\). All the original H labels in V are exposed. At least \(3\mu m/8\) actual incidences between the exposed labels and the private part are present. For growing m at fixed \(\mu\) and fixed \(\beta>0\), even without \(t=o(m)\), there is a nonbridge block of X of order \(\Omega_{\mu,\beta}(m)\).

If \(d\to\infty\), (1) and (2) apply. Otherwise pass to a bounded-d subsequence. At most d leaves occur in the block incidence tree of X, since every end block has a low site away from its joint. Indeed a leaf bridge has a low tip. A nonbridge end block without such a site would violate N as the precursor has \(m<N\). Use a single block separately if the tree has just one node.

Each vertex in V lies in at most d blocks when more than one block occurs. For an articulation this follows from the leaf bound. Thus at most \(d^2\) blocks contain the at most d original H labels. Each such block of order k carries at most \(2k\) true incidences from H to its designated private neighbors, by degeneracy below N and independence of H. One of these blocks has size at least \(3\mu m/(16d^2)\), proving the claim on the bounded-d subsequence. For uniformity one can suppose that the proportion of the largest block tends to zero, then extract either of the two subsequences just treated. In the case of (2), deleting the \(o(m)\) vertices off K destroys only \(o(m)\) designated incidences from their ordinary cubic ends, and those private ends still in K can lose H neighbors only at hinges, of which there are at most d. Thus a positive fraction of the designated incidences survive in the large block in both cases.

The remaining threshold issue is genuine. In (3) the selection parameter can shrink, and the smallest allowable order can still be well below the order where the expansion contradiction fires. The folded tests preserve low counts and many designated neighbors, without necessarily preserving the precursor's expansion.

[Finite controls](shared_escape_check.py) and [receipt](shared_escape_check.txt) exercise 126,710 weighted splits including 91 strict losses of support weight and 14,954 expansion checks at the selected minima. These fixtures take \(\theta=1/2\) to make the small-order tests nonvacuous. Run `python -B shared_escape_check.py` here.

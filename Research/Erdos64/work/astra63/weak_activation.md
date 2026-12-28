# Tightness by number from weak intervals at arbitrary degree

Let $G$ range over finite simple logical graphs with $n\to\infty$, at most $An$ edges for a fixed $A$, and $o(n)$ marked sites. Require every nonempty unmarked set with at least three sites in its complement to have at least three distinct exterior neighbors. Let every edge be bare of price one or offer an integer interval of positive lengths
\[
                              [\ell_e,u_e],\qquad u_e\ge2\ell_e+1 .
\]
Assume the independent sums on every simple circuit miss every power of two of size at least four. Then the widths $w_e=u_e-\ell_e$ satisfy
\[
           \lim_{J\to\infty}\limsup_i\frac{\#\{e\in E(G_i): w_e>J\}}{n_i}=0 .      \tag{1}
\]
Bare edges have width zero. This is **tightness by number**. It does not bound the sum of prices. Since $u_e\le2w_e$ for nonbare edges, both chosen endpoints are tight by number as well. If each nonbare edge offers many qualifying intervals, one can use a widest one.

The linear sparsity assumption costs nothing. By [the small deletion certificate](weak_activation_audit.md#stronger-elementary-simplification-including-two-price-nonlinks), one can first keep a subgraph with fewer than $8n$ edges preserving all the nonbare edges and the unmarked-set property. The same argument keeps every designated link in the auxiliary two-price assertion below. Alternatively the nonbare edges form a forest and the bare subgraph has bounded average degree by [Liu and Montgomery](https://arxiv.org/abs/2010.15802).

In finite form, for every $\epsilon>0$ there are a positive damage tolerance $\eta$, a threshold $n_0$ and a width cutoff J such that every eligible graph with $n\ge n_0$ and at most $\eta n$ marked sites has fewer than $\epsilon n$ edges of width above J. Otherwise take successively $\eta=1/i$, $n_0=J=i$ to violate (1). These thresholds have not been evaluated.

For actual [physical slots](general_pole_geometry.md#physical-bodies-and-decomposition) of a region of order below the one-defect comparison $N$, the linear edge bound holds with $A=2$. A logical subgraph of minimum degree three would, on fully expanding its edges, give a smaller forbidden graph. Every anchor in that subgraph retains at least one physical incidence per retained edge, and every internal star is full. The independent sum test also follows by private substitution. Thus (1) applies to the real opened rigid skeletons with weak intervals on all nonbare edges, regardless of actual prices outside the intervals.

## Choose the large links

We first prove $|F|=o(n)$ for any designated set of links $F$ of minimum width $W\to\infty$, assuming on the remaining edges only that each is bare or offers two positive integer prices $d_e,b_e$ with $b_e\ge2d_e$ and with the chosen $b_e$ tight by number. Use the same independent circuit test for all these choices.

Suppose instead $|F|\ge\epsilon n$ along a subsequence with $0<\epsilon\le1$. Pad the initial marks to at least three. Use [the initial neighborhood](harmonic_neighborhood.md#a-cheap-initial-neighborhood) with $\beta=\epsilon/10^6$ and take a subsequence on which $t$ is fixed. Keep through level $t$ and mark its boundary. This retains all links. There are at most $\beta n/t+o(n)$ marks and the unmarked-set test now has no complement exception. Here and throughout, $n$ is the original logical order.

Fix $\alpha=\epsilon/(10^6 t)$. By tightness remove at most $\alpha n$ nonlink edges to ensure each chosen nonlink cost is at most a fixed $J$. Mark their ends. All subsequent steps involve fixed parameters, so $W/J\to\infty$. Every further subgraph tested below marks each surviving site with an omitted incidence. In particular it keeps the three-neighbor condition for every nonempty unmarked set, and the distance-$t$ condition of the neighborhood lemma.

## Localization on logical sites

Apply the construction of [the arbitrary-degree proof](activation_hubs.md), with [the bounded-degree partition](activation_components.md) outside the hubs. We detail the changes so the logical counts and the prices available for the final tests are explicit.

* The degree-distribution cutoff uses total degree at most $2An$, so after deletion of at most $\alpha n$ more edges a set $X$ of $o(n)$ hubs suffices and all other degrees are bounded by a fixed $D$. If the graph is only known to have the global edge bound, include in that deletion budget the intermediate degrees and the links inside $X$, then omit any other edges inside $X$ freely, marking the hubs. There are only $o(n)$ links inside $X$, since links form a forest. No bound on the number of omitted nonlinks inside $X$ is needed.
* For short-cycle activation and every simple projection use a single allowed price at most $J$ on each nonlink. Lengths defining the active sets, radii and cell sizes remain logical lengths. In each balanced subdivision multiply the previous branch cost bound by $J$, hence also the upper bound on the excess around its triangle. Multiplying the corresponding threshold on $W$ by $J$ suffices, as in [the active minor lemma](activation_minor.md). In particular the density constants remain independent of the shallow depth. The bounded-degree construction makes its three paid deletions of at most $\alpha n$ edges each. The resulting marks, before local charges, number at most
\[
                           z'\le\beta n/t+10\alpha n+o(n).
\]
* Use [the scaled four-spoke test](logical_activation.md#four-spokes-at-actual-costs). For completeness, the residual between the pair power and the sum of the two fixed lower spoke prices is greater than $(d_{ij}-2JM)/2$ and less than $Jd_{ij}$, with $d_{ij}$ the logical length of the connector and $M$ the upper bound on logical spoke length. The two pair sums still coincide by divisibility. Thus use separation greater than $2Ja+2JM$ for the two pairs of internal logical diameter at most $a$. The cluster size in the large inactive components is chosen with these enlarged balls before fixing the second component-size threshold. In the groups attached only at hubs use $T_0=\lceil16J(H+2)\rceil$, for cell size bound $H$. All these numbers are fixed before invoking divergence of $W$.
* Consequently the same two estimates on cells with many contacts or a usable spoke to a single contact give at most $2\alpha n+o(n)$ links. For every remaining local test, simple paths made only of nonlinks have bounded **logical** length, either by cell size or by the four-spoke argument in the grouped bank. For the latter, splitting at the bounded number of special labels is valid also when labels have unbounded degree. The final omissions at infrequent labels and the repeated charge for hubs over the groups still cost $o(n)$ by the bounded later-neighbor count.

## Final local tests

Use (2) of [the neighborhood lemma](harmonic_neighborhood.md#local-test-with-bounded-logical-turns) at the fixed $t$ in place of the physical damage estimate, so each test costs at most $4200t$ times its number of marks. No full slot restoration occurs. This applies equally to a group meeting arbitrarily many ordinary labels. Each such label is marked in that group. The distance-$t$ argument bounds the number of bare edges on the necessary routes even in a block with a high-degree marked site. It is unnecessary for any particular activation witness to survive the deletions.

The preliminary one-contact payment from the hub proof uses at most $2z'$ marks in total. Indeed a subgraph with a link and a single added attachment site has a mark off that attachment. Otherwise the remaining sites form a nonempty unmarked set with at most that one exterior neighbor. This applies also to a hanging part away from the contact chains. Cells without attachments simply use their current marks. In the grouped tests the cost is at most $z'+o(n)$ marks, since different groups have disjoint nonhub sites and the extra label charges are sublinear.

Including all paid deletions, the total is at most
\[
 \begin{split}
 |F| &\le 7\alpha n+12600t\,z'+o(n)\\
     &\le \big(7\alpha+12600\beta+126000t\alpha\big)n+o(n)<\epsilon n
 \end{split}
\]
eventually. This proves the designated-link assertion.

## Eliminate the tail assumption

If (1) failed, pass to a subsequence on which the normalized width tail above each fixed positive integer $j$ has limit $\rho_j$, with $\rho_j\downarrow\rho>0$. For example, take successive inputs with a fixed positive fraction beyond successive increasing thresholds, then diagonalize. Choose integers $j_i\to\infty$ sufficiently slowly that the fraction beyond $j_i$ tends to $\rho$. Use these edges for $F_i$. For each fixed $j$, the remaining fraction beyond $j$ tends to $\rho_j-\rho$. Since $u_e\le2w_e$ on nonbare edges, the remaining upper endpoints are tight by number. The designated-link assertion now gives the contradiction $|F_i|=o(n_i)$.

The statement leaves open escape of actual maxima above the chosen prices, and even for the chosen endpoints it gives no uniform integrability of their values.

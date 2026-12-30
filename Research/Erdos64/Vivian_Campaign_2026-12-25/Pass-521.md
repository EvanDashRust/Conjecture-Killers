# Pass 521 — Local payment at a missing polynomial band; access to genuinely bounded target cycles

30 December 2026 UTC. This incorporates Mabel's new [arbitrary marked-band theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2339f19a9d5ca591d3c8148d95ee295c3affd106/Research/Erdos64/work/astra63/arbitrary_band.md). The theorem removes the neighbor charge at the marked set in the **full** band assertion, including variable and multiport centers. Its latest proof distinguishes ordinary and permanent labels in nested valuation certificates, uses recursive color activation before or after sparse selection, and excludes variable descendants of exact two-port ancestors. It does not bound total circumference or force an exact power. The following localization converts that advance into a tool for actual access paths crossing between two physically distinct length scales.

## 1. A band cut valid in selected components, not just the whole host

Write \(N\) for the one-defect minimum. For each integer \(L\ge4\), use Mabel's absolute polynomial cutoff \(K_L=\lceil C L^a\rceil\) and coefficient \(E_L=\lceil2^{CL^a}\rceil\), enlarging constants independently where necessary. The marked-band result says that for any 2-connected simple dyadic-free graph \(B\) of order at most \(N\), and a set \(H_B\) containing its bivalents,
\[
 B-H_B\text{ has no cycle in }[L,K_L]
       \quad\Longrightarrow\quad |B|\le E_L(1+|H_B|).            \tag{1}
\]
The constants are unevaluated. We use this as a written dependency, not an independently formalized theorem.

Let G be any finite simple dyadic-free graph of order at most N. Take a **nonempty** set H of size h containing all vertices of degree below three. Select any collection of components of \(G-H\) with no cycle in \([L,K_L]\). There is no condition on the other, remote components.

**Local band reduction.** We can find a real enlarged cut \(H'\supseteq H\) with
\[
                   |H'|\le C E_L h,\qquad M_L=3E_L+1,           \tag{2}
\]
such that every component of \(G-H'\) contained in one of the selected components has circumference below \(M_L\). No bound on the number of H-neighbors is used. Importantly, the cutoff \(M_L\) is singly exponential in a polynomial in L, rather than an unrestricted function of G.

### Proof by block-tree accounting

Let \(G_0\) be the induced graph on H and the selected components. All sites outside H have their full original stars. Decompose each connected component of \(G_0\) into its ordinary blocks, including bridges, and use the forest whose nodes are blocks and articulation vertices, with incidence edges. Isolated vertices must belong to H; count them separately. No formal block center is used as a physical site in any comparison.

Each nontrivial leaf block (one old articulation vertex) contains an H-site *other than that articulation*. For a bridge leaf the other endpoint would otherwise have degree one in \(G_0\), impossible. For a nonbridge leaf all other sites would have full original degree and its one articulation could be the sole bivalent. This block has order strictly below N because it omits the rest of its connected component; it would be a forbidden smaller graph. A connected component consisting of a single block also meets H, since otherwise it has minimum degree three and omits the nonempty H, again contradicting N. The assigned H-sites of different leaf blocks are distinct, since nonarticulation vertices belong to one block.

Thus there are \(O(h)\) leaves and connected components, and the sum of degrees of all branching nodes (degree at least three) in the block forest is \(O(h)\). For a tree with at least two nodes this follows from \(\sum_{\deg v\ge3}(\deg v-2)=\#\text{leaves}-2\); singleton blocks only add one component. In particular the sum of degrees of H-articulation nodes is at most \(2h+O(h)\).

Mark each block which either contains a site of H or has block-node degree at least three. There are \(O(h)\) marked blocks, and the sums over them of their articulation counts and of \(|V(B)\cap H|\) are both \(O(h)\). Indeed count H nonarticulation sites once and H articulation sites by their already controlled incidence degrees; a marked degree-at-most-two block contributes at most two incidences, and all branching block degrees have already been charged. Add to H' all sites of the marked blocks and all branching articulation vertices. A bridge contributes at most two sites. In each marked nonbridge B apply (1) with \(H_B\) consisting of its actual articulation vertices and its H-sites. Every vertex of B outside \(H_B\) keeps its degree in \(G_0\), hence in G, so every B-bivalent is in \(H_B\). Any cycle in \(B-H_B\) belongs to a selected component of \(G-H\) and misses the band. Summing (1) over marked blocks proves the cut-size bound in (2). Articulation vertices counted multiple times only overestimate the payment.

An unmarked nonbridge block contains no H-site and has at most two articulation vertices. Use just those vertices in (1). The rest is full, and no band cycle occurs there. Thus each unmarked block has at most \(3E_L\) sites. A remaining cycle of \(G_0-H'\) stays in a single old unmarked block, since every simple cycle of a graph is contained in one block. There are no cycles in a remaining bridge. This proves the circumference bound. No component of \(G-H'\) originating in a selected component can use vertices outside \(G_0\), since H was deleted. This finishes the local reduction.

The reduction is purely local to the chosen components and uses the **actual** block forest of \(G_0\) including the real H vertices. Using the block forest of \(G-H\) alone would be wrong: many leaves there can share one original label, and their count need not be O(h).

## 2. Single-exponential path and cycle payment

Use [local path pricing, §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/2339f19a9d5ca591d3c8148d95ee295c3affd106/Research/Erdos64/work/astra63/local_path_cut.md). Its polynomial cost at a circumference cut \(M\) is \(B(M)=C M^C\), with an absolute \(\eta>0\). Let a disjoint family of physical paths or cycles meet only the chosen band-free components off H; the members may also use H. Let their lengths be \(r_i\), and let every path's true terminal interval excess be at most \(e_i\ge0\); set \(e_i=0\) for a cycle. It suffices to bound the excess on substitutions simultaneously private from the other members. Write t for the number of paths plus cycles shorter than \(M_L\).

Use the enlarged cut in (2), marking just the selected components that survive off it. The same paths and cycles are prescribed in the original G. Their touched surviving components have circumference below \(M_L\), so the local path-price theorem gives
\[
                 \sum_i(\eta r_i-e_i)_+
                       \le C B(M_L)(E_L h+t).
\]
Since \(B\) is polynomial, increasing the exponent and constants if necessary yields
\[
       \boxed{\ \sum_i(\eta r_i-e_i)_+\le
                    B_{\rm band}(L)(h+t),\qquad
                    B_{\rm band}(L)=2^{C_1 L^{a_1}}.\ }       \tag{3}
\]
We use the same notation with the factor \(1/\eta\) absorbed in \(B_{\rm band}\) for the **total physical cycle-length** bound when every source is a cycle of length at least \(M_L\). Thus in that case total source mass is at most \(B_{\rm band}(L) h\), with no term for the number of source cycles. The singly exponential loss is essential: applying a general exponential *order* bound at circumference \(M_L\) would give an unnecessary double exponential. We have used only local signed path/cycle pricing at the new threshold, not a global order claim for arbitrary selected components.

This generalizes [Pass 515](Pass-515.md) and [Pass 519](Pass-519.md) in a different way. The selected components may contain very long cycles, even though they contain no cycle in the designated polynomial band. The price paid for this freedom is a singly exponential polynomial rather than the earlier polynomial in L. Equation (3) imposes no condition on the total order or longest path of the remote components.

## 3. Quota against a packing restricted to the polynomial band

In G let X be a protected nonempty set of x vertices including every original low site. Take W to be the union of any **inclusion-maximal** packing of vertex-disjoint physical cycles whose lengths are in \([L,K_L]\) in \(G-X\). Thus every such cycle of \(G-X\) meets W; W need not meet longer cycles disjoint from its vertices. Each target cycle has physical length at most \(K_L\).

Take disjoint source cycles \(Q_i\) in \(G-X\) with lengths \(s_i\ge T\), where
\[
                        T\ge M_L,\qquad
                        T\ge 2 K_L b B_{\rm band}(L),           \tag{4}
\]
for an integer source quota \(b\ge1\). Put each whole source cycle in one source group of capacity b, and **each whole target cycle** in one group of capacity one. Use the split-vertex network of [Pass 515 §3.3](Pass-515.md#33-a-stronger-quota-theorem-for-whole-source-cycles), with unit physical vertex capacity, allowing transit through other source cycles and stopping at the first target. Shared source-target sites are permitted as trivial routes.

Then all source cycles which do not receive the entire quota in a maximum flow have **total original cycle mass at most**
\[
                              2 B_{\rm band}(L)x .             \tag{5}
\]
Every unit of served quota ends on a different actual target cycle, not merely at a different vertex or bin of the same old long cycle.

Here is the cut proof, including the unused source groups. Let a minimum cut have value t and remove k0 source quota arcs at cost \(bk_0\). Omit those k0 cycles from the source bank to which the bound is applied; do not delete their vertices. Delete X, all cut physical vertices, and each entire target cycle whose group arc is cut. This makes a set H of order at most
\[
                             x+K_L(t-bk_0).
\]
Any surviving component off H which meets a surviving site of an uncut source group avoids W. Otherwise reach the first uncut target along a path in that component; those vertices and arcs are still available in the network and would contradict its cut. This uses the ability to transit other source rims. Consequently every such component has no cycle in \([L,K_L]\); any such cycle would have to meet W by maximality, and all its W sites are absent. Components unconnected to the remaining source bank are irrelevant.

Apply (3) to the original uncut source cycles, all of length at least \(M_L\), giving for their total original mass \(m_u\)
\[
          m_u\le B_{\rm band}(L)[x+K_L(t-bk_0)].
\]
If k is the total original number of source cycles, \(t\le bk\). By (4), \(K_L B_{\rm band} b(k-k_0)\le m_u/2\), so \(m_u\le2 B_{\rm band}x\). Every source-group arc cut in a minimum cut is saturated in a maximum flow. Thus any underserviced source lies among the uncut groups and (5) follows. All source routes are physically disjoint, but a route can pass through another source rim before we enforce the crossing repair. Do not infer that the targets are disjoint from the original source bank.

A direct-access variant permits no internal source or target site (delete network arcs entering sources and leaving targets), with all source groups of size at most A and capacity one, as in [local path cut §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/2339f19a9d5ca591d3c8148d95ee295c3affd106/Research/Erdos64/work/astra63/local_path_cut.md#4-simultaneous-access-without-crossing-other-source-rims). Shared vertices give trivial routes. A minimum cut of value t has physical expansion cost at most \(\max(A,K_L)t\); deleting X and these sites, a contrary path from any uncut source site to W can be trimmed at the last source and first target. Hence again (3) gives
\[
                  t\ge \frac{m/B_{\rm band}(L)-x}
                                  {\max(A,K_L)}               \tag{6}
\]
for original disjoint source cycles of total length m, each at least \(M_L\). This version preserves separated original source tips by choosing balanced consecutive source bins, while every target group remains an entire short cycle.

## 4. A scale-separated robust consequence in an ordinary raw body

Let Y be an actual ordinary two-port body of order below N and true maximum terminal path length p. Fix \(0<\epsilon<1\). Use a protected cut X of \(x\le p^{1-\epsilon}+2\) sites, containing both poles. The robust [long-cycle packing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2339f19a9d5ca591d3c8148d95ee295c3affd106/Research/Erdos64/work/astra63/polynomial_cut.md#7-many-long-cycles-even-after-arbitrary-damage) with, for example, parameter \(\epsilon/4\), gives at least \(k=p^{1-\epsilon/4}\) disjoint source cycles of length at least \(p^\delta\), for some fixed \(\delta>0\), for sufficiently large p. Their lengths are at most \(2p\) by the true two disjoint approaches from the poles to a cycle.

Choose \(L=\max(4,\lfloor(\log_2 p)^\alpha\rfloor)\) with fixed \(\alpha>0\) small enough that the exponents in both (1) and (3) give \(E_L,B_{\rm band}(L)=p^{o(1)}\). For instance take \(\alpha<1/(2\max(a,a_1))\). Then
\[
                K_L=(\log p)^{O(1)},\qquad
                M_L=p^{o(1)},\qquad K_L B_{\rm band}=p^{o(1)}.
\]
Take quota \(b=\lfloor p^{\delta/2}\rfloor\). Condition (4) holds at \(T=p^\delta\). Hence **almost all these long source cycles each have at least \(p^{\delta/2}-1\) simultaneous accesses to different actual target cycles of lengths \([L, K_L]\)**, with global target capacity one. The underserviced mass is \(p^{1-\epsilon+o(1)}\), so the number of underserviced sources is at most \(p^{1-\epsilon-\delta+o(1)}=o(k)\). In particular the network cannot satisfy the quota by letting a single giant target cycle swallow an entire long source rim as in the previous maximal-long-cycle formulation.

The target length is now polylogarithmic while the source length is polynomial in p; the two scales are genuinely separate. The target count itself may be enormous; the order of Y need not be O(p). The accesses can still be shared sites, and a source arc joining successive accessed target cycles may pass through other unselected W contacts; the earlier forest/ownership repair must be checked against these new target definitions. Also a cycle created by a length-increasing exchange could lie **outside** the target polynomial band and would not contradict maximum-cardinality inside that band. The full-packing rank argument of Pass 520 therefore cannot be imported without a new length license.

## 5. Scope and implementation checks

The marked-band theorem resolves the prior need to pay degree at an arbitrary initial mark; the added block-cut localization makes it useful with **remote components unrestricted** and avoids a second exponential. It licenses (5) and (6) for physically bounded target cycles rather than assuming that a maximal packing of all long cycles is already small-scale. This is the first application here of the new arbitrary marked-band result to a source-local access quota with a prescribed narrow target scale.

The synthetic controls check leaf and articulation bookkeeping including components disconnected from one another, the enlargement budget, the exact minimum-flow cut translation including shared sites and omitted source groups, and the scale arithmetic. They do not independently prove the marked-band or local-price theorems. No unrestricted proof, counterexample, absolute ceiling, or new Lean closure is claimed.

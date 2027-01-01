# Expansion below the five-elevenths rate by cutting only incidence edges

1 January 2027 UTC. This combines the [finite chain calculation](expander_chain_scale.md) and [aggregate heavy-link test](long_links.md). A high-degree class center can have many contacts. We bound the **diameter** of a group of light classes instead of limiting the number of its contacts. One can then charge the shared names of only the classes participating in the final simple cycle, without paying for a physical cut through the center.

## 1. Result and qualifications

Let N be a numerical one-defect cutoff, possibly infinite, so that no nonempty simple dyadic-free graph of order strictly below N has minimum degree at least two with at most one bivalent. For a simple dyadic-free X of order \(2\le u\le2N\) and with d sites below degree three, for each fixed \(0<a<5/11\),
\[
                  \boxed{\operatorname{exp}(X)
                           \le C_a(d/u+u^{-a}).}                  \tag{1}
\]
Expansion counts distinct outside neighbors for sets of size at most half. At either actual order minimum of order n one obtains \(o(n^{-a})\) and a balanced separator of size \(o(n^{1-a})\) for every such fixed a. These are written consequences of the local price inputs in [the finite-test transfer](expander_finite_test_rate.md#5-inputs-and-scope). In particular the argument does not use a uniform multiplicative margin above twice the minimum, a power estimate for disjoint physical paths, or the arbitrary-deletion rank estimate. There is no numerical evaluation or exclusion of a finite first failure.

Take \(a=1/(2+\gamma)\), \(1/5<\gamma<1/4\); this suffices also for smaller a by weakening. Work at integral \(u^{1/4}\le t\le C_0 u^a\) with expansion at least \(1/t,\ d\le C_1 u/t\) prescribed marks including the low sites. Write \(k=u/t\gtrsim t^{1+\gamma},\ L=\lceil\log_2(2u)\rceil=O(\ln t)\). Fix \(1/5<\theta<\gamma\). Use the [stable trials and price cutoffs](expander_finite_test_rate.md#1-estimate-and-scales) at this \(\theta,\gamma\). Their estimates require \(t^{1+\theta}L^{43}=o(k)\), which holds. We assume at most \(h\le t^\theta L^{10}\) previous exterior labels Y, all outside E, including any used before the main arithmetic. The skeleton of a current trial P is T, its true minimum prices \(d_e\le8t+1\), its cycle-price test cutoff \(tL^{22}\).

In addition to the bounded positive request and the earlier large-scale tests, we prove the signed request for
\[
            1/3<y\le1/2,\qquad 0<x<3y-1,\qquad
                          A=t^x,\quad B=t^y.                    \tag{2}
\]
Here a request means one positive integer in \([A,B]\) expressible using \(O(L)\) signed current offers with the prescribed individual activation conditions. No simultaneous use of the virtual terms is required.

## 2. Counting links when a signed range is absent

Suppose no such sum of at most \(40J\) terms exists, with J of [price stabilization](stable_palette.md#1-a-finite-stabilization-lemma). Then every edge has \(2d_e<A\) or \(2d_e>B\), called light or heavy respectively. No two actual prices p,p' on one edge have \(2|p-p'|\in[A,B]\). These are the [short theta comparisons](signed_shift_gap.md#2-literal-doubled-prices). Every simple T cycle with actual minimum cost in that range would give three signed current offers and is absent.

For each fixed \(\zeta>0\), the number m of heavy edges satisfies
\[
                            m=O_\zeta(k t^{1-2y+\zeta}).          \tag{3}
\]
Indeed suppose \(m\ge k t^{1-2y+\zeta}\) along an unbounded sequence, taking \(\zeta<y\) without loss. Apply [the aggregate link construction](long_links.md#2-exposing-the-right-comparisons) to all m links. Their open interiors are disjoint. Delete all their poles and all explicit labels in one graph, a list of size \(O(m)\), since \(m\gg k\). The terminal pairs at their first and last internal sites are in different components after this deletion. The original low bill is \(O(k)\) and the summed distance D is \(\gtrsim m t^y\). The actual order w satisfies
\[
                         w\le u\le m t^{2y-\zeta}.
\]
Use \(H=\lceil t^b\rceil\) with \(y-\zeta<b<y\), and a sufficiently small fixed \(\epsilon>0\) with \(b(1-\epsilon/20)>y-\zeta,\ b(1+\epsilon)<y\). This gives
\[
       wH^{\epsilon/20}=o(DH),\qquad
                   m H^\epsilon \ln^{1000}(2H)=o(D/H).
\]
These are precisely the hypotheses used in [the aggregate arming calculation](long_links.md#3-obtaining-many-long-clean-portions). The comparison on the actual labels is strict since \(m=O(u/t^y)=o(N)\). The single-bin orders are checked by dropping any oversized tests as there. Thus the [independent core menus in one link](long_links.md#4-the-correction-may-use-many-portions-of-one-link) supply a price subset of linear cardinality in its own maximum, contrary to the doubled-difference exclusion since \(A/B\to0\). This proves (3). Only the ratio of order to summed distance changed from the earlier high-price application.

## 3. A light forest inside small-diameter incidence groups

Use the classes generated by chains of cycles of minimum price at most B, overlapping on edges, with singletons for all other edges. A nonsingleton class has weighted diameter and weighted circumference below A by [the short-class argument](gap_support.md#2-how-many-shared-sites), since the generating cycles cost below A, and \(10A<B\) for large t. In particular a heavy edge is a singleton. There is more than one class since T has a cycle with \(\Omega(k)\) edges, by the [initial width argument](gap_support.md#4-a-coarse-path-with-many-heavy-steps) using expansion and the ten-cycle path cover.

Let I be the incidence graph of class centers and sites shared among classes. It has \(O(1+r)\) edges for r its rank by 3-connectivity of T, as in [the incidence proof](gap_support.md#2-how-many-shared-sites). Remove the m heavy centers to get \(I_0\). Its girth is greater than \(2B/A\). Indeed an incidence cycle through l class nodes gives an even edge set by joining the two indicated sites in each class on a true path of price at most A. It has nonzero contact parity in each of these classes. If \(l A\le B\), its decomposition into simple T cycles would have zero such parity, since each would be contained in a single class. The ordinary girth bound in [the light proof](gap_support.md#3-cutting-only-the-light-graph) gives rank \(O((1+r)A\ln(2u)/B)=o(1+r)\) for \(I_0\). Hence \(r\le2m+o(1+r)\) and \(I_0\) has \(O(1+m)\) edges.

Fix
\[
                1-2y<\nu<y-x,\quad
                0<\zeta<\nu-(1-2y),\quad s=\lceil t^\nu\rceil .
\]
These choices are possible by (2). Partition the nodes of \(I_0\) into connected groups of internal diameter at most \(2s\), with at most
\[
                     O((1+m)\ln(2u)/s)=o(k)                     \tag{4}
\]
crossing incidence edges. Here is a direct construction. In the remaining graph take any nonisolated root. Consider balls through radius s. At some radius strictly below s the number of outgoing edges is at most \(C\ln(2u)/s\) times the sum of the degrees in that ball. Otherwise its volume increases in each step by the factor \(1+C\ln(2u)/s\), impossible for large enough fixed C since even the original graph has polynomial order and \(s\gg\ln u\). Set the selected ball aside and repeat. The volumes charged over removed groups sum to at most twice the original edge count. Isolated nodes can be left alone. This proves (4). Every group is a tree or singleton since an extra edge in its distance tree would give a cycle of length at most \(4s+1\), less than the girth.

For each group having class centers form the **whole** light subgraph comprising the original T edges of all its classes. Its diameter is \(O(A s)\): travel between class centers along the group tree, paying at most A per center including the end portions. A connector node outside this group cannot belong to two of its classes, since the two incidences and a group path would give a cycle of length at most \(2s+2\). Thus the incidence graph of this group's whole classes is a tree with possible further leaves. Every simple cycle in the group subgraph lies in one of its classes, by the same closed-trail test on consecutive changes of class as in [the forest proof](gap_support.md#3-cutting-only-the-light-graph). Hence its weighted circumference is below A. Every simple path in this group subgraph has \(O(A^2s)\) edges. Compare with a shortest path joining its ends. There are \(O(A s)\) steps on the latter, and each excursion between successive visits to the original path skips at most A positions there, by one genuine cycle or a common edge. This proof needs neither an order bound on the group nor a bound on the number of shared sites at any of its class centers.

## 4. A cycle and the actual cost of its light visits

Delete only the actual site endpoint of each crossing incidence in (4). Include the previous \(o(k)\) exceptional anchors of [the chain selection](expander_chain_scale.md#2-selecting-the-heavy-parts), including the poles of heavily marked links there. This is a preliminary search. After a fresh pruning take the long projected T cycle of \(\Omega(k)\) edges as in that argument. Each light run belongs to one of the groups just constructed, since neighboring light classes on that cycle can change only at a site with both incidences uncut. The cycle cannot be entirely light since then its price is below A. Its number j of heavy edges satisfies
\[
                  j\gtrsim k/(A^2s),\qquad j\to\infty            \tag{5}
\]
because \(2x+\nu<x+y<2y\le1\). This uses the bound on arbitrary paths, not just geodesics. The total heavy price D satisfies \(D\ge jB/2\).

Each light run can now be reoptimized inside its **whole** group subgraph, using even the sites temporarily deleted for (4). We detail why different such choices can avoid one another at small cost. Let \(\mathcal D\) be the at most j groups visited by light runs. Form a bipartite graph W with these groups as nodes and a node for each site shared by at least two of these whole group subgraphs. Also include the endpoints of the retained heavy edges lying in at least one such group. Use one edge per incidence. Its girth is \(\gtrsim B/(A s)\). In fact at an incidence cycle with r' group nodes, for each group connect its two indicated contact nodes by a path of length at most \(2s+2\) in \(I_0\). Use one class from the group incident to each specified site and the tree path between the two class centers. If necessary simplify to the shortest path in this union. Its edges all have class endpoint in the chosen group, even if one of the contact sites was a discarded search site. Thus the r' paths are edge-disjoint and join cyclically. Their union contains an incidence cycle, so \(r'(2s+2)>2B/A\). This is only a test in \(I_0\).

Consequently W has \(O(j)\) edges. To see this, \(B/(As)\gg\ln u\) and W has polynomial order, so its rank is a vanishing fraction of its order by the girth estimate. For z site nodes and e incidence edges this gives \(2z-2j\le e\le (1+o(1))(z+j)\), since only heavy endpoints can have degree one. The result follows.

Within each participating group minimize the total price of its disjoint runs, retaining all prescribed pairs. Count all the W sites there other than the ends of its own runs as forbidden, **except** sites internal to an original run in this group. Such an exception is unique by simplicity of the original cycle and is forbidden to every other participating group. A retained heavy endpoint cannot be exempted this way. Thus the initial choices are feasible and all the new runs have disjoint open parts, also missing the heavy endpoints. By [the disjoint visit lemma](expander_visit_cost.md#1-the-linkage-lemma), since the sum of all the visit counts and forbidden occurrences is \(O(j)\), the total cost of the reoptimized light runs is
\[
                             O(j A s)=o(j B)=o(D).               \tag{6}
\]
Their concatenation with the unchanged heavy edges is one genuine simple cycle. The preliminary cut was paid at the site endpoints only. No claim that a large center can be physically deleted at unit cost is required.

## 5. The bin volume and the activation ladder

Use [the actual-chain calculation §§2–4](expander_chain_scale.md#2-selecting-the-heavy-parts), omitting a cheapest heavy link. Only (5) for the number of heavy links has changed. The distance after deleting the old labels is now
\[
                 D'=D+o(D)\gtrsim t^{1+\gamma+y-2x-\nu}.
\]
Before deleting those labels the original order of this test is \(O(Dt^{1-y})\), its low count at retained ordinary sites is \(o(D)\), and the number of old labels is \(h\le t^{\theta+o(1)}=o(D)\). These follow as before from (5)–(6), the original size bound per heavy link and the rejection of heavily marked links. Choose
\[
                  1-y<b<1+\gamma+y-2x-\nu-\theta .
\]
This is possible since \(2x+\nu<2y\). Also \(b>x\) since \(x<y\le1/2\). With \(H=\lceil t^b\rceil\) and a sufficiently small fixed \(\epsilon>0\), the two arming estimates (5) of that calculation hold. The same partial-link visit test gives the contradiction by ordinary cardinality, with all comparisons on actual subgraphs and the stated smaller folds. This proves the signed request (2).

The three established request ranges, together with a bounded positive request, are therefore
\[
 \begin{array}{c|c}
 0<y<1 &0<2x<y\\
 1/3<y\le1/2&0<x<3y-1\\
 1/2<y<1&0<x<y .
 \end{array}
\]
The first and the bounded request are [the chain proof](expander_chain_scale.md) and [the all-heavy argument](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial), respectively. In the first proof as used here at \(y\le2/5\), the inequalities \(3x<3/5<1+\gamma\), \(3x<2y\) and \(4x<1+y\) suffice for its j and bin estimates. Thus those tests do not need the former assumption \(\gamma>1/2\). The bounded request uses only \(\theta<\gamma\). The last range is [the aggregate result and its incidence test](four_ninths.md#2-a-gap-with-upper-exponent-greater-than-one-half).

Fix \(1/5<\rho<\theta\). Start at \(y_1=\theta\), take \(x_i=y_i-\rho\), \(y_{i+1}=x_i+\theta\) until \(x_i+\theta\ge1\). Avoid equality by the choice of \(\rho\). The positive increment is \(\theta-\rho\), so the list is finite. For \(y_i\le2/5\) one has \(2x_i<y_i\). For \(2/5<y_i\le1/2\), \(x_i<3y_i-1\). At larger \(y_i\) use just \(x_i<y_i\). Thus the successive scale ratios for [the actual-offset induction](expander_activation.md) are \(t^\theta\), also an eventual upper bound on the last ratio to \(tL^{22}\). The [finite-test installation and full-star proof](expander_finite_test_rate.md#3-installing-the-test-and-paying-low-sites) apply unchanged. Their working inequalities use \(t^{1+\theta}L^{43}=o(k)\), \(k\gg t\), and \(a<1/2\), all valid here. This proves (1) and the partition assertion. No bound on the order of a finite first failure is claimed.

## 6. Geometric controls

Run `python -B expander_groups_checks.py` with NetworkX. [The script](expander_groups_checks.py) rebuilds the retained and external incidence edges for 800 subfamilies of bounded-diameter groups, including cycles across groups. It checks 49,900 rational scale inequalities and the [quadratic light-diameter obstruction](expander_snake.md). [Receipt](expander_groups_checks.txt). The earlier [chain tests](expander_chain_checks.py) cover the short theta and cumulative signed comparisons. The scripts do not prove the underlying arming or cardinality results.

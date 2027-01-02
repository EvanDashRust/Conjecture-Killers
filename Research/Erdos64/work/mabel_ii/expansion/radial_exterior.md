# Exterior and quotient bounds with no restriction on the arities

2 January 2027 UTC. This removes the arity loss in [the exterior estimates](exterior_forest.md) when **all proper prices within each individual region** have bounded ratio. It also removes the need for bounds on prices that revisit other labels. The main step is a physical subdivision of each large incidence star using [the depth-first search](radial_incidence.md), [the uniform cut on its child regions](radial_joint_cut.md) and additional frozen sites. The analysis of quotient support is applied only in §6.

## 1. Statement

Take pairwise disjoint connected open regions \(Z_i\) off a set of true labels T in a common finite simple dyadic-free graph X. Use the actual tests \(G_i\) of [the incidence theorem](radial_incidence.md#1-simultaneous-bound), each of order strictly below N, with \(k_i=|L_i|\ge2\) distinct labels, \(z_i\) low open sites counting their actual incidences, and prices \(D_i,P_i\) the least and greatest proper lengths between **different** labels. Fix \(R\ge1\). Require
\[
              P_i\le RD_i,\qquad D_i\ge A_R(1+z_i)              \tag{1}
\]
for sufficiently large \(A_R\) depending only on R and the guarded signed inputs. There is no bound on \(k_i\), no comparison between the different price scales and no numerical order limit on the common host in the first estimate.

Let F be any actual subgraph off every \(Z_i\) containing T. Form the auxiliary graph J by adding one index node i with one edge to each \(x\in L_i\). Let \(C_i\) be the labels on cyclic edges of that star, and let \(\sigma(F)\) be the minimum number of edges in a subgraph retaining all the connections of F among labels. Then
\[
        \boxed{\displaystyle
           \sum_i |C_i| D_i\ \ll_R\
                     \sigma(F)+\sum_i(k_i-|C_i|).}               \tag{2}
\]
In particular if F is connected, **every** incidence is counted, so \(\sum_i k_iD_i\ll_R \sigma(F)\). The charge for a noncyclic incidence is constant, even at a very large scale.

Now assume the additional hypotheses of [the global estimate](exterior_forest.md#3-a-global-bound-in-terms-of-the-number-of-cyclic-incidences). Namely X is 2-connected of order \(n\le2N\) and has z sites below degree three, the \(Z_i\) are pairwise nonadjacent, induced with all their actual incidences, and F is the full complement. Use the [connected representative bound](expander_quotient_support.md#1-the-support-bound) with path exponent \(0\le\delta\le1/4\), \(p=1/(1-\delta),\ q=1+p\), including the trivial-path variant for \(\delta=0\). Put \(\ell=\sum |C_i|\ge1\). Then
\[
         \boxed{\displaystyle
             \sum_i |C_i| D_i\ \ll_R\
               z+n^{1/q}\{\ell\ln(2+n/\ell)\}^{1-1/q}.}         \tag{3}
\]
Under these assumptions each \(C_i\) consists exactly of the labels with at least one neighbor outside \(Z_i\). An unbounded number of entirely private labels is allowed and does not appear in (3).

## 2. A test off one short ancestor path

Use the child test on U in [the depth-first partition](radial_incidence.md#3-one-physical-test-at-each-unretained-subtree), writing D for its parent's \(D_i\). Its true labels L have pairwise distance at least D in \(G_i\). Its other contacts B lie on a real ancestor path P of length at most \(2RD\) disjoint from U and L. The child's own graph H keeps only edges with an end in U, including all its incidences to L and B. All proper prices are at most \(4RD\), B is nonempty, and every U star is intact. Ignore children without L contacts.

Fix \(c=1/5\). A true label in L is strong here when its H-distance to B is at least \(cD\). The following holds whenever
\[
                  |L|+\#\{\text{low U sites}\}\le \sigma_R D       \tag{4}
\]
at sufficiently small fixed \(\sigma_R>0\) and sufficiently large D. Each label gets a record to one assigned site in B. A group of records uses just one B site. For a single request in a group, use one of these alternatives.

* Join a strong label to the assigned site, or join the true ends of two different records in the group. These routes have value at least \(\gamma cD/2\), as in [the frozen-visit construction](radial_rail_cut.md#2-serving-every-remote-label-by-disjoint-clusters).
* Join one other label to the assigned site at fixed cost at most \(C_R D\). This includes additional singleton groups of **fixed** records.

Different groups are independent as regards the interiors of their variable sections. Fixed routes or portions may intersect, even sharing fixed edges, but every such edge has negative value. No true label occurs inside a variable section. The only possible P site on a route is its assigned contact at an end.

We give the details of including weak labels. At most
\[
                         H_0=2+\lceil 2R/(1-2c)\rceil
\]
labels of L are weak in this child. For each choose a shortest approach to B. The feet of any two are separated along P by at least \((1-2c)D\), since P is in \(G_i\) and the two labels have distance at least D there. No such approach can visit another L label first.

Let \(0<\omega<c\) be a smaller fixed threshold, to be chosen. Put in \(L_0\) the labels at H-distance less than \(\omega D\) to B. Give each a singleton fixed record along the chosen shortest approach. Mark all ordinary sites of these approaches and the \(L_0\) sites themselves, at most \(H_0(\omega D+1)\) marks. Restore every \(L_0\) vertex as ordinary in H, retaining all its incident edges to U. The new open part \(U'\) is connected, with at most \(H_0\) new losses, the outside path P is unchanged and the remaining labels are \(L'=L-L_0\) and B. All its proper prices are bounded by
\[
                           R'D,\qquad R'=4R(1+H_0) ,
\]
by splitting at the newly ordinary sites from \(L_0\). There is nothing further to do when \(L'\) is empty.

We need one detail of [the individual request lemma](radial_incidence_rate.md#2-an-individual-request-with-a-possible-extra-endpoint). Under its hypotheses with \(R',c\), it still works with m additional arbitrary marked ordinary sites if m is added to the low count in its smallness bound (3). Its proof first retains a graph on a bounded number of near labels with \(o(D)\) low sites on a denial sequence. To preserve the marks, freeze in its final block chain the blocks containing **any** of the marked sites too. The [summed frozen-block calculation](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites) then costs an additional \(O_\nu(m)\) at each fixed tolerance, preserving the proof. In particular variable interiors avoid every marked site. Let a be the resulting coefficient in its smallness bound. This uses only \(R',c\), independently of \(\omega\).

All \(L'\) sites are now remote at threshold \(\omega D\). Apply [the simultaneous prefix cut](radial_joint_cut.md#3-common-prefixes-in-a-single-forest) at remote parameter \(\omega\), so its target list Y is just B. Keep the components of the retained ordinary graph W and use the [shortest forest after contraction](radial_incidence_rate.md#paying-the-short-tails-just-once-per-request). This assigns groups to single sites in B and gives separate connected tests for the requested routes. The \(U'\) supports of different groups are disjoint. For a requested pair the test includes just one B end as a leaf if needed and restores all available \(L'\) incidences. It satisfies (5) of the contraction proof, now with ordinary low count bounded by
\[
   z_U+H_0+C_{R',\kappa}(|L|+z_U+H_0)+2\lceil\kappa D\rceil+1 ,
\]
where \(z_U\) counts the low U sites in H. Take \(\omega\) with \(H_0\omega<a/10\), then \(\kappa<\min(\omega/10,a/20)\), then \(\sigma_R\) so small in (4) that the simultaneous cut applies and the displayed low count plus \(1+|L|\) and all the marks fit within \(aD\) for large D.

A pair of different true labels or a strong label and its assigned site has distance at least \(cD\). The marked individual request lemma therefore gives the claimed value. For a single weaker \(L'\) end use any one fixed proper transit to its assigned B site through the test's connected ordinary part, of cost at most \(R'D\). Some of its sites may be marked. A used fixed record from \(L_0\) can meet the other routes only at fixed visits. This proves the asserted properties.

## 3. Expanding an incidence star into a tree with actual price charges

At each index use [the depth-first partition](radial_incidence.md#2-short-pieces-of-a-rooted-depth-first-search) with its \(c,\delta_0=\gamma c/16,\ J_0=3+\lceil4R/\delta_0\rceil\). Here \(\delta_0,J_0\) are the piece parameters, unrelated to the path exponent and the graph J. Take
\[
                    M_i=\lfloor b_R D_i\rfloor
\]
for sufficiently small fixed \(b_R>0\), and choose \(A_R\) large enough in (1) that \(M_i>8J_0\). Constants may decrease \(b_R\) and increase \(A_R\) below. Any unretained subtree has fewer than \(M_i\) labels and at most \(z_i\) low sites, so (4) applies. A small test with \(k_i<M_i\) uses just its original index node with all incidences assigned strong. The individual request lemma applies directly to each requested label pair by \(k_i+1+z_i\le aD_i\), increasing \(A_R\) if needed.

For a large test let \(s_i\) be the number of retained pieces and \(e_i\) the number of **all** strong records issued before removing repeated labels. The [retained leaf count](radial_incidence.md#4-two-counts-on-the-retained-pieces) and its [one-test forest argument](radial_incidence.md#5-a-projected-forest-with-the-extra-pieces) give
\[
   s_i\le \frac{J_0}{M_i-J_0}e_i,\qquad e_i\le k_i+s_i,\qquad
                      s_iD_i\ll_R k_i.                            \tag{5}
\]
Indeed on just the strong records the previous projection has one endpoint at the true label and the other at the retained piece of the assigned B site. Two records in one group request just one transit. The only change is that visits to all \(L_0\) sites have additionally been frozen. Every label with no strong record is near a retained piece, at most \(s_i\) labels by the same near-site count.

Keep **one** record per label, preferring strong. For a label with no record at all, its incidence into a retained piece gives a direct fixed edge to that piece. Count this as weak too. There are at most \(s_i\) weak incidences in all. Replace the index node in J by the tree of retained pieces, moving each incidence to its assigned piece. Each tree edge corresponds to the real depth-first edge between its pieces. There are no large-test label incidences left without a representation. Put \(s_i=0\) for small tests.

## 4. Price on every single circuit of the expanded graph

Give exterior edges value \(-1\). Within test i write \(h_i=\lfloor\delta_0 D_i\rfloor\), and use the following values.

* Strong incidences get \(gD_i\), where \(g=\gamma c/8\).
* Weak incidences get \(-R'D_i-h_i\).
* Tree edges between retained pieces get \(-1-2h_i\).

Every simple circuit has negative value. At a small index use one actual route between its two incident labels. At a retained piece visited via two records from the same group use the single route between their true ends. This pays their total charged value. In all other cases use the corresponding individual records and real inter-piece edges, joining the two required sites in each visited piece along its tree, at cost at most \(2h_i\). Each individual record has spare value at least \(h_i\) for this join, and an inter-piece edge has \(h_i\) reserved at each end. The assignment of one whole group to one piece ensures that at most one request is used per group. This remains true even if several retained pieces of a single index are visited.

Keep all fixed portions, including repeated uses of fixed edges, and compress the independently variable sections to edges of their true interval excesses. The result is an even multigraph. All interior traversals of each variable edge are private and avoid all other shared or fixed sites, by §2 and the disjoint ordinary subtrees. If the charged value was nonnegative, some simple circuit of the compressed graph has nonnegative value. It cannot consist of two copies of one repeated physical edge, which would both have value \(-1\). Expanding this **one** circuit gives a genuine simple cycle with all interval choices independent. Any digon lifts to at least three edges, since a physical unit edge available in a variable section cannot occur in another section or on any other fixed passage. In fact in §2 all blocks touching an original label or a marked ordinary vertex on a possible repeated edge were frozen, and all other edges of a variable section are private. Thus the physical prices contain a positive integer interval whose upper endpoint is at least twice the lower, a dyadic contradiction.

For use below, a binary even set of the original J extends uniquely to one in the expanded graph. At each split index the incidences used have even total cardinality. On each tree edge take the parity on one of the two sides of that edge. This is forced and restores even degrees, including at a tree leaf. Conversely contraction sends every even set to an even set and does not change any of its incidence bits. Thus the individual incidence coordinates are unchanged and the new internal tree edges have been priced only to justify their possible use.

## 5. Exterior cost

Replace F by a minimum forest preserving its connections among labels. The cyclic incidence coordinates are unchanged by [the exterior argument](exterior_forest.md#1-the-lower-bound). Sample a uniform binary even set of that original incidence graph and extend it on all the piece trees. Each cyclic incidence has probability one half of occurring. The expected number of exterior edges is at most \(\sigma(F)/2\). Every resulting even set has nonpositive value by §4, decomposing it into simple circuits **before** lifting. Write \(S=\sum_i|C_i|D_i\). The losses on weak incidences, including their missing positive credits, and on the extra tree edges are \(O_R(\sum_i s_iD_i)\) by the assigned values. Thus
\[
                       \tfrac12 gS\le\tfrac12\sigma(F)
                                      +O_R\Big(\sum_i k_i\Big)
\]
by (5). The implicit constant is independent of a final increase of \(A_R\) after choosing \(b_R\). Absorb the part \(O_R(\sum_i |C_i|)\) into the left side by (1) at sufficiently large \(A_R\). This proves (2).

## 6. Removing the remaining label cost in the whole host

Under the global assumptions, \(C_i\) is intrinsic to the individual region by [the nonleaf criterion](exterior_forest.md#2-which-contacts-are-charged-in-a-weak-side-partition). Namely \(x\in C_i\) exactly when x has an outside neighbor off \(Z_i\). In the physical graph the parity coordinate counting all \(x,Z_i\) edges is then nonzero on the cycle space, by joining such an edge to another through x and using connectivity off x. Conversely the coordinate vanishes if there is no other neighbor. For every physical even set, retaining all exterior edges and all these incidence parities gives an even set on J.

As in [the previous quotient proof](exterior_forest.md#3-a-global-bound-in-terms-of-the-number-of-cyclic-incidences), take a minimum connected representative of the joint image of the \(\ell\) incidence coordinates. Its rank is at most \(\ell\) and its cyclic edge count is at most a fixed constant times
\[
                   B(\ell)=z+n^{1/q}\{\ell\ln(2+n/\ell)\}^{1-1/q}.
\]
A uniform binary even set of that representative still uses each indicated coordinate with probability one half. Its expected number of retained exterior edges is \(O(B(\ell))\). Use the same tree extension and §4. The preceding calculation gives
\[
                 S\ll_R B(\ell)+K,\qquad K=\sum_i k_i .              \tag{6}
\]
This holds on every sublist, with its own quantities and the same n,z. Indeed the discarded interiors become part of the exterior, preserving the individual coordinate tests.

To remove K, put \(d=S/(2\ell)\), and keep only \(D_i\ge d\). These terms still carry at least \(S/2\) of the original left side. B is nondecreasing. On the retained list let \(K'\) count all its incidences. At each label of each retained test take the first \(\lfloor D_i/3\rfloor\) **ordinary** sites of one proper passage to a different label in that test. They form disjoint paths. In one test an intersection would give distance below \(D_i\) between two labels, and distinct tests have disjoint interiors. The true label endpoints are never counted among the chosen sites. By the [disjoint path input](radial_uniform_all.md#1-statement-and-order-convention),
\[
                     K'd\ll n\big((1+z+K')/n\big)^\delta .
\]
When \(K'<1+z\), (6) on this sublist already gives \(S\ll_R B(\ell)\). Otherwise \(K'\ll n/d^p\), including \(p=1\) from the trivial order count. Thus
\[
                S\ll_R B(\ell)+n(\ell/S)^p .
\]
If the last term dominates, \(S\ll_R n^{1/q}\ell^{1-1/q}\), since \(q=p+1\). This proves (3) in either case.

At \(z\le1\) the same inversion as in [the exterior tail calculation](exterior_forest.md#3-a-global-bound-in-terms-of-the-number-of-cyclic-incidences) gives
\[
              \sum_{D_i\ge t}|C_i|
                       \ll_R n\,t^{-q}\ln^{q-1}(2t),\qquad t\ge1.
\]
Consequently every fixed moment of order \(0<s<q\) has \(\sum_i |C_i|D_i^s=O_{s,R}(n)\). The bounded-ratio guard on proper prices is still essential to this argument. These are upper bounds on cyclic incidence mass. They do not establish that a given physical separator must have many such large prices.

[Finite controls](radial_exterior_check.py) and [receipt](radial_exterior_check.txt) test 6,436 even-set extensions, 2,480 preserved incidence statuses, 9,000 connector prices, 3,738 disjoint starting paths and the separated-class threshold arithmetic. Run `python -B radial_exterior_check.py` with NetworkX. These checks use synthetic graphs and do not establish the uniform analytic inputs.

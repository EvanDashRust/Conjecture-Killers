# A large terminal gap forces diameter inside a single central block

**Finite written theorem with the dependencies below.** Use the [ordinary full body and low core](all_terminal_trees.md) X,S, the low cutoff L and the gap size \(G\ge2L\). Assume the smaller-singleton test there on the nonbridge blocks with two contact directions. Let D be the maximum **ordinary physical diameter within one central block**, taking zero when there is none. There is an absolute constant A such that
\[
                           \boxed{G\le A\max(L,D).}               \tag{1}
\]
In particular along any family with \(G/L\to\infty\), at least one actual 2-connected block with three or more contact directions has diameter \(\Omega(G)\). There are no bounds assumed on the order of X, number of contacts, number of consecutive central blocks sharing sites, or ratio of excess to price. The result is conditional on the [priced bridge theorem](priced_light_bridges.md), including its cited comparison inputs. The constant is very large.

The test on smaller singletons is sufficient because every chain can then be represented by a unit or a true interval of excess at least one. It suffices to assume this conclusion directly for the **chains defined here**. On a least-order failed unit-surplus singleton under the actual two-lead test the smaller-singleton alternative is justified. This theorem does not assert existence of a wide gap in every such failure.

## The representation and the comparison used

Put \(D_0=\max(L,D)\). Use
\[
 R=100000,\quad n=4R+8,\quad
 C_n=24+4n(2n+1)+3\sum_{j=0}^{n-1}6^j,\qquad
 F_0=6 C_n(4R+6),\qquad A=F_0^R .
\]
We give a proof by contradiction for \(G>A D_0\). All comparisons are with the [one-defect minimum](terminal_comparison.md#exact-reduction) N. They use actual graphs of order strictly below N. A link is never treated as an edge of length one when testing a cycle.

We use the following slightly more general input to permit taking a subgraph once. The connected unit core S contains s,t. Every site and edge of S lies on some simple s,t path in S of length at most L. All edges of X between core sites belong to S. There is at least one component off S. Between any two distinct core contacts of one component, every passage with open interior nonempty inside that component costs at least G. Keep the full-body conditions on X. For each outside component the maximum central diameter is at most \(D_0\), and keep the chain tests below. We only need the indicated low witnesses in this formulation. No assertion that all paths of length at most L were used is required. These assumptions are available for the original S by [the low-core argument](proper_pair_trees.md#applying-the-obstruction-to-the-actual-core). The low witnesses imply core diameter at most L and every core bridge separates s,t.

For each component Y of \(X-V(S)\) work with the [contact subtree](https://github.com/EvanDashRust/Conjecture-Killers/blob/53300690ddee0bb5bb1819f6a48edadb249a950a/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-354.md) of Y with its contacts, without core edges. There are \(t_Y\ge2\) contact leaves, each representing a different site of S. Every block node belongs to that subtree, by the one-defect comparison on an omitted pendant side. Retain the following two types of nodes in an alternating tree.

* **Site nodes.** Keep all contacts, all sites of degree at least three in the subtree, and every site in the subtree adjacent to a central block node. The last rule includes sites of degree two shared by successive central blocks. A site inside a retained block but off the subtree is still kept as an actual vertex of that block.
* **Block nodes.** Keep every central block, with its actual graph and its distinct incidence sites. For each maximal remaining chain of noncentral blocks between kept sites take one degree-two block node. Such a chain includes at least one block.

As in [the tree reduction](all_terminal_trees.md#the-real-trees), every noncentral nonbridge block on a chain has two bivalent ends and all other sites full. A chain with k such blocks has at most \(k+1\) bridges. A chain without one is a single bare edge. Represent every other chain by a single edge between the retained sites using a true interval \([\ell,2\ell+1]\) with \(\ell>0\). Indeed removing the two leads gives excess at least three per tested block, and the real bridges cost at most \(k+1\) in total. The blocks can be used independently, since successive ones share just the chain attachment. The chain is a single connection of width \(\ell+1\). A retained site shared between central blocks incurs no extra edge and no price.

Take P to consist of S, the actual central blocks and the chain edges with their prices. Distinct regions meet only on S. Each circuit using chain edges has the full independent price test by substitution in disjoint interiors. P is simple. Within one tree different block nodes cannot share two site nodes. A chain joining two core sites would constitute an entire two-contact tree. In this case it is nonbare, and neither an adjacent core edge nor a second chain on the same pair is possible by the independent price test. A central block cannot contain two contacts, since \(D_0<G\). Indeed any path shorter than G between contacts would give a proper passage of cost below G by splitting at successive contacts.

In particular S has at least three sites in a surviving instance. Projecting connections after one site deletion shows that P is 2-connected. The projection merely replaces excursions through a chain by its edge, erasing a return to the same end if needed. Only s,t can have degree below three. Indeed a nonterminal on S has two core incidences and either its whole star in S or at least one outside incidence in P. A noncontact site of tree degree at least three has that many incidences. A retained degree-two site off S is incident with a central block, supplying at least two edges there alone.

## Why the two-edge cuts separate the marks

Fix \(L,G,D_0\) and take a least-order instance of the more general input above. This is just a finite subgraph descent. We claim that every edge cut of size at most two in P **separating chain ends** separates s,t. It is enough to consider ends of nonbare chains.

If no core edge crosses, the side away from S cannot contain such an end. In fact each chain end v off S has three edge-disjoint routes to S. At a site of tree degree at least three use three directions of the tree to different leaves. At a site of tree degree two take the chain direction and use the adjacent central block to reach two other incident sites by a two-fan from v, then extend in their two distinct directions. These are different tree branches. In all cases one may stop each route upon first reaching S. Paths in a chosen direction exist by connectedness of every traversed block. If just one core edge crosses it is a core bridge, which separates s,t.

Suppose two core edges cross and one shore J omits both marks but contains a chain end. Every region stays entirely on its own side, with all of its contacts, because none of its edges crosses. Restore the full regions. The same cut exists in X and each side is connected, since X is 2-connected with just two edges in this cut. J contains at least one whole region and core vertices. The two inside attachments x,y are distinct, since otherwise deleting their single site disconnects X. Completing the physical J by xy gives a 2-connected graph. After one deletion, passages outside J can be shortened to that connection or omitted when they return to the same site. The completion is used only for connectivity.

Thus the blocks of J form a chain between x and y. Every core witness visiting J uses both cut edges and gives an x,y section in the core. In particular all the chain articulations belong to S. An entire region in J, including its contact incidences, belongs to one nonbridge block of J. Indeed its off-core sites are connected and cannot be articulations. It has at least two distinct contacts, and each lies on a route through the region to another contact.

Choose a nonbridge block B containing a region, with its two chain ends \(s',t'\), and let \(S'\) be its part in S. B is a real graph, **without** any artificial closing edge. Every interior site of B has its full physical degree. Both chain ends have degree at least two in B, hence precisely two, else B gives a smaller one-defect graph. Each site and edge of \(S'\) lies on an \(s',t'\) path there of length at most L, by restricting the indicated low witnesses. The endpoints themselves are on such paths since every x,y passage traverses the block. Thus \(S'\) is connected and induced in B. Its outside components are whole original regions with unchanged contact subtrees, distances and prices. The smaller input is nonempty, simple and dyadic-free by being a subgraph, retains the strict order license, and omits at least s,t. This contradicts the choice of the instance. The cut claim follows. No full-body hypothesis is imposed on an arbitrary compressed shore.

## Deletions in the alternating trees

Write \(T=\sum_Y t_Y\), counting regional contact occurrences. In one tree, nodes of degree at least three have total degree at most \(3(t_Y-2)\), by summing degree minus two. Sites of degree two are all incident to central blocks, hence number at most \(3(t_Y-2)\). So there are at most \(5t_Y\) site nodes. In a bipartite tree with v site nodes, the sum of degree minus one on the block nodes equals \(v-1\). Each block node has degree at least two. Consequently the sum of their degrees is at most \(10t_Y\).

Root each tree at a contact and define levels on block nodes by counting block nodes from that root, including the current one. Delete one common residue class of these levels modulo R, choosing a class with smallest total degree. At most \(10T/R\) block incidences are paid. For a deleted central block remove its edges and the vertices not among its incidence sites. For a deleted chain remove the representative edge. Keep the site nodes, marking every incidence site of each deleted block. In particular shared sites are never split into copies. In each surviving tree component a simple tree path uses at most \(2R+1\) block nodes, by taking its two portions from their least common ancestor.

Put \(D_j=F_0^j D_0\), \(0\le j\le R\). Among the R disjoint intervals \((D_j,D_{j+1}]\) choose one such that the nonbare chain nodes with widths in it have total degree at most \(10T/R\). Delete them also, marking their ends. Write
\[
              E\le20T/R
\]
for the total incidence cost of both deletions. E is integral. On the remaining graph mark also s,t. At most \(2+E\) sites are marked. Every unmarked site retains its entire star of P. In each component every cut of size at most two separating remaining nonbare chain ends has a mark on each side. Otherwise its unmarked side has exactly the same outgoing edges in P and neither original mark, contrary to the cut claim.

## The two metrics after deletion

Call the surviving nonbare chain edges of width greater than \(D_{j+1}\) links, and let m count them. Every other nonbare chain has width at most \(D_j\). Keep its lower price \(\ell\) and upper \(2\ell+1\le2D_j\). Use the lower price first. The retained blocks and unit chains still give genuine physical paths.

In a surviving exterior tree component after removing the links as well, each site is at distance at most
\[
                            (2R+2)D_j
\]
from any other there. Follow the unique tree route, charging each central block at most \(D_0\) and each remaining chain at most \(D_j\), including any first and last block containing an interior site. If it contained two contacts of that region, the route between them would yield an actual passage of length below G, impossible. Thus every such component attaches to S at most once. This argument is **within each original region**, even if contacts repeat across regions.

Two consequences follow.

1. Starting with one tree per region, removing a block node costs at most its degree in new components, and removing each link costs at most one. The final number of tree components must be at least T. Thus
\[
          m\ge T-\#\{Y\}-E\ge T/2-E .                            \tag{2}
\]
Site nodes are counted even if isolated at this step. They are still distinct within their own tree.
2. Each nonbare chain remaining on the light side is a bridge in that light graph. A return would require two contacts in the same light tree component. Every nonbridge light block is a unit subgraph of a central block or of S, with full comparison below N. The light diameter in each component is at most
\[
                       \Delta=(4R+6)D_j ,
\]
since two attached portions can use a core path of length at most L. This also bounds the two chosen prices at each light bridge. The true maximum need not obey this bound.

After contraction of the light components, the simple paths of the quotient have at most n vertices. Before identifying the core contacts, each exterior piece is a tree of contracted light parts with surviving links between them. Its paths have at most \(2R+1\) edges by the layer deletion. The only further identification is that **all** light parts meeting S become one site. Upon removing that site any path lies in one of the preceding trees. A simple path can visit the site just once, giving at most two such subpaths, the site itself and the edges to it. This proves the stated bound \(n=4R+8\), also for components disjoint from S.

## The contradiction

Apply [the priced bridge bound](priced_light_bridges.md#statement) to the surviving graph component by component. The minimum link width exceeds \(D_{j+1}=6C_n\Delta\), all price tests lift in the original private chains, and the mark conditions were just proved. Equations (1) of that bound and (2) here give
\[
            T/2-E\le m\le596(2+E),\qquad E\le20T/R.
\]
In particular \((1/2-11940/R)T\le1192\), so \(T<3200\) and \(E<1\). Both deletions were therefore empty. Now P itself is 2-connected, \(m>0\) by (2), and only s,t are marked. This is impossible by the two-mark part of the same bound. This proves (1).

## A positive fraction of the contact count in the original input

One can charge many central incidences **in the given graph**, without transferring any estimates back from a possibly tiny minimal subgraph. Assume \(G>AL\). In the full representation let
\[
     B=\sum_{K:\ {\rm diam}(K)\ge G/A}\deg_{\mathcal T}(K),
\]
where the sum is over central block nodes and the degree counts their distinct directions in the contact subtree. Then
\[
                                 T\le2700 B .                    \tag{3}
\]
This is a count of directions, not of distinct exterior components, actual core sites or disjoint large blocks.

In fact (1) gives \(B\ge3\). Call the blocks in the sum large. Mark s,t and the incidence sites of all large blocks, still using **all** of P. A large block could have several core contacts before the deletion. The three-route argument only needs distinct branches, stopping at first core hits. Simplicity of P also persists, since the central edges are original edges and any new parallelism from a compressed chain would give the forbidden two-edge interval test. Every cut of size at most two separating nonbare chain ends has a mark on both sides. To see this, repeat the cut argument for an unmarked shore. The only possible case has both cut edges in S and a whole external region enclosed. No enclosed region contains a large block, since its incidence sites would remain enclosed too. The same restriction to an actual nonbridge block of the shore gives a smaller input with the original L,G and all central diameters **strictly below** \(G/A\). It satisfies the more general low-witness hypotheses of (1), as proved in that descent. This contradicts (1) directly. Here we used the theorem on the smaller input, with no minimality assertion about the original graph.

Now delete every large block node, retaining and marking its incidence sites just as for a layer deletion. Choose \(D_0\) as the maximum of L and all the other central diameters, so \(G>A D_0\). Apply both other deletions in the original trees with their original depth labels and width tests. The degree and diameter counts still work, since the only retained central blocks are small. Duplicated deletions are counted just once. Thus \(E\le B+20T/R\), there are at most \(2+E\) marks, and (2) still holds. The bound \(m\le596(2+E)\) holds even if there are no links. Consequently
\[
           (1/2-11940/R)T\le1192+597B\le(1192/3+597)B ,
\]
which implies (3).

## Checks

The [control script](check_central_diameter.py) with its [receipt](check_central_diameter.txt) uses shorter periods to exercise actual layer and band deletions on 2,400 random incidence trees. It checks the projection after identifying all the surviving contact parts, the link budget and shared central sites. It tests the stated constants separately. These are synthetic topology checks and do not assert physical realizability. The [independent review](central_diameter_review.md) gives another verification of the subgraph and bridge arguments. The new estimates are written deductions under the prior comparison hypotheses.

## Scope

The diameter conclusion is on a single **physical** block. It does not assert that two of its contacts have large intrinsic separation. For example, a long cycle could in principle have exits at nearby sites. Nor does it assert a circuit of comparable size in a logical skeleton obtained by opening that block again. The more direct [terminal-tree exclusion](all_terminal_trees.md) has a better threshold when there are no central blocks at all. No lower bound on the gap of an arbitrary first failure, no universal upper bound on a finite least order and no unconditional resolution follow from the argument alone.

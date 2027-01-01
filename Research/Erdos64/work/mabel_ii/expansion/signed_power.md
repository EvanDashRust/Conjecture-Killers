# The signed-distance bound at arbitrary connectivity

1 January 2027 UTC. We remove the ambient moment hypothesis of [the folded path proof](moment_deletion.md) without charging the actual incidences of the deleted sites. The first step clips the budget before taking bins. The second keeps serial regions whole until their own geodesic has been selected.

## 1. Result

Use the hypotheses of [the aggregate signed distance theorem](../../astra63/aggregated_signed_distances.md#1-result), allowing \(n\le 2N\), arbitrarily many components and arbitrary degrees. In the dyadic-free simple starting graph G delete h vertices Y and prescribe a pair in each of m distinct remaining components. Write \(d_i\) for those distances after deletion and \(E_i\) for the largest upper endpoint minus twice the lower endpoint of a consecutive interval of ordinary simple path lengths between the specified vertices. Count z vertices of degree below three **before** deletion, just among the selected components. Use
\[
  0<\delta\le 1/4\quad\text{from the path estimate},\qquad
  \tau=\delta/4,\qquad \beta=1/2+\tau^2/10^5,\qquad r=1+h+m .
\]
Then for absolute constants \(c,C>0\)
\[
    \boxed{\displaystyle
                  \sum_i(c d_i-E_i)_+
                             \le C\{z+n^{1-\beta} r^\beta\}.}    \tag{1}
\]
For the exact path input see [all-scale paths §1](../../astra63/all_scale_paths.md#1-the-result). The numerical exponent is not evaluated since \(\delta\) is not evaluated. Compared with [the near-square theorem](../../astra63/near_square_signed.md), the exponent of \(r/n\) now strictly exceeds one half. This proof uses both its earlier price machinery and the separate disjoint path theorem.

## 2. An arbitrary number of deficiencies in a 2-connected host

First suppose G is 2-connected. In this step let \(z_0\) count **all** original low sites. We prove (1) with \(z_0\) on the right. Later we pay these counts over the selected blocks. If \(r>n\) the estimate follows by \(E_i\ge-d_i\) and \(D=\sum_i d_i\le n\). Set
\[
                  X=\min\{n/r,(n/(1+z_0))^{1/\beta}\}.
\]
For \(X=O(1)\) there is again nothing to prove. To contradict a failure of (1) restrict to the terms with positive loss, retaining the original r as an upper bound. As in [the bin argument](moment_deletion.md#2-bins-with-sparse-cuts) it suffices to give \(\sum E_i\ge c_1 D\) when \(n X^{-\beta}=o(D)\), since \(n X^{-\beta}=\max(n^{1-\beta}r^\beta,1+z_0)\).

For every family of k disjoint paths in G the summed order is at most
\[
                  Cn\left(\frac{1+z_0+k}{n}\right)^\delta .
\]
All paths are in the original block. In particular the number of paths in such a family with at least T vertices is bounded by
\[
     C' n\left(T^{-1/(1-\delta)}
                    +T^{-1}((1+z_0)/n)^\delta\right).
\]
Indeed apply the preceding estimate to just those paths and separate the cases of their count above and below \(1+z_0\). Define the clipped budget
\[
                \mathcal W_X(F)
                    =\max_{\mathcal P}\sum_{P\in\mathcal P}
                           \min(|V(P)|,X)^{1+\tau}.
\]
It is superadditive over disjoint subgraphs. Summing the tail estimate over dyadic T up to X, and using \(1+\tau<1/(1-\delta)\) and \(\tau<\beta\delta\), gives
\[
                 \mathcal W_X(G)\ll
                 n\{1+X^\tau ((1+z_0)/n)^\delta\}\ll n.           \tag{2}
\]

Take all the parameters in [the folded proof §2](moment_deletion.md#2-bins-with-sparse-cuts) from this X, with n in place of the volume factor V in (3) there. Those three inequalities follow as written using \(r\le n/X\). The Menger cuts involve paths of at least \(\lfloor R/2\rfloor<X\) edges and hence still cost \(O(n/R^{1+\tau})=o(D)\) by (2). Discard bins with clipped budget larger than \((H/2)^{2+\xi}\). This costs \(o(D/H)\) bins. On every remaining K the clipped budget is the **full** budget, since
\[
                      (H/2)^{2+\xi}<X^{1+\tau}
\]
for large X by \((1/2-2\epsilon)(2+10\epsilon)<1+\tau\). Even one path of at least X vertices would violate the discard rule. All later matching, arithmetic and placement arguments in [the folded proof §§3–4](moment_deletion.md#3-why-the-ordered-pricing-argument-still-applies) thus have their exact hypotheses. This proves the assertion with \(z_0\) for a 2-connected host.

## 3. Separating branching blocks from the serial passages

Now take an arbitrary G. Keep just the selected components of \(G-Y\) together with the original Y, retaining all edges meeting a selected component. This graph has at most \(z+h\) low sites, and every selected star is unchanged before deleting Y. Use its actual block/site incidence trees, with a center for every block including bridges, and a node for each physical vertex. Work in components containing prescribed pairs. Mark Y and all prescribed sites but **do not** mark every low site. We need a segment count \(O(r)\) even if \(z\gg r\).

In each tree take the minimal subtree connecting these marked sites. Every center in it has degree at least two. All leaves are marked. The total degrees at branching nodes and at marked sites are \(O(r)\). Call the branching centers and the centers adjacent to marked sites special. Their number and summed degrees are \(O(r)\). Split the remaining centers into chains between actual sites by breaking at marks, at branching sites and next to special centers. In each chain the consecutive blocks are joined at actual unmarked sites and all its centers have degree two in the retained tree. There are \(O(r)\) chains. Include all the vertices and edges of each selected block in its own chain or special unit. Their summed order is at most \(2n\) by the block tree identity.

For their original low counts, sites occurring in more than one unit cost \(O(r)\) occurrences. Indeed all transitions between units are at branching sites, marks or neighbors of special centers. Sites that are low in the initial graph cost at most \(z+h\) more. Any further new low site has lost an incidence into an omitted branch of the original tree. For each such site take one omitted side attached just there. These sides are disjoint off their attachments and contain no marks. If an open side has no original low site, the side including its attachment is a one-defect test after pruning a possible leaf at that attachment. It therefore uses at least \(N-1\) open sites, so this happens only \(O(1)\) times since \(n\le2N\). Other sides cost at most \(z+h\) in number. This bounds the total low count in all units by \(O(z+r)\), without charging each intermediate joint of a long chain.

Each selected shortest path traverses precisely the units on the tree route of its ends. A special block contributes a path between its prescribed entry and exit, possibly with Y sites deleted from that block. A chain when used has no Y site, is used from one end to the other, and can be used by only one selected pair. Unused branches of the incidence tree cannot give alternative passages between different points of a unit. Within a special block, visits from two different selected components lie in distinct components after deletion of its own Y sites. Indeed a connection inside the punctured block would join the two selected components in \(G-Y\). The total number of these visits is \(O(r)\). For example at a center different visits use distinct retained incidences. The total number of occurrences of Y is \(O(r)\) by the same degree count.

Apply §2 in each special nonbridge block with these paired visits. A bridge costs at most one edge. Summation by Hölder and the preceding order and low counts gives total positive losses at most \(O(z+r+n^{1-\beta}r^\beta)\). For \(r=O(n)\) this is of the required size. No prescribed connecting path from a special block to its exterior was used in the signed test.

## 4. Why the same estimate holds in the remaining chains

For each used chain j let \(l_j\) be its true end distance, \(e_j\) its best interval excess and \(v_j,z_j\) its order and low count. In particular \(e_j\ge-l_j\). Put \(D_j=1+\lceil\log_2(1+w_j/l_j)\rceil\) where \(w_j\le v_j\) is the greatest interval width. We have
\[
                        \sum_j D_j\ll r\ln(2+n/r)
\]
by concavity. Use the [disjoint escape proof](../../astra63/signed_escape_without_width.md#3-disjoint-escapes-in-separate-bands) with [its order extension](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison). At a sufficiently small absolute \(\kappa>0\), if \(e_j\le\kappa l_j\) and \(z_j+D_j\le\kappa l_j\), there are \(\Omega(l_j)\) disjoint paths each of order \(\Omega(l_j/D_j)\) starting on the selected geodesic, with no internal geodesic visits. This is the intermediate path conclusion of that proof. In the order extension at most two sections of order at least N are left fixed in the interpolation, with the band constant increased as there.

The geodesic visits every joint between consecutive blocks in its chain. Thus each extracted nontrivial path belongs to one nonbridge block. Indeed it cannot pass through any such joint internally, and a bridge on the chain is itself part of the geodesic, giving just one step if used alone. Decrease \(\kappa\) so the extracted paths are longer than three edges. Drop their two end sites. This leaves disjoint paths still carrying a constant fraction of their lengths and avoiding shared chain contacts. Each is in a block of the original graph of §3, regardless of whether the chain itself has any exterior bypass.

Let D be the sum of \(l_j\) over the chains just tested successfully for extraction. Using \(\Theta(l_j)\) of the paths per such chain, [all-scale paths](../../astra63/all_scale_paths.md#1-the-result) on the initial graph of §3 and Cauchy–Schwarz give
\[
           D^2\ll \left(\sum_j D_j\right)
                         n\left(\frac{1+z+h+D}{n}\right)^\delta .
\]
If the host was restricted to selected components plus Y, its order is at most n and \(1/N\le2/n\), so this use of n only increases the bound up to an absolute factor. Either \(D=O(1+z+h)\), or
\[
                   D\ll n\left(\frac rn\ln(2+n/r)\right)^{1/(2-\delta)}
                       \ll n^{1-\beta}r^\beta .
\]
The last inequality uses \(\beta<1/(2-\delta)\). All other chains with a positive loss at slope at most \(\kappa\) have length \(O(z_j+D_j)\), summable at the same target with the added z term. This proves the required estimate for the chains.

Finally on each terminal path choose the indicated interval in every traversed unit. They concatenate into genuine simple paths, since a tree route in a block decomposition meets distinct units only at the prescribed successive joints. A visit to another articulation within a unit does not permit reentry through another branch. Deleted Y sites are never used. Each \(d_i\) is the sum of the measured distances and \(E_i\) is at least the sum of the chosen excesses. The sum of positive shortfalls at the smaller common slope is therefore bounded by the sum just paid. This proves (1).

The order and exponent transfers in this proof are mathematical deductions under the signed-escape, folded-apex and disjoint-path inputs. They are not evaluated finite certificates.

[Finite checks](check_signed_power.py) and [receipt](check_signed_power.txt) certify parameter margins by exact polynomial inequalities on \(0<\tau\le1/10\). On 3,708 fixtures they also compare actual simple path prices after deleting labels with sums of the independently measured block and chain menus. The fixtures test assembly, without assuming they are dyadic-free. See [robust rank](robust_rank.md) for the cycle-space consequence.

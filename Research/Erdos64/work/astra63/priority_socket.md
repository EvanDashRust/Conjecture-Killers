# A parallel test at an older socket, with a spare

31 December 2026 UTC. This test uses the whole continuing branch at a plain step as a third alternative. The resulting fresh comparison is made at one site of a genuine descent, with a copy of a subgraph lying further down. No two copies are interpreted simultaneously back in the original graph.

## 1. Single-price certification

This is the qualitative part of [Vivian 622 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/8017a864/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-622.md), included here to specify exactly the input used by the new comparison in §2.

Take a putative [plain row](plain_parity_images.md#1-data-and-claims). Pass to the retained sites of [primary plateaux](primary_plateaux.md) with menus \(A_i\) and primaries \(P_i\), without requiring the additional odd-step hypothesis. Then at all but \(o(n)\) of them
\[
       a,b\in A_i,\quad a+b\text{ a dyadic}
                          \quad\Longrightarrow\quad a=b=P_i .   \tag{1}
\]
Indeed use the same proof as [the bounded reverse witnesses](parallel_primary_grid.md#1-every-bounded-reverse-witness-has-a-common-central-origin) with both positions equal. In detail, mark every a having a partner b, and put \(x_i+a\) in the plus image. This cannot coincide with any \(G_j+S\) since that would realize S between distinct positions. The plus images of all marked entries are distinct: an equality at \(i<j\) would realize the sum \(a+b\) from i on using b there and the marked entry from j. Every retained primary is marked by itself. Thus there are only \(o(n)\) other marks, as claimed.

## 2. Arbitrary fixed charge at an earlier socket

Fix \(k\ge1\). Use consecutive plain sites \(i-k,\ldots,i\) with no interruption, satisfying (1) at i and the reverse-witness conclusion at all pairs in this window, even if different solutions require different prices. This excludes just \(o(n)\) such windows at each fixed k.

Let F be a genuine connected simple dyadic-free two-terminal graph, each terminal having degree at least one. Require at most one deficient vertex of F **apart from the terminals**. Let B be its terminal price set. Assume
\[
                             2k+B\subseteq A_i .                  \tag{2}
\]
For the application one uses a subpiece of the cap realizing these prices. Copies are allowed when their total comparison order is strictly below N. As in [the donor calculation](plain_subtree.md#the-input-tree), the unbounded row hypothesis implies \(N=\infty\), so every specific finite comparison has that privilege. In finite uses one must keep its order assumption.

One then has the exact finite list
\[
            B\cap\{P_{i-r}-2(k-r):0\le r\le k\}\ne\varnothing .  \tag{3}
\]
The statement is simultaneous for **all** F satisfying these conditions. No uniformity of the order of the copies, support choices or multiplicities of F is needed. If \(k=1\), then B must contain \(P_i-2\) or \(P_{i-1}\). On a constant-primary segment this says B hits P or the preceding even price.

To see this, take the genuine parallel body at the site \(i-k\), including its two original alternatives A and C, with endpoints u,v. Add a private copy of F between u,v, in parallel. The endpoints now have degree at least three. Only one interior defect is allowed. If it is a leaf, prune it, leaving at most one bivalent at its neighbor and preserving every terminal passage. The comparison is simple, since the two old alternatives have no direct edge: the first is a retained nonunit and the second has both leads. Any forced dyadic must cross F and one of the original alternatives. It cannot lie in the original body.

Here are all possibilities for the other price. The i-th body includes the continued alternative of prices \(C_i\) as well as \(A_i\). Each upper continuation through an intervening plain position adds exactly two. Thus the price meeting B is
\[
        A_{i-r}+2(k-r)\quad (0\le r\le k),\qquad
                   \text{or}\qquad C_i+2k .
\]
The last possibility would close an actual cycle in \(A_i+C_i\) by (2). At \(r=0\), (1) gives (3). At \(r>0\) the equation is
\[
        a+(b+2k)-2r\text{ dyadic},\qquad a\in A_{i-r},\ b\in B .
\]
The bounded reverse witness then gives \(b+2k=P_l+2(i-l)\) for some \(i-r\le l\le i\), proving (3).

## 3. At a rigid or serial interior

Let Y be the full interior pole of \(A_i\), before restoring the two leads. Apply §2 with \(k=1\) to **any** retained subgraph of Y still connecting its two terminals, with all internal stars full except at most one. In particular:

* Every first and every last edge in Y can be requested individually. Delete the other edge at that terminal. There is still a passage beginning with the requested edge, since the pole is a chain of ordinary blocks and every edge of its first or last block lies on a terminal passage. Only the lost edge's other endpoint can become deficient. If necessary keep the terminal component only.
* Any edge having an endpoint of degree at least four can be avoided, provided its deletion leaves the terminals connected. The same conclusion holds on deleting an entire private two-contact piece if the remaining terminal component has the stated degree property.
* If a prescribed first and last edge can occur together, the two unwanted edges may be deleted together whenever at most one internal site becomes deficient. For instance this works with distinct unwanted other ends when at least one is high.

Every requested passage here has **one of the same two prices** \(P_i-2,P_{i-1}\) in Y. Thus suppressing all other prices at a retained site does not remove any terminal incidence from the list of individually available initial and final edges. The conclusion is stronger than having some ordinary terminal passage through each, but it is not a simultaneous disjoint-passage assertion.

## 4. A prescribed path of choices in a second binary tree

For clarity suppose the full interior Y starts with k pure binary parallel levels. Every branch at these levels consists of one raw body with its two unit leads. Choose a path to depth k this way. At the r-th fork, \(1\le r\le k\), avoid any branch supplying the price \(P_{i-r}\) through that branch **including its own two leads**. At most one branch is forbidden, by closing the two alternatives. One can take either allowed branch.

The final chosen branch including just its own leads, of price set B, satisfies (2). Indeed before this branch one pays the outer cap's two leads and the preceding \(r-1=k-1\) levels of two leads each. It has full interior stars, and leaf terminals are allowed at the comparison socket. By (3), some resulting selection satisfies \(2k+b=P_{i-r}+2r\), \(0\le r\le k\). If \(r>0\), that selection would have charged exactly \(P_{i-r}\) at the chosen branch of the r-th fork, impossible. Therefore **every** such descent carries the primary \(P_i\) on its whole original route.

This proof uses k fixed before the limit. It gives no k that is guaranteed to be a power of the root price.

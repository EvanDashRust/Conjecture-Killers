# A finite rooted-tree obstruction for bounded and sublinear arm prices

30 December 2026 UTC. Independent finite counting argument. It needs the stated **actual tree** in the bare piece; a binary tree of arbitrary long virtual connections, or the unfolding of overlapping walks, is not covered.

## 1. Result

Take a finite rooted tree T with ordinary unit edges and an extra common site z. Each nonleaf has at least two children, except that vertices with one child are allowed when each has a direct edge to z. At each leaf there is a menu of positive lengths of actual paths to z, all internally off T. The arms of distinct leaves are private outside z. A single leaf uses just one path at a time. Require the resulting union to be simple and dyadic-free. Assume each leaf menu contains two consecutive integers and has cardinality at least \(\beta P\), where P is **that leaf's** maximum and \(\beta>0\) is fixed.

There are \(D_0<\infty\) and \(\epsilon>0\) depending only on \(\beta\) such that some leaf has depth \(d<D_0\) or maximum \(P>\epsilon d\). Equivalently, it is impossible that all leaves have arbitrarily large minimum depth and simultaneously all the maximum prices are negligible relative to depth. This permits nonuniform branching, arbitrary depths and an arbitrary number of price classes.

More generally if P has an absolute cap K, the density bound is unnecessary, and some leaf has depth bounded in terms of K. The absolute cap may concern only the **selected consecutive pair** per leaf in this version.

## 2. Weight and ancestor tests

Put unit mass at the root and split equally among the children of each nonleaf. The leaves receive total mass one. Fix a depth d and a common set of prices A available at a selected subset of those leaves. A test level at distance r above these leaves means depth \(d-r\). The following estimates are relative to the mass entering the highest tested level. Untested levels do not increase mass.

For \(a\in A\) and \(r=2^k-a>0\), selected descendants of a vertex at distance r can occupy at most one of its child subtrees. Otherwise their two arms at the **same** price a and the intervening tree path give a cycle of length \(2^{k+1}\). We use only k large enough that this is at least four. Thus at a branching vertex that has a selected descendant the test loses at least half the entering mass, in the sense that at most half can continue toward selected leaves. At a unary vertex the one child has all the mass.

Here is a uniform substitute for the latter loss. Consider distances r through \(r+3\) with \(r+3\le d\). Among all descendant vertices at distance r from the leaves, those that are unary have total mass at most half the entering mass. Indeed two such vertices in different child subtrees of a vertex at distance \(r+1\) would close a square using their direct edges to z. At distance \(r+3\) the corresponding two would close an octagon. And on any path toward such a unary descendant the vertices at \(r+3\) and \(r+1\) cannot both be unary, being distance two apart. To check the half bound at one starting vertex at \(r+3\), either it branches, retaining at most one child for this event, or it is unary and every relevant vertex at \(r+1\) branches, with the same bound at those vertices. All other level-r vertices with descendants are branching. Consequently at most
\[
                         \tfrac12+\tfrac12\cdot\tfrac12
                                 =\tfrac34
\]
of the entering mass can continue toward selected leaves after these four levels. Disjoint blocks of tested levels give the product of their bounds by conditioning at their top vertices successively. Different blocks are allowed to use different elements of A, since each chosen cost is available on every leaf of the class.

## 3. The stronger estimate for a consecutive pair

For \(c-1,c\in A\) take \(r=2^k-c>0\) and test the five levels at distances \(r,\ldots,r+4\). The first four levels encountered from above, through \(r+1\), have the \(3/4\) bound by using \(c-1\). At distance r a unary vertex cannot have a selected descendant. Its direct edge together with that descendant's \(c-1\) arm would give a cycle of length \(1+r+c-1=2^k\). Thus the price c forces a further factor \(1/2\). We have a factor \(3/8\) per block of five levels.

For c bounded by K there are at least \(\log_2 d-O_K(1)\) disjoint such blocks by taking consecutive values of k starting a sufficiently large fixed distance past \(\log_2(2K)\) and with \(2^k\le d/2\). This bounds the mass of leaves at depth d carrying that pair by
\[
                         O_K(d^{-\log_2(8/3)}).
\]
The exponent is strictly above one. Summing the bound over all \(c\le K\) and then over all depths beyond a sufficiently large constant proves the bounded assertion, even with leaves at unboundedly many depths.

## 4. Unbounded price classes

Fix an integer maximum P and the **entire menu** \(A\subseteq[1,P]\) at depth d. Select at least \(|A|/4\) prices at pairwise separation at least four by greedy increasing order. For each k with
\[
                               4P+8\le 2^k\le d/2
\]
use §2 for each of these prices. The four-level blocks are disjoint both within and between these k because of the spacing and the gaps between successive powers. Hence for \(P\le\epsilon d\), making \(\epsilon\) sufficiently small,
\[
 \begin{split}
 \Pr(\text{leaf at }d\text{ with this menu})
      &\le (3/4)^{(\beta P/4)(\log_2(d/P)-6)},\\
 \Pr(\text{leaf at }d\text{ with maximum }P)
      &\le 2^P(3/4)^{(\beta P/4)(\log_2(d/P)-6)}
       \ \le\ (P/d)^{\lambda P}
 \end{split}
\]
with \(\lambda=\beta\log_2(4/3)/8>0\). The last inequality is obtained by choosing \(\log_2(1/\epsilon)\) sufficiently large in terms of \(\beta\). Thus there is no factor depending on the size of the ambient graph or the number of possible terminals used for different costs.

Choose constant \(K>6/\lambda\). For \(K<P\le\sqrt d\) the sum over P at depth d is \(O(d^{-3})\) by a geometric series in \(d^{-\lambda/2}\). For \(\sqrt d<P\le\epsilon d\) it is \(O_\epsilon(\epsilon^{\lambda\sqrt d})\). Both bounds are summable over d. The remaining \(P\le K\) are paid by §3. Thus the mass of all leaves of depth at least \(D_0\) with \(P\le\epsilon d\) is strictly below one for \(D_0\) large enough. This proves §1.

## 5. Conditional application at a wing

Suppose one of the first-region cores contains such a rooted tree starting from an internal vertex on the old return and otherwise avoiding the return, with the unary edges and the prescribed leaf restorations in the successful fold at H. The tree, labels and all paths to the leaves must have the actual privacy of §1. At a leaf take a genuine nonbare slot to H, or a whole two-terminal restoration with a successful fold. Use the whole folded passage menu at that leaf. It has a unit pair and fixed relative cardinality by [the ordinary estimates](rigid_width_exit.md#2-a-bounded-number-of-real-splits), noting that such a folded terminal piece is an ordinary chain with at most two leads. Each price unfolds to some actual final label.

On a four-step crossing this yields either the inexpensive wire of [the four-step test](four_return_activation.md) or a genuine paid arm reached with a prefix at most a constant times its own maximum, except at a bounded price where the inexpensive pair again works. Use [the no-margin estimate](activation_without_margin.md) in the latter case, assuming the fixed receiver, position and path-bill conditions there. Choose a final label attaining the folded maximum. This conversion uses the paths in the tree only up to the **one selected leaf**. The proof of §1 does use genuine cycles between two leaves in the fold, which is why copying vertices at a merger of two different tree branches would be invalid.

## 6. A version with bounded delays between branches

Fix \(b\ge1\). Even without an edge to z at the unary vertices, there are constants \(\epsilon>0\) and \(P_0\) depending on b and \(\beta\) with the following property. Suppose every b consecutive nonleaf sites on a root-to-leaf path include a branching site. Suppose each leaf has maximum \(P\ge P_0\), menu size at least \(\beta P\), and a string of b terms in steps of two of **each** parity. Keep the original disjointness and dyadic exclusion. Then some leaf has \(P>\epsilon d\). The natural terminal application uses [ordinary parity runs](terminal_runs.md) at a sufficiently large fixed order.

For fixed d and a fixed menu A at maximum P take its more frequent parity, and a string
\(a,a+2,\ldots,a+2(b-1)\) of that parity. For each other element c of that parity and each \(4P+8\le2^k\le d/2\) the b distances
\[
                            2^k-(a+c)/2-i,\qquad 0\le i<b
\]
are consecutive integers. For any one of them, two selected leaves in different children of that ancestor are impossible: their true arm choices \(a+2i,c\) close a physical cycle of length \(2^{k+1}\). A nonempty selected path at that block has at least one branching vertex on it. Since at most one child per vertex can lead to selected leaves, this block of b levels retains at most one half the entering mass. At least a constant times \(\beta P/b\) disjoint blocks per k can be used by spacing c in its parity, since their initial positions are distinct on the integer line. Distinct k again use disjoint blocks.

There are at most \(2^P\) menus, so, for \(P\le\epsilon d\) with \(\epsilon\) sufficiently small, the probability bound of §4 holds with another \(\lambda=\lambda(b,\beta)>0\). Choose \(P_0>6/\lambda\), increasing it if necessary. The bound is summable over all such d and P with total below one. This proves the claim. A bounded delay along the actual paths, not just in an abstract decomposition tree, is required. This variant does not assert the needed density of branches when inactive subpieces are arbitrarily long.

# Matching marked endpoints in the branches of a block

In a connected finite simple dyadic-free graph T rooted at v put red and grey tokens at vertices, allowing repetitions. Suppose \(|T|<N\) for the [one-defect order comparison](terminal_comparison.md), and
\[
        \deg_T(x)+\#\{\text{tokens at }x\}\ge3\qquad(x\ne v).
\]
There is no condition at v. Write \(d_x,b_x\) for the shortest and longest simple path lengths to v, with \(d_v=b_v=0\). Write d(x,y) for ordinary distance in unit edges.

Let t count all tokens and q count red ones. For \(q>0\) pair the red tokens, leaving precisely one if q is odd. The pairing can be chosen so that
\[
 W=\sum_{\{x,y\}\ {\rm paired}}d(x,y)
      +\sum_{x\ {\rm left}}d_x
      -\sum_{x\ {\rm red}}(b_x-d_x)
 \ \le\
 \begin{cases}
        3(t-1)/2 & q\text{ odd},\\
        3(t-2)/2 & q\text{ even}.
 \end{cases}                                                    \tag{1}
\]
Each sum counts occurrences. For \(q=0\) the cost is zero. Paths used to measure different pairs need not be disjoint.

## Decomposition

Use the incidence tree of vertices and blocks, including a bridge as a two-vertex block. Root it at v. The part descending from a block includes its parent vertex as root but excludes any tokens there. The part descending from a vertex includes its own tokens. Both kinds of parts have the required degree condition away from their root.

Every child block has at least one token below it. Otherwise its descending part has all vertices except possibly the root at degree at least three. Keep that part, pruning a leaf root if necessary. This gives a nonempty simple dyadic-free graph with at most one bivalent and minimum degree at least two, contrary to the strict order license. In particular in a nonbridge block every bivalent site other than its parent vertex must have a token at or below it.

Shortest and longest simple lengths to the root add across successive blocks. Each simple route uses the unique block chain, cannot detour into an attached piece at one vertex, and all choices along that chain can be made independently. We prove (1) for both kinds of parts. At a nonbridge block with odd q we will save an extra unit.

## Vertex step

Treat each token at the vertex and each child block as a group. Each group of positive total size \(t_i\) pays at most \(3(t_i-1)/2\), including a group with no red token. Pair the residual red tokens from distinct groups arbitrarily at the vertex. The total distance used in pairing or passing one on is at most the sum already charged to bring the residuals to this vertex. With g groups the bound is \(3(t-g)/2\). For \(g\ge2\) this gives (1) and a saving of at least \(3/2\) in the odd case. For a single group inherit its estimate, including any extra saving. An empty group list needs no estimate.

## Nonbridge step

Let z be the parent vertex of this block K. Its active exits are the \(r\) different other vertices with positive token counts in their respective descending parts, including grey-only parts. Here \(r\ge1\). Use \(d_i,b_i\) just within K from z to exit i. Each exit passes at most one red token on, already paid up to that exit. Pair those residuals arbitrarily, except for one when q is odd.

For distinct exits i,j a simple z-to-i path visits j by 2-connectivity. Hence
\[
                 b_i\ge d_j+d(i,j),\qquad
                 b_j\ge d_i+d(i,j).
\]
Thus the two detour terms \(b_i-d_i,b_j-d_j\) pay the distance to join the pair. Those terms are present once for each red token in the respective groups. All unused detour terms are nonnegative.

For a remaining red exit i the extra cost is at most \(2d_i-b_i\). There are at most \(r-1\) bivalents of K away from z,i. By the [three-edge theorem](full_third.md), [one-spare estimate](spare_detour.md) and [many-spare estimate](two_spare_detour.md) this extra cost is at most
\[
 L(r)=
 \begin{cases}
   -3&r=1,\\
    0&r=2,\\
    1+\lfloor 3(r-1)/4\rfloor&r\ge3 .
 \end{cases}
\]
For every r this is at most \(3(r-1)/2-1\), checking r equal to 3 separately. The exit parts cost at most \(3(t-r)/2\) in total. In the odd case this proves the claimed extra saving. In the even case \(r\ge2\) suffices directly, and if \(r=1\) the sole exit part already satisfies the stronger even estimate.

## Bridge step

Only an odd red residual costs anything extra, namely one for the bridge. The vertex at its far end has at least two groups or a single child which is a nonbridge block. Indeed a sole token or a sole further bridge would leave degree plus token count only two. The vertex and nonbridge steps therefore save at least one in the odd case. This pays for the bridge and completes the induction.

In [the connected exterior proof](connected_exterior.md), a red token is one end of a removed link and each permitted original deficiency costs one grey token. The proof uses the cited finite graph comparisons, which have computer-assisted dependencies. It uses no asymptotic slope or stationary argument.

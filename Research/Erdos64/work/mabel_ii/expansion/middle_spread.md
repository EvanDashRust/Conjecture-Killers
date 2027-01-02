# Where the missing stars must be on a narrow through graph

2 January 2027 UTC. The ordinary spread estimate charges sites even at the two ends. For a geodesic replacement those ends can touch the very exterior we must hold fixed. Here we put a linear charge **in the middle**. There is only a logarithmic dependence on the order, coming from the depth of two partially used chains. We use the [bare auxiliary inequality](../../astra63/folded_spread.md#3-a-free-split-and-its-leads) and the elementary [rung count](../../astra63/rail_spread.md#counting-contacts-without-an-order-assumption).

## 1. Statement

Let F be a finite simple dyadic-free graph consisting precisely of the union of its simple s,t paths, where s and t are distinct. Write v for its order, d for its terminal distance, and \(b=d+h\) for its largest terminal price. Require \(v<N\) with the numerical one-defect comparison valid strictly below N. Suppose
\[
                   d\ge1000\lceil\log_2(8v)\rceil,
              \qquad 0\le h\le d/10000 .
\]
In any actual supergraph G in which \(\operatorname{dist}_G(s,t)=d\), at least \(d/50\) different vertices of **degree two in F** have distance at least \(d/4\) from each of s and t in G.

The comparison is used only in the bare auxiliary inequality. No degree or order control on G is needed for this assertion.

## 2. A random pruning of finite block chains

Start with the terminal block chain in F, counting bridges as individual steps. On a nonbridge block U call its entrance and exit its poles, its maximum through length \(b_U\), its minimum \(d_U\), and its spread \(h_U=b_U-d_U\). In any chain, including the starting one, the spreads add. This follows by independent concatenation at the successive joints.

Stop when \(b_U\le2h_U\), taking any actual through path. Otherwise \(d_U>b_U/2\) and \(d_U\ge2\), since the nonbridge block has maximum at least two. Use the two internally disjoint pole paths of greatest joint length. Retain the [two sides](../../astra63/folded_spread.md#2-the-decomposition-and-what-it-costs) V and W consisting of their respective rails, chords and private components, excluding the rungs between the rails. Each is a through graph, the two are disjoint off the poles, and each rail attains its own side maximum by joint optimality. Put \(T_U=2b_U-b_V-b_W\). Then
\[
           h_V+h_W\le 2h_U-T_U,\qquad
         \#\{\text{internal sites losing incidences per side}\}
                    \le 3T_U .
\]
Indeed an internal loss requires an endpoint of a rung, counted by the rung lemma. Select either side with probability one half. Continue on all nonbridge blocks of its terminal chain. No external vertices of the chosen block are discarded from the surrounding chain.

Iteration is finite by strict decrease of the side orders. On replacing U the expected total child spread drops by at least \(T_U/2\). Thus
\[
        \mathbf E\left[\sum_{\rm splits}T_U
                       +\sum_{\rm stops} b_U\right]\le2h.
\]
Consider the full binary choices before sampling. At any given split depth there are at most v possible nonbridge blocks. Indeed their open interiors excluding their two poles are nonempty and pairwise disjoint. This holds within a chain since all blocks are on the through route, and in opposite branches since only the two poles are shared. Open block interiors at the next depth are contained in those of their parents. A particular block after l choices has probability \(2^{-l}\) of being reached.

Put \(l=\lceil\log_2(8v)\rceil\). With probability at most \(1/8\) any block at depth l is reached. By the expectation estimate there is a realization not reaching that depth and with
\[
                    \sum_{\rm splits}T_U+
                      \sum_{\rm stops}b_U\le8h .               \tag{1}
\]
This includes \(h=0\), in which case the sum is always zero. The resulting depth-first substitution gives one genuine path P of length in \([d,d+h]\).

## 3. Two cuts along this one realization

Use the P interval \([\lceil d/3\rceil,\lfloor2d/3\rfloor]\). In the initial chain keep the consecutive subchain of **whole blocks**, including bridges, whose final P portions lie entirely in the interval. In either block cut strictly by an endpoint repeat on its selected chain, unless it is stopped. Ignore empty subchains. This uses at most \(1+2l\) through subgraphs \(F_i\). Indeed each of two cuts continues in at most one block at a time, and a cut at a joint requires no recursion there. We retain each complete subchain with its original edges **before** any deeper splits within it. Only the contents of partially cut stops can be lost. With \(b_i,h_i\) the resulting subchain maxima and spreads,
\[
                d/3-2-8h\ \le\ \sum_i b_i,
                       \qquad\sum_i h_i\le h .                   \tag{2}
\]
For the second inequality, all selected subchains can be varied independently on P. Their open parts are mutually disjoint and miss the rest of P. This follows at every split by the chain decomposition and the fact that a child side lies inside the original block. Use all their maxima, then all their minima. Both concatenations are genuine F paths with the same two terminals.

Every vertex internal to \(F_i\) lies on a through path in \(F_i\). Insert the path into P. Both outside portions of P have length at least \(d/3\), and the resulting total length is at most \(d+h\). Hence both distances in G from this vertex to the original terminals are at least \(d/3-h\), by the original G distance d. This works even for a vertex off the realized P.

Let j count the stated central bivalents of F. If \(j_i\) is the internal bivalent count of \(F_i\), then
\[
                         \sum_i j_i\le j+3\sum_{\rm splits}T_U.
\]
An internal site has lost nothing by passage to a subchain, and cannot have been a pole of an ancestor since it is internal now. Every newly bivalent site is thus charged to an actual rung contact at some earlier split. Multiplicity is harmless since the open parts are disjoint. The auxiliary inequality in §1 now gives
\[
          d/3-2-8h\le\sum_i (96h_i+8j_i+1)
                               \le 288h+8j+1+2l.
\]
In particular \(j\ge d/50\). This proves the assertion.

A split can expose very many new pole incidences. The bound charges only internal sites, and it does not estimate the distance of all sites of F to the chosen geodesic.

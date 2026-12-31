# Signed intervals at the maximum simple path scale after a sparse cut

31 December 2026 UTC. This is a consequence of [the paid path-to-label cut](component_path_mass.md#2-the-aggregate-path-to-label-cut). We use [the circumference saving](physical_circumference_power.md), [its path version](physical_path_power.md) and [linear omission](linear_omission.md) after restoring the selected contacts. For an ambient block there is a further use of [the signed Steiner forest](signed_steiner.md). Only the estimates of the first paragraph below require no ambient connectivity.

## 1. Statement

Let G be finite, simple and dyadic-free, of order \(n\le2N\), N the least one-defect order with infinity allowed. Suppose \(h+z=O(n^{1-\epsilon})\) for a fixed \(\epsilon>0\), where z counts original vertices below degree three and h is the size of a set H of deleted vertices. In each of any list of different components W of \(G-H\), specify two different connected terminals. Write \(p_W\) for their **maximum** simple path length in W and set
\[
             E_W=\max \{v-2u:\ [u,v]\text{ is an integer interval
                       of simple terminal lengths in W}\}.
\]
Then for an absolute \(c>0\) and some \(\xi>0\) depending only on \(\epsilon\),
\[
               \boxed{\displaystyle
                    \sum_W (c p_W-E_W)_+\ll n^{1-\xi}.}           \tag{1}
\]
The intervals exist separately in the actual components and are simultaneously available. No component outside W or deleted label can be used for even one step in these lengths. A choice of terminal pairs maximizing the positive losses is allowed.

If G is **2-connected**, we have the stronger estimate
\[
               \boxed{\displaystyle
                    \sum_{W\ \mathrm{component\ of}\ G-H}\ell(W)
                                      \ll n^{1-\xi'}}             \tag{2}
\]
for some \(\xi'>0\), where \(\ell(W)\) is the length of any longest simple path of W. Such a path may cross arbitrarily many articulation sites and traverse arbitrary mixtures of bridges and blocks. The terminals in (1) need not have any short exterior route. The estimates also permit deleting a power-saving number of edges first in (1), charging both ends as possible original lows. For (2) use a 2-connected ambient graph, with no assertion that a graph left after edge deletions is 2-connected.

As in [the packing result](polynomial_cycle_packing.md), the exponent and order threshold are unevaluated. A growing denial with \(n\le2N\) already has \(N=\infty\). Thus estimates using the order license at N itself on connected regions are legitimate here, including when a region occupies more than half the order. If N is finite, all orders through \(2N\) can be handled by increasing the constants in (1)–(2). The argument does not exclude a finite first obstruction.

## 2. A restored graph for each selected path

Choose a longest terminal path \(P_W\) for (1), or any longest path in each nontrivial W for (2). By [the aggregate cut](component_path_mass.md#2-the-aggregate-path-to-label-cut) we have sets \(S_W\subseteq W\cup H\) whose summed sizes are \(O(n^{1-\tau})\), for a fixed \(\tau>0\). Each meets every path from the selected \(P_W\) to H through W.

Take \(S_W\) and every component of \(G[W-S_W]\) meeting \(P_W-S_W\). In the induced graph keep the connected component \(J_W\) containing \(P_W\). Mark the sites of \(S_W\) retained, both ends of \(P_W\) and every original low site in \(J_W\). Then
\[
           \sum_W |J_W|=O(n),\qquad
           Z:=\sum_W\#\{\text{marked sites of }J_W\}
                                      =O(n^{1-\sigma})            \tag{3}
\]
for a fixed \(\sigma>0\), since the number of original components is \(O(1+z+h\log(2n))\) by the same cut proof. Every unmarked vertex has its **whole** G star in \(J_W\), with original degree at least three. Indeed any lost incidence except to an already retained separator would permit the containing component to reach H avoiding its separator. The H sites in \(J_W\) are all marked. Occurrences at such a site in different graphs are all paid in (3).

## 3. Special blocks and the private chains between them

Use the block-cut tree of each \(J_W\), with bridges as blocks. Add one leaf per marked site, adjacent to its articulation node when one exists, otherwise to its unique block. Every leaf is now one of the added leaves. Indeed an unmarked leaf block would have full open stars and just its joint as possible defect, impossible by the one-defect comparison. For a bridge this already violates the degree of the other end. A tree with one block has the two terminal marks. An articulation node always has at least two incident blocks.

Call an original node special if it carries a mark or has degree at least three in this enlarged tree. Their number and sum of degrees are \(O(Z)\), since the sum of degrees of all nodes of degree at least three is at most three times the number of leaves. In a special block every non-articulation site of degree below three there requires its own mark. Counting every articulation of that block as a possible loss, the summed number of low sites in the special blocks is \(O(Z)\). The total order of all blocks of all the \(J_W\) is \(O(n)\) by the block sum formula and (3).

Group the remaining blocks into maximal chains, linking successive ones through a nonspecial articulation only. Each such block has exactly two articulation sites and no mark at a non-articulation site. These chains number \(O(Z)\): at either end of a chain the tree proceeds to a special articulation or through a degree-two articulation to a special block. Charge to the corresponding incidence of a special node. A chain region consists of its actual blocks and their edges, with the two distinct end articulations s,t included. Its interior has no marked sites and every incidence at every interior vertex belongs to the region. The regions have disjoint open parts, with no intersection across the different \(J_W\) except possibly at ends in H. Their edge sets are disjoint as well: a shared edge would need both ends in H and hence a whole region edge with marked ends. To remove even this issue, **take only the chains actually traversed by the chosen paths**. Neither of their ends is then in H.

Each used chain is traversed from one end to the other in full block order by \(P_W\). In fact the path has no endpoint in the interior, and a departure through the entering end would repeat that vertex. Furthermore every such traversal is a path **in W**, as are all its substituted s,t choices. The only sites on the old path in the region outside that traversal could be the two extreme sites, which are already traversed. Different substitutions concatenate simply, including at any shared end. The original length on a chain is at most its true regional s,t maximum. No changes in the special blocks are needed.

## 4. Payment

We use the elementary summation in [the block proof](block_path_power.md#3-local-and-aggregated-savings). For a list of graphs of total order \(O(n)\) with their number plus summed low counts \(O(n^{1-\sigma})\), any order-scale power saving for low count at most \(w^{1-\sigma/2}\) gives a power saving in the sum of the corresponding bounds. Indeed instances with too many lows have total order \(O(n^{1-\sigma/2})\), and in the others sum the power bounds by Hölder. Apply this to the special nonbridge blocks using the path theorem. The path length in a given block is bounded by its longest simple path, since a simple path cannot leave a block and return. Each special bridge costs just one. Thus the total length f frozen in special blocks satisfies \(f=O(n^{1-\lambda})\) for some fixed \(\lambda>0\).

Apply the same summation to the used chain regions with the circumference theorem. Each region has at most two low sites. Writing \(g_i\) for their individual circumferences, zero on trees, we get
\[
                              \sum_i(g_i+1)=O(n^{1-\mu})
\]
for some fixed \(\mu>0\). In each such region write \(p_i\) for the maximum and \(E_i\) for the best interval excess at the two ends. By [linear omission](linear_omission.md#1-statement),
\[
                         E_i\ge c p_i-C(g_i+1) .
\]
Choose these intervals on all used chains, freezing the actual portions in the special blocks. On each \(P_W\), with frozen cost \(f_W\), these choices give an integer interval in W of excess \(\sum_{i\ \mathrm{on}\ P_W}E_i-f_W\). This is because the independent sums of integer intervals are full intervals and one fixed edge subtracts one in excess. Consequently
\[
           (c p_W-E_W)_+
                  \le (1+c)f_W+C\sum_{i\ \mathrm{on}\ P_W}(g_i+1).
\]
This proves (1).

In a 2-connected ambient G every used chain has an outside path between s and t. In fact s is an articulation in \(J_W\) and has an edge to a site outside the region. Follow that edge, and in \(G-s\) reach t. No region interior can be entered before t since all those stars are internal to the region. Apply [signed Steiner](signed_steiner.md#1-result) to the entire collection of used chain regions; with \(q=O(Z)\) their count, we have
\[
                    \sum_i(E_i)_+\ll z+\sqrt{nq\log(2+n)}.
\]
The disjointness and star requirements were verified in §3. It follows that
\[
                     \sum_W \ell(W)\le f+\sum_i p_i
                           \ll f+z+\sqrt{nq\log(2+n)}+\sum_i(g_i+1).
\]
Every term has a fixed power saving. This proves (2).

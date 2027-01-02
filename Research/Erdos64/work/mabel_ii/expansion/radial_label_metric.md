# A label tree of short proper passages in almost every component of a long path

2 January 2027 UTC. This uses the **full** graph on one component and its actual label incidences only for a distance estimate. A geodesic in that graph can visit other labels. Its successive parts are proper passages. The signed intervals used in the forest test below always use just their two indicated labels.

## 1. The forest at one scale

In a simple dyadic-free host take a simple path Q of m edges. A simple cycle of m edges can also be used. Consider disjoint connected sets \(Z_i\) off Q. For each use any actual label set \(L_i\subseteq V(Q)\) with at least two different sites and incidences from every label into \(Z_i\). Proper passages have different label ends, with all open vertices in \(Z_i\) and at least one such vertex. Write
\[
      E_i=\max_{x\ne y\ \mathrm{in}\ L_i}
        \max\{b-2a:\ [a,b]\ \text{an actual integer interval
                              of proper prices at }x,y\}.
\]
No incidence on a label-to-label edge is used in these menus.

For every integer \(t\ge0\),
\[
                  \boxed{\#\{i:E_i\ge t\}\le
                                  \lfloor m/(t+1)\rfloor.}      \tag{1}
\]
Indeed cut Q into consecutive groups of at most \(t+1\) vertices, opening the cycle if necessary. For each counted component use a pair with interval excess at least t. Its ends must lie in different groups since the short local Q passage would otherwise close the interval at nonnegative total excess. Project one edge per component on the groups. Every simple cycle of this multigraph, including two parallel edges, lifts to a single simple cycle by joining the two required actual incidences in each visited group by its Q subpath, possibly trivial. Distinct groups have disjoint paths, each component is used once, and different intervals act independently. The joins cost at most t per group, so the cycle prices include an interval with upper at least twice lower. This forces a dyadic. Thus the projection is a forest. The number of groups minus one is at most \(\lfloor m/(t+1)\rfloor\), giving (1).

In particular for every \(p>1\), \(\sum_{i:E_i\ge0}(E_i+1)^p=O_p(m^p)\), by arranging these integers in decreasing order and using \(E_{(j)}+1\le m/j\). At \(p=1\) the same argument gives \(m(1+\ln m)\). No order comparison is used in (1).

In fact the [exterior forest calculation](exterior_forest.md#1-the-lower-bound) improves this to
\[
                         \sum_i(E_i)_+\le m.                   \tag{1a}
\]
Take just one maximizing pair per positive component and the corresponding proper interval as a single replacement. With the rail as exterior its vertices are connected at cost at most m, so that calculation applies. Equivalently use a graph on the rail with one added edge of value \(E_i\) for each indicated pair and value \(-1\) per rail edge. Every circuit has negative value by direct physical lifting. A uniform binary even set pays every added edge with probability one half and every rail edge with probability at most one half. Decomposing its nonempty realizations into individual circuits gives (1a).

## 2. Distances in the graph with labels restored

For one \(Z=Z_i\), keep its ordinary edges and all the indicated edges to its \(k=|L_i|\) labels. Call this graph F, of order strictly below the one-defect test N for this section. Count z sites below degree three in Z, with these actual incidences included. Let P be the largest proper price. Use [the guarded arbitrary-terminal bound](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) and [its connected signed consequence](label_detour.md#1-statement-and-price-input), with coefficient \(\gamma>0\). For each fixed \(\eta>0\),
\[
       \boxed{\displaystyle
       \gamma\max_{x,y\in L_i}d_F(x,y)
         \le (k-1)(E_i)_+ + \eta k P + C_\eta(k+z).}            \tag{2}
\]
The graph F allows intermediate labels in its distances. The conclusion implies that the graph on \(L_i\) joining two labels if their **proper** minimum is at most the right hand side divided by \(\gamma\) is connected. Indeed split any F geodesic between labels at its successive label visits.

Fix x,y and an F geodesic. Take the chain of its actual blocks, including bridges. The summed lengths of the geodesic sections equal \(d_F(x,y)\). The sum of the block maxima is the true terminal maximum in F by independent concatenation. It is at most \((k-1)P\), since any such path splits at successive labels into at most \(k-1\) proper passages. The low count inside F is at most \(k+z\). On restricting to the block chain, new low sites arise only at joints losing hanging parts, each of which has a low site outside the chain by strict comparison at the attachment. More precisely a hanging part with no low site would give a physical one-defect test on restoring and possibly pruning its joint. Thus the low count on the chain is at most \(2(k+z)\).

Split the chosen geodesic at all labels it visits. In each resulting segment call a block affected if it contains any additional label other than its two chain ends. Such a block is nonbridge. There are at most k affected blocks in total, since a label not appearing as a chain end can belong to only one chain block, and chain-end labels have already split the segments. Keep the actual geodesic portion in every affected block. Their total length is at most
\[
                       \xi(k-1)P+O_\xi(k+z)
\]
for any fixed \(\xi>0\), by the arbitrary-terminal estimate in those 2-connected blocks. Only the two endpoints per block need extra low-site allowances, since the rest preserve their chain stars.

In each segment group the remaining blocks into maximal runs between these cuts. There are at most \(2k\) runs altogether. Each is a true connected graph. Use the signed theorem on every run j, with its own minimum \(d_j\), maximum \(p_j\) and low count \(z_j\), obtaining a genuine interval of excess at least
\[
                    \gamma d_j-\xi p_j-C_\xi(1+z_j).
\]
Here \(\sum z_j=O(k+z)\) by the same count, including at most two extra losses per run. For a single segment add the chosen intervals on its runs and the actual lengths of the held portions in its affected blocks. This gives a full interval **of proper prices** for that segment's pair because all varying blocks are free of any other label, and the held portions are exactly from the chosen geodesic up to its consecutive label cuts. The concatenation is simple by the chain. A segment consisting only of held portions uses a singleton.

The resulting excess on each segment is at most \(E_i\). Summing the inequalities, the held lengths cost their total multiplied by \(1+\gamma\), once for losing their contribution to distance and once for the fixed price. Take \(\xi\le\eta/(2+\gamma)\). This proves (2).

## 3. Uniform consequence at a fixed number of contacts

Suppose \(m\to\infty\), \(k\le K\) uniformly for fixed K, every proper price is at most m, and the original z counts sum to \(o(m)\). For each \(\alpha>0\), at all sufficiently large instances all but \(O_{\gamma,K}(1/\alpha)\) components have all their label-to-label F distances below \(\alpha m\). Indeed fix \(\eta\ll \alpha\gamma/K\) in (2). For a violation, \(E_i\ge\alpha\gamma m/(2K)\) eventually, and (1a) gives the count.

Take a longest terminal path Q in a 2-connected graph of order at most \(2N\), or a longest cycle, with the original low count \(o(m)\). For gaps of size at least \(\epsilon m\) and bounded headroom as in [the concentrated-arm test](shared_fat_hubs.md), the components considered at its selected occurrence have a fixed contact cap K. All proper prices at its chosen longest passage are at most m by substitution. Off-path components retain their original stars, including any incidences to the path, and at most a bounded number have order reaching N after the at most K labels are added. Use (1)–(2) on the rest.

In particular whenever a linear family of different components carries the [long private arms to a bounded set of hubs](shared_fat_hubs.md#1-result), one can retain a linear family on which the following holds uniformly. In each contributing component there is a spanning tree of its true contacts with an actual proper price \(o(m)\) on each selected pair. For example use the preceding bound at a slowly decreasing \(\alpha\) and then the connectivity observation after (2). A selected arm with two labels therefore has a proper alternative of cost \(o(m)\) at its own two endpoints, alongside its price \(\Omega(m)\). With more labels, the selected arm endpoints admit a simple path through the component and **possibly other contact sites** at cost \(o(m)\), and a chain of proper short options. The short passage on a tree edge chosen in one component need not coexist with another tree edge of that component. No cheap end-to-end substitution on the original longest path through those intervening contacts is inferred.

## 4. Actual proper distances after a common deletion

There is a stronger order-dependent alternative. Allow unbounded label counts. Suppose all the tested interiors lie in a simple dyadic-free host of order \(n\le2N\), and let z be the sum of their low counts measured with their listed incidence edges. First assume \(z=O(m)\). For each component define
\[
              d_i^{\max}=\max_{x\ne y\in L_i}
                                 \min\mathcal L_{xy}(Z_i),
\]
using only **proper** paths. In particular this maximum controls any prescribed pair, not just pairs in one contact tree. With \(\beta>1/2\) of [the guarded aggregate signed estimate](signed_power.md#1-result),
\[
             \boxed{\displaystyle
                \sum_i d_i^{\max}\ll
                  z + m+n^{1-\beta}m^\beta .}            \tag{3}
\]
Here m is the rail or circumference length and the implicit coefficient uses the signed-distance inputs. The linear term m is absorbed by the power term since \(m\le n\).

Indeed, the number of listed interiors is \(O(m+z)\). When \(m+1>N/4\), use \(n\le 2N\) directly. Otherwise discard at most eight interiors of order above \(N/4\) from the **count only**. Arrange the others in batches of total order at most \(N/2\) by closing a batch on first reaching \(N/4\), except possibly at the end. There are at most nine batches. Restore the at most \(m+1\) rail labels with just the indicated edges in each batch. Each test has strict order and so is 2-degenerate by the one-defect comparison. In a deletion order with at most two later neighbors, the earliest ordinary vertex of each full component needs a preceding label neighbor. Each label can serve at most two components. Every other component costs a low site. At infinite N use a single batch. This proves the count. Alternatively, it suffices to work on any list of at most \(O(m)\) components, for which the next estimate applies directly.

When \(z\gg m\) the count alone would incur z in a nonlinear term. For this reason the assumption \(z=O(m)\) accompanies (3). In a general sublist with t members take the union of the interiors, the labels, and the indicated edges, then delete all the labels. In each open component choose incidence feet of a shortest proper passage at a pair attaining \(d_i^{\max}\). Their inner distance is \(d_i^{\max}-2\). The best interval excess at those two fixed feet is at most \(E_i+2\) because restoring the two genuine edges gives a proper passage at the fixed pair and decreases excess by two. Coincident feet cost only the two incidence edges. Thus [signed power](signed_power.md#1-result) and (1a) give
\[
                  \sum_i d_i^{\max}\ll z+t+
                         m+n^{1-\beta}(m+t)^\beta .
\]
This proves (3) at \(t=O(m)\), in particular whenever \(z=O(m)\). For general z use **the last display** with \(t=O(m+z)\) in place of (3). No linear absorption of \(n^{1-\beta}z^\beta\) is licensed.

Put \(Q_0=1/(1-\beta)>2\). If \(t_0\) different components each have a pair of minimum proper price at least d, and \(z+m=o(t_0d)\), then
\[
                n\gtrsim (t_0 d)^{Q_0}/m^{Q_0-1}                \tag{4}
\]
under \(z=O(m)\). At [the strengthened hub selection](shared_fat_growth.md#1-conclusions), \(B=W+1\) and \(B^2=o(m)\), take \(\Omega(m)\) arms from **different** components, each carrying price \(\Omega(m/B)\). If a positive proportion have true proper minima at their own indicated pairs of order at least \(c m/B\) for some fixed c, (4) gives
\[
                           n\gtrsim m^{1+Q_0}/B^{Q_0}.
\]
Here \(z=o(m)\) for the off-route components of the actual through occurrence with intact open stars, and \(B^2=o(m)\). Thus at smaller order \(n=o(m^{1+Q_0}/B^{Q_0})\) all but a vanishing fraction of those arms have an alternative at the **same two labels** of cost \(o(m/B)\). The cheap variants are in the original distinct open components and retain the same off-hub disjointness. No path has to include another contact. When \(B^2\ln^2(2m)=o(m)\), that selection gives prices \(\Omega(m)\) on a linear family, so the last alternatives improve to \(n\gtrsim m^{1+Q_0}\) or costs \(o(m)\) on the same indicated pairs along the smaller-order sequence. This is a supercubic order alternative.

Compare [the all-incidence forest](label_forest.md), which uses bounded passage ratio and different labels on a general cut. The [finite geometry checks](radial_metric_check.py) and [receipt](radial_metric_check.txt) for this note test 1,753 proper intervals including paths originally visiting extra labels, 1,740 fixed-foot restorations and 1,071 physically lifted projected cycles. The synthetic graphs can contain dyadics. Run `python -B radial_metric_check.py`.

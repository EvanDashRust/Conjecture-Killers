# A minimum connected support for an arbitrary quotient of the cycle space

1 January 2027 UTC. This transfers the square-root estimate of [signed Steiner](../../astra63/signed_steiner.md) to an arbitrary collection of binary cycle coordinates. A connected minimizer can have cycles, so the isolation step for a tree requires a change. In particular a long arc of a loop might have a shortcut going the other way around that loop. We split before estimating its protected distances.

## 1. Result

Let G be connected, simple and dyadic-free of order \(n\le 2N\), where N is the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) and infinity is allowed. Write z for the number of sites of degree below three. Use any surjection
\[
                      \pi:\mathcal C(G)\longrightarrow \mathbb F_2^k
\]
from the binary cycle space, with \(1\le k\le n\). Choose a **connected** subgraph H with the fewest edges such that \(\pi(\mathcal C(H))=\mathbb F_2^k\). We do not prescribe its sites, or the number of components of its cyclic part. Let M count its edges lying on cycles. Then
\[
               \boxed{M\ll z+\sqrt{nk\ln(2+n/k)}.}                \tag{1}
\]
All constants are absolute under [the physical signed distance estimate](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison), and unevaluated. The lengths of bridges of H do not enter the left side. The result is about actual supporting edges. A binary word is used only for the minimization and for averaging. A forbidden length would always come from one simple physical cycle.

## 2. Short connections in the minimizing graph

H has minimum degree at least two by minimality. Its cycle space has dimension exactly k. Indeed any nonzero word of its kernel contains a nonbridge edge whose coordinate can be cancelled from every representative by adding that word. Deleting the edge would keep connectivity and surjectivity. Thus the restriction of \(\pi\) to \(\mathcal C(H)\) is an isomorphism.

Take as nodes all vertices of H of degree at least three. For a single cycle choose a node on it. The edges partition into segments with internal degree-two sites, each between nodes, possibly the same node. There are at most \(3k\) segments by the degree sum. Include any bridge segments. Suppressing open paths gives a connected multigraph with loops allowed.

For a path P in G with distinct ends in H but no edges or internal sites in H, the connected graph \(H+P\) has rank \(k+1\), so its kernel is a single nonzero word D together with zero. This word uses all of P. Split the segments of H at the ends of P. For **each** of the subdivided pieces I used by D,
\[
                              |E(I)|\le |E(P)| .                 \tag{2}
\]
To check this, every even set is constant on I by the internal degrees. Any word of \(\mathcal C(H+P)\) using I can have all its edges on I removed by adding D without changing its image. Removing I and its open sites leaves a connected graph, since its edges are on a simple cycle of the even set D and the rest of that cycle reconnects its ends. In the loop case its remaining node alone suffices. This smaller support would contradict the choice of H if (2) failed. A chord of H in G is a permissible one-edge P.

Consequently if x is at segment-coordinate distance greater than r from either end of its segment, a path P of the above kind from x of length at most r must return to the **same** segment, and its coordinate displacement is at most the path length. Indeed D uses one incident segment edge at x. In that direction it must reach the other end of P before reaching a node. The same reasoning applies to arbitrary paths shorter than the margins of x to actual nodes. It would not be valid to count a formal subdivision point as a degree-three node.

## 3. Disjoint neighborhoods of long segments

Fix an integer \(B\ge5\) to be chosen in §4, and \(r=10+\lceil\sqrt{n/k}\rceil\). For a segment of length \(l\), put \(q=\lfloor l/B\rfloor\). If \(q\le8r\), keep its price fixed. Otherwise take B consecutive windows of length q, omitting the first and last windows and the possible remainder of fewer than B edges. In each other window use its own coordinates from 0 to q. Keep the central interval \([2r,q-2r]\) and call \([3r,q-3r]\) its source. All points of the retained interval are at least q from either **original** segment end.

Measure off-H distance from the source by paths leaving H immediately and avoiding it thereafter. The neighborhoods through depth \(\lfloor r/2\rfloor\) off H are disjoint across all windows and segments. A meeting would give an off-H path between sources of length at most r, impossible by (2) and the gaps between sources. Take a least populated positive layer up to \(\lfloor r/2\rfloor-1\) in each neighborhood, allowing empty layers. Induce K on the off-H sites through that layer and the central interval. The graphs K are connected and pairwise disjoint. Their open sites off H avoid the entire rest of H. Every off-H site strictly before its last layer retains every neighbor. In particular any return from it to H must hit the retained interval by (2). Every source site also keeps its neighbors. If \(z_K\) counts sites below degree three and \(v_K=|K|\), this gives
\[
                 \sum_K v_K\le n,\qquad
                 \sum_K z_K\ll z+Bkr+n/r .                     \tag{3}
\]

The distance in K between the ends of its central interval is **exactly** \(q-4r\). Indeed a shorter simple path, split at visits to H, would have an off-H part shorter than its coordinate displacement. The departure is at least q from the original segment ends, so (2) excludes this. This is the reason for using interior windows. On an unsplit cyclic segment a long proposed shortcut could instead be compared to the two end portions and (2) would not alone give the central distance.

## 4. Independent physical choices and one averaging step

For each K choose an actual interval \([a_K,b_K]\) of lengths between its retained ends with
\[
             b_K-2a_K\ge c(q-4r)
                           -C(z_K+\sqrt{v_K\ln(2+v_K)}).
\]
This is [the signed estimate](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison), since K has order at most \(2N\), and we may take \(0<c\le1\). Keep all other parts of the segment unchanged. The resulting interval for each whole segment f, now back at the **original** nodes, has signed excess \(E_f\). These intervals are available independently on every simple circuit of the multigraph. Each central replacement stays in its own K and sees no other H vertex outside its own retained interval. A loop lifts to one simple cycle through its one node. Parallel pairs lift simply since the original graph is simple and a replaced segment retains edges beyond its K intervals.

Choose B so large that \(2(1+c)/B\le c/2\). For a long segment the unchanged length is at most \(2l/B+B+4Br\). Charging all of it negatively in the excess gives
\[
             E_f\ge c l/2-O_B\left(r+
                   \sum_{K\text{ in } f} (z_K+\sqrt{v_K\ln(2+v_K)})\right).
\]
A short segment has \(l\le B(8r+1)\), so the bound with a larger constant holds for it too with \(E_f=-l\). Summing (3) and using Cauchy–Schwarz and concavity on the \(O(Bk)\) logarithms gives
\[
                  \sum_f (c l_f/2-E_f)_+
                       \ll z+\sqrt{nk\ln(2+n/k)} .               \tag{4}
\]

Take any simple circuit, including a loop or digon. The sum interval starts at some \(a\ge3\) and has upper end less than \(2a\), since otherwise it contains a power of two. Thus the sum of \(E_f\) over this one circuit is negative. Decompose each even edge set into edge-disjoint simple circuits **before** adding these inequalities. Average over the uniform even set. By toggling a circuit each nonbridge edge is used with probability one half, and no bridge is used. Hence \(\sum_{f\ {\rm nonbridge}}E_f\le0\). The original edges on cycles of H are exactly those in these nonbridge segments, so (4) proves (1).

## 5. Other uses of the minimization

Any cycle that is shortest among cycles detected by a fixed nonzero binary linear functional has length \(O(z+\sqrt{n\ln(2+n)})\), by taking \(k=1\). In particular any edge on a cycle has a return with this bound. For a full vertex v one can choose a partition of its incidences into two colors and detect an actual turn using different colors by the parity of incidences of one color. This tests a prescribed division of neighbors, even at a high vertex, whenever any cycle makes that turn.

More generally one may require H to include h prescribed physical sites. The estimate holds with k replaced by \(k+h\) when \(1\le k+h\le n\). Keep the prescribed sites as nodes also, including possible leaves. The number of nodes and segments is \(O(k+h)\) by the same degree sum. In (2) no prescribed site can be lost inside a piece. Every other argument is unchanged. This variant charges the cyclic edges and still leaves bridges uncharged.

[Independent exact tests](check_minimum_support.py) and [receipt](check_minimum_support.txt) optimize 831 nonzero maps and test the replacement after adding every individual off-support path. [Another verification](expander_quotient_checks.txt) includes explicit failures of unrestricted displacement on an unsplit segment. See [the stronger exponent](expander_quotient_support.md) for the 2-connected proof using disjoint paths, [the rank application](quadratic_tail.md) and [the robust estimate](robust_rank.md) with arbitrary vertex deletions.

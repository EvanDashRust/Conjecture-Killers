# From arms at occupied sites to a larger even system

30 December 2026 UTC. This is a transfer **between** the objectives of [occupied hubs](occupied_hubs.md) and [free-label payment](free_label_payment.md). It permits the old occupied labels to be retained as the only repeated sites. The new system need not admit a decomposition into the original number of vertex-disjoint paths.

## Literal simultaneous construction

Use any disjoint family of h physical paths with vertex set A. Take \(Y\subseteq A\) of size y. Suppose there are k private arms from different sites of \(A-Y\) to sites of Y, each with a designated actual price at least R. Their open interiors are mutually disjoint, miss A, and no arm uses an edge of an old source path. The last condition is automatic when \(R\ge2\) and one uses those designated passages. If options on each arm are given, keep each with the same privacy.

Remove Y from the path system. Pair consecutive arm starts in order on each remaining path, beginning at its first tip. At most \(h+y\) starts are left unpaired. Use both indicated arms and the actual intervening path segment in each pair. This gives paths between Y labels, with private open interiors missing Y. For equal labels one gets a simple circle meeting Y only there. In particular a different pair can use that site as its own endpoint without ever reusing an interior site or physical edge. On projecting to Y, choose a spanning forest. Discard a subset of its edges which corrects all odd degrees, taking at most y edges. This is possible by successively peeling leaves, since the required total parity is even on every component before the choice.

Consequently there is an actual even graph with at least
\[
                             R(k-h-3y)                        \tag{1}
\]
edges. It has zero penalty for \(H=Y\), independently of \(\lambda\), since all non-H sites it uses have degree two and each component meets H. This also yields a score lower bound with any larger initially free set. In the joint optimization at fee \(\beta\) one need only subtract \(\beta y\) from (1).

Every projected circuit of these paired arms is a simple physical cycle. This statement uses a single turn at each visited label in the circuit, and includes a loop with the one label used only at its closure. Different projected circuits are not claimed vertex-disjoint. If the supports also have unit or two-unit changes, then on any such circuit of j pairs there are \(2j\) independent small changes at the same ends. One may choose the option paths of the two arms of each pair independently and keep the intervening segment fixed. With lower baseline b these give every even increment through \(2j\), and the full interval through the sum of the changes is available if at least one change is one. The baseline includes the intervening path edges. This does not determine its parity.

## Concentration in a growing embedded family

Use the setting of [occupied hubs §5](occupied_hubs.md#5-the-occupied-sites-in-the-growing-problem) and let \(m=|A|\) be the optimal physical path mass. The input gives on a subsequence \(k=\Omega(m),\ y=o(m),\ h=o(m)\) and \(R\to\infty\). The full supports of the options are private off Y. Thus choices of \(H=Y\) on entirely **occupied** sites force an optimal free-label even score divided by m tending to infinity, even if the rank penalty grows arbitrarily fast. This conclusion has no hypothesis on the ratio between R and that penalty. The witnessing initial systems use only \(O(m)\) sectors, each of diverging price. All the optional unbounded length arms are used here at their designated prices, separately from the test of a short menu on a circuit.

A related penetration test applies even to a different optimizer F with this H. Among **any** family of private paths from H to H with open interiors outside H, the ones missing F off H form a forest on H after excluding trivial coincidences with old edges. Otherwise a projected circuit could be added at positive gain with zero extra penalty. If paths have length at least two throughout and their interiors are disjoint, at most y paths miss F off H. For each remaining path take its initial segment to its first F site outside H. Direct first hits can use an old edge. For a threshold \(s\ge2\), first-hit distances at least s use no F edge and are covered by (4) of [free-label payment](free_label_payment.md#3-arms-to-h-at-every-price). The same applies from the other end:
\[
  \#\{\text{paths missing F off H or having either first-hit distance at least s}\}
             \le 5y+2|E(F)|/(2s-1)+2|E(F)|/\lambda .
\]
The two tests are separate when the first hits meet on one path. This bounds proximity, not the number of old contacts on an arbitrary member.

The conclusions are structural. An even score bound on a *different* H, or on the original path objective alone, cannot be substituted for an upper bound on (1).

# A large adjustable arc anywhere on a long cycle

31 December 2026 UTC. This uses only the one-step inequality of [polynomial switches §2](polynomial_switches.md#2-a-single-edit-at-two-distinct-scales). We can now **reserve a much larger physical set than the maximum cost of one edit**. This allows the adjustable arc to be anywhere on the original cycle. In particular the unit-support restriction of [power reservations](power_reservations.md) has a quantitative analogue on every cycle sufficiently long relative to order, with no need to start close to a power.

## 1. Holding private regions

Take G, F, n, z as in [the one-step test](polynomial_switches.md), with t vertices covering erased edges and removed sites in total. In F let C be a simple cycle of length m and put \(x=m/n\). Write D for any upper bound on the G-distances in the entire 2-connected block of G containing C and
\[
                       R=D+\lceil\sqrt n\rceil .
\]
All comparisons use \(n\le2N\) for N the one-defect minimum. Use positive constants c sufficiently small and B sufficiently large, both absolute but unevaluated. Set
\[
                 W=c n x^{18},\qquad
                 g=\left\lceil Bm\sqrt{R/W}\right\rceil.
\]
Assume
\[
        z\le c n x^6,\qquad t\le W,\qquad g\le m/100.             \tag{1}
\]

Choose \(h\le m/g\) pairwise disjoint nonempty closed arcs of C, each between distinct endpoints. Supply a graph for each arc containing it, meeting C in just that arc. Require the graphs to be pairwise vertex-disjoint, subgraphs of F, of **total order at most W**. For each graph consider the prices of simple paths between the ends of its arc. Then the sum of these menus cannot contain g consecutive integers.

The same conclusion holds for disjoint regions associated with several arcs apiece if the menu is of total prices of **simultaneous vertex-disjoint paths in the original boundary pairing**. Count every arc toward h. No assertion about a merely formal pairing is needed.

**Proof.** Freeze the regions, removing all their sites other than the arc endpoints. Insert formal links for the arcs and protect both ends of every link. From the surviving graph also erase any edges of these regions with both ends retained, covering them by the retained ends. The total damage count is at most \(t+W\). At each later step there is one ring containing all these links. Its real portions can change and indeed visit sites outside the original C.

The bound D still applies at every later step. Restoring all original arcs gives one physical cycle sharing at least one edge with the original C, hence lying in the very same 2-connected block of G. All real portions are therefore on sites of that block. We need only \(h\ge1\), the other case being immediate.

Write m' for the current real length. While \(m'\ge m/10\), use [the one-step calculation](polynomial_switches.md#2-a-single-edit-at-two-distinct-scales) with \(s=1\). The comparison has
\[
            k\le 5m/g,\qquad A\le 2W+25W/B^2,\qquad
            \delta\ll c^{1/3}x^6.
\]
Here \(1\ll W\) by (1) and \(R\ge\sqrt n\), and \(g\ge200\) for large enough B by the formula for g. By reducing c, the bound \(m'\ll n\delta^{1/6}\) is impossible. We can therefore reduce m' strictly, dropping fewer than g real edges, and repeat. Only the original region reservation is needed throughout. No subsequent edit has to be held. Every choice of reserved paths still works since it replaces a formal link by a path with exactly the same two ends, with the required privacy.

Take the largest power Q at most \(m/2\). If the reserved sum contains \([a,a+g-1]\), then \(a+g-1\le W\) by disjointness. The initial real length is at least \(m-W\). It descends below \(m/10\), so there is a first value at most \(Q-a\). The preceding value exceeded \(Q-a\) and the step had size less than g. Thus the needed correction to reach Q belongs to \([a,a+g-1]\). The corresponding choices give a **single physical cycle of length Q**, impossible.

## 2. Arbitrarily scattered unit changes

Call a unit support an actual subgraph of F as above meeting C in one arc and supplying two terminal prices differing by one. Neither price need equal the length of the original arc and their sizes are unrestricted. A family of vertex-disjoint such supports has size
\[
                   O\left(\frac nW\,g\right)
              = O\left(m\sqrt{R/n}\,x^{-27}\right).           \tag{2}
\]
The second expression also bounds this count when t and z satisfy (1) but g exceeds \(m/100\), with adjusted constant, by the trivial bound m.

In fact for supports of individual order at most \(W/2\) the **sum of their available interval widths** satisfies the same bound, using width as the difference of the two extreme integers of an interval.

To see this, open C between supports. Discard the supports of order above \(W/2\), at most \(2n/W\) when counting unit changes. Build one ordered list in which each remaining support is a single item with weight its order, and each C site outside their arcs has weight one. The total weight is at most n by disjointness. Pack consecutive items greedily into groups of weight at most W. Apart from the last, each group has weight greater than \(W/2\). Each group containing supports makes **one reserved arc**, from the beginning of its first support to the end of its last. Include the intervening portions of C at fixed cost. The order of this region is at most the group's weight. Its available interval width is at least the sum of the widths of its supports, since all choices concatenate independently. Part 1, applied to this single region, bounds the sum by g. This proves (2). It is not necessary to preserve all the scattered supports as individual marked paths.

For the assertion with large g, the unrounded formula \(Bm\sqrt{R/W}\) is itself at least half of g for the indicated choice of B, so (2) absorbs the trivial count or the whole sum of widths at most n.

## 3. A separate reserve removes a step restriction

Suppose C already uses a reserved arc with a private graph of order at most \(W/4\), offering an interval of width H. Consider supports disjoint from this entire reserve, each of order at most \(W/4\), with a specified pair of prices differing by \(d_i\), where
\(1\le d_i\le H+1\).
Then
\[
                            \sum_i d_i\ll (n/W)g.             \tag{3}
\]
Use the list on the single complementary open portion, with groups of weight at most \(W/2\) and \(O(n/W)\) groups. Test each group separately, retaining the original reserve **as a second arc**. Starting from its interval, each addition by a two-point menu increases width by the full \(d_i\), by overlap or adjacency. Both reserved regions together cost less than W. Thus (3) follows from §1. More generally the same argument uses an entire finite support menu whose successive gaps are at most \(H+1\), giving its full diameter in (3). No condition on the widths or ordering of the positions of the supports along C is needed.

For instance, when \(t+z=O(n^{1-\epsilon})\) for fixed \(\epsilon>0\), [the block argument](many_prescriptions.md#2-two-distance-observations) and [two-connected diameter](biconnected_diameter.md) allow \(R=O(n^{1-\lambda})\) with fixed \(\lambda>0\). Set \(\alpha=\min(\lambda,\epsilon)/200\). For every \(m\ge n^{1-\alpha}\), (1) then holds for large n and (2) and (3) are \(O(m n^{-\lambda/3})\), since \(27/200<1/6\). This uniform restriction applies at the actual order minima subject to the length threshold, without a separate near-power premise.

An independent review checked the original block, price crossing and grouping argument. The [local controls](check_reserved_arcs.txt) include a joint two-region lift, a mesh crossing and greedy grouping with weights. No claim of a linear number of unit supports on a long cycle is made. The independent savings from [polynomial switches](polynomial_switches.md) can have far larger gaps than the reserve in (3), or require a different pairing of the outside strands.

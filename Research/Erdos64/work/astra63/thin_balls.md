# Few roots can have a thin completed ball

1 January 2027 UTC. This sharpens the exceptional-set bound in [Vivian 694 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/40955d63/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-694.md#2-a-new-simultaneous-polynomial-radial-floor-from-the-all-scale-path-theorem) for balls of sufficiently small volume. We use the [block path bound](block_path_power.md#3-local-and-aggregated-savings), [terminal chains](terminal_forest_boxes.md#2-blocks-at-the-terminals), and [signed Steiner forest](signed_steiner.md). There is one random choice of branch per fork of a tree, used only to assign numerical weights. The actual exterior price tests take place on genuine simple cycles.

## 1. Result

Let G be a graph of least order in either the full or one-defect class of counterexamples, n its order and R its radius. There are absolute constants \(0<\epsilon<1/4,C<\infty\) with the following consequences of the cited inputs. Use \(B_r(x)\) for the closed ball of integer radius r.

* For \(1\le r\le R\), among disjoint r-balls of order at most \(r^{1+\epsilon}\) there are at most
\[
                         C n\frac{\log(2+r)}{r^2}.               \tag{1}
\]
* For \(1\le r\le R\) and any \(m\le r^{1+\epsilon}\), the number of vertices with \(|B_r(x)|\le m\) is at most
\[
                        C n\,m\frac{\log(2+r)}{r^2}.             \tag{2}
\]
* Outside a fraction \(O(t^{-1+\epsilon}\log(2+t))\) of the vertices, every completed ball at a root, simultaneously from scale t through R, has order at least \((r/2)^{1+\epsilon}\). If **one** ball of order at most \(r^{1+\epsilon}\) exists for such an r, then \(n\gg r^2/\log(2+r)\).

The constants in (1) also allow an arbitrary fixed multiple in the volume threshold, with corresponding dependence. This uses the one-defect cutoff and unevaluated asymptotic estimates. It does not change the numerical floor for a first failure. It gives neither a lower bound on the consecutive volume ratio at every scale, nor \(n\gg R^2/\log R\) without the indicated small-ball premise.

## 2. Which graph contains the balls?

Write N for the one-defect order. In the first instance work inside a 2-connected ambient graph of order \(n\le 2N\), with at most one original vertex below degree three. Use k disjoint balls of radius r, each center having eccentricity at least r in the ambient graph. We do not require every vertex in the graph to have that eccentricity.

The one-defect minimum itself is 2-connected by [terminal comparison](terminal_comparison.md#exact-reduction). For an unrestricted minimum we have \(N\le n\le2N-1\). If there is a cutvertex v, the argument of [Pass 694](https://github.com/EvanDashRust/Conjecture-Killers/blob/40955d63/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-694.md) gives two blocks of order N meeting just at v. Indeed each component off v needs at least \(N-1\) sites by restoring v and pruning a leaf if necessary. Equality is necessary in both, and v has two contacts on each side by the two order comparisons. Both restored sides are one-defect minima.

In this case in each original r-ball keep a length-r geodesic from its center. At least half is a contiguous portion in one block. The middle of that portion is the center of a ball of radius \(\lfloor r/8\rfloor\) in that block, contained in the original ball, with the required eccentricity. These new balls remain disjoint. Apply the estimate inside the two blocks separately and sum. Fixed changes in scale are harmless by the multiple in the threshold. Bounded values of r are covered trivially by increasing C.

## 3. Each ball gives a tree whose every exit costs a lot

Let the order of one ball be \(m\le C_0 r^{1+\epsilon}\). Choose an integer \(r/2\le j<r\) with \(|S_j|\ll m/r\) by averaging, and take the induced j-ball. It is connected, the sphere is nonempty and every interior site retains every original incidence. Mark just the center and the sphere. The single original low site, if present, will be charged in degree counts. It does not lose any incidence unless it too is on the sphere.

Use the tree of sites and block centers including bridges. Keep its minimum subtree spanning the marks, rooted at the ball center. Every block center stays, since a removed center gives a hanging branch without a mark off its attachment. All vertices of this open branch have their original incidences, contradicting ambient 2-connectivity. Every removed real site therefore belongs to just one block. All leaves of the subtree are real and marked.

Here is a precise decomposition for weighting the routes. A block center of degree at least three in this subtree is branching. Charge any visit to its block by a longest path there. The rest of the block centers have degree two. Combine consecutive such centers across real sites of degree two other than marks, into maximal chains. All chains have real sites at both ends. There are \(O(1+m/r)\) chains and branching blocks, with summed branching degrees \(O(1+m/r)\), by the tree degree count. For branching blocks the summed number of sites of degree below three within the respective blocks is likewise \(O(1+m/r)\). Only the retained sites, counted at their incidences to branching centers, and the possible one original low site can cost this count. Total block order is \(O(m)\) by the block-tree identity.

A chain region consists of its whole blocks and all their edges. No open site has lost an original incidence. An internal joint has only the two displayed block incidences and is unmarked. All other open sites of a block are pruned real sites. The only possible low sites in the region are the ends and at most one additional original low site.

Put single-block chains into the list of individual blocks, charging bridges directly. The remaining h chain regions have disjoint open parts and meet only at common ends. Each has a real exterior bypass. Indeed every internal passage between its two ends uses a particular joint. Of two internally disjoint paths between those ends in the ambient graph, at most one can be internal, and any path using the open region must be internal. Let \(p_i,c_i,E_i\) be, respectively, the terminal maximum, circumference and largest \(b-2a\) of an entire interval of through prices in region i.

We can fix the exponent in §1 as follows. For \(\epsilon\le1/4\) the quantity \(1+m/r\) is \(O_{C_0}(m^{1/2})\). By [aggregate block bounds](block_path_power.md#3-local-and-aggregated-savings) with fixed exponent \(1/2\) the sum of individual block charges is \(O_{C_0}(m^{1-\alpha})\) for some fixed \(\alpha>0\). Include the bridges here. Also \(\sum_i c_i=O_{C_0}(m^{1-\alpha})\) on decreasing \(\alpha\) by a fixed factor if needed. Apply [physical circumference](physical_circumference_power.md) on each chain with at most three low sites and sum by concavity using \(h=O_{C_0}(m^{1/2})\). Choose \(\alpha\) small enough also for [the single path estimate](block_path_power.md) in the ambient block with at most one low site.

Take \(\epsilon>0\) small enough that \((1+\epsilon)(1-\alpha)<1\). All preceding \(m^{1-\alpha}\) charges are then \(o(r)\) uniformly at large r. If \(m\ge N\) then ambient order is at most \(2m\), impossible at large r by that single path bound. Thus all chain orders qualify for [linear omission](linear_omission.md#1-statement), giving
\[
                         p_i\ll (E_i)_++c_i+1 .
\]

Every tree route from the center to its **first** sphere mark traverses its chains completely, since the center and marks were split sites. It lifts to an actual path by taking a passage in each block. Blocks on a tree path share only the required consecutive joints. Every such lift has length at least j by the distance of the final mark. The preceding estimates imply, uniformly on **every** such route,
\[
                    \sum_{i\ \mathrm{on\ route}}(E_i)_+\gg r .  \tag{3}
\]
A different maximizing interval can be used at every region. This statement requires neither the same exterior for all routes nor a long single region.

## 4. Weights on the chains

At each node of the rooted tree that is not yet a sphere mark, send equal fractions of the incoming mass to all children, starting with one at the center and stopping at the first sphere marks. Every positive-mass branch reaches such a mark. Give a chain region i its probability \(w_i\) of traversal and ignore zero weights.

For each integer \(a\ge0\), the chains of weights \(2^{-a-1}<w_i\le2^{-a}\) are an antichain. Indeed two different chains in order on one traversal are separated by at least one split into at least two children. A real branching site or a branching center between chains has that property. A sphere mark would have stopped the path, and a degree-two real site between two degree-two centers was suppressed. The chain weight therefore drops by at least a factor of two. An antichain has summed probability at most one per ball. Thus there are at most \(2^{a+1}k\) chains at this scale over the k disjoint balls.

Take expectation in (3) and sum over the balls. For each weight class apply [the common forest estimate](signed_steiner.md#1-result) to all its genuine regions at once, using ambient order n and at most one low site. Their number is at most n because each has a nonempty private open part. The monotonicity of \(h\log(2+n/h)\) gives
\[
 \begin{split}
        k r &\ll \sum_i w_i(E_i)_+\\
            &\ll \sum_{a\ge0}2^{-a}
                  \left(1+\sqrt{n\,2^{a+1}k\log(2+n/k)}\right)\\
            &\ll \sqrt{nk\log(2+n/k)}.
 \end{split}
\]
At \(k>0\) this implies (1). Indeed if \(k\ge n/r^2\) the logarithm is \(O(\log(2+r))\), and otherwise (1) already holds. This weighting is why the number of exits of one ball does not appear in the final bound.

## 5. Counting exceptional roots

For (2) choose a maximal disjoint collection of balls of radius \(\lfloor r/2\rfloor\) centered in the indicated set. The balls with the same centers and radius r cover that set and individually cost at most m. Apply (1) with a fixed multiple in the threshold. Finally sum (2) at dyadic scales from \(t/2\) up to R and take for each intermediate radius the nearest dyadic below it. The series is bounded by \(O(t^{-1+\epsilon}\log(2+t))\) for \(t\ge2\).

For one ball the lack of any fixed-exponent superlinear volume growth in the specified range is paid by a near-quadratic lower bound on the order of the **whole graph**. It need not be paid inside the ball. The [finite controls](check_thin_balls.py) and [receipt](check_thin_balls.txt) test the weighting and the loss from the global square-root estimate on trees, separately from the asymptotic inputs.

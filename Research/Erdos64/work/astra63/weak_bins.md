# Adjustable projections at any prices of the weak slots

Use a finite simple logical graph with every edge either bare of cost one or carrying a positive integral interval \([l,u]\) with \(u\ge2l+1\). The independent sum around each simple circuit misses every power \(4,8,16,\ldots\). A bin is a simple path. Take vertex-disjoint bins and represent the edges of a simple graph on them by paths joining their indicated bins, with pairwise disjoint supports including tips, and open interiors off the bins. Call these paths ears. Require each ear to contain a nonbare edge. Let \(B\ge2\) be an integer bounding **logical** lengths in edges of bins and ears. No bound is imposed on any physical price.

**Claim.** With t bins the number of ears is
\[
                O\big(t B^{7/9}\log^{14/3}(2B)\big).            \tag{1}
\]
This transfers [the adjustable projection estimate](adjustable_projection.md) using the [seven-interval obstruction](disjoint_rails_loss.md#seven-intervals). It works with unrestricted lengths for the slots on both kinds of paths. All cardinality estimates below count logical objects.

## Large ears and separated tips

Write l for sums of the lower prices, counting one for bare. Every path of h edges has signed cost at most h. Take an absolute K forcing a balanced four-clique subdivision above K edges per site, with the [balanced theorem](https://arxiv.org/pdf/2204.12012#page=2).

There are at most Kt ears with \(l\ge8B\). Otherwise take a balanced subdivision with p ears per branch and lift through the bin paths. At a branch bin use the median of the three tips, and at an internal bin use the path between the two tips. This gives a subdivision, since the open ears are disjoint and each bin is used only once. Each branch has lower price at least \(8Bp\) and signed cost at most \(Bp+B(p+1)\le3Bp\), impossible.

Leave those ears out. For each bin choose any subset of the remaining tips at pairwise distances at least \(32B\) **in the lower price on that bin**. Then the sum of all chosen counts is \(O(t)\). Indeed mark their incidences and color bins red and blue independently with equal probability. Some coloring keeps at least one quarter of the marks on ears going from the marked red end to a blue end. There is at most one kept mark per ear.

If the total were greater than \(4K_{10}t\), where \(K_{10}\) forces a balanced ten-clique subdivision by the same theorem, take such a subdivision in the retained bipartite graph. Join four of its branch sites in pairs via six different intermediate branch sites as in [the arbitrary-degree argument](arbitrary_bare_loss.md#two-tests-on-the-extra-edges). The new common branch length p is even and at least four. On lifting as before, each branch has at least \(p/2-1\ge p/4\) internal red visits, each contributing at least \(32B\) in lower price. Thus its lower price is at least \(8Bp\) with the same bound \(3Bp\) on its signed cost. Again the seven intervals exclude this.

## Split at cost measured on the tips only

On each bin take the leftmost remaining tip as the first start. Group it with all tips strictly less than \(32B\) lower cost to its right. Continue from the leftmost ungrouped tip. The starts are separated as required, so there are only \(O(t)\) groups.

For each group use just the subpath from its first to last tip, possibly one site. These bins are disjoint and have lower price at most \(32B\). An original crossing still joins two different bins, with no repeated pair after refinement. We never cut the interior of a link to assert new degree properties, and a single price jump of any size between two successive groups costs only one new start.

Replace each retained bin edge by a private path of its lower price. For each remaining ear use two new private paths between its tips, of lengths \(p'=l\) and \(p'+1\). These prices occur on the same logical ear by increasing one nonbare edge one unit. The new auxiliary graph is simple, since at most one of a pair of new arcs is a direct edge and the tips belong to different bins. A simple circuit using both arcs of one ear is just that pair and has odd length \(2p'+1\). Any other simple circuit projects to a genuine logical simple circuit with allowed prices. This remains true on repeated visits to one bin, since spatially different uses of the bin are disjoint and suppression of a subdivided edge cannot create a repeated old site.

The auxiliary graph therefore meets the hypotheses of [adjustable projection](adjustable_projection.md) in its difference-one version with price cap \(32B\). This gives (1), including the initially omitted \(O(t)\) ears on restoring their count.

The construction certifies an **upper count** under independent interval avoidance. It makes no claim that artificial inserted vertices are full or that an artificial graph is an admissible one-defect comparison. For the resulting escape bound on logical cycle packings see [logical fans](logical_fans.md).

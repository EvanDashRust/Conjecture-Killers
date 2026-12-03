# Size of a genuine least-host shore at bounded terminal circumference

Suppose G has minimum order among counterexamples to the unrestricted minimum-degree-three statement. Let H be one shore of a proper two-edge cut with distinct nonadjacent terminals s,t and put F=H+st. Assume F is q-vertex-connected for q=2 or 3. This is an explicit hypothesis. Let b be the longest simple terminal length in H. Then

    |V(H)| ≤ (4^(2b)−1)/3.

In particular no maximum-degree hypothesis is needed to bound the order when seeking a least-host shore at a fixed terminal scale.

To see this, let W separate F, k=|W|, and ignore the component containing any surviving terminals. There is at most one, since st is an edge of F. Every remaining component has at least q distinct neighbors in W. In any nonempty subfamily of these unmarked components some w has exactly one or two physical neighbors in their union. Otherwise keep the union and all w having at least three neighbors in it. All retained sites then have degree at least three. This is a nonempty proper subgraph of the dyadic-free graph G, contradicting its least order. All contacts counted are real because the components are unmarked.

Peel such a w together with every component of the current family meeting it, at most two components per step. A surviving component still has all its original q feet among the unpeeled sites. At most k−q+1 steps can therefore be taken, even at the final nonempty step. It follows that

    number of components of F−W ≤ 2(k−q+1)+1.

The same proof applies to the minimum ordinary pole of UnrestrictedPoleCuts.md, since a smaller subgraph with minimum degree three is a member of its comparison class. Thus in either case F is at least 1/2-tough. By Shan's Theorem 1.2 the circumference of F is at least ceil(log_4(3|F|+1)). In the other direction a cycle through st has length ≤b+1. For a cycle disjoint from the edge st, join s,t by disjoint links to distinct sites of the cycle by 2-connectivity, allowing zero-length links for terminals already on it. Truncation at the cycle and disjointness exclude st. Either complementary arc gives a physical terminal path, so the circumference is at most 2b. This proves the estimate. [Shan, Theorem 1.2](https://arxiv.org/html/2609.12135v1)

An analogous bound makes every exact-spectrum test with cap connectivity effective. Suppose an order-minimal dyadic-free ordinary pole H with a simple 2- or 3-connected cap realizes a particular terminal menu S with r lengths and maximum b. Preserve one terminal path per length. For any separator W with k≥3 sites, at most rk+1 components of F−W meet these paths. Indeed along each path there are at most k+1 pieces, and if an endpoint survives, its component is the same distinguished component for all paths. If neither survives there are at most k−1 pieces per path. The independent-tree argument in WholeComponentSparsification.md keeps at most 6k components to preserve 3-connectivity, or both 2-connectivity and the degree requirements. Keep the path components as extra pieces. No new terminal length can appear on restriction and each required one remains. A discarded component would contradict order minimality. Thus c(F−W)≤(r+6)k+1. At k=2 in the 2-connected case the two root trees and one tree after removing their first root, with degree reservations, still cost at most 6k components. At k=1 the cap remains connected. Win's criterion yields a spanning tree of maximum degree r+8. Treedepth is at most circumference for a 2-connected graph; a tree of maximum degree K and treedepth ≤2b has at most (K^(2b)−1)/(K−1) sites. We conclude

    |V(H)| ≤ ((r+8)^(2b)−1)/(r+7).

The first bound concerns a globally least host or minimum ordinary pole. The second is a bound on the size of a representative for an exact spectrum, under the given cap-connectivity hypothesis. It does not imply that all realizations have bounded order. [Win's criterion and treedepth estimates, Shan §2](https://arxiv.org/html/2609.12135v1)

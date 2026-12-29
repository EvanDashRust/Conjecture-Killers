# Pass 414 second addendum — either simultaneous returns or an exact exterior cut

29 December 2026 UTC. This gives a precise dichotomy for the uniform maximum-packing bank obtained in the [first addendum](Pass-414-Addendum.md). It treats returns through the exterior forest. It does not presume that many parents have such returns.

Let \(\mathcal C\) be a maximum-cardinality packing of q vertex-disjoint cycles in a finite simple graph G. Its complementary induced graph W is a forest. Choose any subset \(\mathcal D\) of the parents, and for each site of a chosen parent select at most one actual edge from that site into W, if present. In a subcubic graph this can include every such edge. At higher degree it is an explicit clipped selection; no bound on all unselected incidences follows.

For any two distinct selected contact sites u,v on the **same** parent, with respective exterior ends x,y lying in one tree of W, take the unique x-to-y path in W, permitting a singleton if x=y. With its two selected boundary edges this gives a genuine return to the parent. Let \(\mathcal P\) be the family of those exterior paths, retaining their endpoint labels, and let r be the maximum number of *different* designated parents admitting one such return each simultaneously with disjoint open interiors.

## Exact hitting set

For a finite family of connected nonempty subtrees of a forest, the maximum number of disjoint members equals the minimum number of forest vertices meeting all members. Here is the direct greedy proof for our paths (also valid for subtrees). Root each tree. Every member has a unique shallowest vertex, ancestral to every vertex of that member. Choose a member P whose shallowest vertex a has maximum depth among currently available members. Every other available member Q intersecting P contains a: its shallowest vertex is an ancestor of the intersection and has depth at most that of a. The path from that ancestor to the intersection passes through a and lies inside Q. Put a in the hitting set and discard all members containing it. Remaining members are disjoint from P. Repeat in the remaining family. The chosen members are disjoint and the hitting set has one vertex per chosen member. Every hitting set needs at least one vertex per disjoint member, establishing equality. A singleton path poses no exception.

Let p be this packing/hitting number for \(\mathcal P\). Because each parent site selects at most one spoke, disjoint exterior paths use distinct contact sites, even if those paths were originally candidates with repeated labels. The p chosen returns therefore satisfy Alice's [three-return bound](Pass-410-Addendum.md) separately at every designated parent; their open interiors miss the entire original packing. At most three belong to any parent. Keeping one per parent gives \(r\ge\lceil p/3\rceil\).

Consequently there exists a set \(S\subseteq V(W)\) with
\[
                        \boxed{|S|=p\le 3r}
\]
such that every component T of W-S has at most one selected contact to each parent in \(\mathcal D\). Otherwise the unique tree path between two such contact ends would avoid S, contradicting the hitting property. Selected returns in different components are not artificially identified, and paths through vertices of another packed cycle were never in the family.

Thus either many distinct parents admit simultaneous real reserved returns (the exact hypothesis for the all-sides and connected-remnant arguments), or one can hit **all repeated same-parent tree contacts** by a small number of exterior vertices.

## Degree and distributed-contact consequence

In a cubic graph select every exterior edge incident with a designated parent, and let T be a component of W-S. Let \(b_T\) be its number of edges to designated parents, \(b'_T\) its edges to unchosen parents, and \(a_T\) its edges to S. The tree degree sum gives
\[
                      b_T+b'_T+a_T=|T|+2.
\]
In a subcubic opening with degree exceptions of total deficit \(d_T\) in T, replace the right side by \(|T|+2-d_T\). Since every edge counted by b_T has a different designated parent, T has at least \(|T|+2-d_T-b'_T-a_T\) distinct designated-parent neighbors. Summing over nonempty components gives
\[
              |W-S|+2c(W-S)\le
              \sum_T |{C\in\mathcal D:E(T,C)\ne\varnothing\}|+
              \sum_T b'_T+3|S|+\sum_T d_T .
\]
Here every selected edge to S counts in its actual cut, and subcubic degrees bound their total by 3|S|. For general degree, the degree-sum lower bound still applies to all unselected incidences, but the term 3|S| must be replaced by the actual degree sum at S. Unclipped surplus edges to designated parent sites must also be added to the right side; the selected contact count cannot stand for them. In a cubic graph with all parents designated and small S, any large surviving exterior tree must contact many different parents, rather than repeatedly attaching to one.

This reformulates the failure to produce simultaneous returns into a concrete small-cut and distributed-incidence branch. It needs no bound on physical prices or on the original tree sizes. It does not handle genuine returns that use other parents, direct rim chords not routed through W, or bound the number of unchosen parent contacts. The next target is the distributed-contact branch together with the uniform bounded parent bank, not an assumption that the new cut has small degree at arbitrary hubs.

## Replay

The accompanying finite control generates random forests and path families and compares the greedy hitting/packing number with exhaustive disjoint-path packing and hitting-set enumeration in small forests. It is a check of the combinatorial lemma, not a graph census or an absolute ceiling.

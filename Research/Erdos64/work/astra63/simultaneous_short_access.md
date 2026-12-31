# Simultaneous shortening to arbitrary targets after sparse deletions

31 December 2026 UTC. This generalization of the approach argument uses [the bounded cut for deep stems](deep_stem_cut.md) and [clipped logical distance](clipped_logical_distance.md). It needs neither a width failure nor a large price at the targets.

## 1. Statement

Take a qualified rigid opening as in [clipped routes](clipped_routes.md#1-scope) of a genuine ordinary derivation below N, with common logical scale M tending to infinity. Use the logical graph of the opening with the marker absent, true whole slots unreplaced. One may first remove
\[
       o(M/\log(2M))\ \text{arbitrary logical vertices},\qquad
       o(M)\ \text{arbitrary logical edges}.
\]
Call the remainder G. On **any** simple logical path P of G take vertex-disjoint stems \(S_i\) from distinct P sites to arbitrary designated sites, meeting P only at their respective starts. Require local shortestness as in [the cut lemma](deep_stem_cut.md#statement). Then, outside \(o(M)\) records, all the stems have \(o(M)\) logical steps. Their costs at true minima are also \(o(M)\) by [short physical minima](shadow_prices.md#6-short-physical-minima).

In particular any system of vertex-disjoint prescribed connections from distinct P sites to fixed targets in G, meeting P only initially, may be rerouted simultaneously so that this conclusion holds. Minimize the total length with the same starts, ends and pairing before dropping the exceptional records. No extremality of P, no size comparison for the original stem interiors and no bound on the removed vertices' degrees are required. We do not claim that a chosen rerouting preserves other resources formerly disjoint from the stems, apart from vertices and edges protected by actual deletions.

## 2. Proof

Suppose \(\Omega(M)\) of the \(S_i\) have more than \(3d\) steps, with \(d=\lceil\epsilon M\rceil\) for fixed \(\epsilon>0\). Every simple path of G has \(O(M)\) steps by clipping. Apply [the deep-stem cut](deep_stem_cut.md) to obtain a bounded set \(Z_0\) with all but boundedly many of these stems surviving, at endpoint distances above \(2d\) from \(P-Z_0\) in \(G-Z_0\). Add the two marker ends if necessary, losing at most two stems.

Mark all sites at distance at least d from \(P-Z_0\) in that same graph, including unreachable sites. The [packing of ears of length at least d](deep_stem_cut.md#1-two-packing-facts) is bounded, evaluated on the original intact P in G. Hence [Thomas–Yoo Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) gives a further bounded cut hitting every return between distinct surviving P sites and containing a mark. Let Z be the union of the two cuts. In the return core T on \(P-Z\) in \(G-Z\), every site has distance **less than d** from \(P-Z_0\) in \(G-Z_0\). The core cannot contain a mark, since a path touching a mark can be restricted between consecutive base hits around that mark.

Every surviving long stem enters some component W off T through its one joint x in T, and ends there. The [return-core property](r2.md#the-return-core-and-a-separator-lemma) ensures uniqueness of the joint; the stem cannot leave and return at the same joint. Since the stems are disjoint we have distinct W and distinct x for the listed long stems. Drop the \(o(M)\) such W containing an end of one of the initially deleted edges. All remaining W have full stars in the original logical graph except for exits to x and to labels in
\[
                  Y=Z\cup\{\text{initially removed sites}\}.
\]
In particular \(|Y|\log(2M)=o(M)\). Each W must see at least two distinct labels by 3-connectivity, since the surviving base has linear order elsewhere.

For each remaining W, take its physical expansion including the incident slots to x and all labels, and identify those label ends to one site. A duplicate or a new dyadic gives a proper path between two different labels of power length at least two. It avoids all other labels and uses whole slots on a simple logical path. These witnesses across different W are private off Y even when they visit x. There are \(O(\log(2M))\) powers to consider since by [clipping and near-linear pricing](clipped_logical_distance.md#1-statement) an arbitrary simple logical path has total true maximum \(O(M\log^C(2M))\). At a single power their projection is simple and dyadic-free by separate or simultaneous physical restoration, so has at most \(2|Y|\) edges by the strict order comparison. Thus only \(o(M)\) folds fail.

On any successful fold the merged degree is exactly two and the degree at x is at most two. Otherwise the full stars off these two vertices would give a smaller one-defect obstruction, pruning x if a leaf. The physical graph compared here is a folded subgraph strictly below N. Thus W, retaining its interior logical edges only, loses incidences at at most **four** sites, the inward ends of all its outgoing slots. The [clipped distance theorem](clipped_logical_distance.md#1-statement) applied in the original opening shows that any two sites in W are at logical distance \(o(M)\) inside W, uniformly over these components. This holds trivially for a singleton. Therefore a surviving target in W can reach its joint x by \(o(M)\) steps in \(G-Z\). That joint was within d of \(P-Z_0\) in \(G-Z_0\). This contradicts the stipulated distance above \(2d\) in the latter graph and proves the theorem.

The success condition was used only to bound how many entrance sites of W lost any incidence. There was no assumption that the deletion of one high-degree vertex from an arbitrary component is a bounded-damage operation.

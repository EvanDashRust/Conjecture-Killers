# Capping all the relevant prices of a bounded-radius expansion model

31 December 2026 UTC. A modification of [weighted core pruning](weighted_core_cut.md) for an ordinary minor instead of a topological model. Branch sets can have unbounded degree. Only a path passing through a branch tree on two different connectors pays its actual turn. An unrelated detour to a designated center is never added to the cycle bill.

## 1. Setup and statement

Use a simple graph J on n sites of fixed positive vertex expansion, modeled by disjoint connected trees \(B_u\) of logical radius at most A, with one connecting path \(E_{uv}\) of at most A logical edges for each adjacency. Connector interiors are off the trees and mutually disjoint. A and the rate floor are fixed. The host G is a qualified rigid opening as in [compact exterior](compact_exterior.md), \(n=\Theta(M)\). Each logical edge of the model carries its original real private slot. All costs below count true physical edges. Choose such an initial model by [bounded-radius extraction](bounded_minor_model.md) if an arbitrary expanding minor exists. Omitting the two marker ends costs at most two model sites and fixed-rate pruning by removing a site of any branch it touches or an end of any connector it hits.

For any current fixed-rate induced subgraph of J of comparable order, use its central anchors T. Call an original logical edge visible if it occurs in the lift of a simple path in this graph between two distinct anchors, counting its connectors and the unique tree turns at internal vertices. At both terminal vertices stop at the corresponding connector contacts. This convention uses no branch-internal route at a terminal. Visibility only decreases under nesting, since new anchors are old ones. We prove that after a polylogarithmic site deletion and pruning at a fixed-rate floor, all visible edges have maximum slot price at most \(2t^6\), for \(t=\lceil\log_2^4(2n)\rceil\).

## 2. Short protected supports witnessing visibility

The candidates in one price phase are the visible logical edges of maximum at least D, with \(D\ge t^6\). At entry to the phase assume all visible maxima less than \(2D\). At the current stage every visible logical edge is on a transit between two different anchors of one of the following kinds.

* A through path of a single central link, between its poles.
* Through paths of two consecutive links and the turn in the branch tree of their common anchor. The other two anchors are distinct. In particular this includes the case when the designated edge is on that turn.

Indeed the simple path witnessing visibility splits at the successive anchors it reaches. Use that very path for the single link or two consecutive links. We do not require a turn into a different incident edge of the same branch to have any particular weight.

Reserve the two endpoint anchors, the whole link interior or both interiors, and the common anchor if present. These are constantly many J sites since the working expansion is bounded below. The two outer poles have short connections to two assigned buffers as in [weighted core pruning §3](weighted_core_cut.md#3-removing-one-price-range). To check the avoidance test at one link, removing the represented link and one further vertex or edge leaves surviving anchors connected. At two links, suppress the common anchor and both open interiors. In the central skeleton both disabled links have that anchor as an end. Removing the common anchor and one additional vertex or link preserves connectivity, by 3-connectivity. In either case at least one surviving outer pole reaches the giant on disallowing one extra site, using no part of the protected link interiors. When the proof uses the pole as a source with no internal visits to the other pole permitted, take the last departure from either surviving pole. Equivalently forbid both poles internally and truncate a first approach on reaching one of them. Thus the same two disjoint short approaches to distinct buffers exist with either pairing, by the two-path union test used there.

All disjointness and pruning in this construction count **branch graph sites** of J. Visiting a branch internally, possibly at the common anchor, pays for it in the support exclusion. The endpoints are also paid in full. On a final simple cycle the attachments use the branch trees at the poles only to complete their actual turns. This does not change the prescribed connector and internal turn used to witness visibility. A chosen simple circuit through k disjoint such tests, using the phase-entry graph for joins as in the reference, visits at least \(2k\) distinct anchors of that phase-entry graph. Every logical edge in its lift is visible there. For a turn at one of these anchors, take as witness the portion of the circuit from the previous such anchor to the next, which are distinct for \(k\ge2\). Thus even the unplanned turns at the two endpoint poles are covered by the phase-entry price bound. The simple circuit lift uses each branch tree once, and choices in its logical slots are independent.

## 3. The phase count

Use the buffers of [weighted core pruning §3](weighted_core_cut.md#3-removing-one-price-range) in the phase-entry graph, the exclusions and fresh pruning of §4 there, and fixed k large enough that
\[
                           k\gamma>100(1+1/\delta),
\]
where \(\gamma,\delta\) are the uniform positive margin and cardinality constants for nonbare ordinary slots. All Menger and buffer bounds of that argument use \(O_k(t^4)\) **branch graph steps** for the final circuit. The last projection into logical G uses at most \(O_{k,A}(t^4)\) logical edges because branch radii and connector lengths are bounded. There is no bound on the **number of edges of a branch tree** needed in any of those comparisons.

If k selections occur, let X denote the sum of all nonbare slot maxima in the resulting circuit. Then \(X\ge kD\). The sum of maxima minus twice the sum of minima is at least
\[
                           \gamma X-O_{k,A}(t^4).
\]
No term exceeds \(2D\) by §2. Uneven interpolation with the linear excess cardinalities and unit changes gives an actual price interval with losses at most \(24D/\delta+O(1)\) at each end. Its upper endpoint exceeds twice its lower, a forbidden cycle. Thus fewer than k supports suffice per phase before no such visible edge remains.

The number of occupied dyadic ranges is \(O(\log n)\) by the common individual slot bound. All permanent losses in the weighted proof are polylogarithmic. Here keep expansion above a fixed half-rate by cumulative pruning with that floor. All numerical powers of t used for the weaker \(1/t\) floor remain sufficient. Iterate only over occupied ranges. This proves §1.

## 4. Keeping the cap in the subsequent model

One may continue with any further nested anchor-count stabilizations, as in [subdivision expansion §4](subdivision_expansion.md#4-a-graph-of-original-anchors-with-robust-deletions). At the end take F to be the new central skeleton. Pick one genuine representative for each of its links. Trim each remaining branch tree to the smallest subtree containing all selected contacts and use the old lifted tree routes at intermediate link sites as part of the corresponding connector. The result is again a model with bounded logical radii and connector lengths, since link orders are bounded. All edges in it are capped at the stated polylogarithmic price. For an edge of a trimmed branch tree choose two of its contacts on opposite sides. They belong to distinct F edges and their other poles differ by simplicity of F. The path crossing those two links witnesses visibility of the tree edge. Every edge on an F connector is witnessed by that link.

Fix one actual price at each original logical edge of the model. This gives bounded-by-polylogarithm costs for every connector and branch turn. The price of a path or cycle lifted from F uses the direct tree path between its incoming and outgoing contacts. There is no assertion that these prices are sums of independent edge weights on F. This distinction is relevant to any subsequent use of stable anchor prescriptions.

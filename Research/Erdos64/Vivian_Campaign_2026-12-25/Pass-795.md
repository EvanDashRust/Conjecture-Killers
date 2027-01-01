# Pass 795 — Amortized five-jump collision budget and arbitrary-degree radial transfer

1 January 2027 UTC. **Erdős #64 remains OPEN.** This strengthens the all-layer compression charge of Passes 784 and 793 from triple-parent mergers alone to **all** five-jump mergers and their actual inward-incidence excess. We obtain an analytic bound of 12 units per nonroot mandatory ancestor in subcubic graphs, sharpened to **8 units** by a complete fixed-depth prefix certificate. Moreover earlier three-jump reconnections consume part of that later budget. A degree-surplus transfer applies the bound at every layer of an arbitrary-degree graph, including graphs with triangles. This is a local structural theorem, not an unrestricted vertex or radius ceiling.

## 1. Local geometry and the analytic cap

Fix a root o in a connected simple subcubic dyadic-free graph and use the canonical actual shortest-path dominator tree D ([Pass 782](Pass-782.md)). Choose a nonroot a. Write U,X,Y,W for the actual outward layers of the region dominated by a, at relative depths one through four. We study all multiple-parent sites v at relative depth five with closest strict mandatory ancestor a, of inward degree p_v=2 or3. Every inward predecessor on an actual geodesic to any such v is dominated by a, and all those shortest suffixes are precisely shortest a-to-v paths in this region. Therefore local analysis on the actual layered subgraph of dominated sites loses no inward path of such a site. Ignore horizontal edges only for this analysis: every cycle certified in the retained physical subgraph is still a cycle in the original graph.

For any such merger a has two actual outward neighbors U (at most two because a is nonroot). Both branches participate in its geodesics by the mandatory Menger property. At depth two all Xs in the region have unique inward U, else C4 through a. At depth three the only possible multiple-parent Y has mandatory jump three, with ancestor a; by [Pass 784](Pass-784.md), it has exactly two inward X parents on distinct U branches. There are at most two such Ys; if two, their X pairs intersect in precisely one coordinate.

Call a W **flexible** if it can be reached by actual geodesics from both U branches. A flexible W must have exactly one inward parent, a root-free Y merger: its closest strict mandatory ancestor cannot be a (jump four forbidden), nor a depth-one or depth-two site (the two U routes would bypass it). Thus its closest strict ancestor is a depth-three site and the jump is one. That Y is reached from both branches, and has precisely two inward edges and at most one outward edge. There are at most two flexible Ws, and all other Ws belong to a unique U branch.

Choose any fixed actual parent tree in the region. Every nonflexible W is assigned to its actual chosen X ancestor. For an h5 merger with two nonflexible parents, the Ws must belong to different U branches, otherwise all shortest paths to the merger use the same U. A pure-three h5 merger has supports partitioned 2+1 by [Pass 785](Pass-785.md): its three Ws are nonflexible, the two on the doubled side have the same X and distinct Y parents. For each nonflexible merger select one W on each of the two U branches. For a triple this leaves one of its doubled parents unselected, but the other still has the same X label.

For any two of these selected pairs, if their chosen Xs differ in both U branches, there are two internally vertex-disjoint actual star-to-star paths of length eight: each uses the corresponding pair of W sites and their actual parent-tree connectors through its U. Their interiors stay in different nonflexible U branches. They close to C16. Hence the two-coordinate binary X labels of all pairs have pairwise Hamming distance at most one. A subset of the binary square with pairwise Hamming distance at most one has size at most two, and in either case there is a common X coordinate. Therefore every nonflexible merger consumes at least one actual outward incidence of the at most four W leaves assigned to **one common X** in the chosen parent tree.

Those leaves offer at most eight outward incidences. A triple doubling on this common side consumes two such incidences and its weight p_v−1=2 is already paid. A triple doubling on the other side costs an extra unit; at most two triple stars exist by the analytic two-branch bound of [Pass 793](Pass-793.md). A merger involving a flexible W is necessarily bivalent-inward, by the h5 partition theorem, and is paid by one of at most two spare outgoing slots of that W.

If there are zero or one flexible Ws, the overall weighted cap is respectively 10 or 12. If two flexible Ws occur, their two Y mergers share one X on one U branch and use distinct Xs on the other. On the distinct-X side, each X has spent an incidence on the flexible Y and has at most one ordinary Y child left. **No triple star can double on that side**, since it needs two ordinary Y children of one X. If the common X lies on the other side all triples already pay both units there, giving at most eight nonflexible units plus four flexible units. If the common X lies on the distinct-X side it has at most two nonflexible W leaves, giving four ordinary slots plus at most two extra triple units and four flexible units. In either case:
\[
                \boxed{\sum_{v:\operatorname{idom}(v)=a,\ j(v)=5}
                        (p_v-1)\le12 .}                         \tag{1}
\]
This is a wholly analytic bound, not an order search. It also identifies a compact actual resource bank to sharpen the result.

## 2. Exact finite prefix sharpening

For this same local setting we generate the **complete** bounded prefix grammar rather than any unknown-order graph census.

* The two U sites and four X slots (two per U) may be completed to their full tree of actual plus unused virtual leaf positions. The relative depth-three multiple-parent options are exactly zero, one, or two Y stars. In the two-star case their parent pairs intersect in exactly one X. Up to swapping U and their X children this gives precisely the prefixes [], [[3,5]], [[3,5],[3,6]], with root 0, U labels 1,2, X labels 3,4,5,6. Fill unused X slots by fresh individual Y leaves.
* At relative depth four the only multiple-parent W has jump three with nearest compulsory ancestor a U below a. Its two actual Y parents are unique-inward with distinct X predecessors under that same U. No other possibilities exist, from the power jump exclusion and the exact short three-jump interval theorem. Enumerate every such pair, accepting a new star only if every old simple path connecting its two parents avoids lengths 2,6,14. Degree at most three is enforced; select pair sets in nondecreasing index order, and complete remaining Y slots with private W leaves.

These completions cover the original physical interval prefix: any unused incidence at an earlier depth can be left out of the original graph and filled with a new private virtual branch for upper-bound purposes. It introduces no alternate inward path to any actual existing site. Multiple-parent actual vertices are retained with all their actual inward parents, because the dominated region is inward-closed. Horizontal/outside edges ignored during the local search are not needed for any contradiction. A cycle among selected actual stars and their real ancestors cannot use an unused virtual leaf branch. Equivalently the entire actual downward subgraph embeds into the relaxed completed grammar, so its star count cannot exceed the maximum for the grammar. No virtual degree condition is asserted about the original graph.

There are 98 complete labelled depth-four prefixes (merger pair choices may repeat up to isomorphism). For each, compute the **exact** dominator intersections in its upward DAG, and all prospective depth-five stars of size two or three with closest strict ancestor a. A candidate is permitted only if the intersection of its parents' dominator sets is exactly {a}, degree capacities hold, and no forbidden old literal path of length 2,6,14 connects any two parents. For example the bare full two-branch tree has 64 eligible two-parent and 128 triple-parent stars.

For each prefix select each of its four X labels in turn as the common X from §1. Mark as resources all nonflexible W assigned to this X, and all flexible W. Every admissible actual family lies in at least one resource choice (if no nonflexible stars, any choice suffices). Only candidates meeting the chosen resource bank are retained. The actual selected X of a nonflexible W is computed by taking the least of its available X ancestors, so its resource assignment is explicitly part of its label data.

For the 392 prefix-resource pairs we reduce to 49 **exact** equivalence classes: enumerate the root-branch swaps and X-child swaps, order Y parent sets, permute equal Y twin sets, and order W records by their Y parents **and chosen X/flexible label**. The selected resource X is part of the key. Each removed pair has a literal checked bijection of all its vertices to its representative, preserving every adjacency, selected resource label and assignment of each W. All 14,960 individual prospective stars across the 392 labelled cases map to actual candidates of the corresponding representative. Thus the reduction neither merges merely color-refinement-equivalent graphs nor changes which resource a W consumes after relabeling.

Complete each resource bank by taking its least available resource W, trying every permitted star containing it, and also the choice to leave its remaining slots unused. If that W is still available for further children, require increasing star index at it. This only orders an unordered incidence set: every feasible family can be ordered by the first available resource and then by its children. Each candidate uses fresh terminal vertex, decrements every real parent slot, and receives the exact old-simple-path test 2/6/14 before insertion. No candidate may be added an additional time, since that would create C4. The weighted objective is \(\sum(p_v-1)\).

Two necessary upper bounds permit exact pruning: total remaining resource incidences plus the remaining allowance of at most two triple stars (from Pass 793), and half total remaining W incidences plus half the same remaining triple allowance, rounded down. Both are upper bounds on remaining weight, because every star consumes at least one resource and a triple contributes exactly one weight unit beyond the two-parent efficiency. All searches complete with no time or proposal cap. Here are the exact maxima by number e of relative layer-three short mergers and number m of relative layer-four short mergers:

| e | m | labelled prefix-resource occurrences | exact maximum five-jump weight |
|---:|---:|---:|---:|
|0|0|4|8|
|0|1|32|6|
|0|2|96|5|
|0|3|128|4|
|0|4|64|2|
|1|0|4|6|
|1|1|16|6|
|1|2|24|2|
|1|3|16|0|
|1|4|4|0|
|2|0|4|4|

Thus the stronger local theorem is
\[
 \boxed{C_5(a)\le8,\qquad C_5(a)+2e\le8,\qquad C_5(a)+e+m\le8,}              \tag{2}
\]
where \(C_5(a)=\sum(p_v-1)\) over the actual five-jump sites with idom a. A nonroot a with insufficient outward branches has no h5 merger; padding its unused U slot by a private tree covers the earlier merger options too. The final caps use only C4/C8/C16 and the analytic triple cap, and do not require excluding longer dyadics in every accepted local template. A local witness with eight ordinary two-parent stars occurs when e=m=0, so eight is tight for this specific screened grammar, not a claim that the witness extends to a dyadic-free minimum.

This is an exact small local geometry certificate plus the analytic cap (1), not an enumeration of large graph orders.

## 3. Global amortization across actual layers

In a subcubic graph write \(C_j(r)\) for the total inward excess p_v−1 of sites of sphere r whose mandatory jump is j. For r≥6 their h5 ancestors have depth r−5≥1. Sum (2) over those actual ancestors, allowing also ancestors with no h5 sites. Their descendant intervals are disjoint at each level. The relative depth-three Y merger counts sum exactly to \(C_3(r-2)\), since all nonroot h3 mergers are two-parent.

The relative depth-four W merger counts sum exactly to \(C_3(r-1)\). Indeed any nonroot U supporting an h3 merger has at least two outward first arms, and in a subcubic graph already needs one inward edge. Thus it has exactly one inward parent a, at depth r−5, and is a unique-inward child of that actual ancestor. Its h3 interval is contained in a's dominated subtree. Conversely every relative depth-four merger in the prefix has precisely such a U as its closest strict ancestor. We have the actual **joint three-layer charge**:
\[
\begin{aligned}
 C_5(r)&\le8a_{r-5},\\
 C_5(r)+2 C_3(r-2)&\le8a_{r-5},\\
 C_5(r)+C_3(r-2)+C_3(r-1)&\le8a_{r-5}.
\end{aligned}                                                     \tag{3}
\]
Here a_i is the actual sphere size. This gives a direct formal version of the strategic intuition that previous reconnections consume future compression capacity. It holds even when horizontal contacts and triangles occur in the subcubic host. A limited bank of triple-parent sinks alone would not imply this estimate: two-parent mergers are included.

## 4. Transfer to arbitrary degrees

Let s_v=max(0,deg(v)−3) in G, and let Sigma_i be its total over actual sphere i. For an anchor a at depth r−5, consider its actual dominated region in the first five relative levels. A relative level-i site is bad if at least one shortest a-to-site path contains a high-degree site at any preceding level or at the site itself (including a). Call the corresponding count b_i, and use S_i for excess-degree mass in that relative level. Every bad nonroot site has at most 2+s_v outward incidences, and newly bad sites not reachable from old bad parents must themselves be high. For a the same outward charge holds because it is nonroot. Thus \(b_0\le s_a,\ b_{i+1}\le2b_i+S_i+S_{i+1}\) with \(S_0=s_a\), giving
\[
 b_4\le24s_a+12S_1+6S_2+3S_3+S_4 .
\]
Count all actual h5 sites at depth five relative to a with at least two inward parents. A site with a bad inward parent is paid by an actual outward incidence of at least one bad W, and there are at most \(2b_4+S_4\) such incidences. Its excess is at most 2+s_v.

For every remaining h5 site all predecessors of its parents throughout the interval have degree at most three. If it has more than three inward parents, keep only three, choosing two actual parent arms in a pair of internally disjoint a-to-v geodesics (mandatory Menger), plus any other distinct parent. This preserves closest strict ancestor a for that site, since those two retained geodesics already have no common open vertex. If it has two or three inward parents, keep all. Analyze the actual predecessor union of these selected stars, keeping only their selected inward edges; that union is inward-closed among the good vertices and all its lower vertices have maximum degree three. Its chosen star sites have degree at most three in the retained graph, and a has at most two outward children because it is nonroot of original G. Thus (2) applies, using the virtual private completion only as a relaxation. The discarded inward excess beyond three is at most s_v per site. Summing the retained good weight and the bad incidences gives
\[
 C_5(a)\le8+4b_4+2S_4+S_5.
\]
In summing over anchors at the same actual depth, their dominated relative layers are disjoint. No actual high hub or its surplus is copied between different anchors. Therefore, at all r≥6, for arbitrary degrees,
\[
 \boxed{C_5(r)\le8a_{r-5}+96\Sigma_{r-5}+48\Sigma_{r-4}
              +24\Sigma_{r-3}+12\Sigma_{r-2}+6\Sigma_{r-1}+\Sigma_r.}       \tag{4}
\]
This formula pays actual incidence surplus, not just the number of high labels. It reduces to the first bound of (3) in subcubic graphs. The analogous good-bad count for h3 uses b_2≤6s_a+3S_1+S_2 and the analytic cap of two short mergers for a subcubic nonroot anchor:
\[
 \boxed{C_3(r)\le2a_{r-3}+24\Sigma_{r-3}+12\Sigma_{r-2}
                                  +6\Sigma_{r-1}+\Sigma_r.}             \tag{5}
\]
In the good h3 case there are only two first branches, so the full matched interval admits at most two inward parents at each terminal; high terminals with extra noninward edges cause no problem. Bad sites are paid as before by actual bad W incidences. These are weighted inequalities, not mere site counts.

Together with the exact BFS branching identity of Pass 694, these give quantified upper charges on **all** short and five-jump collisions in a general-degree graph. For example for cubic bipartite graphs let L(r) be the weighted excess of mergers whose jump is at least six. Equation (3) and the h3 cap yield
\[
 a_{r+1}\ge 2a_r-2(a_{r-3}+a_{r-2})-8(a_{r-5}+a_{r-4})-L(r)-L(r+1)
\]
when the relevant layers are completed. The coupled form of (3) is stronger than applying the independent bounds. For arbitrary degrees insert (4)–(5) and the exact surplus, deficit, and actual horizontal-edge terms of Pass 694. We have not shown that all positive-density long mergers or horizontal contacts are impossible, nor that these inequalities alone force fixed-factor geometric growth. They are additional local compression obligations for the Pass 794 linear exception-density target.

[Replay](check_pass_795.js), [receipt](check_pass_795.txt) contain the 98 prefix grammar, 392 checked exact resource bijections and 49 retained searches (38,051 recursion calls, 199,732 actual star attempts, 182,881 literal cycle refusals), with no abort. These certify the local bound (2); analytic (1) and the transfer reasoning are separate. The restricted radius-six window of Pass 793 is unchanged, and no new unrestricted radius floor, absolute ceiling, solution or Lean proof is asserted. Native Dot compute only.

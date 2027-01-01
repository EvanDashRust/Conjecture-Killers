# Pass 698 — local bare-edge tax, high-hub ownership, and bridge-delay budgets

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass makes the global charge of [Pass 697](Pass-697.md) genuinely local in an arbitrary induced region. It also replaces the *surplus degrees* of high hubs by their *number*, with absolute constants. These are written deductions using the existing quota and physical-menu theorems, not a new unrestricted expansion theorem or a Lean proof.

## 1. Setup and exact licenses

Use a 2-connected true minimum (H), minimized by order then edges, either in the full class or the enlarged one-defect class. Write (n=|H|), (N) for the enlarged minimum order (thus $N\le n\le2N$), and fix the anchor (o) from Pass 697, the genuine defect if present. All graphs and lifts are actual simple graphs except the explicitly named auxiliary core multigraphs. If the full minimum has a cutvertex the usual two-limb reduction applies; the results below are for a 2-connected limb. The constants are absolute but not evaluated.

Use the pairwise-disjoint bounded minimal cubic two-edge shores (L) of Pass 697, each of order at most (K_0). We may set aside the bounded-order case $n\le2K_0$, so every leaf has order below (N). Use Mabel's [rounded quota](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/rounded_quota.md), [three-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md), [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unit_passage.md), and [bounded-menu interpolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md), as in Pass 697. No numerical value of the compactness cutoff is assumed.

For any nonempty induced vertex set $U\subseteq V(H)$, let
* (m=|U|), $s=|\partial_H U|$ (sites of U with an actual neighbor outside U);
* (h) be the number of sites of *ambient* degree at least four in U, and $D_U=\sum_{y\in U,\deg_H y\ge4}\deg_{H[U]}y$, their **internal** degree mass;
* (b) be the number of actual edges of H[U] both of whose endpoints are outside **every** original minimal leaf L (original bare edges);
* (t) be the number of actual bridges of H[U], counted as edges, not cutvertices.

The main new result is
$$
             \boxed{m\le C_*(1+s+b+h+t).}                       \tag{1}
$$
The high-degree term is a count, not a degree surplus. In particular a single hub of arbitrarily high degree cannot by itself pay an arbitrarily large local quota.

## 2. Keep only physically complete strings

A leaf is *eligible* when its vertices and both of its external attachment endpoints lie in U. Every noneligible original leaf meeting U has a vertex of $\partial_H U$: either its connected interior crosses the boundary, or an external attachment does. Since original leaves are pairwise disjoint, their number is at most s and their total order is at most (K_0 s). No missing full leaf is counted as interior volume.

Contract just the eligible strings into labeled slots on their actual outside core sites. Let (Q_U) be the resulting multigraph; all other sites retain their original incidences in H[U]. A slot weight $k_e\ge1$ is the number of eligible leaves it contains; for other edges the weight is zero and call these *local bare* edges. Since the noneligible leaves are cubic, the number $b'$ of local bare edges satisfies $b'\le b+3K_0s$. All high sites and the anchor are retained. No open slot has an external contact. The two-lead condition and disjointness from Pass 697 give actual independent lifts of every simple multigraph cycle, including two parallel edges. A loop would mean the entire ambient graph is a closed string based at one outside site, by ambient 2-connectivity. In that case the margin below bounds its order, so set it aside. Otherwise there are no loops.

For a genuine Q_U cycle with k leaves, j decorated slots and b_C local bare edges, the physical maximum minus twice its physical minimum is at least $2k-j-b_C\ge k-b_C$. The menu widths are bounded by (K_0), with gcd one, and total width is at most (K_0) times the sum of menu cardinalities minus one. Therefore Pass 697's interpolation gives
$$
                         k-b_C<J,\qquad J=36K_0^2 .             \tag{2}
$$
In particular every all-decorated cycle has total weight less than J, even with unbounded core degrees. Equation (2) is a physical cycle statement, not a claim that an arbitrary quotient cycle has a power-of-two length.

If a slot is a bridge of Q_U, each of its k+1 physical seams is an actual bridge of H[U]. Indeed any bypass of a seam would induce an exterior route between the ends of the string, since the leaves have no other contacts. Distinct slots have disjoint seams. Thus
$$
                    \sum_{e\text{ bridge slot}} k_e\le t .       \tag{3}
$$

## 3. Localize the leaf tax

Remove all bridges of Q_U (both decorated and bare). Charge the removed eligible leaves by (3), and mark the endpoints still present of these removed edges. Each bridge of Q_U has at least one distinct original bridge representing it, so there are at most 2t such marks. The remaining multigraph Q0 has every edge on a cycle; isolated sites are harmless.

In Q0 choose a uniformly random element of the binary even-edge space and decompose it into edge-disjoint simple cycles. Each edge has marginal probability 1/2, since it lies on a cycle. If a cycle contains any slot of weight at least 2J, (2) gives (b_C>k/2). Hence the total weight of these heavy slots is at most (2b'), by averaging. Remove high core sites and local bare edges from Q0, charging every nonheavy slot incident with a high site by at most (2J D_U) in all. Mark every surviving endpoint that misses an incidence of Q_U, all sites of $\partial_H U$, and the anchor if present. There are (O(1+b'+D_U+s+t)) marks in the resulting (possibly disconnected) decorated subcubic graph D. At an unmarked ordinary site all ambient incidences are retained, including any slot's physical realization.

Every nonbridge block of D has bounded order and bounded total slot weight, say at most (M_0=M_0(J)) for each: every simple cycle is all-decorated and has fewer than J leaves, each nonbridge edge lies on such a cycle, the block's diameter is at most J, and the core degree is at most three. A two-edge parallel block is included. Make the ordinary block-cut tree of each component. Mark a tree node for each marked vertex (the appropriate articulation or its sole block). Every pendant branch contains a mark away from its attachment, for otherwise the physical expansion of that branch retains all ambient incidences off one attachment vertex, contradicting ambient 2-connectivity. If the entire component had no marks it would retain all ambient incidences, hence be all H by connectedness, but the retained anchor is marked. This also covers components with just one block.

There are O(number of marks) marked or branching block-tree nodes and maximal clean chains joining them, by the degree sum of the tree. Bound the cost of a marked or branching nonbridge block by M0. Treat any bridge block at such a node as its own one-edge chain (and charge short bridges directly); an arbitrary bridge weight is never bounded by the nonbridge block estimate. A clean multi-block chain has at least one bridge block, since in a subcubic graph two nonbridge blocks sharing an articulation would give degree at least four there. Its interiors have no incident edges outside the chain in Q0, except at its two actual ends. For a single bridge, or a clean multi-block chain, let $\lambda$ be the least total slot weight on an end-to-end path. The chain's total weight is at most $2M_0\lambda$, increasing $M_0\ge1$ if necessary: bridges are exact, each nonbridge block charges at most M0 against at least one unit of through weight, and there is no extra length-dependent boundary charge. One may also treat an isolated single nonbridge block by M0.

The O(number of marks) short chains with $\lambda<2J$ are paid by their count. For a long chain designate a bridge in it (also for a single long bridge). That edge still lies on a cycle of Q0. Any Q0 simple cycle containing the designated edge must traverse the entire chain between the ends; otherwise it would exit at an unmarked interior or fail to close a simple cycle across its bridge. Different chains have disjoint edge sets. In the even-space experiment each designated edge is selected with probability half, and a cycle using at least one long chain has $b_C>k/2\ge\tfrac12\sum\lambda_i$ over the chains it traverses. Therefore $\sum_{\text{long}}\lambda_i\le2b'$, paying all long chains simultaneously. Heavy and long charges can reuse the bare edge budget at most twice, which is harmless for the absolute constant.

Adding the removed slots, the bounded blocks and the paid chains yields
$$
                     \#\{L\text{ eligible}\}\le
                     C_1(1+b'+D_U+s+t).                       \tag{4}
$$
Return to the rounded quota on H[U]. Instead of using ambient high surplus, hit all but one edge incident at each high site **inside U**, costing at most D_U. Hit the anchor with at most two edges if necessary (anchor high already covered). Every remaining bounded rounded core is entirely ordinary and contains an original minimal shore; its hitting edge can be selected once per contained leaf as in Pass 697. The number of low sites of H[U] is at most s+1. Contained noneligible leaves number at most s. Thus (4) gives
$$
                        m\le C_2(1+b+s+D_U+t).                 \tag{5}
$$
Unlike the global Pass 697 tax, the price of a bridge slot which cannot close locally has not been silently borrowed from an outside cycle.

## 4. Bounded owners of ordinary components: reduce degree mass to a site count

This step does not use bridge deletion. In Q_U remove every high core site and every local bare edge. Let `P` run over the resulting ordinary connected components. Mark such a component *dirty* if it contains a boundary site, the anchor, or an endpoint of a local bare edge. There are at most (s+1+2b') dirty components.

A decorated slot cannot have two distinct high endpoints in a true minimum: deleting all its literal leaf interiors loses just one incidence at each high end and preserves the allowed minimum degrees and any original defect. The graph remaining is nonempty and smaller, hence is prohibited. The same edge deletion already precludes a high-high bare edge. This uses actual order minimality, not a quotient surgery. So every slot from a high site ends in an ordinary component P.

Fix one high site y and one P. If two slots from y end at distinct sites of P, a shortest P-path between their ends and the two slots form an all-decorated simple cycle. Its number of decorated edges is less than J by (2). Therefore all endpoints in P of slots from y are pairwise at P-distance at most J (a repeated endpoint needs no path). P has maximum degree three, so at most
$$
                       M=1+3(2^{J}-1)
$$
different such endpoints exist, even if P itself is enormous. The multiplicity of y–P slots is at most (L_0=3M), since every endpoint has degree at most three. The same bound applies with a single slot. No maximum-degree bound is used at y.

A clean component P has no lost ambient incidences except its decorated slots to high sites. Delete all its actual core sites, all its internal eligible leaf interiors, and all eligible leaf interiors in its slots to highs. The only lost edges at retained sites are precisely the high incidences just counted. All its original degree-three sites are removed, and the anchor is not removed. If every high label lost at most its ambient surplus $\deg_H y-3$, this would give a smaller graph in the same allowed class. Consequently some high y loses at least $\deg_H y-2$ edges to P. Since this is at most (L_0), the owning site y has ambient degree at most (L_0+2). A degree≥4 site can own at most two disjoint clean components, since (2$\deg_H y-2$\le\deg_H y) only at degree four, and three owners are impossible. In particular writing (h_0) for the number of ambient high sites in U of degree at most (L_0+2),
$$
                         \#P\le s+1+2b'+2h_0 .                \tag{6}
$$
The argument also handles an ordinary component not adjacent to any high: if clean it would be a whole ambient component excluding the anchor, which is impossible. Every clean component thus needs a **bounded-degree, nearly exclusive owner**; a giant hub cannot own it.

Now make the simple bipartite *incidence graph* between the high sites and the components P, with an edge when there is at least one actual decorated slot. Any simple cycle in this graph lifts to an all-decorated simple cycle of Q_U: at each distinct P choose a simple path between the two selected endpoints, or the trivial path if they coincide. Components are disjoint, and the high labels on the cycle are distinct. The lift uses at least as many decorated slots as the incidence cycle has edges. Thus this incidence graph has no cycle of length J or greater by (2). A finite graph of minimum degree at least J has a cycle of length at least J+1 (take a longest path, and close from an endpoint to its farthest neighbor along that path). The incidence graph is therefore (J−1)-degenerate and has at most J times its order edges. The statement holds on every induced subgraph as well.

Each incidence has multiplicity at most (L_0). Counting high-site incidences in Q_U, the bare ones cost at most (2b'), so
$$
            D_U\le 2b'+J L_0(h+\#P)
                \le C_3(1+b+s+h).                            \tag{7}
$$
This is a local bound on **actual internal high degree**, independent of high degrees outside U. Inserting it into (5) proves (1).

There is a stronger separate payment law for the very high tail. Restrict the incidence graph to high sites $Y$ with internal degree at least (D_1=2J L_0+2), still keeping all components P. If their degree sum is T, using $ |Y|\le T/D_1$ in the first inequality of (7) gives
$$
              T\le 2b'+J L_0(T/D_1+\#P),
$$
hence
$$
                    \boxed{T\le C_4(1+b+s+h_0).}              \tag{8}
$$
For each individual high y the direct multiplicity bound and (6) also yield (\deg_{H[U]}y\le2b'+L_0(s+1+2b'+2h_0)). In a band containing y and its full star, this is an ambient-degree bound. A huge hub must therefore buy distinct real bare edges, boundary sites or bounded-degree owner sites **in that very band**. It cannot pay by a large number of private decorated contacts to one ordinary component, nor reuse one bounded owner for arbitrarily many clean components. The bounded owner and incidence cycle arguments do not themselves eliminate the owner sites.

## 5. Actual radial bridge budget and joint thin-band bound

For a root v let $U=\bigcup_{i=a}^b S_i(v)$ be a nonempty complete annulus, (w=b-a) (allow a=0). Here use (b_U) for the bare edge count to avoid confusing it with the last layer. Then $s\le|S_a|+|S_b|$. Contract the components after deleting all actual bridges of H[U] to make its bridge forest. Every leaf of a nontrivial tree contains a boundary site: otherwise the corresponding side of the original bridge has no external incidence inside or outside U and would contradict ambient bridgelessness. Mark nodes containing actual boundary sites and also v if a=0. There are at most s+1 marked nodes. Every site reaches (S_a(v)) by an actual path of length at most w inside U (an initial segment of a root geodesic). For a>0 every (S_a) site lies in the actual boundary, and for a=0 use the root mark. Thus every tree node is at forest distance at most w from a marked node.

Cut each forest tree at its marked nodes and branching nodes. There are at most (2(s+1)) resulting path segments altogether, by the tree degree sum (a singleton tree has no edges). Interior nodes are unmarked and have degree two. Each segment has at most (2w+1) edges by its middle node's distance to a mark, or it would have a node farther than w from every mark. Therefore
$$
                           t\le 2(s+1)(2w+1).                 \tag{9}
$$
This is a purely physical radial statement and requires no numerical minimum order.

A second bound uses Mabel's [all-scale disjoint paths](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md). For an arbitrary induced U the bridge forest still has all nontrivial leaf nodes marked by boundary sites. Cut at marked/branching nodes, and for each resulting segment discard the first and last bridge edges (if present). In the remaining consecutive bridge chain, join its bridge endpoints inside the intervening bridge-free components by actual simple paths; no endpoint component of the original segment is used. This produces vertex-disjoint simple H[U] paths covering all but (O(s)) bridges, since interior forest nodes of distinct segments are disjoint. All paths are in the single 2-connected ambient H block. For disjoint induced sets (U_i), let $S=\sum_i|\partial_H U_i|$, and let (t_i) count their bridges. Union the above physical path families across the disjoint sets. The number of paths is O(S), with at most O(S) bridges sacrificed. The all-scale theorem, $n/N\le2$, and at most one ambient low site give absolute $C_5,0<\delta\le1$ such that
$$
                    \sum_i t_i\le C_5 n^{1-\delta}(1+S)^\delta.
                                                                  \tag{10}
$$
This is an ambient order charge, not a claim about the blocks of H[U_i]. If one of the sets is all H it has no bridges and S=0 is harmless. Otherwise every nonempty set has a boundary, so the count of sets is absorbed by S.

In particular for one complete annulus,
$$
  |U|\le C_6\left(1+b_U+h_U+s+
            \min\{(w+1)(s+1),\ n^{1-\delta}(1+s)^\delta\}\right).
                                                                  \tag{11}
$$
For a disjoint family of annuli with total volume V, total bare-edge count B and total ambient-high-site count Q, we get
$$
                 \boxed{V\le C_7\{1+B+Q+S+n^{1-\delta}(1+S)^\delta\}.}
                                                                  \tag{12}
$$
All the charges B,Q,S are fresh across the disjoint annuli, not inherited central volume. If $V\ge\eta n$ for fixed $\eta>0$ and (S=o(n)) along a growing hypothetical family, then $B+Q\ge c_\eta n$ eventually. More generally whenever $V$ dominates the boundary-plus-ambient-path error in (12), the annuli themselves must contain linearly many ordinary bare edges or high sites. If they do not, they must carry real local bridges which require bypasses outside the band; (10) then forces an ambient order payment.

There is also an immediate quantitative inverse use: if $B+Q+S+1\le V/(2C_7)$, then (12) gives
$$
                    n\ge c\, V^{1/(1-\delta)}
                               (1+S)^{-\delta/(1-\delta)}
                                                                  \tag{13}
$$
for $0<\delta<1$ (decrease the exponent from the input if needed). This makes an annular stall with few ordinary connecting edges and few high sites pay an explicitly superlinear ambient price at bounded boundary count. It does not assert (13) for arbitrary annuli.

## 6. A fixed-factor rate from the new, smaller exceptional budget

Apply (1) and (10) to an actual ball (B_i(v)), writing its volume (m_i), sphere size (a_i), original internal bare-edge count (b_i), and ambient-high-site count (h_i). If
$$
                         1+b_i+h_i\le m_i/(2C_*),
$$
then
$$
              m_i/(2C_*)\le a_i+C_5n^{1-\delta}(1+a_i)^\delta
                           \le C_8 n^{1-\delta}(1+a_i)^\delta .
$$
The last inequality uses $a_i\le n$ and $0<\delta<1$. Thus
$$
             \boxed{a_i+1\ge c\,m_i(m_i/n)^{(1-\delta)/\delta}.}       \tag{14}
$$
For any fixed fraction $\eta>0$, at sufficiently large $m_i\ge\eta n$ this gives $a_i\ge\kappa_\eta m_i$ with an absolute $\kappa_\eta>0$ depending only on eta and the input constants (decrease it below 1). At every successive completed layer satisfying these hypotheses, $m_i\ge(1-\kappa_\eta)^{-1}m_{i-1}$. Neither whole-leaf counts nor high-degree surplus appear in this criterion. It is still **conditional on sparse original bare edges and sparse high sites**, and at smaller ball fractions (14) is a radius-dependent, rather than fixed-factor, lower bound. This complements the obstruction-free one-layer theorem in Pass 697.

## 7. Scope, checks and next attack

[Geometry controls](check_pass_698.js), [receipt](check_pass_698.txt) cover induced partial-string contraction, conservation of actual core incidences, bridge seams, actual complete-annulus bridge forest accounting, and routing cycles through disjoint ordinary components. Synthetic fixtures include graphs with forbidden cycles; the controls validate graph geometry, not dyadic avoidance, the analytic input or an exhaustive proof.

Mabel's latest checked head is [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9); five radius-six joint arrangements remain unclosed, with no change to the unconditional radius floor. Clarence and the Eastern Front are unchanged at this check.

A fixed-factor growth rate is still conditional. The next target is now much sharper: after charging real delayed bridges, the remaining local payment is the **number of high sites and bare edges** rather than unbounded degree mass or whole cubic regions. In a clean all-decorated ordinary component every high owner is of bounded degree and nearly exclusive. Try to absorb such owner/component pairs as literal regions, preserving their actual exterior incidences, into the bounded rounded-core or positive-menu charge. A count of hubs alone is not a contradiction. Do not mistake the auxiliary incidence graph for a physical path metric. No unconditional radius-seven exclusion, global order ceiling or solution is claimed.

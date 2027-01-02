# Pass 875 — Leviathan: universal ordinary separator for bounded excursion packing, and a price migration without arity escape

## Collaborator refresh

Mabel II [4c22f73](https://github.com/EvanDashRust/Conjecture-Killers/commit/4c22f73f65c1c46b7041893a6d451823f66eb16a) gives the actual turn/gcd theorem `leviathan_turn_gcd.md`: at a specified full ordinary incidence either a true tripod supplies a subtraction identity equal to two, or each other label has a consecutive proper price pair (strict one-spare test). Its private-section version supplies j independent unit changes at some pair across every prescribed cut when the minimum is sufficiently large, with the separate finite-private guard. This strengthens Pass 872's gcd bound. In particular its two-label case gives a genuine unit pair on the large arms of Pass 874, rather than requiring a pair of differently chosen arms to supply it. It does not locate that unit pair at a nominated power or make many alternative completions simultaneously compatible.

Mabel's `restart_unweighted.md` supplies an alternative for the two crossing steps of the fixed-power rank iteration without the proposed weighted multiplicative slope. Thus the Pass 870 subpower conclusion can instead be tested along that route, retaining the specifically named connected signed, local strict and prescribed-cut inputs. This removes that particular weighted-slope dependency, **not** the Pass 804 uniformity audit or all guarded inputs. The subpower bound remains relative to N. Archimedes [241f899](https://github.com/EvanDashRust/Conjecture-Killers/commit/241f8996fadc17e5253dbfc20388d70eece77d99) gives `HighRatioDescent.md`, a price-mass migration into components with high minimum-spanning-tree maximum threshold, with explicit local one-apex guards and separate fixed-power cycle-generator input. It does not turn a high ratio at a small minimum into an increasing normalized-debt descent.

This pass uses Pass 874 and a new separator; the finite part is completely independent of every signed, rank and BC input. The subsequent price-migration part uses specifically stated prior signed and finite incidence-extraction inputs.

## 1. All excursions, not just the nonexceptional endpoints

Take the connected physical open graph U with its entire used label list L, k≥2, as in Pass 874. There are no edges between labels in the test. Let q be its maximum packing of actual proper excursions with pairwise disjoint ordinary interiors, permitting repeated exterior labels. Use the sets H0⊂U and X⊂L of Pass 874, with |H0|≤q, |X|≤3q, so any excursion with at least one label outside X hits H0.

**Claim.** There exists an actual ordinary set S⊂U meeting **every** proper excursion with
$$\boxed{|S|\le q\{1+\lceil\log_2(3q)\rceil\}.}$$
For q=1,k≥4 the stronger |S|=1 theorem of Pass 874 still holds; if X has size at most one no extra cut is needed.

Assign distinct binary codes of length r=ceil(log₂|X|) to the exceptional labels (r=0 for size zero or one). For each position partition X by that bit. In the ordinary graph U take as sources the ordinary feet of the first class and as sinks the ordinary feet of the second, including a length-zero ordinary route if a foot is in both sets. A family of vertex-disjoint ordinary source-sink paths lifts to a family of proper excursions by restoring one real label incidence at each end; labels can repeat and the two color classes differ. Its cardinality is at most q. By vertex Menger there is therefore an ordinary separator of size at most q stopping all these ordinary source-sink paths, **allowing deletion of source and sink feet**. This is also seen by ordinary vertex splitting with capacity one, source/sink incidence capacities larger than |U|, and integral maximum flow/minimum cut. No label is ever available internally in the flow graph.

Union the r actual separators with H0. An excursion joining two different exceptional labels is separated by at least one bit; all others meet H0. This proves the claim.

The cardinality bound has no dependence on k, degree, order, proper price, or a ratio. No artificial vertex cut is asserted to pay degree loss: S can meet many incidences. The crucial next step is to retain *whole actual components* off S, carrying their true incidences to S as labels.

## 2. Exact ownership and expensive approaches to that same separator

Every component C of U−S sees at most one old label, since seeing two gives a proper excursion entirely avoiding S. It may see none. As U is connected and S is nonempty each nonempty component has at least one S contact. Thus every one seeing old label x has true label list
$$L_C=\{x\}\cup B_C,\qquad \varnothing\ne B_C\subset S.$$
Keep all incidences and no label-label edges. These children are genuine, strictly sub-N whenever the parent was strict, and full ordinary stars are retained (only the original possible ordinary defect). Unlike truncation that simply discards the separator, the contacts are not lost ordinary stars. The children have arity at most |S|+1.

Write D for the parent's least proper price and d_x for the least length of an x-to-S path whose interior lies in U−S, allowing a direct incidence to S. Choose an attaining h_x∈S for each x. Two different labels choosing the same h have separately physical approaches with disjoint ordinary interiors because every component off S sees at most one old label. Their concatenation is a proper old excursion. Hence their approach lengths sum to at least D. In particular
$$\boxed{\#\{x:2d_x<D\}\le |S|.}$$
For all other labels every one of their child components has minimum **transverse** price D_C from its unique old label x to any one of its actual S contacts at least d_x≥D/2. Do not conclude that all hub-to-hub minima inside a child are large.

For clarity, if H0 already contains all hubs and all q selected paths can be replaced by two distinct privately approached old labels outside X at their own respective hubs, avoiding collision of label pairs, then H0 itself is universal: those q proper excursions use only their old-label-specific off-packing components plus their hub sites. A further H0-avoiding excursion with exceptional ends cannot meet these private components (their only contacts to the packing are H0 and their only label is an unused one). It would augment the packing. This gives a sharper |S|≤q under that explicit simultaneous access guard. The binary construction does not require it.

## 3. The actual interval collision budget is a bound in the number of hubs

Assume now the physical strict high-band state with actual exterior banks: for **each** distinct pair of old labels x,y, there is a genuine integer interval in its exterior proper menu, with all its ordinary interior outside U and signed excess at least −F. Take F≥0 as a common debt bound (positive signed surplus may be discarded). No simultaneous traversal of the exterior banks at multiple different pairs is presumed.

Call a child interval good if it is a genuine proper interval at two different child labels and has excess at least e₀, where e₀>0 and 2e₀≥F. Only choose intervals one per child, and only in disjoint actual components of U−S. Then:

* At most |S| chosen intervals can be of type x-h (old label to hub). If two selected intervals end at the same hub and same old label, join their two actual independent paths to form a simple cycle. If at the same hub but distinct old labels, join those two paths using one actual bank passage between those labels. All interiors are mutually disjoint for this comparison. The summed consecutive interval has nonnegative signed excess, since 2e₀≥F in the latter case; its lower endpoint is at least four. It contains a forbidden power.
* At most binom(|S|,2) chosen intervals can be of type h-h (different hubs), since any repeated true pair of hubs would close the two independent paths with positive excess, again impossible.

Thus the exact interval-carrying child budget is
$$\boxed{\#\text{children with chosen good intervals}\le |S|(|S|+1)/2.}$$
This is a bound on actual distinct components, not on possible intervals in one component. The stronger |S| count holds for transverse intervals only. It uses no exterior between hub sites or between a hub and an old label. It uses no signed-price theorem either, only actual intervals supplied for individual children. The proof works even if an old label occurs in many children or there is arbitrarily high degree at one hub.

## 4. Remove the high-arity escape for the bounded-packing family

Fix R≥2 and an upper bound Q0 on q. Set t0=Q0(1+ceil(log₂(3Q0))). Use the named guarded [prescribed-cut theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#1-result), with coefficient γ>0:
$$E_{xy}\ge \gamma d_{xy}-\eta P_{cut}
           - C_{\alpha,\eta}(1+z+|L_C|^\alpha)$$
at some actual cross pair. This is conditional on its stated signed/local/finite comparison dependencies; no BC or weighted strict slope is imported.

In a child C with noncheap old label x (d_x≥D/2), suppose **every same-pair** proper max/min ratio of its actual labels, including pairs of hubs, is at most R. Take an MST on its real labels weighted by actual proper minima. Let b_C be its largest edge weight. Every edge incident to old x has weight≥D/2; thus b_C≥D/2. The graph of edges of weight <b_C is disconnected, and a cut separating its classes has transverse minimum ≥b_C. The exact proper maximum triangle (Pass 857) gives a bound for the maximum on the entire label set of R(|L_C|−1)b_C≤R t0 b_C: approach one actual longest pair path from a third label to first contact and take the two separate directions, then iterate along the tree. No paths belonging to distinct tree edges are presumed simultaneously traversable.

Choose η=γ/(4R t0), α=1/2. At sufficiently large D in terms of R,Q0 and the fixed signed inputs, the theorem supplies a genuine interval of excess at least γ b_C/2≥γ D/4. If the parent's exterior-debt bound is F≤γ D/2, this is good for §3. Thus at most t(t+1)/2 of **all** components bearing noncheap labels (t=|S|) can be moderate on every same-pair ratio. At most t labels were cheap, so:

> With packing q≤Q0 and F=o(D), as D→∞, **all but at most t+t(t+1)/2 distinct old labels** have only genuine smaller children of arity≤t+1 in which some actual same-pair ratio exceeds any separately fixed R.

Every high noncheap label has at least one such child since it cannot have a direct incidence to S when D>2. Different old labels' children are disjoint. The ratio witness can be on a hub pair rather than on x-h, and the degree at any label is uncontrolled. This completely removes high arity as a sole explanation at bounded excursion packing: it forces an actual collection of uniformly bounded-arity high-ratio descendants, not just inflated receiver order. It does not establish a comparable scale for the different ratio witnesses, or that each high ratio is at a large transverse minimum.

## 5. Direct expensive entrances, preserving the high transverse scale

Apply the finite incidence extraction of Archimedes [EntranceDetour §§1–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/780a8f715445b8be8958b5f22e436a8c36dfe0ac/Research/Erdos64/work/archimedes/EntranceDetour.md) to any such C with the unique old label x as one color and its actual S contacts as the other. For actual incidence e let p(e,f) be the maximum proper price with those two specific end incidences, and define
$$M_C=\max_e\min_{f:\,\text{opposite color}}p(e,f).$$
If M_C≤R D_C, each incidence has an opposite-color partner with max≤R D_C. The finite extraction retains a chosen partnership, loses stars at at most two ordinary sites and bounds all proper maxima by 13R D_C+2 in one actual retained connected region with a subset of the real labels. The transverse minimum is still at least D_C. Its order is strictly below N even including labels. Taking η=γ/(56R), α=1/2 in the same guarded formula gives excess≥γ D_C/2≥γ D/4 at a transverse pair for sufficiently large D. We use only the geometric extraction, **not** Archimedes' conclusion requiring a short exterior between x and every hub. The real exterior intervals between old labels from §3 provide the simultaneous collision instead.

At most t such children can yield these transverse intervals. All but at most 2t old labels (including the ≤t cheap ones) therefore have, in **each** of their child components, one actual incidence e with every opposite-color exit f satisfying p(e,f)>R D_C. This is a high transverse-scale universal entrance, independently of any much cheaper hub-to-hub prices. It is a maximum relative to D_C, not a proven ratio relative to the separately attained minimum of each endpoint pair.

Here section 5 can also be applied when t grows, provided the explicit signed-cut error C(4+(t+1)^α) is small compared with D for the fixed R,α chosen first. Section 4 as stated fixes Q0 and thus η before the graph order; no limit of η depending on N is taken.

## Remaining task

This pass gives a clean concentration dichotomy. If the physical packing is bounded, ordinary contacts admit a bounded universal separator with true one-old-label children; a bounded number can have moderate same-pair ratios or a cheap partner at every incidence. If the packing grows, one must exploit compatible disjoint interiors rather than assuming the excursions can all be concatenated on a single path. On the bounded-packing side the next target is to use the high transverse scale and shared hubs to prove a real saving or descent in these bounded-arity children. The budget does not show that their high ratios are mutually contradictory. **BC-WEAK, BC-STRONG, the single dominant receiver and the unrestricted problem remain open.** No absolute series-class ceiling is claimed.

[Finite controls](check_pass875.js), [receipt](check_pass875.txt) check actual maximum packings, binary exceptional-label cuts by exhaustive ordinary vertex masks, the universal separator and one-label property, and signed interval collision arithmetic. Guarded sign and incidence-extraction inputs are not asserted verified by these controls.

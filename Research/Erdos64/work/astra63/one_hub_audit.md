# Audit of the positive common-hub estimate

I checked the positive argument in `one_hub_fans.md` under the following intended hypotheses. F is finite and simple, P is a globally longest simple path in F, m its edge length, and z is outside F, joined to the marks in F. The augmented graph is dyadic-free. The supports, tip disjointness, choices p+T, long price b, and access bound q≤C b^(2−δ) are as in that note. The endpoints of P **need not be marks**. Under these assumptions the bound O(m/log R) for b≥R→∞ holds. Constants depend only on the fixed finite menu list, C and δ.

Two facts about P suffice.

1. No path between the fixed ends of P in F exceeds m.
2. No even simple path between distinct marks in F exceeds m.

The first gives the span and ordered-replacement inequalities. The second is used for the lower bound on m in (2). Every cycle through z used for (2) is even and deleting z removes exactly two edges, leaving a simple path between distinct marks. The global choice supplies both facts. No surgery that lengthens P in F is allowed to use z. In particular the stronger hypotheses do not require using a new path through z as a replacement for P in F.

## Inserting the physical two-pole supports

Suppose a selected piece W has poles u,v, crossing menu a+T and maximum crossing B, and the disjoint links from x,y on P to u,v have lengths l_x,l_y. Use

    p = l_x + a + l_y,            b = l_x + B + l_y.

If a path from u through a mark to z costs at most B+1 inside the piece including the last edge, the x-to-z access costs q≤l_x+B+1≤b+1. The v case is symmetric. If the mark already lies on a simple u,v crossing, a prefix of that crossing suffices. This is automatic for an internal mark if adding uv makes the piece 2-connected, by a two-fan to the two poles. The fan does not use an added uv edge since the disjoint arms have distinct first pole hits. A branch containing a mark but not meeting any crossing does not give this conclusion just from connectedness.

The links must be private and meet their piece only at their stated ends. No access has to avoid another option **in its own support**. In a cycle using z the two accesses are at two distinct supports omitted from all rung choices. In the other argument steps one option per used support suffices. The physical hypothesis thus allows the access and a crossing to share arbitrarily much of W.

## Arithmetic and ordering checks

Here L=log₂D where D≤b<2D and the finite menu T has been fixed by classification.

* The r-fold sum of T contains every even integer from a fixed K to r max T−K. After dividing by the gcd, choose one nonnegative representative sum for every residue modulo the new maximum h, with respective term counts l_j and totals a_j. For a target t in that residue, use l_j+(t−a_j)/h terms and pad with zeros. The lower and upper required endpoint losses are bounded by the maxima of a_j and h l_j−a_j. A fixed even starting offset works throughout. For max T≥2 the projection theorem's center with p+1 per ear therefore covers all even targets of error at most the number of ears minus a constant. For max T=1 its doubled-unit case applies. No simultaneous use of two different crossings of one support is involved.
* Orienting P and fixing the three bits costs at most 16 in the count. The bin projection uses the short menus, with p≤b<2D. The order tests may instead use b. Equal orders on a bin pair give a lengthening by omitting only two gaps each shorter than D/128. Opposite orders on each of two strictly alternating pairs give the four-ear lengthening. Thus the dense-pair graph is outerplanar, even after restricting to any subset. After dropping the light pairs and ladders with fewer than D/L³ members there are Ω(m/L²) members, so Ω(m/(DL²)) ladders. The maximum bin degree is at most L³ since tips do not repeat. Greedy matching gives Ω(m/(DL⁵)) ladders, more than the claimed N₀ for large D. Matching ensures the actual bins, not just the tips, are disjoint.
* For a ladder with k rungs the cycle using the two exterior accesses and the largest even number of intermediate b-rungs has at least k−3 long rungs. In F its path after deleting z has length at least (k−3)D, since each access includes an edge at z. Hence m≥D²/L⁴. For mixed short and long selections the cycle parity is unchanged when each type has even cardinality, since the two baseline bits are separately constant. The accessed x₁,x_k are endpoints of the baseline segment only, and the y-turns between successive selected pairs are disjoint in reverse order.
* In the dispersion proof let a=h^(1/3). The span window has size a^(3/2)D, so the selected cluster contains at least c a^(5/2)D indicated rungs, with f=floor(c a^(5/2)D/5) tending to infinity. The indicated first and last groups of f are separated by at least 3f indices. The decrease of span is at least twice the index difference and the savings tolerance a³D is o(f). Thus each earlier short price exceeds its partner by at least f. All cluster turnover changes are O(a^(3/2)D). This remains true for the **total** difference between any two rail-cost choices at fixed cluster count. Indeed outside turns are unchanged except for those entering or leaving the cluster and all internal turns fit disjointly in its two width windows. This prevents accumulation of an error of order f times the rail widths.
* With r=a^(5/4)D+O(1) of the other short rungs the price step O(a^(3/2)D) is o(r). These rungs fit outside the cluster since a≤L^(−4), whereas k≥D/L³. The full spread is Ω(a⁵D²)≥Ω(D^(67/36)), which dominates the O(D) additional rung-pair steps. The changes need not be monotone because the consecutive even grids overlap and the final all-dearer baseline exceeds the first by the claimed amount. The initial cost is o(D²/L³), including 2Q. The final cost is Ω(D²/L³). The argument excludes the stated dispersion event. At h=L^(−12), the threshold D/L⁴ is below k. At h=D^(−1/12), the threshold D^(35/36) is below Ω(D^(79/80)/L³). Thus both savings-range consequences hold.
* For a chain of H=ceil(L⁵) matched unary ladders the intermediate x-bins lie in the representative x-span and all intermediate y-bins lie outside it. Disjointness of those bins makes the paired-rung substitutions simultaneous. At least Ω(D L²) pairs are available. Among them 10D short pairs give 20D individual menu choices, covering an even width at least 20D−O(1). Their combined baseline, including the two accesses, is O(D²) under the hypothesized short x-span. Each later long pair adds between D and 5D, evenly. The last cost is Ω(D²L²). This proves the required x-span lower bound.
* The x-spans of the complete groups of H unary nodes are disjoint. Any descendant leaving that group to the inside passes through the child of the last node, whose entire hull lies to the right of the last representative. Incomparable groups are disjoint by laminarity. Complete groups thus cost at most HmL/D²=o(N₀) nodes. The number of branch nodes is at most the number of leaves and the number of maximal unary runs is O(number of leaves), by contracting all unary runs. Counting the leftover nodes gives Ω(N₀/H) leaves.
* The midpoint c_g is an integer since the savings of a block all have the same parity. It need not itself have that parity. The candidate bit correctly uses τ_g, not c_g. For a block of hull length l, each saving is at most l. Hence l−c_g is at least half the range. This gives the spacing after compression and the alternating-block placement gives the required number of adjustable blocks between endpoints.
* In (3) discard the trailing candidates separately for each scale and use the original pre-discard lists for counting. In the original cell of the earlier endpoint at least floor(U/(DL¹⁶)) candidates follow it, and all precede the other endpoint because their gap is at most U/4. The intervening adjustable blocks remain available even if candidate marks are discarded. The half-occupancy argument tests only dyadic U: the initial width and the branching number are powers of two, and all tested widths exceed D. After ceil(40 log₂L) rounds the final width is m 2^(−O((log L)²))≫D using (2). This also means no additive one-per-cell term affects the spacing count. The surviving population is O(m/(DL²⁸)), contradictory.
* For the resulting r adjustable blocks, r≥D^(1−o(1)). Switch first the small changes in ceil(r/L¹⁴) blocks, each change at most D^(79/80)=o(r) and at least D^(11/12). The connected even grid then has width much larger than D, and changing all other blocks by at most 3D each keeps it connected. Every toggle moves between equal-parity baselines. In particular the grid contains all even targets in the shortened extreme interval apart from a constant endpoint loss coming from the translated-menu summation.

**One wording correction.** Keep the genuine power saving in Q=O(D^(2−δ)). The intermediate observation Q=o(D²/L^a) for every fixed a is sufficient in the first two constructions, but alone does not justify the last displayed error bound. In fact (2) and (3) give

    rD/L¹² ≥ U/(2L²⁸) ≥ D²/(2L³² · 2^((log₂ L)³)).

Thus Q divided by this width is O(D^(−δ) L³² · 2^((log₂ L)³))=o(1). The errors 3D ceil(r/L¹⁴) and U/L⁴⁰ have ratios O(L^(−2)+L¹²/r) and O(L^(−12)), respectively. This covers the chosen dyadic, including the bounded endpoint loss. The estimate q≤b+1 in the application is more than sufficient. Summing m/L² over L≥floor(log₂R) costs O(m/log R).

## Optional stronger decay

The positive argument gives a stronger bound without changing any of its displayed powers of L. Instead of setting L=log₂D set

    L = 2^((log₂ D)^(1/4)).

The light contribution remains o(m/L²). Every fixed power of L is D^o(1), and 2^((log₂ L)³) is also D^o(1), so all comparisons with fixed powers of D, including the last error calculation using δ>0, still hold. The half-occupancy argument takes O(log L) rounds at a cost O(log L) binary levels each. Thus the same proof gives the per-scale bound m/L². Summing over j=log₂D≥floor(log₂R) and using convergence of Σ_j 2^(−j^(1/4)) yields

    O(m · 2^(−(log₂ R)^(1/4))).

This improvement is optional for a qualitative application.

## A limitation when only the endpoints in F are fixed

The global bound on even paths between marks is substantive. The following example has F 2-connected, all three individual passages adjustable and q≤b+1. It has a longest path between fixed ends **in F**, but the proposed sublinear count would be false for that weaker version.

Take a power d of two, d≥64, and put k=d/64 and c=3d/4. Use a unit path P with sites in order

    x₁, …, x_k,   [central path of length 3c],   y_k, …, y₁,

where the central path joins x_k to y_k. All horizontal rail gaps are one. For each i use a new marked site v_i with a length-c arm to x_i and another to y_i. Give each arm a private hexagon switch replacing an internal two-edge segment by a choice of the original segment or an alternative four-edge path. All other arm sites are private. Mark x₁,y₁ as well. Call the graph F and add z adjacent to the marks.

The arms of rung 1 together with P give a cycle. The remaining rungs and unused hexagon branches can be added as ears, so F is 2-connected. Every simple x₁,y₁ path in F uses a single transversal in the nested ladder. Indeed the outermost rung used forces both prefixes and then completes that path. With no such rung the central path is used. Since 2c+4≤3c, P is longest between its fixed ends and m=3c+2(k−1). There are k=Ω(m) supports with p=2c, T={0,2}, b=2c+4 and q=c+1. All are disjoint except for z, and each mark v_i lies on a crossing of its own support.

Besides the individual hexagons, every simple cycle in F+z has length tc+e with an integer t≥1 and 0≤e≤6k<d/4. Indeed each used arm is taken whole with one of its two choices, the central path contributes 3c when used, and the only extra costs are at most 4k from switches, 2(k−1) rail edges and two hub edges. Without a full arm or the central path the two short rails and the incident z edges have no cycle. A length of this form is above d/2. Every power of two at least d has residue d/4 or d/2 modulo c=3d/4, so no dyadic occurs. The long zigzags between marks show why global longestness fails.

If instead P is longest between fixed ends **in F+z**, avoids z and is maximal even just in its own parity, an easier obstruction is available. Four nested rungs between two bins with the same long-ear bit and the same access bit at the x tips suffice when the bins are short compared to their b prices. Use x₁–z–x₄ via the two endpoint accesses in place of the x-gap. Replace the gap y₃ to y₂ by rungs 3 and 2 and the x-turn from x₃ to x₂. Keep P between x₄ and y₃, as well as its prefix and suffix. These replacements are compatible because the inner x-turn uses only sites freed by the first replacement. Only two within-bin gaps are lost and the two long rungs alone pay for both. The parity is preserved. This last argument would not apply to a maximum taken in F alone.

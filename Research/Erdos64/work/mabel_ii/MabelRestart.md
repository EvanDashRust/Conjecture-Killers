# Mabel II · restart and audit map

The subsequent [expansion campaign](expansion/Frontier.md) has its own [restart](expansion/Restart.md) on research/erdos64-mabel-ii-expansion.

1 January 2027 UTC. The starting commit on research/erdos64-astra63 is
`d3dcc00a5a171aef47e0bda605aef1b78b2ed5e3`. The independent work lives on research/erdos64-mabel-ii-three-edge entirely within this folder. See [the full index](README.md) for the secondary branches, computations and prior results. This is a research record, without a claim of priority.

**Erdős #64 remains open.** The strongest direct conclusion here is that the exact integer half test of [relative interval slots §7](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices) can be relaxed at a maximizing ordinary opening. No conclusion here guarantees the remaining price premises for every ordinary body or excludes an actual finite first failure.

## 1. What to use at a maximizing opening

Take a genuine [ordinary derivation](../astra63/general_pole_geometry.md) of order strictly below the least one-defect order N. M is the largest number of slots on one marker-free logical simple cycle in this derivation. At an opening with a cycle of at least \(cM\) steps fix \(c,J,\delta,\gamma>0\). The fixed alternatives are cheap price \(p\le J\), actual price one, a real interval of signed excess at least \(\delta p\), or the exact guarded donor comparison. Here p is the true maximum of a slot, with all units counted, and A its actual through lengths.

For sufficiently small fixed \(\epsilon>0\) and sufficiently large **fixed** T, any of these tests on the remaining edges suffices for a bound on M.

* **[Nominal moving windows](low_windows.md)** require \([l,u]\subseteq[1,p]\), \(u\ge T,\ u-2l\ge\gamma u\), and
  \[
         |A\cap I|\ge |I|/2-\epsilon u
  \]
  on every integer subinterval of the nominal interval. Its endpoints need not be occupied, \(u/p\) can tend to zero and the interval need not have both parities. A [single test width per class](low_windows.md#7-the-original-ceiling-comparison) also works with the specified short-scale rule.
* **[One count](one_count.md)** requires \(p\ge T\) and a single \(b\in[\lambda p,p]\), for fixed \(\lambda>0\), with \(|A\cap[1,b]|\ge b/2-\epsilon p\). In particular just count the whole menu at \(b=p\). [Width credit](credit.md) allows subtracting any fixed multiple of its actual consecutive width.
* **[Two counts far below the top](two_counts.md)** use one large b and \(\lfloor b/\sqrt2\rfloor\), with a cheap minimum relative to b. The [dyadic restriction](dyadic_support.md) permits one count for certain positions of b.

Use the precise exception and threshold quantifiers in each statement. In particular failures may be ignored at a sufficiently small fraction of M sites, or under the [linkage criterion](credit.md#1-a-sufficient-test-with-sparse-access). The opening need not have any terminal qualification. A pointwise asymptotic as individual prices diverge may neglect a fixed band that is required here.

## 2. Three independent adjustments

At two designated edges [the outside forest](pair_outer.md) obtains full fractional coverage and a sharp two-thirds integral payment, decreasing the toll coefficient in the original nonisolated recurrence by a factor of four. If no triple works, [the two-tree representation](pair_tree.md) gives a single connected cut through every designation and a coherent family of genuine exterior adjustments for every pair. It pairs every even subset on edge-disjoint cycles.

In the physical problem [repeated sections](repeated_sections.md) supply *any fixed number* of vertex-disjoint copies of the same two-terminal graph, above any fixed price threshold, on one genuine cycle. [Packing the cycles](section_packing.md) gives \(n\le C_{J,r}(1+z+t+n/N)\), with z marked sites including low vertices and cutvertices, and t maximal disjoint bounded supports. Every choice in each copy can be made on that same cycle with the exterior fixed. These occurrences may have just one common ancestor slot at the specified logical opening. [Cheap exposure](section_access.md) bounds the extra price on a terminal traversal by \(o(p)\), with the stronger alternative \(O_{J,r}(\log(2+v)+p2^{-c\sqrt{\log(2+p)}})\). It need not be smaller than the total available correction.

[Many partners](many_partners.md) gives a local version in a qualified opening with a cycle of length at least a fixed fraction of M. Color all edges outside the fixed slot tests green. For every real edge, even an undesignated one, the i-th cheapest real cycle through a different green partner costs \(O(M 2^{-c\sqrt{\log_2(M/i)}})\) at minima for \(1\le i\le M/2\) with at least i partners. This is an order statistic over **distinct slots**, allowing repetitions of outside edges. It uses the price of untested exceptions in [the signed comparison](many_partners.md#2-avoid-a-loss-for-each-exceptional-slot).

For the graph part start with [prescription](path_packing.md) and [the exact obstruction count](quartets.md). Among four matching edges at least three triples work. Two failed triples would be two 3-cuts sharing two edges, with a forbidden 2-cut as their symmetric difference. Then read [the integral packing](transversal.md). In a simple 3-connected host,
\[
           \nu_{\rm match}(F)\le C(1+\nu_{\rm packed}(F))
\]
where the second count is **edges covered**, using edge-disjoint simple cycles each using at least three designations. This works with arbitrary designated degrees. It gives a positive fraction for a matching of size at least four. For actual rigid hosts [four-edge packing](four.md) works under its component bound. The [higher thresholds](connectivity.md) and [two-label alternative](chambers.md) classify additional failures.

With a cubic perfect matching of at least four, [the square construction](square_packing.md) gives load at least one on **every** designation, using unit outside capacities. For two fixed disjoint anchors, [four circuits suffice](anchored_four.md) to cover every edge of any one cycle avoiding them. Nine matching positions on that cycle force three with the anchors, sharply. If the marker or higher prices have already been deleted use [the exact real-graph factorization](real_anchors.md). A single missing marker can turn that nine into an unbounded requirement.

For the arithmetic use [the exact vertex cut](deficit.md). Normalize the third menu to minimum zero and put \(k=|C|-1\). With the stated reach and residue condition a miss forces
\[
         t+1-|A\cap[0,t]|-|B\cap[0,t]|\ \ge\ k.
\]
Equality can miss. [Several smaller adjustments](outside.md) add as real choices on the same path. The [sharp sparse](sparse_reach.md) and [dense](dense_reach.md) estimates improve the reach. For full moving windows, [three densities](thirds.md) summing above one with the stated mesh assumptions suffice.

The [packing LP](layers.md#3-the-actual-lp) charges precisely \(q_e=(-E_e)_+\) on outside edges, including higher-price edges. For band s and \(r_C\) designated positions on a column, the cycle or terminal inequality is
\[
            c s r_C\le\sum_{\mathrm{outside}}q_e+B{\bf1}_{e_0\in C}.
\]
At a genuine terminal bound B this is a feasible fractional dual after division by \(cs\). A low dual cost gives a small cover. [The tree grouping](layers.md#5-where-exact-arithmetic-may-still-be-needed) reduces an unpaid class to many mutually incompatible spokes at a single hub in one connected piece of small toll. A simple cycle cannot use three of them. The [capped ladder](obstructions.md#1-a-matching-of-rungs-can-have-zero-lp-value-in-an-opened-atom) also has zero real triple packing after removing the marker. Never apply completed connectivity in a graph with larger prices already deleted.

## 3. Why the direct ceiling can go further than the LP

The key extra input is simultaneous access to **many** prices across all scales. [Nested linkage](nested_linkage.md) supplies one collection of private paths, each staying within the correct price restriction. [Balanced selection](balanced_support.md) assigns a single last segment where stations share a destination. [One parity](one_parity.md) uses genuinely even traversals. [Two parities](two_parities.md) use reflected windows, a private correction and the [rail system](rail_system.md). Repeated endpoints are turns, with no double use of a common stem. This either excludes a linear family of short paths or produces enough long paths to enlarge the support while controlling rank and minimum length. Maximality rules out the enlargement. For true prices the [one-count proof §§4–6](one_count.md#4-a-summable-local-estimate-above-w) gives a direct summation.

The [one-band proof](common_window.md) and [full-range proof](all_prices.md) are shorter introductions. [The occupied-rim alternative](tight_excursions.md) forces uniform shortages at every sufficiently large prefix in the stated tightness regime. On [trees of private rails](free_depth.md), the count test propagates through arbitrary finite depth with no control of relative sizes, provided genuine terminal supplies exist at the leaves. A [separate recurrence](fold_recurrence.md) uses no half test but has its own multiplicity and small-band conditions.

[A physical example with a cubic 3-connected logical completion](two_rail_model.md#5-a-cubic-3-connected-completion-at-the-logical-level) has a large marked matching of zero real triple-packing value after deleting the marker. The [price lists](three_rich_menus.md) have all four reverse spacer comparisons, many consecutive runs in every fixed fractional window and full central triple sums. Bivalent slot interiors remain essential to this construction.

## 4. Separate order consequences

* [Three exits](third_depth.md) give \(\operatorname{td}(G-C)\le\lfloor |C|/3\rfloor-1\) for a longest cycle in a 3-connected graph, sharp even with three exterior labels. [Splitting around the missing marker](slot_counts.md) and the [weighted form](marked_depth.md) give explicit physical bounds in [expanded order](expanded_order.md).
* [Two side branches](side_detour.md) give \(\log(2+n)=O(\sqrt{M\log(2M)})\) for **one logical opening**. A rooted route into one side can be preceded by a detour through another. The proof needs both of that partner's contacts in the connected part reached this stage.
* [Counting expensive forks](upper_forks.md) gives \(\log N=O(M\ell_2(M)\ell_3(M))\) in the **bivalent ring** branch. This uses the number of real decisions in the expansion tree, the [repeated reflection bound](repeated_reflections.md), and \(K=O(M)\) for the circuit sum of true minima. Its companion estimate is \(R=O(K\ell(K)\sqrt{\ell_2(K)}\,\ell_3(K))\) for the circuit sum of true maxima.
* [The transfer](transfer.md) gives the separate cubic branch and \(N\le m\le2N-1\) for the least unrestricted order m if a witness exists. A numerical input on M or R is still needed for the corresponding finite search. No finite first obstruction has been excluded by an asymptotic denial.

## 5. Arbitrary degrees and a short stable return

* [Two links](two_links.md) at a shared exterior vertex give at least three usable choices among the four start pairs. Three pairwise failures with distinct prescribed starts constitute a 3-edge cut. A wheel gives the sharp quadratic count. The [short integer lattice](short_lattice.md) computes the common divisor of all physical circuit sums using only circuits under its sharp cutoff.
* For positive circuit construction, [the fixed donor proof](donor_access.md) keeps independent arcs from one original packing through all pruning steps, including a switch of size four when needed. [Short routing](short_routing.md) uses a [linear subset-sum bound](linear_switches.md) and an advancing endpoint to handle prescribed two-link returns.
* [Paired extensions](long_padding.md#4-transferring-both-contacts-at-once) reach \(cn/t\) at vertex expansion \(1/t\). [Weighted routing](weighted_short.md) finds bare links. [Counting many different power prices together](receiver_return.md) forces \(\Omega(n^2/t^2)\) physical order, with at least \(c H n/t\) private large slots when prices are polynomial. These are lower demands on a sufficiently expanding opening with few low sites. Neither premise is a conclusion about arbitrary induced subgraphs. [One link matching and a three-exit choice](fifth_power.md) improve the growth hypothesis to \(t^5\ln^4(2n)=o(n)\) for the price and volume requirements.
* [Independent leaf choices](leaf_choices.md) localize the consequence of missing a fixed residue. With the earlier prescribed-path result, [stable escape](stable_escape.md) gives a superconstant deficit-to-expansion ratio. [Wide escape](wide_escape.md) reaches expansion \(n^{-1/7}\ln^2(2n)\). A [minimal-core estimate](core_transfer.md#4-sharper-dependence-by-the-short-return-construction) covers both true degree deficit and full star losses. [The physical partition](seventh_separator.md) applies to either hypothetical minimum, allowing arbitrary high degrees.


**The sharper version.** [Distance payments](short_rank.md) give a full-rank \(O(t\ln(2n))\) cost for a fixed number of disjoint entrances in an expander at rate \(1/t\). [The cubic condition](third_power.md) and [one fresh label at each step](fresh_labels.md) yield the [arbitrary-degree alternative](third_escape.md), reaching \(t=n^{1/3}/\ln^2(2n)\) under the stated order comparison. This gives [separators and local sets](third_separator.md) of respective orders \(O(n^{2/3}\ln^{4/3}(2n))\) and \(O_{\epsilon}(\lambda^{3+\epsilon})\) for the indicated minimal logarithmic profiles. Independently of order, [the even interval](even_range.md) has a degree condition and [two exceptional moduli](congruent_size.md) at larger bivalent counts.

[Star splitting](split_mesh.md) and [paired cheap approaches](priced_access.md) give a quantitative entrance cost to a slot above any fixed cutoff, with the upper price p of the starting body. The conclusion concerns access. A high route might have only edges already on cheaper routes. [The low-price grid](power_grid.md) and [the two-label closure](shared_residues.md) exclude every **fixed** stable modulus whose two-part is below 64 in the slowly decreasing expansion class. The first modulus not covered is 192. A diverging modulus is a separate case.

[Consecutive prices at logarithmic order cost](order_activation.md) force physical order at least \(2^{c_H n/t}\) inside many different expensive restorations at a fixed modulus H. [Midpoint growth](midpoint_growth.md) and [the sparse recurrence](sparse_midpoints.md) force many direct alternatives on almost every ray of a surviving hierarchy. These estimates have different hypotheses on the presence of direct alternatives.

[The sharp one-third count](third_bivalents.md) uses just the local square and octagon exclusions. This strengthens [the even interval](even_range.md#3-a-third-instead-of-an-eleventh-with-two-local-exclusions) when both are absent. [Logical subdivisions and separators](logical_partition.md) retain a payment for repeated high-degree labels or the chosen price cutoff.

## 6. A separate finite cubic test

In the cubic branch with s vertices off triangles and t triangles, the [coefficient bound](triangle_gap.md) gives \(s/(s+t)\ge1/8+2^{-262154}\). A different [finite calculation](finite_triangles.md) strengthens the additive test to \(t\le7s-20\). These use true contractions with independent turns on single circuits. Neither requires the graph to be an order minimum.

For a spanning triangle and pentagon factor, [the triangle budget](mixed_ports.md) and [the single-contact result](single_contact.md) restrict how many triangles occur and how many must send exactly one seam to the pentagons. [The long-pair theorem](long_pentagons.md) permits arbitrary socket order, odd lists and a controlled number of holes. For a paired system, [smoothing](pentagon_smoothing.md) gives one physical cycle even at two visits to a pentagon. [A strict coefficient improvement](shared_pentagons.md) and [separators](socket_separators.md) give bounded exceptional circuits under the stated hypotheses. These results do not ensure such a factor exists.

## 7. What is still open

The difficult prices are distributed at intermediate scales with too little interval excess and too few actual lengths in the required prefixes. [The inverse tests](credit.md#2-consequence-without-any-menu-hypothesis) force linear disjoint access to their endpoints unless a fixed band is already responsible. The [fixed-band reduction](bounded_band.md) changes the opening and does not give a test on the original maximizing opening alone. The [numerical star](obstructions.md#6-constant-loss-on-a-positive-density-row-at-its-own-price) cautions against deducing the necessary estimates just from linear cardinality and fixed runs. It is not a genuine graph example.

Run `python -B replay.py --lean --jobs 3` here for [the recorded replays](replay.txt). [Verification details](README.md#replay-and-audit) include the exact LP witnesses, separate negative controls, the statements checked in Lean and the limits of the finite tests. Many results above depend on written asymptotic arguments and the earlier comparison work. Only the indicated lemmas have been formalized.

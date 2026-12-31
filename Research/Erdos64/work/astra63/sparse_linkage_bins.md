# Ordinary local prices are sparse along the entire marked linkage

31 December 2026 UTC. This transfers the [cross-track](linkage_matching_exclusion.md) and [same-flank](same_flank_exclusion.md) results to physical price counts. It uses the proof of [Vivian 641 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/c47aca46/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-641.md) on five contacts, keeping the whole bin menus. The small quantity here is an ordinary cardinality, so one can pay different savings in separate bins without requiring simultaneous differences to form an interval at the start of the argument.

## 1. Result

Use the [lowest macroscopic opening of a width failure](long_marked_linkage.md#1-results). Choose a slot g with maximum tending to infinity, disjoint from the marker e, and a pair of maximum clipped-score rails P,Q around it. They exist by [the fixed-slot and linkage tests](signed_arm_concentration.md#2-real-arms-at-the-lowest-opening). Write L for the resulting terminal path, with \(n=\Theta(M)\) logical sites.

There are a set S of \(o(n)\) **rail sites** and a set Z of \(o(n)\) logical sites **off L**, with these properties. Call track sites outside S fresh. A component W means a component of the logical graph off L and Z. Its contacts are all actual sites of L or Z adjacent to it.

1. Every W has at most four distinct fresh contacts, on just one flank, of span \(o(n)\). All direct chords of L meet S.
2. At all but \(o(n)\) track sites one can use either a direct slot to \(S\cup Z\) outside L or an incidence into such a W having a contact in \(S\cup Z\). Direct uses form a list of size at most \(n/2+o(n)\). In particular \(\Omega(n)\) different W with distinct assigned fresh stations are necessary.
3. The fresh contacts lie in disjoint consecutive bins, one bin per W with any fresh contacts. The old path in each bin admits a full physical measurement of its terminal alternatives using **all** these W with their fresh incidences. It is longest for those ends in this system. We have
\[
             \sum_j t_j=n+o(n),\quad \max_j t_j=o(n),\qquad
             \sum_j (1+k_j)=o(n),                               \tag{1}
\]
where \(t_j\) is the length of the physical bin path and \(k_j\) the excess cardinality of the entire bin price menu.

No original incidence at S or Z is deemed to have disappeared in a comparison that needs full stars. The graph inside a bin can have many deficiencies. Direct contacts here and in (2) are allowed to be bare.

## 2. Constructing the systems

Use [the simultaneous cut](same_flank_exclusion.md#5-one-simultaneous-cut) and distinguish S from Z. Include all four marked ends in S. Thus all fresh contacts of each W are together on one track in an interval of \(o(n)\) logical steps, uniformly. The same applies to chords with fresh ends.

Take k tending to infinity sufficiently slowly. Cut both rails into consecutive vertex bins of at most \(B=\lceil n/k\rceil\) sites, with \(O(k)\) bins. Add every rail site near a bin boundary to S, using the largest of the preceding spans plus two as distance. This costs \(o(n)\) for slow enough k. Each set of fresh contacts is now in one bin. Take the old path section in each together with chords on fresh sites and all the W having fresh contacts in it, attached **only** by their fresh incidences. Restore the entire real slots of this logical subgraph. These physical bin systems have disjoint vertices. Every path between a bin's ends projects to a logical path with whole slot choices, so the different choices concatenate on the rails in L. In particular they preserve g, including its freedom of pricing.

If any traversal in a bin uses a slot of maximum above w, call it expensive. There are boundedly many such bins by simultaneous choice and [the path bound](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). Hold their original rail sections fixed, move their sites into S and omit the bins. Their logical lengths cost \(O(B)\). Singletons can be omitted at a further cost \(O(k)\). In every remaining bin all used slot scores are true maxima. Thus by maximizing clipped score, the original segment at those maxima is a physical longest path. This proves the length estimates in (1), since the total excess of scores over logical length along L is \(O(w)=o(n)\), and we hold \(O(k)\) intervening rail steps fixed.

For the count, first hold k sufficiently large and **fixed**. Every remaining diameter is at most \(2B\) eventually since \(w=o(n)\). If the sum of excess cardinalities exceeds \(2\cdot10^9 B\) on a subsequence, [free-step interpolation](free_step_interpolation.md#1-finite-statement) gives a progression of width \(\Omega_k(n)\) and bounded step. The true independent interval of g, of diverging width, then gives a consecutive interval of width \(\Omega_k(n)\) in the root menu, impossible. Thus one can take k growing sufficiently slowly so the count in (1) holds as well. In particular there is no uniform-in-k convergence assumption.

## 3. Paying contacts

Enlarging S now permits restricting all the bin systems correspondingly. The measured path of the same length remains longest and its price count cannot increase. Include in S all bin ends and all sites of L meeting a nonbare L edge, at cost \(o(n)\) by (1) and the path bound. At each fresh site internal to L both neighboring logical steps are actual bare edges.

Bare chords between fresh sites have \(O(k_j)\) different ends in bin j by [the unit chord estimate](power_ear_count.md), taking one per left end and then reflecting. For nonbare chord slots use [dense weighted ears](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) with weight one, using the unit and linear-cardinality properties of the whole nonbare menus. Add all these ends to S. In particular even chords not contained in an original bin now meet S, by the initial boundary choice.

Greedily choose sets of five different fresh contacts in any one W, marking them unavailable after selection. This may use the same W repeatedly. Within each W sort all its chosen contacts afresh, group consecutive fives and retain first, third and fifth. Use a spanning tree off the path in each W with these assigned station incidences as pendant edges. The three pair changes in every retained triple are strict by longestness and the intervening leaf. As in [the grouped tree proof](tree_normalization.md#an-ordinary-terminal-count), the number of fives in a bin is \(O(k_j)\). Thus we can add all these sites to S and every W now has at most four fresh contacts. The real open support here is connected. Each slot with one end in W reaches it after the outside pole is removed, by the block-chain geometry. Prescribed attachments to multiple contacts use only original physical incidences.

Finally take the W with some remaining fresh neighbor and no neighbor in \(S\cup Z\). They are full physical components off the bin path. At fresh sites choose such an incidence whenever available. The number of different assigned W in one bin is \(O(k_j)\) by [the full-component assertion](linear_terminal_unbounded.md#1-statement) applied to that bin with one assigned site per W. All other degree losses in that graph are allowed in this assertion. This costs \(o(n)\) sites in all since each W has at most four remaining contacts. One can leave these sites unassigned.

Every other fresh site has a third incidence by the completed logical minimum degree, with the two marker ends already set aside. Use one direct edge to \(S\cup Z\) outside L whenever available, and otherwise one W. The [mixed half bound](mixed_occupied_half.md#1-result) gives the numerical conclusion. This proves all assertions. At each step a physical test on a bin used only its subsystem, still with the original longest rail section. Off-path components of an unused slot joining two L sites were handled as chords, never as an additional logical W.

## 4. Two further consequences

* For any choice of one W at each of different assigned fresh sites, and one such site per W, only \(o(n)\) records can have a proper passage of any **bounded physical length** from the assigned site to another fresh site, with length different from the rail separation. Indeed apply [short changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) in each bin, separating the two directions and summing (1). Also, only \(o(n)\) can supply a menu between these sites with a unit step and cardinality at least a fixed fraction of its positive maximum, by dense weighted ears.
* If a list of these W has **bounded** maximum true price of a proper passage between any two fresh sites, then apart from \(o(n)\) such W, every fresh pair is exact. For each record with at least two fresh contacts, all are within that fixed bound of its assigned site, after the preceding deletion. Consequently any different site is a candidate end in at most a bounded number of these records since the assignments are distinct. For a nonexact pair at any two contacts use the same short-change test on boundedly many lists separating repeated left tips. Now no W on the surviving bounded list has three fresh contacts, because a tree through three pendant contacts gives strict triangle inequality in their order, whereas exactness would give equality.

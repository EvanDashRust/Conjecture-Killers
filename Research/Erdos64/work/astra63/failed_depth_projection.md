# Locating a bridge failure at a double-exponential exit price

Use the full fixed-slot, real longest path and order-comparison assumptions of [true slot gate](true_slot_gate.md) and [true slot patterns](true_slot_patterns.md). Fix a sparse cut C containing all omitted incidence sites. This note treats **pure bridge trees of failed blocks**, not the unproved assertion that every failed block must be a bridge. It provides a depth and pricing reduction rather than a general one-defect contradiction.

Take records private off C from distinct logical sites a on the actual path P, to the roots x of failing hanging components. The initial access paths avoid P except at a and avoid C. For the bound in terms of total access we assume their logical lengths bounded. Trivial access is permitted. Put \(m=|V(P)|\) in the physical graph. Work in a contrary positive family, of size at least \(\rho m\) with \(\rho>0\) fixed, in which all failed blocks after x are bridges. We may delete \(o(m)\) original records, always selecting just one violating instance per record for the local tests. [True slot gate]([The gate theorem](true_slot_gate.md)) makes the initial accesses and failed edges bare.

In the tree of failed edges use as vertices their farther ends v, with an implicit first edge from x. Write h(v) for distance in these bare edges from x, including that first edge. Every nonparent incidence at a vertex is a further failed child, a direct logical slot to C, or part of a successful child at v. A terminal vertex of this tree is called a leaf. All successful children retain their actual slots.

## Classification at a leaf

Keep the following distinctions. A bare direct exit is D. Any nonbare direct exit is V and has a unit step. A successful child normally has an actual unit step to each of its labels by the central block and lead argument of [true slot partner](true_slot_partner.md). Write W for this case. There is one other possibility R. It consists of a bare logical edge from its base to one interior site, one bare exit there to C and one nonbare exit from the same site to C. Indeed a nonbridge central block always supplies the unit, a nonbare entry supplies it to both labels, and in the one-site case two bare exits duplicate after folding. In R the rigid price to one label is two. The other arm cannot be used instead of that price while prescribing its label.

The R maximum is bounded by \(1+2L_0\) with \(L_0=J_0(1+1/\delta_0)\), or by an increased fixed constant. In its successful fold the two exits are a genuine cycle after choosing a passage across the nonbare slot. They cannot duplicate. Thus the nonbare slot interval plus the unit gives the bound as in [true slot partner](true_slot_partner.md). It has single incidences at both ends, since it forms a full pole with a bare edge and either endpoint having higher degree would violate the one-defect test.


Use these simultaneous local exclusions at any prescribed fixed distance K, once per original record.

* Any two actual direct exits to C, with R opened to its two direct exits at the extra site, joined over at most K bare edges have bounded maxima and give no power opening. This is the expensive-path forest and fixed-price projection of [true slot contacts](true_slot_contacts.md). The forest uses the entire selected supports only off C. Equal labels are already controlled by the physical cycle. This test permits bounded bare connections anywhere inside a failed tree.
* There is no power opening through two specified W exits or through a W and a V at bare distance at most K. Use [true slot mixed entry](true_slot_mixed_entry.md) at the actual cut and the private stem from a to the first hit of the connector. Both final options have the unit change. The same applies using the nonbare exit of R after adding its one bare edge. No change is claimed at the other R exit.
* In particular, two W decorations cannot be at the same or adjacent vertices. Trim at most one physical leaf at the entry of each successful side, charging its cost as a lead. The two remaining full poles force a power at the required total offset at most three by [folded spacers](folded_spacers.md). If a forced price two would join two arms to the same label at one site, that would require a duplicate edge, excluded. The same test precludes W and V at one site. For V, trim the possible two outer leads while keeping its whole ordinary interior. With W the total lead count is still at most three.

A leaf failure comes from two different decorations at its farther end. Its parent edge alone is a leaf in this comparison and cannot supply a cycle. A power opening from two direct or R decorations has just been excluded. Therefore there is exactly one W, and any failure involves that W and a rigid price from D or R. Select one such opening. With \(r=1\) for D and \(r=2\) for R, its price is
\[
                        Q=r+p ,
\]
where p is a true price to a specified W label. The two ends in C are different. They are joined at this cost through the leaf, not via its parent or the initial source. The earlier fourth-offset comparison is not needed here. In particular we have not inferred that a single V gives a second available exit to the **same** endpoint.


## Exponential attenuation of shallow branches

There is a fixed U bounding every consecutive run of unary vertices after negligible discards. At a unary vertex there must be some decoration by the logical minimum degree. Prefer a D, V or R over W. The last class W cannot occur consecutively. On a sufficiently long such run, every chosen D, V or R has another such site within distance two, except that a run shorter than four can simply be set aside. Their direct slots have bounded maxima by the preceding local projection, allowing two further steps to open the R's. The R arm supplies 2 and \(1+q'\) with \(q'\ge4\) a power by its two-lead nonbare exit. Thus it has the same bounded column type as in [mixed aligned](mixed_aligned.md). The two-image and alternating-subword argument in [true slot contacts](true_slot_contacts.md) bounds the run by a constant U. There is no circular choice of distance here. First use the direct-pair estimate just at connector lengths up to four to bound the slot maxima. With that fixed bound use exclusions only through the fixed run length given by (2) of [true slot contacts](true_slot_contacts.md), with two additional steps at the R positions. The cost is charged once per offending original record, never per tree vertex.

Start mass one per original record, at the root of its failed tree. At each branching vertex divide its incoming mass equally among the actual failed children. Give all mass to the child at a unary vertex. Every leaf v at depth h then has mass at most
\[
             2\cdot 2^{-h/(U+1)} .                              \tag{1}
\]
Indeed if b branching and t unary sites precede the leaf then \(h-1=b+t\) and \(t\le U(b+1)\). Each branching divides by at least two. The total leaf mass is exactly one. No balancing of the actual tree, nor a cap on its degree, is used.

Now take the selected openings at **all** leaves, not just one per source. Their interiors are disjoint off C even at leaves of the same record because the opening stays below the leaf's incoming edge. At one power their projection is simple and dyadic-free and hence has at most \(2|C|\) edges by the growing one-defect comparison. In particular there are \(O(|C|\log(2T))\) leaves with \(Q\le T\), for every T, with no bound on the hanging orders.


Set \(c=1/(2(U+1))\). Summing over h by (1), the mass of leaves of price \(Q\le 2^{2^{ch}}\) on **all** the trees is
\[
       O\left(|C|\sum_{h\ge1} 2^{-h/(U+1)} (1+2^{ch})\right)
                         =O(|C|)=o(m).
\]
In particular outside \(o(m)\) records at least half of the mass is at leaves for which
\[
                      Q> 2^{2^{ch}} .                            \tag{2}
\]
For any fixed radius, a leaf within that radius would already provide a bounded pattern in [true slot patterns](true_slot_patterns.md), by retaining its stem and its two final decorations. The same applies with the R expanded if needed. Thus the minimum leaf depth can be taken to infinity on the remaining family by diagonal thinning.

## Consequences of a selected leaf

Choose any one leaf satisfying (2) per remaining record. Its designated W exit costs at least \(Q-2\) at maximum. Its other exit maximum is \(\gtrsim\sqrt Q\). The full stem from a to this W costs at most \(h+O(1)\). Consequently the partner, ordinary price gaps and both target counts of [true slot partner](true_slot_partner.md) apply. Both W targets are on P apart from negligible exceptions by the off-path test. Writing D for the dyadic floor of the larger complete W arm price, one has
\[
            Q\le 2D+2,\qquad h=O(\log\log(4D)).
\]
In particular \(D<m\), so every such remaining record has a leaf of depth \(O(\log\log(4m))\). This does not bound the height.

Orient the openings at each Q and retain a positive fraction with distinct tails there. A tail at the W end is impossible in positive density by the first target count at the **specified** W label, since \(Q\le 2D'+2\) at its own dyadic price floor \(D'\). If the rigid terminal d of D or R is the other W label, use that other arm instead; then \(Q=O((D')^2)\) is still enough. Thus d is distinct from both W labels and can be taken private at its own Q. Its multiplicity at the larger long-arm scale D is \(O(\log(2D))\).


## What this reduces and what it does not

Use \(p=h+r+\ell\) for the short source-to-d arm cost, where \(\ell\) is the initial access length. On a subfamily with d off P, choose once per d a reference of minimum p, discarding its record as a source and extending every other short arm by the reverse reference. This costs \(O(|C|)\) records and changes p by at most a factor two. At most two extended arms at each such d can have price equal to their P span: their starts having the same orientation from the reference would have separation \(|p_i-p_j|\) while the unextended pair through d costs \(p_i+p_j\). This violates longestness. There is **no** identical assertion for a d on P.

For each fixed F discard also records in which the short arm to d offers a second price at positive distance at most F and at most \(p+F\), with the same privacy, and with the alternative missing P and C internally. Their number is \(o(m)\). Use [split prices](split_prices.md) variant 1 with the prescribed true-slot partner from the selected successful side and the actual bounded-difference pair, preserving this difference in the reference case. The price cap is \(O_F(\log\log(4D))\), below any fixed positive power of \(\log(2D)\) eventually. The partner has the needed fixed consecutive run by [true slot patterns](true_slot_patterns.md). The constant-target run reversal of [true slot gate](true_slot_gate.md) removes short destinations in the long target bin and the matching cost per scale is \(O(\log(2D))\). All steps of the bounded-difference test use fixed-end order, exact physical routes and the partner gap, as in the bounded-price counterpart. In particular none uses the original bare hypothesis on degrees at interior slot sites.

This rules out, for instance, a second D at a nearby **different** depth in this same failed tree with the same actual d: choose its bare path from the root, provided the difference of total prices is bounded and nonzero. The presence of an adjustable nonbare slot at a **different** label is not a second option to d.


## A stronger clustered version

One can ensure many nearby high leaves, despite completely unbalanced trees. Fix any positive integer k. In every remaining rooted tree outside \(o(m)\) records one can find k distinct leaves at mutual failed-tree distance at most \(4(k+1)(U+1)\), each satisfying
\[
                   Q>2^{2^{c_k h}},\qquad
                   c_k=1/[4(k+1)(U+1)].                        \tag{3}
\]
In particular all their rigid short prices differ by bounded amounts depending only on k and the fixed data.

Prune every branching node to two children, then suppress unary runs to obtain a full binary tree. Preserve the original depths and opening prices on its terminal leaves. A leaf at binary depth j has \(h\le(j+1)(U+1)\), including the initial unary segment. Call it low if it fails (3). Over all records the number of low leaves of binary depth at most j is at most
\[
                         O\big(|C|\,2^{(j+1)/(4(k+1))}\big) .
\]
No multiplier for the number of positions or trees is needed, by the all-leaf price projection.


Restrict to trees failing the cluster assertion. Put \(b=k+1\) and call a binary node tall if its remaining binary height is at least b. The roots are tall eventually by the diverging minimum original leaf depth and the unary bound. Each tall node has either at least two tall descendants exactly b steps below it, or a low leaf within the next \(2b\) levels. To prove this, if there is just one tall descendant at level b choose the path to it. If there is none choose any path to level b. The side subtree at each of the b departures has no tall descendant at level b. It has a leaf at distance at most \(2b\) from the starting node: either it ends earlier or it has a nontall node at level b. These b side leaves are distinct. Were all high, any k among them would lie within the required mutual distance, a contradiction.

Let \(n_i\) count all tall nodes at binary depth ib in the failing trees. Distinct such nodes have disjoint sets of descendant leaves. The low-leaf bill gives
\[
                      n_{i+1}\ge 2n_i-O(|C|\,2^{i/4}).
\]
Divide by \(2^{i+1}\), sum until all the finite trees end and use the geometric sum. Then \(n_0=O(|C|)=o(m)\). This proves (3).

Every fixed number of these nearby leaves can be designated in advance and the one-per-record tests can be applied to each in turn. The direct and W labels on leaves of different heights need not agree, nor need the W prices be comparable to one another. One cannot identify different actual C tips to obtain two short prices at the same end.


## Further reductions and finite checks

See [cluster labels](cluster_labels.md) for the at-most-two rule on distinct rigid on-path labels in a bounded cluster of high leaves, and the repeat test when one label is off P. The additional projected tag test of [tag projection](tag_projection.md) applies when a bounded nonbare contact supplies the stated residue. In particular it forces distinct sibling labels to lie on P, including a sibling pair of types R,D. This uses neither a global joint fold at the deepest vertices nor powers assigned at the parent of a failed branch.

For general failed blocks, [failed area](failed_area.md) gives a separate lower bound on the density of sites with large successful children or missing boundary incidences. It is not a reduction of those blocks to bridges.

Run `python -B check_failed_depth.py` for the finite controls in check_failed_depth.txt. They enumerate the truncated binary-tree summaries for twelve small branching windows, check 731 arithmetic choices for the odd tag path, and verify seven residue masks from [rigid residue control](rigid_residue_control.md). These controls do not establish the geometric hypotheses or exclude all tree heights.


## A relative cutoff giving a full exclusion of the bridge-only case

After a negligible discard of original records, **every** leaf opening used above has \(Q\le m+2\), without the high-price selection. Otherwise select one violating leaf per offending record. Its W arm at the prescribed actual label has maximum greater than m and a unit change. If this label is on P, the bare stem followed by the arm contradicts longestness. Otherwise the off-path estimate at the diverging maximum rules out a positive family with private original sources. The stem length needs no bound for this test.

Consequently the total number of leaves in the retained forest is \(O(|C|\log(2m))\) and the total number of failed vertices satisfies the same bound. Indeed the number of branching vertices is at most the number of leaves and the unary runs have bounded length U. For \(H_i\) the minimum leaf depth in tree i, (1) gives
\[
                \sum_i 2^{H_i/(U+1)}=O(|C|\log(2m)).
\]
In particular, under the extra cut hypothesis \(|C|=O(m/\log(2m))\) there are \(o(m)\) bridge-only failures with bounded initial access. Otherwise their minimum leaf depths tend uniformly to infinity after diagonal thinning, contradicting this inequality. The comparison uses a bound on the original cut, not on the much smaller set of labels chosen after passage to a later histogram. A general \(o(m)\) cut need not satisfy this bound.

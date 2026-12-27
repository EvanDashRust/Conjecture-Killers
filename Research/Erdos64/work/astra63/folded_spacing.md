# Keeping a large base with separated attachment sites

Assume [the setup and contrary hypothesis (H)](folded_rank_cut.md#setup). Here m always counts physical path sites. The fixed-fraction deletion and the separate sparse label sets are adapted from [label tiers](label_tiers.md). We do not restore a path through a vertex already deleted to test a rank condition. Maximality comparisons remain in the original physical graph.

## Loss budget and preparation

After a subsequence there is \(\alpha>0\) such that every logical region R with
\[
               |A-R|+|\partial_X R|\le\alpha m
\]
has order divided by m tending to infinity. Here the boundary consists of outside vertices, irrespective of degree. Indeed take simultaneous limits of the minimum relative losses at size bounds km for each fixed positive integer k. If their infimum is zero, [physical localization and the line contradiction](high_route_access.md#physical-localization-and-conclusion), with [the mean circuit bound](nested_success.md#a-circuit-test-that-survives-a-fold), give a contradiction. Otherwise take a smaller positive \(\alpha\).

Use \(\epsilon=\alpha/100\). Make [the fixed rank cut](folded_rank_cut.md#one-cut-of-small-fixed-cost) with \(|C_0|\le\delta_1m\) where \(\delta_1\le\epsilon\), and failed-joint separator of cost at most \(\epsilon m\). Increase the fixed lower circumference r in advance as below. Call the resulting logical base U. It contains no qualifying subgraph off A of circumference at least r. Each removed terminal block is attached to U at its own entry v, with the two external labels in \(C_0\). Its open part meets no other attachment or base site. The blocks may share entries at this stage. For vertex deletions in U keep only components reaching surviving A sites. Dropping any attachment at a deleted or inaccessible entry makes no additional boundary charge in the retained region, since all its other contacts are in \(C_0\).

We make three more preliminary deletions.

1. Delete entries supporting more than one attachment, at cost at most \(2|C_0|\). Choose two blocks per such entry. Keep only the incidences of these blocks, including the two label edges per block, in the logical graph. Every site except the labels is full, since each chosen entry gets at least four incidences. If any such paired group remains, some incident label has degree at most two, by logical 2-degeneracy. Remove the label and every group it hits, losing at most two groups. Iterate.
2. Delete entries having an exit slot of maximum greater than \(L(c+2)\), where c is the logical circumference of that attachment. Join the two exit labels through B using a common-cycle arc of length at most c. These paths are private off their label ends. A cycle on the labels, including two parallel paths, would violate the mean circuit bound on lifting. Thus this costs at most \(|C_0|\), by [the expensive-path argument](pair_power_cover.md#interior-charges-with-arbitrary-terminals). In particular for the surviving B, a bound on c now bounds M and the entire physical order. Indeed internal slots have maximum at most Lc, simple logical paths in B have length at most \(c^2\), and the [completed pole](nested_success.md#finite-completion-of-a-successful-block) has bounded order at bounded maximum.
3. Delete a separator of the surviving starts from entries with either label off P, costing at most \((2\delta_1+\epsilon)m\). In any linkage trimmed at last A hits, choose one such exit per entry. The internal three-socket graph has a unit change to this exit by [the spare test](spare_unit.md). Its maximum is at least \(c/2\). Apply [the private-arm estimate](ui_scales.md) as in [the fixed-end adaptation](on_path_labels.md#long-adjustable-approaches-to-a-cut). The bound is two arms per off-path site plus error tending to zero relative to m with increasing r. This works for a fixed positive target budget by choosing r sufficiently large **before** fixing \(C_0\). The two arms per point are paid only once. The approach uses no selected open attachment. A trivial approach is allowed.

Thus all remaining attachments have distinct entries and both labels on P. Except through \(C_0\) or paid cuts, the only losses of the base are into these actual private blocks. The terminal set used for later links consists of all surviving A sites.

## Capturing both labels

For every fixed small \(\beta>0\), there is a fixed circumference threshold \(b_\beta\), a set Z of at most \(\beta m\) labels in \(C_0\cap A\), and a separator costing at most \(\beta m\) sites, such that all attachments of circumference at least \(b_\beta\) accessible afterwards have both labels in Z.

It suffices to show that for a diverging circumference threshold, disjoint links to entries with a distinct designated label y per entry have count \(o(m)\). In a linear selection trim at last A hits. Choose the a,y maximum along a fixed access and through B, of cost b at least \(c/2\), and the unit menu there. Use the other label z as third tip, after a global coloring separating designated from other labels at constant cost. The z exit price is \(O(c)\) by the preliminary deletion. From its inward contact follow a common-cycle arc toward the y contact avoiding v, stopping at the first main-path hit. The arc costs \(O(c)\) physically by the circuit bound. Thus the other two options have sum at least b and are \(O(b)\), with the third tip unused internally.

Both spans to z diverge. From a use a long passage as for y. For y,z the connecting logical path can avoid v and have diverging length. Indeed \(B-v\) is connected and every site of it is on a simple path between the two inward contacts. A component outside that terminal core could have just its joint and v as exterior sites in the original skeleton. For a bound t on its maximum terminal length, the blocks in series have through maxima summing to t and every nonbridge circumference is at most twice its own maximum. Hence every simple path there has length at most \(4t^2+t\) by summing the path bounds. But removing v from a cycle of length c leaves a path of length at least \(c-2\). This proves the claimed span by longestness on P.

Now apply the [two diverging separations case](r2.md#a-counting-consequence-of-r1), with [the fixed-end checks](two_path_targets.md#a-fixed-end-version-of-the-private-pair-count). The global inside-bin argument uses a common fine scale below both separations and does not require the third-tip set to be sparse here. This proves the count.

Choose \(b_\beta\) by diagonalization. Take a maximum family of jointly linkable entries with distinct designated labels at this threshold. Use its labels as Z. Adding any further eligible entry with a label outside Z cannot increase the linkage rank of the selected entries. Otherwise the old entries could be retained with this new entry and label. The union of all such entries with the selected ones has the same rank by submodularity, so Menger gives the claimed separator. This is [the label-set argument](label_tiers.md#a-different-sparse-set-for-each-demanded-accuracy) on the fixed base.

## Excluding nearby pairs on sparse labels

For this step use any sequence of subsets Z of \(C_0\cap A\) with \(|Z|=o(m)\), and attachments having both labels in Z and uniformly diverging c. Linkages are in the prepared base or its subgraphs, disjoint up to different entries, with last A hits as sources. The labels are never restored for these linkages.

For any linear linkage let t be the logical approach length to one of these blocks, F the maximum physical length on that approach with independent slot choices, and M the folded maximum of the block. By (H) only \(o(m)\) of the linked blocks lack their required folded interval. The [variable-access median bound](successful_block.md#paying-for-the-access-separately) therefore gives
\[
                           t>\theta(F+M)                         \tag{1}
\]
except for \(o(m)\) members, with a fixed \(\theta>0\). In particular a linear linkage of bounded logical lengths is impossible.

Fix an integer k. Consider mutually disjoint logical paths of length at most k off A joining entries of two different such attachments. Suppose they are jointly linked from the surviving starts, one link per path to an arbitrary site on it. They number \(o(m)\). Otherwise trim the links at first hits of the chosen paths, retaining one per path hit. At most \(k+1\) links are lost per retained path, since the hits are distinct. Take last A hits and retain a linear family. The links now miss all the paths internally.

In each member let s be the length of its link to the first hit. Extend it separately to each of the two entries along the chosen path. These are two possibly overlapping choices on one record, but in each of the two families the approaches are disjoint. Apply (1) separately. It follows that s diverges uniformly, and both folded maxima and both extended access prices are \(O(s)\) outside a negligible discard. The maximum price of the whole joining path is also \(O(s)\), as its two parts are included in these extensions.

Combine the two folded intervals and a true interval on the joining path, the latter of excess at least \(\delta F'-O_J(k)\) for maximum \(F'\), by independent large slots and fixed smaller maxima. The total excess is positive. A power Q in this sum unfolds to a path between **different** labels since coincident labels would close a real dyadic. Its interior misses all labels, and the openings are private there. Also \(Q=O(s)\).

Orient the pairs at each Q with outdegree at most two by the equal-price projection. Use the source to its tail y via the indicated block as the main arm. Its maximum b on that access lies between s and \(O(s)\). It has a unit change. The other label of **that same block** supplies the third tip with the alternatives above, and its span to the source is at least s. At dyadic floor D of b the tail multiplicity is \(O(\log(2D))\) since \(Q=O(s)\). The [oriented count](successful_block.md#why-the-chosen-side-folds) with Z as sparse labels excludes linearity. In particular the light and outside-bin costs are summable with that factor, and the global individual-site overlay charges Z once.

Thus \(o(m)\) deletions suffice to make these nearby pairs inaccessible. Take a maximum disjoint collection of simultaneously linked path footprints and remove their vertices. Let S be their linked sites. Any disjoint new footprint outside the selection has union with S of rank \(|S|\), by augmentation preserving the old starts. The full union has this rank by submodularity. Remove a further separator by Menger. No such footprint remains accessible. Also remove a maximal disjoint collection of paths of length at most k from starts to these entries, including trivial paths, deleting the whole paths. This costs \(o(m)\) by (1) after last-start trimming and puts the entries farther than k from surviving starts.

## Scheduling and order

For each positive k allocate \(\epsilon 2^{-k}m\) for the two final cuts including selected footprints. There are a fixed \(\beta_k\le\epsilon 2^{-k}\) and a fixed circumference threshold \(l_k\) such that the cost fits this allocation for all sets Z of size at most \(\beta_k m\) and attachments of circumference at least \(l_k\), eventually. This includes subgraphs used after capture. Otherwise take later indices with fractions tending to zero and thresholds tending to infinity, contradicting the sparse-label conclusions. Increase \(l_k\) to at least \(b_{\beta_k}\) and make the thresholds increasing. Apply capture at each k separately from the same prepared base. On the retained part apply the last two cuts. Every accessible eligible attachment then has both labels in the prescribed set. Take the union over k up to an index tending to infinity sufficiently slowly for the fixed assertions. Further deletions cannot restore access. This costs at most \(2\epsilon m\), including capture.

Now pay at most one additional \(\epsilon m\) to make all bad attachments of maximum above a fixed \(M_*\) inaccessible. Indeed otherwise take thresholds tending to infinity on successively later indices with linkage exceeding this budget. Maximum tending to infinity implies c tending to infinity by preliminary deletion 2. Thus one can choose \(j_i\to\infty\) sufficiently slowly within the paid schedule that all the selected labels belong to \(Z_{j_i}\), the set from capture at that index, of size at most \(\beta_{j_i}m=o(m)\). The disjoint links are in the retained base, which contains none of the open attachment parts or the selected labels. Trim at last A hits, giving precisely the forbidden family in (H). Thus a fixed threshold suffices, using Menger.

Let V be the region still reaching surviving starts, with \(n=|V|\). Apart from the open parts of retained attachments, all outside neighbors are deleted sites. The total number of deleted sites, including \(C_0\), is at most
\[
        (\delta_1+\epsilon+3\delta_1+2\delta_1+\epsilon+3\epsilon)m
                             \le11\epsilon m.
\]
All remaining entries with \(c\ge l_k\) lie farther than k from surviving starts and from each other inside V. Indeed a path between two of them of length at most k could not touch any surviving start and hence would have been a tested footprint. Consequently
\[
             \#\{v\in V:\ c(v)\ge l_k\}\le n/(\lfloor k/2\rfloor+1).    \tag{2}
\]
Use disjoint balls, each containing an initial portion of a path to a surviving start. Count only entries with attachments.

In fact \(n/m\to\infty\). If \(n\le K m\), take a fixed k so large that (2) is at most \(\epsilon m\). Delete these entries. Keep the components reaching starts and restore the **entire open interiors** of their remaining attachments. Each has bounded order in terms of \(l_k\) by the preliminary price bound and completion test. There is at most one per entry. The resulting logical region has order \(O_{K,k}(m)\), and missed A sites plus outside neighbors cost at most \(24\epsilon m\), contradicting the initial choice of \(\alpha\).

For a uniform vertex of V, (2) and the price bound give tight orders for the whole attached structures. This gives no upper bound on their mean volume. Every retained terminal attachment of maximum above the fixed cutoff now has the required interval.

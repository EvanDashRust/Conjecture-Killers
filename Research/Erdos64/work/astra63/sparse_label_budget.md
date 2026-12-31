# Charging a repeated off-path receiver once across all arm scales

31 December 2026 UTC. Written consequences of [width rank](width_rank_budget.md), [dense weighted rails](dense_weighted_rails.md) and [ordinary margin](ordinary_margin.md). In particular the repeated receiver is allowed to be an occupied vertex on the source route, even when no rerouting through that receiver extends to a terminal traversal. The result bounds **summed receiver maxima** without a prescribed power rate of width failure.

## 1. Setting

In a derivation strictly below the one-defect minimum N let w be the width of the longest interval in the initial ordinary menu, and M the greatest opened logical circumference in the derivation. Suppose \(M\to\infty\) and \(w=o(M)\). In any one rigid opening fix a simple logical terminal path P and a set H of \(h=o(M)\) labels, which are actual logical sites. Select at most one logical edge \(x_i y_i\) outside the edges of P at each site \(x_i\in P\setminus H\), with \(y_i\in H\). Call these the stations. Write \(p_i\) for the true slot maximum on this edge, one if bare. All the nonbare choices here are genuine private slots, each distinct from the original path slots. The terminal path can be nonmaximal.

**Conclusion.** After deleting \(o(M)\) stations, put \(D_y=\max_{i:y_i=y}p_i\), zero if unused. Then
\[
               \sum_{y\in H}\min(D_y,w)=o(M).                   \tag{1}
\]
If all selected \(p_i=o(M)\) uniformly, then
\[
                       \sum_{y\in H}D_y=o(M).                  \tag{2}
\]
The same conclusions apply with an additional assumption of fixed macroscopic separation as follows. Fix \(\epsilon>0\), use only nonbare stations, require every on-path station to have distance at least \(\epsilon M\) to its label along P, and require the stations of each off-path label to have overall span at least \(\epsilon M\). Outside \(o(M)\) stations, the **unclipped** total for labels whose remaining maximum is at most w is \(O_\epsilon(w)+o(M)\), where the \(o(M)\) in this total is just the charge for prices below an arbitrarily slowly growing cutoff. There are \(O_\epsilon(1)\) labels above w. Here spans use logical positions on P.

In (2) the price hypothesis is genuinely on the original slots. The proof does not infer it from a small maximum logical circumference in their proper descendants. Neither (1) nor (2) by itself gives a fixed power improvement in M.

## 2. A shared-tail form of the local count

Let X be any physical simple path. At distinct stations on X place arms to off-path labels y. Allow arbitrary repetitions at a label and disjoint arms outside X except for those meetings. An arm i has a menu \(A_i\) of maximum \(p_i\), a unit change, and \(|A_i|-1\ge c p_i\) for fixed \(c>0\). All choices of that arm are allowed between its own two endpoints. In the union of the path and the arms, the number of lengths between the path ends, minus one, is at least
\[
                 c'(\#\text{arms}-\#\text{used labels}).       \tag{3}
\]
No maximum-length hypothesis is required.

Here are the details for applying [dense weighted rails](dense_weighted_rails.md) despite the nonprivate final arms. For each label choose one of its stations as anchor r, and a fixed price \(l_y\) on its arm, using a shortest price at a station minimizing \(p_i\) among that label's arms. Thus \(l_y\le p_i\) for every other arm in its group. Keep a record for each such other i, from i to r by the two arms through y, with menu \(R_i=A_i+l_y\). These menus remain dense at their own maxima with a unit step. There is a weight one at each i, with disjoint counting intervals of length one centered at those physical coordinates, allowing endpoint overhang as in the cited note.

For the crossing count on any cut, separate records by the side of i. In the proof of [§§1–4 there](dense_weighted_rails.md#1-data), Y is the anchor rail. Distinct Y tips belong to different labels. Two crossings at the same Y tip share a final arm, so in the return to X at such a tie take the **direct** turn via y, omitting the entire common tail. In §2 there, inverted crossings have distinct Y tips, and positive Y-span blocks retained for simultaneous use are separated by the alternating choice. Recursive parts use anchor sets disjoint from the pivot when they are joined to its path. Thus no shared support is used twice. The rank splits of §3 give strict separation on the actual Y axis between different blocks, including skipped guards. Inside a block in the U minus V test, for the pivot f and a moving record i with the **same** anchor, the resulting difference set has the form, writing u for the moving X coordinate and s for the block's X length,
\[
                  p_f^*+s-2u-2l_y+(A_i-A_i).
\]
Here \(p_f^*\in R_f\) is the fixed full pivot price. The correction is constant over all records tied to that pivot. On the other records the original expression without this correction is unchanged. Apply the interval count separately on the two groups and take the larger. The full pivot alone still has its original count. In §4 the one-crossing tests have no sharing, the strict-inversion tests use distinct anchors, and the four groups have disjoint label sets. These facts give the same induction with a possible reduction of an absolute constant.

Finally in [§5 there](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) disjoint closed spans have distinct anchors and thus disjoint supports, and whole records lying in opposite halves cannot share an anchor. The substitutions used to charge diameter and to concatenate the two residual systems are therefore legitimate. In every subsystem allow also direct turns between moving arms at their common label. These are simple paths in the union, and enlarging the price menus in this way preserves the diameter lower bound and the unit difference. This proves (3).

## 3. Localization in the source path

Use only the nonbare station list temporarily. A family of off-path labels, each with its entire list of station positions spanning \(o(M)\) uniformly, contributes only \(o(M)\) stations. The same holds for any family of on-path stations with its individual contact-to-label spans uniformly \(o(M)\).

For the off-path assertion, singletons already cost at most h. Choose bins of consecutive vertices of P of length \(B=o(M)\) with B growing and much larger than the maximum indicated span. Use a random shift of the bin boundaries, including both possible short end bins. Every label whose span straddles a cut is discarded together with all its stations. The expected total loss is \(o(M)\) since P has \(O(M)\) sites by [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw).

Suppose a whole bin has some P-slot with maximum above w, or two stations at the same retained label with either maximum above w. In the former case use P straight. In the latter replace the subinterval between these two sites by the route through the label. The chosen uses are simultaneous across all such bins on a single logical terminal path, because labels are external and confined to their bins. At most \(O(1)\) bins qualify by [width rank (2)](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). Lose their \(o(M)\) sites.

In each remaining bin use the whole path between the bin ends at fixed prices and the full selected star menus. The path may go straight instead of using arms. Each passage has price at most \(B+O(w)\), since all the station slots are nonbare, and all nonbare slot maxima on this passage are at most w and sum to \(O(w)\) by the same arbitrary-path estimate. The excess cardinality on this bin satisfies (3) by the [ordinary slot count](rigid_width_exit.md#2-a-bounded-number-of-real-splits). In a bin with at least one star the difference gcd is one by independent variation of one arm on a single turn. If the retained stations numbered \(\Omega(M)\), the bin menus would have total excess cardinality \(K=\Omega(M)\) and total diameter \(W\ge K\). They all add up to a fixed translation on a physical terminal traversal and hence in the initial menu. By [uneven interpolation](uneven_sumsets.md), the combined width is at least
\[
                      W(1-O((B+w)/K))-2.
\]
This contradicts \(w=o(M)\).

For the on-path assertion use the bins separately, dropping a station when its span to the label straddles. The label is now a site of its bin, and one such arm alone gives the substitution. Simultaneous paths on distinct bins meet no other label used by these substitutions. Use [dense weighted rails §5](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) directly with unit weights and distinct starts. The same proof gives \(o(M)\) stations. In particular the localized argument allowed arbitrarily large maxima without needing a separate packing by maximal spans.

## 4. Counting large labels before counting their tips

Fix \(\epsilon>0\) and impose the separation of §1, on the nonbare list. For a dyadic threshold \(2\le D\le w\), write \(h_D\) for the number of labels having some maximum at least D on this list. Then
\[
                 h_D\le C_\epsilon(1+M D^{-1/10}).              \tag{4}
\]
There are at most \(C_\epsilon\) labels above w.

Indeed for each off-path label use one highest arm and one arm from a site at least \(\epsilon M/2\) away. They give an ear from P to P. For an on-path label take just its highest arm. Partition P into \(O_\epsilon(1)\) intervals of fewer than \(\epsilon M/2\) logical steps. Each ear joins two distinct intervals. These ears are disjoint including tips. Every off-path label occurs only on its own ear, and an on-path label is not a start. The price \(P_i\) of an ear is its whole sum of slot maxima, and all slots on the ear are nonbare.

For each pair of intervals separately, a simple path can use at most \(O(w/T)\) such ears of price at least T in full, for \(T\le w\), since an ear costs at least \(\min(P_i,w)\) in the clipped nonbare bill. In particular above w an ordered or reversed sublist gives a zigzag path through that sublist, so Erdős–Szekeres bounds the number by an absolute constant.

In one price class \(T\le P_i<2T\) with \(D\le T\le w\), use the [two-interval transversal](two_rail_tails.md#2-cut-at-every-scale-before-projecting). Its simultaneous use of disjoint pairs is on one arbitrary path, so \(O(w/T)\) sites cut the two intervals into pieces with at most one surviving ear per pair of pieces, after dropping tips at those cut sites. Split further at slots above w and then to true physical length at most T. There are \(O(M/T)\) bins since the original bare length is \(O(M)\), only constantly many original slots exceed w, and all the other original nonbare slots cost \(O(w)\) together. Each ear has a physical unit change at cost below \(2T\) with its same tips. The [adjustable projection](adjustable_projection.md) therefore gives
\[
                  O(M T^{-2/9}\log^{14/3}(2T))
\]
surviving ears in this class. The dropped tips also fit this bound. Sum on doubling scales and over the boundedly many rail pairs, weakening the exponent to obtain (4).

## 5. Charging a cluster at just one scale

Still hold \(\epsilon>0\) fixed. Remove the labels with a maximum above w from this part of the calculation, keeping them in the final accounting at their individual caps. Partition P into \(O_\epsilon(1)\) sections of fewer than \(\epsilon M\) steps and do the following in each section separately. All receiving sites in that section's calculation lie outside the section. Hence an arbitrary path between the section ends can use a selected label for a substitution. This does **not** assert that the new path extends with the rest of P if a label lies elsewhere on P. We need only the arbitrary-path charge.

For a dyadic \(D\le w\) look at the stations of true maxima in \([D,2D)\). Divide the section into bins of physical length at most \(\gamma D/4\) as in §4, where \(\gamma>0\) satisfies \(p-2d\ge\gamma p\) for every nonbare arm of maximum p and minimum d by the [ordinary margin with joins](rigid_width_exit.md#2-a-bounded-number-of-real-splits). There are \(O(M/D)\) bins. Form the simple bipartite graph of occupied bin-label pairs. It has
\[
                          O(M/D+h_D)                             \tag{5}
\]
edges. For a simple cycle of k edges take one representative full arm per edge and join the two tips in each bin along the section, using zero turns at its distinct labels. This is a physical simple cycle for **each** independent choice of the arm prices. The upper end of the resulting hull exceeds twice the lower by at least \(3\gamma kD/4\), since the total bin payment is at most \(\gamma kD/4\). Each arm has a unit pair and \(|A|-1\ge c p\). Hence the [uneven sumset estimate](uneven_sumsets.md) loses \(O(D)\) at each endpoint. For k above an absolute constant the resulting true interval has positive excess, forcing a dyadic. Thus the bin graph has bounded circumference, as does every subgraph, proving (5) by the endpoint degree of a longest path.

Choose a dyadic lower cutoff \(T\to\infty\) so slowly that \(T h=o(M)\). Stations in classes below T cost at most \(Th\) in total label maxima. Delete stations in singleton bin-label pairs in the classes \(D\ge T\) of §5. By (4)–(5) this costs
\[
         O_\epsilon(M/T+M T^{-1/10}+\log(2M))=o(M)
\]
stations, including the bounded number of sections. No bound of the form \(h\log M=o(M)\) has been assumed.

For **all remaining classes at once** in one section consider, as candidates, pairs of different stations in the same bin-label pair of their class. A candidate has a closed interval between the stations, a label y and a charge D. The interval contains \(O(D)\) vertices. Greedily accept candidates in order of nonincreasing charge, requiring disjoint intervals and distinct labels among those accepted. Replace the intervals by the corresponding two arms through their labels. This is one simple logical path in the arbitrary-path test. Both slots in each replacement cost at least D and at most w. Thus
\[
                   \sum_{\text{accepted}} D=O(w).              \tag{6}
\]

Every rejected candidate that met an earlier accepted interval has both tips within an \(O(D')\)-site enlargement of that interval, with \(D'\) its accepted charge. Delete all stations of the working classes in these enlargements. This costs \(O(w)\) sites by (6). Each surviving station originally belonged to a candidate. That candidate must either have been accepted or have been blocked by an earlier use of its label of at least its charge. In either case its station maximum is at most twice the accepted charge for this label. This proves the \(O_\epsilon(w)\) total for the remaining high classes, with each label counted **once**, independent of the number of classes that label meets.

## 6. Passing to arbitrary separations

For on-path stations discard those of span less than \(\epsilon M\); for off-path labels discard those of total nonbare station span less than \(\epsilon M\). By §3 the upper limiting fraction discarded tends to zero as \(\epsilon\downarrow0\). Otherwise a sequence of fractions bounded away from zero at spans \(o(M)\) would violate that section. On the remainder apply §§4–5. For each fixed \(\epsilon\) the number of extra station deletions is \(o(M)\), and the total of the resulting clipped caps is \(o(M)\). Under the additional uniform price condition of (2), the bounded number of large labels in §4 have actual total \(o(M)\) as well. Taking \(\epsilon\) to zero sufficiently slowly proves (1) and (2). Return all bare stations at cost at most h in either sum.

The distinction between the two conclusions matters. This argument has no right to clip prices in a physical cycle, only to use clipping in an upper charge for one path. It also does not replace the stronger fixed exponent assumption in [summed-cap service](summed_cap_service.md) by (2).

[Arithmetic controls](check_sparse_label_budget.py) and [receipt](check_sparse_label_budget.txt) test the shared-tail correction and the simultaneous greedy cover across prices. They do not verify the cited path theorems or formally certify the graph proof.

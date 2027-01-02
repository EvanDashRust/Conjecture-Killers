# No arity or depth escape at the pure exposure sites

## 1. Result

Use the setting of [LabelExpenditure](LabelExpenditure.md). In particular Q is an actual shortest passage of price d, its \(s=d+1\) sites are the true labels, and each selected owner off Q has its whole ordinary H stars with these labels. Every individual closed test has strict order below N. In this note call an owner moderate if
\[
                       p_{xy}\le R d_{xy}\quad(x\ne y)
\]
at a fixed \(R\ge1\), for all of its actual proper pairs. There is **no bound** on its number of labels, its number of visits, its ordinary branching depth, its maximum price or its order.

**Retention theorem.** Fix \(R,\epsilon>0\). There is a finite \(J(R,\epsilon)\) such that one can keep a physical subgraph of all the moderate owners with the following properties.

* At most \(\epsilon s\) sites on Q which had a moderate neighbor lose all such neighbors.
* At most \(1+\epsilon s\) retained ordinary sites can be below degree three, counting their remaining Q incidences.
* Every proper Q excursion in the kept subgraph has price at most J.

One may first select any subfamily of the moderate owners. No claim about preserving a nominated path or a chosen degree at a high site is made. The argument uses the inputs of LabelExpenditure and the signed comparisons of [M/shared_leviathan_depth](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_depth.md). There is no use of BC or of a power of the unknown order.

**Application.** Suppose the actual two-terminal receiver is a strict full-star test in the minimum with no additional ordinary exits off its two terminals, and the least terminal price is d. Let \(E_+\) be the nonnegative part of the best signed excess of its true passage intervals. Use the constants \(c_0,c_1\) of [M/leviathan_exposure](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/leviathan_exposure.md) under its stated local inputs. Write \(K_*=\lfloor c_0d/\ln(2d)\rfloor\). If \(E_+\le c_1d/8\), then at least \(c_1d/2\) full internal sites of Q satisfy the following **simultaneously for every non-Q neighbor and its owner Z**, at sufficiently large d for the fixed R:
\[
 \boxed{\quad
       \min_{\varnothing\ne I\subsetneq L_Z}
           \max_{x\in I,\ y\notin I}p_{xy}>K_*,
       \qquad
             \exists x\ne y\ \text{in }L_Z:\ p_{xy}>R d_{xy}.\quad}     \tag{1}
\]
The minimum of maxima here is the V859 convention, different from [the tree threshold](HighRatioDescent.md#1-the-simultaneous-bound). The fraction is independent of R. A complementary bank with signed debt at most \(c_1d/8\) suffices for the excess hypothesis by actual closure. This extends the pure-site exclusion of V859 to arbitrary arity at bounded individual ratios. It is a conclusion about where Q must touch exceptional owners. It does not by itself force a high ratio on the pair of a specified visit.

## 2. A marked count with arbitrary total damage

We give the extension of the signed class estimate needed below. Work at the same true spine. The physical open tests are disjoint except for shared **marked sites**, with edges used in just one test. Each test counts \(z_i\) sites that are marked or low in its open part. It has \(k_i\) actual labels in \(m_i\ge2\) classes. Assume at scale \(D_i\) that all proper prices are at most \(A D_i\), all between different classes at least \(D_i\), and \(k_i\le A D_i\), with A fixed. Then for sufficiently large fixed lower scale \(D_i\ge D_0(A)\),
\[
                         \sum_i m_iD_i\ll_A s+\sum_i z_i.             \tag{2}
\]
The new point is that no individual upper bound on \(z_i/D_i\) is required.

Here are the modifications to [M/radial_label_clusters §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/radial_label_clusters.md#2-a-bounded-depth-search-with-decreasing-thresholds) and [M's frozen form §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_depth.md#2-freezing-the-shared-gates). For each i apply the depth-first partition with its fixed thresholds for A. The purely geometric count gives \(r_i\) retained pieces and \(e_i\) useful disjoint subtrees with
\[
                     r_i\le e_i/10,\qquad m_i\le r_i+M_0 e_i
\]
for a fixed \(M_0\). In the small-class case use \(r_i=0,e_i=1\), the whole test. The scale, upper bound on prices and class separation are the hypotheses of that geometric calculation. No low-site condition is used there. A useful subtree has its own true cut with transverse minimum at least \(D_i/5\), maximum at most \(4A D_i\), and \(O_A(D_i)\) actual names including contacts on its one ancestor path. Its open stars in the test are intact until the original losses. Thus summing its own low and marked sites over the disjoint subtrees costs at most \(z_i\).

Drop a useful subtree only if these latter sites exceed \(\sigma_A D_i\), with \(\sigma_A>0\) sufficiently small for the frozen cut theorem. This loses at most \(z_i/(\sigma_A D_i)\) subtrees. Every remaining one gives a route of value \(\Omega_A(D_i)\) with shared visits frozen. Use the same projection to labels and retained pieces. Each retained piece can cost at most one incident route that is not on a circuit, even **after** the drops, since the original labels are connected on Q. Short tree links within a retained piece cost at most the reserved part of the value. Any nonnegative circuit is impossible by the fixed-visit argument. Averaging even sets therefore gives
\[
              \sum_i(e_i-z_i/(\sigma_A D_i)-r_i)D_i\ll_A s,
\]
proving (2). The marks need not have small degree. A vertex used as a fixed connector in a second test is marked at its other uses so no variable open support intersects it.

## 3. Bounded depth with a total loss allowance

Use the following fixed-depth recursion on genuine open subgraphs and their actual incidences to Q. They have the pair comparisons at R and strict order as in §1. Shared ordinary sites must be marked at every use. Different tests have disjoint edges.

* A leaf may be **any** test with at most b distinct names for fixed b, regardless of its internal structure.
* At a block center form one child at every block vertex, taking that gate with all branches there and its own label incidences. Keep the central block edges separately. At a site center form one child per ordinary component off the site, attaching the site as a gate with just the edges to that component, and treat each direct label incidence as a separate arm. Mark every inherited gate. These are the two splits of M/shared_leviathan_depth.md.
* Require depth at most \(l-1\) only of children with at least two names. A child or test with one name is assigned P zero. All other P values are the actual maximum proper prices.

For fixed b and l suppose also that
\[
                          \sum_i(z_i-z_0)_+\le C s                  \tag{3}
\]
for some fixed \(z_0,C\). The displayed condition permits a test with many losses. At each split it passes to the children with \(z_0+1\) in place of \(z_0\). Indeed after setting aside one gate per child the inherited charges are on disjoint sets within a parent. Charging repeated parent gates to that single additional site per child avoids multiplying a high-degree loss. We claim at any fixed depth
\[
      \sum_{P_i\ge J_0} P_i=O(s),\qquad
      \lim_{J\to\infty}\ \sup\,\frac1s\sum_{P_i\ge J} k_i=0             \tag{4}
\]
with \(J_0\) and all constants depending on the fixed parameters and inputs, independently of n. The sup is over the stated tests in the uniform comparison class.

**Base.** At \(k_i\le b\), the largest minimum-tree edge w is at least \(P_i/(bR)\), by the proper maximum triangle. Its cut has lower price w. Thus for large P either \(1+z_i\gtrsim_{R,b} P_i\), or one frozen crossing has value \(\gtrsim_{R,b}P_i\). Charge the first to \((z_i-z_0)_+\) at a sufficiently large threshold, and sum the second by §1 of LabelExpenditure. This proves the first bound and then the second since the count per test is bounded.

**Induction for the maxima.** Write P for the parent's maximum, \(P_j\) for the child values, and c for the center circumference, zero at a site and two at a bridge. Use [M's stem argument §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_depth.md#3-exposing-one-stem-of-a-child). If \(A_j\) is the maximum over its labels of their individual minimum distances to the gate by a proper arm, each such distance is at least \(A_j-2P_j\). For a chosen label retain an arm test costing \(O(1+P_j+z_j)\) marks and losses, all of whose options are genuine. In detail, the union of the ordinary parts of the child's proper paths has just one joint to the gate-side remainder. Retain that remainder and one access to the label of price at most \(2P_j\). With one label keep the whole arm. This is why many incidences at an omitted old label do not automatically create a loss at every foot in this step.

If \(c\ge\delta P\) at any fixed small \(\delta>0\), use the projection classes of the block. With \(m_i\ge2\) such classes the transverse minima are at least \(c/(2R)\), and \(k_i\le P+1\) by Q distance. Thus (2) yields
\[
                 \sum_{\substack{P_i\ge J_\delta,\ c_i\ge\delta P_i\\
                                    m_i\ge2}}m_iP_i\ll_\delta s .     \tag{5}
\]
Indeed (3) allows absorbing the fixed \(z_0\) per term by raising \(J_\delta\). With one class, all proper paths are in the single child of that projection, and the induction hypothesis pays them. This deals with large c.

Take \(\delta_0>0\) sufficiently small and fixed. For \(c<\delta_0P\), if some \(P_j\ge\delta_0P\), use the first bound of (4) for that child. Otherwise a passage attaining P uses two different children. Retain its two indicated stems and a shortest center connector. Their genuine minimum together is at least \(P/R\), their maximum at most P, and their low plus marked count is \(O(1+\delta_0P+z_i)\). Charge parents with \(z_i\ge\delta_0P\) directly by (3). The remaining tests supply a frozen value at least \(\gamma P/(2R)\) by the connected signed estimate, taking its tolerance first, then \(\delta_0\) sufficiently small. Pay these values with Q. This proves the first bound uniformly. In particular on the collection at any sufficiently high threshold we have \(\sum z_i=O(s)\).

**Induction for the names.** Take \(P\ge J\to\infty\) and fix \(\delta\) small, then \(\zeta>0\) much smaller. Omit from the name count every occurrence belonging to a child with \(P_j\ge\zeta P\), at total cost \(o(s)\) by induction. A remaining child sees at most \(1+\zeta P\) names. When \(c\ge\delta P\), each remaining single-projection class belongs to just one child, and each multiple-projection class has one label. Thus (5) pays \(O_\delta((\zeta+1/J)s)\) names. At a one-class block its only carrying child has already been omitted.

For \(c<\delta P\) put \(\tau=\sqrt\delta\). Among remaining children the labels with \(A_j\le\tau P\) lie in a Q interval of length at most \((2\tau+\delta)P\), by the two approaches and a shortest center link, erasing loops if needed. For deeper children with \(z_j\ge\alpha P\), where \(\alpha>0\) will be fixed after \(\tau\), charge at most
\[
                      O((\zeta+1/J)s/\alpha)
\]
names, using (3) at the child level and taking J large. This is the extra term for a growing loss allowance.

For every other deep child choose a label having a different label in another child, including previously omitted children for that second choice. Such a choice is possible unless the only child with labels already paid the entire parent price. Its arm test has minimum at least \((\tau-2\zeta)P\), maximum at most P by extension to the other label, and low plus marked cost \(O(1+(\alpha+\zeta)P)\). Use signed tolerance \(\gamma\tau/16\), then take \(\alpha,\zeta\) sufficiently small and J large. This gives value at least \(\gamma\tau P/2\). Any two such choices in a parent can be joined by a center path of price at most \(\delta P\). Shared gates are fixed. At the same label this already forces a dyadic. Otherwise the two labels must be farther apart on Q than \(\gamma\tau P/2\), taking \(\delta\) small. All names in this parent lie within Q distance P. There are \(O(1/\tau)\) such children. By the first bound the shallow and these deeper parts together cost \(O((2\tau+\delta+1/J+(\zeta+1/J)/\tau)s)\). Choose \(\delta\) small, then \(\alpha\), then \(\zeta\), finally J. This proves (4). For uniformity, the preceding estimates apply to every sublist above J. A violation as the cutoff diverges would give the contradicted sequence of strict tests. No constant is extracted by assuming the unknown N finite.

## 4. Place a sparse set of cuts at block centers

Apply the actual tree construction in [LabelExpenditure §§2–5](LabelExpenditure.md#2-the-tree-to-retain), with the same fixed R. We spell out the extra structural information we need from its proof.

* In a component with no heavy site the whole test has at most two names. Otherwise use the tree of heavy sites and connector blocks between them. Distinguish the root, the leaves and branching heavy sites and blocks, the sites and connector blocks set aside in §3 there and the gates of branching blocks. There are \(O_R(s)\) of them, including the sum of their degrees **in this tree**. The sum of the label counts on all set-aside connector blocks is \(O_R(s)\).
* Mark as available for a cut all distinguished connector blocks and all connector blocks adjacent to a distinguished heavy site. Their cost, with one unit per block plus its number of heavy gates and its number of distinct names on light subtrees, is \(O_R(s)\). At every other place use the two-gate chains and units from §4 there. Mark cuttable connector blocks at both sides of every large adjacent window and of the end units discarded when bracketing a run. A boundary at a site can be implemented by taking its incident connector block on the side concerned. Taking both such blocks of a site is also allowed. These are bounded-name two-gate blocks, with \(O_R(s)\) boundaries in total.
* For a surviving run of at most two names or at most two units no further cut is needed. In a longer run with at least three names, mark all connector blocks strictly between the two chosen end pieces in §5 there. Their total count is \(O_R(s)\) by the bounded-power payment. Mark also the end connector blocks if those are the end pieces. One monochrome unit at a boundary can have very many repeated occurrences, but carries just one name.

In particular we have a collection of **cuttable block nodes** of weight \(O_R(s)\). After removal of all those nodes the non-special parts of the tree are chains using boundedly many distinct names per part, including the case of an empty stretch. To see that boundary rounding suffices, a change between pieces occurs between a site and a connector block. Marking that block splits the tree there. Remaining runs are contained in single low-name portions. A distinguished site left on its own can have unboundedly many incident side blocks, but each such block has only light child site subtrees.

Take an integer l large in terms of R and \(\epsilon\). At each cuttable block count its index among the cuttable blocks on its root path, including itself. Delete the connector-block pieces of one common residue of this index modulo l, choosing the least total weight. The total is \(O_R(s/l)\). Physically omit the block edges and its light subtrees. Keep each of its **distinct** gates on its own side, allowing that gate a lost star. No edge within the other pieces is changed. The number of original labels at risk is at most the summed number of names on the removed light subtrees. The new ordinary losses cost at most the summed number of gates. A single gate incident to several removed blocks costs at most once. The surviving ordinary components are disjoint. Empty isolated ordinary vertices may be kept with their actual incidences or charged to the same gate losses.

Each root-to-leaf path within one remaining tree part has fewer than l surviving cuttable blocks. The resulting family qualifies for §3 at **fixed** depth \(O(l+1)\) and a fixed bound b on the leaf name count. Here is one implementation. Split first at the topmost distinguished site or cuttable block of the part. A block split can first require a site split at a gate with several continuing branches. The piece on the ancestor side with no further distinguished node is a bounded-name leaf. A single isolated distinguished site splits at that site, then at each incident side block if needed. Its light child site subtrees have at most two names. Continue toward descendants on the other sides, leaving an intervening unmarked chain attached until its next split or as a bounded-name leaf. More explicitly one may root each remaining part at its uppermost heavy site, first splitting at the site if several top cuttable blocks occur below it in different directions. Their paths diverge only at a distinguished site or branching connector block. With no cuttable block between two successive distinguished sites there cannot be two different such sites, by marking the incident blocks. The number of site and block splits on any descent is therefore bounded by a fixed multiple of \(l+1\). Edges and true label incidences are assigned only once, with parent joints restored as marked sites. This justifies the recursion even when the number of light children at a split is unbounded. The exceptional defect, if any, and the lost gates cost at most \(1+O_R(s/l)\) in the initial family.

Choose l so the two initial losses are each below \(\epsilon s/2\), apart from the one original defect. Apply (4) **after** fixing this depth and delete whole remaining components of maximum above a fixed J so that the total number of names they use is at most \(\epsilon s/2\). No ordinary site outside those components loses any further incidence since they were already disconnected off Q. Tests seeing fewer than two labels require no deletion. This proves §1. The order of choices prevents a dependence of the allowed loss fraction on the constants of a depth selected using that same fraction.

## 5. Recovering the pure sites

Keep Q, every original component whose minimum cut maximum is at most \(K_*\), and the retained portions of the remaining moderate owners. The first components have all proper prices at most \(2K_*\) by the maximum triangle. Their minimum cut maximum, not that upper bound, is the cutoff used in M/leviathan_exposure. For large d the fixed J in §4 is smaller than \(K_*\). All components of this modified receiver off Q now pass its cutoff. One with fewer than two contacts has cutoff zero. Its terminal minimum stays d by containment and its maximum signed excess cannot increase. Components disconnected from Q may be dropped.

Write u for the number of full internal Q sites satisfying (1). The modified receiver has low count at most
\[
                          u+2\epsilon(d+1)+4 .
\]
Indeed a full internal Q site has an extra incidence, since Q has no chord. If it was not counted in u it had an incidence to a cheap-cut or a moderate component. The latter can be lost only at one of the paid Q sites. All other ordinary losses, both ends, and the original possible low site are included. Apply the exposure inequality **to the modified physical graph**. It gives \(c_1d\le E_++u+2\epsilon(d+1)+4\). Take \(\epsilon<c_1/16\) and d sufficiently large. This gives (1).

A useful order of quantifiers is to fix the desired positive fraction from the local exposure estimate, then any R, then the pruning depth and the cutoff J, and only then the distance threshold. The proof does not turn membership in a moderate *subgraph* into moderation of its containing owner. It includes the entire original cheap-cut owner or a literal counted-loss subgraph of the originally moderate one.

## 6. Limits

The conclusion rules out charging the positive-density pure frontier **solely** to arbitrarily many contacts of pair-moderate owners. It applies whether the entire owner is near the original bank or is exceptionally large. No unrestricted bound on the prices of visits across deleted connector blocks is proved here. That issue is separate from the price of the newly retained comparison. In particular the argument does not justify summing maxima from several visits to a branching block, or assigning a new signed bank to a high-ratio child with an arbitrarily small minimum. No graph-independent ceiling follows just from this exposure result.

# Transporting a prefix test to the entrance of a tree of rails

1 January 2027 UTC. [The subsequent counter argument](free_depth.md) removes both the path-sum condition and the bound on the number of price groups for finite trees with terminal supplies. This strengthens the terminal case of [tree fan scales](../astra63/tree_fan_scales.md) at every fixed depth. It also applies at arbitrary depth under a condition on sums of rail lengths. The lower bound on the internal logical scale can then refer to the entire true terminal price. We retain the actual folding qualifications of that result. An original pair of labels identified in a comparison is not used as an extra physical connection in the original graph.

## 1. A single short carrier with small extra costs

Let a physical path of at most m steps have different stations at integer positions, with private paths to one exterior label. At each station offer a set of positive prices \(A_i+u_i\), \(u_i\ge0\) a fixed shift. The sum of any two offers plus the positive distance along the path misses dyadics. Let \(b_i\) be an integer cutoff and assume, as \(K\to\infty\),
\[
 \begin{gathered}
        m,\ \min b_i\ \ge K^{20},\qquad b_i\le C K m,\\
       0\le u_i\le C b_i/K,\qquad
                 |A_i\cap[1,b_i]|\ge b_i/2-C b_i/K .                        \tag{1}
 \end{gathered}
\]
Here C is fixed. Assume one of the following on each station, with fixed parameters.

* At every fixed fraction of \(b_i\), in the prefix through that fraction, \(A_i\) has linearly many starts of every fixed consecutive run, uniformly in the corresponding sequences.
* \(b_i=\lfloor(4/3)2^j\rfloor\), or the count test holds also through \(\lfloor\rho b_i\rfloor\), with the **same** absolute loss allowance \(C b_i/K\), for fixed irrational \(0<\rho<1\).

Then there are \(o(m)\) stations. No lower bound on \(b_i/m\) is needed. The first condition applies in particular to genuine ordinary serial arms with \(b_i\) comparable to their maximum and minimum \(o(b_i)\), by [prefix runs](prefix_runs.md). The second condition permits a cutoff arbitrarily far below the maximum with no unit option. It also works for a fixed nondyadic constant in place of \(4/3\).

For proof separate the finitely many types. The part \(b_i=O(m)\) follows from [count fan §3](count_fan.md#3-one-count-at-each-independent-radius) at the shifted cutoffs. Otherwise restrict a putative positive-density list to \(b_i/m\to\infty\). For a fixed large A consider dyadic bands s of \(b_i\) at or above \(Km/A\). Their number is bounded for fixed A. In each apply [short fan](short_fan.md) at \(n=m\) and height comparable to s, or [the finite digit test](digit_bound.md#4-applying-the-finite-estimate-to-the-private-arms) to the one or two counts. The shifts and errors are \(O(m)\), and \(\log^4(2s)=o(m)\). The run supply when required survives these shifts. This costs \(o(m)\) in those bands. In each of the other high bands use [count fan (2)](count_fan.md#1-a-finite-local-estimate), splitting once more for shifted height bands. The total from the first terms there, divided by m, is
\[
               O\left(\sum_{s<Km/A}\frac{s}{Km}
                                    \log^2(2+Km/s)\right)
                          =O((1+\log A)^2/A).
\]
The remaining terms together cost \(O(K\log^3(2Km))=o(m)\), using \(m\ge K^{20}\). Now increase A. These estimates are uniform in each individual finite configuration as K grows, by applying the argument to any contrary sequence.

## 2. Arbitrary depth with controlled path sums

Take a finite rooted tree of physical rails. Rail v is entered at one end and has length at most \(m_v\). At each nonleaf at least \(c m_v\) distinct stations carry child rails attached there by their entrance ends. Different child trees are disjoint off their attachment sites. At every leaf there are at least \(c m_v\) different stations with terminal arms to one exterior label. The arms are private off the label and their stations, and all pairs are licensed in this tree, meaning their prices with tree distance added miss dyadics. We may use any subtrees and just the selected terminal arms. The auxiliary paths inside the tree all use the fixed rail lengths.

For a fixed C suppose on **each downward path** \(\pi\) of rails,
\[
                           \sum_{v\in\pi}m_v\le C\max_{v\in\pi}m_v.         \tag{2}
\]
This includes every fixed depth. Geometrically decreasing or geometrically increasing lengths on branches suffice with no depth bound. Give all leaves' selected arms cutoff data (1) and one of the additional conditions in §1, omitting just the upper bound \(b_i\le C K m_v\) and initially taking shift zero. Let all \(m_v,b_i\ge K^{20}\). Then, for K sufficiently large, from the first entrance there is a single actual route to a terminal arm i with
\[
            b_i>K\max_{v\in\pi_i}m_v,\qquad
            \text{extra length before the arm}\le C b_i/K.                \tag{3}
\]
Here \(\pi_i\) is the route's list of rails. This uses uniform run estimates as in §1 when taking sequences. The proof does not charge a new error at every level.

Indeed at a leaf all but \(o(m_v)\) of its offered arms have \(b_i>K m_v\), by §1. Choose one such arm and keep the prefix from that rail entrance to its station. At the next node each child therefore supplies a single arm with a shift at most \(C b_i/K\) by (2). All comparisons are legitimate by tree privacy, since each child route is confined to its own child. Once again all but \(o(m_v)\) of these arms have \(b_i>K m_v\). Choose one. The maximum statement in (3) propagates by taking the larger of this m and the previous maximum, and (2) restores the **same** shift bound. Bottom-up induction proves (3). For a uniformity check, a failed first induction step anywhere in a sequence of arbitrarily deep trees would give one rail with at least \(c m_v\) contrary data for §1. No union bound over the number of nodes or levels occurs.

## 3. Effect in the folded systems

Use the hypotheses on the common physical rail X, the bounded set T of real receivers, the original private components and their trees in [tree fan scales §§1–2](../astra63/tree_fan_scales.md#1-statement). Suppose (2) holds uniformly, including after any permitted pruning. There are \(\Omega(M)\) different roots on X of length \(O(M)\), terminal arms at leaves have true maximum \(p_i\ge c m_v\), all rail parameters diverge uniformly, and \(B=\max b_W=o(M)\). Use the [simultaneous fold](../astra63/folded_receiver_clusters.md#3-application-to-whole-private-ws-not-just-the-tested-arms) on X intervals of length at most \(L=\lceil\sqrt{M(B+1)}\rceil\), losing only \(o(M)\) roots. In each such interval, the resulting pair test applies with one common exterior label and arms of price at most B, even for the three-contact exits by the union-menu check there.

There cannot be \(\Omega(M)\) roots with pruned trees still of this form and a fixed positive branching and terminal fraction, such that every retained terminal arm passes
\[
              |A_i\cap[1,b_i]|\ge b_i/2-o(b_i),
                         \qquad \lambda p_i\le b_i\le p_i                 \tag{4}
\]
for fixed \(0<\lambda\le1\). The menus in (4) are those of the full genuine arm in the individual comparison when folded. Its true minimum is \(o(p_i)\) on the relevant arms after the width pruning below. More generally the assertion holds for any retained trees to which the run or the alternative tests of §1 apply, with uniformly diverging cutoffs and vanishing fractional errors. Indeed choose K tending to infinity sufficiently slowly. Each root then supplies just one path as in (3). On each L-bin of X these paths are private off the common folded label, with heights at most \(B+O(B/K)=O(L)\). The added prefix costs keep the count at half up to little-oh. [The simultaneous radius estimate](count_fan.md#3-one-count-at-each-independent-radius) gives \(o(L)\) starts uniformly, also on a final short bin by enlarging its coordinate word. Summing gives \(o(M)\) roots, impossible.

Here are two precise ways to ensure the run input. On the width-pruned arms \(w_i=o(D_i)\) from [tree fan scales §3](../astra63/tree_fan_scales.md#3-aggregation-and-real-volume), with \(D_i\le 2p_i+O(1)\), one has \(d_i=o(p_i)\) by [signed pricing](../astra63/signed_global_tradeoff.md#4-closing-the-terms), since \(E_i^+\le w_i\). For the statement with arbitrary terminals satisfying (4) one can also prune bottom-up, including at unbounded depth, **before** using (4). At a leaf only \(o(m_v)\) of its \(p_i\ge c m_v\) can have \(E_i\ge\epsilon p_i\) for any fixed \(\epsilon>0\). Two such arms at distance less than \(\epsilon c m_v\) give a dyadic by their two positive intervals. Thus after deleting a vanishing fraction uniformly per leaf one has \(E_i^+=o(p_i)\) there. Apply the same signed inequality and [prefix runs](prefix_runs.md) at genuine maxima. The number of the terminal's logical slots in the original graph plays no role.

## 4. Descending failures at a fixed depth

Use the **fixed-depth** alternative of [receiver rail towers §1](../astra63/receiver_rail_towers.md#1-alternative-at-every-fixed-depth) before pruning by leaf volume. The following careful conclusion uses a pruning by **child counts**, in place of assigning small volume to an arbitrarily large family of short leaves. We give the precise pruning below so volume and counts do not have to agree.

At any fixed depth one may keep \(\Omega(M)\) roots and a fixed positive fraction of the children at each kept nonleaf, such that on each kept leaf a fixed positive fraction of its \(m_v\) stations satisfy
\[
      w_i=o(p_i),\quad D_i\asymp p_i,\quad
      |A_i\cap[1,t]|<(1/2-\eta)t
                         \quad(\lambda p_i\le t\le p_i)                  \tag{5}
\]
with fixed \(\eta>0\) depending also on \(\lambda\). D counts internal bare circumference as in that proof. The physical open parts are disjoint across these stations.

To justify the width pruning with the required child counts, one must control a linear family of leaves even if it is not a positive fraction of their total length. For a fixed tolerance \(\xi>0\), a terminal width at least \(\xi p_i\) cannot occur on a tree all of whose leaves have \(\Omega(m_v)\) such arms, with fixed branching and \(\Omega(M)\) such roots. In fact apply the packing argument of [tree fan scales §§2–3](../astra63/tree_fan_scales.md#2-forest-packing) **to that restricted forest itself**. Here \(D_i\le 2p_i+O(1)\), so \(w_i\ge c_\xi(w_i+D_i)\). When necessary the [individual scale lower bound](../astra63/fan_internal_scale.md#1-statement) retains a fixed linear number on each leaf. The same forest calculation works on this pruned forest. This proves the exclusion for each fixed width tolerance, without a uniform bound on subforest orders. For (4) the exclusion follows from §3. By diagonalization we may take the width cutoff tending to zero and the count tolerance a sufficiently small fixed positive number, as specified next.

Start with all the terminal stations of the specified high type. Test whether there is a subtree on a fixed fraction of roots with some fixed fractional branching and terminal counts (say half the original requirements), every retained arm meeting the lower count in (4) at tolerance \(\eta\). By §3 and a contrary diagonal, some fixed \(\eta>0\) excludes such subtrees. Color terminals passing or failing that threshold. A rooted tree with at least \(c m_v\) children or terminals has a monochromatic rooted subtree retaining at least half the requirement at each node: color a leaf by a majority of its stations and each parent by a majority of child colors. If at least half of all roots are colored passing, this gives the excluded subtree. Hence there is a forest of failing arms on a fixed positive fraction of roots. Repeat on this forest with the width dichotomy, keeping another half at each node. For any fixed \(\xi>0\) the wide-only subforest is excluded as above. Thus \(\xi\) can tend slowly to zero. Both majority arguments use the **number** of eligible children at that node, with no factor depending on the number of later generations. This reasoning in fact works at arbitrary depth under (2).

Finally (5) at \(t=p_i\) and [the signed absolute count](signed_half.md#1-statement) give \(D_i\gtrsim p_i\), since logical circumference is at most an absolute multiple of D by [minimum pricing](../astra63/cardinality_prices.md). The reverse inequality was already noted. Each selected raw attaining D has logical circumference comparable to \(p_i\), width at most \(w_i\), and unbounded internal order relative to \(p_i\) by [the superlinear degree theorem](../astra63/repeated_receiver_degree.md). The resulting leaf cost is \(\omega(\sum_i p_i)\) in disjoint real open sites, with the sum over retained stations. No factor of a physical height is charged to two visits at a folded label.

The other, unbounded-depth branch without terminals is unresolved. The earlier proof above alone does not exclude trees in which the length sum along some path divided by its largest rail grows without bound unless other data supply a uniform shift control.

## 5. A bounded number of price groups instead of (2)

The assertions in §§2–4 about transporting a tested price from each tree and forcing (5) have another version at **arbitrary depth**. No bound on the sum of rail lengths is required. On a tree suppose the tested cutoff heights are in at most k groups with largest-to-smallest ratio at most C within each, for fixed k,C. The group ranges can differ from one root to the next, and there is no bound on their relative separation. In (5) it suffices to assume this on the true terminal maxima, since a chosen cutoff is between \(\lambda p_i\) and \(p_i\). In (3) we now assert only the extra-length bound with coefficient one.

By a majority or largest-class coloring up from the terminal stations, keep the subtree of a single group with at least \(c m_v/k\) children or stations at every kept rail. The surviving groups need not be the same at different roots. Write b for the smallest retained height on this tree. Call a rail successful if from its entrance one can reach a retained terminal arm i, following descendant rails, at extra length at most \(b_i/K\). The terminal price is paid separately. Suppose some root fails. Choose an unsuccessful rail with all proper descendants successful, restricting to its subtree.

Start at its entrance. At every rail go to the **last** of its retained stations in path order and follow that child. At the last rail finish at its last retained station. The resulting path has length l greater than \(b/K\) by failure. Because each followed rail has at least \(c m_v/k\) different retained positions and length at most \(m_v\), this path has \(\Omega(l)\) earlier stations altogether. Here station counts at joints may be omitted if desired, costing at most two per traversed rail against uniform \(m_v\to\infty\). At each earlier station off the selected child choose a successful descendant witness, or its own terminal offer if at a leaf. Its shift is at most \(b_i/K\). All these witnesses use disjoint branches off the single path. All heights are at most \(Cb<C K l\). Also \(l\gtrsim m_v\ge K^{20}\) at the starting rail. One may take the initial lower thresholds \(K^{21}\) instead of \(K^{20}\), or enlarge the length parameter in §1 by a fixed factor. Thus §1 contradicts the number of stations. This proves success at every root. The comparison on X and the subsequent pruning and width argument are unchanged.

At bounded depth there is also a sufficient condition using positive mass at comparable heights per tree. From each rail choose a retained child or terminal station uniformly, independently after each arrival. At **bounded** depth, fixed mass in a group suffices by pruning from the leaves with a fixed tolerance depending on the depth. At unbounded depth this last sampling hypothesis alone is not used. What suffices there is the stated bounded group cover or a subtree with a common group and a fixed proportion at every node.

Thus an escape from just these two earlier versions must permit unboundedly many separated price groups and unbounded ratios of path sums to individual rail sizes on the relevant trees. These are necessary alternatives in the terminal branch, not a derivation of either property on every possible choice of arms.

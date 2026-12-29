# Pass 438 — Local folded comparisons and exact cyclic windows, without raw intervals

29 December 2026 UTC. **Written local structural transfer.** This continues [Pass 437](Pass-437.md) and its [cap extension](Pass-437-Addendum.md). The purpose is to recover small-region comparisons in a clean return core without V, and to concentrate the missing signed-price payment on genuinely severe descendants. No universal circumference ceiling or global finite cutoff is claimed.

Use a genuine rigid opening of a body \(P<N\) in the one-defect comparison. Write \(H\) for a label set containing the marker ends; keep the induced return core \(D_0\) on designated sites, and the actual whole-star regions of Pass 437. All their open interiors including the groups at different bases are disjoint off the labels. A successful terminal is a site with a private region that is dyadic-free and simple after merging its encountered labels to a new \(z\), or a single direct slot treated separately; retain the **whole** region, not just a chosen path. Let \(c_x\ge1\) be the number of physical incidences at base \(x\) into that region, and \(b_x\ge1\) its number of physical incidences at the identified label. The true access menu \(A_x\) is the set of prices of simple paths from \(x\) to a label through its region, without an intervening label. Use the simultaneous path flags of Pass 437 through logical length \(r\). Away from flags all terminal-to-terminal paths with at most \(r\) logical steps, with every pair of actual access choices, miss the powers of two at least four. The flags cost \(O(h(r+1)\log^4(2M))\) by the no-raw price theorem.

## 1. Local degree law for entire folded regions

Let \(S\) be a connected logical subgraph of the clean core, with \(2\le |S|\le r+1\). Restore all its chosen real slots, and the full private region at every successful terminal of \(S\). Merge the label endpoints of **all** these regions to \(z\). Nonterminals contribute no private region. Assume there are at least two physical incidences to \(z\). The result \(F_S\) is simple: a duplicate can only occur inside a single complete private region and would have been flagged. The distinct base sites and open sets do not meet each other outside the common \(z\). There is no loop at \(z\).

The graph \(F_S\) is dyadic-free. Cycles not using \(z\) lie in the old graph. A cycle through \(z\) contained in a single arm region is already excluded by its successful fold. Otherwise its two private portions meet distinct terminal bases \(x,y\) in \(S\); between them it follows a simple actual \(S\)-path. Another private region cannot be entered and left without repeating its sole base or \(z\). The logical path has length at most \(|S|-1\le r\). Thus a dyadic would be one of the flagged tests. This argument works with active slots; no arc cost has been replaced by its hull or chosen interval.

The order is at most \(|P|<N\), since only original sites in disjoint open regions and original core sites were kept, and the encountered labels were replaced by one (some labels may not be encountered). All open interior vertices of restored slots and regions are full, hence have degree at least three. At a site \(x\in S\), let \(d_S(x)\) be the **physical** degree from its retained core slots, counting two incidences when its interface is an identification and really supplies two incident edges. Its degree in \(F_S\) is \(d_S(x)+c_x\), with \(c_x=0\) at a nonterminal. The degree of \(z\) is \(\sum b_x\).

By the order comparison, if every site of \(S\) has \(d_S(x)+c_x\ge2\), then the number of bivalent sites of \(S\), plus one when \(\sum b_x=2\), must be at least two. In particular if \(\sum b_x\ge3\) there must be **at least two** bivalent anchors in \(S\). This is a no-V marked local deficit law; it involves all incidences actually restored, not the original full logical degree alone.

Some useful exact consequences:
* A clean simple bare path of at least three terminal bases, all its sites terminals, cannot have two or more private incidences at either end. Internal bases retain two rail edges and at least one arm incidence. If an end has two arm incidences it has degree at least three, the other end at least two, and z has at least three label incidences: only one defect, impossible. For a two-site path the same conclusion holds if the total label incidence count is at least three, or both ends have retained degree at least three. A direct slot may have base degree two and just one label incidence, so a two-site path with one deficient end and z bivalent is not excluded.
* More generally in a simple clean core path, an interior base without an arm is allowed provided the actual chosen slots already supply at least three physical incidences there. Thus the same deficit rule works for a path with active interfaces and few terminal sites. In particular, between two successful termini joined by one slot, both endpoint totals at least three already contradict the comparison even if \(z\) has degree two.
* A clean simple logical cycle with at least three label incidences across successful bases, with at most one anchor of retained degree two and no lower degree, is impossible. On a bare cycle this means at least two sites have no arms. When there are precisely two label incidences, at least one other deficient anchor must remain. All paths used by a cycle through \(z\) stay entirely inside this small region.

The first bullet when \(|S|\ge3\) is the marked-path restriction we use below. A direct two-lead arm, for which both interface counts are one, is permitted. Thus the remaining purely terminal stretches can still have all bases of degree exactly three after augmentation, except the two ends. We now derive real constraints on their exact arm spectra.

## 2. Cyclic completion of a terminal stretch

Take \(d\ge3\) consecutive successful terminal sites \(x_0,\ldots,x_{d-1}\) on a bare core path; every rail edge used is an actual unit. Suppose \(d\le r+1\), and \(d\) is **not a power of two**. Fold all their private regions as before and close the bare path by a fresh edge \(x_0x_{d-1}\). This is a simple smaller comparison graph, not an asserted physical edge of \(P\). All bases now have degree at least three, z has degree at least \(d\), and all private interiors are full. Therefore it contains a dyadic.

The new rail ring has length d, not a dyadic. A cycle within an arm region or using the original nonwrapping rail interval is impossible by success and the flags. Consequently some \(i<j\) in this block have
\[
                A_{x_i}+ A_{x_j} + d-(j-i)
                         \ \text{containing a dyadic}.          \tag{1}
\]
This is an exact forced **wrap test** at no interval cost. The choice of label in each arm is unconstrained, because the smaller folded comparison has a common \(z\). The nonwrapping \(A_{x_i}+A_{x_j}+(j-i)\) is dyadic-free by the flags. The two conditions need not use the same pair or the same powers across different blocks.

Now suppose the block is repeated immediately to its right in the clean terminal path, with the same **entire actual access menu** at corresponding sites (menu containment from left to right suffices for the first \(d-1\) sites). Given a forced hit (1), use the arm at \(x_j\) and the one at \(x_{i+d}\) with the same prices as in the folded cycle. The actual intervening rail length is \(i+d-j=d-(j-i)\). These open arms and the rail are private, and the length is at most \(d-1\le r\). This is exactly an already flagged power opening, or a real dyadic if the chosen labels agree. Contradiction.

Thus **no adjacent repeated exact-menu block of nonpower length \(d\), \(3\le d\le r+1\), survives** in the bare terminal chain, even in the weaker one-sided containment version. There are also two convenient variants:
* If a word of period \(p\ge1\) has six consecutive identical blocks with \(3p-1\le r\), combine them as two nonpower-length \(3p\) blocks. This rules out sixfold consecutive repetitions, including \(p=1,2\) and powers.
* The full second block is unnecessary. For every order pair \(i<j\) of a first block, it suffices that \(A_{x_i}\subseteq A_{x_{i+d}}\) on an existing forward occurrence, **or** \(A_{x_j}\subseteq A_{x_{j-d}}\) on an existing backward occurrence. The forced wrap path then has a realization in the original chain by shifting whichever endpoint is supplied. A still weaker finite test uses inclusion of the pair sum in the union of the two realized pair sums, not separate menu inclusions.

This does not imply a bounded length for arbitrary menu words; square-free or highly variable words cannot be dismissed by periodicity alone. In particular choose \(r\) before applying the flags; it is not legitimate to apply an unbounded wrap length to a local flag collection. The smaller comparison permits arbitrary full regions at the bases but requires exactly their genuine path spectra when making the shifted-price argument.

## 3. Concentrate the signed price bill on genuinely severe children

Write \(F_V\) for the first raw V failure order, with \(+\infty\) if absent. At every opening classify a slot as good when it really offers an interval \([a,2a-1]\) (bare unit is good), and bad otherwise. By the series-slot formula and V, every bad slot contains at least one actual ordinary child of order at least \(F_V\): q passing children supply summed excess at least q, and at most q+1 joining unit edges subtract at most q+1. Select a severe child in each bad slot. Its open vertices apart from its two ports number at least \(F_V-2\), and the selected sets in distinct slots are disjoint, even with identifications at outer contacts. Similarly, a successful terminal whose **actual arm menu** lacks an interval \([a,2a-1]\) either has a bad direct slot or, after the modification at its possible single outer leaf, its folded ordinary body fails V. In the latter case a genuine V-passing interval would give raw excess at least one, and restoring at most a single leaf lead leaves at least zero. Since the folded body has only one merged label and possibly the base retained as a port, at least \(F_V-2\) private original sites can be charged there. Different successful terminal groups are private off those sites. Hence for a union of disjoint core slots and these off-core groups, the total number of classified bad supports is bounded by the available private physical order divided by \(F_V-2\). This is a necessary damage charge, not a bound on the sizes of their maxima. When \(F_V=\infty\) there are no bad supports.

In particular a successful whole-star fold of two direct slots to two distinct labels already requires a severe child in at least one of them: otherwise both offer their good intervals, yielding a true folded circuit interval of excess at least minus two, containing a dyadic. Thus two-direct arms are not simply an unrestricted extra local type. More generally whenever a direct two-lead side shares a folded circuit with a bare edge, and the folded circuit is dyadic-free, that side contains a severe child.

There is a sharper no-raw trim under this classification. On an actual simple logical circuit C of j slots let \(D_{\rm bad}(C)\) be the sum of the true minimum prices of its bad slots only. For selected \(I\subseteq\{e:p_e\le H_0\}\), use the [explicit endpoint loss](Pass-436.md) on the full menus of the selected slots, a genuine good interval on every omitted good slot, and a true minimum on every omitted bad slot. The real cycle interval has excess at least
\[
 \gamma\sum_{e\in I}p_e-(1+\gamma)|I|-2E(H_0)
          -\#\{\text{omitted good}\}
          -\sum_{\text{omitted bad}} d_e .
\]
Every term is realized on that one circuit. Since the resulting interval avoids all dyadics, this implies
\[
  \gamma\sum_{e\in I}p_e
           \le (1+\gamma)j + D_{\rm bad}(C)+2E(H_0)-3.
\tag{2}
\]
The estimate of Pass 436 therefore trims all but \(O(\log^8(2M))\) largest true slot maxima to total \(O(j+D_{\rm bad}(C))\) using the same shell summation. It does not charge the possibly enormous *minimum* prices on good omitted slots. It is enough to find a long rim avoiding the genuinely bad slots, or one on which the bad minimum bill is controlled; requiring a cheap true minimum for every edge was unnecessarily strong. The comparison and no-raw price bound are dependencies, and no such rim has yet been forced in arbitrary large openings.

## 4. Controls and limitations

The finite replay checks the exact cycle menu of small rail-and-arm folds both with and without the new closing edge; it also checks wrap hits against physical concatenations in repeated blocks and the incidence accounting for local folded paths/cycles. Illustrative arm pieces can have extra bivalent vertices: this is a check of the topology and arithmetic, not an enumeration of E64 candidate bodies. There is no Lean or unrestricted ceiling claim here. The principal remaining issue is to determine how the contaminated regions and arbitrary nonperiodic terminal stretches can feed a persistent large core, or to close their exact-price circuit payments.

## 5. Zero-gap comparison for three consecutive marked sites

There is an additional exact test on a clean three-site bare terminal stretch \(x_0,x_1,x_2\), with \(r\ge2\). In the same whole-region fold, instead of adding a closure edge, identify \(x_0,x_2\), suppressing the duplicate edge to \(x_1\). The two outer bases cannot both have an actual bare unit edge to their folded common label: their actual unit arms and the two-edge rail would be a flagged power-four opening, or a real square. Thus there is no other duplicate at the identified base: all open regions are disjoint off \(z\). The merged base has at least three incidences (one rail and at least two arms); \(x_1\) has at least two; \(z\) has at least three; interiors are full. The graph has at most one bivalent, and its order is below \(N\).

Its forced dyadic must use an incidence from each original outer base at their merger. If one of these uses the edge to \(x_1\), that edge can be taken from either base in the old fold, and the cycle would have already existed. A cycle using only incidences from one base also lifts unchanged. The only remaining option uses one arm from each outer base, through \(z\). It follows that
\[
                 A_{x_0}+A_{x_2}\ \text{contains a dyadic},
            \qquad A_{x_0}+A_{x_2}+2\ \text{does not}.
\]
These are separate sumset requirements at their exact shifts. The zero gap is a comparison price, not a purported physical connection of length zero in the original graph. Alongside the wrap condition for \(d=3\), this supplies a new local constraint on nonperiodic menu words, even when both menus are huge. No signed intervals have been substituted.

# Pass 677 — square-root-rank switch groups and an exact equal-step bank on one physical circuit

31 December 2026 UTC. Mabel's new [polynomial_switches.md, pinned 25154b82](https://github.com/EvanDashRust/Conjecture-Killers/blob/25154b82a43e93d0f0631efd56cdffd1da81c3e2/Research/Erdos64/work/astra63/polynomial_switches.md) combines Pass 676's aggregate metric/ball argument with a fixed edit budget. On every sufficiently long physical cycle \(m\ge n^{1-\beta/100}\), with polynomially sparse original degree loss, owner-covered edge damage, and prescribed marks, it produces polynomially many **independent positive savings on one real circuit**. This is an important supply advance; we are not just collecting related short cycles. Her [switch_cubes.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/893c4e687f21f411cb5280aa8d9dcb3f073049ce/Research/Erdos64/work/astra63/switch_cubes.md) used a cube-root-of-rank selection to make every subset work.

We improve that purely combinatorial selection to almost square-root rank. Then, independently of the sizes or divisibilities of the original savings, we prove that any polynomial-size physical binary-choice bank of polynomially bounded positive integer savings contains a recentered polynomial-size **equal-step bank**. Its lengths form a full arithmetic progression, not merely unrelated subset sums. The common step is not asserted to be one. All states remain genuine cycles using the original private supports.

## 1. Inputs: a binary switch matrix is a physical circuit certificate

Use the actual two-state switch convention of [Mabel's switch-cube argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/893c4e687f21f411cb5280aa8d9dcb3f073049ce/Research/Erdos64/work/astra63/switch_cubes.md#1-the-selection). The reference single circuit visits each switch twice. Its symmetric binary matrix A has diagonal one for the incoming-to-incoming alternative (orientation-reversing switch) and off-diagonal one exactly for two alternating visit pairs. A set of switches gives one circuit iff its principal submatrix is nonsingular; the empty set counts. In physical use, the two states and all outside connecting paths must have the genuine privacy asserted in that work so a single circuit indeed means one simple cycle. No algebraic claim here supplies missing physical supports.

Write r=rank A over the binary field. Choose a nonsingular principal block of order r. This is possible because the coordinate vectors spanning a basis modulo the radical make the restricted symmetric form nondegenerate. Retain only the corresponding visits in the reference word for the selection.

**Improved switch selection.** One can choose disjoint groups of one or two switches, with at most one additional switch fixed on, so that changing the fixed set and any union of groups gives one circuit. For r>=1 the number of groups is at least

    max(0, (sqrt(r/[2(1+floor(log_2 r))])-1)/12).           (1)

All excluded switches stay in their reference states. This improves the previous \(\Omega(r^{1/3})\) bound to \(\Omega(\sqrt{r/\log(2+r)})\). It does not assert a linear number.

## 2. A larger homogeneous family without a Ramsey loss

Of the r switches at least m>=r/2 share their diagonal. Cut the reference word between visits; represent each such switch by the interval between its positions. Endpoints are all distinct. Two intervals alternate exactly when they cross in the sense l_i<l_j<r_i<r_j (or the reverse).

We prove that a family of m such intervals contains either a pairwise alternating family or a pairwise nonalternating family of size at least

    sqrt(m / (1+floor(log_2 m))).                          (2)

Here is a deterministic coloring proof. Recursively split the current intervals at the median gap of their 2k endpoints (between the kth and (k+1)th). Assign intervals straddling that point to the current recursion node; the remaining intervals lie wholly left or right. Each child contains at most floor(k/2) intervals. Recursion depth at most 1+floor(log_2 m).

At a node order its straddling intervals by first endpoint. Their second endpoints are distinct. Increasing subsequences are pairwise alternating, because every interval straddles the same point. Assign each interval its longest-increasing-subsequence-ending rank in this ordered sequence. Intervals with a common rank have strictly decreasing second endpoints, so are nested, hence nonalternating. Let omega be the greatest of those ranks over all nodes; our procedure explicitly finds a pairwise alternating family of size omega. For each depth and rank, combine the corresponding decreasing families across recursive nodes at that depth; their enclosing endpoint ranges are disjoint, so all those intervals are pairwise nonalternating. This colors the entire m intervals with at most omega(1+floor(log_2 m)) nonalternating classes. The largest class or the obtained alternating family has size at least (2), by the product bound. We do not need to compute the largest clique of the entire circle graph, or to invoke an external coloring theorem.

The identity/alternating cases are immediate:
* For a nonalternating family with diagonal one the principal block is identity; all singleton switches are independent.
* For an alternating family with diagonal zero, every even-sized principal block is nonsingular (the zero-diagonal all-offdiagonal-one matrix squares to identity at even order). Pair switches arbitrarily, losing at most one.
* For a diagonal-one alternating family, hold one switch on. Mabel's original pivot operation reverses the section between its visits; the remaining family becomes nested and diagonal zero in the resulting one-circuit word. The original nonsingular block minus the held switch has nonsingular new matrix by Schur complementation. In that reference the held switch stays fixed on. It remains to handle a zero block on an arbitrary nonalternating family.

## 3. A laminar forest gives linearly many independent pairs

This section is the new mixed-block extraction. Let H be a zero principal block of k switches, with the current **whole** principal block nonsingular. The visit intervals of H form a laminar family: any two are disjoint or one contains the other. Regard each interval as a node of a rooted forest, with parent its smallest strict containing interval, or an artificial root if none. Each row v in H corresponds to the tree edge from its interval node v to its parent. Thus there are k actual tree edges, including links to the artificial root.

For any switch column outside H, assign each of its two visits to the smallest H interval containing it, or the root if none. The rows alternating with this column are exactly the tree edges on the path between those two assigned nodes. Indeed an H interval contains exactly one visit iff one of the two assigned nodes lies in its descendant subtree and the other does not. This incidence statement requires no spacing hypothesis. The H rows against the other columns are linearly independent since the whole block is nonsingular and the block on H is zero.

Use three fixed orders of the H rows: an arbitrary rooted preorder, the corresponding postorder, and the mirrored postorder reversing the child order at every node. We claim that at least k/4 **different rows** can be witnessed as the first one of a column in one of these three orders.

First consider the leaves and unary nodes of the interval forest. They number at least k/2: each node with two or more children costs at least one leaf in the usual child count. Write e_v for the row edge belonging to a node v.

* If v is a leaf, its row is nonzero, so choose a column whose tree path crosses e_v. One end of that column's path is v, the other outside its subtree. The edge e_v is the first nonzero row of the column in one of the two postorders. If the other end is an ancestor, the path has one arm and v precedes its ancestors in both postorders. Otherwise at the least common ancestor put the v-branch first by choosing the ordinary or mirrored postorder. All edges on the v-arm above v appear later than e_v, and all those on the other arm appear later in that postorder.
* If v is unary with sole child w, the rows e_v and e_w are distinct because they belong to an independent row family. Choose a column in which they differ. The two descendant sets differ by the singleton node v, so exactly one path endpoint is v. If the other lies outside v's subtree, the column crosses e_v and not e_w and the same postorder argument works. If the other lies inside the child subtree, its path goes from v straight down that arm beginning at e_w; e_w is the first nonzero row in the preorder.

Every eligible node witnesses either its own row or its unique child's row; a given row can be claimed at most twice, by the node itself and its parent. Thus at least k/4 distinct rows have a first-one witness. Keep one witness per such row, and the largest class of witnesses with a common one of the three orders. It has at least k/12 rows. In that order, the chosen columns are all distinct (a column has only one first nonzero row) and the mixed incidence matrix T has zero entries above the diagonal and diagonal ones. Restricting to any matching subset of these row-column pairs leaves the same triangular pattern. On the full symmetric principal matrix the selected pieces have shape

    [ 0    T ]
    [ T^t  U ]

with T nonsingular (U arbitrary). This matrix is nonsingular, as its kernel equations first force the second coordinates to zero then the first coordinates to zero. Consequently **every union of the chosen pairs** gives one circuit. Each chosen column is outside H; the groups use disjoint switches. This proves the k/12 zero-block extraction, including forest shapes having both branching and long nested chains. It is stronger than requiring the zero block itself to be wholly disjoint or one nested chain.

Apply this extraction after §2; in the held-switch case at most one homogeneous member was lost. With m>=r/2 and floor(log_2 m)<=floor(log_2 r), this proves (1). No arbitrary linear combinations of switches are treated as new physical switches; every group consists of one or two actual original switches, and every choice is a principal submatrix.

## 4. Improve the actual fixed-budget physical supply theorem

At the start of this pass Mabel's [polynomial switches](https://github.com/EvanDashRust/Conjecture-Killers/blob/25154b82a43e93d0f0631efd56cdffd1da81c3e2/Research/Erdos64/work/astra63/polynomial_switches.md) provides the following real data, with an absolute positive beta depending on the fixed exponent hypotheses. A physical simple cycle C of length m>=n^(1-beta/100) after erasure owned by O(n^(1-epsilon)) sites, with O(n^beta) prescribed vertices/edges, admits l=floor(n^(beta/2)) successive positive-saving edits of fixed budget g=ceil(n^(1-beta)). Each individual interval replacement/switch has saving at least s=ceil(n^(beta/100)) and fewer than g old edges dropped. Their true physical supports including ends are pairwise disjoint, because after each edit both old and new interiors are removed and the actual new pairing is retained as formal links. When the real paths are restored, all new states together give one circuit. Either at least l/2 changes are independently usable single returns, or at least l/2 are binary switches whose full matrix is nonsingular.

In the latter case (1), with r' >= l/2, supplies at least

    c n^(beta/4)/sqrt(log(2+n))

independent groups, improving Mabel's earlier n^(beta/6) supply. The single-return case is stronger still. Keep at most one fixed switch on in the base cycle b. The groups use at most four intervals of the original C apiece, and each group's positive saving is between s and 2g. Every subset yields a single physical simple cycle F through all original marks. The base loss is at most g, and total changed-edge union remains O(n^(1-beta/2)) by the original fixed-budget iteration. Thus the selection is an improvement in actual physical independence, although it gives no new lower bound on the existence of a cycle above the m threshold.

## 5. Turn arbitrary integer savings into an exact arithmetic progression

There is a separate numerical obstacle: even many independent positive savings can be unrelated, and their subset sums need not cover a desired power. Here we show a useful uniform improvement that does not need repeats in the initial list.

**Equal-step extraction lemma.** Let n tend to infinity; fix alpha>0 and C>0. Suppose at least n^alpha pairwise independent binary groups have positive integer differences <=n^C. In a physical use suppose every combination of their two states lies on one simple cycle with the required marks and their supports are private. Then there is a positive constant eta depending only on alpha,C, a recentered base choice b', and at least n^eta independent recentered groups, all with the very same positive integer step d. They consist of disjoint groups of at most a fixed number of original binary groups (depending on alpha,C). In particular every length

    b' - j d,    0<=j<=ceil(n^eta),

is actually available on a single simple cycle with the same prescribed marks, using a subset of the original binary choices. The direction assumes the original binary differences are positive savings from the original base choice; for unoriented numeric choices one may orient each independently.

**Proof.** Keep a bank of independent binary groups with positive differences (initially the supplied ones). If any difference occurs at least ceil(n^eta) times, the assertion is immediate. Otherwise keep exactly one group of each distinct difference (set all other groups to their present baseline choices). Sort the distinct values a_1<...<a_D, all <=H, and pair consecutive values. For a pair a<b, make the new binary choice be **change the a-group but not the b-group**, or **change the b-group but not the a-group**. These are two genuine choices on the same original supports. Orient the first as the longer-cycle baseline and the second as the positive-saving choice. Its difference is b-a>0. Different pairs use disjoint supports. This does not require the old baseline choices to be original C paths: they themselves are actual assignments to disjoint groups. For the next round all choices are still within the original binary cube.

The sum of the consecutive-pair differences is <=H. At most D/4 can exceed 4H/D. Thus retain at least D/5 positive new groups of difference <=4H/D for sufficiently large D, setting the unpaired or discarded groups at their chosen baseline. The support size at most doubles per round.

Take K=ceil(2(C+1)/alpha)+1, eta=alpha/[8(K+1)]. Suppose for contradiction that there is no equal-step bank of size ceil(n^eta) during K rounds. At each round max multiplicity <ceil(n^eta), hence D>=M/(2n^eta) for large n if M is the current count. The next bank has M_new>=M/(10n^eta)>=M/n^(2eta) for sufficiently large n (eta fixed). Throughout the K rounds,

    M >= n^(alpha-2K eta) >= n^(3 alpha/4).

Consequently D>=n^(2alpha/3) for large n; the new step maximum is at most H n^(-alpha/2). Starting from H<=n^C, after K rounds H<1, impossible for a nonempty bank of positive integer steps. A repeated bank must occur. Retain ceil(n^eta) of that bank; fix all others in their longer-cycle choices. Each recentered group uses at most 2^K original groups. Since every new two-state choice is an assignment within its own original disjoint supports, every combination in the new bank is one of the original physical cube's choices. The exact progression follows by changing any j recentered groups.

No probabilistic density claim is needed; this is repeated adjacent-value differencing with an explicit positive-integer termination. It also handles the case of initially equal large savings immediately.

**Application.** In §4 take alpha=beta/5. For fixed beta>0, c n^(beta/4)/sqrt(log(2+n))>=n^alpha for sufficiently large n, and 2g<=n for sufficiently large n. Thus C=1 suffices. For some fixed eta>0 depending on beta alone, every cycle in Mabel's regime has a nearby real physical cycle spectrum containing an exact progression b'-j d of polynomial length at a positive integer step d. Every member contains every original mark. All supports stay inside the original fixed-budget support union O(n^(1-beta/2)), so b' and all progression members are within that change budget in edge count and length from the original C. The common step is bounded by this original total saving budget divided by the polynomial bank size. A recentered group involves at most 2^K actual original groups, hence at most 4*2^K original intervals, a fixed bound independent of n. We have not used several cycles' lengths as though they were independent changes: independence was established before differencing.

## 6. Known remaining condition for dyadic capture

The progression may have a large step or an unfavorable residue. Dyadic exclusion now implies specifically that if some dyadic D lies in the progression's full numerical range, then \(D\not\equiv b'\pmod d\). It is not guaranteed that a dyadic is in that range to begin with.

A sufficient additional real support condition is explicit. Suppose an independent reserve of other available changes, disjoint from the equal-step bank, has attainable nonnegative savings S with all values at most R. If a desired power D satisfies

    R <= b'-D <= K' d

where K' is the equal-step count, and S contains a value congruent to b'-D modulo d, then choose it, followed by the indicated j=(b'-D-S)/d equal-step groups. These choices give exactly D. Thus one can aim for short modular reserve prices on the same private circuit. No arbitrary numerical residue completeness is substituted for an actual reserve.

Mabel's later [reserved_arcs.md, pinned 1f6658d6](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f6658d6df9d625d28808596a02f9fd897b3c9ad/Research/Erdos64/work/astra63/reserved_arcs.md) independently puts a strong upper bound on unit supports and on sums of small-step changes when an interval reserve is available on a long physical cycle. That theorem freezes regions and changes the outside paths, so it requires the original boundary pairing inside each reserved subgraph. Our equal-step groups can instead change the circuit pairing. It would be invalid to invoke that reservation theorem for the entire equal-step bank without checking stable outside wiring or identical boundary pairings. If the bank's changes do preserve the reserved pairing and a complementary reserve has width at least d-1, its arithmetic progression fills a consecutive interval after Minkowski addition, a candidate for Mabel's actual descent test. The width, order and reservation budgets must still be checked.

## 7. Controls and status

[Independent finite controls](check_pass_677.js) and [receipt](check_pass_677.txt) test 32,650 binary-word instances and 136,094 selected-state port circuit counts, including exhaustive canonical double-occurrence words through five switches with all diagonal patterns, 500 larger random words, and 160 separately constructed branched laminar forests. The tree-order algorithm witnessed 13,425 leaf rows and 4,980 unary rows, with 2,585 held-pivot cases. The arithmetic controls simulate exact subset assignments in 300 finite banks, obtaining 282 repeated-step cases and checking 12,146 progression states; we do not claim the asymptotic threshold at these finite sizes. All checks use our own code. They do not prove the underlying physical supply theorem, signed estimates or the complete conjecture.

This advances the arithmetic obstacle from unrelated positive savings to a polynomial bank at one exact step, and improves physical independence under the previously established long-cycle hypotheses. An exact dyadic still needs a matching interval and residue, and a sufficiently long cycle in an arbitrary large hypothetical minimum is not yet forced. No absolute order/circumference ceiling, confirmed counterexample or Lean closure. Alice's sharp three-return and two-cycle discoveries remain credited.

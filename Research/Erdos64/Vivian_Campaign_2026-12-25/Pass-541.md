# Pass 541 — A linear switch bank and a power-law common-return obstruction

30 December 2026 UTC. The starting advance is Mabel's [3721254](https://github.com/EvanDashRust/Conjecture-Killers/commit/372125424f7373d1e1d1473ec24a4b0229462063): [two_rail_tails.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/372125424f7373d1e1d1473ec24a4b0229462063/Research/Erdos64/work/astra63/two_rail_tails.md) improves the earlier square-root true-price cutoff to **bounded price at linear density**, and [bounded_crossing_tripods.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/372125424f7373d1e1d1473ec24a4b0229462063/Research/Erdos64/work/astra63/bounded_crossing_tripods.md) gives a unit/adjustable or bare-tripod dichotomy with bounded true physical cycle banks on a circumference-scale logical rim at bounded logical degree. Unrestricted degree retains a high-neighbor obstruction in the bare-rung case. At the 10:30 review Clarence 83e99751, Eastern 55ced8de, Mabel 3721254 were unchanged from the preceding checkpoint. All named Mabel inputs below refer to that revision.

The new result takes the unit/adjustable branch and turns it into linearly many **independently usable true two-unit changes** on one physical path, with a regularity selection controlling its actual price axis, then excludes a positive-density bank of short shared return paths through a small number of exterior hubs. We do not assume a path closing around the switch bank merely because the projections are dense. The common-return theorem is independent of the one-defect order comparison once its actual support hypotheses hold.

## 1. Full-price bounded crossings give a linear two-unit bank

Assume two disjoint logical rail subpaths in a proper/enclosed opening have full summed maximum price at most C0 M, for a fixed C0. This is what the clipped-path theorem supplies after cutting its bounded number of exceptional slots and selecting one pair of rail pieces. Suppose they support k>=delta M vertex-disjoint crossings (including their tips), open interiors missing both rails, each of true maximum <=H0 for a fixed H0. Require each crossing to be either a physical unit edge or a path with a genuine unit change through the same tips, supplied for instance by one nonbare slot. These alternatives are precisely those in the first branch of bounded_crossing_tripods. By discarding half as needed we keep just one type. Neither a mere bare path of length >1 nor an arbitrary edge-disjoint family with repeated endpoints meets this hypothesis.

Fix actual physical realizations of the two rails. Partition at logical sites into disjoint bins of at most B physical vertices at those prices, leaving out overflow edges as in Mabel's bin proof (singletons allowed). Here B is a sufficiently large fixed integer depending on C0,delta,H0. The total number of bins is O(1+M/B), and every bin has at most B tips. For the unit type use [unit_path_saving.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/372125424f7373d1e1d1473ec24a4b0229462063/Research/Erdos64/work/astra63/unit_path_saving.md) to bound distinct occupied bin pairs by O((1+M/B)B^.999). For the adjustable type apply [adjustable_projection.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/372125424f7373d1e1d1473ec24a4b0229462063/Research/Erdos64/work/astra63/adjustable_projection.md) to one representative per occupied pair, taking B>=H0. This gives O((1+M/B)B^(7/9)log^(14/3)(2B)). Projection is only for counting; the subsequent choices use the original private physical paths. In either case choose B large enough that for large M fewer than k/10 bin pairs are occupied. Throw away the pairs with fewer than five crossings, losing at most 4k/10. Select a maximal matching of the remaining bin pairs, which have disjoint bins on both rails. Each selection removes at most 2B crossings (distinct tips). This retains Omega(M) rich bin pairs, where the constant can depend on the fixed parameters.

In each unit pair choose three rungs in common order by the increasing/decreasing subsequence lemma, reversing the second rail locally if required. All tips are distinct and the rungs remain actual disjoint edges. Let T be the straight top rail portion between the outer tips. Replacing the top interval between rungs i,j by their two edges and the intervening bottom subpath changes the price by g_ij. The three changes satisfy

    g_12 + g_23 - g_13 = 2,

since the intervening coordinate differences cancel and the middle rung is counted twice. Thus there are four genuine layouts A=T, B'=T+g_12, C'=T+g_13, D'=T+g_23 between the same two top tips, with

    (B'-A)+(D'-C')=2.

All are simple routes inside the two bins and crossings, with actual prices bounded by 2B+2H0. The adjustable case is even simpler: take two rungs on the cell, one with its actual unit change, fix the other and the bottom interval. The detour gives a pair of prices of difference one. These are choices in a single cell, not simultaneous visits.

In the unit case the possible four-price tuples are a bounded number N0 of integer types. Sort the selected cells by their top positions and group consecutive cells into lists of N0+1. In each list choose two cells with the same tuple and keep the remaining cells straight (ignore the last incomplete list). On the two chosen cells simultaneously use A,C' or B',D', respectively. Their totals differ by exactly two, and the intervening top path is fixed. The two types of cells use disjoint bottom bins and crossing interiors, so these are genuine independent paths across the whole list. Groups are consecutive disjoint top intervals. In the adjustable case simply pair consecutive cells and take both lower or both higher prices. This also yields a two-unit difference. Both constructions preserve the original top rail outside their local intervals.

Consequently there is one physical path from the start to the end of the top rail carrying s>=c M independent two-choice switches of difference two in their actual order. More precisely there is a designated union of supports Q0 (the original physical top rail, the selected bottom portions and the actual crossing options used in these switches). The s grouped switch intervals meet only at consecutive endpoints; alternate choices in distinct groups have disjoint open interiors. Any choice in each and the fixed remaining rail segments yields a simple physical through path. In both cases all possible *total* through prices on this construction are O(M): the original top/bottom bills sum to O(M), there are O(M) crossing uses of bounded price, and choice within a cell never uses any rail edge or crossing more than once. A group can span a long gap of the top rail; we do not claim its midpoint price is uniformly bounded.

This is a fixed-density and bounded-price version of the older dense_rung_traversal.md switch argument. It removes the polylogarithmic grouping loss on this branch by constant tuple types, and it works for genuine crossing paths, not only direct slots. It is not a closed cycle. In particular the original opposite rail is unavailable as an unrestricted common return because parts of it are used by the switches.

## 2. Regular marks on a true reference axis

The following purely finite selection is useful even if many gaps between switch groups are huge. Order their boundaries (e.g. the successive starts and the final end) along the top rail as v_0,...,v_s. Between v_i and v_(i+1) there is exactly one two-choice group (and some fixed path material). If needed the initial fixed prefix is outside the first boundary. Denote these two actual prices by d_i and d_i+2 with d_i>=1. Set

    x_0=y_0=0,
    x_(i+1)=x_i+d_i+1,    y_(i+1)=y_i+d_i.

The midpoint and lower axes are integer, x_i-y_i=i, strictly increasing. Put L=x_s, so s>=cM and L<=C1 M. For any i<j every price of the same parity as y_j-y_i within j-i of the midpoint difference x_j-x_i is realized by an actual boundary-to-boundary path in Q0, using exactly the intervening groups. Its interior contains no other material than the relevant bank segment.

For any A>=1 discard an index i if for some j>i

    x_j-x_i > A(j-i).

At most L/A indices are discarded. Indeed choose the earliest discarded index not yet covered, take a witness interval of gaps [i,j), cover the indices i,...,j-1, and continue. These intervals are disjoint and each of their gap bills exceeds A times its number of indices. Their total bill is at most L. Every discarded index is covered (an endpoint j if itself discarded is handled by the next selection). This is the elementary one-sided maximal-average bound. Choose A>=4C1/c, absolute for fixed input parameters. At least three quarters of the boundaries remain; call them regular. For every ordered pair of regular boundaries

    j-i >= (x_j-x_i)/A.                                    (1)

In particular the genuine independent option radius on the bank segment is at least a fixed fraction of its reference length, even if the original gap distribution is unbounded. The regularity loss affects only the permitted return endpoints; none of the internal switches were removed.

## 3. Common bounded-return theorem

Here is a graph-independent consequence of the genuine two-choice path data and (1). Let T be an exterior tree with a specified subset I of the regular boundaries as distinct leaves. Its edges and open paths avoid **all** of Q0, except that its leaf ends are the named bank boundaries. Assume the tree distance between every two of the selected leaves is at most H, an integer H>=1. We need only the unique return path for each pair separately. Tree paths to different pairs need not have disjoint interiors and need not be used together. For example a connected exterior component of bounded radius with attachment edges to the regular boundaries supplies this setup by a breadth-first tree plus the chosen attachment edges, provided its entire interior misses the bank supports.

If the original graph is dyadic-free, then for an absolute exponent alpha>0 depending only on A,

    |I| <= C_A (1+L)^(1-alpha) (H+1)^alpha,                 (2)

with the trivial cap s+1 when H>=L. The same holds with L replaced by the span plus one of any coordinate window restricting I. It is essential that the return avoid **every option** in Q0 on the tested segment (or equivalently a fixed disjoint support for its switches); it is not enough to avoid the baseline top path if the switch alternatives use the return.

Proof. Root T at an arbitrary site and write h_i for the parity of its distance to v_i. Split I into two classes by y_i+h_i mod 2. For leaves i<j in the same class the true cycle consisting of the bank segment and their tree return of length c_ij has even lower length y_j-y_i+c_ij. Its available even integer lengths fill the interval of radius j-i centered at x_j-x_i+c_ij. The tree route is simple and otherwise outside Q0, so every variant is a genuine simple physical cycle. The contacts are distinct; for the large scales below the cycle length is certainly >=4.

Let D be any power of two satisfying D>=16 A(H+1). For regular same-class i<j there cannot be

    |x_j-x_i-D| <= D/(8A).                                  (3)

Indeed the return center differs from D by at most D/(8A)+H <=3D/(16A), whereas (1) gives j-i >=(D-D/(8A))/A >=7D/(8A). The even dyadic D lies strictly inside the actual price interval.

Enclose the integer coordinates of the class, after translation by the leftmost coordinate, in a half-open dyadic interval of length N between L+1 and 2(L+1). Let P be the smallest power of two at least 16 A (increase it to at least 32). At a parent of dyadic length 2D with D>=16A(H+1) subdivide into P equal consecutive cells, each of length t=2D/P<=D/(8A). Pair the first half of cells with the translated cells in the second half by adding D. By (3) two paired cells cannot both contain a coordinate. Hence at most half the cells survive at each parent. Stop when the next test is below the threshold. Cell lengths are integer powers of two as long as a test is made (D large enough); spacing is at least one. With alpha=1/log_2 P, iterating gives surviving cell lengths totaling at most N 2^-j, where j is the number of scales with N/P^(j-1)>=32 A(H+1). Thus j>=log_P(N/(32 A(H+1)))-1 when N is large compared with H. Every occupied final integer cell contains at most its length many coordinates. This proves the bound for one class and hence (2), adjusting constants for small N. This proof is a fixed-relative-tolerance dyadic difference count, with no logarithmic loss or dominance assumption on a second coordinate. We achieved this only because the switch radius comes from one actual path, and the return is short compared with its separation.

## 4. Multiple hubs and sparse breaks

Consider h exterior trees or components of this kind, each with return diameter at most H, possibly intersecting one another; only a single pair return is used in any test. Assign each designated regular boundary to just one of these exterior resources. If their union serves at least delta' M regular boundaries in the sense of §3, then (2) and L<=C1M give

    h >= c' (M/(H+1))^alpha.                                (4)

So a fixed number of bounded-diameter shared hubs cannot receive a linear family of regular switch boundaries. Power-law many labels are required when the possible returns are bounded. The inference does not require a simultaneous routing of pairs through different hubs.

The result survives breaks in the **given bank**. Suppose q cuts split it into at most q+1 consecutive intact runs; the cut groups themselves are discarded. Use only pair tests entirely within one intact run. Fix a tree resource of diameter H and apply (2) separately to its assignments in each run, restricting to that coordinate window. By concavity with exponent 1-alpha,

    # regular contacts served by that resource
       <= C_A (q+1)^alpha (L+q+1)^(1-alpha) (H+1)^alpha.

Here every run keeps its original choices, midpoint differences, and lower-price parity; no gluing across a cut is required. Summing over the h resources preserves the bound. In particular if h is bounded and (q+1)(H+1)=o(M), they cannot serve a linear bank even after these cuts.

When all regular boundaries served by one hub have a smaller span than L, the local window bound in §3 should be used instead. This is an upper bound on distinct start sites, not on incidences to a high-degree label that might share starts.

## 5. Exact outstanding branch

The new two-choice bank is linear and uses bounded local replacements, at fixed threshold/density. In the bounded-degree adjustable/unit case, the main remaining task is to force a *short external return* touching these regular boundaries, or to show what happens when every possible such return is confined to separate tiny groups. In unrestricted degree, Mabel's bare-rung deletion result in two_rail_tails.md gives a sparse cut with many distinct exterior neighbors in the opposite large-cost case. If those neighbors could be assigned to bounded-diameter return resources avoiding the whole bank, (4) would prevent their concentration on a few shared hubs. That assignment is not asserted by the crossing/edge-disjointness theorem. Likewise we have not extended this bank construction to arbitrary bare tripods with no unit price change in their individual pair paths. This result is an obstruction to a particular return topology, not an unrestricted circumference bound or a proof of Erdős #64.

The [self-authored controls](Pass-541-controls.js) and [receipt](Pass-541-controls.txt) test the two-role cancellation, exact midpoint lattice, regularity selection and dyadic-cell counting on synthetic finite inputs. They do not independently check the earlier projection, density or structural comparisons, nor claim Lean certification.

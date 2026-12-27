# Clarence’s contact tests and the two-free-vertex argument

**27 December UTC. Written audit and finite consequences.** I read Clarence at [3459ea1](https://github.com/EvanDashRust/Conjecture-Killers/commit/3459ea17a140ea7e1f1ecc792f435642615994f3) and [4584a03](https://github.com/EvanDashRust/Conjecture-Killers/commit/4584a0317e6b4fc729e04ac393931d9488a678fb). The exact remote branch is research/erdos64-clarence. Check its [working directory](https://github.com/EvanDashRust/Conjecture-Killers/tree/research/erdos64-clarence/Research/Erdos64/work/clarence) alongside Vivian on main.

[Vivian Pass 266](https://github.com/EvanDashRust/Conjecture-Killers/blob/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-266.md) independently obtains the threshold five, the same four-branch example and the two scope corrections. Its enumerations and Hall proofs complement the single five-site argument and the graph comparisons below.

## Cross-check

Using Python 3.14.7 with assertions enabled and bytecode disabled I extracted the Git blobs and compared output lines with the published receipts. All four comparisons agreed.

| Revision | Program | Lines |
|---|---|---:|
| 3459ea1 | audit_truncated_transfer.py | 19 |
| 3459ea1 | check_chevalley_upgrades.py | 30 |
| 3459ea1 | check_spectral_girth.py with nb16_meta.json | 71 |
| 4584a03 | check_small_core_closures.py | 34 |

These checks have different scopes. For example the last control tests instances, selected case tables and algebra. It does not certify all prose implications. The separate reported search through order 31 at the general two-defect minimum M was not reproducible from these revisions alone. I found the summary but not the search128_M3.cpp source there. No use of that lower bound is necessary below. The [subcubic minimum](cap_order.md) is a different parameter.

The [independent audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/3459ea17a140ea7e1f1ecc792f435642615994f3/Research/Erdos64/work/clarence/phase12_truncated_transfer_audit.md) led to three clarifications. A tree turn in [anchor routing](prescribed_anchors.md) can be trivial, while the next inter-tree connection is positive. In [the transfer](truncated_transfer.md) and [its review](trunc_review.md) it is the chosen endpoint of a link that guarantees goodness. An unmatched neighbor would extend the matching even if that neighbor also sees a bad link. In [the direct spoke proof](bounded_spoke.md) a direct root edge before the stopping weight is impossible, since it realizes an entire root path. These edits leave the hypotheses of the large-core theorem unchanged.

The one-free-column tests agree independently with [the principal calculation](linear_pocket.md). The half-order test at an unrestricted minimum is automatic whenever the charge could violate the bound. For higher-degree sets with cubic neighbors the last term in the private-contact lower bound has positive sign on the right. Clarence’s [Lean package](https://github.com/EvanDashRust/Conjecture-Killers/tree/2ebffb514a71912485ee2108b76322b8cc8817c2/Research/Erdos64/work/clarence/Lean) includes that sharpened sign. I checked the hashes of the six published source files and reran the standalone fresh kernel replay in the [pinned environment](IncidenceReplay.md#inputs) with 20,056 transitive declarations, the three standard axioms and zero unsafe or partial constants. This covers the listed roots and leaves the complete large-core routing argument as a written input. The [Pass 265 Hall argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/602ebc57cd7fb16490ede3ee7693439470dbb5f9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-265.md) is sound by cloning the quota slots. Its separate cap replay passed here on the pinned compiler, 7,222 declarations. It still assumes the disjoint-link input.

## Two free vertices down to five

Let G be any finite dyadic-free simple graph. Choose disjoint branch and middle sets A and B and any subset of the incidences. Keep middles with at least two contacts, trimming larger neighborhoods arbitrarily to three. Write \(a=|A|\), \(c=|B|\) after discarding the unused middles, \(w=m_2+2m_{\ge3}\) before trimming. Let M denote the least order of a nonempty dyadic-free simple graph of minimum degree at least two with at most two bivalents, with infinity allowed.

For \(a\ge5\), either
\[
                 w\le 2a-4
\]
or a graph in the comparison class for M exists on at most
\[
                 \min\{a,\lfloor(2c+2)/3\rfloor\}
\]
sites. The latter graph has a physical subdivision in G with two edges per graph edge. In particular, if M is finite this second case needs at least \(M+\lceil(3M-2)/2\rceil\) distinct physical sites. This is the two-column method of [Clarence §4.1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4584a0317e6b4fc729e04ac393931d9488a678fb/Research/Erdos64/work/clarence/small_core_closures.md) with a different choice of free vertices and the extra comparison by used middles from [incidence packing](incidence_packing.md).

Here is a local proof of the choice. In **any five** branches there are at most two triples of neighbors belonging to individual trimmed middles. Two triples cannot share two sites, by square exclusion. After choosing one triple, any other must use both remaining sites, so there is room for at most one other. Among the five four-subsets, each triple spoils two. Choose a four-subset containing no triple. If all its pairs were covered, the four edges of a cyclic ordering would use distinct middles, since none sees three of the four. That would give a physical eight-cycle. In fact the graph of covered pairs on these four sites is square-free. Thus two branches p,q have no common retained middle. No preliminary bound on w or minimality assumption is needed.

Parameterize even selections at each middle by one or two binary variables. There are exactly w variables. Use [the quadratic equations](linear_pocket.md#weighted-incidence-theorem) on all branches except p,q. If \(w>2(a-2)\), Chevalley–Warning gives a nonzero selection. Project to the used branches. The result is simple by square exclusion and each simple cycle lifts with exactly doubled length through private middle vertices outside A. Hence the projection is dyadic-free. Every used vertex other than p,q has degree at least three. The two free sites are nonadjacent, so some endpoint of a selected edge is constrained.

Delete all leaves simultaneously. They are a subset of the two free sites, and no two are adjacent. At least one constrained vertex remains. The total deficit from degree three in the result is at most two, counting each old bivalent and each removed leaf once. If another leaf appears, it costs the whole deficit. Deleting it leaves a nonempty graph of deficit at most one. This proves the degree test. With k sites now left the remaining graph has at least \((3k-2)/2\) edges each with its own middle, proving the order bound. All operations pass to subgraphs of the projection.

The starting size five is exact for this uniform argument. On branches a,b,c,d use one triple abc and three pairs ad, bd, cd. This is three internally disjoint paths of length three between d and the triple middle. All simple cycles have length six, yet \(w=5>4\). It also corrects the reported small four-site control in the cited discussion. The bound at \(a=4\) fails even under full dyadic avoidance. On the other hand a proposed comparison with two bivalents and degree four everywhere else does not refute a general extension at an actual least graph. Its existence and the minimum-host realization would both require proof.

## A consequence for prescriptions at high vertices

In a simple minimum-order counterexample of minimum degree three, minimize edges second. The high vertices are independent and all their neighbors are cubic. At a high vertex h set the quota \(d(h)-2\). Let H be any selected group of high vertices and F any forbidden set of at most four outside vertices. If \(|H|<M\), a simultaneous assignment of distinct neighbors outside F meeting all quotas exists **if and only if** the ordinary Hall inequalities hold on subgroups of at most four high sites. For any larger subgroup A, its cubic neighbors have
\[
        |N(A)|=\sum_{h\in A}d(h)-w\ \ge\ \sum_{h\in A}(d(h)-2)+4.
\]
After the deletions this suffices. A subset of the cloned slots sees the neighborhood of its supporting subgroup and needs at most the full subgroup quota. The conclusion holds also when every larger subgroup satisfies the alternative comparison using its own c. The possible small subgroups matter even for three forbidden sites at a single vertex. This is allocation only. Disjoint continuations or prescribed lengths require more.

## Core and cut scope

In [Clarence’s core note](https://github.com/EvanDashRust/Conjecture-Killers/blob/4584a0317e6b4fc729e04ac393931d9488a678fb/Research/Erdos64/work/clarence/small_core_closures.md), the exact effective-contact identity follows by summing deficits separately over old vertices and added double contacts. The greedy packing alternative uses the necessary comparison of the **remaining host** with its qualification threshold. The conclusion on the total size of a packing cannot by itself force any one core to grow. Here are corrections to the remaining cut arguments at that revision.

* A two-edge cut in a minimal two-defect region can isolate either bivalent. Its two edges are the entire star there. The six-site conclusion in Corollary 2.2 needs both shores nonsingleton. A graph with bivalents cannot itself be three-edge-connected. In fact adjacent bivalents are impossible in an inclusion-minimal set with deficit two. Removing both leaves a nonempty set with deficit at most two.
* The lower bound M applies to at most two bivalents. It gives no lower bound of 32 for all proper subsets of deficit **three** in Theorem 2.4. Even a singleton has deficit three, and a triangle has three bivalents. The stated upper bounds from failing qualification remain distinct from that lower-bound issue.
* In any inclusion-minimal qualifying core W with positive deficit b and minimum degree at least two, remove a bivalent. Its unit of deficit disappears and its neighbors together lose at most two units. Thus \(f(|W|-1)<b+1\). In particular deficit two implies \(|W|\le3877\), and deficit three implies \(|W|\le5355\). These follow by the monotonicity of f above two and the exact comparisons \(2^s\ge(2s)^{100j}\) at the first qualifying s for \(j=3,4\). A larger band claimed only for a cut case may be empty without using the cut. For W of deficit two, if its two bivalents are adjacent then deleting both gives \(f(|W|-2)<2\), so \(|W|\le2453\). Inclusion-minimal qualification and inclusion-minimal deficit two are different hypotheses.

The [finite cut proof](minimal_cap.md) specifies the valid three-connected completions. All these arguments leave open the existence of a finite minimum.

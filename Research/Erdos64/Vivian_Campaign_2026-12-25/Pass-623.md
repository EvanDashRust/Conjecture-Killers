# Pass 623 — proportional raw failures of cap-relative price and a linear first-failure bound

31 December 2026 UTC. This is a follow-up to [Pass 622](Pass-622.md) and Mabel's new [proportional failure theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/22fd54413dc8fc78736cc8e2651a91bbb9866784/Research/Erdos64/work/astra63/proportional_failures.md). It strengthens the latter's diverging absolute cutoff to a cutoff proportional to the particular cap's true minimum, keeping a fixed fraction of that minimum as the charge. It also gives an aggregate conditional price envelope and a linear price bound for a first raw failure. These are statements using the written ordinary-price comparisons; no unrestricted ceiling on logical circumference M or first order N is claimed.

## 1. Uniform bounded-menu absorption

For a finite nonempty raw through menu \(X_j\), let \(e_j\) and \(q_j\) be its true minimum and maximum. Use the linear terminal count, unit difference, and [two-unit raw margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/22fd54413dc8fc78736cc8e2651a91bbb9866784/Research/Erdos64/work/astra63/bare_count_prices.md#1-statement-and-charging-convention):
    
    |X_j|-1 >= delta_0 q_j,
    q_j-2e_j >= 2+gamma q_j,

with fixed positive absolute delta_0,gamma on actual raw occurrences below N. All through menus are genuine; the following arithmetic sum is used only where the paths concatenate independently. Write \(F_\eta(X)=\max_{[a,b]\subseteq X}(b-(2-\eta)a)\), including singleton intervals, \(0<\eta<1/4\).

For any list of l such menus with q_j<=H, H>=1, the full independent sum has
    F_eta(sum X_j) >= 2l + gamma sum q_j + eta sum e_j - C H .   (1)
Here C is absolute (or dependent only on the fixed previous constants), **linear in H**, even for a list of variable unbounded size.

Indeed subtract the minima and apply [uneven interpolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/22fd54413dc8fc78736cc8e2651a91bbb9866784/Research/Erdos64/work/astra63/uneven_sumsets.md#an-uneven-sumset-test). The diameters have total W and excess cardinalities total k>=delta_0 W, with individual diameters <=H and gcd one by the unit step. If the guaranteed interval is nonempty, each endpoint loss is at most 12H/delta_0+1. Evaluate \(F_\eta\) on that interval after restoring the minima. If the interval was empty, W=O(H) and then sum q_j, sum e_j, and l are all O(H) by the margin and positive prices; the minimum singleton gives (1) with a larger C. Empty list is interpreted as the zero sum with zero bill.

This linear-in-H form of the local loss is the relevant strengthening of a fixed-J' allowance. No bound on the number of terms or on the size of their union of supports is used.

## 2. A local cap-relative cutoff for the proportional failures

Use the actual family of Mabel's [proportional failure theorem §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/22fd54413dc8fc78736cc8e2651a91bbb9866784/Research/Erdos64/work/astra63/proportional_failures.md#1-statement): passing to a linear family in the denial \(R/K\to\infty\), every retained cap has true minimum d tending uniformly to infinity, \(d\gtrsim R/K\), and for some fixed \(\epsilon>0\)
    b <= (2-epsilon)a                 for every actual interval [a,b] in A.
Decompose an actual opposing cap, including the outer ordinary leads, as \(A=u+\sum X_j\), with u<=k+3 actual unit edges, k raw terms, true minimum \(d=u+\sum e_j\). Choose a fixed \(0<\eta<\min(1/4,\epsilon/4)\). Call a raw a proportional failure when it obeys
    F_eta(X_j) < 1-eta(e_j+1).                                   (2)
This is exactly the collaborator's stricter failure criterion. It implies failure of V, since a V interval [a,2a+1] would give \(F_\eta\ge1+\eta a\).

**Claim:** there exist positive constants a0,c depending only on the fixed density-loss allowance and ordinary constants such that, for all sufficiently large d on this family,
    sum_(j satisfying (2) and q_j>=a0*d) (e_j+1) >= c d.         (3)
In particular some proportional failure has physical maximum at least a0*d. This replaces the previous arbitrarily slowly diverging cutoff on selected q_j by a **fixed fraction of the current cap minimum**, with the same positive fraction of minimum mass. It does not assert an individual selected minimum comparable to d or maximum comparable to the entire cap maximum.

Proof. Fix H>=1 for the moment. Group **all** raw menus of maximum <=H, irrespective of which ones satisfy (2), into one actual independent sum. For this group use (1), weakened to \(2l-CH\). For each ungrouped good raw use its witness for \(F_\eta\ge(1-\eta)-\eta e_j\). For each ungrouped bad raw use its minimum singleton, which yields
    F_eta(X_j) >= -(1-eta)e_j
                  >=(1-eta)-eta e_j -(e_j+1).
Let I be the list of bad ungrouped terms. Add the actual intervals or singletons along the cap and its u edges. Using u<=k+3, we have
    F_eta(A) >= 2l +(1-eta)(k-l)-eta sum_(ungrouped)e_j
                       -sum_(j in I)(e_j+1) -(1-eta)u - C H
              >= -eta d - sum_(j in I)(e_j+1) - C H -3.
The leftover small-group count is nonnegative: 2l-(1-eta)l=(1+eta)l. On the other hand the cap property gives \(F_\eta(A)\le-(\epsilon-\eta)d\). Thus at **every H**
    sum_(j bad, q_j>H)(e_j+1)
                        >= (epsilon-2eta)d - C H -3.            (4)
Select \(H=\lfloor a_0d\rfloor\), with sufficiently small absolute a0 for this fixed epsilon; since d diverges, (4) gives (3). Every step uses independently selectable real constituent paths; no addition between different caps. Selecting the heavier of the two alternating block parities retains at least half this charged minimum mass and makes every retained raw block vertex-disjoint from the others in its cap. Different opposing interiors already are disjoint in the actual descent.

Combining with the known bound \(d\ge c'R/K\) on the same linear family, we obtain linearly many disjoint proportional failures with individual maxima at least a fixed positive constant times R/K, and total charged minimum \(\Omega(R^2/K)\) still carried **at this relative price scale**. The order estimate and detour divergence in the collaborator's conclusion continue to apply. The inequalities do not compare the total orders of different hypothetical host graphs.

## 3. Independent weak-V cap lemma without the proportional prefix input

There is a related finite statement using only the weak V test of Pass 622. Let B be an actual ordinary two-port chain with terminal minimum d_B, and signed interval excess \(E(B)\le -2\). Suppose all its V-failing raw blocks have maxima at most H>=1. Then
    d_B <= C H.                                                 (5)
Here V is an actual interval [l,2l+1]. This is independent of the proportional prefix assertion for the surrounding row.

In the line of k raw constituent blocks, with at most k+1 bridges, let l count V-passing blocks. If their independently chosen V intervals have total width at least H, their sum contains a full interval that absorbs every whole failing menu (gaps at most its max H). A passing term contributes signed excess at least 1, an absorbed failing term at least 2+gamma q_j, and the bridges cost at most k+1. Since there is at least one failure (otherwise E>=-1), we get E>=0, contradiction. Therefore the sum of their interval widths is <H. Their true minima and number are O(H).

All failing terms have maxima <=H. Apply (1) at eta=0 (the same proof works without the eta term) to their joint menu, with f terms. Add the chosen intervals on passing terms and the real bridges. This gives excess at least \(2f+\gamma\sum_{\rm fail}q_j-CH+l-(k+1)\ge\gamma\sum_{\rm fail}q_j-CH-1\). The assumption implies \(\sum_{\rm fail}q_j=O(H)\). The summed failing minima and their count, and hence the total bridge bill, are O(H). This proves (5). If a chain failed but had no failing raw then the direct V interval sum would already contradict E<=-2, as in Pass 622. Thus one raw V failure in such a chain has q>=c d_B.

In the genuine row of Pass 622 with d_i (whole cap minima), d_B=d_i-2. Even without the new proportional statement this yields large raw V failures as soon as cheap cap minima have been excluded by the independent [square-root run test](https://github.com/EvanDashRust/Conjecture-Killers/blob/22fd54413dc8fc78736cc8e2651a91bbb9866784/Research/Erdos64/work/astra63/square_root_runs.md). Mabel's proportional prefix result now supplies the stronger quantitative \(d_i\gtrsim R/K\) for a linear family, so (3) provides the more useful proportional version.

## 4. Conditional global price envelopes and first failures

Fix one admissible absolute pair of upstream constants (epsilon,eta) in §2, obtained by taking a fixed small fractional loss in the collaborator theorem. Define two actual parameters of a finite ordinary derivation:

* \(\nu_\eta\): maximum number of pairwise vertex-disjoint actual raw occurrences satisfying (2);
* \(\mu_\eta\): maximum sum of their charged minima e_j+1 over such a disjoint family.

Also let \(H_\eta\) be the largest true maximum of an actual raw satisfying (2), zero if none. Roots can be counted; no occurrence is counted twice if selected supports intersect. Because the derivation below N is finite, all these maxima exist.

The actual superlinear-denial argument now gives uniform conditional envelopes, with a common enlarged absolute constant,
    R <= C [K + min(nu_eta, sqrt(K mu_eta), K H_eta)].            (6)
For each term separately: if the inequality with its own constant failed along a sequence, then \(R/K\to\infty\), and the linear family of §2 would force \(\nu_\eta\ge cR\), \(\mu_\eta\ge cR^2/K\), and \(H_\eta\ge cR/K\) by (3) and the cap minimum bound. Here the heavier block-index parity ensures true disjointness, not merely disjoint open interiors. Each contradiction proves its respective uniform estimate; taking the largest constant combines them. These conditions are meaningful when the failures are scarce by count, total minimum, or largest price. The parameter \(H_\eta\) is the largest of **all** actual proportional failures, not just the inclusion-minimal ones.

Independently, Pass 622 gives \(R\le C(K+\nu_V)\), where \(\nu_V\) counts disjoint actual V failures. Indeed any growing violation gives \(R/K\to\infty\) and then the Pass 622 linear family. The count can equivalently be taken over inclusion-minimal V-failing raw descendants in the derivation: each failing raw contains such a descendant (possibly itself), and disjoint parent supports give disjoint descendants. There is no analogous preservation of their minimum or maximum **price** in this descent.

**First-failure corollary.** A raw body below N which is a first failure of V (all proper raw descendants satisfy V) has \(R=O(K)=O(M)\) in its own ordinary derivation. This improves the older V-only quadratic price result for this particular case. The same bound holds for a first failure of the weaker proportional test \(F_\eta(X)\ge1-\eta(e+1)\) with eta as in §4: there is at most one failure in its entire tree. An alternative for V is that each slot of every opening now has an interval of excess at least -1 (unit lead count), even the bare edge. Any parallel opening would sum its two alternatives to an actual cycle interval starting at least at three and of excess at least -2, forcing a dyadic. Consequently no such opening has a plain step; the superlinear half-branch alone contradicts this. No first failed raw is assumed to be smallest in actual graph order among all raw bodies.

In either first-failure case the root is **qualified** numerically: its terminal-menu signed excess E is <=0 in the V case, and at most 1 in the proportional case since \(F_\eta\ge E\). By [clipped routes](https://github.com/EvanDashRust/Conjecture-Killers/blob/22fd54413dc8fc78736cc8e2651a91bbb9866784/Research/Erdos64/work/astra63/clipped_routes.md#1-scope), every logical path of this qualified root has all but constantly many slot maxima summing to O(K). Each exceptional slot maximum is at most R by a genuine circuit in its opening. Hence even the **true root terminal maximum** is O(K+R)=O(M). This step uses the numerical qualification rather than assuming the existence of a root exterior. This does not assert a linear bound on arbitrary simple physical paths inside a body; the terminal and circuit price assertions already follow from the licensed clipping.

The root still can have unbounded M; a bound on the M of first failures would now yield an absolute price search for them. The above count cannot bound the order or maximum of a minimal descendant of a large failing raw simply by substituting the ancestor's weight.

## 5. Controls and new structural context

[ProportionalCharge623.js](ProportionalCharge623.js) replays 7,000 synthetic cap sums with 45,449 constituent menus (19,284 small terms and 17,569 big charged terms), evaluating literal interval maxima, the singleton charges and joint small-term loss, and 10,000 dyadic-scale sums. It illustrates (1)–(4); none of these synthetic menus is asserted to be a physical counterexample. Upstream interval, graph-degree and half-prefix exclusions remain written dependencies.

Mabel's [668b3063](https://github.com/EvanDashRust/Conjecture-Killers/commit/668b30633011fab6411cd7a5d5b74f96e8c4dc34) proposes sublinear treewidth at the physical circumference scale for order at most B*N and sparse low sites, and removes the terminal qualification in the ordinary-root treewidth theorem. Her [linked cycle result](https://github.com/EvanDashRust/Conjecture-Killers/blob/668b30633011fab6411cd7a5d5b74f96e8c4dc34/Research/Erdos64/work/astra63/linked_cycle_traversal.md#4-weighted-consequence-with-two-separate-bases-allowed) uses the independent weighted path theorem of Pass 621 to obtain a single cycle with at least one tenth of the total private weighted return bill, including the two-separate-base version. The [terminal access separator](https://github.com/EvanDashRust/Conjecture-Killers/blob/668b30633011fab6411cd7a5d5b74f96e8c4dc34/Research/Erdos64/work/astra63/terminal_access_separator.md#5-all-prices-at-once-in-each-bag) likewise uses its weighted thinning to charge whole first-hit bills in every bag of one lean decomposition. These advances can be applied to the large proportional-failure bank only when the actual first hits and disjoint interior supports are available; nothing in (3) itself gives those links.

Mabel head 22fd54413dc8fc78736cc8e2651a91bbb9866784; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern-front 55ced8de339b97fe1ba9069918c8357455269cb4. No new Lean. The unrestricted first order and logical circumference ceiling remain OPEN.

# Erdős #64 • Two-rail handoff • 26 December 2026

**Later checkpoint.** The open potential question below has since been addressed. Use the [return and spectrum handoff](ReturnGapHandoff.md) for the current restart, proofs, outstanding obligations and replay. The remainder of this document records the earlier checkpoint.

**Stop point.** The arbitrary-order two-rail argument is complete as a written proof. This project has neither a proof of the unrestricted conjecture nor a certified counterexample. The last computation finished. The next mathematical question is in [Where the implication stops](#where-the-implication-stops).

**Repository.** [EvanDashRust/Conjecture-Killers](https://github.com/EvanDashRust/Conjecture-Killers), branch `research/erdos64-astra63`. Start with this document and the top of [RESUME.md](../../RESUME.md). All relative links below refer to this branch when viewed there. The two-rail proofs and checker are frozen at [7272dee30ad8dd0f083a7600af482cd78e212f31](https://github.com/EvanDashRust/Conjecture-Killers/commit/7272dee30ad8dd0f083a7600af482cd78e212f31). The handoff commit follows it. Use the current branch tip if additional work has arrived. Preserve local changes.

## Target, conventions and order tests

[Problem 64](https://www.erdosproblems.com/64) asks whether every finite nonempty simple undirected graph with minimum degree at least three contains a simple cycle with exactly $2^k$ edges for some integer $k\ge2$. A dyadic-free graph avoids all such cycles. A physical path visits each vertex at most once. A price is its edge count. In the two elementary lemmas positive integer prices can also denote private subdivisions. The subdivision interpretation alone supplies no degree hypothesis.

Let $N$ be the least order of a dyadic-free finite nonempty simple graph of minimum degree at least two with at most one vertex of degree two, with $N=\infty$ if there is none. The [one-defect reduction](terminal_comparison.md) is exact. A graph with no deficient vertex already disproves the target. With one bivalent, identify it across two disjoint copies. It acquires degree four and every simple cycle stays in one copy. In the other direction a counterexample is already eligible for minimization.

An auxiliary one-defect test is valid **strictly below** $N$ unless a specific additional comparison is justified. The growing-sequence arguments below use graphs of order at most the same $N$. If such orders go to infinity, $N=\infty$ and every finite auxiliary test is available in that contradiction. This gives no effective threshold excluding an arbitrary finite least counterexample. Never let a fixed finite minimum grow by assumption.

## The completed argument

### Two inequalities without a degree or cycle-exclusion assumption

Let $P,Q$ be internally vertex-disjoint simple paths between the same distinct terminals $s,t$, with lengths $x,y$. The $m$ rungs are mutually vertex-disjoint paths, each meeting the rails only at its ends, one on each open rail. All tips are distinct. The rungs may have arbitrary positive integer lengths and opposite or scrambled orders. Let $K$ be the set of simple terminal prices in their union, or a larger actual terminal spectrum, and let $b$ bound these prices.

| Written result | How to use it |
| --- | --- |
| [Shortfall bound](rung_budget.md) | $m\le 3(2b-x-y)$. For a pair of maximum total length and a maximum linkage, keep the shorter rail side of a minimum separator off $s,t$. Width drops by at least $m/6$, at cost at most $m$ new internal marks and exterior labels combined, in addition to the endpoints. |
| [Difference bound](rung_differences.md) | $m\le 23(\lvert K-K\rvert-1)$. Vertex Menger therefore gives a separator of the open rails of order at most $23k(k-1)$ for $k=\lvert K\rvert$. Terminal paths producing the two prices are separately simple. They may overlap each other. |

**Check of shortfall.** Assign each rung to the rail on which its nearest other tip, measured from its own tip over both rails, is closest. The replacement on that rail gains at least the number $h$ of tips in the opposite closed interval. Select maximal $h$ first. At most $3h-2$ starting ranks can conflict there and at most two additional starting ranks can conflict on the first rail. Disjoint intervals on both rails allow all selected replacements on a single path for that class. Sum the two bounds. The single-rung case exchanges tails in both directions. In the cut application the retained side contains the shorter rail intact and avoids all discarded rail interiors. Its maximum equals the shorter rail price by optimality of the pair.

**Check of differences.** Recompute ranks in each recursive subproblem. For maximum displacement $h\ge2$, an anchor has at least $h$ inversion partners on the same side. The common rank window of radius $2h$ contains them. Remove all matches touching the window on either rail. Its two remaining subproblems occur in the same order on both rails. In each chosen window one path makes a two-rung replacement while the other switches rails once on the partner. The latter path alternates direction of crossing and its telescoping constant is the length of the final rail. Subtraction cancels the partner price and leaves a constant plus or minus twice a distinct coordinate. All selections are compatible within each path because the windows are disjoint in common order.

With $q=\lvert K-K\rvert-1$, ordinary sumset growth gives $\sum(h-1)\le q$. Removed matches number at most $18q$. In the remaining lists of displacement at most one take alternating matches, pair them consecutively, and assign each pair to a rail on which the gain is positive. Independent prefix choices give at most $5q$ original remaining matches, including the rounding allowance. Thus the constant is $18+5=23$. The difference of the two lengths is an additive statistic. It need not be a length available for a physical substitution.

### Width in a physical section with repeated exterior labels

[Exterior width](exterior_width.md) gives a separate written consequence under the comparison inputs stated there. Let $X\subseteq H$ be dyadic-free, of order at most $N$, in a finite simple 3-connected host. In a connected section $F\subseteq X$ with distinct terminals let $d,b$ be the least and greatest simple terminal lengths and $w=b-d$. Outside $u$ marked sites, each vertex of $F$ retains every host incidence in $F$ or to a set $Y$ of actual exterior vertices via edges of $X$. Let $M$ be at least ten, $u+\lvert Y\rvert$, and two plus the maximum length of **any** simple path in $F$. Then

$$
d=O\big((1+w+u+\lvert Y\rvert)\log_2^{205}(2M)\big).
$$

This counts distinct exterior vertices even with many incidences per label. The proof uses the shortfall inequality. It does not assume any decrease of the difference statistic at a cut.

1. Series splits add widths. A paid parallel step loses positive integral width. At a two-rail cut charge the separator to the drop in width. The costs telescope down the tree. Free parallel choices can preserve both extremes, so counting every endpoint loss against width would fail.
2. Use the [opening count and congruent-section bound](congruent_section_distance.md) to choose a whole clean node and force changes of both poles. A common fold replaces all exterior incidences of the interior by edges to one apex. Simplicity and dyadic avoidance are checked for that fold. Repeated choices at one scale then give a nested ladder. A new escape from a selected interior to a later discarded side would permit traversing two earlier full rungs and escaping along the discarded rail. That simple path has price at least $2D$ where the maximum is below $2D$.
3. The [decorated strand rules](unbounded_group_strands.md) give change gcd one or two in each surviving long rung. [Nested exit ladder](nested_exit_ladder.md) requires a common successful fold, full interior degrees, distinct inward neighbors for singleton contacts, ordered private rungs, comparison tests and the specified price decrease along the rails. At scale $D\ge\log_2^{200}(2M)$ it excludes $D^{0.94}$ or more rungs asymptotically. Two excluded end rungs supply closers with the same power $P$. Intervening pairs fill the required parity range. The closing cycle has length $2P$ **in the folded graph**. A claim that the arms end at one original label is unnecessary and unjustified.
4. Sum the ladder bounds, mark charged endpoints, and reassemble a constant-price section. Apply the congruent-section estimate with modulus four. Its order slack is available in the contrary unbounded sequence. The conclusion controls the difference between extreme prices. It gives no interval of attainable lengths.

## How this fits the previous results

The table is a reading order. Each linked argument retains its own hypotheses, including any earlier finite inputs. Revisions identify the relevant changes. The linked files carry the detailed proofs.

| Step | Scope and dependency |
| --- | --- |
| [Gap extraction](gap_leaf.md) and [short approaches](short_gap_approaches.md) · `6f9cec8` | In a connected physical graph inside a 3-connected host mark all $z$ sites with lost incidences. A path of price $p$ with no terminal price in $(p-g,p)$, either parity, gives a geodesic interval $I$ in a section $F$. Its outside labels lie on the discarded tails. For ambient maximum $B$, $g\ge\eta B$ and $z=O(B^{1-\delta})$ with fixed positive $\eta,\delta$, one gets $d=\Theta(B)$, $u=O(z+B^{4/5})$ and $\lvert Y\rvert=O(B^{4/5})$. The geometric extraction alone needs no dyadic exclusion. The approach results require the order and dyadic hypotheses. |
| Application of the width bound · `7272dee` | In that growing gap setting use $M=O(B^2)$ by the cleaned path bound. This yields $w=\Omega(B/\log^{205}(2B))$. Since every replacement extends along the fixed tails, $w\le B-p$. These inequalities leave room for a gap below $p$. The approach result gives more than $B^{1-\tau}$ disjoint approaches in each macroscopic subinterval for every fixed $\tau>0$, eventually. Ends in $Y$ may coincide. All but $O(B^{1-\min(.1,\delta)})$ members of a prescribed family can simultaneously be shortened to at most $B^{1-10^{-10}}$ with their designated ends. |
| [Polynomial interval](polynomial_interval.md) · `3fa22fc`, [recursive saturation](recursive_saturation.md) · `9b152dc`, [congruence](congruent_section_distance.md) and [parity](section_parity.md) · `d4a59a7` | In the embedded dyadic-free order class with $O(d^{1-\delta})$ **sites losing incidences**, $b/d$ tends to infinity at growing distance. Under $b\le d^{1+\epsilon}$, $\epsilon=\min(10^{-8},\delta/100)$, a whole integer interval $[a,c]$ has $a+d=o(c)$. A disjoint outside return of price $O(d)$ then closes an exact dyadic. A sparse $Y$ with many neighbors in $F$ does not ensure this damage bound. |
| [Ordinary amplification](logarithmic_amplification.md) · `ffa4245`, [uneven sumsets](uneven_sumsets.md) · `924bc9a` and [two-rail counts](priced_two_rails.md) · `a26a8a4` | Refer to the stated independence, width, gcd, multiplicity and degree conditions. Signed growth is a counting tool. For a traversal one needs an ordinary sum of choices on distinct compatible supports. [Single-spectrum estimates](polylog_terminal_count.md) charge actual low-degree sites. |
| [Linked obstruction](linked_obstruction.md) · `18a406b` and [long approaches](long_access_cut.md) · `34e595c` | Context for why disjoint access alone is insufficient. Linked weak records on an optimal packing must evade the [adjustable-source](adjustable_sources.md) argument, which requires simultaneous bounded changes at the origins. [Source reserves](source_reserves.md) and [deepest price](deepest_price.md) detail the conditions. |

## Where the implication stops

The missing step is **an additive bound that can be spent through nested cuts, or a direct supply of compatible length choices**. The current theorem at one cut gives $m\le23q(K)$ with $q(K)=\lvert K-K\rvert-1$. For a retained spectrum $K'$ it does not give $m\le C(q(K)-q(K'))$. An unchanged difference set could otherwise be counted repeatedly. The shortfall proof has an actual decrease for width. Width alone permits a sparse spectrum. Even large cardinality and gcd one do not by themselves locate an interval at a specified offset.

For a future session the most local question is whether the available signed counts accumulate in one exterior-labelled section with few marks and labels. A **candidate only** is

$$
\lvert 3K-K\rvert\ \gtrsim\ d/\log^C(2M)
$$

under the width theorem's full hypotheses, $u+\lvert Y\rvert=O(d^{1-\delta})$, fixed $\delta>0$, with $K$ the actual simple terminal spectrum and $3K=K+K+K$. No such estimate in this generality is proved here. First isolate the precise charge for one retained side and test it against actual nested two-rail choices. A new proof would still have to supply independent ordinary menus, a correct parity and range, and an exterior return meeting each chosen path only at its endpoints. A bound on largest gaps does not guarantee an exact dyadic hit.

Other limits to carry forward are the finite minimum issue above and the passage from these embedded, two-terminal graphs to the unrestricted target. There is no universal cubic reduction here. A proper nonempty induced subgraph of a connected cubic graph cannot preserve minimum degree three. The [rotation obstruction](rotation_barrier.md) and its [check](rotation_verify.txt) document an earlier failure of a terminal shortcut. A counterexample to a selection rule never certifies a dyadic-free minimum-degree-three graph.

## Verification and replay

* **Written proofs.** Both elementary bounds, the ladder and the width argument received separate proof readings under their cited inputs. The reviews checked the greedy count, signed identities, order of the two paths, endpoint avoidance, cutoff escape and cost accounting. The full dependency tree has no new independent kernel certification. The nested ladder and exterior-width arguments use prior graph comparison results.
* **Finite evidence.** [check_rung_differences.py](check_rung_differences.py) builds both rails and all matching edges, using three deterministic positive-integer price schemes. It exhausts the simple terminal spectrum by DFS for every permutation from one through seven rungs, $3\sum_{i=1}^7 i!=17{,}739$ priced hosts. It checks the inequalities, recursive windows, signed identities, actual adjacency, vertex simplicity and exact prices. The 48-rung control has four inversion windows and witnesses 5, 10 and 9 different differences respectively. That control checks selected paths only. No enumeration here certifies a graph as a counterexample or tests the entire asymptotic width argument.
* **Receipt.** The Python 3.14.7 run exited zero. A second replay from the fetched `7272dee` script blob reproduced every line of [the saved receipt](check_rung_differences.txt), including the interpreter version. The checker uses the standard library. Run with assertions enabled. With a different compatible interpreter only the version line is expected to change.
* **Formal status.** No Lean theorem, build or axiom audit was added for these arguments. [Historical verification](../../outputs/VERIFICATION.md) and the [December 2 pinned replay](../../handoff-2026-12-02/VERIFICATION.md) identify the individual older declarations and their axiom checks. For example the earlier bipartite descent audit reported `propext`, `Classical.choice` and `Quot.sound`. It provides no kernel check of these rail lemmas or of #64.

For a fresh, small checkout use the following commands. In an existing checkout record `git status --short --branch` and fetch first. Do not reset local work. The optional sparse selection leaves the historical archives in Git.

```sh
git clone --filter=blob:none --sparse --single-branch --branch research/erdos64-astra63 https://github.com/EvanDashRust/Conjecture-Killers.git erdos64-review
cd erdos64-review
git sparse-checkout set Research/Erdos64/work/astra63
git log -4 --oneline
git rev-parse HEAD
git ls-remote origin refs/heads/research/erdos64-astra63
git show --stat 7272dee30ad8dd0f083a7600af482cd78e212f31
cd Research/Erdos64/work/astra63
python --version
python -B check_rung_differences.py
```

## Preserved work and navigation

* The research branch holds the earlier work in commit order. [RESUME.md](../../RESUME.md) indexes recent arguments, [the preceding consolidated review](continuation_23.md) maps the older proof obligations, and [the catalog](CATALOG.md), [topic record](../../ASTRA_PROGRESS_23.md), [Vivian checkpoint](../../Vivian_Research_Checkpoint.md) and [research export](../../EXPORT.md) lead to earlier investigations, corrections, formal files and archived experiments. Older priorities are historical.
* [888e9845267b3ca70200a13ec97ef1c26d307ac5](https://github.com/EvanDashRust/Conjecture-Killers/commit/888e9845267b3ca70200a13ec97ef1c26d307ac5) preserves 15 earlier outstanding notes, programs and receipts. These include [turn controls](turn_cone_controls.md), [opposed rings](opposed_ring_routes.md), [triple width](triple_detour_treewidth.md) and [port means](separated_port_mean.md). The matching graph6 inputs [fractional_turn_atlas.g6](fractional_turn_atlas.g6) and [fractional_turn_atlas3.g6](fractional_turn_atlas3.g6) are preserved with this handoff, with 172 and 157 records. The older [fractional probe](fractional_turn_probe.py) imports Z3. The two atlas files are separate from the order-specific inputs named in the earlier turn receipts. No legacy experiment was re-certified in this closeout. These files are outside the proof of the two elementary inequalities.
* For the exact history since the last consolidated review, run `git log --oneline 5827e73..HEAD -- Research/Erdos64` from the repository root. The proof and receipt can be recovered independently of any old ZIP. Local bytecode and installed packages are unnecessary for replay.

## Restart prompt

> Open `Research/Erdos64/RESUME.md` and `work/astra63/TwoRailHandoff.md` on `research/erdos64-astra63`. Fetch the branch, inspect newer work and preserve local edits. Start from the arbitrary-order two-rail results at `7272dee`. Read `rung_differences.md` alongside `rung_budget.md` and `exterior_width.md`. The precise missing implication is accumulation of usable price growth under nested cuts with repeated exterior labels. Test the proposed charge on physical graphs before relying on it. Keep spectra on the original terminals, record every lost incidence, and exhibit separately simple paths for signed estimates and compatible supports for ordinary sums. Distinguish the asymptotic one-defect comparisons from the finite unrestricted claim. No solution is certified at this checkpoint.

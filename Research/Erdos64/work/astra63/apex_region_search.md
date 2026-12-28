# A terminating local test with one unbounded apex

Use the graph G of [one-apex loss](apex_region_loss.md#setting), at fixed integers \(R\ge1,\Delta\ge3\), **omitting** the boundary inequality (1) of that note from the input. Its existence will follow in the termination proof. Count degrees in G without the apex. Arms are units or intervals \([a,2a+1]\) with independent choices, including when a is arbitrarily large. Here the **ordinary** edges, meaning those of G, are backed by a common genuine private physical restoration below N, with the through interval and gap requirements of [the bounded-gap round](gap_region_search.md). No such restoration is needed for the arms.

There is a terminating finite search giving an integer L with
\[
                                  |G|\le L(1+z) .                  \tag{1}
\]
The following details also allow bounded-range tests around the apex, and cost no numerical detour margin. The full search has not been run.

## Exactly which apex tests suffice

Only the following tests are needed on any simple path in G between distinct terminals with the two fixed arm menus appended.

* Its **chosen** sum interval, using a unit or the chosen weak interval on every edge, misses the dyadics.
* Its sum using the full ordinary menus and the same arms contains no integer interval of excess at least zero.

Indeed [one-apex loss](apex_region_loss.md) still follows under just these two conditions. The first suffices for the augmented weak graph and every marked-law transfer, including repeated traversals of a chosen arm at different price tests. Every actual ladder alternative uses the bare edges or a price in a chosen interval, and the four-position count uses such intervals too. The second condition supplies the [fixed omission bound](arm_chain_bound.md#the-fixed-omission-count) on the reference paths, their changed paths and the weaves. That proof uses the full ordinary prices only to build an interval of nonnegative excess in the event of failure. No isolated power outside the selected intervals is needed for this implication. Simple circuits within G continue to pass their full tests.

## Finite predicate

For integer \(s\ge128\) use \(S=2s,\ K=2^{\max(2^{100},(1000S\Delta)^{100})}\). Test all graphs on m sites through K with
\(1\le z\le 2m/s\),
and the degree bound and the two neighbor conditions of one-apex loss. Require the unmarked vertex degree conditions too. Include the terminal set explicitly. On ordinary edges use exactly [the four types](gap_region_search.md#one-finite-round) at s with that round's restoration, order, interval, prefix, gap and independent ordinary cycle tests. At a terminal use a unit, an interval \([a,2a+1]\) with \(1\le a\le\lfloor s/4\rfloor\), or the same interval with unknown integer \(a>\lfloor s/4\rfloor\).

Check the chosen sum condition for **all** terminal pairs and simple paths. Check the second apex condition for paths avoiding ordinary type 4, using the recorded complete or prefix menus. No extrapolation above a prefix is made. All these constraints can be decided jointly.

For the chosen condition the [binary carry test](gap_region_search.md#finite-elimination-of-all-unknown-widths-together) includes a variable for each large arm. A finite interval on the other edges can simply be tested at every value. For the full-menu interval condition on a path with no ordinary type 4, let its distinct through totals before appending arms be \(x_1<\cdots<x_j\). Write their added arm interval as \([A,2A+c]\) where each active arm contributes one to c and a bare one contributes minus one. Forbid each pair of indices \(i\le l\) satisfying
\[
                    c+x_l-2x_i\ge0,\qquad
            \max_{i\le v<l}(x_{v+1}-x_v)\le A+c+1.               \tag{2}
\]
The empty maximum is zero. These are exactly the translated intervals which overlap or abut throughout that range and together reach the required excess. Every interval in the sum is contained in one such connected run. Avoiding (2) puts only upper bounds on A when the first inequality holds. Since all summands are positive, any variable in such a bound can first be enumerated in a finite range. The remaining unknown variables are handled by the same carry test as before.

If every round has a candidate, then \(m\to\infty,\ z=o(m)\). Pad to three damaged sites if necessary for the limiting argument, then add the apex as an extra marked site, with one edge per arm, only to apply [weak interval tightness](weak_activation.md). The two neighbor hypotheses give three neighbors off the new damage, and sparsity holds with the apex edges counted. Thus ordinary type 4 accounts for \(o(m)\) edges. Delete them and mark their ends, leaving all sites. All required apex tests on remaining paths hold, and the margin with some common positive value holds as in [the original termination proof](gap_region_search.md#why-a-round-terminates-the-search). All remaining menus are now finite. For any subset U avoiding the surviving terminals and damage, take U and its distinct outside neighbors, marking the latter. All unmarked stars persist and retain the three-neighbor condition. The real part is a subgraph of the tested restoration below N. Every numerical edge remaining has maximum above s. Thus the [numerical extension of bounded-degree loss](gap_marked_loss.md#statement-and-comparison-licenses) supplies a **single** C with \(|U|\le C(1+|\partial U|)\), eventually for all U at once. Its threshold depends only on the shared data. This supplies the last input to the version of one-apex loss just verified and gives a contradiction. Hence the first empty round is computable.

## Forward use

A convenient output from an empty round is
\[
                             L=4S^3.
\]
Pad the damage at small cost if needed. For now suppose there is a marked site in every connected component. If \(m_0\) is the input order and the padded damage is at most \(m_0/S^3\), use [two-neighbor extraction](apex_region_cutoff.md). The absence of a two-edge path between undamaged bivalents follows from the chosen endpoint test on that path. Take the original terminal options in the extracted graph. Every unmarked site retains all its old incidences, and the neighbor conditions pass. At least one site in this nonempty output is marked since a set with no losses would contain an entire original component. Recording the ordinary menus by the four types only removes options. This gives a candidate, impossible. It suffices to have the two apex tests in the input on paths of at most K logical steps. The extraction and the tests in the small graph use no longer path.

For arbitrary inputs every component already contains a mark by the two-neighbor condition without a complement exception. If the convention allows a three-site complement exception, pad to at least three sites once, so this argument still applies. Orders at most three also satisfy (1). This proves (1). The following useful local form follows by the identical proof. For a graph with **a specified marking that meets every component**, even if a complement exception is allowed, its order is at most L times the number of marks.

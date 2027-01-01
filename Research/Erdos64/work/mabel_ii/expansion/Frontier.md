# Operation Vise · expansion contradiction

1 January 2027 UTC. **Open.** No unconditional absolute vertex ceiling or counterexample. We use n for the minimum order with minimum degree three, then minimize edges. N is the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), so \(N\le n\le2N-1\) if finite. M used in the [earlier front](../MabelRestart.md) counts logical slots. It is not a bound on the physical order.

[Restart and dependency map](Restart.md) · [Replays](replay_expansion.txt) · [Earlier front](../MabelRestart.md)

## Finite-order scope update

[The new trial bound](expander_five_elevenths.md) gives, for **every fixed \(0<a<5/11\)**,
\[
             \boxed{\alpha(X)\le C_a\big(d/u+u^{-a}\big).}
\]
Here X is any simple dyadic-free graph of order \(2\le u\le2N\) with d vertices below degree three. A numerical cutoff N is enough, provided the one-defect test holds strictly below it. This uses the written [finite local ingredients](expander_finite_test_rate.md#5-inputs-and-scope), with no evaluation of \(C_a\). The reduction uses [a minimum theta compared with a geodesic](expander_geodesic_gap.md), [ordinary counts inside a chain](expander_chain_scale.md) and [simultaneous comparison across many links](long_links.md). The last step pays the actual shared poles only once. For [four ninths](four_ninths.md) this suffices directly. For five elevenths cut edges of the light incidence graph and reoptimize visits inside the whole participating groups, paying only the sites they share. The [three-rail obstruction](expander_snake.md) rules out a linear light diameter using the short theta hypotheses alone. It has bivalents on subdivision. [The group checks](expander_groups_checks.txt) include direct cycle enumeration on that example. See [the finite checks](check_uniform_band.txt). A separate [near-doubling window](uniform_band.md) uses [two simple cycles](phase_route.md) to escape a power endpoint.

[Vivian 804](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md) locates a uniformity issue in the older all-scale exponent and the ordinary multiplicative margin feeding the signed slope. A denial along unbounded orders below a fixed N can become vacuous at finite N. Absorbing all orders up to \(2N\) need not furnish a constant usable to bound N itself. **The new trial bound avoids both inputs.** For earlier results relying on those engines, including the basis moment, robust rank and earlier expander refinements, keep the uniformity proviso until their respective transfers have been checked. The [ordinary slope](shared_margin.md), [damaged transfer](shared_margin_damage.md), [stationary reduction](shared_margin_stationary.md) and [restricted circumference theorem](radial_uniform_power.md) give separate local repairs under their indicated written inputs. In particular the last one requires \(w^2<N\). No unrestricted use of that inequality at the minimum is licensed. [Vivian 806](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md) supplies a separate qualitative fallback.

## Current gap

At either actual physical order minimum n the new result gives \(\alpha(G)=o(n^{-a})\), and a balanced separator of size \(o(n^{1-a})\), for each fixed \(a<5/11\). Apply the estimate with a slightly larger exponent. The partition at scale s costs \(O_{a,\epsilon}(n s^{-a}+d(n/s)^\epsilon)\) names counting repetitions for every \(0<\epsilon<a\). This still allows the global connectivity lower bound \(1/\lfloor n/2\rfloor\), doubled if 2-connected. A cutvertex at an ordinary minimum attains the former by the equality of the two sides.

An eventual lower bound \(c n^{-a}\) for one such fixed a and \(c>0\) would imply an absolute ceiling. It would also suffice to find even one induced region on \(u\to\infty\) vertices with \(\alpha\ge c u^{-a}\) and \(d=o(u^{1-a})\) as the order grows. No such lower bound has been proved. For a fixed positive lower bound \(\alpha_0\le1\) above order \(n_0\), [the independent effective estimate](expander_finite.md) gives
\[
  \alpha(G)\le2^{16668}\lceil\log_2(2n)\rceil n^{-1/3},
  \qquad n\le\max(n_0,2^{220000}\lceil1/\alpha_0\rceil^4).
\]
Only the latter inequality assumes the additional lower bound. No unconditional ceiling or exclusion of any specific large first witness follows.

The [earlier three-sevenths argument](three_sevenths.md), [compressed expansion estimate](expander_compressed.md) and [two-fifths result](expander_two_fifths.md) use different arithmetic budgets. The [actual-offset accounting](expander_activation.md) is needed whenever the exterior option of a physical switch can be shorter than its internal option. [Finite price checks](check_price_batches.txt) and [graph tests](check_gap_support.txt) cover the local operations.

## New unrestricted pressure

[The pathwidth charge](pathwidth_charge.md) strengthens [Vivian 798](https://github.com/EvanDashRust/Conjecture-Killers/blob/df1315bd/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-798.md) to arbitrary degrees with a power independent of pathwidth. In any 2-connected region of order v at most the ordinary minimum with z marked sites containing every low site, pathwidth p off the marks implies \(v\le A^{\delta^{-p}}(1+z)\). In particular every block in the simultaneous selection below must have private pathwidth at least \((\ln\ln R)/\ln(1/\delta)-O(1)\). A bounded pathwidth on one such block at all scales would suffice for a ceiling.

**A change in exponent after arbitrary vertex deletion.** Let \(0<\delta\le1/4\) be available in [all-scale paths](../../astra63/all_scale_paths.md#1-the-result), \(\tau=\delta/4,\ \beta=1/2+\tau^2/10^5\). For a graph of order \(v\le2N\), delete h sites and prescribe one pair per selected remaining component. [Signed power](signed_power.md) gives
\[
    \sum_{i=1}^m(c d_i-E_i)_+\ll z+v^{1-\beta}(1+h+m)^\beta .
\]
Here z counts original low sites in those components before deletion, d uses actual distance after deletion and E uses actual consecutive path prices. This improves the earlier exponent below 1/2 on the deletion fraction to one strictly above it. [The rank transfer](robust_rank.md) yields a linear second moment of minimum cycle basis lengths even after deleting \(n^\zeta\) **arbitrary** sites in a true minimum, for every \(\zeta<(2\beta-1)/(2\beta)\). [The price proof](moment_apex.md), [assembly](moment_deletion.md), [rational controls](check_signed_power.txt) and [support optimization](minimum_support.md) separate the assumptions. The exponent is unevaluated. The proof of the bound after deletion was checked for coincident starts of arms. [Both ends are omitted](moment_apex.md#3-the-matching) before charging their disjoint open paths.

At zero deletion cost [the stronger basis tail](expander_basis_moment.md) is
\[
        g_L\le \tau_L\ll n L^{-q}\ln^{2q-1}(2L),
              \qquad q=1+1/(1-\delta)>2 .
\]
This pays [the repeated openings](radial_filtration.md), [real short paths at an entire cut](shared_cut_returns.md), and [the order of returns at high sites](shared_turns.md). A single fixed L with \(C D_L L^{-q}\ln^{2q-1}(2L)<1\) using [the computable opposing coefficient](radial_rank_cutoff.md) would suffice for a ceiling. This has not been shown. [The branch with odd divisibility](expander_short_modulus.md) applies the robust rank to the expander proof. Its price cutoff alone does not give full stabilization.

[Most vertices in expanding blocks](extremal_banks.md) now joins the two sides at a variable scale. Use any positive partition exponent a available above, including \(3/7\). For \(0<\eta,\mu<1/4\) and \(n\ge4s,\ s=\lceil R^{(1+2\eta)/a}\rceil\), almost the entire minimum lies in the disjoint private parts of genuine 2-connected regions K. The omitted fraction is
\(O(R^{-\eta\log_2(6/5)}+R^{-\mu}\sqrt{\ln R})\). Each region has order v, internal expansion and marked count z satisfying
\[
        R^{1/2-\mu}\le v\le2s<N,\qquad
        \alpha(K)\ge c/(R^{1+\eta}\ln s),\qquad
        2\le z\le2+vR^{-1+\mu}.
\]
All nonmarked stars are full. A smaller block with \(v<R^{1-\mu}\) is necessarily an ordinary two-terminal body. [The stronger block count](expander_bank_return.md) allows the lower size \(R^{(q-1)/q-\mu}\) at omission cost \(O(nR^{-\mu}\ln^{(q-1)/q}(2R))\) for that step. [The review](shared_review.md) explains why a hinge seeing its own exterior label has to be included in the tested set. The original count uses [Vivian 794](https://github.com/EvanDashRust/Conjecture-Killers/blob/26f702c9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-794.md) on one ambient host at a time. [Ambient extremality](ambient_extremal.md) gives the internal lower bound from the **exterior** count. [Disconnected examples](disconnected_side.md) pass any prescribed finite list of small dyadic tests, and [component entropy](shared_components.md) quantifies repeated use of a label.

[Disjoint adjustable cycles at every fixed depth](crossing_packing.md) give \(n\le C_K(1+|X_K|+\nu(E_K))\) for every root and fixed K, where \(X_K\) counts jump sizes above K and \(E_K\) horizontal heights above K. Here \(\nu\) counts a matching. For any fixed number of trees the long-edge witnesses can remain on the same adjustable simple cycle. This also works inside each block above. [An elementary estimate](radial_five.md) gives \(\tau_5\ge1+n/54\) at an ordinary order-then-edge minimum. The lower coefficient for growing L remains uncontrolled.

[Only two event types are needed](two_events.md). At any root, for a set S whose closed neighborhood contains no merger of jump at least five and no horizontal edge of mandatory height greater than two, one has
\[
                          |S|\le111505|\partial S|
\]
for every nonempty proper S in the true minimum. This theorem imposes no triangle, degree-bound or radius restriction. The collective version counts only **distinct** long-merger vertices and a vertex cover of the deep horizontal edges. It uses a computable but unevaluated boundary coefficient. [The block count](arbitrary_shallow.md) and [the bivalent entrance](shallow_pole.md) with [the hand closure](radial_pole.md) supply the geometry. An [independent replay](check_shallow_spare.txt) checks the alternative small-radius proof. [Clipped-tree checks](check_two_events.txt) cover the actual change of root.

## Current bounds

* Expansion of the minimum is at least \(1/\lfloor n/2\rfloor\) by connectivity. A side having only one exterior vertex costs at least \(N-1\) internal sites. Use [the two-side equality](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) if the minimum has a cutvertex. Otherwise the immediate lower bound is \(2/\lfloor n/2\rfloor\).
* [The physical expansion upper bound](expander_finite.md) is \(2^{16668}\lceil\log_2(2n)\rceil n^{-1/3}\), including arbitrary degrees. Its proof uses the indicated finite path and switch inputs. [The partition](expander_partition.md) gives balanced separators of order \(O(n^{2/3}\log n)\) and a depth \(\lfloor\log_2(n/(4s))\rfloor\) hierarchy at fixed terminal scale s. Its unions need not be connected.
* [The local lower bound](clean_boundary.md) gives \(|S|\le568|\partial S|\) when the closed region avoids long mergers, deep horizontal edges and triangles, at **any** root of the ambient graph. This uses no excess-degree bound. Its [transversal version](clean_boundary.md#6-a-transversal-version-at-the-true-minimum) forces disjoint exceptional events linearly often inside every weakly separated region of a sufficiently large minimum. The coefficient and cutoff from the boundary program are computable under its written inputs and unevaluated.
* [The direct child count](radial_count.md) needs no order premise. [The potential](radial_triangle.md) leaves triangles entirely uncharged when paying excess degree instead. In particular \(n\le54+22z+106\sigma+70x+44e\) under only C4 and C8 exclusion, with notation there. The stronger result above uses 2-connected blocks of a padded graph and high-vertex independence at an edge-minimized order minimum.

* [Earlier expansion rates](expander_network_review.md) improve the upper estimate to \(o(n^{-a_*}\lceil\log_2(2n)\rceil^{29a_*})\), where \(a_*=1/(3-2\delta)\) for the [endpoint exponent](expander_endpoint.md) with the all-scale \(\delta\) decreased to at most 1/10. Alternatively use \(a_*=(1+2\beta)/3\) with [the block path input](expander_block_input.md). These rates use unevaluated constants. The [low-site ratio must diverge](expander_escape.md) at the corresponding power below the endpoint on growing 2-connected regions of vanishing low-site density.
* [Single-apex tests](shared_extremal.md) reduce concentration at a sparse set of labels with relative inverse size R to orders \(O_\alpha(\ln^3 R)\) at each fixed positive incidence fraction \(\alpha\). [The logical comparison](shared_core.md) constrains the sum of the inverse price cutoffs needed to sustain such concentration. Neither argument yet rules it out.

* [A root-independent test](radial_free_edges.md) gives \(|U|\le69|\partial U|+23|D|\) with D the U sites incident to some ambient edge outside both triangles and pentagons. [The marked variant](radial_marked.md) handles repeated attachments to one deleted site. [Weighted selection](shared_escape.md) can preserve prescribed families of actual connected supports. [Star pairing](shared_pairing.md) covers every even choice of spokes at a noncutvertex by simple cycles mutually disjoint off that vertex. No choice of how the pairs match is inferred.

* [The local split test](radial_local_stars.md) forces a positive proportion of sites split between short-cycle classes on every weak side for each fixed threshold. [The local upper tail](radial_local_tail.md) measures the opposing rate at the side's own order. [The concrete matching at length five](radial_labels.md) uses an evaluated coefficient \(3000000\cdot115^9\), with no order exception. [A fixed edge can be retained](radial_reserved.md) on the cycles giving independent changes.
* [A common profile of returns](bond_profiles.md) pays all breadth-first levels at once. [The nesting argument](turn_nesting.md) gives a strict power below a square root for the length of a single series class. [Activation at hubs](shared_activation.md) works for any list of prescribed spokes. [The sparse-center theorem](shared_private.md) gives linearly many true adjustable cycles private off an enlarged set of hubs when that set carries a linear number of incidences. [The fixed subcubic tree](shared_rotations.md) preserves selected open paths. These conclusions still allow a hub to occur on many different cycles.

## Other restrictions

* For every fixed L, [the rank theorem](radial_rank.md) forces a linear number of independent cycle directions beyond L. [The effective version](radial_rank_cutoff.md) keeps a separate coefficient for each L. [A sharp example](radial_cycle_check.txt) explains the short-cycle adjustment width.
* [The stronger expansion power](expander_power.md) gives \(O(n^{-a})\) with \(a=1/(3-\delta/32)>1/3\) using the prior, unevaluated [disjoint-path exponent](../../astra63/all_scale_paths.md). This gives a [balanced separator](expander_power_partition.md) of size \(O(n^{1-a})\). The [adversarial review](expander_review.md) includes an overlap failure and its correction. This asymptotic result gives no finite value for its order threshold.
* A weakly separated induced region must be dense. In particular [the strict deficit bound](shared_strict.md) gives \(|\partial A|\ge |A|/412002\) if \(e(A)\le4|A|/3\). [Folding a sparse set of labels](shared_fold.md) reduces the high-incidence escape to genuine single-apex pieces at explicitly bounded orders for each fixed tolerance. These are separate tests. The expansion contradiction still requires a way to exclude dense internal regions carrying the two surviving event types.

## What would give a ceiling

A fixed expansion lower bound \(\alpha>0\) for all minima past \(n_0\) would give
\[
                      n\le\max(n_0,2^{220000}\lceil1/\alpha\rceil^4)
\]
by [the explicit cut licence](expander_finite.md#1-the-finite-result), for \(0<\alpha\le1\). One qualifying induced region of order \(u\ge2^{50000}t^3\lceil\log_2(2u)\rceil^3\), expansion at least \(1/t\) and strictly fewer than \(u/(128t)\) low sites suffices. Its order guard holds for every induced region in a true minimum. It would also suffice to exceed the displayed upper bound eventually. Neither the radial count nor a weak separator supplies this hypothesis. Their joint consequence is a necessity for many exceptions. The next question is how to exclude or charge them to the exterior at the actual constants.

## Dependency and replay

Start from [the audit of 746–748](expander_audit.md), [the finite alternative](expander_finite.md), [its hierarchy](expander_partition.md), then [the audit of the mandatory hull](radial_audit.md) and [the joint incidence proof](two_events.md). Vivian inputs are pinned to [main at 2aecaa89](https://github.com/EvanDashRust/Conjecture-Killers/tree/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25), Astra to [restart 80](../../astra63/ViseRestart80.md) at 4f1a3192. The subsequent combined block count also uses 794 at main 26f702c9. Run Python 3.12 with assertions on and [the existing requirements](../requirements.txt).

~~~powershell
python -B replay_expansion.py --full --jobs 3
~~~

The individual original checks can also be run directly.

~~~powershell
python -B check_clean_boundary.py
python -B expander_checks.py
python -B expander_power_checks.py
python -B shared_check.py
python -B radial_cycle_check.py
python -B radial_check.py
python -B check_two_events.py
python -B check_shallow_spare.py
python -B radial_vivian.py --full
~~~

Compare [local cut controls](check_clean_boundary.txt), [expansion budgets](expander_checks.txt), [child states](radial_check.txt) and [pinned Vivian computations](radial_vivian.txt). The spare replay compiles the pinned C source with ziglang 0.14.1 or the compiler selected by the CC environment variable. The last uses Node.js and the pinned main objects from Git. The finite controls are separate from the general arguments.

For the checked run use `python -B replay_expansion.py --full --jobs 3` from this directory. The [driver](replay_expansion.py) compares all listed outputs with the committed receipts. [Full replay](replay_expansion.txt) passed on 1 January 2027 UTC.

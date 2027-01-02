# Dependency and uniformity ledger

## Numerical convention

All graphs are finite and simple unless a contracted graph is explicitly described. Length is edge count. Dyadic cycles have lengths \(4,8,16,\ldots\). N is the least order of a nonempty dyadic-free graph of minimum degree at least two with at most one bivalent vertex, or infinity if absent. The *local numerical test* through an integer \(s<N\) is that no such graph on at most s vertices exists. It permits comparisons strictly below N. It does not assert their conclusion at equality.

For an actual H choose least order N, then least size, then prefer a bivalent vertex. An ordinary counterexample qualifies. Conversely, if H has a bivalent q, identifying q in two copies makes an ordinary counterexample with \(2N-1\) vertices, since a simple cycle cannot cross a single joint. Thus bounding N and excluding the resulting finite range would suffice. A ceiling alone leaves a finite problem.

The minimum is connected by component selection. At a cutvertex keep a component avoiding the possible defect and restore the joint, pruning the joint if a leaf. This contradicts minimality. Two high vertices cannot be adjacent by edge deletion. Without a defect every vertex is cubic. With a defect both its neighbors are cubic by deletion of the defect. The extra tie-break makes the no-defect branch 3-connected by [serial reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/serial_reassembly.md). No maximum-degree bound is carried into the other branch.

## Source pins

| Symbol | Revision and location | Role |
|---|---|---|
| V | [main through Pass 840](https://github.com/EvanDashRust/Conjecture-Killers/tree/8720daf43fdf468520363a7a15528927c97bfb08/Research/Erdos64/Vivian_Campaign_2026-12-25) | Vivian, Pass numbers refer to Pass-XXX.md |
| M | [Mabel II expansion](https://github.com/EvanDashRust/Conjecture-Killers/tree/b7e14cfe3e55edcac35d57645da9352011ce1d06/Research/Erdos64/work/mabel_ii/expansion) | M references use filenames in this directory |
| S | [Astra 63](https://github.com/EvanDashRust/Conjecture-Killers/tree/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63) | S references use filenames in this directory |

The three revisions were fetched separately. A file on a different branch need not exist at the base revision. These are dependency references, not a claim that every preceding proof or computational certificate was independently verified here.

## Independent levels of reliance

* **G** denotes finite graph arguments given here, with the numerical minimum comparison only where stated. The elementary bridge, incidence-tree, cut and obstruction arguments require no analytical power saving.
* **W** is V806 §2 via S/no_lines.md, with its finite tests, S/full_third.md and S/terminal_comparison.md. This is the qualitative bound for disjoint paths each within a nonbridge block. Its small-parameter constants can depend on the chosen tolerance. The underlying written and computer-assisted claims remain inputs.
* **R** denotes V808–809 and V815, using W, the strict-order unit passage and the additive three-edge margin. This yields the particular long ambient class at fixed thinness. V816–822 constrain its receivers and shifts. V823–840 analyze actual locks and arithmetic obstructions. No series-class ceiling is imported from them.
* **F** denotes M/expander_finite.md with the finite spoke, service, activation, projection and arithmetic inputs listed there. It gives an effective one-third test. It does not provide a numerical estimate of a sub-half constant.
* **E** denotes M/expander_half.md, especially §§2–5 and M/expander_finite_test_rate.md §5, with their finite local and physical activation dependencies. E applies at every fixed \(0<a<1/2\) separately. The marked partition uses the structural stop as well as the inequality.
* **B** denotes M/block_ratio.md, with the extra bounded-modulus step by the marked-slot route or M/shared_mark_groups.md. The latter uses finite weak paths and the fixed-modulus physical tests. E alone does not rule out \(d=\Theta(\alpha u)\).
* **P** denotes the distinct guarded route M/shared_margin.md, shared_margin_damage.md, radial_uniform_metric.md, radial_uniform_reserve.md, radial_uniform_power.md, radial_uniform_packing.md and radial_uniform_all.md with their written hypotheses. The restricted circumference step requires a comparison through \(w^2\), for example \(w^2<N\). Application at N goes through the small tests and packing result, never by applying the restricted estimate directly at N. P is an additional conditional input. The stronger serial estimates also use the fixed-ratio detour, menu counting and bounded donor.
* **T** denotes M/expander_terminal_majority.md and M/mass_terminals.md with the extra uniform path, service, powered apex and local modulus comparisons. **T+** also requires M/expander_common_front.md and the hypotheses of M/terminal_endpoint.md. These are the stronger terminal and depth routes. Numerical values of the exponents are not supplied by E.
* BC-STRONG, BC-WEAK and BC-RADIAL are separate **hypotheses**. V804 excludes absorbing the unknown finite range up to N or \(2N\) to manufacture an absolute coefficient. This applies equally to fixed-donor, geometric, terminal and stopping arguments.

## Interpreting asymptotic tests

A conditional contradiction on arbitrary large candidates abbreviates uniform inequalities or an extraction in a finite-test class, with constants chosen before the order. There is only one actual minimum order for the original problem if a counterexample exists. A vacuous sequence at that fixed order cannot justify an absolute bound. In particular a geometric premise must itself have uniform witnesses or a stated rate. A proof that \(u\to\infty\) suffices needs a guaranteed choice of u growing with the candidate, or a finite threshold on u attainable past a uniform cutoff. The bounds here do not change a fixed finite comparison into an unconditional resolution.

## First refresh

* [V through 843](https://github.com/EvanDashRust/Conjecture-Killers/tree/200ff6cb09ca493c675586fdc1d094371de17548/Research/Erdos64/Vivian_Campaign_2026-12-25). V841 treats complete inversion components and updates the arithmetic controls. V842–843 give low-witness protection, repeated hub projections and the repeated fan-word obstruction. None asserts BC-STRONG.
* [M at f0461c2](https://github.com/EvanDashRust/Conjecture-Killers/tree/f0461c2905b7ec0d24708909d65f00f0ccace195/Research/Erdos64/work/mabel_ii/expansion). New short-cycle relation, two adjustable sides, and the incidence forest with proper prices. The auxiliary adjacency relation does not preserve physical expansion. See [the update](MabelIntegration.md#short-cycle-update) for a balanced-only transfer.
* [The separator closure](SeparatorClosure.md) uses an extra boundary-name estimate. Its two versions keep the incidence and bin hypotheses. [The cut counts](CutAccounting.md) are combinatorial except for the conditional rates in §5 and the explicit restriction to an actual minimum in §6.

## Second refresh and detour guards

* [V through 846](https://github.com/EvanDashRust/Conjecture-Killers/tree/fdfbfd343cce3f97edc5f4889e7658741b14e49f/Research/Erdos64/Vivian_Campaign_2026-12-25). V844 tests translated grids at a common hub. V845–846 sort a near-saturated matching across many rails and eliminate ordered multiplicities in the low-cost regime. Their saturation or order hypotheses are not a consequence of edge-disjointness alone.
* [M at 5e27b38](https://github.com/EvanDashRust/Conjecture-Killers/tree/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion). The inversion results supply the finite four-ear classification and logarithmic truncated bound on the indicated strips. The marker and contact lemmas referenced in the new detour proof use this pin. S is unchanged.
* **D2** is the arbitrary-pair, strictly sub-N two-connected detour inequality in M/radial_uniform_detour.md §4 under all its guarded inputs. The implication from D2 to [connected and free-label detour](DetourBridge.md) at BC-STRONG needs just actual order minimality and the geometric arguments there. The BC-RADIAL version adds the strict ordinary unit pair. Neither implication uses the old unlimited-N circumference assertion. [The exact radial power](RadialConsequences.md) uses P and the serial size-price dichotomy, with a bounded donor and the uneven interpolation and linear terminal count as there. The new headroom result there uses the detour lemma and the two-access flow argument alone.

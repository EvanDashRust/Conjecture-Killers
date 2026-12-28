# Rigid atoms at fixed slot parameters

**Integrated conditional theorem, 28 December 2026 UTC.** Use N for the [one-defect order minimum](terminal_comparison.md#exact-reduction), allowing infinity. Use the actual full two-terminal bodies and private slots of [the physical decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). Fix \(J\ge1,\ \delta>0\). In a rigid atom, opened at its marker, require each real slot with maximum price \(b>J\) to offer all the integers in an interval \([l,u]\) with \(u-2l\ge\delta b\). The condition is on the **real slot**, including its actual joins. Require the opened expansion to be simple, dyadic-free, full at its nonports and of order below N.

Under the cited written graph, comparison, price, extraction and limiting-law inputs there is a finite \(B(J,\delta)\) bounding the order of the logical rigid atom. In fact the physical orders of these whole bodies are bounded at each such choice of parameters. The proof gives neither a computed bound nor an exclusion of one finite counterexample. Read [the quantifier check](finite_scope.md) before applying the conclusion.

## From a large atom to the common base

Suppose the logical orders are unbounded at these same parameters. By [the circuit inequality](nested_success.md#a-circuit-test-that-survives-a-fold), every circuit has mean maximum physical price at most \(J(1+1/\delta)\). Use [the opening argument](high_route_access.md#the-path-and-a-hypothetical-failure). A longest projecting physical cycle has unbounded length along a subsequence. Open it at a least-price used slot. The remaining fixed-end physical path P is longest for those ends and has order m tending to infinity. It visits linearly many logical sites. The parent marker and the opened slot are both absent. Take all their endpoints into the first sparse cut.

[Nonlocalization](true_nonlocalization.md) gives the tolerance used by [the ordered linkage construction](priority_separator.md). In particular its projected sparse reference tests and final separator preserve a base of order n with \(m=o(n)\). Root uniformly on this **logical base**, with uniformly integrable degrees. Keep the direct contacts and bounded group marks, and use [the second histogram](true_tier_capture.md#the-extra-histogram-for-a-possible-large-physical-lead) to detect a divergent physical maximum even when a leading slot alone is large. The enlarged visible graph has only finite extra groups attached to their respective base sites in the limiting component. The deleted set of visible outside labels is small on the n scale. Its cost on the m scale is not presumed small.

Use the union of the finite demands of [the untagged preparation](untagged_reduction.md), [the fixed-width schedule](unconditional_rank_cut.md#what-one-can-keep-fixed-at-the-end), [tagged preparation](tagged_infinite_block.md#the-schedule) and [successive paid stages](tagged_closure.md#reference-schedule). Include every fixed test against its specified earlier paid set at a fixed later stage. This uses the sparse-sequence estimates **before** fixing the budgets and before projecting the resulting cuts to the common base. The fixed-fraction cut itself is not a new input to a sparse-only theorem. Use the common slow diagonal, imposing the histogram accuracies for the price thresholds chosen at those demands.

## The cases

A tag means a genuine old success with divergent physical maximum, perhaps reached through a bounded failed part. Its presence anywhere in the rooted visible component is tested as an invariant event.

1. **No tag.** [The stationary price argument](stationary_bridge_price.md#restoring-the-physical-graph) reduces to the marked one-ended bare block. [The aggregate route estimate](overhead_completion.md) excludes the large change moduli without requiring bounded individual runs of exact transitions. The finite collar and already fixed patch thresholds finish the contradiction. See [the route audit](untagged_route_audit.md).
2. **At least one tag.** Use [the tagged case map](tagged_closure.md). The cases distinguish an infinite block, an infinite component of finite blocks with or without a continuing core, and a finite component. With a core, [variable turns](tagged_finite_map.md) and [exact turns](exact_continuing.md) need different proofs. Without a core, the [one-ended proof](one_end_tagged.md) uses actual retained names and the [finite-template proof](finite_motifs.md) uses repeated actual junctions. The transfer arguments are detailed in [the core audit](tagged_audit.md) and [finite audit](finite_audit.md). They are part of the hypotheses and proof of this combination. In particular [the clock](finite_orbit_clock.md) needs only finite realizations of each tested neighborhood, with no assumption of global finite covers.

Both positive-probability alternatives contradict the prepared law. This proves the logical bound under the indicated inputs. For each fixed bounded skeleton every real link lies on an actual circuit in the opened atom. The circuit mean therefore bounds every maximum. The [bounded-price order test](return_charge.md#an-entire-small-region) bounds each slot's physical order. A bounded simple skeleton has boundedly many links, so this gives the physical conclusion as well.

## What is still open

The conclusion has the form
\[
       \forall J,\delta\quad\exists B(J,\delta)\quad
       \forall R\in\mathcal R(J,\delta)\quad |V(R)|\le B(J,\delta).
\]
Here \(\mathcal R\) imposes the fixed-data and comparison hypotheses above. If N were finite, the order condition alone already precludes a sequence of such bodies growing without bound. There is no logical step from that observation to \(N=\infty\).

For one fixed route allowance A, [the lowest-violation argument](lowest_route.md) supplies fixed parameters \(J_A,\delta_A\) from proper descendants. The ceiling here bounds that particular lowest atom and the smaller controlled subtrees. It neither proves \(B(J_A,\delta_A)\le A\) nor supplies the same slot data one level higher. A proof for every finite N still needs a different descent, an estimate independent of that feedback, actual exhaustive coverage with an effective bound, or another exact-hit mechanism. See [the finite scope](finite_scope.md).

## Reproduction

Use this directory in the research checkout. Run the six Python checks in [the positive case index](tagged_finite_map.md#verification) and both in [the final tagged index](tagged_closure.md#reproduction-and-outstanding-implications), then run

~~~sh
python -B check_finite_motifs.py
python -B check_route_ears.py
~~~

Compare with their same-stem text receipts. These are finite controls of the arithmetic and geometry. They do not prove the sparse bounds or stationary limit assertions. This is a conditional written deduction with earlier computer-assisted inputs. There is no new Lean certification.

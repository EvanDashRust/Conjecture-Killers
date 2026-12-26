# Erdős #64 · Original folds and linked two-exit passages · 26 December

Fetch **research/erdos64-astra63** and inspect the worktree first. This follows the [finite checkpoint](FiniteHandoff.md), [prescribed path checkpoint](StableHandoff.md), [terminal cores](MenuHandoff.md) and [original quantitative gap](ReturnGapHandoff.md). Preserve unrelated work including the old untracked cache.

**No complete proof or certified counterexample.** The geometric results are written implications under the cited inputs. In particular the packing applications still use a 3-connected ambient graph with full stars off the loss set and growing orders at most the one-defect minimum N. This gives every finite comparison inside a contrary sequence. It cannot certify allowance past a specific finite minimum.

## Main route

1. [3f6fdd6](https://github.com/EvanDashRust/Conjecture-Killers/commit/3f6fdd69e499c21d81f9b9db1869c3e7962dc6a5) · [One path](path_menu_cut.md) and [packing the remaining core](packed_return_core.md). Failure of a long step-two progression allows a small cut leaving a bound for the **union** of all paths between selected endpoints off a given reference path. A second deletion or a longer progression of possibly larger step is available. These statements concern the two prescribed ends. The last progression can have an odd divisor in its step.
2. [33aea94](https://github.com/EvanDashRust/Conjecture-Killers/commit/33aea94166c91e26cc3cc870dab6f97dacb9fc41) · [Power-scale returns](power_returns.md), [pooled signed estimate](pooled_potential.md) and [the adjustable approach](gated_fold.md). A short ear with price maximum through \(D^{3/5}\) can provide the adjustment at a long arm of maximum scale D under the cheap menu and signed-size tests. On nested short turns, move **both long end choices** to one side of the cut. This frees the opposite side for the detours.
3. [5e3e7b7](https://github.com/EvanDashRust/Conjecture-Killers/commit/5e3e7b78e72083e52d807997e2a352aba7a92094) · [Split scales](split_prices.md), [bounded positive differences](bounded_difference_gate.md), [fixed root](fixed_root_difference.md) and [the failure tree](failure_tree.md). After bounded private approaches, even empty ones, all but \(o(m)\) **original** hanging components fold successfully. For polylogarithmic access all but \(o(m)\) failures have only bridges down to depth at most ten before their individually successful decorations. The key is to keep the original component as the price bound when choosing openings **in descendants**. Do not impose an access bound relative to each descendant. The two through choices at an available bivalent differ by at most six. [FailureTree.lean](FailureTree.lean) verifies the 13-state closure and nine-edge height bound after removing the implicit parent edge. Its graph hypotheses are a written reduction.
4. [3bb3aff](https://github.com/EvanDashRust/Conjecture-Killers/commit/3bb3aff44683cda6c7b4e1a6efc9bf9971a6f406) · [All linked two exits](two_exits_full.md) with a bounded menu and the off-A accessibility condition there. A large patch with an all-pairs bounded menu suffices. This removes the parity and price-count restrictions of [thin traversals](thin_traversals.md), even with arbitrarily costly hanging components. In [the nearly neutral case](neutral_weave.md), pair i before j has gain \(2(y_i-x_j)-(s_i-p_i)-(s_j-p_j)\). Moving a **fixed number** of ordered pairs reaches a wide grid. Separate cap comparisons then select two actual module arms at the same power and compatible bit. Charge any different end labels at the resulting doubled power.
5. [Consequences for the one-exit frontier](one_exit_frontier.md). For any sparse cut the bounded local patterns may now retain all their hanging pieces. An arbitrary family of disjoint approaches into hangers, with a long enough old suffix, forces many disjoint returns meeting the approaches at any prescribed depths up to the polylogarithmic scale in that note. A small transversal there would create a newly failing chain of bridges longer than permitted.

## Replay

From this directory with Python assertions on and standalone Lean 4.34.1 use

~~~sh
python -B check_path_menu_cut.py
python -B check_power_returns.py
python -B check_failure_tree.py
python -B check_neutral_weave.py
lean FailureTree.lean
~~~

All four Python receipts and [the incidence check](check_incidence_packing.txt) matched a fresh replay from the fetched 3bb3aff blobs. They are finite controls only. [Lean axiom report](failure_tree_lean.txt) · [earlier arithmetic report](residue_lean.txt). The quantitative gap and geometric lifting steps have not been formalized or independently refereed. The separate computer-assisted circumference exclusion now reaches **38**, without a graph order cutoff, in [circumference search](circumference_search.md). The other finite classifications and distinctions between minima are summarized in [the finite handoff](FiniteHandoff.md).

## Outstanding

A large patch in an actual two-exit location can be cut away, but large one-joint branches can still carry the entire patch supply used in [linked obstruction](linked_obstruction.md). A successfully folded component can still be arbitrarily large. Try to control extended approaches in the **bare** return core after retaining all the decorations. The logarithmic-depth marking statement gives no polynomial upper bound on the third price of the paired ears. Keep separate the unbounded-access problem, the host hypothesis and the need to rule out an arbitrary finite minimum.

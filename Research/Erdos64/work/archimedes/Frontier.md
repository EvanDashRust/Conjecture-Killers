# Operation Archimedes

Independent bridge work on Erdős problem 64. **Open.** The comparison object is the minimum in the one-defect class. In every asymptotic test, a threshold must be independent of its unknown order. The first snapshot is 2 January 2027 UTC.

## Strategic dashboard

| Question | Current answer |
|---|---|
| Does BC-STRONG suffice? | Open for genuine minima. It controls all private serial chains, including those outside metric balls. The number of blocks on a low-exposure side has a local square-root bound. |
| Does BC-WEAK suffice? | Open for genuine minima. It implies BC-RADIAL with the finite-test radial inputs. It need not price an arbitrary exposed chain. |
| Does BC-RADIAL suffice? | No general geometric implication, even with much faster ball growth, cubicity and 3-connectivity. The implication with all the minimum comparisons is open. |
| Strongest guaranteed lower bound here | For the entire 2-connected minimum, at least \(2/\lfloor N/2\rfloor\) with at most one low vertex. See the separate scale and terminal tests for stronger, conditional estimates. |
| What is missing? | At a growing scale one needs an obstruction to cheap separation that also accounts for low sites. Exactly, \(\sigma(G)/(d(G)+m^{1-b})\to\infty\) on some growing induced G, fixed \(0<b<1/2\). [Theorem 4](BridgeTheorems.md#5-a-single-balanced-cut-price-is-equivalent-to-the-primary-target) needs no extra block transfer. |
| Would that suffice? | Yes, with the specified version of Mabel's upper bound. None of the thresholds may depend on N. |
| Next objective | Test the geometry of real separator contacts and simultaneous path traffic on one low-damage region. |
| Direct contradiction? | None for unrestricted minima. A graph illustrating a failed implication does not refute the conjecture. |

## Reading order

1. [Dependencies and pins](DependencyMap.md) separate numerical comparisons from the stronger uniform hypotheses.
2. [Bridge theorems](BridgeTheorems.md) give the radial implication, the gain on general exposed regions and exact transfer tests.
3. [Obstructions](Obstructions.md) tests inference from growth, paths, cuts and degree data.
4. [Mabel integration](MabelIntegration.md) records the exponent thresholds and where they may be used.
5. [Vivian targets](VivianTargets.md) records sufficient additional statements and their limitations.

Changes on this branch are confined to Research/Erdos64/work/archimedes. No changes to the two active research branches or to main.

## Reproduction

Use Python 3.10 or later with the dependency in requirements.txt (tested on Python 3.14 with NetworkX 3.7). Run `python -B verify.py` from this directory. The adjacent text files record the exact deterministic outputs. The scripts test finite witnesses and inequalities. They do not prove a uniform theorem by sampling. A source refresh through [V841](https://github.com/EvanDashRust/Conjecture-Killers/blob/a6d32a8487d7498b73de48544ee6e4c5fef24ed4/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-841.md) updates the numerical obstruction status in MabelIntegration. All other source pins remain as in the ledger.

## New separator results

* [All near-minimum separators](SeparatorClosure.md). For a fixed pair of terminal sets, every inclusion-minimal separator within a fixed additive allowance of a sublinear minimum lies in a single sublinear set under the listed path and contact hypotheses. In particular the union of **all** fixed-order minimal cuts with two large full sides is sparse, even across crossing families. The full-host version does not need Broken Chain.
* [Cut accounting](CutAccounting.md). A cycle of length L meets at most \(4K^2L\) distinct three-edge cuts. This allows an unrestricted sum of prescribed turn costs, including repeated physical edges. A common list of actual returns also works in laminar hierarchies of arbitrary arity. The three-port comparison tests every shorter seam assignment.
* [Short-cycle update](MabelIntegration.md#short-cycle-update). At the new M revision it suffices to control first-exit load on one minimum balanced physical separator. The short-cycle relation is an auxiliary graph. The required load is unproved.

## Detour transfer

[DetourBridge](DetourBridge.md) uses the uniform arbitrary-terminal 2-connected detour inequality D2. With BC-STRONG, in **any connected real test** with z exposed sites, terminal minimum and maximum satisfy \(d\le\epsilon p+C_\epsilon(1+z)\) for every fixed \(\epsilon>0\). With the extra unit input even BC-RADIAL suffices, using the original H throughout. For an open component with arbitrarily many actual label sites, a fixed bound on every individual pair ratio then forces **some** proper distance at most \(C_R(1+z)\). No short exterior is needed. This is a new necessary condition, not a price interval.

[RadialConsequences](RadialConsequences.md) gives \( |B_L|/L^{1/(1-\delta)}\to\infty \) uniformly at all completed large radii under the guarded power and serial inputs, and the gap consequence with just the detour inputs. Even for a gap g whose lower endpoint is much larger than g, at headroom \(O(g)\) and \(o(g)\) exposure every surviving terminal edge has an individual low witness. There is a corresponding cut demand in physical edges. The unknown incidence load at repeated sites remains material.

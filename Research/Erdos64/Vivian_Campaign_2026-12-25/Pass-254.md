# Pass 254 — Lean-verified all-port eligible-module bank

**Unrestricted Erdős #64 remains OPEN.** This pass closes the substantial physical module-supply obligation in written Pass 250 in the exact pinned Lean environment. No unproved graph-theoretic local menu/gcd assumption is hidden in the bank theorem. The remaining large-core closure requires a formal local menu-difference theorem and full multi-block physical reservoir assembly. Finite qualifying cores and general higher degree remain separate.

## Main exact theorem

`VivianPortFlow.eventually_linked_module_bank`: for every fixed radius parameters r₀≥4·5354, radius≥5354, r≥s₀+radius+1, there is N. If a finite simple cubic two-edge-connected G has no simple cycle of length 2^k for k≥2, and W is a minimum qualifying core of order n≥N, then there exist actual reservoirs and **L^20 physically disjoint linked modules**, where L=ceil(log₂ n). Each module:

- has a connected cyclic induced shore C⊆W of order ≤5354 and a physical cut of 2, 3, or 4;
- is eligible, meaning every strictly smaller-cut connected cyclic small shore is disjoint from C;
- has distinct internal port vertices, one per outward edge, exact coverage of all cut incidences;
- has genuine simple, pairwise vertex-disjoint physical stems from every port to distinct allocated reservoirs, no interior stem vertex in C, and total stem length ≤k·augmentationBudget(n);
- has a protected thin vertex set of size ≤D=L^5, disjoint from every other module's thin set and every reservoir;
- uses its own disjoint four-index reservoir block (only actual k ports consume indices).

Unlike a counting conjecture or menu-only model, every module and all spokes correspond to real graph vertices, and the bank holds uniformly for repeated construction with previous thin sets excluded. No girth assumption is invoked. In addition, every subset S⊆C with |S|≥2 has physical cut at least the cut of C (eligible_subcut_ge_ports), with a cyclic component certificate if not.

## Proof chain

1. Parametrize RA fangtang's exact residual flow from five gates to an arbitrary positive port count. Extract all k disjoint physical paths. Reversal exception bound still charges one per used path.
2. Generalized physical-host residual growth and backward budget for up to 5354 center vertices. A stalled round with flow j<k produces a connected cyclic shore contained in R, containing C, of cut ≤j<k and order ≤5354. The test uses actual host edges, never artificial gates.
3. Enumerate the exact physical cut using Finset cardinality. Dummy labels come from an actual unused protected reservoir, are removed on extraction, and are never counted as physical edges. It is not assumed exterior neighbors are distinct; full flow resolves that obstacle or yields the smaller shore.
4. Descend strictly through intersecting connected cyclic shores with successively smaller cuts. Every previously covered vertex is within a bounded physical walk of some eligible shore. The halo inequality gives positive-density eligible population, and the uniform o(n) pruning loss ensures a new clean root at every stage.
5. Prove every eligible module has internal minimum degree at least 2 by leaf deletion, preserving connectedness of the remainder and forcing a smaller cyclic cut. Thus every physical port is a different vertex. Cyclic components and cut monotonicity also give the stronger nontrivial-subset cut bound.
6. Derive the larger backward budget directly, prove two-edge-connected hosts have physical cut ≥2 on proper nonempty sets, and allocate repeated modules with a fixed four-reservoir block per stage. The original source's asymptotic protection and reservoir limits suffice.
7. **Price arithmetic (conditioned only on actual menus):** fixed finite difference menus with gcd dividing 2 admit a uniform finite signed Bézout coefficient budget; pigeonhole exact equal menus without requiring identical topology. Every positive physical menu difference lifts through the same two module stems to genuine reservoir-to-reservoir simple paths. Signed switches concatenate with physically checked disjoint supports, net +2 gives an AdjustableFamily of one flip. The fan-gap and chord arithmetic are proven, but the actual local 3-fan/Plummer and two-port admissible-path theorems are not yet formally established. No conclusion that all modules have gcd dividing 2 in Lean yet.

## Independent checks

Lean 4.38.0-rc1 (4b0b4e9), Mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b, RA fangtang pinned source eg-large-girth-v1.0 (96e26f1f10ba1de172888af933c39a299ab52c5a). Parametric flow and adapted residual helpers retain source attribution. The full dependency cone (23,745 transitive declarations) was replayed by a fresh Lean kernel, standard axioms propext/Classical.choice/Quot.sound, zero unsafe or partial declarations. All files and hashes in [Lean254](Lean254/). No user Work/Codex job or paid compute.

The principal campaign independently advanced the finite side at [63ee6c5](https://github.com/EvanDashRust/Conjecture-Killers/commit/63ee6c518d9fb89ca50b3b587f14185cd37a2c7c): reported unconditional pentagon-packing inequality |F|≤45b for graphs partitioned into pentagons, period-three arithmetic Lean checked there. That written result is not part of this kernel replay; it excludes a substantial specific class of qualifying cores but does not force arbitrary cores to have that partition. Do not conflate it with the module-bank result.

## Build order and next obligation

Use the pinned source and Lean251–253 modules. Compile ParametricFlow, ParametricLinkage, PortStall, PortPhysical, EligibleShore, GlobalPortSupply, EligiblePorts, LinkedModule, ModuleSupply, EligibleSubcuts, ModulePrices, SignedSwitch, then KernelReplay254. The exact condition needed next is `P.menu.gcd id ∣ 2` for every linked eligible module P in a dyadic-free cubic host. Establish augmented connectivity and actual admissible two-port paths / three-fans and chordless-module exclusion, then formalize signed copies joining through actual reservoirs into three long routes. The large-core ceiling remains a written theorem, not a fully checked conclusion yet; finite minimal-core descent and general-degree architecture remain open.

# Constraint ledger

The [machine-readable record](constraints.json) is authoritative for individual specifications. Each row gives the import, status, exact object and statement, hypothesis and quantifier order, constants, ordinary incidences, selection rule, simultaneity and escape. Source IDs resolve through [DependencyMap](DependencyMap.md). A conditional classification includes written dependencies still awaiting independent end-to-end audit.

| Code | Meaning |
|---|---|
| U | Unconditional theorem with stated object hypotheses |
| C | Conditional theorem with named additional inputs |
| F | Exact finite implication |
| V | Computationally verified finite result |
| T | Candidate theorem |
| H | Heuristic observation |

| Key | Status | Source | Escape |
|---|---|---|---|
| Order | U | S terminal_comparison §Exact reduction | all finite tests |
| Series | U | V816 §1 | one reassembly at a time |
| Bank | F | V816 §3 | bank and disjoint complementary arc |
| Audit | F | V804 §§1–3 | all guarded results |
| Ratio | C | V850 §3 and M radial_incidence | after actual reassembly |
| Saturation | F | V859 §3, V860 §1 | same run only |
| Exposure | C | M leviathan_exposure §1 and V859 §§1–2 | pure incidence claims together under guards |
| ClassTransfer | U | V869 §§1–3 | BC-STRONG only for class transfer |
| Fold | F | V866–867 | each coloring separately |
| Tips | F | V868 §§1–3 | same Q and bank |
| Inherit | F | M leviathan_all_contacts §§1–2 | do not mix two bank systems |
| High | C | M leviathan_high_band §§1–4 | no common choice of pairs |
| Carrier | C | V870 §§3–5, M restart_power, restart_unweighted | same test domains |
| Product | F | A PairAllocation §§3–4 | all cross choices, no same-side packing |
| Ceiling | C | A CeilingImplication, M expander_half | no BC route in BC proof |
| Eastern | C | E+ unification/Density | ordinary estimates only |
| Fixture | V | Euclid FoldCompression §2 | same graph |

Any application must meet the complete JSON row and its cited guards. Archive listings are not independent certifications. The original n, the least one-defect N, strict comparisons, and limited-domain tests require separate rows whenever a transfer changes the attached hypotheses.

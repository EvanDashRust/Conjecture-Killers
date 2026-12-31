# Pass 690 — Radius-six outer row seven closes; first rank pruning for row six

31 December 2026 UTC. [Pass 689](Pass-689.md) completed rows 9 and 8 after the earlier closure of rows 17 through 10. This pass completes **row 7**. It also introduces and tests a safe decreasing-rank refusal on the next row. Rows 6 through 1 remain open, so radius six and the unrestricted conjecture are still open.

In parallel, Mabel's new [all-opening moments](https://github.com/EvanDashRust/Conjecture-Killers/blob/40191e03bc8ac421bf637a09b38c2c99d22b196/Research/Erdos64/work/astra63/all_opening_moments.md) give superlinear moment estimates summed across every actual opening in a physical derivation, including true maximum path and circuit prices after subtracting one specified largest immediate raw child. The largest-child exception is explicit, so the theorem is not yet an absolute volume ceiling. This is the more direct global-ceiling front, complementary to the finite local certificate below.

## 1. The completed seventh row

Use the radial seeds, valley-extension existence lemma relying on the radius-five theorem, exact reversal canonicalization, and two literal refusal mechanisms in [Pass 688](Pass-688.md). All root- and height-preserving radial states in row 7 were regenerated. The known exclusion of row 8 permits larger zero-path refusals.

There are 12,463 ordered seed graphs, 6,406 representatives under reversal, and 2,722 representatives with an immediate one-query closure. All remaining **3,684** representatives close by full recursive extension verification. For the final proof I reprocessed this entire residual list with one fixed, deterministic choice strategy: inspect the deficient nonroot sites in their existing vertex order, stopping immediately when a site has zero surviving options, otherwise use the minimum surviving count after inspecting all candidates. This differs from the earlier exploratory preference for lower height and early stopping at one option. It alters only the choice of the branching site, not the set of possible extensions at that site nor any refusal rule.

| Residual range (zero-based, half-open) | Closed seeds | Recursive proof nodes | Installed children | Max depth/order |
|---|---:|---:|---:|---:|
| 0–100 | 100 | 418 | 318 | 10 / 64 |
| 100–700 | 600 | 5,452 | 4,852 | 12 / 74 |
| 700–1,700 | 1,000 | 6,577 | 5,577 | 10 / 61 |
| 1,700–2,700 | 1,000 | 5,484 | 4,484 | 10 / 59 |
| 2,700–3,684 | 984 | 6,010 | 5,026 | 12 / 69 |
| Total | 3,684 | 23,941 | 20,257 | 12 / 74 |

The batches were checkpointed only after normal completion. All completed without a guard, an unclosed child or a deficient-site absence. There is no rank refusal in this completed row. In particular row 7 is now available as an ordinary longer-path refusal for row 6.

## 2. A safe repeated-row rank refusal for smaller p

The remaining lower rows have many incomplete stars and the naive recursive proof search can become expensive. The following generalizes the decreasing-rank technique from Mabel's [radius-five proof §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md).

Fix p. A coherent radial assignment on an ordered p-path of zero sites consists of a strictly ascending path from every leaf to the root of height six, with consistency after meetings. At height h=1,...,6 list the ancestors of the p ordered leaves, renaming the distinct ancestors 0,1,... by first appearance. This yields a sequence of six partitions, encoded as a fixed-format key. The canonical key is the lexicographically lesser key for the two orientations of the path. As in Pass 688, it determines the entire tree with the ordered leaves up to reversal. Put a fixed total lexicographic order on these finite keys.

Suppose a radius-six failure contains a p-path. Choose, over all actual p-paths and all coherent arm assignments in that finite graph, one with minimum canonical key. Its assigned radial seed is in our complete roster. At a partial embedded support, a **literal lower-rank refusal** is justified if it contains:

* an actual p-site simple zero path, and
* actual coherent higher-parent arms from these positions to the root, whose oriented key is already less than the initial canonical key.

Since the canonical key of the new path is at most its oriented key, this contradicts the original minimum choice. It does not matter if the initial seed key is not minimal among hypothetical seed trees, or if the smaller key's separate seed search has not already been completed. It matters that the actual putative embedding was chosen minimal among **realized** assignments. The general proof for a full row must cover every seed either by the ordinary certificate or by such a rank-aware search.

This is a global minimum-rank argument in a finite graph. It need not be assumed for an arbitrary embedded path when using any one partial proof in isolation. A bounded-neighborhood form would use a finite sequence of strictly decreasing realized keys and a suitably enlarged local radius, as in Mabel's three-position argument.

### The actual additional test

Before querying a deficient site on a recursive support, enumerate its simple zero-site p-paths. For each use three deterministic selections of higher parents; at each level choose exactly one higher neighbor per distinct current ancestor, maintaining consistency when arms meet. Prefer already selected higher parents; for new parent choices use each of first, last, and the option shared by the largest number of the other current ancestors, respectively. The latter is just a search heuristic. Compute the literal partition key of the resulting actual assignments and test strict decrease. If no tested assignment yields a smaller key, do **not** refuse by rank; use the original exhaustive valley-extension and cycle/longer-path rules. There is no need to enumerate every coherent assignment within a support, since only an exhibited smaller assignment is used.

The seed itself has a unique parent tree, so the canonical key computed there is exact. Every rank refusal follows actual rising edges and a simple zero path in the stored support. A support with no such witness is never declared closed on the basis of a guessed rank.

## 3. Preliminary row-six work, not a completed row

The six-site radial roster has 6,268 ordered seeds and 3,364 reversal representatives. Ordinary one-query verification closes 793 immediately, leaving 2,571 residual seeds. I ran the rank-aware solver just described on the first 100 residual seeds in ascending radial-generation order. All 100 closed, with 1,470 proof nodes, 1,370 installed children, 87 literal lower-rank refusals, maximum order 69 and maximum depth 11, zero guards. This is enough to test the new refusal method, not to close row 6. An alternate search of the same 100 with inherited path-refusal masks also closed them with the same node and rank counts. We keep the plain rank-aware code in this report to minimize dependencies. The remaining 2,471 residual seeds still need complete certificates under the same fixed rank order (or ordinary complete certificates, which never require a rank premise). No row-six larger-path refusal is allowed in row 5 yet.

## 4. Reproduction and status

[Self-authored replay](check_pass_690.js), [receipt](check_pass_690.txt). The script regenerates the complete row-seven seed roster, performs the initial degree queries, and checks every residual with the all-site selection strategy. It then reproduces the row-six one-query test and only the first 100 of its rank-supported residuals. A guard is a failure. The component routines ran in hosted JS with separately completed checkpoint batches; the combined replay entry is syntax checked. No repository scripts were executed, and no Lean certificate is claimed.

The complete radius-six outer rows are now **17 through 7**. Exactly six rows (6–1) remain. The arbitrary-degree global vertex ceiling remains open. 

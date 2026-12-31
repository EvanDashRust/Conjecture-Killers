# Pass 689 — Radius-six outer rows nine and eight close

31 December 2026 UTC. In [Pass 687](Pass-687.md) the bare sixth-sphere path cap was reduced to 17 sites and the full-star row 17 was closed. [Pass 688](Pass-688.md) closed the seven additional rows 16 through 10. This pass closes **rows 9 and 8**, including an independent corroboration of row 9. Rows 7 through 1 remain. The radius-six theorem and unrestricted Erdős #64 still remain open.

The known Mabel input is her finite [radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md). The latest reviewed global branch work is [the uniform path moment and raw ground prices](https://github.com/EvanDashRust/Conjecture-Killers/commit/0af2ae61d5c6a417207f3c3cd6c64a399ea38bda), which is a separate order-ceiling direction.

## 1. Exhaustive radial seeds

Regenerated the coherent-parent radial graphs through row nine: 57,020 insertion nodes. Each new zero-height leaf attaches by its fresh actual shortest arm to a tree anchor of positive height, and by a unit spine edge to the preceding leaf. A new cycle uses this new route and an actual simple old path between its ends. Thus the direct old-path test is exact. The tree-pair quick pruning only refuses the same test when its old path is a spine subpath plus the parent-tree passage. All observed counts agree with Pass 687.

The exact ancestor-partition canonical key and reversal equivalence from Pass 688 reduces the seed roster without discarding a different physical constraint. All representatives were considered; the proof checks degree shortages at nonroot sites, uses literal cycle refusals and longer zero-path refusals, and recursively installs every other valley-extension option. Earlier closed row 10 permits a ten-site zero-path refusal in row 9; the just-closed row 9 then permits a nine-site refusal in row 8. Neither row uses a rank shortcut.

## 2. Complete results

| Outer path sites | Ordered radial seeds | Exact reversal representatives | One-query closures | Remaining seeds, all recursively closed | Extra installed children | Max recursive order/depth |
|---:|---:|---:|---:|---:|---:|---:|
|9|14,482|7,364|6,829|535|4,649|85 / 15|
|8|21,965|11,308|8,684|2,624|15,672|91 / 20|

All guards passed on these rows. The total across the two is 36,447 ordered radial seeds, 18,672 isomorphism representatives, and 20,321 additional child nodes. These are complete proof searches, not merely counts of candidate states excluded without the full-star extension lemma.

An independent hosted implementation also regenerated the 14,482 row-nine trees and all 7,364 reversal representatives. It checked actual path-length masks and literal zero-path refusals under the same radius-five extension premise and closed all representatives. Its different query selection used 9,295 total proof nodes, 1,931 installed children, maximum support order 73 and depth 8, with no guard or unclosed seed. The difference in counts is a search-order issue, not disagreement on row closure. Independent earlier immediate-row counts for p=16,15,14,13 also match Pass 688.

I began row 7 separately: all 12,463 ordered seeds canonicalize to 6,406 representatives; 2,722 have a one-query closure and 3,684 need deeper recursion. The first 500 deeper seeds closed in an exploratory run before a deliberate time stop. **This is not a complete row**, and none of its partial counts are used to establish row 7 or to justify a longer-path refusal at any smaller row. For proof continuity, the row-seven computation must be finished or regenerated unconditionally.

## 3. Reproduction and next target

[Self-authored JS verifier/search](check_pass_689.js), [receipts](check_pass_689.txt). This replays only the two completed rows in descending order, and treats a guard as an exception. Its entry point was syntax-checked; the actual hosted run evaluated the same radial, one-query and recursive routines. The literal degree and path refusal rules are those in Pass 688, with a bounded length bitmask for each old-path DFS. No repository scripts were executed. Neither this nor the independent search is a Lean certificate.

Continue rows 7 through 1. The larger row 8 is now a legitimate refusal. The lower rows have more incomplete seed stars and can need longer recursive proof trees; choosing all candidate sites instead of stopping the search for a site at one surviving option may reduce proof-tree size (as the independent p=9 result suggests). If a guard is reached, retain the unresolved seeds and alter the search, not the proof conditions.

Mabel's global raw-price accounting remains the more direct route to a finite order vise. The radius-six program gives finite local inputs without an order-minimum assumption; even its eventual full completion would not by itself solve Erdős #64.

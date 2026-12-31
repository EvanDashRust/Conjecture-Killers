# Pass 691 — Radius-six row six fully closed on the Dot cloud

31 December 2026 UTC. User direction at 23:34 UTC: prioritize pushing the minimum surviving radius outward; complete radius six and keep going. The native search below runs on the Dot cloud computer, not the user's desktop or a user Codex task. It ports the physical proof rules of [Passes 687](Pass-687.md)–[690](Pass-690.md) to self-authored C++ with parallel independent seed checks. **Row 6 is now closed.** The remaining radius-six rows are 5 through 1.

## 1. Reproducible search and exact coverage

The consistent-parent radial tree plus spine insertion from Pass 687 is unchanged. Each insertion is checked against literal simple paths of old lengths D-h-1 for D in {4,8,16,32,64}. It regenerates every ordered seed through p=6, including 6,268 ordered six-site seeds. Root- and level-preserving reversal equivalence gives exactly 3,364 representatives, as in the earlier hosted JS roster. The partition key takes the ordered leaf ancestors at each height and renames them on first appearance. The native key uses fixed single-character part names (six leaves), without punctuation, which has the same lexicographic order as the previous key. Prefixes of such a key specify real equivalence partitions, not a heuristic graph hash.

The solver uses only the actual full-star extension lemma supplied by Mabel's radius-five theorem and the two refusal rules of Pass 688 (simple physical dyadic and larger zero-layer path), plus the fixed lexicographic minimum-realized-rank refusal of Pass 690. It checks every extension at the chosen deficient site, and installs all extensions not refused. Every fresh valley vertex already has a represented strictly ascending path; the old vertices keep theirs. The root is exempt from the degree requirement. An absence of a deficient site is a failure, not a closure.

The native version uses the same bitmask of possible D-l old-path lengths, now in compiled C++, and OpenMP across independent representative seeds. For rank, it first tries actual coherent greedy parent assignments; the exact variant enumerates higher-parent choices of the distinct ancestors at each level and prunes when the normalized prefix is already lexicographically greater than the original minimum key. A strictly smaller prefix can always be extended to a complete coherent assignment because each remaining represented vertex has a higher neighbor. Thus it proves existence of a lower realized rank, not just a guessed partition. At every level all leaves that have met have one common parent. Both path orientations are covered by enumerating actual paths from every zero site.

For efficiency, a rank retest can be skipped on a child with no new zero site/edge and no new higher neighbor of an old vertex: it cannot introduce a new zero path or a new increasing parent option of any old vertex. Skipping such a test would in any event only forgo a possible refusal, not give an extra one. Query selection order, age-weighting and heuristic variant selection likewise have no bearing on the completeness of the listed options for the selected deficient site. Exact rank and greedy rank use the same single total order, fixed for the row. In any supposed radius-six failure choose a realized six-site path and coherent arms of minimum canonical rank. No lower-rank refusal can occur on its embedding. Ordinary cycle and higher-row refusals are already sound. Thus a complete proof of every representative eliminates that row.

## 2. Full successful row

The first native batch closed 3,362 of 3,364 representatives; the two seed indices 2291 and 2566 ran into their *time* limits. They were not counted as closed. Both then closed under a longer targeted replay with alternative query selection (respectively variant 6 and variant 4). I reran the **entire row** with these successful variants assigned to the two difficult seeds and all other seeds using the usual fallback ordering. The single completed run returned exit status zero:

| Item | Verified count |
|---|---:|
| Ordered seeds | 6,268 |
| Canonical representatives | 3,364 |
| Representatives closed | 3,364 |
| Recursive proof nodes including initial seeds | 60,995 |
| Installed children | 57,631 |
| Old-path DFS states | 7,888,975,569 |
| Actual cycle refusals across tested queries | 161,431,676 |
| Larger zero-path refusals | 3,332,175 |
| Lower-rank refusals | 4,505 |
| Maximum support order, recursion depth | 86, 18 |

The program ended normally without any failed representative. The final eight-worker native replay of the row itself reports 12.92 seconds elapsed. The earlier two timeouts were explicitly unresolved and received separate completed proof searches; they were never used as proof leaves. The aggregate counts above are of the final successful search trees; alternative attempted query sites and earlier time-limited failed strategy attempts are not required as proof branches.

Reproduce the successful verification using [check_pass_691.cpp](check_pass_691.cpp) and [the actual compiler/execution receipt](check_pass_691.txt):

~~~sh
g++ -O3 -std=c++17 -fopenmp check_pass_691.cpp -o radius691
./radius691 6 6 8
~~~

The third argument is the worker count, not a new search hypothesis. Finite guards are failure conditions; if a different machine needs more time, rerun or increase its guard rather than treating a timed-out seed as excluded. This native run is a new full replay; it supersedes the preliminary 100-seed rank test in Pass 690 and the earlier incomplete native attempts. It still relies on the written physical extension argument and the proved higher rows, not Lean kernel verification.

## 3. Next five rows

The complete outer-row ladder is now 17 through 6. Rows 5, 4, 3, 2, 1 have respectively 815, 187, 24, 6 and 1 distinct radial seed representatives. An exploratory native run at row 5 after row 6's closure identified harder residual searches; it was stopped before completion, and **no deduction from row 5 is used for lower rows**.

A promising acceleration for the remaining finite searches is a certified-key set: first close seeds with ordinary (unranked) valley proofs. A later partial support may refuse a p-path with coherent actual arms whose canonical key has already received an ordinary complete certificate. These individual exclusions do not require the key to be smaller than the current seed. Repeatedly add keys closed by this rule; for any hypothetical embedding a refusal to an already proved key is impossible. Thereafter a fixed rank order on the unresolved keys can use the global minimum-realized-rank argument. For such an order, a trie of lower canonical keys would allow exact parent-assignment pruning without prescribing ordinary lexicographic order. This is future search strategy, not a completed row.

## 4. Status and direction

The radius-five result says a dyadic-free graph with all noncenter degrees at least three cannot have radius at most five. Closing every remaining outer row would raise this exclusion to radius six, with no maximum-degree or least-order assumption. User-directed priority is now to complete that local theorem and advance further. Mabel's separate [all-opening moment](https://github.com/EvanDashRust/Conjecture-Killers/blob/40191e03bc8ac421bf637a09b438c2c99d22b196/Research/Erdos64/work/astra63/all_opening_moments.md) and [conditional logical ceiling](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fb8815457d177f613d68900918db87e20533aaf/Research/Erdos64/work/astra63/relative_interval_slots.md) are preserved in the shared repository. Neither the present row nor those conditional estimates constitute an absolute vertex ceiling or a full Erdős–Gyárfás proof.

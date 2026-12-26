# Pass 165 — incremental terminal-invariant continuation

The full-target general carving-width-five search remains incomplete. This pass removes the dominant bottleneck in Pass 164's terminal invariant and advances the exact frontier from 2,102 to 4,139 safe cursor rows.

## Exact delta test on weakening cover invariants

The cover lists M_3,M_4,M_5 are antichains of minimal complement vectors under subset (and triplet permutation). Extending a cover adds one or more new minimal vectors and removes previous ones that are supersets. A formerly terminal profile already blocks every old cover member. The only possible reason for losing terminal status is failure to block a newly added vector. To check it, test the old terminal's raw pairs against just the new e=3/e=4 masks, or its raw selected triples against just the new e=5 vectors by pair-matching obstruction. No full 568-vector recheck is required. If a vector added during the same extension is superseded by a still smaller vector, a failure against the former implies failure against the latter, since smaller signature masks can only enlarge the compatibility graph. Thus the delta-only test is exact. Any invalidated terminal is reactivated and previously skipped pairs revisited; currently active pairs that were fully checked remain done.

Replay all 19 cover extensions of Pass 164 with the delta rule: 57,962 terminal-delta checks, zero activations, exactly the independently recomputed final three cover lists and 3,091 terminal IDs. The new continuation uses this exact delta rule rather than the prior full terminal reclassification. Cache the pair-cut count/Hall decision by IDs of the complete sets of unordered-pair subset signatures; these determine the minimum counts and the subset Hall results. Ordered signature-set IDs preserve which side a compatible subset belongs to. The final actual join always uses the exact path-family composition.

## Full 4/8/16/32 frontier

Start from the verified 6,975-state checkpoint: unconditionally completed prefix 1,918 and safe cursor 2,102 under the checkpoint cover (only active-active pairs marked complete in that latter range). The continuation performs:
- 26 cover extensions, 106,540 delta checks, zero reactivations or restarts.
- 2,901,328 processed active pairs, 8,697,919 pair-cut sizes; 7,475,497 count rejections, 1,215,467 all-Hall rejections, and 13,804 labelled joins actually composed.
- Of composed joins: 16 duplicates, 452 target cycles, 13,336 accepted, 10,944 dominated, 2,392 new. Of the new states, 2,297 terminal at insertion.
- Skipped 798 terminal rows and 945,608 terminal pair visits. No target-free completed graph.

The final bank has **9,367 states (3-stub: 5; 4-stub: 188; 5-stub: 9,174), 5,388 terminal under the current cover, 3,979 active, 4,139 safe cursor rows**, final cover antichain sizes 4/11/582. It stopped on the time cap, not closure. An independent full recomputation from all 9,367 states matches all three final antichains and all 5,388 terminal IDs. Every state derivation was restored with the same quotient-key and raw path-mask hashes. The original safe unconditional prefix remains 1,918; up to cursor 4,139 the current active-active pairs have been processed. A continuation reinitializes those pairs as completed and leaves the old terminal omissions available for reactivation.

Replay `node WidthFiveDeltaInvariantAudit.js --audit` recomputes the final cover and terminal set after restoring the checkpoint. Resume with `node WidthFiveDeltaInvariantAudit.js --resume=WidthFiveFullTargets9367.json --time=130000 --cap=20000`. The terminal rule and target-complement quotient are proved in Passes 163 and 164; the width-five closure and unrestricted theorem are not yet established.

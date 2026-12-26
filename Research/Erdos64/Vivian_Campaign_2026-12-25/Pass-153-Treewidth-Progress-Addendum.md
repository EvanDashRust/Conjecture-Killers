# Pass 153 second addendum — stronger exact join screen and resumable treewidth-six frontier

The earlier join screen examined two boundary-to-boundary paths both avoiding other boundary sites. It can safely be strengthened: if one side path avoids every other boundary site, the opposite side path may use **any** other boundary sites. Their interiors still intersect nowhere, since the two side interiors are disjoint and the first path uses no other boundary labels. They form a physical simple cycle if lengths sum to a target. Precompute both the no-other-boundary mask P and the union Q of every single-path mask for each pair of root labels. Under a prospective relative label match, reject if either P_A + Q_B or Q_A + P_B contains a target sum. This is a necessary incompatibility test, independent of the as-yet-unassigned labels. The exact full alternating-cycle check still controls the surviving joins.

With this screen and the exact orbit quotient, treewidth five reproduced the identical complete 98-state bank, 15,861 candidate stars, 162 accepted stars, 4,753 unordered join pairs, and 100 full join orbit representatives. Label recursion calls fell from 64,191 to 11,509 and screened candidates before full join from 7,454 to 135.

The seven-slot (treewidth six) exploration is now checkpointed rather than restarted. The compact implementation reduces redundant cache storage, and saves each canonical state's exact parent operation plus a reproducible state checksum. Restoration reconstructs each state from its earlier-star or earlier-join parent derivations, rechecks legal transition operations and state checksum, then resumes from the final partially expanded state (reprocessing it is conservative). No states or pairs are discarded by this mechanism. A completed checkpoint can be independently reconstructed with the source. State and progress counts:

| Segment | Resume from index | Expanded through | Discovered states | Segment elapsed |
|---:|---:|---:|---:|---:|
| 1 | 0 | 1,507 | 2,913 | 45.1 s |
| 2 | 1,506 | 2,446 | 3,759 | 60.1 s |
| 3 | 2,445 | 3,180 | 4,585 | 65.1 s |
| 4 | 3,179 | 3,648 | 4,985 | 55.1 s |

Each segment is time-capped; overlap in the last expanded index is intentional. **No completed counterexample in the expanded prefix, but the frontier is not closed.** The saved parent derivations allow continuing. Replay [TriangleFreeTreewidthParentResume.js](TriangleFreeTreewidthParentResume.js) (output checkpoint field can be saved as standalone JSON, then supplied as second CLI argument after the slot count). [Segment counts](TriangleFreeTreewidthStrongProgress.json). No treewidth-six theorem, Lean certification or unrestricted solution.

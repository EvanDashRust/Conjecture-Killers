# Pass 152 — order-17 direct-completion obstruction, physical deficit audit, and exact orbit acceleration

## 1. Homogeneous direct completion of the sharp treewidth-five witness

The 17-site physical witness of Pass 151 has six boundary roots of degrees 1,1,1,2,2,2 (up to order), eleven cubic interior sites and nine missing incidences. The result below concerns a true minimum counterexample assembled entirely from distinct copies of this witness with ordinary edges pairing their residual stubs. It does not apply to arbitrary different rooted partials or added connector components.

An independent background calculation identified this obstruction; the physical census was recomputed here from the pinned witness. There are 26 simple internal cycles (length multiplicities 5:2, 6:4, 7:4, 9:3, 10:6, 11:4, 12:2, 13:1). All 15 simple root-pair path menus contain [9,12]. No internal root-to-root edge is admissible, since each pair has a path of length 3, 7 or 15. Adding a missing edge closes C4, C8 or C16.

Between two different copies there are 36 possible individual root edges. For each pair of distinct edges respect each local root's actual residual stub capacity (two at degree-one sites, one at degree-two sites). A physical cycle formed by two contacts and a local path at each end has length l+m+2; when both contacts meet the same root in a copy, that copy uses a zero-length turn, not a fictitious nonzero path. The test includes all dyadic lengths through 32. Exactly 24 unordered two-edge sets survive these necessary local tests. No such set extends to three. Thus every pair of copies in a dyadic-cycle-free completion has contact multiplicity at most two.

For a simple projection cycle through k distinct copies, choose the actual local path between its entering and exiting root sites. If those roots ever coincide, the sole internal path of that copy is length zero. However the surviving multiplicity-contact conditions have not yet ruled out coincidence for a projection cycle that uses edges to **different** neighbors. Accordingly the following lift statement holds when the entering and exiting roots are distinct at every copy; the zero-turn case is handled separately below.

Shift each of the 15 nonzero path menus by +1, charging one interface edge per copy. The intersection across every multiset of 3, 4 or 5 of the 15 labelled shifted menus contains exactly [24,39], [32,52], [40,65], respectively. The verified multiset counts are 680, 3,060 and 11,628 (including the repeated menu from distinct labelled root pairs; equivalent unique-menu enumeration gives the same intervals). Thus every such k-copy cycle, k≥3, has all lengths [8k,13k], by partitioning k into 3,4,5-sized groups and summing intervals.

**Important qualification.** The suggested projection 2-degeneracy argument needs a dyadic cycle with distinct incoming and outgoing roots within every copy. The raw simple projection graph does not guarantee this: degree-one boundary sites have capacity two and may connect to two different copies. A minimum-degree-three subgraph of the projection can contain a degree-two local same-root turn even on an otherwise simple projected cycle. The homogeneous direct-edge completion claim is therefore conditional on an additional distinct-socket hypothesis, not yet proved for arbitrary direct completions. Under that hypothesis, any smaller min-degree-three projection subgraph has a dyadic cycle by minimality of the host, and the cycle lifts at 8k. Hence the simple projection is 2-degenerate, its interfaces at most 2(2m−3), below the required 9m/2. For arbitrary zero turns, further argument is needed. The exact local multiplicity-two bound, no-admissible-internal-edge result and nonzero menu transfer are unconditional for the physical witness. We retain this caveat rather than claiming the unproved completion exclusion.

Replay: [Order17DirectMenus.js](Order17DirectMenus.js), [data](Order17DirectMenus.json).

## 2. Independent literal audit of the sharp degree-deficit theorem

The Pass 151 pathwidth-six deficit-four search was rerun using the physically materialized ordinary representatives for every compatible join. Instead of abstract merged-profile edge updates, the root search tests every candidate edge by direct old-path DFS for lengths 2,3,7,15. It chooses a different deficient-root order and uses only initially allowed neighbors for the deficit lower bound, checking dynamic cycles on every edge actually tried. All 59,063 joins, 64,454 actual-root configurations, 362,088 search calls and 129,636 literal edge attempts were checked; zero budget-four completions. The independent physical sample verified 812 rejected joins and 609 accepted joins, with 228,589 exact merged record comparisons. This reproduces the primary deficit-four result over every compatible join.

Replay [PathwidthSixDeficitFourLiteralAudit.js](PathwidthSixDeficitFourLiteralAudit.js), [audit counts](PathwidthSixDeficitFourLiteralResults.json).

## 3. Exact join orbit acceleration

The width-six tree-decomposition exploration is bottlenecked by repeated relative root-label permutations. For an ordinary state compute its full automorphism group: degree equality, pair-path union mask equality as a screen, then exact equality of every path-family mask under the proposed permutation. Cache orbits of each subgroup fixing a given set of root labels pointwise.

For two states A and B, relative labelings p are equivalent under p→h∘p∘g, where g and h are automorphisms of A and B. The connectedness and cycle-compatibility of join profiles and the canonical result are invariant under this action. For a fixed assignment order, the lexicographic minimum of each double orbit satisfies:
- each assigned image v is the smallest in its orbit under B automorphisms fixing all previously assigned images;
- if a source u can be sent to w by an A automorphism fixing earlier source labels, p(u)≤p(w).
Both restrictions therefore preserve at least one representative of every double orbit. Propagate these bounds along with pair-path compatibility through bitset candidate masks, rejecting an empty candidate domain or insufficient union size for remaining distinct labels. These are necessary conditions for the relative bijection. Accepted joins are still checked by the exact full alternating-cycle and path-family construction.

Treewidth five reproduced the **identical complete set of 98 canonical states**, all 15,861 stars/162 accepted, 4,753 nonempty pairs, with 64,191 label recursion calls (previously 474,998), 7,454 weak joins, 100 full joins after quotienting (previously 1,926), and the same 30 star-new and 67 join-new states. The 97 nonempty states had 488 automorphisms in aggregate. The prior independent full physical audit remains the theorem's certificate; the new orbit method is exact and cross-checked against that entire canonical state set.

For treewidth six, the optimized run reached a logged prefix of at least 2,601 expanded states, 4,006 discovered, 1,080,587 candidate stars/5,689 accepted, 3,381,300 join pairs, 56,988,218 label calls, 2,460,340 weak and 3,731 full joins in 255,863 ms, no completed graph in the prefix. The execution session was interrupted, so no fixed point, final output or reusable checkpoint was obtained. This remains a partial search, not a treewidth-six theorem. Replay [TriangleFreeTreewidthOrbitProfiles.js](TriangleFreeTreewidthOrbitProfiles.js).

A separate exact same-active-support monotone subset dominance check on the earlier 1,851 ordinary width-six states found just one dominated state, and on the prior 671-state treewidth-six prefix just five. Pure profile subset dominance is therefore not expected to materially shrink these banks; no dominance was used in the closure theorem.

The unrestricted problem remains open. No Lean certification asserted.

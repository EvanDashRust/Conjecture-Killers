# Extending the two-defect circumference test beyond 32

30 December 2026 UTC. **Computer-assisted result.** Every nonempty simple graph of minimum degree at least two with at most two bivalents and circumference at most **40** contains a simple cycle of power-of-two length at least four. In particular any hypothetical least two-defect graph has circumference at least 41. There is no maximum-degree or graph-order limit in this statement. A graph with two bivalents alone would not disprove Erdős–Gyárfás.

This is a lower screen for a hypothetical obstruction. It gives no upper bound on the remaining circumferences.

## Why the rows suffice

Suppose there were a counterexample in that circumference range. Minimize order and then edge count within the range. The [minimum properties and initial branches](two_defect_circumference.md) and [closed-contact rule](paid_side_search.md) use genuine subgraphs and hence preserve that upper bound. Choose a longest cycle of the minimum. Its actual length c is not a power of two, and the [first ledger](paid_side_search.txt) covers every such possible length through 31. This includes the completed 31 run with 187,162,442 recursive calls. At 32 the cycle itself is forbidden.

For \(33\le c\le39\), every new complete two-contact component has maximum through price at most \(\lfloor c/2\rfloor\le19\) by the same access to the old cycle. The [higher profiles](profile_high.md) give a full set of prices from one of the six rows
\[
                   [2,2],\ [3,4],\ [4,7],\ [5,8],\ [6,15],\ [7,16].
\]
The last two are left in the list even though the old-arc check excludes them at this ceiling. The maximum difference on a row remains nine, so the two dummy sites can contribute at most 18 to the width index of a path. Prices of trial arms up to 19 and shifts through 17 in the row masks fit the 32-bit unsigned masks. The 128-site and depth storage have checked overflow branches. Either a diagnostic failure or an apparent completion of all degree obligations aborts a row. Only a completed traversal excluding all branches contributes to the ledger.

## Circumference 40

The [extended program](paid_split47.cpp) retains the profile table and all its earlier arguments for maximum through price at most 19. For a side of maximum exactly 20 the program keeps **only the singleton 20**. This is a relaxation. A realization at that maximum exists by definition, and is independent of all subsequent passages that use this sealed side. The two contacts are closed by the same proof. At this ceiling the other added singletons 21,22,23 cannot be selected since the price mask ends at 20. A singleton adds zero to interval width. The largest mask shift tested in the added table is 24, within the 32-bit bound. The price-index search clamps at c and the maximal sum of widths is still 18. The table extension uses no claim of a new forced interval at 20. The earlier exclusion of both broad profiles also holds at 40, but those rows are kept in the code.

The [recorded log](paid_40_progress.txt) ends at 49,745,899 tasks both issued and completed. There were 744,695,078 worker calls and one start, with maximum stored order 96 and recursion depth 16. The final process completed with status zero. The source used was compared byte for byte to the archived program. The 17 nonpower control rows through 22 agreed with the original ledger. No profile extension after the run enters this result.

## Separate traversals

[Fixed splitting](paid_static39.cpp) retains the same tests and depth-two splitting as the earlier program, extending only the mask range, table of presence intervals and accepted ceiling. [Further splitting](paid_split39.cpp) uses identical branch and price rules, with the following scheduling change. Start every allowed first insertion exactly once. On any given task the worker explores the subtree, handing off remaining unvisited children when the local visit count reaches 1500. The pending children at every active recursion level are handed off before the task is retired. Each new task stores the entire graph, lower bound on chord spans and the true recursion depth. Independent workers have separate scratch tables. All queue changes, publication of pending children, active counts and completion counts use the same lock. Termination requires an empty queue, zero active tasks, no failure and equality of issued and completed counts. The aggregate number of visits is checked against one plus all child insertions of the four types.

Compile as C++20 with optimization. The original runs used the Zig driver. The [second ledger](paid_extended.txt) uses the same columns as the first. Replay the three blocks with

~~~text
paid_static39 33 35 0 3
paid_split39 36 39 0 6
paid_split47 40 40 0 6
~~~

The circumference-39 row ended with 27,876,807 tasks issued and the same number completed. The worker calls numbered 433,631,460, with the additional root giving 433,631,461 in the ledger. The source used in this run matched the archived dynamic program byte for byte.

The number of worker threads changes the order of processing. The row counters, including depth and order maxima, should remain identical. Both programs were rebuilt and tested through 22 with literal trial insertion through 12, matching the original closed-contact ledger entry by entry. The dynamic mode also matched through 24. This is a scheduling and implementation control, not an independent enumeration by a different mathematical method. The [uncompressed ledger](two_defect_circumference.txt) reaches 29.

[The ledger checker](check_paid_extended.py) verifies row coverage, arithmetic and data bounds. [Receipt](check_paid_extended.txt). Reproduction of the mathematical search additionally needs the linked searches and profile calculations. No complete proof-assistant replay of those searches is claimed.

# Operation Vise · restart 80 · 1 January 2027 UTC

Five-minute extension after [restart 79](ViseRestart79.md), parent 846ec894. The unrestricted conjecture and radius six remain open. See the [frontier](ViseFrontier.md) for the global bounds and the earlier restart for the two paused jobs. Neither was resumed. Main was still at a506b369 when checked at 00:55 UTC.

## New restriction

Read [opposite wings](opposite_wings.md) after [the boundary conditions](sixth_boundary.md). The two wing maxima sum to at most eight. A five forces both opposite sources to be trees of depth three. Under each depth-one vertex with two active child groups, all allowable rises from the corresponding exit neighbors share a single vertex. This is a written argument within the specified five-site last-sphere case. [Independent checks](check_opposite_wings.py) give [26 of 81 arithmetic assignments](check_opposite_wings.txt) and compare path enumeration with intersection propagation on 2,500 seeded layered graphs. These are tests, with no realizability or formal verification claim.

## Computational record

The [exploratory solver](sixth_fork.cpp) adds lower bounds from exposed paths, horizontal edges and multiple parents. It compares opposite maxima and intersects mandatory sites along exposed ascents to height four. Use the same working directory and inputs as the preceding boundary search. With VISE_BANK5 and VISE_NO_O both set to 1, run the compiled binary with arguments `5 5 1300000000 21 1 4 15 18 35`. The [completed run](sixth_fork.txt) left all five OPEN. Earlier trials with the maxima filter alone, schedules 0738 and 0 with bounds 680 million and 2,750 million, also gave no closure. No mathematical conclusion depends on these solver trials.

## Next attack

In the five-versus-three case start from the forced four or more leaves and eight or more exits under a depth-one site. [Section 5](opposite_wings.md#5-only-heights-three-and-four-survive-in-the-tree-case) now leaves only heights three and four. At three every leaf has its own forced height-two site distinct from those of its siblings. Compare the short cycles closed below that vertex with the exterior degree demands above it. For maxima at most four, use the prohibition of any upward step on every covered path to classify horizontal edges. Do not assume a constant final edge across different parent assignments. The surviving arrangements are still 1, 4, 15, 18 and 35.

## Late integration

The verification fetch for ad373a66 brought main to 11270586. [Vivian Pass 696](https://github.com/EvanDashRust/Conjecture-Killers/blob/11270586/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-696.md) localizes the thin-ball cost to the activation radius of actual bypasses. It reports conditional growth with exponent 8/7 up to a logarithm and a cumulative estimate (13) for disjoint thin intervals. These claims need a separate audit. The activation scale remains variable. No new absolute circumference ceiling or numerical floor follows here. Her reference to eleven open entries predates the six closures at restart 79.

[First-meeting control](check_exit_meetings.py) and [counts](check_exit_meetings.txt) enumerate nested partitions for a fixed choice of parents on eight labelled exit arms. At each height the block containing the first label is peeled off, testing the crossing pairs at that height. This uses only the pairwise cycle exclusions in §5. Abstract survivors at heights three and four do not certify physical realizability.

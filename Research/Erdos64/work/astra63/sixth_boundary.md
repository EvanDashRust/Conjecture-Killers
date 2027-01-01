# Every height-three source now has short paths to its boundary

1 January 2027 UTC. This adds [the fixed-source result](sole_destination.md) and [the five-edge argument](short_boundary.md) as necessary tests in the [simultaneous fan search](sixth_fan.md). Of the eleven arrangements, six more are excluded. This conclusion still concerns a **minimum realized key** at row five, with all four possible keys permitted on other paths.

## 1. The test used for the six exclusions

In the old fan support S on 25 sites the four possible sources are \(9,19,15,21\). In any partial extension, mark a site outside S by the set of first destinations in S it can reach on strictly ascending paths **already represented**. Give each site of S just its own name. Compute these sets downward by taking the union over higher neighbors, with a check that every new vertex gets a name. The original valley construction supplies at least one ascending continuation at every added site, regardless of whether its real parent choices are unique.

One of the four sources x must be the site of [the exclusivity theorem](sole_destination.md#1-data-and-conclusion). The test for this candidate is as follows.

* Every new site carrying x must carry just x.
* On every represented edge from such a site to any other site except x or a site also carrying x, both heights must be zero and the other site must carry **just** 17, the name z.
* Inside the sites carrying x together with x, no simple path from x to the inside end of such a boundary edge may exceed five edges.

For the second test, if the other site has no represented x, it already has some different destination. Thus it cannot be a future member of the exclusive part. For the third, the current interior lies in the true descending part, and the tested edge is a true exit, so [the price argument](short_boundary.md) applies. A limit of 30,000 search calls only forgoes additional long-path detections. It never gives an exclusion.

If all four candidates are refuted, reject this branch. No single candidate is fixed at the start of the computation. Branching orders may use the candidate mask but still check the chosen vertex as in [the original replay](sixth_fan.md#3-surviving-data-and-reproduction).

## 2. Consequences

The [six new closures](sixth_boundary.txt) are 7,8,21,22,38,39 in the old third list. The only remaining entries and their words are
\[
              1:0001,\qquad4:0011,\qquad15:0101,\qquad
                         18:0111,\qquad35:1111 .
\]
All are disjoint outside the old sites. No word uses a type 2 or 3. By the priority assignment of [the sole-destination proof](sole_destination.md#2-a-simultaneous-choice-by-priority), **no** source has **any** valley to o. Otherwise that assignment and the other required choices would realize a forbidden word.

Every site of each \(U_x\) therefore reaches only x by ascending first hits of S, since a second possible destination would force type 3. For an exit ab from \(U_x\) other than to x use [the boundary proof](sole_destination.md#3-the-whole-descending-part). Its two heights must be zero, and every possible destination of b belongs to \(\{p_x,z\}\), where \(p_x=x+1\) is the source's own height-four parent. Here a site of S reached by an edge will count as its own destination. An exit of strictly changing height would either extend \(U_x\), give a second destination inside it, or give a prohibited short descending path to a site of S.

Fix an ascent to either allowed destination from b. As in [the variable return](short_boundary.md#2-the-variable-return), use the same parents for all four sources. If that destination is \(p_x\), continue by the original edge from \(p_x\) to z. The cost from a to z is six either way. The other wing still gives a disjoint eleven-edge passage to z because its selected extension has type 0 or 1, and its own parent is different. Thus every simple x,a path in the descending part with x restored has length three through five, **at all four sources**. The proof that every internal edge is used still applies.

## 3. Replay and missing case

Compile [the source](sixth_boundary.cpp) as C++20. It uses the order of [the fan generator](sixth_fan.cpp). Run from the executable directory in PowerShell.

~~~powershell
$env:VISE_BANK5 = '1'
Remove-Item Env:VISE_NO_O -ErrorAction SilentlyContinue
.\sixth_boundary.exe 5 1 2200000000 0 7 8 21 22 38 39
~~~

The second line means to leave the optional stronger rule disabled for this proof. The [receipt](sixth_boundary.txt) contains this exact six-entry run. The PASS fields are index, variant, nodes, old-path visits, refusals by a key or the added rule, maximum depth and maximum order. The program checks the indicated **subset**. A zero exit on a subset is not a statement about any skipped entry.

After accepting these six proofs one can set `VISE_NO_O=1` to apply §2 as well. In this mode every source must pass the short-path test but its boundary can reach either of the two allowed destinations. The exploratory sweep on the five remaining entries at 720,000,000 ticks per variant and schedule 0731 produced **no closure**. This negative control does not show that a realizing graph exists. The radius-six fifth row and all shorter rows remain open here.

# A finite check of the bare leaf-block calculation

Using [nauty geng 2.9.3](https://pallini.di.uniroma1.it/) I generated the simple biconnected graphs of orders 3 through 15, minimum degree at least two and no four-cycle. The [C++ checker](check_leaf_gcd.cpp) received 25,121,602 graph6 rows. It tests the weakest relevant arm assignment by trying each bivalent in turn as the sole unarmed exception. If every bivalent is initially armed, dropping one arm can only remove constraints.

* For 13,104,275 graphs some assignment avoided a two-edge path between distinct armed bivalents.
* Of those, 539 also had no eight-cycle.
* In 230 of those graphs some admissible assignment also had no six-edge path joining **distinct members of the set of armed bivalents adjacent to an armed bivalent**. The endpoints need not be partners of each other. The check allows any six-edge path with an isolated arm at either end.
* In every one of the 230 graphs, every pair had path-length difference gcd one or two. The check rejects a constant length set as well.

The checker enumerates vertex-simple paths from each starting site, retaining the gcd of all differences from the first length at each destination. The octagon test takes its least vertex as start and seeks a seven-edge path to a neighbor, with all other vertices larger. No restriction at 16 or above was used. This finite control is independent of the one-hole decomposition and does not prove the all-order assertion.

Compile under C++20. For each integer n from 3 through 15, pipe the graph6 output of `geng -qCfd2 n` to `check_leaf_gcd` and compare stderr against [the counts](check_leaf_gcd.txt), which prefix each row with n. The graph generation reference is [McKay and Piperno, Practical Graph Isomorphism II](https://doi.org/10.1016/j.jsc.2013.09.003).

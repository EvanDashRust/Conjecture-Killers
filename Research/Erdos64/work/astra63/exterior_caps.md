# Comparing adjustable exteriors without folding the labels

This uses the [one-defect minimum](terminal_comparison.md) N, possibly infinite. All graphs are simple and undirected, and dyadics are powers of two at least four. Every route and cycle price counts actual edges.

## Finite comparison

Fix a finite connected dyadic-free two-pole F with distinct terminals of degree at least two and all nonterminals of degree at least three. Let its simple terminal length set be P, with extremes d and b. This is a hypothesis, not an assertion of existence. A single weak fold with its spare and the folded label site supplies such an F. For a chain of k disjoint copies of F, join successive copies by one edge and attach the whole chain to two external sites by one edge at either end. Its price set including both attachments is
\[
                    H_k=kP+(k+1)
\]
where kP denotes the k-fold sumset. It lies in \([k(d+1)+1,k(b+1)+1]\). All inserted vertices have degree at least three. A cycle entirely in a chain is in one copy.

Now let X be dyadic-free. Use a set Y of actual labels and disjoint modules \(B_i\) off Y, each with a distinct spare \(a_i\) and two other sockets joined to its two distinct labels in Y by the true edges. The spare has degree at least two inside \(B_i\). Every other site has degree at least three counting the true edges. Take only these edges and the internal edges of the modules. In particular the [trimmed weak pieces](folded_spacers.md) qualify. No fold of any of these pieces is required in the comparison itself.

Group some modules in disjoint pairs. For each pair i,j require physical simple paths from \(a_i\) to \(a_j\) realizing **every** price of some \(H_{k_{ij}}\), \(k_{ij}\ge1\). Interiors miss Y and the modules. The path choices for different pairs are physically independent in disjoint regions. Assume
\[
       |Y|+\sum_i |B_i|+|F|\sum_{ij} k_{ij}<N,                 \tag{1}
\]
where only paired modules are counted. Then the number of pairs is **at most \(2|Y|\)**.

Indeed repeatedly remove a label of current positive degree one or two, discarding all incident pairs including both modules of each. At most two pairs are lost per label. If anything survives, keep only surviving modules, their true label edges, their incident labels, and a fresh chain for each surviving pair. The spares are filled, all labels have degree at least three, and the order test holds. A forced dyadic must use at least one chain since the rest was physical. Each chain used is traversed through its two attachments once, as a single path, by vertex simplicity and its two exits. Replace all such traversals by their actual price choices. The result is a simple physical dyadic of exactly the same length, impossible.

This argument puts **no upper bound** on the module or label-turn prices. It avoids even the logarithmic loss in projecting individually forced powers. It does require the cost of getting from the spare to the adjustable exterior to be included in the realizable prices. A sufficient interval test for one pair with attainable integer interval [u,v] is
\[
    k=\max(1,\lceil (u-1)/(d+1)\rceil),\qquad k(b+1)+1\le v .
\]
For two pieces on the same label pair, one such connector suffices if one further unused module on those labels is present and disjoint from its routes. Keep that module too, unconnected at its spare. The labels then have degree three and there is at most one bivalent. Add the extra module to the order test.

## A version with many choices of pairing

Instead of fixed pairs, allow disjoint physical regions, each serving any number of modules. For region R assign to each of its modules i a positive integer \(k_i\). Require, for any two of these modules i,j, the spare-to-spare prices
\[
                              H_{k_i}+H_{k_j}
\]
inside R (including the private accesses to R). The interiors of every turn must miss every retained module and label. Different regions are disjoint off the modules. No two distinct turns need be realizable together **within** R. Use the order test with \(\sum_i k_i\) and one extra vertex per region. The number of served modules is at most twice the sum of the number of labels and regions.

To prove this, replace each R by a fresh center and join each spare to that center by its own chain. Delete labels or centers of degree below three with all their incident modules until none remain. Each step costs at most two modules. Any nonempty remainder gives a comparison of minimum degree at least three. A simple cycle uses the center of R at most once and if used has exactly two incident chains, with a price sum in the required menu. Lifting one turn per used center gives the contradiction. This formulation needs privacy of the realizations of turns at different centers, including their access paths, and avoidance of all labels. Interiors may overlap within a single center's menu. No high-degree vertex is visited twice.

# Counting actual label contacts without a logarithm of the host order

Use the local tests and complete interior stars of [the mean chain bound](mean_folded_chain.md). Consider disjoint chains in a dyadic-free physical graph, including their anchors, with a common external label set Y disjoint from every chain. Initially assume there is at most one label edge per interior site. The simultaneous fold is **not** assumed dyadic-free. Each slot must have a passage of length at least two.

Write h for the number of chains, r for the total number of labeled slots, M for the sum of all orders with the convention of the chain bound, and \(K=M/r\) for \(r>0\). Then
\[
                 r \ \le\ (h+|Y|)\exp(C(1+\log K)^2).
\]

Choose \(b=\lceil\exp(C_1(1+\log(8K))^2)\rceil\) large enough that a chain with b labeled slots and mass at most \(8Kb\) cannot have a dyadic-free fold by the mean chain result. If \(r<4bh\) the conclusion holds. Otherwise break each chain after every b labeled slots, taking full blocks. There are at least \(r/b-h\) such blocks. At most \(r/(8b)\) are too expensive, using the total mass. Choose a disjoint half of the cheap blocks, rounding up per chain, by alternating along the list of cheap blocks. This avoids even shared anchor sites.

In each chosen block the forced folded dyadic gives an opening of exactly the same price between two different labels. Within each price the projected graph is simple and dyadic-free, because parallel edges close a doubled power and a simple logical dyadic lifts with every edge replaced by a private path of that power length. Thus we have \(O(|Y|)\) blocks per price by [hereditary sparsity](many_hubs.md), with at most \(O(\log(2Kb))\) prices. This proves the displayed estimate.

The one-edge-per-site convention can be dropped here. A slot with an interior site seeing two different labels gives an immediate price-two opening, so only \(O(|Y|)\) such slots occur. Remove them, splitting the chains at a total cost \(O(|Y|)\) in count. Unless the discarded slots already represent half the labels counted by r, the new mean is at most twice K.

## A physical block chain

Suppose an actual series of through links has complete stars at every internal joint as well as inside the links, counting the attached components and the label edges. A through link may now be just **one edge**. Pair consecutive links, leaving at most one at the end. The paired links with their shared joint and its attachments give legitimate slots of minimum price at least two. Indeed concatenation at a cut vertex of two through graphs each 2-connected after adding its own root edge remains 2-connected after joining the outer ends, also for bridges. Alternatively every vertex deletion leaves both remaining sides joined either through the surviving joint or the new outer edge. Keep attachments only at internal sites. Repeat the pairing shifted by one, losing only end links. This retains every internally decorated joint and the labels of every link in at least one pairing. A slot can account for two labeled old links and one labeled joint at most. Consequently if the mean total mass per labeled joint or labeled link is bounded, the number of such joints and links is \(O(h+|Y|)\). For a quantitative application select the pairing with more labels and absorb the bounded factor in K. The test threshold must cover the paired slots. One may handle single-link chains separately with the h term.

This applies to a physical through block chain with all losses outside its ends made explicit as label incidences. A chosen path in an arbitrary core can have unretained side edges at many joints. The pairing argument does not erase such losses for free.

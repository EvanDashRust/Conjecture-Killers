# A quadratic product for two prescribed marker lists

2 January 2027 UTC. A bipolar ordering and one tree separate the two marker populations after applying [the free-pair construction](FreePair.md) to just one of them. In particular the populations may be fixed at a balanced separator **before** the pair is chosen.

## 1. Statement

In any finite simple 2-connected graph G prescribe red and blue nonnegative weights on its vertices, of total 1 each. Assume every red weight is at most \(1/2048\) and every blue weight at most \(1/8\). The two distributions may overlap. There are two distinct vertices x,y and two families of simple x,y paths such that

* the sites **internal** to at least one path of the first family have red weight at least \(1/16384\),
* those internal to at least one path of the second have blue weight at least \(1/32\),
* every first-family path and every second-family path meet **only** in x,y.

In particular one freely chosen physical pair serves a product of at least \(ab/524288\) distinct requests from two specified site lists of sizes \(a\ge2048,\ b\ge8\). The two populations can be interchanged whenever their sizes allow. There are no simultaneous demands within a family.

## 2. Getting to the same side

Apply FreePair to the red weights. Write p,q for its endpoints and A,B for the sites inside the resulting families. Trim A and B to the unions of the actual path interiors. Each has red weight at least \(1/512\). Put \(A^+=A\cup\{p,q\}, B^+=B\cup\{p,q\}\). Each induced support completed by a formal pq edge is 2-connected. For example it contains a union of cycles through this edge which covers every one of its sites, and deletion of any one vertex leaves that union connected.

Discard the blue weight at p,q, losing at most \(1/4\). Each blue site already in A or B is available to the corresponding side. At every remaining blue site take a path through it with different ends in \(A^+\cup B^+\), otherwise outside that union. Such a path exists by the two-fan property of 2-connectivity. There is no simultaneous choice requirement here. If its two ends belong to \(A^+\), the site is available to the A side. Indeed add this ear to the completed support. It stays 2-connected and has a p,q path through the site, necessarily missing the formal edge. Treat two ends in \(B^+\) the same way. Assign a tie once. The third case is a **crossing**, with one end strictly in A and the other strictly in B.

If blue weight at least \(1/8\) is assigned to either side, pair those paths with the red family of the other side. Otherwise crossing weight is at least \(1/2\). Fix one realizing ear per such site, recording its end in A. The interiors of those ears may overlap.

## 3. A prefix and an opposite entry

Order \(A^+\) with p first, q last, every other vertex having an earlier and later neighbor. Such an order follows directly by starting with a p,q path and inserting ears. As long as some vertex is missing, a remaining component has two different neighbors in the current set by 2-connectivity of the completion. Insert the open part of a path through the component between its two ordered neighbors. All new incidences needed are actual edges. The formal edge is unnecessary at an internal step.

Let z be a median of the red weight of A in this order. At least half the blue crossing weight lands on one of the two **closed** sides of z. Make that side the suffix Q by reversing the order and interchanging p,q if needed. Let P be the strict prefix ending before z. There is red weight at least
\[
                          (1/512)/2-1/2048=1/2048
\]
in \(P-\{p\}\), and blue weight at least \(1/4\) has a crossing ending in Q.

For each of these red sites choose an increasing p,q path through it, and truncate at the first Q vertex. The prefix uses the site internally. Each blue site has an approach from p to its recorded Q end. Go inside \(B^+\) from p to its B end without q, then along the crossing ear to Q. This is possible since the B end occurs on some p,q path. Each such approach contains its blue site internally. Prior to their respective landings, **every red prefix and every blue approach are disjoint except at p**. Neither has any earlier visit to Q. This reduction to first visits is the reason the two populations can be prescribed separately.

## 4. The same final contact

Q is connected by the later-neighbor rule. In a spanning tree of Q put the retained red and blue masses at their landing sites, with total R and D respectively. Choose a red centroid y, so no component of the tree minus y carries more than \(R/2\). For example move across an edge toward any heavier side until none exists. Each edge can be used in at most one direction.

Independently assign each component to red or blue with probability one half. Allow both colors at y itself. The expected product of retained masses is at least
\[
                \tfrac14\left(RD-\sum_i R_iD_i\right)
                                \ \ge\ RD/8 ,
\]
since only two landings inside the same component are incompatible. The masses \(R_i,D_i\) refer to the components off y. Some coloring keeps at least \(R/8,D/8\) respectively, as neither fraction exceeds one. Append the tree routes to y. Each extension has no earlier site in Q and lies on the indicated side of the tree. The families now have ends \(x=p\) and y, and meet across families at exactly these sites. The retained red markers are in the strict prefix and the blue markers off Q. Thus no counted site has become an endpoint. This proves the bounds.

## 5. Scope for a minimum

With two linear lists of true pairwise open-disjoint nonadjacent private networks, mark one internal site of each. Exclude after selection the at most two networks containing x or y internally. The same contact check as in [FreePair §6](FreePair.md#6-whole-private-networks) permits independent choices on one selected network of each color on the same cycle. In particular any prescribed linear subsets of opposite separator sides satisfying this network premise have a **quadratic** compatible product at a single pair. If the lists consist of sites only, the graph theorem is unconditional.

This has a different quantifier on endpoints from [Archimedes' separator argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/PairAllocation.md). The populations may be fixed there but our two new endpoints need not belong to the separator. There is no guarantee on lengths, whole-chamber ownership or lost degrees at the interfaces. Thus this is a strong concentration statement, with no improvement claimed in the lower exponent on separator size. In a search for a contradiction via this pair the remaining question is physical price diversity or an upper bound on simultaneous service under the degree and minimum-order restrictions.

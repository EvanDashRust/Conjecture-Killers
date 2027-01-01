# The full integer circuit lattice at a sharp length cutoff

1 January 2027 UTC. This is a finite graph-theoretic version of [the short divisor test](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor). It applies to edge connectivity three, including at cut vertices. The lattice consists of signed sums of incidence vectors. It is **only** used to detect arithmetic obstructions. Each generator separately is a simple cycle with one choice per visited edge.

## 1. Statement

Let T be a finite simple 3-edge-connected graph. Give each edge a nonempty finite list of options of positive integer cost, one coordinate per edge-option pair. A circuit chooses a simple cycle of T and one option independently on every visited edge. Its length is the sum of these costs. This includes genuine private path substitutions when they have this independence.

Use minimum costs for distances. Let \(\delta\) be the diameter, W the maximum option cost, and
\[
     \Lambda=\max_{e=xy,\ f\ne e} \operatorname{dist}_{T-e-f}(x,y).
\]
Then the integer span of the **unsigned** incidence vectors of all circuits of length at most
\[
              B=\max\{2\Lambda,\ \Lambda+W,\
                                  2\delta+\min(\delta,W)\}           \tag{1}
\]
is exactly
\[
      \left\{a\in\mathbb Z^{\rm options}:
                \sum_{\text{options incident with }v} a_j
                      \text{ is even for every }v\right\}.           \tag{2}
\]
In particular their lengths give the gcd of **all** circuit lengths. In an unweighted graph the simpler cutoff \(2\Delta_2+1\), where \(\Delta_2\) is the maximum diameter after losing at most two edges, always suffices and is sharp.

## 2. Isolating twice one option

Write \([P]\) for the actual unsigned incidence vector of a path with its specified choices. Fix any option on \(e=xy\), with vector E. Take a shortest path P in \(T-e\) between x and y of cost \(p\le\Lambda\) and r edges. Use the same minimum option per edge throughout the following detours. For each f on P, a shortest path in \(T-e-f\) has cost at most \(\Lambda\). Along it, take a consecutive pair of visits to P going from the x side of f to the y side of f. The intervening ear A brackets an edge interval I of P containing f. If a and b denote the costs of I and A respectively then
\[
                             b-a\le\Lambda-p .                     \tag{3}
\]
Indeed the initial and final portions of the avoiding path cost at least the corresponding portions of P by shortestness in \(T-e\). Conversely the ear and those P portions give a path avoiding e,f. Thus \(b-a\) is **exactly** the distance increase from also omitting f, minimum over every P-ear covering f. The ear has no internal visit to P, and a one-edge interval cannot have its own edge as the detour.

For each such ear we have the vector identity
\[
       2[I]=(E+[P])+([I]+[A])-(E+[P]-[I]+[A]).
\]
All three terms in parentheses are individual circuits of costs at most \(W+\Lambda,2\Lambda,W+\Lambda\). Here (3) bounds the price of the substitution. We prove the same membership in the short lattice for twice the overlap of two intervals.

Only crossing intervals need attention. Write their endpoints in order \(r_1,r_2,r_3,r_4\), so their ears join 1 to 3 and 2 to 4 respectively. Let the two interval costs be \(a_1,a_2\), ear costs \(b_1,b_2\), and overlap cost c.

* For disjoint open ears, use the two ears with segments 1–2 and 3–4. This is one simple cycle of cost
  \[
            b_1+b_2+a_1+a_2-2c\le 2\Lambda
  \]
  by (3) and \(a_1+a_2-c\le p\). Subtract its vector from the sum of the individual ear cycles to isolate twice the overlap.
* When they meet off P, split both at a common site. Pair segments into walks for 1–4 and 2–3, simplifying each separately. Each gives a genuine ear, since the only possible P contacts are its two distinct ends and at least one off-path site remains. Their summed cost is at most \(b_1+b_2\). The sum of their interval costs is \(a_1+a_2\). The union ear covers both originally omitted edges, so its excess over its interval is at least \(\max\{b_1-a_1,b_2-a_2\}\) by shortestness. Hence the overlap ear has excess at most the **minimum** of these two quantities. It satisfies (3), and the same three-circuit identity works. This use of the two new ears requires no joint disjointness.

Take an inclusion-minimal subcover of the edges of P by the chosen intervals. It has at most r members. In increasing order of left ends the right ends increase strictly. No edge is in three intervals, since then a middle interval would be redundant. Only successive intervals can overlap in an edge. Thus twice \([P]\) is the sum of their doubled vectors minus the doubled overlaps. Finally subtract it from \(2(E+[P])\). This expresses **twice any single option** as a signed sum of at most \(3r+3(r-1)+2=6r-1\) short circuits, counting multiplicities. In particular this is a certificate of linear size in the number of edges of the chosen alternative.

## 3. Generating the remaining parity data

Two options of one edge have their vector difference in the lattice by using the same alternative P in each circuit. Reduce to the chosen minimum representative on each edge. Call an edge tight if its minimum equals the distance between its ends in T. The tight subgraph preserves all distances since every edge of a shortest path is tight. Each nontight edge can be replaced modulo two by a shortest path between its ends, by the circuit consisting of that edge and the path. This circuit costs at most \(W+\Lambda\), since such a shortest path avoids the edge and has price at most \(\Lambda\).

In the tight subgraph use a shortest-path tree from one vertex. Its fundamental cycles cost at most \(2\delta+\min(\delta,W)\). They span the binary cycle space directly by clearing every nontree edge and observing that an even forest is empty. Thus all vectors in (2) are attained modulo two. Section 2 now adjusts every coordinate by any even amount. Conversely each generator has even incidence at every vertex, proving equality over the integers.

This proof supplies a list of short tests without enumerating arbitrary long cycles. A modulus divides every tested length precisely when it divides all doubled prices, option differences and the minimum-price fundamental sums. It then has the order-two potential description of [the stable graph](../astra63/stable_expander.md#the-integer-and-its-behavior-under-restriction).

## 4. Sharpness

For \(k\ge3\) take \(2k+1\) disjoint independent vertex classes of size at least four in cyclic order. Put in all edges between consecutive classes and no others. It is 3-edge-connected. Indeed vertices in one class have a common neighbor after two losses. Between nonadjacent classes at distance at least two one can follow the shorter class arc using one intermediate vertex per class, since within each such class an untouched vertex is available. For adjacent classes a lost edge can be bypassed in three steps using their complete bipartite graph. Hence \(\Delta_2=\delta=k\), with \(\Lambda=3\). All costs are one.

Any odd cycle has length at least \(2k+1\). Its class increments are \(+1,-1\), with sum an odd multiple of \(2k+1\). A transversal in class order attains this minimum. Thus costs through \(2k\) are even and do not detect the odd circuit. This is sharp for both (1) and the simpler unweighted cutoff. Multiplying every cost by a common integer gives scaled weighted examples.

No signed representation here licenses using the represented choices together on a physical cycle. For [the routing application](short_routing.md#6-a-switch-at-each-fresh-step), this lattice only tests what can divide **every** available single-switch change before constructing the next private support.

[Constructive checks](check_short_lattice.py) and [receipt](check_short_lattice.txt) reconstruct doubled vectors with signed lists of actual short circuits, verify the remaining binary rank and check the short alternate paths on the sharp family. In particular the crossing test separately handles intersecting open ears.

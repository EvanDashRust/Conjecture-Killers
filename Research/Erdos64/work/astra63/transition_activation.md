# Arbitrary transition parity and repeated target contacts

30 December 2026 UTC. This note supplies a turn test when the physical approach depends on the **pair** of incident edges chosen at a part. No parity decomposition into fixed bits at the two incidences is assumed. The application uses [source activation](source_activation.md).

## 1. A dense graph with variable turns

Let Z be a simple graph. For each edge specify a baseline length, and for each vertex v and unordered pair of different incident edges specify a turn length. The numbers are nonnegative integers at most F, with \(F\ge2\). Assume every simple logical cycle of h edges has a physical simple lift of baseline equal to the sum of its edge and turn lengths and at least h. On this cycle at least \(h/2\) independent increases by one or two are permitted in the baseline. More precisely, there is a list of that many increments in \(\{1,2\}\) such that every subset sum added to the baseline is an actual simple cycle length. The list can depend on the whole cycle.

If all physical cycles avoid dyadics, then
\[
                        \overline d(Z)\le O(F^4).               \tag{1}
\]

Use the same [balanced subdivision input](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision) as in the price projection. Put \(M=2\lceil F\rceil+1\), \(k_0=64M,\ v=10M(k_0+1)+1\). Above a sufficiently large constant times \(v^2\) in average degree there is a subdivision of \(K_v\) whose links all have the same positive number p of logical edges. Regard a link plus its internal turns as one undirected weighted edge. A branch turn still depends on the pair of links. A clique cycle of k vertices has baseline between \(kp\) and \(Mkp\).

### Parity without fixed endpoint bits

An insertion of x between b and c in the segment \(a,b,c,d\) changes parity by a quantity of the form
\[
                              U+V(a)+W(d) \pmod2,              \tag{2}
\]
where \(b,c,x\) are fixed. The two edge replacements and the turn at x give U. Changes of turn at b and c give V and W. The difference in the integer baselines has absolute value at most \(4Mp\), by bounding each of the old and new affected portions separately.

If an insertion with five distinct sites changes parity, hold that four-vertex segment fixed in each of the growing clique cycles below and keep x out of their initial lists. Insert x exactly when needed for even parity. The rest of the list is arbitrary.

Otherwise all insertions also preserve parity in triangles. For three distinct outside choices \(a,d,t\) for the two ends of (2), the value at \((a,a)\) is the XOR of the values at \((a,d),(t,d),(t,a)\). Thus every insertion preserves parity. By deleting back to a triangle every cycle has the parity of any triangle on its vertices. Hence all cycles have the same parity, as any two triangles are contained in the vertex set of one clique cycle. On four vertices take all four triangles and all three quadrilaterals. Each undirected turn occurs twice in this list and every link four times. The sum of the seven parities is zero. Their common value must therefore be even.

In the first case take initial cycles on \(k_0,\ldots,v-1\) vertices, adding one vertex at a time outside the fixed segment and reserving x. In the second take the same list lengths with no correction. For the corrected even baselines \(a_k\) we have
\[
      kp\le a_k\le M(k+1)p,\qquad |a_{k+1}-a_k|\le12Mp .
\]
Indeed undoing the possible correction, inserting the new vertex and correcting again costs at most three insertion differences. The last baseline exceeds twice the first. At the first crossing of the least power strictly above the first baseline, the preceding cycle has the required even gap at most \(12Mp\). Its at least \(k_0p/2\) independent increments cover that gap. Twos alone cover the even steps, and if there is at least one unit increment all integer steps through the sum are covered. This proves (1).

## 2. A physical application without paying every hole as its own bin

In [source activation](source_activation.md) order the actual source sites linearly along each original path or cut-open rim. Order the source paths themselves arbitrarily. Whenever a target already meets the sources, choose as its designated contact its **earliest** site in this order. At blue receivers use the strengthened rule retaining all source sites. The resulting record data have the following form.

* Each donor has a connected region \(V_i\) meeting the sources at a nonempty set \(S_i\) of at most K sites. Its designated source tip is the first member of \(S_i\). The donor's choices start there and run to a fixed last site \(w_i\) of the region before leaving it. At these fixed ends the two options differ by one or two. Alternatively **any member** of \(S_i\) can be used for an unadjusted passage to \(w_i\), by connectivity, including a trivial passage.
* A record has one or two such donors, used by no other record. Between their two last sites, or from the sole donor's last site to a fixed receiver, is a fixed connector of positive length. Its open interior avoids all sources and all used donor regions. A fixed receiver is a source site in no used donor region or a site off the sources. These receiver sites can recur and all other supports are disjoint. Source sites on connectors other than the possible receiver itself are confined to the donors if they are endpoints \(w_i\).

The singleton off-source receivers count as additional bins. Take any partition of the sources into disjoint consecutive bins, with no removed source gaps traversed inside a bin. We allow variable numbers of sites in a bin. Use actual paths as bins, omitting a seam edge if necessary.

Orient a record to have a first donor i and an opposite end, choosing either orientation when there are two donors. Count a **distinct ordered pair of bins \(U,V\)** if the following requirements are satisfied by a representative.

1. U contains the first member of \(S_i\). The set \(S_i\) is disjoint from V.
2. If there is a second donor j, then \(S_j\) meets V and is disjoint from U. Otherwise V contains the fixed receiver.
3. The two bins are different. The connector length, the smaller price of the activated passage at i, and a chosen unadjusted passage from each available source site in its own designated bin at either donor all cost at most F. Each bin also has length at most F.

Use one ordered pair per record. One can instead count all witnessed pairs at an additional factor at most \(2K\). Let v be the number of bins. With no dyadic in the host, the count of distinct pairs in the one-per-record version satisfies
\[
                        O(Kv F^4).                             \tag{3}
\]
This elementary density bound is useful only for some regimes. Its main point is that no baseline compatibility between different turns of a part is required.

### Filtering only the other bins

Keep one representative per ordered pair. Independently color each bin red and blue with probabilities \(1/(8K)\) each, and leave it uncolored otherwise. Retain a record if U is red, V blue, and **all other bins met by its donors are uncolored**. This has probability at least \(1/(128K^2)\) since there are at most \(2K\) other bins. On the colored bins the retained projection is simple and bipartite.

Take any simple projected cycle. A red bin must turn between two different activated donors i and j. Let the earliest site in \(S_j\) come later in that bin than the earliest site in \(S_i\). Use the later site with its activated passage at j. In \(S_i\) take the **last** site preceding this chosen j site in the bin and use its unadjusted passage. The turn between them has no other site of either set. It misses the rest of these two donor regions even if they have many further contacts inside this bin. Those further sites need not be removed from other turns, since there is no other turn here.

At a blue bin treat a fixed receiver as a singleton choice and otherwise use the available sites of the second donor. Choose a pair of closest sites in the two sets. If a receiver is shared use its zero turn. Otherwise the intervening subpath again has no other member of either set. Use the fixed unadjusted passages when necessary. These procedures depend only on the two incident records, breaking ties locally.

No other activated bin can contain a site of either donor except that donor's own assigned bin. All remaining source contacts of these choices lie in uncolored bins unless in the same assigned bin off the turn, where they are harmless. Different donors are physically disjoint, and the fixed connectors have the stated privacy. Thus the lift is simple. It has at least one edge per record, each turn with its incident donor passages costs at most \(3F\) at baseline, and there is one independent increment at every red bin. There are exactly half as many such increments as cycle edges. Apply (1) at \(3F\). The expected number of colored bins is \(v/(4K)\), giving (3).

This does not charge a record returning to its donor's own occupied bin, or a pair whose donors both hit one of their two assigned bins. Nor does it provide a polynomial bound on an arbitrary connector from the original target length alone. It establishes simultaneous physical availability on the counted projection, including the case where only one of two donors is allowed to provide a switch.

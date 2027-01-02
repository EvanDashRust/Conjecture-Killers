# Many different owners forced onto one comparison cycle

2 January 2027 UTC. Exact finite implications using only the original minimum. This is a second comparison beside V867. It allows different owners to send the same original label to different new vertices. It is useful precisely when all binary assignments are blocked by one-owner clauses. [The scale models](ScaleModels.md) distinguish the tests physically.

## 1. Setup and an injective comparison

In the true vertex minimum H of order N choose disjoint nonempty ordinary regions \(Z_i\). Every site in a chosen region retains every H incidence. All their actual outside neighbor lists \(L_i\) miss all the chosen ordinary sites. Write \(k_i=|L_i|\ge2\). There are no edges between chosen open regions. No maximum-degree bound, gap, ordered exterior, arity cutoff or analytical input is required in this section. At most the original single ordinary defect is present.

Let h be an integer with
\[
       h\ge\max_i k_i,\qquad \sum_i k_i\ge3h,\qquad
                       h+\sum_i |Z_i|<N.                              \tag{1}
\]
Assign each \(L_i\) **injectively** to h new vertices, using each new vertex for at least three label occurrences in total. Such an assignment always exists. Concatenate the ordered lists and assign successive entries cyclically to the h vertices. No one list wraps far enough to repeat a vertex. Counts differ by at most one. More generally the topological conclusion below works for any such injection pattern with actual qualifying degrees.

Keep the ordinary sites and their edges and replace each true incidence by the edge to its assigned vertex. No two edges at an ordinary foot merge, even when a triangle is present. Three occurrences at one new vertex give at least three different ordinary neighbors because each is from a different region. Label-to-label edges have been omitted. Hence the new graph is simple, strict and admissible under the original one-defect comparison. There is no need for it to be connected. Every dyadic cycle in it must use at least two regions. A single-region cycle would lift to an actual old cycle by injectivity within the region.

Split a forced simple dyadic cycle at **all** its new-vertex visits. This gives proper physical passages with disjoint ordinary interiors and total actual price a power of two. At a given region the segments project onto a nonempty linear forest on its true labels if that region occurs. At most two edges meet a label. A circuit there would already exhaust the entire comparison cycle. In particular a region contributes at most \(k_i-1\) passages, even when it has many different ordinary ways of realizing the same price. There are at most h passages in total.

The selected system is stronger than independently choosing one of the largest prices per owner. Its lifted ends, passage order, assigned colors and ordinary interiors have to work in one comparison. This is a sufficient comparison outside the binary problem. A formula assigning one color to every appearance of each true name remains the correct formula for V867 itself.

## 2. Distinct-owner multiplicity via girth

Let I be the bipartite incidence graph on regions and new vertices. An edge means that a region uses that new vertex. Suppose I has girth at least \(2g\), \(g\ge2\) integral. The forced cycle must use **at least g distinct regions**. Indeed group successive portions of the comparison cycle in the same region into maximal runs. Each change of region at a new vertex gives the corresponding two-edge segment in I. There is at least one change by §1. The result is a closed trail. New vertices cannot repeat on the simple comparison cycle, and at a change the two regions differ, so no incidence edge repeats. This trail contains a simple cycle in I, giving the assertion. A run can have internal visits to new vertices that were not changes. These are accounted for by the original finer splitting of §1.

Here is an effective finite threshold. Suppose each \(k_i\) lies in \([2,K]\). Set
\[
  \Delta=\max(K,3),\quad B=2\sum_{j=0}^{2g}\Delta^j,
       \qquad m_0=B+3K+4.
\]
Start with \(m_0\) available regions and discard at most two to make the arity sum divisible by three. Indeed if the total residue is one, discard one entry of residue one or two entries of residue two. In the absence of a one there are enough twos by the total residue. The other nonzero residue is symmetric. Put \(h=\sum k_i/3\) on the retained set. Then \(h\ge K\), so the cyclic allocation makes every new-vertex degree in I exactly three.

If the current shortest circuit length l is less than \(2g\), take an edge \(a b\) on it (a an owner). There is an edge \(x y\), x an owner, with both ends at distance greater than l from the two ends of \(a b\). The union of the two radius-\((l+1)\) balls has at most B sites by the degree bound. Choose the outside owner and any of its neighbors. Delete \(a b,x y\) and insert \(a y,x b\). These are new edges and all degrees stay unchanged. No new circuit of length at most l is created. With one new edge this follows from distance. With two, the old parts either connect across the two far sets or supply alternative connections at both removed edges, each costing at least \(l-1\). Thus one shortest circuit is destroyed and none of that length are created. Repeat at each length. This terminates by finiteness, giving the required incidence graph, with no theorem about the girth of H used.

The actual order guard is essential. For example it holds if there are at least
\[
                  m_0+\lceil K m_0/3\rceil+1
\]
initially available mutually disjoint regions satisfying the standing separation of lists. Use only \(m_0\) to start. Each omitted region frees at least one ordinary site and the number of new vertices is at most \(K m_0/3\). It also holds when the true physical slack itself covers h. A higher number of new vertices than the original label count is permitted only within such a budget.

Consequently, for every fixed contact cap K and desired multiplicity g, any sufficiently numerous family of these actual owners in a true minimum supplies a single compatible powered sum using at least g distinct owners. This does not place their visits on one simple cycle in H. The [finite controls](check_injection.py) implement the switches and verify the trail projection. The small trials may lack a distant edge. The proof above ensures it for the stated larger domain.

## 3. A scale-separation exclusion independent of order

Call each actual proper passage low or high. Assume the following conditions on an ordered family meeting (1).

1. All low prices are at most a and are divisible by a common odd integer \(b>1\). All prices are at least \(d_0>0\).
2. For each i there is an upper bound \(M_i\) on the sum of the high prices in **any** one allowed system inside i from §1. One may safely take \((k_i-1)\max p_i\). If all high paths in i meet one ordinary hub, take just their maximum.
3. For every attainable nonzero such high subtotal w at i,
\[
        [w+d_0,\quad w+ha+\textstyle\sum_{j<i} M_j]
                                     \quad\text{misses all dyadics}.    \tag{2}
\]
An empty interval gives no test.

**Exclusion.** No such family can occur in the true minimum. A forced cycle with only lows would have a nontrivial odd divisor. Otherwise take its largest index with any high passage. Its subtotal is w. At least one passage in another owner occurs. Its remaining price is at least \(d_0\) and at most \(ha+\sum_{j<i}M_j\), contradicting (2). This uses the true *maximum compatible subtotal*, with no assumption that separate maxima are attainable together. If the comparison has incidence girth at least \(2g\), replace \(d_0\) in (2) by \((g-1)d_0\), since at least that many other owners are used.

For instance, if every region has six contacts, three regions suffice with \(h=6\) under the strict-order guard. In particular a family at three separated scales with all the price and support features in [ScaleModels](ScaleModels.md) cannot have the full ordinary degrees of the minimum. Equal-powered pairs within each owner can block every binary fold in such a family without rescuing this second comparison.

This is an unrestricted finite exclusion of the stated mechanism. The existence of such a separated family is not forced. A large common-price shelf, enough intermediate prices near a dyadic, or several compatible high passages in the same owner can destroy (2). The result places no graph-independent bound on a series class.

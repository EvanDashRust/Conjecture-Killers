# Independent matching tests on overlapping edge sets

31 December 2026 UTC. This is a finite extension of [Vivian 624](https://github.com/EvanDashRust/Conjecture-Killers/blob/d50693d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-624.md) and the [two-boundary identity](two_boundaries.md). It gives several independently chosen filters even at the same unmarked site, with a joint deletion cost. A whole cycle is required to pass all the tests on that **same** cycle. The cost condition cannot be omitted.

## 1. A joint obstruction

Use any finite simple graph G and any list of edge sets \(F_1,\ldots,F_l\), allowing repetitions. For every vertex v of degree at least four, require
\[
                      \deg_{F_i}(v)\le1\quad\text{for each i}. \tag{1}
\]
Different tests may use different single edges at v. At vertices of degree at most three there is no restriction. Attach arbitrary field elements \(w_{i,e}\) in one field of characteristic two to the edges of each test.

For a physical simple cycle C use
\[
     P_i(C)=\sum_{\substack{M\subseteq E(C)\cap F_i\\
                          M\ {\rm matching}}}\prod_{e\in M}w_{i,e},
\]
including the empty matching. Call C good if every \(P_i(C)\ne0\). For the cost take one matching \(M_i\subseteq F_i\) per test, arbitrary across tests, and write
\[
  h=\min_{(M_i)}r\Big(G-\bigcup_i M_i\Big),\qquad
       r(H)=|E(H)|-|V(H)|+c(H).
\]
Here \(c(H)\) is the component count including isolates. The minimum need not be computed exactly. A sufficient lower bound is \(r(G)-\sum_i \nu(F_i)\) with \(\nu\) the maximum matching size. In one test the exact cost is \(r(G)-\alpha(F_1)\), where \(\alpha\) is the largest size of a matching whose deletion preserves all original components.

**Claim.** There are at least h edges in any set hitting all good simple cycles. In particular at \(h>0\) a good simple cycle exists. Even after any \(j<h\) edge erasures there are at least \(2^{h-j}\) different even supports partitionable into good simple cycles, including the empty one.

### Proof

For an even support S take \(P_i(S)\) by the same matching formula. The graph with edges \(S\cap F_i\) has maximum degree at most two, since every vertex of degree at most three has even S degree. More precisely, any two of these edges meeting at a site are consecutive in any decomposition of S into edge-disjoint simple cycles. At a site of higher ambient degree this is ensured by (1), which precludes any meeting at all there. Thus the matchings separate as independent choices over the cycles in **any one such decomposition**, and \(P_i(S)\) is the product of their factors. Consequently \(P(S)=\prod_iP_i(S)\) is nonzero exactly when all members of the decomposition are good.

Expand \(\sum_{S\ {\rm even}} P(S)\) after prohibiting an edge set J of size below h. Fix a tuple of matchings in the expansion and require its union inside S. If this union meets J there is no term. Otherwise the parity of the number of such S is zero, since a cycle survives after deleting J and that union, and toggling it pairs the terms. This proves vanishing. The empty support has coefficient one, proving the assertion after erasures. For the count, the sum still vanishes on any pattern of presence and absence on fewer than h edges, by inclusion-exclusion. Split any such pattern containing a nonzero term on a coordinate differing at a second nonzero term. Induction on the remaining depth to h gives the stated lower bound. It counts supports, with no choice of linkages or edge decompositions charged as new supports.

The formula for \(\alpha\) follows by adding back a smallest subset of any deleted matching that restores the original component count. Every such restoration edge changes the component count by one and leaves the rank unchanged. This is the same rank charge as in Vivian 624.

## 2. What the test says in lengths

In one test put \(w_{i,e}=z=x(1+x)\) for every edge of a chosen connected region of \(F_i\), and use \(p_j=x^j+(1+x)^j\). If a cycle lies entirely in the region its factor is \(p_{|C|}\). Otherwise every maximal nonempty run of h successive active edges in it contributes \(p_{h+2}\). The two extra units are essential. A path of h edges has matching polynomial \(p_{h+2}\) by the recurrence
\[
              p_j=p_{j-1}+z p_{j-2},\qquad p_1=p_2=1 .
\]
For a cycle use the deletion/selection of one edge to get \(p_{|C|+1}+z p_{|C|-1}=p_{|C|}\). Off the active region there is no charge.

For any prescribed odd \(b>1\), take x with \(x/(1+x)\) of order b in a characteristic-two extension. The test excludes every all-active cycle of length divisible by b and any mixed cycle containing a maximal active run whose length is \(-2\bmod b\). Thus in different tests we can use independent odd divisors on overlapping edges, as long as the matching cost in §1 leaves rank. The statement includes the full regional test when one edge set is all edges between unmarked sites. More generally it allows arbitrary active edge deletions inside such a region, arbitrary edge weights there, and a distinct edge incident with each high vertex in each layer. Taking just one layer in a connected minimum-degree-three graph, h is always positive because \(r(G)>|V(G)|/2\).

The barrier to using all layers on all edges is concrete. In a bridgeless cubic graph with a perfect matching M and residual 2-factor of c cycles, the single layer \(F_1=M,\ z=1\) excludes exactly the cycles using a matching edge. Its remaining rank is c. Choosing one further edge of each of the c surviving cycles as a second matching would make the new remaining rank zero. The resulting empty list of good cycles would then say nothing about the conjecture.

## 3. Linear constraints and path tests

One can impose **any** further j binary linear conditions on the edge vector, \(j<h\), with prescribed values. The same vanishing proof works since the cycle space after removing the chosen matching union has dimension at least h. Its common kernel under the j conditions contains a nonzero vector. Toggling that vector is sufficient, whether or not the vector is one simple cycle. More generally a counting test may be restricted to an affine space of a prescribed boundary T at the vertices. In order to read all nonzero supports as genuine disjoint path-and-cycle decompositions with passing factors, require (1) also at all sites in T. For two boundary sites, discard simple cycles to get one genuine connecting path. A nonzero term at the chosen affine values gives at least \(2^{h-j}\) nonzero terms there by the same splitting argument. Arbitrary linear conditions on a support need not pass to its individual paths or cycles.

In particular the good simple cycles span a binary space of dimension at least h. For a mapped version assign vectors \(v_e\) over the binary field to the physical edges, and call an even support zero-labeled if their sum on it is zero. Put W equal to the span of the labels of good cycles. Then
\[
              \dim W\ \ge\ h-\dim\{\text{zero-labeled even supports}\}.
\]
Indeed the span of good cycles contains at least \(2^h\) different even supports by §1, and the label map is linear. This remains a dimension bound, not the claim that an arbitrary element of W is attained on a single cycle.

## 4. A limitation of the method itself

Regardless of the characteristic-two coefficients, a purely **local** edge test that can cover every cycle in the graph by failed runs at a joint deficit \(h>0\) is impossible. Even a graph with short dyadics must retain a passing cycle. A useful application to #64 would be to exhibit layers and weights under an additional structural assumption such that every cycle of **nondyadic** length fails, or such that the surviving support structure contradicts a genuine simultaneous routing bound. In particular the two-layer quota does not itself fix the [failure of repeated full splitting](two_boundaries.md#4-barrier-to-iterating-the-split).

The [finite check](check_matching_layers.py) and [receipt](check_matching_layers.txt) use literal even supports, arbitrary overlapping test sets and mixed and whole-cycle run lengths. They are bounded tests of the identities.

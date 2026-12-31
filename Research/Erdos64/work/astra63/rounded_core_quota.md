# Bounded physical rounded cores or one repeated two-boundary pattern

31 December 2026 UTC. Written consequence of [the rounded demand](rounded_demand.md), [bounded-degree linear loss](linear_loss.md), [the spare marked-pair lemma](spare_marked_pair.md) and the simultaneous terminal projection of [the bounded block theorem](simultaneous_cycle_blocks.md#3-repeating-the-entire-map-to-the-deleted-sites). We impose no comparison order. The second alternative below includes a separate graph with two bivalents. It does not call that graph a counterexample to the unrestricted conjecture.

## 1. Result

Fix **any odd integer** \(q\ge5\). A physical region is one of the following ordinary subgraphs of a finite simple dyadic-free graph G.

1. A 2-connected graph on at least three vertices with
   \[
                    c=\sum_v\bigl(2-\lceil d(v)/2\rceil\bigr)\le2
   \]
   using its own degrees.
2. Take q disjoint copies of a fixed 2-connected B with exactly three bivalents \(a,b,v\) and all other degrees three or four. Add two different common vertices x,y and in **every** copy add the edges xa and yb. Use just these edges and the copies of B. The test graph \(B+z\), adjoining a fresh z at a,b, is simple and dyadic-free. The real region itself is 2-connected with rounded demand exactly three. Its only bivalents are the q different copies of v.

There are finite \(C,K\) depending only on q such that if T is any edge set meeting all these regions of order at most K and d counts the sites of G below degree three, then
\[
                             |G|\le C(d+|T|).                    \tag{1}
\]
Consequently a maximal edge-disjoint packing of such bounded regions has at least \((|G|/C-d)/\binom K2\) members. The different high vertices in a second-type pattern are **actual shared sites** and can have further incidences in G. No claim of inducedness or of a one-vertex attachment of the individual copies is made.

At maximum degree four the second possibility cannot occur. A region of the first kind then has at most two bivalents. In a general host the first kind may have more bivalents. For the second kind the separate test graph has just two bivalents z and v. Moreover
\[
                   (2+L_B(a,b))+(2+L_B(a,b))
                       \text{ contains no dyadic}.
\]
Each sum uses two different real copies with their edges to x,y, a single simple cycle. The difference gcd of the menu in parentheses is one or two by [the marked-pair lemma](spare_marked_pair.md). The two marks cannot share a neighbor in B by the test at z. These are properties of one particular pair, and do not force all the other outlets in G to use the same labels.

## 2. An all-order low-site estimate

If a finite graph F has no first-type region at any order and is dyadic-free, then
\[
                              |F|\le C_0 d(F)                    \tag{2}
\]
with \(C_0\) absolute. First each connected subgraph of order at least three has c at least three. For a tree this follows from \(c=2n-m-o/2\), with o the odd-degree count. Otherwise use the block tree: a bridge costs two, a nonbridge block at least three, and each one-vertex join subtracts at most two. The criterion is hereditary by the absence of a first-type subgraph.

We have \(\sum_v (d(v)-4)_+\le4d(F)\), since the nonnegative contributions to c come only from low sites and are at most two apiece, and the sites above degree four pay at least half their excess. Delete at most \(4d(F)\) edges to obtain maximum degree four, creating at most this many additional low sites. The remaining graph cannot have a connected subgraph of minimum degree two with at most two bivalents. Indeed such a subgraph has c at most two. Thus a nonempty full-star set of sites cannot lie behind at most two sites, by [the contact pruning argument](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere). Complete the low set, padded to order at least three if needed, to a clique and apply [bounded-degree linear loss](linear_loss.md) to this 3-connected host. The zero-low case was impossible before the deletions. Orders below four can be absorbed directly. This proves (2).

## 3. Real simultaneous labels

Argue by contradiction to (1) with growing cutoffs, \(d=o(n)\), \(n=|G|\), and \(T=\varnothing\). Edge deletions at the outset give the general statement. Orders must tend to infinity by (2). Use the [uniform-root limit](absolute_window_edges.md#2-the-additional-test-in-the-limit) off a sparse set Y containing the low sites and high-degree tail. This gives a locally finite unimodular law L on its root component, of finite expected degree. A Boolean mark at a site records a neighbor in Y. All sites are full counting their possible mark, \(L+z\) is dyadic-free with z adjoined to all marks, and no finite subgraph of L is a region of either kind. In the finite graphs the residual degrees are uniformly integrable.

Here is the exact consequence of [all-pair projection](simultaneous_cycle_blocks.md#3-repeating-the-entire-map-to-the-deleted-sites). Take any connected finite subgraph U of L with t specified distinct marked sites and require the ordinary simple path menu between every two of them to have difference gcd one or two. Then for any fixed number p one can test p disjoint copies of U **with a common map** of their t sites to actual exterior vertices, one actual edge per occurrence. More precisely if such a fixed configuration in L occurs with positive probability, copies having such a common map occur in the finite graphs. For the conclusion below, when the actual menus need auxiliary paths outside U, enclose U in a larger connected pattern with all the required paths, and restrict back to U after finding the repeated maps.

Indeed a positive-probability fixed pattern has \(\Omega(n)\) disjoint copies by uniform integrability. Among Y sites use an edge for each different pair touched by any one copy. For each pair of positions in the pattern, keeping one copy per different unordered pair of destinations gives a simple projection with variable private links. Apply [dyadic-step projection](DyadicStepProjection.md) with singleton trees on **any** subset of Y. The resulting graph on Y is of bounded degeneracy since there are only boundedly many position pairs. Thus its nonempty cliques and the actual maps into them number \(O_U(|Y|)\). This proves the repetition. The case \(t=1\) uses only \(|Y|=o(n)\).

For U put
\[
              c^*(U)=\sum_{u\in U}
                (2-\lceil(d_U(u)+{\bf1}_{u\text{ specified}})/2\rceil).
\]
When \(t\ge1\), let the image of one repeated map have size h, its fiber sizes \(t_j\). The graph consisting of p copies and their actual selected exterior edges is connected. Its rounded demand is
\[
            p\,c^*(U)+2h-\sum_{j=1}^h\lceil p t_j/2\rceil
                   \ \le\ p(c^*(U)-t/2)+2t.                     \tag{3}
\]
If \(c^*(U)<t/2\), take p fixed large enough to obtain a connected graph of order at least three and c at most two. The block calculation of §2 gives a bounded first-type region, impossible. These arguments concern any one finite pattern in the law. Countability and visibility give almost surely
\[
                              c^*(U)\ge t/2                     \tag{4}
\]
throughout it for all the above tests, with t zero also immediate.

## 4. The only equality escape at a leaf

A finite component or a finite nonempty side at one vertex would give an end block B with all but at most one bivalent marked, as in [the leaf argument](absolute_window_edges.md#3-no-finite-component-and-no-finite-side-at-one-vertex). With no first-type region it has at least three bivalents. Specify all its marked bivalents, giving \(t\ge2\). All their pairs qualify by [the spare marked-pair theorem](spare_marked_pair.md) since \(L+z\) is dyadic-free. Now \(c^*(B)\le1\), so (4) forces \(t=2,\ c^*(B)=1\). Therefore the third bivalent v exists and every other degree in B is three or four. The two selected marks have a common-apex test which is dyadic-free by the limiting calculation.

Use p equal to q. A one-site image already gives a physical first-type region on a single copy and that site. Indeed the resulting graph is 2-connected with at most two bivalents. For a two-site image we have exactly the second-type region. It is 2-connected since each copy remains connected after a site deletion, can then still reach a surviving label, and another intact copy joins both labels when both survive. Its c is \(q+4-2\lceil q/2\rceil=3\). Both outcomes contradict the growing cutoff. Thus the limit has no finite component and no finite side behind one site.

## 5. Finishing

If the invariant event of seeing any mark has positive probability, condition on it. Use [the one-ended argument](absolute_window_edges.md#4-every-marked-pair-in-the-remaining-marked-component). Its finite-side condition was just proved and an unmarked finite set behind two sites is impossible by the pruning in §2. Thus the marked component is 2-connected, one-ended, has finite menus with gcd one or two between every marked pair, and has increasing invariant sets inducing only finite components which exhaust it. All the paths needed at finitely many marked pairs fit one finite connected pattern. These conclusions use the direct-mark argument without order comparisons.

Take a finite component U of one such invariant set with all marks there specified. Only U sites seeing the exterior can contribute positively to \(c^*(U)\), with cost at most two each. By (4) the number of marks in U is at most four times its number of sites with an exterior neighbor. Divide by \(|U|\) and average over selected roots by mass transport. The expected internal boundary fraction tends to zero by exhaustion and local finiteness. The probability of a mark at the root is therefore zero. This is inconsistent with a mark somewhere by nearest-mark transport, so L is unmarked.

The last [unmarked least-piece proof](absolute_window_edges.md#5-no-marks) applies with the coefficient in (2). Each bounded H there satisfies (2), and a clean side at two sites or fewer yields the forbidden bounded graph after contact pruning. As in that proof the uniform integrability cutoff is chosen **after** the exposure parameters. This is the contradiction proving (1).

In particular bounded regions of rounded demand at most three occur in the stated packing, even without a one-defect comparison. Their extraction does not eliminate the first finite obstruction, and the distinction between the physical region and the fused test graph remains essential.

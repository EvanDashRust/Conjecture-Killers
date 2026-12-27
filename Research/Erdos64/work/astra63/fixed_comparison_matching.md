# Arbitrary host order or a bounded global witness

The [effective embedded certificate](effective_embedded_loss.md) has a stronger consequence. It permits a **fixed** global one-defect test, independent of the order of the host. In particular it extends the [matching of full shores](matched_shores.md) to an actual unrestricted minimum m even when \(m>N\). This use of the programs requires their termination proofs. The thresholds are computable under the cited written inputs and have not been evaluated.

## Fixing the range once

Fix an integer \(a\ge2\) as the edge sparsity parameter in [the boundary programs](boundary_certificate.md). Run [the outer search](effective_embedded_loss.md#a-bounded-finite-predicate) with this a instead of 2 in step 1, and with \(\Delta=4aC_s\). Use **the identical predicate**, including the full finite comparison through the candidate's order r. Its termination proof is unchanged since the comparison in that predicate still gives \(r<N\). Let \(K,C_s,k_s\) be the values at the successful round and put \(A=\max(1,6C_s,k_s)\).

Suppose there is no one-defect witness of order at most \(\max(K,k_s)\). For **every** finite simple dyadic-free X of **any order** obeying sparsity with a, the three-neighbor condition off Z implies
\[
                         |X|\le A(1+|Z|).                        \tag{1}
\]
Indeed repeat the verification padding Z to three sites, with the order at most three handled directly. The finite boundary program applies since the global test covers \(k_s\). The extracted region R has \(r\le K\), so its last predicate row is now guaranteed at its own size. It would contradict the successful round. Thus the order bound follows. No comparison on an arbitrary graph of the original host's order has occurred.

For the remaining argument choose
\[
  H=3A,\qquad (C',k')=\operatorname{Boundary}(1/(3A),a),\qquad
  T=\max(K,k_s,k',\,2H^3+2H+2).
\]
Here \(\operatorname{Boundary}\) is the output of the rational program search. All these choices precede the choice of a host. Either a one-defect graph through T exists, giving an unrestricted counterexample on at most \(2T-1\) sites, or the following conclusions hold.

## An arbitrary host in the second alternative

Let X be any finite simple dyadic-free graph satisfying both sparsity conditions with a. They are inherited by an induced region whenever the edge-count condition holds there as well. In this section **assume the edge bound on every induced region**. With \(a=2\) this follows at the actual minima used below. More generally one can use the known hereditary edge sparsity for dyadic-free graphs with an appropriate a.

As in [the matching proof](matched_shores.md), keep \(Z_0\) containing the low sites and at least three sites in all. Use any maximal family of inclusion-minimal nonempty sets V off \(Z_0\) with at most two outside neighbors and with pairwise disjoint closed supports missing \(Z_0\). Minimality here is among all sets off \(Z_0\) satisfying the two-neighbor condition, before testing the closed supports. Then with t their number,
\[
                     |X|\le C'\big(|Z_0|+Ht\big).                 \tag{2}
\]
Each closed support is an induced 2-connected two-terminal graph of order at most H. The terminal edge is absent, the terminals have internal degree exactly two, their edge completion is simple and 3-connected, and all other sites have their true X stars.

There is a necessary order change in the proof. **Bound the shore before invoking a comparison on it.** The graph on \(V\cup\partial_X V\) has the three-neighbor condition off its at most two boundary sites by minimality of V, even if it initially has only zero or one terminal. Indeed any proper nonempty subset of V has all its stars retained and cannot have fewer than three outside neighbors. The entire V has at most two other sites in this graph. Apply (1) to obtain order at most \(3A\). Now use the global comparison through H to get exactly the two poles, two incidences each and nonadjacency as in the matching proof. This also gives the stated connectivity. If a nonempty U avoids the closed neighborhood of \(Z_0\) and all packed supports and their neighbors, it contains no such V, since a minimal one in U would have its whole closed support available. Apply (1) to \(X[U\cup\partial_X U]\) to get expansion greater than \(1/(3A)\), just as there. Use the bounded comparison through \(k'\) for the boundary program giving (2). This uses no hypothesis on X being smaller than N.

All the individual comparisons in [the price calculation](matched_shores.md#exact-physical-prices-at-a-matching) use at most \(H+1\) vertices. In particular there are true consecutive passage options by [the unit lemma](unit_passage.md). With the [third margin input](third_margin.md), any simple cycle in the graph replacing the matching by edges, using k matched and l other edges, satisfies for \(k\ge1\)
\[
                        l\ge k+2,\qquad l>3k-3H^2.
\]
For \(k\le2H^2\) the comparison for \(l=k,k+1\) uses at most \(kH+1\le T\) vertices, and the second inequality follows from matching when \(k<H\) or from the interval argument otherwise. For larger k the interval argument alone gives both inequalities. No new comparison of order growing with the cycle is needed.

## Applying this at m or N

At a minimum m, every proper subgraph of order below m is 2-degenerate. Every nonempty equal-power projection lives on fewer than m sites. A repeated pair would give an actual dyadic. A dyadic in the projection would lift by the same price at each edge. Thus both sparsity tests hold with \(a=2\), the edge-count bound on the whole graph following by deleting each vertex in turn. The identical argument works at N. For \(m>2T-1\), absence of the global one-defect witnesses through T follows by the wedge test. For \(N>T\) it is immediate by order. For \(m\le2T-1\) or \(N\le T\) there is instead the stated finite order range. This includes the possibility that a minimum lies entirely in that smaller range.

Thus, under the written dependencies, an effective finite alternative covers **both** comparison classes. A 3-connected unrestricted minimum has order at most \(\max(A,2T-1)\) by taking Z empty in (1) in the large case. By [serial reassembly](serial_reassembly.md#the-branch-without-a-bivalent-vertex) the no-bivalent branch at the tie-broken N minimum is 3-connected, with the sharper bound from [the first effective theorem](effective_embedded_loss.md) at \(a=2\).

The unrestricted problem is still open. The second alternative can have linearly many bounded, fully physical, mutually disjoint two-terminal regions. The lengths on any given crossing cycle are independent, but a large collection in X does not require any one cycle to spend a large fraction of its length in the collection. Neither the upper comparison programs nor an exhaustive check through the smaller range has been executed.

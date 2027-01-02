# Sparse basis prices and one proper physical path at the first scale

2 January 2027 UTC. A cycle basis has a useful summability property when the indices double. This lets the first use of a smallest connecting tree carry all later costs within the scale of a **single** long generator. The proof also removes the marked logical input from [the previous proper-path lemma](expander_cheap_residues.md). The label set here can have unbounded order.

## 1. Statements

Let F be finite, simple, connected and dyadic-free, of order \(v\le2N\), with z vertices of degree below three. Use N as a numerical one-defect cutoff with strict comparison. Use
\[
   p=1/(1-\delta),\quad q=1+p>2,\quad b=p/q
\]
in the [guarded quotient estimates](radial_uniform_turn.md#1-parameters-and-statement). Let
\(\lambda_1\ge\lambda_2\ge\cdots\) be the lengths of a minimum total length basis of the binary cycle space of F by simple cycles. Extend by zeros. Write
\(\Phi(x)=\max(1,x)^{1/q}\ln^b(2+x)\). Then
\[
 \boxed{
    \lambda_j\ll\ln(2j)\big(z/j+\Phi(v/j)\big),\qquad
    \sum_{i\ge0}\lambda_{2^i}\ll z+\Phi(v).
 }                                                              \tag{1}
\]
The rank in the logarithm of the first estimate is the **requested rank j**, which may be much smaller than the order of any nonzero representative.

Let T contain at least two distinct actual sites of F. Write C for the union of all simple paths between two distinct T sites with open part off T. A single edge is allowed. Let d be the number of edges in any connected subgraph spanning T. For every fixed \(k\ge1\), assume
\[
                      |V(C)|>A_k(1+z+|T|)                      \tag{2}
\]
for a sufficiently large constant using [the physical local test](expander_local_alternative.md) and its dependencies. Then a single proper path between some two distinct sites of T has k disjoint ordinary two-port bodies, of bounded orders in terms of k, retaining all stars of F at their nonports. They lie wholly in the open path region off T and have independent changes of price one, with fixed first and last incidences. Every resulting price is at most
\[
 \boxed{
      d+O_k\left(1+z+|T|+\sum_{i\ge0}\lambda_{2^i}\right)
              \le d+O_k\big(1+z+|T|+\Phi(v)\big).
 }                                                              \tag{3}
\]
Here the open path region includes all alternatives in the bodies, not just the sites visited in one realization. For two terminals, d can be their distance. For arbitrary T the choice of pair is part of the conclusion. In particular taking \(k=s-1\) gives every residue modulo a fixed \(s\ge2\) in that budget.

The first bound in (3) uses no quotient support estimate. It holds also when an order-dependent path estimate has not been licensed. In applications to [the three-contact test](expander_cubic_arms.md#3-fold-every-private-region-before-asking-for-a-short-price), its second bound improves the log loss in the large-opening price and no marked logical theorem is needed for that price step.

## 2. Girth in terms of rank

A finite graph with m cyclic edges and binary cycle rank \(j\ge1\) has a simple cycle of length
\[
                            O((m/j)\ln(2j)).                    \tag{4}
\]
Delete all bridges and isolated sites. There remain only components of minimum degree at least two. If there are at least \(j/2\) of them, a smallest one costs at most \(2m/j\) edges. Otherwise let c be their count. Suppress the internal degree-two sites along each maximal chain, marking a single node on each pure cycle. There are at most \(3j\) resulting edges, counting loops and multiplicities, by the excess-degree sum \(2(j-c)\). Restore enough chain sites to break each chain into portions of length at most \(\lceil m/j\rceil\). This uses at most j additional edges in the reduced multigraph since an original chain of length a needs fewer than \(a/\lceil m/j\rceil\) additional nodes. Thus the reduced graph has rank j and at most \(4j\) edges. A loop or parallel pair suffices for (4), by lifting the portions.

In the remaining simple graph its average degree is at least \(2+1/4\), since the excess of edges over vertices is \(j-c>j/2\). It has a cycle of at most \(O(\ln(2j))\) edges by the [nonbacktracking entropy argument](basis_moment.md#3-localizing-the-girth-estimate). Indeed at any step, starting with a uniform directed edge, the next edge is uniform marginally. Conditional on the first edge, extensions with fewer than half the girth in additional steps have different endpoints, and the entropy per step is at least the logarithm of the average degree minus one, meaning \(\ln(\bar d-1)\). This follows by convexity of \(x\ln(x-1)\) on \(x\ge2\). Lifting gives (4). No simplicity assertion is made about a sum of cycles.

For nonzero \(\lambda_j\), all cycles of length strictly below \(\lambda_j\) span codimension at least j by the basis exchange argument. Take a rank-j quotient killing that span. The [blockwise representative](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) has precisely rank j, no nonzero kernel in its own cycle space, and cyclic edge count
\[
                          m\ll z+j+v^{1/q}
                                         (j\ln(2+v/j))^b .
\]
For this use one can take the j separate quotient coordinates as the list of functionals. The representative argument uses only their joint rank and the actual ambient block orders. In particular the sum of the internal low counts of contributing blocks is \(O(1+z+j)\) by charging leaf blocks to an original low site or a part of order at least N. If \(j>v\) the hereditary linear edge bound suffices directly. Every simple cycle in the selected union has length at least \(\lambda_j\) by injectivity. Applying (4) gives the first part of (1). Since the nonzero indices are at most \(O(v)\), summing over \(j=2^i\) uses the two bounded series with terms \((1+i)2^{-i}\) and \((1+i)2^{-i/q}\). This proves the second part.

## 3. Keeping the open choices away from an arbitrary number of terminals

Here is the terminal version of [the local alternative](expander_local_alternative.md#1-the-local-alternative). Take a physical subgraph J of F with a marked set covering all sites missing F incidences, all sites of degree below three in J and all sites of T in J. Suppose its marked fraction is below a fixed constant \(c_k>0\), and v is sufficiently large. Then for a constant \(K_k\) one of the following occurs on support of at most \(K_k\) sites in J.

* There is already a proper T path with k choices as in §1.
* There is a cycle with \(4k+8\) disjoint ordinary unit choices and at most one site of T on the cycle. The nonports of the bodies are unmarked and have their full F stars.
* There is a connected open set U missing T with all its F stars, exactly two exterior sites, and a proper traversal with k such choices wholly inside U.

To verify this, apply the [bounded extraction and block forest](expander_local_alternative.md#2-a-bounded-actual-test-with-its-own-marks) with parameter \(4k+8\). The long-string case gives the last outcome, keeping away from both end blocks so all chosen bodies have their ports in U. In a large nonbridge block B of the extraction with at most one T site, use exactly the previous proof with two adjacent labels in B. The cycle lies in B. Its full-star open body sites are off the marks, even when the T site is a port.

If B has at least two T sites, use **all** \(Y=T\cap V(B)\) instead. The marked interpretation of [actual label connectivity](shared_label_connectivity.md#1-the-statement) used in the local proof works for these labels as well. If any component off Y has even one adjustable pair, the first outcome holds directly, with both ports of every retained body off T. Otherwise every nonempty component off Y has at least two labels and disconnected adjustable label graph. With u marks in B after marking all its articulation sites in the extracted graph, this gives
\[
                      |B|\ll_k |Y|+u+|B|/N\ll_k 1+u .
\]
This is the same small-block bound as before. Summing it and counting strings proves the three-way test. This use of **all** actual labels in a multiply marked block avoids a cost growing with \(|T|\) in the number of required choices on any one cycle.

## 4. Growing a connected carrier

Adjoin a formal vertex y and edges from y to all of T. Write H for C with these spokes added. Use [the starting tree and projection](expander_cheap_residues.md#3-a-connected-collection-of-short-returns). Briefly, C is connected by splitting paths at terminal visits. Each surviving C site after one deletion still reaches a terminal by a direction on a witnessing path, so H is 2-connected. Any F ear on two distinct C sites, including a chord, belongs to C by taking a cycle using it and y in the augmented graph and splitting the real route at terminal visits. Hence every component off C has only one joint there. There are at most \(z+O(1)\) joints missing F stars in C. Every such omitted component has a low site of F or at least \(N-1\) sites by the strict comparison, and \(v\le2N\). Use (2) with \(A_k\) large enough throughout to ensure large v and N.

Take a tree spanning T with at most d edges and all its leaves in T. Every edge lies on a proper T segment. The tree with all spokes is already 2-connected by the same test. Start a carrier P with the tree, always retaining the spokes separately. At a round add short real cycles of C sharing an edge with P. Its real graph stays connected and the augmented carrier stays 2-connected. Mark all real sites missing F incidences, all original F-low sites in P and all sites of T. With \(M=1+z+|T|\), the count is at most \(B M+b_0\) for an absolute B, where \(b_0\) counts sites of P missing an edge of C. Stop on the first success of the local test in §3, including a direct T path. At \(P=C\) success is forced by (2).

Fix a threshold D. Suppose that the codimension of the span of the real cycles of F through length D is at most r. In H the augmented carrier cycles together with the real C cycles through D span codimension at most r. Indeed F splits over C and the hanging components at their sole joints. All C cycles therefore have the required span up to r dimensions. Every even list of spokes can be canceled by cycles using the initial tree. Apply the [frontier rank argument](expander_front_rank.md#1-lower-bound-for-any-edge-wave) in H to the augmented carrier. Its connectedness gives image dimension at least \(b_0/2\) when the complement has edges. The carrier cycles project to zero, so on adding the real C cycles through D with an edge in P the edge increase is at least
\[
                             b_0/4-r/2 .                       \tag{5}
\]
In particular \(b_0/2\) is at most the real cycle rank of F. No cost for an additional formal traversal of the starting tree occurs.

Let m be the real edge count of P. Before success, at \(m>B' M\) for sufficiently large fixed \(B'\), we have \(b_0\ge a_k m\) by the mark count, §3 and hereditary sparsity. At smaller counts use all real cycles in a minimum basis up to \(D=\lambda_1\), or equivalently all real cycles through that threshold. The carrier grows strictly by (5), since \(b_0\ge1\) until \(P=C\). If there is no real cycle then \(P=C\) already and (2) forces success there.

Once \(m>B'M\), use
\[
            j=\lfloor a_k m/8\rfloor,\qquad D=\lambda_j ,
\]
with \(B'\) large enough for \(j\ge1\). This \(\lambda_j\) is positive since \(b_0/2\) is at most the cycle rank. The rank deficiency is at most \(j-1\), by the basis list itself. Thus (5) multiplies m by at least a fixed factor greater than one until success. Each dyadic range of j occurs at most \(O_k(1)\) times, so the total cost of all large rounds is \(O_k(\sum_i\lambda_{2^i})\).

For small rounds use the **last carrier of real edge count at most \(B'M\)** as a fresh start, including the successful stage if still small. If there was none, take the initial augmented tree. At most one small round remains, costing at most \(\lambda_1\). This starting carrier is 2-connected with at most \(d+O_k(M)\) edges including spokes. At success every real edge is reached by overlapping cycles from an edge of the fresh start, at a sum of additional prices \(O_k(\sum_i\lambda_{2^i})\).

## 5. Recovering one proper path

A direct T path in §3 already suffices. For the other outcomes, designate an edge of the small cycle or an edge incident with U. Start with one cycle of the fresh augmented carrier using the relevant starting edge and a prescribed formal spoke. Move the edge designation by [the marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices) while retaining that spoke. We get one simple cycle D through y and the designated edge with the budget in (3).

For U, the cycle D necessarily traverses U between its two different contacts, since it contains y. Replace this section by the designated adjustable traversal. The bodies lie entirely inside U, and all added costs are bounded in terms of k. Removing y and splitting at T gives the desired proper path containing this entire traversal.

For a small cycle Q, use the D segment containing y between consecutive contacts with Q. They are distinct since the cycles share an edge and Q is real. Discard choices in Q touching either of these contacts and the possible single T site in Q. At most three bodies are lost. The two Q arcs, split at any internal T site, give at most three pieces. Each surviving choice is wholly on one piece, counting its traversal on Q. Thus one piece has at least k choices. Its whole Q arc joined to the selected D segment is a simple cycle through y. All k bodies lie off T and all their alternatives remain simultaneously available by their true nonport stars, as in [the two-arc argument](expander_edge_tail.md#2-retaining-a-specified-edge). After deleting y and splitting at T the piece lies on a single proper T path. Its first and last incidences are fixed since the bodies include neither endpoint. The added cost is at most \(O_k(1)\). This proves (3).

The formal spokes are used only to produce the simple path and the intermediate rank bound. No one-defect or dyadic test is made on any graph containing y.

## 6. Finite checks

The [colored checks](expander_colored_checks.py) and [receipt](expander_colored_checks.txt) include 500 rank-versus-girth fixtures and 476 sums on geometric indices. The [original carrier checks](expander_cubic_checks.py) and [receipt](expander_cubic_checks.txt) cover tree starts and marker moves at 4,408 rooted tests. These verify finite bookkeeping rather than the uniform asymptotic inputs.

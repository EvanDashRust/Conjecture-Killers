# A nearly quadratic number of passages on one physical cycle

1 January 2027 UTC. This improves the exponent in [the projection lemma](../../astra63/projection_cycles.md). The object constructed here is a simple cycle in the **original paths**. It may pass through one nominal bin many times, on disjoint intervals. A walk or an even set in the graph of bins alone would be insufficient. No minimum-order, degree, pricing or dyadic assumption on the physical host is used.

## 1. A prescribed return on two paths

Let P,Q be disjoint paths with r joining paths, called rungs, with separate ends on both P and Q, interiors off P and Q, and pairwise disjoint. For every fixed \(\epsilon>0\) and all sufficiently large r there is a simple path **between the two ends of P** using at least \(r^{1-\epsilon}\) entire rungs in this union.

This qualitative conclusion already follows from [the stronger quantitative rung theorem in Astra](../../astra63/almost_linear_rungs.md#1-statement). We give an independent short deduction to separate the dependence in the projection calculation from that of the earlier permutation proof.

Use [Bucić, Christoph, Pokrovskiy and Steiner, Theorem 1.3, p. 4](https://arxiv.org/pdf/2606.09742#page=4) at \(\epsilon/2\). The statement supplies a path with free endpoints. The following reduction to fixed ends uses [Locke's covering theorem for \(k=3\)](https://www.sciencedirect.com/science/article/pii/0095895682900363). Neither step asserts a long cycle in an ordinary ladder.

Keep just the r tips in their order along each rail as the abstract vertices, using edges for the intervals between consecutive tips, and a matching edge for each rung. Join the last of P to the first of Q, and the last of Q back to the first of P for the theorem on a cycle with a matching between its halves. The two added edges are entirely provisional. A coincidence of an added edge with a matching edge costs at most that one edge. Delete both added edges from the resulting path, losing at most two counted edges. One of at most three remaining subpaths uses at least \((r^{1-\epsilon/2}-2)/3\) matching edges. It needs no provisional edge at all.

Now add just the marker between the first and last tips of P. Suppress the first and last vertices of Q, each of degree two. The resulting simple graph is **3-connected** for \(r\ge5\). The P vertices form a cycle, each joined to the surviving bottom path by one matching edge or its suppressed version. With two P vertices lost every remaining P vertex still sees the intact bottom path. With two bottom vertices lost all surviving bottom vertices see the P cycle. With one loss of each type the surviving P path stays connected and every remaining bottom component contains a bottom extreme with two different neighbors on P before the losses. At least one survives. The same argument covers fewer losses. The two suppressed edges to the P vertices are distinct from each other and from all existing edges.

Trim the preceding subpath if it starts or finishes at a suppressed vertex and project it through the suppressions, losing at most two further counted edges. It remains a genuine path. By Locke ten simple cycles cover each edge on it at least four times. One uses at least \(2/5\) of its counted matching edges. Expand the suppressions. If the cycle uses the marker, open it there. Otherwise take its first and last contacts in the P order. They are distinct by the many counted tips. Use whichever intervening arc of this cycle contains more of the counted rungs, adding the disjoint P end segments to it. No vertex of either open added segment is on the cycle by the extreme choice. This retains at least half the previous rung count. Restore every rail interval, the original end pieces of P and each complete rung. The absolute constant loss fits the change from \(\epsilon/2\) to \(\epsilon\). This proves the fixed-end claim.

## 2. From high degree on bins to physical cycles

Use vertex-disjoint finite paths called bins and a finite simple graph X on them. For each X edge keep a private physical path, called an ear, between sites of the indicated bins, touching the bins only at its ends. Assume that at a site at most \(\Delta\) ears have tips. The open parts of the ears are disjoint and the ears have distinct edges. Let d be the average degree of X.

**Claim.** For every fixed \(\Delta\) and \(\epsilon>0\), at sufficiently large d there is one simple physical cycle in this union using at least
\[
                               d^{2-\epsilon}                    \tag{1}
\]
whole ears. Equivalently, for every fixed \(\eta>0\) a cap of fewer than L ears on each such cycle implies \(d=O_{\Delta,\eta}(L^{1/2+\eta})\), \(L\ge3\). At \(\Delta=1\), complete graphs on \(d+1\) bins with a separate site for each incidence show that the power two cannot be increased even without prices.

We can assume \(0<\epsilon<1/2\). Suppose no such cycle exists at arbitrarily large d. Put \(L=\lceil d^{2-\epsilon}\rceil\). Every simple cycle in X lifts by using one (possibly trivial) turn in each of its distinct bins. Thus X has circumference less than L. Use [the depth-first reduction](../../astra63/projection_cycles.md#a-dense-subgraph-of-order-at-most-3l) to obtain a subgraph of order at most \(3L\) and minimum degree at least \(d/24\). To recall, prune to minimum degree \(d/2\), and in a larger component take a deepest depth-first subtree of order greater than L. A union of its child subtrees of total order between L and \(2L\) sees at most L ancestors outside, by the fundamental cycles. Retain the union and these ancestors and prune to minimum degree \(d/24\).

Let A be the average degree at this point, \(A\ge d/24\). Split each bin into subpaths in order so that each retains at most \(2A\) tips, counting multiplicity. One can take maximal initial pieces with this cap and lose no tips. Every nonfinal piece has at least A tips since \(\Delta\le A\). Hence the total number of bins at most doubles. No original edge between bins becomes internal or repeated. Drop the unused connecting edges along bins. Write N for the new order, \(N\le6L\). We have average degree at least \(A/2\) and maximum degree at most \(2A\). A simple cycle obtained on these subpaths is still physically valid.

In the graph of these bins repeatedly remove a vertex of degree below \(A/32\), or split off a set of order b at most half the current component across fewer than \(A b/(100\log_2(2N))\) edges, dropping just the crossing edges. Use only proper nonempty sets. The first operation costs at most \(AN/32\) edges altogether. Each vertex is on the smaller side of at most \(\log_2 N\) splits, so these cost at most \(AN/100\). Since there were at least \(AN/4\) edges, a nontrivial final component G exists. Write \(n=|G|,\ l=\log_2 n\). We have
\[
             A/32\le\delta(G)\le\Delta(G)\le 2A,\qquad
             A/32<n\le N\le6L .
\]
Thus \(\log_2(2N)=O(l)\) and A exceeds every fixed power of l eventually.

## 3. Linking sparse sets through a random set

Use [Letzter, Methuku and Sudakov, Definition 3.2 and Lemma 5.1](https://arxiv.org/pdf/2503.07147#page=16), at \(1/16,\ c=3,\ q=1/4\). We verify the hypotheses using their base-two logs. Every nonempty set S of at most \(2n/3\) vertices has at least
\[
                   A |S|/(200\log_2(2N))
\]
outgoing edges by the cut bound on the smaller side. Even after deleting \(s |S|\) edges at \(s=A/(400\log_2(2N))\) it therefore has at least \(|S|/(800\log_2(2N))\) distinct outside neighbors by maximum degree, at least \(|S|/(16 l^3)\) eventually. Also \(s\ge 2 l^{48}/q^{10}\) eventually. The cited result says that, with probability tending to one, a q-random set V simultaneously permits pairwise vertex-disjoint paths with interiors in V for any prescribed pairs of distinct terminals outside V satisfying
\[
            |N_G(X)\setminus X|\ge 100 l^{40}|X|/q^6
                      \quad\text{on every terminal subset X}.     \tag{2}
\]
All terminals must be different. In particular we can choose them after the set is drawn.

In each bin read the tips of G edges in order, breaking ties arbitrarily. The first and last \(\lfloor \deg_G(v)/10\rfloor\) incidences are its left and right lists. The central sites are strictly between the two lists, disallowing ties with either list. At least half the G edges have both tips central. Indeed the loss at the lists is at most \(2|E(G)|/5\), and at most \(2\Delta n\) further incidences were tied.

Independently at every vertex of G choose one of five roles. Put it in V with probability q, in a connector set B with probability \(b=l^{-60}\), in each of the two target sets P and Q with probability \(p=l^{-120}\) each, and leave it idle otherwise. These roles are mutually exclusive. We can impose the following conditions together with the conclusion of the linkage result.

* Every left and right list sees at least \(A b/1000\) distinct B vertices. Every vertex has at most \(4A b\) neighbors in B and at most \(8A p\) in the combined targets. This follows from binomial concentration, simplicity and the bounds on \(\delta(G),\Delta(G)\), since \(A p\gg l\).
* There are \(\Omega(n A p^2)\) central edges between P and Q. The expectation has this order and the variance is \(O(n A^2)\), since disjoint pairs of edges have independent tests and only \(O(n A^2)\) pairs share a vertex. Both sets have at least three vertices then by the degree bound.

Match each target's left and right requests to **different** B vertices, with no reuse across any requests. In the request-to-B bipartite graph the minimum request degree exceeds the maximum B degree since \(b/p\to\infty\) and the lists at a target are disjoint. Hall's criterion follows by counting edges. Moreover every \(X\subseteq B\) satisfies (2). Counting all incidences from X against the upper bound of \(4A b\) per receiving vertex gives at least \(|X|/(128b)\) neighbors before excluding X itself. This suffices, since \(1/b=l^{60}\).

## 4. Two disjoint circuits and the final path

Choose an arbitrary cyclic order in P and another in Q. Pair each target's right connector to the next target's left connector in its order. Apply (2) with these pairs. Use also the matched edges between targets and connectors. This gives two vertex-disjoint **simple cycles of bins**, one for each target set. At a target the two incidences use opposite lists, at every other bin there is just one turn. In particular all central sites in the targets occur on the two physical cycles obtained by lifting. No central P-to-Q edge is used in this lift. The cycles have disjoint vertices even on the actual bins.

Greedily take a matching on the physical tips among the central P-to-Q edges, retaining at least
\[
                      r\gtrsim_\Delta n A l^{-240}
                                 \gtrsim_\Delta d^2/(\log_2 d)^{240}
\]
whole ears between these two cycles. A selection removes at most \(2\Delta\) edges. The interiors of the rungs avoid the cycles and one another. Remove the open part and edges of a single connecting ear on each cycle, retaining its two endpoints. On the resulting two rails apply §1 at \(\epsilon/4\), taking the first rail as top. Restore the removed top ear to close. This is a single simple physical cycle, since that removed ear has no other contact with either rail or the rungs. It uses at least \(r^{1-\epsilon/4}\ge d^{2-\epsilon}\) distinct selected ears, a contradiction. No cost or degree was assigned to visiting the same original bin on disjoint intervals. All other edges encountered along this circuit are additional to the stated count.

## 5. Arithmetic consequence

Suppose now each ear has private alternatives with the same two tips, their lengths differing by one or two and the shorter length at most B. Bins have length at most B. Different ears have disjoint open supports avoiding the bins and distinct tips on each bin. If the union is dyadic-free, for every fixed \(\eta>0\) we obtain
\[
                        \boxed{d=O_\eta(B^{1/2+\eta}).}           \tag{3}
\]
Indeed in [adjustable projection](../../astra63/adjustable_projection.md) thin to the same difference and balance the parities as there. Its small-order test first reserves the return network, thins the work edges by the fixed separation of the tips and still keeps average degree \(\Omega(d)\). Apply (1) to the work edges, so the actual cycle uses \(\Omega_\xi(d^{2-\xi})\) work ears. Take \(\xi>0\) sufficiently small that \((1/2+\eta)(2-\xi)>1\). At \(d\ge B^{1/2+\eta}\) and growing B this number dominates \(B\log^6(2B)\). The same overshoot and reserved closure, with distinct omitted turns, therefore reaches the specified dyadic center exactly using work options. The large-order test in that argument does not call the permutation bound. Bounded B is covered by the old estimate. One may also allow a fixed multiplicity at each site by first thinning the ears at cost at most \(2\Delta\) to make the physical tips distinct. All these substitutions are on a single physical cycle.

This changes the crossing count at scale R. For example on \(O(1+m/R)\) bins with a simple incidence graph of \(\Omega(m)\) such switches, \(R\to\infty,\ R\le m\), at any fixed \(\delta>0\) only \(o(m)\) can have both prices at most \(R^{2-\delta}\). Use (3) on this selected subgraph with \(B=\max(R,R^{2-\delta})\), choosing \(\eta\) small enough. The right side of (3) is then \(o(R)\). The former testing threshold used \(R^{9/7-\delta}\). This is a uniform charge for *independent* passages, not an assertion that missing physical incidence data in a quotient can be supplied. In particular three edges of a common star cannot all be used on a simple cycle.

For repeated sites and parallel passages see [the weighted version](parallel_ears.md) and [checks](check_square_ears.txt).

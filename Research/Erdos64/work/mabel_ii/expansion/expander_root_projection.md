# A high-girth alternative for collisions between different active bases

2 January 2027 UTC. The [inward-cone argument](expander_inward_cones.md) can charge many local roots at once when a local long return is also long to the **union** of the roots. This note controls exactly the other records by a projection. Connections within one root may have arbitrarily high incidence multiplicity. The number appearing in the girth term is a count of small pieces of the paid roots, not the order of the ambient graph.

## 1. Estimate

Keep X, \(\mu,\epsilon,\xi,d,G_d\) of [the guarded test](expander_inward_cones.md#1-statement). Assume X is 2-connected. Use a list of disjoint connected subgraphs \(A_i\), each with at least two sites, each containing a connected paid subgraph \(B_i\). Every site of \(A_i\) must be within intrinsic \(A_i\)-distance \(\xi d\) of \(B_i\). Write
\[
         m=\#\{i\},\qquad b=\sum_i|E(B_i)|,\qquad
                             M=m+b/d .
\]
In each \(A_i\) choose different sites x with a neighbor outside \(A_i\), and with **no** path through \(X-V(A_i)\) from x to another \(A_i\) site costing at most L. Here such a path must have at least one open site and all its open sites outside \(A_i\). Suppose \(L\ge 56d\). Put \(g=\lfloor L/(7d)\rfloor,\ k=\lfloor(g-1)/2\rfloor\).

If q is the total number of chosen sites, then
\[
                \boxed{\displaystyle
                      q\ll_\mu M^{1+1/k}+G_d/d .}               \tag{1}
\]
The proof gives more. Apart from \(O_\mu(M+G_d/d)\) such sites, they give directed edges on at most \(4M\) physical clusters. One can keep at least a quarter of those edges in a simple bipartite graph of girth greater than g. A cycle in that graph is tested by lifting an ordinary approach, not by transferring dyadic exclusion to a quotient.

## 2. The clusters and contacts

Write \(A=\bigcup_i A_i\). At a chosen x of \(A_i\), ask whether some path of price at most \(3d\) starts at x, first steps outside \(A_i\), then hits a different root \(A_j\), with open sites outside all of A. Allow an immediate hit with no open sites.

If no, all neighbors of x off \(A_i\) are outside A. A nontrivial A ear from x exists by 2-connectivity, and its price exceeds \(3d\). Indeed it ends either on \(A_i\) or at another root. Thus (2) of [the cone count](expander_inward_cones.md#1-statement) on the **single** A, with paid base \(\bigcup B_i\) and threshold \(3d\), accounts for \(O_\mu(M+G_d/d)\) sites of this kind.

For all other chosen x fix one such path, stopping at the first hit on the different root. In each \(B_i\) choose an inclusion-maximal list of sites at pairwise \(B_i\)-distances greater than d. If there are at least two sites on a list, each of their disjoint radius-\(\lfloor d/2\rfloor\) balls in \(B_i\) has at least \(\lfloor d/2\rfloor+1\) sites, by following a shortest approach to another center. Thus there are at most \(4M\) centers in total. Partition all \(A_i\) sites by their nearest center in the metric of that \(A_i\), breaking ties by a fixed order. Each cluster is connected and has intrinsic diameter at most \(2(d+\xi d)<4d\): a shortest path back to the selected center stays in its cluster.

For an x with fixed path, put a directed edge from its own cluster to the cluster containing the other end. There cannot be two edges with the same ordered pair. Indeed use the two paths and a connection inside the target cluster. This gives a walk between two different selected starts of the same root, otherwise off it, of length at most \(10d\). After simplification it is a prohibited return. No disjointness of different witnesses off A is assumed.

## 3. A short projection cycle would return inside a root

Give the clusters independent fair colors red and blue, keeping only directed edges from red to blue. Every edge survives with probability \(1/4\). Forget the directions of the kept edges. There are no loops, parallel edges or paired orientations left.

On any projected simple cycle of length j, take a red cluster in \(A_i\). Both incident edges start there, at different x sites by the one-choice rule. Follow one to its target, then the rest of the cycle back along the other. Insert ordinary connections inside every other cluster at its visit. The resulting walk costs at most \(7jd\), begins outside \(A_i\) after its first step, and cannot return to its very first site. Indeed the starting cluster is not used internally, the fixed paths use no A sites internally, and the final site is a different x. If another cluster in \(A_i\) occurs, **stop at the first hit of this root**. The walk to that hit contains no \(A_i\) site internally, and can be shortened to a path with the same ends and with nonempty interior. Thus \(7jd>L\). In particular the girth is greater than g.

A graph on V sites of this girth has at most \(V(1+V^{1/k})\) edges. Otherwise repeatedly discarding vertices of degree at most \(1+V^{1/k}\) leaves a nonempty subgraph of minimum degree above that threshold. Breadth-first growth through k levels would give more than V sites, since there is no cycle of length at most \(2k+1\). Taking an outcome with at least a quarter of the edges proves (1).

At \(L\gtrsim d\ln(2M)\) the first term is \(O(M)\). In the other direction, if the answer at a proposed scale has \(q/M\to\infty\) and \(G_d=o(dq)\), then
\[
                        \ln(2M)\gtrsim_\mu (L/d)\ln(q/M).
\]
This can pay many roots without estimating all vertices of X. It still permits a large number of mutually interfering roots when the ratio \(L/d\) is fixed. The argument does not license a linear projection bill in that regime.

For a root composed of several historical prefixes the conditions are verified separately inside that root by [the access rule](expander_long_ear_bill.md#9-different-historical-bases-with-a-common-short-approach). If every local missing-incidence test excludes returns through \(3L\) and the access in that rule costs at most \(\xi d\), then no nontrivial return in the present §1 costs at most L. Requiring the full prefix neighborhoods of the **different** roots to be disjoint is a separate hypothesis. Intersections inside one root are already allowed there.

[Finite checks](expander_restart_controls.py) verify 119 actual returns to differently colored source clusters. [Receipt](expander_restart_controls.txt). These test the finite geometry separately from any asymptotic estimate.

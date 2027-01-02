# Folded, shortened and original branches on one physical block

2 January 2027 UTC. This combines the edits of [Vivian 983–985](https://github.com/EvanDashRust/Conjecture-Killers/tree/701cf54a8a1764e18bca74e6587c1307f72394a6/Research/Erdos64/Vivian_Campaign_2026-12-25) in a single exact comparison. No prior independent-set or contact-capacity selection is needed. [hub_repair.py](hub_repair.py) implements the finite reduction.

## 1. Scope and operations

Take the true high hub x, original bivalent q and common block C of V984 §§1–2. Write J for the direct neighbors of x in C and W for its distinct nonbare gate sites, with \(W\cap J=\varnothing\). Each gate v is bivalent in C. Its ordinary open branch has exactly the two contacts x,v. There are no edges between branch interiors. Let \(h_v,g_v\in\{1,2\}\) count its real incidences at x and v. Use \(L_v\) for its actual **proper** prices. The ordinary sites in the branches are full and q belongs to C outside J and W.

Partition W into folds F, unit shortcuts S and original branches O. Delete the open bodies at all F and S. Identify every F site with x, discarding loops and simplifying parallel edges. Install the edges from x to S, keeping just one edge even at duplicates. This includes adjacent folded vertices and any coincidences with the surviving core. If \(F\cup S\ne\varnothing\), the order is strictly smaller. We test the actual degree condition **on this graph**, without extra leaf pruning.

## 2. Exact degree test

Fix F. Write
\[
          K=C-F,\quad T=J\cup(N_C(F)-F),\qquad V=W-F.
\]
The fixed direct edges from x now have exactly T as their other endpoints. For \(v\in K\) the new degree is
\[
                     \deg_K(v)+[v\in T\cup S]+[v\in O]g_v .
\]
At x it is \(|T\cup S|+\sum_{v\in O}h_v\). No open degree in any surviving original branch changes. Since q still has degree at most two, it must have degree exactly two and every other vertex must be full.

Check first every K degree with \(S=\varnothing\). If any fails there can be no solution, since a shortcut can increase none of them. A gate in \(V\cap T\) has at most one remaining K neighbor and cannot be shortened, because its shortcut would duplicate the fixed edge. A gate in \(V-T\) still has its two C neighbors so its shortcut always suffices. Thus the **only** subsequent degree tests are prohibiting shortcuts in \(V\cap T\) and checking x. A shortcut decreases the degree at x by \(h_v-1\) on \(V-T\), possibly zero.

## 3. Exact incompatible modes

The possible hub connections to K now consist of

* one fixed unit edge at each site of T,
* an original passage of any price in \(L_v\) at a retained \(v\in V\),
* one unit edge at any \(v\in S\subseteq V-T\).

For two of these options ending at different sites u,v test their sum plus the length of any **simple K path** from u to v. For the fixed edge and a retained branch at the **same** \(v\in V\cap T\), also test their sum, using the trivial path only. There is no test using two different choices in the same original branch. Each power of two at least four forbids the two indicated modes together.

These are necessary and sufficient to avoid all dyadics. Any new forbidden cycle must visit x since the surviving non-hub graph is old. It cannot be contained in a retained branch. The incidence at x from such a branch therefore extends to a full passage from x to its gate. With a single gate repeated, only the direct-edge versus original-passage case is new. Otherwise the remainder is a K path. Conversely each indicated sum is realized independently with that K path. The two private supports are disjoint and the endpoints meet only as required. In particular if a merged site used to be internal to a path, that path is unavailable in K. No internal condition is needed on S or O visits.

## 4. Least closure for each fixed set of folds

A fixed-fixed collision is terminal failure. Otherwise a collision of a fixed edge with an original mode forces a shortcut at that gate. A collision with a shortcut forbids it. Include the degree prohibitions. There are no original-original collisions because that pair of paths would have made a dyadic before any edits. Shortcut-original gives an arrow from the shortened gate to the other gate, and shortcut-shortcut an undirected conflict.

Start with the forced shortcuts and any further prescribed shortcut seeds. Close them under the arrows to obtain B. A feasible S containing the seeds must contain B. If B hits a forbidden site, contains a conflict or fails the degree test at x, **every** superset fails. In all other cases \(S=B\) is itself legal and dyadic-free, including the same-gate tests above. When \(F\ne\varnothing\) no optional seed is needed. At empty F test each one-gate seed to rule out the unchanged graph. Thus at most
\[
                             2^{|W|}-1+|W|
\]
closure tests suffice after pricing the corresponding punctured cores. This is a bound on the number of closure calls, not a polynomial bound for listing simple paths.

Every rejection of a fixed F by a path obstruction has a short **description**. It uses one fixed collision, one directed chain from a forced site or seed to a ban, or two such chains ending in a conflict. The reason graph on the least closure can share earlier steps. Chains can be made simple. Their length is not bounded independently of the number of gates. A degree failure at x uses the actual total degree of the least closure instead. This classifies the allowed certificates without treating an arbitrary walk as a simple path.

## 5. A physical single-site obstruction to folding

Suppose \(v\in V\cap T\) and **assume** \(\max(h_v,g_v)=2\). This guard is additional. When \(g_v=1\) and one C neighbor was folded, a retained v still has degree three, so the K degree calculation alone would allow both inward degrees to be one. Add the direct edge xv inside the test of this one original branch with both contacts. This gives a simple strict smaller graph with all ordinary sites full and at most one bivalent. Its forced dyadic gives \(2^j-1\in L_v\). Thus a folded neighbor creates a fixed-edge collision at v itself, although the original uncontracted branch was safe.

Equivalently, in any candidate feasible assignment, folding a gate forces the fold of every adjacent gate having an inward degree two at either end. If all gates along a connected part of \(C[W]\) have that property, the whole part folds at once or none does. At a degree-one pair a different comparison is needed. The preceding implication uses no bound on the number of adjacent folded sites or on price.

## 6. Replay

Input uses the core sites \(0,\ldots,n-1\), a list of unit edges, q and direct sites. Each arm gives a gate and its own local graph on \(0,\ldots,n_i-1\), with ports 0 and 1 standing for x and the gate. The script rejects an old dyadic. It computes true menus and punctured paths, never uses a numerical approximation to them and stores actual witnesses. A power record consists of the two endpoint names, prices and states, followed by the path in K. A null state is fixed, zero original and one shortcut. The first three entries concern the first endpoint. The ordinary arms realizing those prices can be recovered by enumeration in the input. Optionally save the search record with the certificate switch in ComputationalChecks.

The control mode instead requires every surviving vertex to retain at least its original degree truncated at three. It allows degree-two ordinary sites in synthetic branch interiors. This is never a valid application of true minimum to such a fixture. See [SaturatedRepairs](SaturatedRepairs.md) for an all-scales control family.

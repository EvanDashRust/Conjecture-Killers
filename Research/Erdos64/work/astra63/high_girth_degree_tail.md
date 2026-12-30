# An explicit degree-tail bound by nonbacktracking walks at large girth

30 December 2026 UTC. This argument is separate from [the uniform path test](uniform_path_edges.md). It bounds the total number of incidences at high sites, rather than the number of these sites alone. The proof uses short dyadic projections, then a branching test at several distances from a random endpoint.

## 1. Statement

Let G be a finite simple dyadic-free graph of minimum degree at least three and order n. Suppose that the sites of degree above three are independent, that G has at most \(2n\) edges and there is no smaller unrestricted counterexample. All these conditions hold at an unrestricted minimum with fewest edges second. Indeed deleting an edge between two high sites would be admissible at the same order. Unless the graph is cubic, deleting any edge gives a 2-degenerate graph by the same minimum assumption, which implies the size bound. Cubic graphs satisfy that bound directly.

Let \(s\ge2\) and \(H=2^s-1\). Suppose the girth is greater than \(2H\). For any real \(d\ge4\) put \(Z_d=\{v:d_G(v)>d\}\). Then
\[
       \sum_{v\in Z_d}d_G(v)
           \le 200H^2 d |Z_d|+24\cdot2^{-s/3}n .                   \tag{1}
\]
Consequently for every positive integer J,
\[
      \sum_{v\in Z_{2^{J+1}}} d_G(v)
           \le (1600H^2/J+24\cdot2^{-s/3})n .                     \tag{2}
\]
In particular a given small fraction can be attained explicitly by first increasing the girth requirement and then the degree cutoff. These estimates alone do not produce a cubic subgraph.

## 2. A short-path transversal

Write \(Z=Z_d\), and call red each vertex outside Z with a neighbor in Z. Write R for this set. For each
\[
                  h=2^i-1,\qquad 1\le i\le s,
\]
take a maximal family of simple paths of length \(2h+2\) between distinct sites of Z with mutually disjoint interiors outside Z. These give edges on Z. Duplicate pairs would make a dyadic because the interiors are disjoint. A dyadic in the projected graph would lift at the fixed price \(2h+2\), again impossible. Since \(|Z|<n\), the projected graph is 2-degenerate and has at most \(2|Z|\) edges. Let T be the union of all these path interiors. Then
\[
               |T|\le 2 |Z|\sum_{i=1}^s(2^{i+1}-1)\le8H|Z|.
\]
There is no path of exactly \(2h\) in \(G-Z-T\) between two red sites for any of these h. Appending their incidences to Z gives either a dyadic circuit, if the high ends agree, or a new member of the corresponding family.

In \(G-Z\), let U consist of the vertices of degree zero or one. Each has at least two neighbors in Z. Using just one pair per such site gives a simple dyadic-free projection by the same argument at price two, so \(|U|\le2|Z|\).

## 3. Endpoint and midpoint accounting

Add one temporary loop at each member of U in \(G-Z\), counting it twice in the degree. Call the new graph Y. This is for sampling only. It has minimum degree at least two and total degree
\[
                       V\le4n+4|Z|\le8n.
\]
Use the stationary nonbacktracking walk, starting with a uniformly chosen directed edge, with two orientations per loop, and then choosing uniformly among all continuations other than the reverse. The distribution on directed edges remains uniform since each directed edge has incoming transition probabilities summing to one. At any time the vertex law is its degree divided by V.

Let \(\rho\) be the probability of a red site at one time, and a the probability that the endpoint of H steps is red and the whole vertex sequence from time zero through H avoids \(T\cup U\). Start at time zero with the head of the initially sampled edge. Call the latter event E. The union bound gives
\[
                e=\rho-a\le (H+1)(8H+2)(d+2)|Z|/V.
\]

For each h in §2, among all successful continuations of any given prefix through time \(H-h\), there is at most **one** first step. Two different continuations starting differently would have disjoint suffixes after this site. Indeed a repetition or reunion would give a cycle of length at most \(2h\) in the original graph, since these portions avoid all temporary loops. Their union would therefore be a clean path of length \(2h\) between red sites, which §2 forbids.

Let X count how many of the s indicated sites at times \(H-h\) are not red. On E each such site has degree at least three in Y, so the unique allowable continuation has probability at most one half. Consequently
\[
                              \mathbb E[{\bf1}_E2^X]\le1 .
\]
This follows by backward induction on the decision tree. At an indicated nonred site at most one child can succeed, with transition weight at most one half. At the remaining sites use the full sum of transition probabilities.

The probability that a red endpoint is preceded h steps earlier by another red site along a clean portion is at most \(\rho/2\). In a stationary walk, at a given red site look h steps in each direction and require the other endpoint to be red and the joining portion clean. These two events have equal probabilities by stationarity, and are disjoint. If both held, the \(2h\) steps would form a simple clean path by the girth bound, again violating §2. Thus
\[
                        \mathbb E[{\bf1}_E X]\ge s(a-\rho/2).
\]
When \(\rho>4e\), we have \(a>3\rho/4\), so Jensen's inequality on E gives \(a\le2^{-s/3}\). In all cases
\[
                              \rho\le4e+2\cdot2^{-s/3}.
\]

## 4. The tail

All neighbors of Z are cubic in G. Thus
\[
     \sum_{z\in Z}d_G(z)\le3|R|\le\tfrac32 V\rho
                \le 6(H+1)(8H+2)(d+2)|Z|+24\cdot2^{-s/3}n .
\]
This implies (1). Finally \(\sum_{i=2}^{J+1}2^i|Z_{2^i}|\le2\sum_v d_G(v)\le8n\). Apply (1) at a dyadic cutoff in this sum with \(d|Z_d|\le8n/J\) and use monotonicity of the tail. This proves (2).

The size input can be replaced by a common finite bound on edge count divided by order for G and each of the short dyadic-free projections of §2. This gives corresponding constants in (1)–(2) by replacing two in the edge bounds. The stated explicit constants use the minimum-order license above.

The [walk controls](check_high_girth_degree_tail.py) and [receipt](check_high_girth_degree_tail.txt) compute the clean terminal masses and multiplicative bounds by exact directed-edge recurrences in finite marked examples, and separately check the degree summation. They use the indicated distance exclusions directly. The examples do not model every assumption on G.

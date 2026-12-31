# An effective bound uniform in the number of deleted vertices

31 December 2026 UTC. Written deduction from [the one-site test](effective_apex_test.md), the marked event exclusion in [the variable-aperture argument](variable_apex_bands.md) and the block estimates in [the fixed-deletion procedure](fixed_deletion_decision.md). The new test has size depending on L alone. It pays many actual paths of a single power length per occupied group. Unboundedly many true deleted labels are allowed, with arbitrary incidences at each.

## 1. Statement

Fix \(L\ge4\). For a finite 2-connected simple dyadic-free graph H of order n, let d be its number of sites of degree below three. Suppose that \(S\subset V(H)\) has size \(k\ge1\) and every cycle of \(F=H-S\) has length below L. Let \(N_3\) denote the minimum possible order of a finite nonempty simple dyadic-free graph of minimum degree three, with infinity allowed.

* There is a **computable integer** \(C_L\) such that, for every \(n\le N_3\),
\[
                           n\le C_L(d+k).                       \tag{1}
\]
  This includes a one-defect minimum, since such a minimum cannot exceed the unrestricted one.
* If [the one-site test](effective_apex_test.md) returns no example, the following estimate holds even without an order condition:
\[
                  n\le C_L(d+k\lceil\log_2(2k)\rceil^2).       \tag{2}
\]

It suffices for (1) to use the version of the one-site procedure permitting an unrestricted genuine counterexample as a separate output. If that procedure finds a counterexample of order A then \(N_3\le A\), so choose \(C_L=A\) for (1). Otherwise we have the absence of \(\mathcal A_{1,L}\), the full one-site example at L, and the two-contact margin and unit inputs explained there. Assume these for the rest of the proof. Only the **termination** of the computations below will rely on a limiting argument.

## 2. An explicit preliminary charge

Mark the m vertices of F seeing S. Write
\[
       P=L^2,\qquad D=(10(P+2)^3)^{P+3},\qquad C=10^8(P+2)^4D^2.
\]
Use \(h=\lceil\log_2(2k)\rceil\) for (2) and \(h=1\) when \(n\le N_3\). Then
\[
                     n\le C(m+d+1+k h^2).                     \tag{3}
\]
Indeed use [the explicit block count](fixed_deletion_decision.md#3-an-explicit-bound-by-marks-in-a-2-connected-host), replacing \(b_0\) there by \(m+d+1\). The extra possible low sites enter only as additional exceptions, so the same leaf, branch and incidence bounds apply. The only other change is that the number q there of bad-block edges and edges incident with S can now be taken as
\[
               q\le 11DP b_0+2m+5000 k h^2.
\]
At unrestricted order, apply [the unbalanced estimate](elementary_projection_size.md#an-unbalanced-bound) to the edges between S and the marks and the first estimate there to the edges inside S. For \(n\le N_3\), if \(k+m=n\) we already have (3). Otherwise the induced graph on S and the marks has fewer than n vertices and is 2-degenerate by the definition of \(N_3\). In particular it has at most \(2(k+m)\) edges.

For clarity, with b bridges and g good blocks, the unchanged inequalities are
\[
 b\le g+30 b_0,\qquad
 g\le30 b_0+(1+2P(P+1))q,\qquad
 n\le k+b_0+11Db_0+2b+3Dg.
\]
Here the second inequality uses 2-connectivity of H for the cyclicity of each compressed good edge and independence of the good-block prices on a single projected circuit. These bounds imply (3) with the displayed C.

## 3. A finite local test with only one artificial vertex

Fix \(Q=128C,\ u=Q(P+1),\ \tau=1/(256C)\). For each positive integer b put
\[
                  B=b^2,\qquad \ell=\lceil\log_2(2B+2)\rceil.
\]
Consider simple graphs J with one special vertex z, a boundary U of at most u vertices disjoint from z and at most \(2B\) other vertices, called open. Require:

1. There are no edges between z and U. At least \(\tau B\) open vertices see z. At most b open vertices have degree below three, counting z.
2. \(J-z\) is dyadic-free of circumference below L, and \(J-U\) is dyadic-free. Thus a dyadic in J would have to meet both z and U.

The test passes at b if every such graph has some power \(p\ge2\) with b simple paths of length p from z to U, with pairwise disjoint interiors consisting entirely of open vertices. Their ends on U may coincide. This is a finite exhaustive test and \(p\le2B+1\).

### Eventual success

If the test fails along \(b\to\infty\), the offending J have order comparable with B. The numbers of edges are \(O_L(B)\): in \(J-z\) every subgraph of minimum degree at least L contains a cycle longer than L by taking a longest path and the farthest neighbor of one endpoint. Include z, U and all low open sites in Y. Enlarge Y by the [slow degree cutoff](fold_or_cycle_band.md#3-a-uniform-root-argument-with-only-bounded-physical-tests). This uses only a bounded average degree. We have \(|Y|=o(B)\) and the degrees on the survivors are uniformly integrable. In particular every fixed-radius neighborhood in \(J-Y\) of \(o(B)\) sites has \(o(B)\) sites.

At a fixed power \(p\ge2\) take a maximal family of simple paths of length p between different Y vertices with disjoint open interiors outside Y. The number is \(o(B)\):

* For two ends different from z the projected graph is simple, as a repetition would give a dyadic in \(J-z\). Every projected circuit lifts there with price multiplied by p, so the projected circumference is below L. The same longest-path test bounds its edge count by \(L|Y|\).
* With z and a Y end outside U there is at most one path per end, by doubling inside \(J-U\).
* For z and a U end there are fewer than b paths in the entire family by the failed test.

Mark each surviving vertex with a neighbor in Y. Use the uniform-root marked limit on \(J-Y\), as in [the local transfer](apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses). The interiors of the above maximal family are negligible at each fixed p, even with any fixed-radius enlargement. Outside the flags for \(p=2\) the surviving vertices have at most one Y neighbor. Thus in the limit every bivalent is marked and the minimum degree is at least two. For every fixed dyadic \(p\ge4\) a path between two distinct marks of length \(p-2\) avoiding the flags would extend the family if the corresponding Y sites differ. For equal Y sites it gives an actual dyadic in \(J-z\) or \(J-U\), since its interior is off Y. This proves dyadic avoidance on adjoining a single common vertex to the marks in the limit. Every cycle without the common vertex has length below L. All these assertions hold almost surely on the connected rooted component by the countable fixed-radius tests. The uniform-root limit is unimodular and has finite expected degree, exactly as in the cited local transfer.

The marked-event exclusion in [Sections 2 and 4–7 of the variable-aperture proof](variable_apex_bands.md#2-preliminary-inputs-and-the-marked-setting) applies. It uses no 2-connectivity of a graph approximating the marked law. We need no unmarked step here. At least \(\tau B-o(B)\) vertices surviving in the approximants see z and so are marked, contradicting that exclusion.

Consequently we can compute a b passing the test with
\[
     \frac{2(P+1)}{B}+\frac8Q+6\tau+
                       \frac{8(P+1)\ell}{b}<\frac1{2C}.        \tag{4}
\]
For example try successive positive integers meeting (4) until one passes. There is no need to know an eventual threshold. Fix this b for the rest of the proof.


## 4. Restoring the actual labels

If \(n\le B\) there is nothing to show for the final constant below. Otherwise take [the bag partition](fixed_deletion_decision.md#4-detecting-the-bound-by-small-graphs) in F at B. There is a set X of size at most \(2(P+1)n/B\) and a partition of \(F-X\) into at most \(6n/B\) groups of at most \(2B\) sites each, of which the exceptional groups together have at most \(8n/Q\) sites. For every other group I there is a boundary \(U\subseteq X\), \(|U|\le u\), containing all F neighbors of I outside it. Different I are disjoint but their boundaries need not be.

In the minimum-order version, if \(k+|X|=n\), (4) implies \(n\le2k\). Otherwise every graph on \(S\cup X\) or fewer vertices which is simple and dyadic-free is 2-degenerate. This statement applies to **projections**, not only to literal subgraphs.

Count marks. Lose at most \(|X|+8n/Q\) at X and the exceptional groups. Lose at most \(6\tau n\) in groups containing fewer than \(\tau B\) marks, and at most \(2b d\) in groups with more than b sites of low degree in H. For any remaining group use the following alternatives.

* If some open site of I has two S neighbors, take that price-two path between two different S sites.
* Otherwise take J consisting of the F graph induced on \(I\cup U\) with a new z joined to exactly the marks of I. Every site in I has retained its degree, now counting z. If \(J-U\) has a dyadic cycle it passes through z. Restore its two true deleted neighbors. They are distinct, for equal ends would give a physical forbidden cycle. We get a power path between different S sites with interior in I.
* Otherwise J passes the hypotheses of the finite test. Take the b paths at a common power from that test, restoring the first real S incidence on **each** path. Thus the result is b paths from S to X whose interiors are disjoint subsets of I.

For the first two alternatives select one path per group. At each fixed power the projected graph on S is simple and dyadic-free. Indeed all interiors lie in disjoint groups off S. A repeated unordered pair of ends would lift to twice that price and a dyadic circuit lifts to a dyadic by multiplication. Hence we have at most \(128 k h\) such groups per power by [the explicit estimate](elementary_projection_size.md#a-breadth-first-bound), or by the smaller-order comparison in the minimum version. There are at most \(\ell\) tested powers. These groups cost at most \(256B\ell k h\) sites.

In the last alternative all the selected interiors off \(S\cup X\) are pairwise disjoint at once, including within each group. At a fixed power this gives a simple dyadic-free bipartite graph between S and X by the same doubling and multiplication. It has at most \(2|X|+4096 k h^2\) edges by the unbalanced estimate or the minimum comparison. Each remaining group supplies **b** such edges. Thus its class costs in total at most
\[
               2b\ell(2|X|+4096 k h^2)
      \le \frac{8(P+1)\ell}b n+8192 b\ell k h^2.
\]
No assembly here identifies S vertices physically or allows two visits to a common boundary vertex in a lifted simple circuit.

Using (4) gives
\[
        m\le\frac{n}{2C}+2b d+
                         (256B\ell+8192 b\ell)k h^2.
\]
Substitute in (3). Since \(k\ge1\), one permissible constant is
\[
           C_L=2B+2C(3+2b+256B\ell+8192 b\ell).
\]
This proves both estimates. The sole search in the calculation after the one-site test depends on L and not on k. The use of amalgamation at z was local. All the charges to an unbounded label set use genuine unmerged endpoints.

For example, at a first obstruction of either kind and at each fixed L, **every** set hitting all the cycles of length at least L has size at least \(n/C_L-d\). The procedure computes the coefficient in this assertion even when the preliminary test finds a smaller full obstruction. The estimate leaves the possibility of large orders with many disjoint long cycles. It does not bound the first order in the unrestricted problem.


[Finite controls](check_projection_size.py) and their [receipt](check_projection_size.txt) check parity and simplicity of both layer-path formulas, common-price projection on small simple graphs with a repeated-pair variant, and the numerical estimates at selected parameter values. They do not evaluate a local test threshold or verify the asymptotic arguments.

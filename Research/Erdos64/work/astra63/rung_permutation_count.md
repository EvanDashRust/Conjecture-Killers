# Counting orders with few usable rungs

31 December 2026 UTC. A finite consequence of [deferred column pairing](rail_row_rank.md). The count has no extra \(\log(n/m)\) factor in the base of the exponential. It uses a second application to the omitted contacts, which need no agreement with the ordering furnished by the first application.

## Statement

Fix the P order of n disjoint rungs and vary the Q order over permutations. Let M be the greatest number of whole rungs on a simple path between the P ends, using just the two rails and the rungs. For every integer \(m\ge1\),
\[
                \#\{\pi:M(\pi)\le m\}\le(2^{20}m)^n .         \tag{1}
\]
This has a direct probabilistic application. If every order has probability at most \(2^{D n}/n!\), then, except with probability at most \(2^{-n}\),
\[
                         M> 2^{-23-D}n
\]
for \(n\ge2\). Indeed apply (1) at the integer part and use \(n!\ge(n/\mathrm e)^n\), with the zero threshold trivial. This includes orders drawn uniformly from any family of size at least \(n!/2^{Dn}\). No expansion hypothesis is required. It does not give a worst-case linear lower bound.

## The ordered part

Assume \(n\ge4m\). Partition P and Q by contact rank into consecutive blocks of size at most \(B=\lfloor n/(2m)\rfloor\), with a possible shorter last block only. There are \(p=\lceil n/B\rceil\le 5m\) blocks on each side, since \(B\ge n/(4m)\). By [the residual order test](rail_row_rank.md#5-a-necessary-condition-on-every-residual-system), every qualifying permutation has a retained submatching of \(g\ge n-Bm\ge n/2\) rungs with the following property: in one common ranking of Q blocks, each P block has a list of distinct ranks, strictly increasing and then strictly decreasing, allowing either part to be absent.

Fix the g P positions and the g Q positions in this submatching. Denote the resulting block counts by \(d_i,c_j\), respectively. We bound the number of possible bijections between these two position sets.

Choose the unordered sets of Q blocks met by each P block in at most
\[
               \prod_i \binom{p}{d_i}
                        \le p^g/\prod_i d_i!
\]
ways. Inconsistent column counts can be ignored. A column now meets at most B rows and each row at most B columns. Make a graph on the p columns with an edge between two appearing together in at least one row. Its maximum degree is at most \(B(B-1)\). A total ranking of the columns orients this graph acyclically. Only this orientation matters for the row orders. Distinct acyclic orientations have different indegree vectors: otherwise the edges where they differ, directed as in the first, would be balanced at every vertex and would contain a directed cycle. There are thus at most \((1+B^2)^p\) relevant orders of comparisons.

With the comparisons fixed, in a row of size d a list of the stipulated shape is determined by which of its names precede its maximum. There are at most \(2^d\) possibilities. Then the incidences of each column can be assigned to its prescribed Q positions in \(c_j!\) ways there. In total there are at most
\[
       \frac{(2pB)^g}{\prod_i d_i!}\,(1+B^2)^p
                    \ \le\ (2^{16}m)^g                         \tag{2}
\]
bijections. Indeed \(\prod_i d_i!\ge g!/p^g\ge (g/(\mathrm e p))^g\) by the multinomial expansion, while \(pB\le2n\le4g\) and \((1+B^2)^p\le 2^{2pB}\le 2^{8g}\). This also deals with empty blocks.

## Recursing on the other positions

Let \(T(n,m)\) denote the left side of (1), with \(T(0,m)=1\). Any subpermutation has M at most the original M: use the actual rail sections between successive retained positions and extend the P end pieces. In particular the \(n-g\) omitted positions have at most \(T(n-g,m)\) possible matchings for the prescribed positions, including when they interleave the retained positions on both rails.

Use induction on n, the range \(n<4m\) following from \(n!\le n^n\) for positive n. For each pair of retained position sets, (2) and induction give at most
\[
        (2^{16}m)^g(2^{20}m)^{n-g}
                    \le (2^{20}m)^n 2^{-2n}
\]
possibilities for the whole permutation. There are at most \(2^{2n}\) pairs of position sets altogether. This proves (1).

In particular a sequence of ensembles with order entropy at least \(\log_2 n!-O(n)\) also has expected M at least a fixed positive multiple of n. Indeed condition on the integer M, which costs at most \(\log_2(n+1)\) bits. By (1) the conditional entropy at M is at most \(n(20+\log_2 M)\) for \(n\ge2\). Since \(M\ge2\) in this range, concavity of the logarithm gives the result. This last assertion is an expectation, with no concentration claim under just the entropy assumption.


[The controls](check_rung_permutation_count.py) and their [receipt](check_rung_permutation_count.txt) check the degree-vector encoding for small column systems, the single-row count and the arithmetic in (2). They do not establish the determinant input or a universal linear traversal.

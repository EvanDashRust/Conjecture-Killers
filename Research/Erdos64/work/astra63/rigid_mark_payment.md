# Charging only rigid skeletons that have enough real adjacencies

31 December 2026 UTC. This extends [the marked series-parallel calculation](sp_mark_transfer.md). The local discharging certificate uses integer weights, with verification over a finite family of states. It treats each rigid skeleton of any order at once. The proof does not bound the number of actual edges between skeleton vertices.

## 1. Charge and scope

Use the assumptions and notation of [marked block payment](marked_block_payment.md#1-statement). In particular B is simple, dyadic-free, of minimum degree two, and the neighbors of an independent set X of h sites have degree two or three. Let t count their incidences to X with multiplicity, and b count the bivalents in B. For each nonbridge block K of \(B-X\), root its reduced two-terminal decomposition at an actual edge u as in [the network construction](sp_mark_transfer.md#2-the-network-summaries). For a rigid skeleton Q let

* \(e_Q\) count all skeleton edges, including the opening toward the parent,
* \(b_Q(u)\) count those **child** edges whose physical two-terminal networks contain an actual edge directly joining their poles.

A one-edge network is counted. A child containing that adjacency and additional parallel passages is counted too. The parent is excluded. Set
\[
  D(K)=\left(\max_{u\in E(K)}
       \sum_{Q}\left\lfloor\frac{34-2e_Q+12b_Q(u)}{5}\right\rfloor
                                                      \right)_+.      \tag{1}
\]
Use zero for the empty sum. Negative terms of this sum are retained until the final positive part. The following holds for any hereditary bound A on the ratio of edges to vertices used in the dyadic-free projections, including the projection in §5. Put
\[
 M=\max\{16,9+A\},\qquad
 C=(12M+51)57A+4MA(1+57A)+60MA(1+13\cdot57A).
\]
Then
\[
                    t\le 2b+Ch+\sum_K\min\{\xi(K),D(K)\}.             \tag{2}
\]
Here \(\xi\) is the original charge. If the order of B is at most the unrestricted minimum, we can take \(A=2,\ M=16\). At one site \(h=1\), omit \(Ch\) and replace \(\xi\) by \(\xi_0\). The latter conclusion does not require any projection.

In particular skeletons with
\[
                             e_Q\ge 15+6b_Q(u)
\]
always have nonpositive charge. A positive value in (1) requires, in some orientation,
\[
                \sum_Q e_Q<17\,\#\{Q\}+6\sum_Q b_Q(u).
\]
We may upper-bound \(b_Q(u)\) by the number of adjacent pairs of actual vertices in K among the pairs of endpoints of Q, independently of u. The sharper orientation-dependent count needs each adjacency at most once across Q. Indeed a direct real edge of a child that is not itself that edge can only occur at an initial parallel node of the child. It cannot be a child of a further rigid opening on that side.

There is another improvement at **one site**. When some rigid Q exists, choose any such \(Q_0\) as root instead of u, taking all \(e_{Q_0}\) edges as child networks in counting \(b_{Q_0}\). Replace 34 by 20 just at \(Q_0\), orient every other node away from it, and take the positive part after summation. One may minimize over these choices as well as use (1). Thus for a single rigid skeleton without any directly adjacent pair, the ordinary charge is zero already when it has eight edges, up to the separate original charge. This describes the new bound on \(\xi_0\) itself.

## 2. Certificate at an ordinary vertex

We use the [network data](sp_mark_transfer.md#2-the-network-summaries) \(P,l,r,L,U,Z,w\), including the empty summary with score minus four. For forbidden comparisons let
\[
       D_0=\{2,6,14\},\qquad H_0=\{1,3,7,15\}.
\]
Roots in the exceptional tests are called exceptional. All other skeleton vertices, including nonroot blocking sites, are called ordinary. In the single ordinary test every skeleton vertex is ordinary. Punctures and the loss charged at them are specified in §5.

The [integer table](rigid_mark_values.h) specifies 81 categories i, each a subset of \([1,14]\) encoded by the binary mask with bit j meaning j. The empty category is available. At every ordinary vertex, assign one category to each incident skeleton edge. A nonempty category consists of genuine prices from this vertex to interior symbols of that edge's network, each missing the opposite pole, and including an allowed entry of the destination symbol. Different entries can require different paths. Every such path also misses internal punctures. The parent edge gets the empty category at every ordinary end.

Write \(i\sim j\) when \((i+j)\cap D_0=\varnothing\), using set addition. Incident categories are pairwise compatible under this relation. Indeed they use different networks and their two witnesses meet only at the ordinary starting pole. This is a valid symbol-pair comparison even when that pole is a nonroot blocking site.

The table specifies \(g(i,h)\) for a category i and an environment h. Here h is the union of two more incident categories, with all three pairwise compatible. A missing value is zero. All 1,182 compatible unordered triples, allowing repetitions, obey
\[
      g(i,j\cup k)+g(j,i\cup k)+g(k,i\cup j)\le0 .                  \tag{3}
\]
Also \(g(\varnothing,h)\ge-24\). For every incidence, average g over all unordered pairs of **other** incidences at the same vertex, using these two categories to specify the environment. Every skeleton degree is at least three. The total average over incidences at a vertex is nonpositive by summing (3) on all its triples. At an exceptional vertex set every incidence contribution to zero.

## 3. An edge with ordinary endpoints

Let a child edge join ordinary x and y. Its network summary is oriented from x to y. For every one of the 7,353 ordinary summaries there are fixed categories \(i\subseteq l,\ j\subseteq r\) such that for **every** pair of environments h and k for i and j, respectively, the following holds. If
\[
            L\sim h,\qquad U\sim k,\qquad
                              (h+P+k)\cap D_0=\varnothing ,
\]
then
\[
          g(i,h)+g(j,k)\ \ge\ 20w+8-48[1\in P].                   \tag{4}
\]
Select those categories once, before using the actual environments in the graph. Since the assertions are uniform in environments, the choices at different edges do not require a simultaneous choice of orientations or neighbors.

Here are the physical checks. In the first comparison a price of L may use y. The neighboring network used for h at x misses its opposite pole and is disjoint from the current network away from x, so there is no extra meeting at y. The second comparison works from y. In the last comparison take one incident network at x and one at y other than the central edge. They are **different** because a rigid skeleton is simple. They may have a common remote endpoint, which both selected arms miss. The central passage through this edge meets neither open arm and misses every internal puncture. Thus each rejected sum would be an actual prohibited symbol pair. When \(1\in P\), there is a genuine adjacency of x and y within the network. Replacing its indicator in (4) by the adjacency indicator therefore preserves the lower bound.

## 4. Exceptional endpoints

Suppose x is exceptional and y is clean. Use a one-exception state, so r gives prices from y avoiding x. In all 183 states there is a fixed category \(j\subseteq r\) such that for every corresponding k with \(r\sim k\) and \((P+k)\cap H_0=\varnothing\),
\[
                        g(j,k)\ge20w+8-48[1\in P].                  \tag{5}
\]
Indeed \(r\sim k\) as before. A price in \(P+k\) is realized from x by the central through passage and a neighboring short arm at y, missing the other punctures. Since y is clean, the \(H_0\) test is valid. This proves the required edge estimate with zero contribution at x.

Now take x exceptional and y a **nonroot** blocking site. Use the branch rule of [the blocking calculation](sp_mark_transfer.md#5-a-root-opposite-a-blocking-site). In taking a single branch summary one can assume the indicated w bounds the adjusted score of the entire network. Indeed among the top parallel branches at most one is positive, and every other branch is nonpositive. Choose the positive one if present, and otherwise a largest one. This includes a single branch if there is no parallel join. Negative scores already carried separately in the induction of §5 stay in the total regardless of the choice of branch.

The test \(r\sim k\) remains valid. Do **not** impose the \(H_0\) condition through y. For a single actual edge use the empty category in (5). A bound at most minus two also permits the empty category, since \(8-40<-24\). For the remaining branches take the finite list of admissible series joins at clean junctions as in that calculation. There are 166 possibilities with score at least minus one, using the indicated ordinary and exceptional tables. The same conclusion (5) without the \(H_0\) hypothesis holds in all but two choices. For those two we have \(2\in P\), and (5) holds with w replaced by \(w-1\). In such an edge call this one unit a separate debit. Joins at punctures and opened rigid nodes themselves have the empty summary with score at most minus four as proved below.

For an edge with two exceptional ends no categories are needed. A genuine direct adjacency suffices for (4) with both contributions zero, since the adjusted score there is nonpositive. Otherwise the score is at most minus one. To see this, in the two-exception check the maximum at a series join with clean junction is minus one. A punctured junction and a rigid opening cost at most minus four, and the negative bound is preserved in parallel without a direct edge. Thus (4) with the actual adjacency in place of the indicator holds also here.

## 5. Accounting at the openings

Use [the three tests](marked_block_payment.md#2-the-profile-of-one-nonbridge-block) with the following change only to the many-root test. Choose the disjoint family of size a and the blocking sites of [the series-parallel proof](sp_mark_transfer.md#1-statement-and-revised-charge), and subtract \(M|R|+15Ma\) instead of \(16|R|+240a\). This modified charge is at most the old \(\xi\). The original physical transfer with this change gives the C of (2): the exceptional-site and corridor counts use \(3+8\cdot6+12M\) per exceptional site, the special arms cost at most \(4MA(h+57Ah)\), and the last projection at most \(60MA(h+13\cdot57Ah)\).

As before, for this test the punctures are the roots and the blocking sites. A path from a root to a symbol avoiding every puncture after that root cannot have price in \(H_0\), by maximality of the family. For the single exceptional test the sole puncture is its root. There are no punctures in the ordinary test. To keep the single root exterior, root the network decomposition at an actual edge incident with the chosen root. Use the same rule with any of the roots for the many-root test.

Induct up the decomposition with the same operations and masks as in [the series-parallel induction](sp_mark_transfer.md#6-closing-the-induction). At an internal puncture in the many-root case subtract only **nine** initially. This suffices: at a series junction, even two child scores of two and a site of score one leave at most minus four. Internal rigid-skeleton sites have degree at least three and so contribute no positive scores. The single exceptional root is never internal.

In a rigid opening let e count all skeleton edges and c the children with direct adjacencies. Deduct the separate unit debits of §4 when needed. Use (4) and (5) on every one of the \(e-1\) actual children, averaging over the environments at the endpoints. The unrepresented parent edge costs at most 48 in (3), since both its endpoint contributions are at least minus 24. Thus for W the sum of the child score bounds after the unit debits,
\[
        20W+8(e-1)-48c\le48,\qquad
        W\le \left\lfloor(14-2e+12c)/5\right\rfloor .
\]
Subtract \(4+\lfloor(14-2e+12c)/5\rfloor\) at this opening. The empty summary of score minus four now applies with any required pole bits. This proves the induction. In this argument a negative subtraction increases the adjusted score and is still valid because the preceding estimate is for the full sum at that opening. All signed subtractions stay in the final accounting even when a summary is replaced by a weaker upper bound.

The unit debits of §4 occur only in the many-root test, and each produces a price-two path between two actual punctures, with its open vertex not a puncture. These paths are private off all punctures. For clarity, different child networks of the same rigid opening have private interiors. A witness in an outer rigid child cannot use an open part of any further rigid child opened during the induction, because every opened rigid node was passed up with empty masks, including its through mask. It may use a pole of that further node. Such a pole is never strictly interior to one of that node's children. The same observation applies at any deeper level. Thus the open vertex of each selected two-edge witness is different and the witnesses only meet at their endpoints. At most A times the number of punctures can occur by the length-two projection, which is simple by the square test. The projection is strictly smaller than B whenever nonempty. We have used at most \(9+A\le M\) per puncture including these debits. If the only root is exceptional there were no such blocking sites, so no part of this extra accounting is needed.

At the final parallel join (5) or (6) of [the earlier note](sp_mark_transfer.md#3-joins-with-ordinary-poles), or its many-root conclusion with the reduced initial debit, now bounds the test by the sum in (1). This proves (2).

For the ordinary improvement, use a whole rigid \(Q_0\) as top and insert the negative symbol \((-2,\varnothing)\) at the designated block root if it is a bivalent. At a higher-degree root use the neutral symbol. All symbol comparisons remain valid. The top estimate has no missing parent, so \(20W+8e-48c\le0\). Recovering the actual score costs at most two for the inserted symbol and the \(\omega\) threshold costs at most another two. This proves the stated replacement of 34 by 20.

## 6. Finite verification

The [checker](check_rigid_marks.c) includes the [network checker](check_sp_mark.c) and the [table](rigid_mark_values.h). One can run

~~~sh
cc -O3 check_rigid_marks.c -o check_rigid_marks
./check_rigid_marks
~~~

The [receipt](check_rigid_marks.txt) reports 81 categories, 496 nonzero values, 1,182 triples, and 1,372 distinct incidence environments including the choice of category at that incidence. The checker first verifies closure of the original two state lists. It constructs every allowable environment and checks (3), searches for categories that satisfy (4) and (5) uniformly over all allowed environments, and separately tests the clean-junction formulas of the blocking and two-exception rules. A linear program helped find the values. No numerical optimizer or floating-point comparison is used by the certificate. The finite checks verify these local tables, leaving disjointness, the passage between openings and the projection accounting as written arguments.

# A fixed finite alternative for truncated cores of arbitrary degree

**Written reduction at main [e7e1c37](https://github.com/EvanDashRust/Conjecture-Killers/commit/e7e1c37b2148ca10e5896acec9bce9e3c7d84e0c), 27 December 2026 UTC.** This combines the induced-host viewpoint of [Vivian 260](https://github.com/EvanDashRust/Conjecture-Killers/blob/e7e1c37b2148ca10e5896acec9bce9e3c7d84e0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-260.md), the repeated-neighbor idea of [Fangtang §5](https://hexagonmath.org/pdf/2612.07229v1), and three earlier arguments here. It relies on the written [stable modulus theorem](stable_expander.md) including its [routing proof](prescribed_anchors.md), [two compatible slots](outside_residues.md#two-slots-and-an-actual-shared-label), and [power spokes](nested_power_spokes.md) including its finite check. The conclusion below is **not Lean certified**. The earlier [incidence core argument](incidence_core.md) uses a different definition of qualification.

[Independent review and alternative proof](trunc_review.md), [two-round skeleton](trunc_skeleton.md) and [direct spoke proof](bounded_spoke.md) now give the same transfer without requiring the external sparse edge bound, the general SPQR reduction or a spoke matching table. The stable routing argument remains a written input.

## Statement

In a finite simple graph G put
\[
 b(S)=\sum_{v\in S}(3-d_{G[S]}(v))_+,\qquad
 f(s)=s/(100\log_2(2s)).
\]
A core W is a nonempty qualifying set \(b(W)\le f(n)\), \(n=|W|\), with \(b(S)>f(|S|)\) for every proper nonempty subset. This includes a minimum-cardinality qualifying set.

There is an absolute \(n_*\) such that **every** such W of order at least \(n_*\) satisfies at least one of the following.

1. \(G[W]\) contains a simple cycle of length a power of two.
2. There is a simple dyadic-free graph on at most **2811** vertices of minimum degree at least two with at most one bivalent. In particular there is a counterexample to unrestricted #64 on at most **5621** vertices.

No assumption about maximum degree, girth, connectivity of G, or tests up to the order of W is needed. The alternatives allow overlapping possibilities. The second comes from a bounded local test. It does not assert that the supplied smaller graph is a subgraph of G or that one has been found.

At an actual unrestricted order minimum of order above 5621 the second outcome is impossible by strict descent. Indeed if there is a bivalent, identify just that site in two disjoint copies of the smaller graph. It has degree four after identification, no parallel edge or loop is introduced, and a crossing cycle would revisit the common vertex. All simple cycles have their original lengths in one copy. With no bivalent take the small graph itself. Thus a sufficiently large qualifying **minimal core**, even rich in internally high-degree sites, cannot occur at that minimum. It remains possible for the core to be small. No inference about the order of a least graph from a ceiling on n is being made. No absolute cutoff for the whole problem or verification through 5621 is claimed.

## Put the lost incidences in the induced host

Assume no dyadic in \(J=G[W]\). We will need the exclusion of one-defect witnesses only through 2811, justified when outcome 2 is false. Work in J throughout. By [Fangtang §3](https://hexagonmath.org/pdf/2612.07229v1) the minimum degree of J is at least two, the bivalents Z have size \(b(W)\), and the vertex expansion is at least \(1/(1000(L+2)^2)\), where \(L=\lceil\log_2(2n)\rceil\). Indeed the removal of any vertex of degree at most one costs at most two in the sum of degrees truncated at three. For \(A\) of order \(s\le n/2\) and exterior neighbors Y, use the sum of truncated degrees on \(A\cup Y\) and \(W-A\), which together dominate the original sum. If \(y=|Y|\le s/2\), minimality gives
\[
 3y> f(s+y)+f(n-s)-f(n)
    \ge \frac{s}{100}\left(\frac1{\log_2(3s)}-\frac1{\log_2(4s)}\right).
\]
The numerator after differencing is \(\log_2(4/3)\). The larger-y case is immediate. This uses only the two proper-set tests, without an assumption on G outside W.

Set \(R=100(L+2)\). Eventually \(n\ge R^{1000}\). Apply the stable theorem to J. Its induced E omits a set Q of size \(q\le R^{325}\), with no bound on those vertices' degrees. Let T be its central simple 3-connected skeleton, with vertices called anchors. The pieces off the anchors are the nonempty link interiors including branches at their internal vertices, and the components attached at single anchors. They are disjoint, each has at most two different exterior neighbors in E, and each has order at most \(20R^2\). These are *vertex* boundaries. No edge-cut bound is presumed.

The main point is to prove that all but \(o(n)\) of the sites outside the anchors belong to pieces of order at most 2808, avoiding Z, with each site touching at most one member of Q. Call these pieces good.

## The repeated-neighbor estimate

A site with two different neighbors in Q determines an unordered pair of them. No two sites give the same pair by square exclusion. Set aside the pieces touching these sites, costing at most \(20R^2\binom q2=o(n)\) sites. Among the remaining pieces let \(s_i\) count sites, \(d_i\) count sites of Z, and \(Q_i\) be the set of all Q neighbors. Then \(|Q_i|\le s_i\).

For any collection I of these pieces put \(s=\sum_{i\in I}s_i\). Take their union, include all their Q neighbors, and include every exterior E neighbor with at least two edges into the union. Call the enlarged set V. Its order is between s and \(s+q+2|I|\). In the induced graph on V the old sites cost at most \(\sum d_i\) plus one per omitted contact edge. An omitted exterior E neighbor contributes only one such edge. An included exterior E neighbor costs at most one deficit unit because it has at least two contacts. Altogether the E-boundary costs at most \(2|I|\). Therefore
\[
 b(V)\le \sum_{i\in I}(d_i+2)+3q .
\]
**If I consists of three pieces with identical \(Q_i\), drop the entire term \(3q\)**. Every included Q site now has at least one neighbor in each of three disjoint sets. This is the reason to keep the actual vertex labels of Q. We charge the truncated deficit even when an exterior neighbor has very high degree.

* For \(2809\le s_i<\lceil\sqrt L\rceil\) call an index light if \(d_i+2\le s_i/(100\log_2(6s_i))\). Three light ones with the same size and same Q set would give \(b(V)\le f(3s_i)\le f(|V|)\), impossible since V is proper for large n. The total light volume is \(2^{o(L)}\), by counting at most \((q+1)^{\lceil\sqrt L\rceil}\) Q sets at each size. For all other indices in this range \(d_i\ge1\), since \(f(3\cdot2809)>6\) by \(2^{8427}>16854^{600}\). Thus \(d_i+2\le3d_i\) and \(s_i<300d_i\log_2(6s_i)\).
* For \(s_i\ge\lceil\sqrt L\rceil\) call an index light if \(d_i+2\le s_i/(100000\log_2 L)\). If there are \(L^{330}\) light indices, take that many. Then \(s\ge L^{330}\), \(|V|=O(L^{332})\) and \(3q=o(s/\log L)\). Eventually \(b(V)\le2s/(100000\log_2 L)< s/(33400\log_2 L)\le f(|V|)\), another proper-set contradiction. The total light volume here is therefore polynomial in L. For the others \(d_i\ge1\) eventually and \(s_i<300000 d_i\log_2 L\).

Summing the nonlight bounds uses only \(\sum d_i\le n/(100\log_2(2n))\). Finally the pieces of size at most 2808 touching Z cost at most \(2808|Z|=o(n)\). This proves the claim with all degrees allowed.

## Enough different anchors

Let \(Y=V(T)\cup Q\). Every good piece P has full stars in J into \(P\cup Y\) and all its sites have degree at least three there. It provides a power-length path between different sites of Y, internal to P, of length between 2 and 2809. If a site has two such neighbors take length two. Otherwise retain the piece and its edges to Y and identify the touched Y sites to one new vertex, ignoring edges within Y. This is simple. If no such site was touched, the piece itself contradicts the finite test. If the new vertex is a leaf remove it and just one site can become bivalent, again impossible. In all other cases the new vertex has degree at least two and the test through 2809 applies. A dyadic must use that vertex. Unfold it to get the claimed path, since coincident actual ends would give a dyadic in J.

Record one such path per piece. At any given price the pairs are distinct, since two copies would form a dyadic. The simple pair graph on Y has no dyadic cycle, since it would lift by disjoint interiors to one physical cycle of the logical length times the common power. Thus it has \(O(|Y|)\) edges by [Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf#page=3). Their sufficiently-large-average-degree interval contains a power. There are a fixed number of prices. The total good volume is \(O(|Y|)\), proving \(|V(T)|=\Omega(n)\).

## One exterior return at the required residue

Use the stable theorem's modulus H and potentials \(\phi\). By [the cycle interval](outside_residues.md#fixed-returns-and-the-cycle-spectrum), H has an odd factor greater than one, since otherwise a power in \([2R^{40},n/R^{14}]\) is a physical cycle length. On every skeleton link all simple passage prices are congruent to the sum of the endpoint potentials and are multiples of \(g=H/\gcd(H,2)\). In particular no link has a unit passage. Every link interior is nonempty. The number of nongood links is \(o(n)\), by disjointness of their nonempty interiors.

There is a matching of good links of size \(\Omega(n/R^2)\). To check this take a maximal such matching. If its endpoints and the endpoints of nongood links together reach half the anchors, the claim already follows. Otherwise choose half the anchors, rounded down, avoiding all these endpoints. Every incident link at a chosen anchor is good. If its other endpoint were unmatched, this link would extend the matching, regardless of any nongood links at that other endpoint. Hence the chosen set is independent and every neighbor in T is a matching endpoint. Apply the skeleton expansion \(\Omega(R^{-2})\) from the stable theorem. In particular there is a good link with a passage of length at most 2809, so \(H\mid 2s\) for some \(1\le s\le2809\) and \(H\le5618\).

Orient each matched link arbitrarily and keep its two poles, its actual expansion and all the components hanging at interior sites, plus the edges from those interior sites and components to Q. Record the ordered poles, the two potentials and the **names** of all Q contacts, with the full finite incidence data. There are at most a fixed polynomial in L many types, since there are at most 2808 sites between poles including the attached components and each has at most one Q neighbor. Obtain more than \(R^{10}\) disjoint matched occurrences of one type for large n.

Folding their Q ends to a single auxiliary vertex z in one occurrence gives a simple dyadic-free piece. A dyadic through z either opens with coincident actual ends or can be doubled via another matched occurrence with the same real labels. All internal sites and both poles are kept private between copies. The resulting cycle would be simple in J. This verifies the fold hypothesis in [the power-spoke argument](nested_power_spokes.md). We detail its finite budget below.

That argument supplies a simple x,y passage P and an internal position with a spoke to one real vertex of Q of price \(a=2^j\) satisfying \(2a\ge2^{v_2(H)}\). The spoke is off P after its start. Use the **same** choice on each occurrence. By [the two-slot selection and closure](outside_residues.md#two-slots-and-an-actual-shared-label) one can choose two occurrences such that their links can be removed while retaining 2-connectivity of T. The prefix of P on one, the two spokes through their common Q vertex, and the suffix on the other give an actual path of length \(|P|+2a\) between the opposite pole roles. Here \(|P|\) counts edges. Exclude both link interiors, well within the \(R^{10}\) budget. Surviving anchors after one further site loss stay connected through the remaining links, ensuring the required reachability. The prescribed path theorem now gives a physical cycle of every length p with
\[
         p\equiv 2a\pmod H,\qquad
         R^{40}\le p-|P|-2a\le n/R^{14}.
\]
Indeed the two potential sums cancel because twice each potential is zero. Since \(2a\) is already a power divisible by the full two-part of H, its residue recurs at exponents spaced by the order of two modulo the odd part. This period is bounded by 5618. The range contains that many consecutive powers eventually, yielding the contradiction.

## Checking exactly which small comparisons enter

The [earlier local lemma](nested_power_spokes.md#local-statement) allowed a loose budget of \(100s_0+100\). Here the same proof uses at most \(2808+2+1=2811\) sites. The reduction is about its **proof**, so the larger hypothesis in its original statement is not invoked without checking where it was used.

* The graph through the two poles, including the attached components and the folded vertex z, has at most 2811 sites. Each opened part in the series, parallel and rigid decomposition uses the existing two poles of that part, with any virtual link expanded using its original sites. A cap for doing a decomposition adds no vertex used in a comparison. The [fixed-pair step](fixed_two_spare_step.md) requires no order test. The [rigid bands](clean_strands.md#decomposition-and-clean-pieces) and [interior-weight lemma](interior_weights.md) use no small counterexample exclusions.
* An attachment without a label is tested with its joint, possibly deleting a leaf. For a nonpath part include its internal attachments and z. The proof that neither pole can have degree at least three uses this graph, possibly pruning the other pole. If that pole is a leaf the other pole cannot simultaneously be its neighbor in a nontrivial connected through graph with that leaf as terminal. Thus at most one bivalent is left in the tested case. Each graph tested is a subgraph of the bounded folded piece.
* At an internal bivalent one identifies the joint with z in the attached part. On an unused parallel arm one first removes the far endpoint and then identifies the near endpoint with z. Both identifications decrease order. Coincident neighbors give a two-edge spoke directly. No extra copy is used in a one-defect comparison. The second occurrence is used only in the physical host, to exclude a dyadic created by folding the labels or to make the final exact return.
* In the overlap count of that proof there is even a finite stopping point here. For \(k=v_2(H)\ge2\) set \(M=2^{k-2}\). Then \(6M\le g\le2809\), so \(M\le256\) since M is a power of two. Only the nine finite rows in [the matching calculation](nested_spoke_check.py) are needed. The small k cases use a single spoke.

The finite closing alternative thus removes the need for a positive density of deep cubic sites at a sufficiently large order minimum, **conditional on the cited written mathematics**. Its comparison license follows from that minimum if it has order above 5621. Without such a comparison the alternative includes a small possible counterexample. [Vivian 259](https://github.com/EvanDashRust/Conjecture-Killers/blob/e7e1c37b2148ca10e5896acec9bce9e3c7d84e0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-259.md) and [260](https://github.com/EvanDashRust/Conjecture-Killers/blob/e7e1c37b2148ca10e5896acec9bce9e3c7d84e0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-260.md) give distinct formal results. Their replay does not cover this extension.

## Reproduction

The [local checker](check_truncated_transfer.py) and [receipt](check_truncated_transfer.txt) test the deficit union, the finite sizes and the modular endpoint condition. Also replay [the stable controls](check_stable_expander.py) and [the spoke matchings](nested_spoke_check.py). No numerical value of \(n_*\) is inferred from these tests.

~~~sh
python -B check_truncated_transfer.py
python -B check_stable_expander.py
python -B nested_spoke_check.py
~~~

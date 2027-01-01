# Expansion, arbitrary degrees and the actual labels of a blocked trial

1 January 2027 UTC. The [fresh-label construction](fresh_labels.md) improves [wide escape](wide_escape.md) and permits a smaller [physical separator charge](seventh_separator.md). The low-site fraction can be much smaller than the expansion parameter in a single small region. The assertions below concern growing order. No degree cap is used.

## 1. A structural conclusion with marks

Take a simple dyadic-free graph X of order \(n\le2N-1\), with N the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction), allowing infinity. Suppose vertex expansion at least \(1/t,\ t\ge1\), and
\[
                           t^3 L^4=o(n),\qquad L=\ln(2n).          \tag{1}
\]
Mark d sites including all with degree below three. We first allow arbitrary d and do not assume 2-connectivity.

There exist a graph K as in [fresh labels §1](fresh_labels.md#1-stable-graph-and-hypotheses), a central T and an integer \(H=O(t)\) with an odd factor above one. Write the omitted vertices as \(Q\sqcup U\), explicit and implicit, with
\[
             |U|=O(t^3 L^3),\qquad
             |Q|+|N_X(U)\cap V(K)|=O(t^2 L^3).                    \tag{2}
\]
For this decomposition alone it suffices that \(t^3 L^3=o(n)\). There is a set of \(O(t^2 L^4)\) exceptional anchors of T. Besides them one need only charge links as follows, for an absolute \(h_0\) and absolute \(\eta>0\).

* At \(H\le h_0\) charge any link with a mark in its open part, at most d links. There are no surviving uncharged links off the exceptional anchors.
* At \(H>h_0\) charge any link with at least \(\eta H\) marks in its open part, at most \(d/(\eta H)\) links. Every simple path of the remaining T links, off the exceptional anchors, has \(O(t)\) edges.

In the second case there is a matching of \(\Omega(n/t)\) charged links before deleting them, off the exceptional anchors. For a 2-connected X with \(d=o(n)\), on every such sequence
\[
                        H\longrightarrow\infty,\qquad
                        dt/n\longrightarrow\infty .              \tag{3}
\]
Here H is the modulus of the chosen trial, and the assertion about a matching remains true even without 2-connectivity. The test \(t=n^{1/3}/\ln^2(2n)\) satisfies (1).

## 2. The individual folds

Use [fresh labels](fresh_labels.md) with \(X=G\) at unit prices. For the moment work in any last graph K of a trial. Write \(q=|Q|\) and \(Z=N_X(U)\cap V(K)\), where U is the cumulative pruning loss and Q the explicitly deleted set. Formula (2) follows by the cumulative exterior proof. Delete from T both poles of every link with a site of Z in its open part. Charge at most \(2|Z|\) exceptional anchors. Henceforth no open part under test has an incidence to U. An open part includes all branches at internal sites of the through graph, and excludes all groups at either anchor. The logical and physical notions coincide. Its order with the poles is at most \(B=C_0 t\) with an absolute large \(C_0\).

On each tested link restore its interior incidences to Q and identify the labels as in [the individual fold](receiver_return.md#3-folding-and-recording-true-offers). Do this even on damaged links. A duplicate or dyadic opens to a power path of price at most \(B+2\) between different actual Q sites. In any matching of links these paths are disjoint off Q. At one power the simple dyadic-free projection has at most \(2q\) edges by the strict order comparison on Q. The size is strict since \(q=o(n)\) and \(n\le 2N-1\). Thus the maximum matching size of failed folds is \(O(qL)\). Delete the endpoints of a maximal such matching as exceptional anchors. Each remaining fold is simple and dyadic-free. The individual order checks through \(B+3\) are strictly below N. We have not folded the full graph, nor marked every interior vertex of a power path.

At a bare through bivalent seek a direct edge to the merger, or one complete private hanging component of full sites with an edge to the merger. A full hanging component without such an edge contradicts N at its sole contact, pruning a possible leaf. If neither decoration is present, the site itself or some site of its own hanging groups must be marked. These exceptions are charged privately, at most \(d_e\) per link where \(d_e\) counts the marks in that link's open part. The hypotheses of [damaged congruence service](../astra63/damaged_gcd_service.md#setting) now hold at large H. For a completely clean link we can also use [bounded spokes](../astra63/bounded_spoke.md) at any H.

## 3. Large modulus

Choose \(h_0\) sufficiently large and then \(\eta>0\) sufficiently small, with \(\eta h_0\ge1\), increasing \(h_0\) again if needed. For \(H>h_0\) take K at the stopping trial and Y the fewer than H labels of [fresh labels §1](fresh_labels.md#1-stable-graph-and-hypotheses). On every surviving link with \(d_e<\eta H\) choose the through passage and the power offers of assertion 1 of damaged congruence service. A passage of length p has \(p\ge H/2\) and the number of served internal sites is at least
\[
                     p-1-110p/H-C_1(d_e+1)\ \ge\ 0.9p
\]
by those choices of constants. Every offered power is at most \(B+2\), hence within the cutoff of fresh labels. Restore its actual label in Q. Its arm is private off that label and its station, except for disjoint possible conflict pairs within each link. Direct the passage arbitrarily and write \(z=\phi(x)+i\bmod H\) at position i from x.

There are at most \(O(qL)\) links on which at least \(p/10\) of these stations have offers to labels **outside Y**. Indeed one signature \((v,a,z)\) occurs at most \(\lceil p/H\rceil\le 3p/H\) times within a single link by the position residue. So such a link supplies at least \(H/30\) different signatures. Across links these signatures are disjoint by the stopping property. There are at most \(O(qHL)\) possible signatures, since a is a power through \(B+2\). Add both poles of all these links to the exceptional anchors. The total exceptional cost so far is \(O(t^2 L^4)\), which is \(o(n/t)\) when (1) holds. The small-oh comparison is first needed for the matching.

All remaining uncharged links have at least \(0.8p\) internal sites with offers to Y. On a simple T path of r such links take all the selected passages. They fit into one bare simple path of length \(m\ge Hr/2\) with at least \(0.8m\) served stations to Y. Apply [the price-by-price collision count](receiver_return.md#6-a-collision-count-without-a-logarithmic-loss) with cutoff \(B+2\), allowing the matching of conflicts. It uses only actual compatible paths on this one rail. At each power the projection is on at most H labels, so has at most \(2H\) edges after disjoint selection by the same order comparison. The entry count gives
\[
                         1.2m\le m+O((B+2)H).
\]
Hence \(r=O(t)\). This is uniform over all simple paths in the remaining T. In particular no cost proportional to \(tq\) enters the exceptional anchor set.

Remove the endpoints of a maximal matching of charged links in the nonexceptional T. The [depth-first forest](stable_escape.md#6-a-matching-charged-to-the-original-graph) there has height \(O(t)\), even after reinstating all open parts and anchor groups by hanging their chains below the deeper surviving endpoint. The other endpoints of charged links in this argument have been separated if needed by the matching cover. Thus K has a balanced separator of order at most twice the matching size plus \(O(t^2 L^4+t)\). Since K has order \(n-o(n)\) and expansion \(\Omega(1/t)\), the matching has size \(\Omega(n/t)\). This proof charges expansion in K itself, avoiding the full cost of U.

## 4. Bounded modulus

At \(H\le h\) for **any fixed h**, use the initial output J of [the return theorem](third_power.md#1-statement) for K, before any label steps. The E modulus is the same as in every trial. Apply (2) and §2 to this K. On each still unexceptional clean link [bounded spokes](../astra63/bounded_spoke.md) gives one power a at a through position, to some actual site v in Q, with \(2^{v_2(H)}\mid2a\). Take the starting potential plus the position modulo H as above. Two links with the same \(v,z,a\bmod H\) give a contradiction. Indeed take the usable opposite approaches of [two links §2](two_links.md#2-application-to-real-central-links), suppress both open parts and forbid v. The residue \(2a\) recurs at dyadic prices with exponent period at most h. Within the return interval one can take a dyadic of that residue with distance from the endpoints greater than \(4B+10\), since \(n/(t^3 L^2)\to\infty\). Subtract the approaches and offers. The return has just the required residue, yielding a simple dyadic.

There are therefore at most \(qh^2\) such links, even counting links with a common pole. Add their endpoints to the exceptional anchors. For \(h=h_0\) this proves the other part of §1.

## 5. No bounded modulus with sublinear deficit

Now suppose X is 2-connected and \(d=o(n)\). If H stays bounded on a subsequence apply §4 along it. The number of anchors is \(o(n)\). For this step remove \(Q\cup U\), all exceptional anchors and both ends of each link with any mark, altogether \(o(n)\) vertices. The remaining components have at most one anchor each. At fixed b at most \(n/b\) components have order above b. Of the others at most d contain a mark. The rest each supply an actual power path between different removed sites by merging all their exterior neighbors, as in [the anchor count](stable_escape.md#4-the-stable-modulus-cannot-stay-bounded). In detail every such component has at least two outside neighbors by 2-connectivity and small size. A duplicate at the merger gives price two. Otherwise the merged graph has at most one bivalent, so a dyadic must open. At each power through \(b+1\) there are only \(o(n)\) such components by the simple projection on the removed set. Let b grow after taking the upper limit.

Use the groups of [wide escape §3](wide_escape.md#3-using-the-same-exit-in-either-direction), one per support at a single anchor or at a pair of anchors, each of size \(O(t)\). Set aside the groups meeting Z, of total size \(O(t^3L^3)=o(n)\). Among the others call a group rich if some component contains a full true two-contact piece with every transit residue modulo H. Every rich group gives a label in **Q**, since it does not see U. Two different such groups giving the same label would produce a dyadic by the shared-label argument there, using the suppressed groups and the extra v of the return theorem. Explicitly, a site of the full piece on an anchor-to-anchor passage would already contradict the fixed residue in K. Otherwise reach it inside a one-joint part from that joint on the way to one actual exterior site, using 2-connectivity of X. Either approach to the joint is available in a two-anchor group. The whole two-contact piece can be substituted in that path. Use distinct starts with a usable orientation between the groups, and choose the residue of one passage to close a dyadic in the middle of (2) of the return theorem. All approach lengths are \(O(t)\). Thus at most q more groups are rich, of total size \(O(t^3 L^3)=o(n)\).

All remaining components fit in at most four batches, at most \(n/3\) sites per batch. For each include all anchors and \(Q\cup U\), now \(o(n)\), marking these and the old marks. The induced graph has order strictly below N. Every other remaining star is intact. Any unmarked true two-contact piece lies within one nonrich component, so has fewer than \(h-1\) independent unit steps on a through traversal. The [local marked bound](leaf_choices.md#2-marks-and-arbitrary-damage) gives \(o(n)\) sites in each batch. This contradicts the surviving \(n-o(n)\) sites. Hence H diverges. The matching count in §3 now proves (3).

No assertion here excludes an actual finite first failure. The proof of the bounded-modulus limit uses the earlier marked comparison. The constant-threshold decomposition in §§1–4 needs only the stated local fold and service results and the new path construction.

## 6. When just one original block has linear size

The divergence assertion (3) still holds if X has a 2-connected block B of order \(\Omega(n)\) instead of being 2-connected, under (1) and \(d=o(n)\). We can use the trial on **all of X**.

To check this, in the bounded-modulus contradiction of §5 all anchors and through passages of K are in B. Indeed outside the large block of the original expander only one-contact parts of order \(O(t)\) occur. The central block of K has \(\Omega(n/t)\) sites. The anchor count still works. In a small component of the count, no mark means that all sites are full. If it has at most one exterior neighbor, retain the possible joint and prune a leaf there, giving a strictly smaller one-defect comparison. Otherwise the same power projection applies.

For the rest of §5 work on \(B\cap K\), with B the original block, using the same anchors and Q,U restricted to B. This graph is connected since paths between B sites cannot leave B. Each group at the anchors is just intersected with B. In particular the intersection of each old component with B stays connected if nonempty, and its neighboring anchors are retained. For any such anchor a path from that anchor to a B site in the component stays inside B. The original block B now gives exactly the two-connectivity used for reaching a specified site at an actual exit. The return is still made by the theorem on all of X, suppressing the full K groups and the same single v. This bounds the discarded and rich groups by the same \(O(t^3L^3)\) sites.

Mark in B also every joint of an old hanging group of X. There are at most d such joints since each such group is of order \(O(t)\) and must contain a mark by the one-defect comparison at its joint. All other unmarked stars in B are intact. Use the batch argument inside B with these extra marks, and define richness for full two-contact pieces of B. This would give \(|B|=o(n)\), impossible. We conclude \(H\to\infty\). The matching argument uses X and K unchanged.

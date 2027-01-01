# Inverse fragmentation at the actual boundary count

1 January 2027 UTC. A lower certificate for a qualifying induced block, complementary to [reverse width](expander_reverse_width.md). The new hypothesis is persistence of **block order** after a small deletion. At square order we can keep \(O(\sqrt m)\) originally deficient sites with an arbitrary fixed coefficient. We prove an order-free certificate using a positive density of intersections between two internally disjoint lists of connected sets. There is no linkage-order, degree, path-length or cycle-packing assumption on those sets.

## 1. The event that forces a qualifying induced block

Let X be simple dyadic-free, of order \(m\le2N\), with d vertices below degree three measured **in X**. Use the numerical one-defect test strictly below N. Choose \(0<\beta<1\) and an integer \(1\le h\le m\). Suppose every deletion of fewer than h actual sites leaves some nonbridge block of order at least \(\beta m\). Then X has a connected induced graph W with
\[
 \begin{split}
  &\beta m\le|W|\le m,\qquad
    W\text{ has a nonbridge block of order at least }\beta m,\\
  &\alpha(W)\ge c_\beta h/m,\qquad
                     d(W)\le d+h/8                              \tag{1}
 \end{split}
\]
using outside vertex expansion. For example take
\[
          J=2+\lceil\log_{4/3}(1/\beta)\rceil,\qquad
                          c_\beta=1/(64J).
\]
The graph extraction itself imposes no comparison or dyadic condition. If \(h\to\infty\) at fixed \(\beta\), the indicated large block K of W is an **induced 2-connected graph** with
\[
                 \alpha(K)\ge c_\beta h/(2m),\qquad
                              d(K)\le d+h/8.                    \tag{2}
\]
This second assertion uses the actual numerical order guard.

Here is the finite extraction. Start with X. At every current induced graph with an actual nonbridge block of size at least \(\beta m\), stop successfully if its expansion is at least \(c_\beta h/m\). Otherwise split at a nonempty side of size \(x\le |W_{\rm current}|/2\) with exterior size \(y<c_\beta h x/m\). Retain **both** children, the side together with its exterior and the graph obtained by removing the side alone. The smaller-side child has order at most three quarters of the parent. Both children are proper induced subgraphs. Only the y sites may lose previously present neighbors, so charge y new possible low sites on either child. A region with no such large block terminates as a failed leaf. This process is finite.

Let Y count the sum of separator sizes over all splits made, including repetitions. Pass every vertex token to a child where it remains, making a new token for every duplicated occurrence. At most \(m+Y\) tokens ever occur. Pay each x by the x tokens of the side, which necessarily pass to the smaller-side child. Any token is charged at most J times since its order at successive charges decreases by factor at least \(4/3\) and no splitting parent has order less than \(\beta m\). Therefore
\[
                 Y\le(c_\beta h/m)J(m+Y),\qquad Y<h/8 .
\]
The same estimate holds for every partial recursion. If there were no success, delete the **union** of the separator sites. Every remaining component lies inside one failed leaf because at each of its preceding splits there is no remaining crossing edge. Each of its nonbridge blocks is contained in a block of that leaf. This contradicts persistence under fewer than h deletions. A successful W therefore satisfies (1).

For (2), all vertices off K split into groups at their sole attachments in K. At any one attachment the combined group has size \(O_\beta(m/h)\) by expansion, since its complement off the attachment already contains \(\beta m-1\) vertices of K. More explicitly if the group exceeds half, take all vertices outside it except its attachment. This has boundary at most one, is below half and is too large when h grows. Otherwise apply expansion to the group. Each nonempty group contains a W-low site. If not, restore the joint, pruning a possible leaf there, to obtain a one-defect witness of order \(O_\beta(m/h)+1<N\) for large h by \(m\le2N\). Different attachments charge distinct old losses, proving the count. For a side A of K of size at most half its order, attach all its groups. The new outside neighbors are just \(Y_A=\partial_K A\). If the enlarged side has at most half of W use (1) directly. Otherwise the remaining side outside both it and \(Y_A\) has at least \(|A|-|Y_A|\) sites, is below half and has boundary contained in \(Y_A\). This proves the asserted expansion whether or not \(|Y_A|>|A|/2\). Any omitted edge internal to K would enlarge its block, so K is induced also in X.

Under the hypotheses of [large-block escape](expander_subquadratic_escape.md#1-escape-and-the-new-scale), let \(a=a_*>1/2\). In the range
\[
                h=o(m),\qquad h\gtrsim m^{1-a},\qquad d=O(h)     \tag{3}
\]
persistence is impossible at growing m. Indeed (2) gives \(v=|K|=\Theta_\beta(m)\), \(\alpha(K)\gtrsim_\beta v^{-a}\), \(d(K)=o(v)\) and \(d(K)=O_\beta(v\alpha(K))\), directly contrary to escape. Equivalently **deleting \(o(h)\) vertices can reduce every remaining nonbridge block to \(o(m)\) sites**. To see this first fix \(\beta\) and any fixed positive fraction of h as the deletion budget, and then diagonalize. This is uniform under the indicated constants. It is a block statement. A very long chain of small blocks can remain connected.

## 2. A dense contact certificate for persistence

Take two lists of connected actual vertex sets in X, pairwise disjoint within each list, with r and s members respectively, \(r\le s\). Suppose at least \(\epsilon rs\) ordered pairs, one from each list, have a common actual site. Several meetings of the same pair count only once. Suppose \(r\to\infty\). Then even after removing an arbitrary set of at most \(\epsilon r/8\) sites the graph retains a 2-connected block of order at least \(c_\epsilon r s\). The input graph can be arbitrary.

Discard every set in either list hit by the deletion. It costs at most one set per list per deleted site, so at least \(\epsilon rs/2\) pairs remain. Form the simple bipartite incidence graph on the retained sets. Discard vertices of left degree below \(\epsilon s/8\) and right degree below \(\epsilon r/8\) as long as possible. This costs at most \(\epsilon rs/4\) pairs. In the remaining graph, if disconnected or separated by at most two vertices, delete that separator and all but one connected component off it. Repeat until 3-connected. At every step the degrees still retained decrease by at most two. As long as the degrees on the two sides before the separator exceed \(\epsilon s/16,\epsilon r/16\), each nonempty side component after deletion has at least \(\epsilon r/32,\epsilon s/32\) vertices of the two types respectively. Indeed every retained vertex still sees many of the other type within its own component. Thus the number of these steps is at most \(32/\epsilon\), and the required degree bounds persist for large r. We obtain a 3-connected bipartite graph with \(\Omega_\epsilon(rs)\) actual incidents. This graph is only a record of intersections.

For every remaining incident pair choose a witnessing physical site. They are all different by the two disjointness assumptions. In the union of the retained sets mark these sites with unit weight, say M marks. On deleting any single site x, at most one row and one column are touched. All unaffected sets still form a connected union by 3-connectivity of the incidence graph. Every mark except possibly **one** is on an unaffected set: it would otherwise be the meeting of the unique affected row and affected column. This holds even at a high-degree x.

Use the ordinary incidence tree with one node for each actual site and one center per block in that union. A centroid of the unit marks must be a block center since no site deletion can balance \(M-1\) marks at large M. For each site x of this block, its branch of the tree after deleting the block center contains at most one mark. Indeed the branch has at most half the total by the centroid choice. All but at most one mark in the entire graph stay connected after deleting x, so that large connected part must lie towards the center. If x itself carries a mark, the only possible exceptional pair is that very one. Thus the block has at least M real sites, and is nonbridge. It is contained in a block of the host after the original deletion, proving persistence.

This proof uses intersections. Adjacency of one set to another does not by itself give a distinct physical site per incident pair. In the adjacency-only version the width conclusion of [the earlier test](expander_reverse_width.md#3-contact-criteria-for-the-lower-witness) can still be used with its stated lower defect tolerance.

## 3. An inverse test at square order

Take \(m=O(rs)\), \(d=O(r)\), \(r\le s\) as above in the actual induced graph X. If \(r\gtrsim m^{1-a_*}\), then
\[
                 \#\{\text{intersecting pairs}\}=o(rs).          \tag{4}
\]
Otherwise §2 gives \(\beta>0\), \(h=\lfloor\epsilon r/8\rfloor\) in (1). The order lower bound \(m\ge\epsilon rs\) from disjointness gives \(h=o(m)\). Thus (3) applies and its explicit induced witness is forbidden. An initial union may be enlarged to the induced graph on its sites, since this does not increase the low count or destroy the physical intersections.

In particular when \(m=O(r^2),\ s=\Theta(r),\ d=O(r)\) the criterion applies even with arbitrary fixed coefficient on the number of low sites. One may allow a fixed power of rectangularity, for instance \(s=O(r^{a_*/(1-a_*)})\) at the stated parameter. This does not require the two families to consist of paths. Neither list can be replaced by an arbitrary collection of walks sharing sites within that list.

The same argument tests a large receiver in an arbitrary order minimum. A surviving square-size patch with these degree and contact counts gives exactly one qualifying induced block by (1)–(2). Failure of the test means there is no such dense interaction, which can also occur by fragmentation into many physically thin branches. This does not yet exclude the latter possibility.

## 4. A bound on *every* short enclosing cut of a dense contact system

Let a dyadic-free host of order at most \(2N\) have \(O(r)\) original low sites. Suppose a set U contains one of the contact systems of §2 with \(r\le s,\ r\gtrsim (rs)^{1-a_*}\), and with fixed positive density. Let \(B_j(U)\) be the j-neighborhood in the actual graph. For every fixed \(C>0\), **uniformly over all** \(S\supseteq U\) of order at most \(Crs\),
\[
                      |\partial S|/r\ \longrightarrow\ \infty .
\]
The same applies to inside boundary sites. Otherwise the graph induced by S and its outside neighbors, or by S in the inside version, has order \(O(rs)\) and \(O(r)\) low sites, contradicting (4). The directional growth result follows without connectivity of the sides. In particular at every fixed \(\lambda>0\)
\[
                       |B_{\lceil\lambda s\rceil}(U)|/(rs)
                                             \longrightarrow\infty.
\]
If that order ratio stayed bounded, every one of the \(\lceil\lambda s\rceil\) preceding disjoint spheres would have size exceeding arbitrarily large fixed multiples of r, impossible.

More generally if \(|B_j(U)|\le Crs\), every separator from U to its j-th layer within this ball, endpoints permitted, has size larger than any fixed multiple of r eventually. Restore that separator and all inside components to retain U, with the omitted stars confined to the separator. Thus Menger supplies more than any fixed multiple of r disjoint outward paths at such a radius. A width certificate with a small central block and giant single-attachment pieces is a different case. For the latter weaker starting hypothesis see [the width-neighborhood alternative](expander_width_ball.md).

## Controls

Run `python -B radial_uniform_inverse_check.py` with NetworkX. [The checks](radial_uniform_inverse_check.py) test the whole split budget and genuine intersection configurations after deletions, including examples in which the initially chosen marked sites **all miss** the eventual large block and the distinct restoring articulations achieve equality. [Receipt](radial_uniform_inverse_check.txt). They do not test the analytic exclusion of the extracted graph.

## 5. Breaking the contact directions in a near-extremal receiver

The previous conclusion concerns persistent **mass**. Here is a version for activation tests whose mass is unknown after deletion. Use \(p=1/(1-\delta), q=1+p,\ b=p/q,\ F(L)=L^q/\ln^p(2L)\) from [the physical support bound](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). Let L grow. On X take M binary cycle functionals such that on **any** subgraph, whenever k of them are active, a joint representative witnessing those k tests spends at least \(kL\) cyclic edges there. An absolute factor in this last bound is harmless. This holds for example at a [separated contact cut](radial_uniform_cut.md#1-disjoint-sides) taking different component classes at threshold \(4L\), since every witness spends its own L edges in the indicated disjoint foot neighborhoods. It applies to the separated labels of [a price gap](shared_gap_charges.md#1-separation-with-no-cap-on-the-distance) with the corresponding adjustment of L. No linear independence is required.

Suppose \(m=O(M F(L))\), \(d=O(h)\), \(h\gtrsim m^{1-a_*}\) and \(h=o(ML)\). Then some \(o(h)\) deleted sites leave **every** remaining block with only \(o(M)\) of the original tests active. In particular if \(M\gtrsim m^{1-a_*}\) and \(d=O(M)\), one may take \(h=M\). When the activated directions already concentrate in one block under all smaller deletions, the descent extracts an induced region outlawed by escape.

Indeed \(h=o(m)\) in the nontrivial case of a fixed fraction of the M tests active in X, since the whole graph has \(O(m)\) edges. Otherwise no deletion is needed. Run the extraction of §1 until the remaining induced leaf graphs have no nonbridge block larger than \(\beta m\) for fixed small \(\beta\). Use any fixed small fraction of h as the deletion budget. If the extraction succeeds, (2) contradicts escape. Thus we obtain the failed leaves with **all** their boundary sites kept, each leaf having at most \(d+h\) low sites. Any individual nonbridge block K in such a leaf has at most \(d+h+4\) internal low sites. At a joint where a low degree is new, the attached group contains an original leaf-graph low site or uses at least \(N-1\) private sites by restoring the sole contact and pruning a possible leaf there. The latter happens at most four times, and different charged joints use different sites.

If K carries \(k\ge\epsilon M\) tests, the joint rank is at most k and the representative there gives
\[
          kL\ll d+h+4 + |K|^{1/q}\{k\ln(2+|K|/k)\}^b .
\]
Indeed for a rank larger than its vertex order one can use the absolute linear edge bound directly. Inverting gives \(|K|\gg_\epsilon M F(L)\), impossible at sufficiently small fixed \(\beta\). After now deleting the union of separators, every remaining block is contained in one such K or is trivial. Any surviving witness would have been a witness there already. Taking both \(\epsilon\) and the deletion fraction successively smaller proves the conclusion.

This inversion does not charge the low sites **after** deleting a high-degree cut vertex to its single name. It is essential to make the rank test first in a block of the leaf with its boundary still present. The result permits different tests to survive in different blocks. It does not yet imply a smaller graph retaining all the activation constraints.

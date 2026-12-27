# Effective control of the bounded-branching subcubic case at N

This written algorithm combines the [stable budget](explicit_core_cutoff.md#making-sufficiently-large-in-the-stable-inputs-explicit), the proof of [closed region extraction](closed_region_cutoff.md), the [unbounded strings theorem](unbounded_strings.md) and [cut branching](cut_branching.md). It does not require a numerical evaluation of either of the latter two constants. No search has been run to its output.

There is a computable bound on the one-defect minimum N **if** an order/edge-minimized witness with the stated last tie-break is subcubic and, on deleting its unique bivalent, every nonbridge block has rooted series-class decomposition of Strahler rank at most a specified integer r. Large atoms, long serial strings and long unary spines are allowed. In the branch with no bivalent, the simpler bound in effective_embedded_loss.md already applies directly. The final section also treats arbitrary degrees with a charge for the total incidences at high sites. Neither that charge nor the required rank is absolutely bounded by the argument.

The key intermediate result is a computable linear bound for 3-connected cubic skeletons decorated with arbitrarily long strings of bounded constituents. Counting the **skeleton sites** in the stable argument prevents a small extracted set from sitting inside an arbitrarily long string.

## 1. A weighted variant of nearly closed extraction

Fix integers \(s\ge128\) and \(J\ge1\). Let G be a nonempty finite simple dyadic-free graph of maximum degree three. Let V be a nonempty distinguished vertex set and let \(B\) be a set of damaged sites, with
\[
             |B|\le s^{-3}|V|.
\]
All sites off B have degree three. Each connected component of \(G-V\) has at most J sites. Assume there is no one-defect graph through order \(10Js^2+1\), or just the corresponding local test for subgraph embeddings into \(G-B\) with one site deleted.

Let \(m(W)=|V\cap W|\) and
\[
 c(W)=\#\{x\in W:x\in B\text{ or }N_G(x)\not\subseteq W\}.
\]
Then there is a connected induced W with \(m=m(W)>0\),
\[
        |W|\le K=2^{\max(2^{70},s^4,J)},\qquad
        c(W)\le s^{-3}m+\frac{m}{s\log_2(2m)}\le 2m/s.          \tag{1}
\]

**Proof.** Write \(\theta=s^{-3},\ f(x)=x/(s\log_2(2x)),\ g(x)=\theta x+f(x)\) for positive integral x. Start with all sites, minimize by inclusion subject to \(m(W)>0\) and \(c(W)\le g(m(W))\). A component with no distinguished site can simply be discarded. For multiple other components the charges add, while the sum of their g values is at least \(g(m)\). Hence W is connected.

Suppose \(n=|W|>K\). Set \(L=\lceil\log_2(2n)\rceil,\ R=100sJ(L+2)\). As in the closed-region proof, \(n\ge2^{L-2}>R^{1000}\), \(R\ge2^{71}\), \(J\le L\), \(s\le L^{1/4}\), and \(\log_2 R\le3\log_2 L\). Connectivity gives \(n\le (1+3J)m\), since every non-distinguished component of the induced graph W sees a distinguished site.

To verify expansion take a nonempty proper side U of size \(x\le n/2\), and let y count its external neighbors in W. There are at most \(3y\) edges across the cut. Let \(u=m(U),\,v=m-u\). In **either** side S every component of its nondistinguished sites meets an edge to a distinguished site of S or an edge crossing the cut, by connectivity. Thus
\[
      |S|\le (1+3J)m(S)+3Jy,\qquad
      x\le (1+3J)\min(u,v)+3Jy .
\]
For \(y>x/2\) or \(\min(u,v)=0\) this suffices. Otherwise, for Y the external neighbors of U in W, both \(U\cup Y\) and \(W-U\) are proper and have positive distinguished counts. Splitting costs at most \(2y\) further damaged sites because sites outside Y retain the same neighbors inside the corresponding part as in W. Thus
\[
 2y>g(u)+g(v)-g(m)\ge \frac{\min(u,v)}{sL^2}.
\]
For the last step charge the smaller argument using denominator \(\log_2(2\min(u,v))\), which differs from \(\log_2(2m)\) by at least one. Hence \(x\le 11JsL^2y\) and W expands by at least \(1/R^2\).

Apply the stable theorem with the explicit budget. As in closed_region_cutoff.md the modulus has an odd factor, so no power-price path joins two anchors. There are \(a>R^{490}\) anchors and all skeleton links have a nonempty piece of order at most \(20R^2\). Set aside the deleted sites Q and pieces seeing them, a total \(e<R^{330}\) since G is subcubic.

For any remaining piece P of order p put \(u=m(P)\) and \(d=|D(W)\cap P|\), where D is the damaged set counted by c. Every component of nondistinguished sites of P meets a distinguished site of P or one of its at most two outside anchors in W. Thus
\[
                   p\le (1+3J)u+6J.
\]
For \(u\le s^2\) this is below \(10Js^2\). If d were zero all P stars would be full. A site with two different exterior neighbors gives price two directly. Otherwise merge all exterior contacts to a fresh center. With zero or one contact P alone is a forbidden one-defect witness. With at least two, the center has degree at least two, and the comparison uses at most \(10Js^2+1\) sites. Its dyadic must open between different actual anchors, impossible. Therefore \(d\ge1\) even if \(u=0\).

If \(u>s^2\), adjoin the at most two exterior anchors, obtaining a proper set with positive distinguished count and cost at most \(d+2\). Hence \(d+2>g(u)\). For \(h=\log_2(40R^2)\) the same arithmetic as in the original proof now gives
\[
                       d-\theta u\ge\tfrac12+u/(s^2 h).
\]
Indeed at \(u\le s^2\) the lower bound \(1-1/s\) suffices, and for \(u>s^2\) half of \(f(u)>6\) covers \(2+1/2\). There are at least \(3a/2-e\ge a\) remaining pieces. The distinguished sites not in them number at most \(a+e\). Summing yields
\[
     a/2+(m-a-e)/(s^2h)\le f(m)+\theta(a+e),
               \qquad m/(s^2h)\le f(m).
\]
This is impossible since \(\log_2(2m)\ge L/2>sh\), using \(n\le(1+3J)m\), \(h\le7\log_2L\) and \(s\le L^{1/4}\). This proves (1).

## 2. A bounded cubic completion for a retained skeleton piece

Let P be a connected nonempty subgraph, possibly not induced, of a finite simple 3-connected cubic graph R. Write \(q=\sum_{v\in P}(3-\deg_P v)\). Then P can be obtained, together with possible isolated extra sites, by deleting at most \(2q\) edges from a simple 3-connected cubic graph of order at most \(2|P|\) when \(|P|\ge3,\ q\le |P|\).

If P spans R just use R. Otherwise \(q\ge3\) by the edge cut bound. Form a new cycle on q vertices, assigning a different vertex to each missing incidence of P, and connect each such incidence to its assigned new vertex. This is simple and cubic. With no cycle site deleted, after deleting up to two P vertices every surviving component of P sees the cycle, since the same old deletion left R connected to an exterior site. With one cycle site and at most one P site deleted, every surviving P component had at least two incidences leaving it in R minus the old deletion, by 2-connectivity after that deletion. Each gives a different assigned cycle vertex. Thus each component still sees the remaining cycle path. With two cycle sites deleted, P stays connected and every remaining cycle segment has a surviving edge into P. This proves 3-connectivity. Delete the q added spokes and q cycle edges. In particular one need not search through arbitrarily large possible ambient skeletons.

## 3. Effective coefficient for unbounded strings

Use exactly the objects in unbounded_strings.md. A connected simple 3-connected cubic skeleton R has n sites and t omitted edges. Every retained edge is bare or expanded by a nonempty string of private connected cubic-except-two-port constituents of order at most \(B_0\ge4\), completed 2-connected by their port edge. The physical graph X is dyadic-free. Put
\[
       Q=64(B_0+1)^3,\qquad W_0=2(B_0 Q+1)+Q.
\]
For every \(B_0\) the following algorithm produces integers \(D_{B_0},H_{B_0}\) such that if \(N>H_{B_0}\) then **every** such graph satisfies \(n\le D_{B_0}(1+t)\).

For \(s=128,129,\ldots\), take
\[
 J=\lceil32 B_0 W_0 s^3\rceil,\qquad K=2^{\max(2^{70},s^4,J)} .
\]
Search the following finite predicate.

* A simple 3-connected cubic skeleton of order \(n'\in[\lceil s/6\rceil,2K]\), omitting \(t'\le12n'/s\) edges.
* Each retained edge bare or a string of the indicated constituents with at most J physical sites altogether inside the edge, and the resulting graph dyadic-free.
* Both bounded local tests of unbounded_strings.md hold, using Q in its second test. These path and subgraph predicates are finite and can be enumerated literally. The original detour through order \(3Q+2\) and single-power opening suffice.

At the first empty round return
\[
          D_{B_0}=32s^3,\qquad H_{B_0}=\max(3Q+2,10Js^2+1).
\]
Termination uses only the written unbounded-string coefficient \(C(B_0)\), without requiring its value. Every candidate satisfies
\[
       n'\le C(B_0)(1+t')\le18 C(B_0)n'/s .
\]
Every s above that last constant therefore has an empty predicate.

**Verification of a returned round.** Assume \(N>H_{B_0}\). The finite local tests hold in every X under consideration. For the opening, two edges to different exterior vertices with a common inward tip would leave a smaller one-defect comparison on removing that tip, since all other sites retain their stars and only the remaining neighbor could lose one incidence. Otherwise attach the fresh bivalent to the distinct tips. The detour and constituent price tests use the earlier fixed-order detour and terminal comparisons. Equivalently each expanded host can be completed by putting back the omitted skeleton edges, yielding a bridgeless cubic host since the port completion makes every constituent edge either internal to a cycle or traversable on a through path.

Suppose \(n>32s^3(1+t)\). Discard all surviving bridge strings and all strings of interior size greater than J, including whole interiors. In the remaining graph G distinguish all original skeleton sites. Mark as B all endpoints of omitted edges, bridge edges or discarded long strings, and one additional skeleton site.

Here are the counts. There are at most \(4t\) surviving skeleton bridges. In the forest obtained by contracting nonbridge components after deleting the omissions, every degree-at-most-two node on a proper subset needs a missing incidence by 3-edge-connectivity. There are at most \(2t\) such nodes, and no more branching vertices than leaves. The one-component case is immediate. For the nonbridge edges, (4) of unbounded_strings.md and a uniform even edge set on the surviving skeleton give
\[
                     \sum_{\rm nonbridge} p_e\le (3/2)W_0 n,
\]
where \(p_e\) counts constituents. Each nonbridge is used with probability one half, and the even subgraph splits into simple circuits. Thus at most \(3B_0W_0 n/(2J)\) nonbridge strings exceed J. Consequently
\[
                 |B|\le 10t+3B_0 W_0 n/J+1<n/s^3.
\]
The components off the distinguished sites have order at most J. All other undamaged degrees are cubic. Use (1) to obtain W with \(m>0,\ d=c(W)\le 2m/s\). Necessarily \(d\ge1\). Otherwise all incident skeleton links of included skeleton sites are present, with full connected expansions in W. Propagating in R gives all skeleton sites, contrary to the extra mark. Thus \(m\ge s/2\).

On those m skeleton sites retain a link precisely when its entire expansion and both ends occur in W. A missing incidence either has a damaged starting site or enters a partial expansion containing a first lost neighbor, charging a damaged site in that string. No string serves more than two missing incidences. Damaged skeleton sites have at most three incidences each. Hence the deficit of this retained skeleton is at most \(3d\). Choose a connected component P with \(q/|P|\le 3d/m\le6/s\), where q counts missing skeleton incidences of P. If \(q>0\), \(|P|\ge s/6\). If \(q=0\), P spans R and \(|P|=m\ge s/2\).

Apply the completion of section 2. The new skeleton has order \(n'\) between \(\lceil s/6\rceil\) and \(2K\), with \(t'\le2q\le12n'/s\). Give the retained edges their old expansions and omit the rest. Its nonisolated physical graph lies in X. The bounded tests apply as before under the global comparison through \(H_{B_0}\). This gives a finite candidate in the returned empty round, a contradiction.


## 4. Application to the one-defect minimum at bounded Strahler rank

Assume H realizes N with edges minimized second and a bivalent preferred at the last tie. Suppose H is subcubic with a bivalent q. It is 2-connected. As in serial_reassembly.md, \(H-q\) consists of a chain of nonbridge blocks between the two neighbors of q. Its nonbridge blocks have exactly two bivalent ports and are otherwise cubic. Their interfaces are single bridges because a shared block junction would have degree at least four.

Complete each such block by one marked edge between its ports. Keep a parallel copy if needed. The resulting loopless cubic multigraph is bridgeless, and the new edge belongs to no two-edge cut because deleting it leaves the bridgeless original block. Thus the series-class decomposition of cut_branching.md works with this edge present and it survives in a unique final atom. Root the tree at that atom. For all physical tests **omit this edge**. The tree has atom nodes with children as in that manuscript. The leaf rank is zero. The maximum child rank is retained when attained once, and increased by one when attained at least twice.

For each fixed r the following recursion is effective. Put \(P_{-1}=4\). At stage j through r, write \(B_0=P_{j-1}\). Compute \(D_{B_0},H_{B_0},W_0\) by section 3, and set
\[
  A_j=\max(2,3D_{B_0}),\qquad
  J_j=\left\lceil A_j(1+3B_0W_0/2)\right\rceil,\qquad
  P_j=\max\{P_{j-1},\,J_j(H_*(2J_j)+2)\}.
\]
Here \(H_*(C)\) is the explicit first bound of mean_connected_layers.md. Include \(H_{B_0}\) and \(256J_j+1\) in a list of comparison thresholds. If N is no larger than their final maximum this is already the required effective alternative. Otherwise every subtree of rank at most j has physical order at most \(P_j\).

To verify the induction, follow the spine of equal-rank children in a rank-j subtree. Say it contains l atoms. At each spine atom omit the incoming slot (the additional terminal edge at the overall root) and the slot of the same-rank child if present. Every remaining slot is a string of ordinary lower-rank two-port subtrees with orders at most \(B_0\). Each subtree is the bridgeless physical side of its parent class, so its terminal-edge completion is 2-connected. Section 3 gives at most \(3D_{B_0}\) vertices per simple rigid atom. A dipole with three parallel edges has two sites directly. No dyadic-freeness of a virtual cap is invoked.

For the volume bound restore the connections of the whole spine, keeping only its parent slot omitted, or the extra marked root edge omitted at the top. Compress all off-spine strings to individual logical links. In each class along the spine the two arcs to its same-rank child become two links, with any intervening off-spine members in their genuine order. The underlying multigraph is bridgeless since the physical side represented here is bridgeless. Estimate (4) of unbounded_strings.md applies also to a pair of parallel logical links, by the original physical expansions and simplicity before compression. In particular they cannot both be bare. The same even-subset count therefore bounds the number of lower-rank constituents by \(W_0\) times the number of logical edges. This gives physical order at most \(J_j l\), exactly as in the spine argument of cut_branching.md.

When \(l\ge4\), the successive descendant cuts give \(h=l-2\) connected layers, with mean order at most \(2J_j\). All these layers avoid the original artificial marker. Their physical two-edge cuts are in distinct series classes and have distinct ends. The connectivity of a layer follows by removing the two designated slots of its central 3-edge-connected atom, with the residual strings attached. In applying mean_connected_layers.md, the whole old completion is used **only** to infer that the cap of a layer is bridgeless cubic. This inference allows the original parallel marker since it uses only connectivity. The two-mark classification in connected_two_cuts.md requires a simple square/octagon-free physical layer, and the density argument closes cycles in the physical layer chain only. The remaining requirement on short rungs holds by \(N>128(2J_j)+1\), adjoining one fresh bivalent to the distinct ports of a rung interior. Its forced cycle gives a power price, hence the required doubled power. Thus \(h\le H_*(2J_j)\), and the same bound on l is automatic for \(l<4\). This proves the recursion without using any virtual marker as a physical edge.

For completeness set \(P=P_r\). If the rank hypothesis holds at every block, each block has order at most P. If the number k of blocks is at least \(P+1\), the terminal menus supply every integer from the sum of their minima plus \(P(P+1)\) to the sum of their maxima minus \(P(P+1)\), as in (2) of unbounded_strings.md. Each menu has both parities and a difference of one or two by terminal_comparison.md. The same proof reserves \(P+1\) menus to seed width P. On restoring the \(k-1\) bridges and the two edges through q the extremes shift by \(k+1\). The ordinary three-edge margin of full_third.md gives upper minus twice lower at least \(3k-(k+1)=2k-1\) before interval losses. Therefore \(k>3P(P+1)\) is impossible by hitting a power. It follows that
\[
        N\le \max\left\{1+3P^2(P+1),\
                       \max_{0\le j\le r}\{H_{P_{j-1}},\,256J_j+1\}\right\}.
\]
The final application is a branch bound at the **actual** order minimum, not a bound on every dyadic-free graph with two bivalents. It leaves unbounded branching rank and arbitrary high-degree sites open. A simpler use of the same inductive coefficient makes the earlier cut_branching.md threshold effective at any fixed rank for a bridgeless cubic unrestricted minimum, replacing one-defect cutoff H by \(2H-1\) where appropriate.


## 5. Arbitrary high degrees with a charged incidence term

Here is a broader finite implication. Let H be the actual one-defect minimum, order N, and put
\[
      I=\sum_{v:\deg_H(v)\ge4}\deg_H(v).
\]
Fix a rank r. There is a computable \(L_r\) such that either \(N\le L_r(1+I)\) or H contains a physical 2-connected subcubic two-port graph whose port-edge completion rooted at the new marker has Strahler rank greater than r. In the latter case one may demand a bounded-size such graph of rank **exactly** \(r+1\), by running the recursion one level farther. Degrees of the two ports in the ambient H are unrestricted.

Use a set Z consisting of the high vertices, the possible bivalent and three arbitrary sites when possible. Write \(D_Z=\sum_Z\deg_H(v)\le I+11\). For a large N assume the comparison thresholds of section 4 through rank r, as well as those of section 3 at \(B_0=P_r\), are below N. Smaller N is an effective alternative. Increase the padded set to at least three sites. Every remaining vertex is cubic in H.

Take the **maximal** nonempty U off Z with at most two outside neighbors. There is no such set with at most one neighbor by 2-connectivity and the padding. The maximal sets are disjoint by boundary submodularity; adjacent disjoint sets would also combine. No two have the same unordered pair of outside vertices. These facts use maximality on sets that need not initially be connected.

For each U denote its exterior pair by x,y. Each component sees both. Neither x nor y can have more than two incidences into U. Indeed retain U and x,y with the contact edges only. If one label has three contacts this leaves at most the other label bivalent or a leaf that can be pruned, a smaller one-defect witness. The construction omits a padded site. If U is disconnected there are exactly two components, with one edge from each label to each component. They will be kept as separate parallel links.

Treat a connected component V of U with its two exterior labels and just their contacts to V. If either label has degree one trim that terminal edge, moving the port inward. The two inward tips are distinct if both edges were trimmed. A common tip would leave a nonempty portion behind that one site by cubicity, contrary to 2-connectivity. For a retained label its contact count into V is two. The resulting graph is connected and subcubic, with both ports bivalent and all other vertices cubic. Its completion by the port edge is 2-connected: in H after a single deletion every surviving site of V can reach a surviving label by first exit. After trimming either leaf, the first-exit property holds with the corresponding inward tip; equivalently project an exterior excursion after deleting an interior vertex to the new port edge. Deletion of an inward port leaves every surviving vertex able to reach the other terminal because the lost side had just this tip in V. The chain of nonbridge blocks therefore runs between the ports, with only single-edge joins and no identifications. Each such block is a physical cubic-except-two-bivalent graph of the type in section 4 and hence has order at most \(P_r\) in the absence of the rank alternative.

Here are details for assigning occurrences of a repeated exterior vertex in this reduction. A neighbor of one maximal set cannot be in a different maximal set, by nonadjacency. Thus all exterior labels are outside every U. Define the anchor set \(A=V(H)\setminus\bigcup U\). Keep all actual edges among A and one compressed xy edge for **each connected component** V just considered. It represents the genuine x,y passage through V. Multiple links are kept separately. Incidences of this multigraph R consume disjoint original H incidences at each anchor. Every nonempty subset of \(A-Z\) has at least three distinct outside neighbors in R. Otherwise enlarge it by all U incident to it. The outside neighbors in H are among those same at most two anchors, violating maximality since the enlarged set contains a new anchor. In particular every anchor off Z has three **distinct** neighbors in R and uses exactly one original incidence for each. Thus all links with both ends off Z have the conventional two exterior edges. Parallel links can occur only between two Z sites. If a component has a retained two-contact terminal at one end and no full block in the passage, that would contradict the distinct degree-two ports and cubic interior of the trimmed graph.

Each connected component P of \(R-Z\) is simple subcubic, with q missing incidences all going to Z. It has \(q\ge3\). Complete it to a simple cubic 3-connected graph by the q-cycle and q spokes from section 2. The proof works directly from the outside-neighbor property: after deleting j old sites, \(0\le j\le2\), each surviving old component sees at least \(3-j\) distinct Z neighbors in R, and hence at least \(3-j\) surviving old incidences assigned distinct new cycle sites before new deletions. With two new deletions and no old deletion, P stays connected. Delete the \(2q\) new edges. Apply section 3 to the expansions of the retained edges inside P. These use strings of bounded constituents since both exterior labels were trimmed. Summing gives
\[
             |A-Z|\le\sum_P D_{P_r}(1+2q)\le3D_{P_r}D_Z .
\]

Finally all links of R are on cycles. For an ordinary edge project a cycle in H containing it; any use of a connected component outside A goes between its two labels. For a compressed edge through V, there is an x,y path outside V. To see this when there is a third surviving anchor, take a path from it to y avoiding x in H and a path to x avoiding y. They cannot first enter V before reaching their respective targets, so x and y lie in the same component of \(H-V\). Thus a simple physical x,y transit in V can be closed, and the projection gives the required logical circuit. There are at least three anchors by padding. There are no loops.

A compressed edge with p nonbridge blocks has ordinary joining cost \(p-1+j\) where \(j\in\{0,1,2\}\) counts the two trimmed terminal edges. Hence the upper cost in the proof of (4) of unbounded_strings.md is still \(p+1\). The intervals on different links of a simple logical cycle are independent, even when the cycle is a parallel pair. Their interiors are disjoint and all shared labels are actual single visits. Thus the same bound \(W_0\) at \(B_0=P_r\) gives \(\sum_{e\in C}p_e\le W_0|C|\) for every circuit C of R. Average over uniform even edge sets, decomposing an even subgraph into edge-disjoint simple circuits by peeling cycles. Vertex disjointness of different circuits is unnecessary. Every edge is used with probability one half by toggling a circuit that contains it. Hence, since \(|E(R)|\le(3|A-Z|+D_Z)/2\),
\[
  N\le |A|+P_r W_0 |E(R)|
     \le |Z|+3D_{P_r}D_Z+
        \tfrac12 P_rW_0(9D_{P_r}+1)D_Z .
\]
Every constant here is computable given r, under the cited written inputs.

For the rank refinement, if a rooted atom tree has rank at least \(r+1\), a lowest node with rank at least \(r+1\) has rank exactly \(r+1\) by the recursion. Its entire subtree is a physical two-port side, with its parent marker absent and all lower expansions restored. It is simple, internally bridgeless and subcubic, hence 2-connected. Its terminal-edge completion has precisely the indicated rooted tree. The rank-\((r+1)\) computation bounds its order, irrespective of the ranks of ancestors. This yields an additional finite test at any prescribed r. If all such bounded exact-rank objects can be excluded, the linear bound in \(1+I\) follows. There is no proof here that an exclusion eventually occurs as r increases.


## 6. Effective packing, with the rank fixed by the caller

The incidence alternative can be made simultaneous. For any fixed \(r\ge0\), let \(u_r\) denote the maximum number of vertex-disjoint physical cubic-except-two-port 2-connected subgraphs of H of order at most \(P_r\) whose completion rooted at the virtual port edge has rank **exactly r**. One obtains a computable \(F_r\) with
\[
                           N\le F_r(1+I+u_r).
\]
There is also a version requiring every site of each counted body to be cubic in H itself.

Take Z as in section 5 and add the vertex sets of any maximal such packing, using the stronger ambient-cubic requirement if desired. Then
\[
                         D_Z\le I+11+3P_r u_r .
\]
Reapply the entire maximal-interior argument of section 5. No nonbridge block in a trimmed passage can have rank **above r**. Otherwise take a lowest atom node in its tree whose rank is at least r. It has rank r exactly and is a proper descendant. Its physical area is bounded by \(P_r\) independently of higher ancestors, assuming the finite comparison thresholds. The two terminals of the original block belong to its root atom, as the special port edge belongs to that atom. The chosen descendant therefore omits them. All its sites lie inside the corresponding original component V of the open maximal set, off Z and cubic in H. It qualifies for the packing and misses the whole chosen family, a contradiction. This argument also works at rank zero by taking a proper leaf. It is why merely meeting a previously chosen support at a terminal cannot prevent the proof.

Use \(B_0=P_r\), write \(D=D_{P_r}\) and \(W_0=2(P_r Q+1)+Q\) as in section 3 at this parameter. Since every marked vertex of H has degree at least two, section 5 gives
\[
  N\ \le\ \big[1+3D+P_r W_0(9D+1)/2\big]\,(I+11+3P_r u_r).
\]
Thus one may take \(F_r\) to be the maximum of all comparison cutoffs used through this stage, and the ceiling of \((11+3P_r)[1+3D+P_r W_0(9D+1)/2]\). This also absorbs small H. At any fixed finite comparison cutoff these constants are outputs of written termination arguments, not evaluated integers.

A fixed positive minimum density of **high incidences** is left as an alternative. The [scale alternative](rank_or_exterior.md) instead charges distinct high sites, with a further term for disjoint long strings causing actual exterior price gaps. Nothing in the estimate bounds those incidences by the number of high sites with an absolute factor. The argument also has no uniformity as the requested rank tends to infinity.

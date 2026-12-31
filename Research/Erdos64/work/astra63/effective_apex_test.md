# A terminating finite test for a single vertex deletion at fixed circumference

31 December 2026 UTC. Written reduction from [the marked-arm argument](variable_apex_bands.md). This is a termination theorem for a sequence of finite tests. It does not give a feasible runtime, evaluate the first empty round or prescribe a sufficient L for unrestricted Erdős 64.

## 1. Decision problem

Fix \(L\ge4\) and consider the following assertion \(\mathcal A_L\).

> There exists a nonempty finite simple dyadic-free graph J of minimum degree three with a site z such that every cycle of \(J-z\) has length less than L.

The inputs of [the variable-aperture proof](variable_apex_bands.md) give an algorithm deciding \(\mathcal A_L\). One may drop the transfer of the critical diamond proof to a fixed circumference if the desired output specification instead permits a genuine unrestricted counterexample in place of either answer. This second version needs only the original [two-edge margin](detour_margin.md) in the indicated small test; it gives a way of stopping on a smaller counterexample to the conjecture, with no need to claim that the smaller graph itself has the aperture.

For a connected marked base B, a mark is an actual neighbor of the extra vertex z. The **marked diameter** d is the greatest length of a simple B path between two different marks; it is zero with fewer than two marks. This definition uses a maximum, even for fixed endpoints. A rooted test has one specified site x in B at which the degree requirement can be dropped. We allow x also to be marked. In the rooted test the degree of z can be arbitrary.

## 2. The qualitative termination input

Assume \(\mathcal A_L\) is false. Among all finite connected bases B of circumference below L that are simple and dyadic-free even after adding z, where each base site except possibly one has degree at least three counting its mark, the marked diameter is bounded.

To see the quantifier here, suppose there is a sequence with marked diameter tending to infinity. Use the bases themselves in [Sections 5–7 of the variable-aperture proof](variable_apex_bands.md#5-a-long-marked-diameter-and-its-stations). No large unmarked regions need to be selected in this application. A maximizing marked path is given on each basis. Project the single possibly defective site x to one position on its block incidence path. Ignore that position and count it as a bounded error in the serial costs. If x itself is a chosen end mark it still has the actual unit edge to z, which is all that is required of that end. No station group is chosen from the exceptional direction.

Every tested side, taken away from the possible exception, has its full internal stars counting the marks and the indicated single entrance. Repeated descendant states stay in such sides. A side with no interior mark would give a smaller whole-circumference graph with at most one bivalent, impossible by duplication at that bivalent. All single- and three-way fusions and the fresh ring in the high-minimum proof are licensed by the absence of \(\mathcal A_L\). Thus the positive-density placement, the restriction and the live-versus-bounded split proceed on these very finite arms. The remaining directed compactness argument needs only the growing rooted prefixes and their marked-degree conditions. It does not require that all the finite arms come from a common infinite graph. This gives the contradiction asserted there, with no order requirement on B.

## 3. Constants and preliminary finite checks

Use the deliberately loose integers
\[
\begin{split}
       P&=L^2,\qquad D=(3P+20)^{P+3},\\
       M_r&=20(P+1)^2(r+P+2),\\
       W_r&=P(2M_r+3),\qquad B_r=(10W_r+50)^{W_r+5}.
\end{split}
\]
Only the round parameter r varies. In a 2-connected nonbridge block with circumference less than L, every simple path has length at most P. When a connected graph has no path longer than W, ordinary depth-first search has height at most W. If we retain k prescribed sites and the paths to them from the root, then designate at most three neighbors per site and repeatedly add the paths to every designated neighbor of a retained vertex, at most \(k+3(W+1)\) child subtrees are retained at any vertex. Indeed a subtree first entered by one of those new demands can be demanded only by an ancestor. The connected induced portion keeps the selected incidences. We will also use this procedure on the base with z outside it, retaining z separately and all old marks at kept sites.

The elementary preliminary check is that every connected terminal graph of order at most D and circumference below L, dyadic-free with terminal degrees at least two and all other degrees at least three, has a unit change and terminal maximum at least twice its minimum plus two. A violation gives a positive answer to \(\mathcal A_L\) by [the localized margin and unit argument](circumference_margin.md), in fact a full example at the **whole** circumference cutoff. For the alternative output specification instead begin by checking every one-defect graph of order at most D. A found graph gives an explicit minimum-degree-three counterexample, duplicating at the bivalent if necessary. If there is none, the original terminal margin and unit results through order D suffice. All these checks are finite.

With this preliminary condition one can use (2) of [the serial payment](variable_apex_bands.md#3-a-serial-payment) on unbounded-order blocks. In detail, an ordinary through block with no other low sites can be pruned to order at most D by preserving both contacts, two incidences at each and three elsewhere. Every available route of that graph is a true route in the unpruned block.

## 4. A deepest marked diameter

At round \(r\ge1\), suppose first that the finite census of all full aperture examples through order \(B_r\) is empty. If a larger example exists take one connected component containing its distinguished vertex z. If the graph is disconnected and another component is present it has minimum degree three and circumference below L, and the next paragraph already yields a small full example. Write F for \(J-z\). It need not be connected.

In a nontrivial component of F, every end block has a mark away from its attachment. Otherwise a bridge leaf has insufficient degree, or the end block would itself be a graph of circumference below L with at most one bivalent. Prune the latter to order at most D, preserving at least three incidences at full sites and two at a bivalent. If needed identify that bivalent in two copies to get a full graph of order at most \(2D\le B_r\), a contradiction. The single-block case rules out a component with at most one mark by the same argument. The same leaf reasoning excludes any unmarked side behind one site. Isolated sites in F are impossible by minimum degree. No comparison through an arbitrary large size was used.

If every component has marked diameter at most r, every simple path therein has at most \(P\max(1,r)\) edges. Indeed a sequence of at least two blocks on a path extends in the block tree to end blocks containing marks away from their attachments. A path between those marks uses at least one edge per block in that sequence. A single block costs at most P. Root a depth-first search of J at z. Its height is at most \(P\max(1,r)+1\); preserving three incident edges per retained site bounds the resulting full example by \(B_r\), a contradiction.

Take a component of larger diameter and root its block incidence tree at any physical site, with a node for every physical site and every block including bridges. At a site take its full descending graph with that site. At a block take its full descending graph including the contact to its parent. Include the original marks of every site in the tested graph. Choose a deepest such node with marked diameter \(d>r\). Its subgraph H has only the entrance x as a possible site losing base incidences. Every child test has diameter at most r. A longest marked path in H, of length d, decomposes into at most two portions in child tests and at most one central block. Indeed if its ends are in the same child test the path cannot leave that test through its sole attachment and return. An endpoint at the central contact causes no problem. The central block if present accounts for at most P edges.

For each child portion, read from its end mark. Every block of that portion starting more than r edges from the end mark has all other sites full in the block. Otherwise a noncontact site deficient there is marked or sees an off-path branch with a mark. A path to that site within the block, then to the new mark if needed, would give a marked path of length greater than r **inside this child test**. The mark cannot be the starting mark, since the block was entered strictly beyond it and an off-path branch has only its actual joint on the itinerary. Any unmarked off-path branch would contradict the end-block test above. The same reasoning excludes a joint of consecutive bridges more than r edges from that end within the child portion, apart from the possible central junction.

Thus if g is the number of good nonbridge blocks, e the other nonbridge count, f the number of joints of consecutive bridges and b the bridge count, we have
\[
         e,f\le 2r+4,\qquad b\le g+e+f+1.
\]
On this path between marks and then closed by z, reserve P good blocks for the unit changes as in the serial payment. If \(g\ge P\) the resulting interval excess is at least
\[
             2g-2P-2P^2-Pe-b-2 .
\]
It has to be negative, since every price is a true simple cycle using the two actual mark incidences. Consequently, also when \(g<P\),
\[
       g < (P+1)e+f+2P^2+2P+3,\qquad
       d\le P(g+e)+b \le M_r.                                   \tag{3}
\]
This is a control on overshoot and is independent of the order of the initially postulated example.

Every end block of H has a mark away from its attachment, except possibly a block containing the entrance x. If this last exception were an unmarked end off its joint, the path of length d would use none of its edges. At the chosen site node H either has several forward blocks (so no such exception), or its only forward block with the entrance is already the whole child test. At the chosen block node a path using none of the root block lies in a single child site test. Both single-child possibilities contradict the choice of d. A single-block H needs no end test. Thus H has arbitrary path length at most \(W_r\) by the same block-tree extension argument.

Run the depth-first pruning in H preserving x and the whole chosen marked path with both of its spokes. At every retained site except x designate three incidences, counting existing mark edges to z; preserve z separately. Include all the remaining old marked incidences there. The root can be x. This gives a connected base of order at most \(B_r\), with all the required degrees counting z except possibly at x. The marked diameter is still d because the maximizing path is present and no new edges were introduced.

## 5. The procedure

After the preliminary check, try \(r=1,2,\ldots\). At r enumerate full aperture examples up to \(B_r\), stopping positively on one. Then enumerate the rooted tests of Section 2 of base order at most \(B_r\) and marked diameter in \((r,M_r]\), stopping negatively if none exist. All the graph, diameter and degree conditions are finite. It is enough to enumerate tests with a specified maximizing path, treating possible extra completions as in any exact finite graph search.

The positive and negative stops are sound by direct inspection and Section 4. If a full example exists and the procedure continues, the increasing full census must reach its order. If none exists, Section 2 rules out arbitrarily large nonempty rounds. This proves termination under the stated input results.

There is no asserted uniform terminal value of r. Even the first displayed census bound is intentionally impractical. The reduction isolates what has to be proved inside a bounded-circumference aperture, as distinct from giving an all-order ceiling for the unrestricted problem.

# Sparse marked returns give private short arms or separated turns

2 January 2027 UTC. The [bin and ladder alternative](radial_affordable_ears.md) pays for a large packing of marked ears on a short logical route. This note treats the small-packing case. A residual augmentation stopped on its **first transversal site** preserves the initial marked link. The procedure gives private arms even when that link points into a large component with many incidences on the route.

## 1. Setup and conclusion

Use the genuine [rigid occurrence](radial_affordable_rigid.md) in X, with 3-connected completed logical skeleton T, marker e and simple terminal path P in \(T-e\) of length m. Mark all nonbare links other than e. For a marked link the two true prices differing by one cost at most R. A bare link is one true edge. Assume \(m\to\infty\) and put \(L=\lceil\ln(2n)\rceil\), where n is the ambient order. Use strict numerical comparison, the [embedded loss coefficient](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound), and the [moving deletion estimate](radial_moving_hubs.md#1-the-count) with scale r, z original low sites and exponent q.

Let Q be a set of \(o(m)\) sites of T including the ends of e and of every marked link used by P, and meeting every marked P ear of length at most t, with tips counted. For example, on the route of the rigid occurrence there are fewer than \(k=o(m)\) marked links on P. Add their ends and the two marker ends to the union of the vertices used by a maximal disjoint packing of such ears. Suppose
\[
                         t\ge C(r+R+L+1)L^2                       \tag{1}
\]
with a sufficiently large absolute coefficient for these inputs. The graph outside Q is allowed any number of components.

There are \(\Omega(m)\) **different** P starts off Q with the following two kinds of outcomes together.

* An actual P-to-Q arm, with a specified true final label and two prices differing by one, both at most \(tR\). More precisely its logical route has length at most t, contains a mark and avoids all of P and Q internally. All the arms and all options in the indicated choices are private except for their possible common endpoint in Q. The label itself may lie on P.
* A connected actual subgraph of X with \(O(L+R)\) edges, one of its own sites b, and two surviving sites connected in \(X-b\) at distance \(\gtrsim t/L\). These subgraphs are pairwise vertex-disjoint. Thus the number of outcomes of this kind is at most
\[
                   O\big(z L^2/t+n(L^2/t)^q\big).             \tag{2}
\]

For (2) we can sum all such failures over different rigid occurrences private except possibly for a common site, dropping at most one per occurrence. In fact the construction inside T avoids the marker endpoints. No order of the individual slots is used in the cost t. The width of each unit change is only one, and no use of two private arms at different labels as a single return is presumed.

## 2. Many separate approaches to marked links

Write F for \(T-Q\) and D for the sites of F incident to marked links of T, including links into Q. Pad Q to at least three sites. For each nonempty \(U\subseteq F-D\), writing \(B=\partial_F U\), we have
\[
                            |U|\le A(1+|B|+|Q|)                 \tag{3}
\]
for a fixed coefficient A. Indeed take just the sites of U and their T neighbors and all edges incident with U. This is a literal bare graph because U misses D and the marker ends. Mark its boundary. Every unmarked nonempty subset has three distinct outside neighbors since its T complement contains Q and T is 3-connected. Its full star was included. Its order is below N by the occurrence comparison, so embedded loss applies.

By the [short approach flow](radial_near_arms.md#5-unit-capacities-and-short-prefixes), (3) gives \(\Omega(m)\) vertex-disjoint paths \(B_i\) of lengths at most \(C_0L\) from \(P-Q\) to D in F. For clarity, put unit vertex capacities and use residual cost one on new forward vertex uses only. With l disjoint paths currently installed, the outputs reachable at cost j form a set \(V_j\) with
\[
       |V_1|\ge m+1-|Q|-l,\qquad
       |\partial_F V_j|\le |V_{j+1}-V_j|+l\quad(j\ge1).
\]
Each occupied path contributes at most its first unreached site to the last term by the reversed arcs. Until D is reached, (3) therefore gives geometric growth at ratio at least \(1+1/(2A)\) for \(l\le m/(10A)\) and large m. Each augmentation adds \(O(L)\) sites. Cancel cycles, trim, and retain the shorter half of the resulting paths. Trim again to the first D site and the last P site at or before it, so these are their only respective contacts. In particular every edge of a nonempty \(B_i\) is bare. At coincidence the approach has length zero.

Write \(x_i,v_i\) for the P start and the D end and choose a marked link \(f_i=v_iw_i\). If \(w_i\in Q\), retain \(B_if_i\) as the desired logical arm. For all other choices \(w_i\) lies off P and off every approach, and all these \(w_i\) are distinct. Indeed it cannot be another site of \(B_i\) by the D convention. Meeting another P site or another approach would give a marked P ear of length at most \(2C_0L+1\) missing Q. A shared \(w_i\) works the same way, at cost at most \(2C_0L+2\).

From the starts with \(w_i\notin Q\), drop any whose next P site in path order belongs to Q, costing \(o(m)\). Thin these starts to a nonconsecutive subset of at least a third of the remaining size. Write \(x'_i\) for the next P site. The paths \(B_i f_i\) augmented by the one P edge \(x_ix'_i\) are pairwise disjoint. We use only this thinned list in the next step.

## 3. Repairs at a single site

Let \(K_i\) be the augmented path just constructed, \(b_0=\lceil C_0 L\rceil+5\), and put \(\Delta=\lfloor t/(100 b_0)\rfloor\). For each internal site b of \(K_i\) try to join the two path ends in \(T-b\) at cost at most \(\Delta\).

A failure gives the second outcome of §1. Expand \(K_i\) at all minima in X. Only its one final marked link needs a nonunit toll. Thus
\[
        |E(K_i^{\rm lift})|\le b_0+R.
\]
The two ends of \(K_i\) are connected after the deletion by 3-connectivity of T and the real lifting, with the actual exterior in place of the marker if needed. Conversely a shorter physical path in \(X-b\) would project at successive T visits to a walk in \(T-b\) between them at no greater price. The endpoint distance in \(X-b\) is therefore greater than \(\Delta\). The lifted supports are disjoint by the disjointness of \(K_i\). Using [the moving deletion count](radial_moving_hubs.md#1-the-count) with original diameter at most \(b_0+R\) and \(d=\Delta\) gives (2).

At success add one repair path per internal b to \(K_i\), obtaining \(J_i\subseteq T\) with at most \(b_0(1+\Delta)<t/10\) edges. All sites of \(K_i\) are still mutually connected after one deletion, among the survivors. Indeed if it is an internal site, the new path at this b reconnects its two sides, and otherwise the old path suffices. Thus the whole \(K_i\) is in one nonbridge block of \(J_i\), since any split across blocks would have such an internal separating site. There is a simple cycle there containing both \(f_i\) and \(x_ix'_i\). In particular, deleting the latter edge from this cycle gives a simple \(x_i,x'_i\) path through \(f_i\). It may pass through Q and the terminal marker.

## 4. Stop an augmentation at its first hit on Q

We give the details to keep the marked link and the disjointness together. In \(J_i\) subdivide \(f_i\) by a source point \(o_i\). Seek two paths from \(o_i\) to distinct P sites with no other common point. Use the usual network of input and output copies, unit capacities at all vertices except the source, unlimited directed adjacency arcs both ways and a common sink reached at the P outputs. Initially send one unit by the prescribed path via \(v_i\) and \(B_i\) to \(x_i\). The cycle just found permits a flow of two units, so there is a simple augmenting path in the residual network, using \(O(|E(J_i)|)\) arcs. Stop it at the first **input** in Q, or at another P site off Q if reached sooner. That other P site is unoccupied and would give a direct augmentation to the sink. After flow decomposition this would give a marked P ear avoiding Q at cost less than t. The two different neighbors of \(o_i\) must both be used, and before the stop there is no other P site except \(x_i\). The old \(x_i\)-to-sink discharge is retained since the augmenting path never visits the sink internally. This contradicts the transversal property.

Thus a Q input is reached first. Its vertex is unoccupied, so finish by letting this Q output also reach the sink. Decompose the augmented flow after removing cycles. Its discharges are at \(x_i\) and at the first Q site hit, and it uses both neighbors of \(o_i\) since both have capacity one. Rejoining at \(o_i\) and restoring \(f_i\) gives a single simple marked arm. Its support is contained in \(B_i f_i\) and the physical sites of this stopped trace. The terminal marker cannot have been traversed, since both its ends are in Q. Only the terminal Q site may be a second P contact.

Here is the disjointness argument. Call \(B_i f_i\) the initial path for i. Consider the part of each stopped trace strictly before its final Q input, counting an original vertex whenever either copy is used. Away from its own initial path, a visited vertex is unoccupied, and it can be followed back to the initial path with all intermediate vertices off that path. This uses an ordinary undirected path in \(T-Q\) of length at most \(2|E(J_i)|+2\), with no internal P visits. Indeed the only residual arcs from earlier flow are on the initial path itself. In counting here the auxiliary \(o_i\) need not be used, since its only two neighbors are on the initial path.

No such visited vertex can belong to another initial path, **including a direct arm of §2 before its endpoint**. Otherwise continue the first trace on that other path to the other start. Up to its first hit on the other path it has already used only vertices off Q. The hit vertex is unoccupied in the first test, and the continuation misses the first initial path, so this gives a residual walk augmenting to another P output in the full graph off Q. It yields a marked P ear missing Q, as before. In this argument, using the original first initial path, the stopped trace and the added continuation costs at most \(2b_0+|E(J_i)|+3<t\) underlying edges. Repetition on a residual walk is harmless since it can be simplified before augmentation.

Likewise two traces cannot meet off the initial paths before Q. Continue the first from a common site along the ordinary back path just proved for the second, and then to the second start. Every site of that continuation misses the first initial path by the previous paragraph. It is available for residual augmentation since only vertices of the first initial path are occupied in the first test. We may truncate at the first extra P output. The resulting ear would have at most \(2b_0+|E(J_i)|+|E(J_j)|+4<t\) edges and still miss Q. Thus the logical arms obtained from all successes and the direct arms of §2 are disjoint except for Q endpoints. This procedure has no requirement that the original repair paths in the different tests were disjoint.

## 5. Transfer and a repeated label

On each resulting logical arm use the cheap unit pair at its retained \(f_i\) and true minima on all other nonbare links. They cost at most \(tR\). The arm lifts are private by the disjoint supports of different slots. If an actual P path is required, lift all of P at its minima too. Each arm open part misses the lifted P, since the logical arm had no interior P site. A one-edge logical arm cannot coincide with a P edge, since that arm is marked and both ends of each marked P link belong to Q.

Suppose now that (2) is \(o(m)\). There are \(\Omega(m)\) arms at \(o(m)\) labels. We can keep a linear number of starts in disjoint pairs at equal labels. At a label on P use only pairs whose open P segment misses that label, taking pairs on the same side of the label. The two arms and the one intervening P segment give a genuine simple physical cycle. All four choices of the two binary prices coexist on that cycle. Different cycles need not be jointly disjoint. For each paired test the entire station interval is retained, even if it contains other unused labels. This gives width two on these cycles, and gives no assertion of three simultaneous adjustments around a shared label.

With \(t\) a small fixed power of m, (1) holds at polynomial m under the [rank and protected distance inputs](restart_power.md). Either a disjoint packing of order \(\gtrsim m/t\) is present in the test at t, or one can apply the above proof with \(|Q|=o(m)\), in the sequence sense. In particular, if no linear number of short private arms can be obtained along a sequence with \(o(m/t)\) packing and bounded z, then
\[
                            n\gtrsim m(t/L^2)^q
\]
there. This is a volume lower bound, and the directions of all the inequalities matter.

## Finite controls

[The regression script](radial_sparse_check.py) and its [receipt](radial_sparse_check.txt) test single-deletion repairs, private stopped residual traces including reversals, median hitting-edge cells, repeated and reversed label lifts, certified price images and exponent margins. These synthetic fixtures need not satisfy the dyadic exclusion. They check the indicated finite operations.

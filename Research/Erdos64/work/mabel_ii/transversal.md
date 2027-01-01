# From path packings to a linear triple packing for a matching

1 January 2027 UTC. Written proof. This uses [the disjoint-path count](path_packing.md), [Gallai and Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230#page=3) and elementary separator arguments. No physical or arithmetic hypothesis occurs in the graph theorem.

## 1. Statement

Let G be a finite simple 3-connected graph and F any set of designated edges. Write \(\nu=\nu_3(G,F)\) for the maximum number of designated edges covered by an edge-disjoint family of simple cycles, each containing at least three designated edges. There is an **absolute** constant C such that
\[
               \operatorname{matching}(F)\le C(1+\nu).        \tag{2}
\]
In particular, if the maximum degree in the designated subgraph is at most d, then \(|F|\le 2d C(1+\nu)\). For a matching of at least four edges, \(\nu\ge1\) by Lovász, so the additive one can be absorbed. At arbitrary designated degree, a vertex cover of F of size at most \(2C(1+\nu)\) is always available. This last conclusion allows many distinct opposite endpoints.

In (2) the paths and labels used to find a cycle are auxiliary. All cycles counted by the packing are in G. We prove (2) by a finite descending induction on the number of designated edges along a path. Constants are large but independent of order, distances, individual degrees and the choice of F. The auxiliary component bound needed in the proof follows from 3-connectivity itself.

**An easier component count for the application.** In a rigid opening \(X=G-e_0\) below the one-defect order N, the logical graph X is 2-degenerate. Any minimum-degree-three subgraph would restore its own slots to a forbidden physical comparison at smaller order. At most two components of \(G-S\) contain marker ends. For all the others keep their interiors and their edges to S in X, with no edges inside S. Every interior site has degree at least three. If any such component is present, degeneracy finds a site of S of degree at most two. Remove the site and all at most two components touching it. Repeat, with every remaining interior star still present. Thus \(c(G-S)\le 2+2|S|\). This is the same count used in [packing circuit cost](../astra63/packing_circuit_cost.md#application-to-sparse-damage-with-physical-prices). The marker is restored at this stage **only for connectivity**. Charging the circuits of the theorem that use it requires [a separate test](layers.md).

### Counting only components that retain a designation

For **any** vertex set S let \(c_F(G-S)\) count components containing an F edge with both ends surviving. We claim
\[
                c_F(G-S)\le 4|S|+8\nu+1 .                       \tag{1}
\]
For \(|S|\le2\) use 3-connectivity. In every counted component W choose a designated edge \(uv\). Form a simple graph on the actual neighbors in S. Allow \(a,b\) as a pair if there is a simple a,b path through \(uv\) with interior in W.

This graph is complete multipartite. Indeed after deleting \(uv\), keeping just W with its incidences to S, each neighbor reaches \(\{u,v\}\). Two distinct neighbors form an allowed pair precisely when they can be linked disjointly to that set, treating S as leaves for these paths. For this test one can split each neighbor into an input vertex with directed arcs to its neighbors in W and take both directions on W edges. Cap u and v as sinks. The use of directed arcs prevents any other S label from becoming internal. Nonlinkability of two inputs means, by vertex Menger, that some single vertex hits all paths from **both** to the sinks, allowing the hit to be a sink. This relation, with equality included, is transitive. If a,b share such a compulsory site h and b,c share k, order h,k on a path from b. If h is first, every route from h to a sink hits k, or the b prefix and that route give a walk avoiding k. Thus a,c share k. The other order is symmetric.

After dropping any one label z there is still an allowed pair. Indeed \(G-z\) is 2-connected, and one can link u and v disjointly to two different sites of \(S-\{z\}\) by Menger. Stop on first hitting S. These links cannot use \(uv\), and up to that first hit lie within W. Hence the multipartite graph cannot be a star and contains a triangle or a four-cycle. This argument concerns **alternative** traversals of W.

Greedily assign a distinct allowed pair to each of as many different components as possible, stopping at a maximal assignment. The selected pairs form a simple graph on S. Every simple cycle lifts on distinct components to a triple cycle. Using a uniform even subset, all nonbridges have probability one half and every resulting circuit decomposition lifts edge-disjointly. Thus there are at most \(|S|+2\nu\) selected pairs. All pairs offered by unassigned components are among this list. Now, among remaining unassigned components, repeatedly take a triangle or four-cycle of allowed pairs that can be supplied by **distinct** remaining components, lifting it and retiring just those suppliers. At most \(\nu\) components are retired since the lifts are edge-disjoint and each component contributed its own designated edge. At termination every remaining component offers a pair with at most three remaining suppliers. Otherwise its own triangle or four-cycle could be supplied by different components by greedy choice. This leaves at most three times the number of initial pairs unassigned. The initial lifts and the retired lifts use disjoint components. If r components were retired, the even-set estimate gives at most \(|S|+2(\nu-r)\) initial pairs. Thus the count is at most \(4|S|+8\nu\). We use this bound in (1).

## 2. Connecting a set of sites to itself

An A-path has different ends in A and no internal vertex in A. We use two forms of the path transversal theorem recalled and proved or cited in [Thomas–Yoo, pp. 1, 3](https://arxiv.org/pdf/2009.12230#page=3). If a maximum vertex-disjoint family of A-paths has size t, at most 2t vertices hit them all. The same holds when counting and hitting just A-paths containing at least one F edge. For this form subdivide each such edge once and require a visit to the set of subdivisions. Replace any hit subdivision by an original end. One may subdivide all edges with distinct private middle sites to eliminate parallel edges in applications to a contraction. A loop at a contracted terminal is never needed for a path between different terminals.

For H a subgraph and A a set of its vertices, let U consist of A and all vertices on A-paths in H, taking the induced graph there. These facts include singleton A components.

* For two different vertices of U there are disjoint approaches to two different sites of A, inside U. Otherwise by Menger one vertex would hit both sources' approaches to A. A source different from that vertex still has one direction on its defining path to A avoiding it, or is itself in A.
* Consequently every edge inside U belongs to an A-path, by the two approaches truncated on first hitting A. Every component off U attaches to at most one site of U, by applying this same argument to its two putative contacts. Any simple path in H with both ends in U lies in U.

Hereafter \(H=G-S\), with S padded to at least three vertices when applying the next argument. Call an attachment site h active if an off-U component W attached there has an F edge internally or from h to W. Then
\[
               \#\{\text{distinct active sites}\}
                             =O(1+\nu+|S|).                    \tag{3}
\]
Only distinct sites are counted, irrespective of the number of components there.

**Two different exits through one designation.** Fix one such W and one witness edge f. For any \(z\in S\) there is a path from h to some site of \(S-\{z\}\) through f, with interior in W. To see this, keep W with its incidences to h and \(S-\{z\}\), identify the latter labels to t, and add ht. Suppress parallel edges to t. There are at least two different S neighbors of W, since otherwise h and at most one other site separate W, with a surviving site of S outside. The auxiliary graph stays connected on deleting h or t. On deleting a site w of W every remaining piece of W reaches h or t, since \(G-\{w,z\}\) is connected. Thus the auxiliary graph is 2-connected. A cycle through ht and f gives the required passage after choosing the actual last incidence. This is one route to one real label. In particular each chosen W gives a choice of at least two different last labels. The conclusion also holds for a singleton W with a designated edge to h.

Apply Gallai in U to the set of active sites. For each of t disjoint paths between them use a chosen W at each end. Extend the path to S via the two witnessed edges, choosing **different** final labels, possible by the two-exit assertion. The resulting paths have mutually disjoint interiors off S and at least two designated edges each. The multigraph of their label pairs has at most \(|S|\) bridges. In a uniform even subset, nonbridges are present with probability one half. Every simple circuit of that multigraph, including a parallel pair, lifts to a simple cycle with at least four designations. The lifts in each decomposition are edge-disjoint by privacy and the nonempty interiors. Thus \(t\le |S|+\nu\). A cut of at most 2t sites separates all remaining active sites in U, hence also in \(G-S\) by the last core property. Each remaining active site still has its witness F edge in its component because the cut was taken in U and the witness was in W or ran from the surviving site into W. Now (1) gives (3).

### A small vertex cut in place of deleting whole paths

Let A be the vertex set of any collection of p disjoint simple paths of G. There is a set D with
\[
           |D|=O(1+p+\nu),\qquad
 \text{no component of }G-D\text{ both meets A and contains an F edge}.    \tag{4}
\]
Indeed, [the ear estimate](path_packing.md#4-a-useful-extension-to-disjoint-ears) bounds a disjoint family of F-bearing A-paths by \(O(p+\nu)\), even for one-edge paths inside A. Use the marked transversal to hit all of them by S and pad S to three. Form U for the surviving A sites in \(G-S\). It has no F edge, since such an edge lies on a surviving A-path, still avoiding every removed site. Add to S the sites in (3). Any component still meeting A now has no designated edge. This proves (4). In particular a cut counting each contracted path only once can be converted to a small vertex cut for questions involving a surviving F edge. Simply deleting all vertices of that path would give no such bound.

## 3. The induction

Let \(p_k\) be the maximum number of vertex-disjoint paths with at least k F edges each. Trim such paths to exactly k when used. We prove
\[
                   p_k=O(1+\nu+p_{k+1})\qquad(k\ge1).          \tag{5}
\]
The constant is uniform in k. By [path packing (1)](path_packing.md#1-result), \(p_{20000}=O(\nu)\). Iterating finitely many times to \(p_1\), the matching number of F, will give (2).

**First pair the paths.** Fix a maximum family of \(p_k\) trimmed paths. Contract them individually to terminal sites for a Gallai test in G. Let t be the maximum number of disjoint paths between different such terminals, internally missing all of them. We claim
\[
                         p_k=O(1+\nu+t).                       \tag{6}
\]
Take a transversal of at most 2t in the contraction. Keep its ordinary vertices and apply (4) to the list of paths whose terminal was hit. Let D be the union of these two vertex sets. Its size is \(O(1+\nu+t)\). Drop all original paths meeting D or whose terminal was hit. Every remaining path has an F edge. Thus its component in \(G-D\) avoids **every** path whose terminal was hit, by (4). Two remaining paths cannot be in the same component. A connection would give a connection in the contracted graph avoiding the transversal, and hence a path between consecutive surviving terminal visits there. By (1) the number of paths left is \(O(1+|D|+\nu)\), proving (6).

Lift the t disjoint connections. For each i name one end path \(P_i\), the other \(T_i\), and its connection \(L_i\). Thus the full sets \(P_i\cup L_i\cup T_i\) are pairwise vertex-disjoint. Interiors of the \(L_i\) avoid the original paths. If k is odd, at either end one side from the contact has at least \(\lceil k/2\rceil\) designations. Joining these two sides gives at least \(k+1\) on each of t disjoint paths, proving (5).

**Now let \(k=2l\).** Contract only the target paths \(T_i\) to distinct terminals. Look for disjoint paths between different terminals using at least one F edge **outside** the target paths. Again the interior of each connecting path must miss every terminal. A packing has size at most \(p_{k+1}\), since one can append a side with at least l designations in each target, simultaneously on the disjoint targets. Use the marked transversal. Take its ordinary vertices, apply (4) to the hit target paths and add that cut as well. Pad to at least three sites. Call the resulting set S. It has size
\[
                           |S|=O(1+\nu+p_{k+1}).
\]
Use as A **all surviving sites on all target paths**, including fragments of targets meeting S. In \(G-S\), any A-path through an F edge between different original targets would avoid all hit target paths by (4). Its projection would contradict the transversal. Therefore no such path exists. No extension *after* deleting S is needed to prove that transversal.

Discard indices whose three-part set meets S, costing at most \(|S|\). For the remaining i, the component \(W_i\) of \(G-S-A\) containing \(P_i\) has a contact on \(T_i\) via \(L_i\). Take the core U for A in \(G-S\).

* If an F edge of \(P_i\) lies in U, it is on an A-path whose two ends lie on one target. In fact **all contacts** of \(W_i\) on A then lie on that target. Otherwise take a path from a different target through \(W_i\) to its first hit of the open part of this A-path. Continuing toward the end that keeps the F edge gives a forbidden connection between different targets. Thus this unique target is \(T_i\). In particular all components \(W_i\) in this case are different for different surviving i.
* For each such i, number \(T_i\) by the designation count from its first site. If a contact has coordinate different from l, join it through \(W_i\) to a first hit of \(P_i\). The longer sides in designation count on \(T_i,P_i\) now contribute at least \(l+1,l\). If all contacts have coordinate l, replace the portion between the two A-path contacts on \(T_i\) by that A-path. It gains at least one designation and loses none. Both constructions give a simple path with at least \(k+1\) F edges inside \(W_i\cup T_i\). These paths are disjoint for the different such i. Hence at most \(p_{k+1}\) indices occur here.
* At each other index choose any F edge on \(P_i\). It is off U or joins a site of U to an off-U component. The connection along \(P_i\cup L_i\) to the target must meet an active attachment site of U, by the one-joint property. These sites are different for the different indices since the original three-part sets are disjoint. By (3) this costs \(O(1+\nu+|S|)\) indices.

This bounds t by \(O(1+\nu+p_{k+1})\), proving (5) and the theorem.

## 4. Consequences for incidence concentration

An arbitrary maximal matching in F supplies a cover by its endpoints. Another useful form is the following. For any vertex weights \(\alpha_v\ge0\) such that \(\alpha_u+\alpha_v\ge1\) on every F edge, the vertices of weight at least \(1/2\) cover F. Conversely (2) exhibits a binary cover at the stated cost without solving for weights. Neither statement bounds the number of F edges incident to a high vertex.

There is an additional *physical layout* consequence even in that high-degree case. By (4), for any one path (or p disjoint paths) in the 3-connected graph there is a cut of size \(O(1+p+\nu)\) outside of which every component meeting those paths is free of F edges. The bound is on cut vertices, not on their degrees. The [price calculation](layers.md) explains when the true toll bounds \(\nu\).

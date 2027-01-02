# Operation Chokepoint — what a failed packing blocks physically

Let H be the 2-connected minimum, of order n. The first argument is finite in any simple 2-connected graph and uses an actual binary basis \({\cal B}\) consisting of simple cycles. Costs count edges. Write
\[
       W_{1+t}=\sum_{C\in{\cal B}} |C|^{1+t}.
\]
No minimum-order test or bound on maximum degree is needed until §3.

Use [the broad contact list](JointMatching.md) at radius R. Let \(A,S,B\) be any physical separation, \(D_A\subseteq A,D_B\subseteq B,\ T\subseteq S\) any triple cover, so every short cycle containing sites of \(A'=A-D_A\) and \(B'=B-D_B\) avoids \(U=S-T\). Write \(D=D_A\cup D_B,\ W=S\cup D,\ h=|S|\). A maximal j-packing gives \(|D|=2j,\, |T|\le j/K\). No excluded endpoint was physically deleted in defining this obstruction.

## 1. From forbidden triples to a real small cut

**Theorem 1.** For any \(t\ge1\) there is \(Y\subseteq U\) with
\[
 |Y|\le R^{-1}\big(2|E(H[W])|+|U|\big)^{1-1/t}W_{1+t}^{1/t}   \tag{1}
\]
such that **no path from \(A'\) to \(B'\) has every internal vertex in \(U-Y\)**. Thus \(H-(D\cup T\cup Y)\) has no connection between the two surviving shores. This is a statement about all paths, with no bound on their lengths. It uses the triple obstruction at the original R.

At a site v make a graph on the individual incident physical edges, joining the two used there by any basis cycle through v and giving that transition weight equal to the cycle length. This graph is connected. Otherwise the parity on one component of its edges-as-sites is zero on every basis cycle, yet two incident edges from different parts lie on one simple cycle by connectivity of \(H-v\). A binary sum is used only for this connectivity check.

For each \(v\in U\) color an incident edge red or blue when its other end is in \(A'\) or \(B'\), respectively. Edges into W are grey. Identify the red names to one source and the blue names to one sink, keeping all grey names literal. Choose a spanning tree of that local quotient. Each selected transition retains its original cycle and actual pair of edges. The total number of chosen transitions is at most
\[
                         2|E(H[W])|+|U|,
\]
since a star with g grey incidences has at most \(g+2\) names after quotient. Take their union, sharing the global source and sink and sharing the physical grey-edge names. The same basis cycle pays at most once per vertex it contains. Thus the summed weight of this union, keeping parallel records if necessary, is at most the numerator of (1) by Hölder. In particular the cost does not multiply a high degree at the source, sink or any repeated contact.

Every simple source-to-sink path in this union has total price **greater than R**. Its successive transitions are real basis cycles that overlap on an actual grey edge. The first contains a physical edge from \(A'\) to U and the last an edge from U to \(B'\). No internal step joins unrelated red incidences or unrelated blue incidences, since an internal vertex of a simple path is neither the source nor sink. A union of 2-connected subgraphs successively overlapping in an edge is 2-connected by deletion of a vertex. It contains one simple cycle through those first and last edges (subdivide them and use two disjoint arcs). Its price is at most the sum of the chosen prices. This would be a forbidden triple if the sum were at most R. The proof does **not** need to retain every intermediate vertex on the final cycle.

Truncate distances from the source at R, assigning R to unreachable vertices. Some threshold strictly between zero and R is crossed by at most the sum of weights divided by R transitions, by averaging their intervals. Avoid all endpoint values. Delete from U the physical centers of the crossed transitions, paying each once. A physical \(A',B'\) path with internal vertices in \(U-Y\) would give a walk from source to sink by the connected local trees at those vertices. This proves (1). To infer the last separation claim take consecutive opposite-shore visits on a proposed surviving path. Its intervening vertices would all be in \(U-Y\).

**Refinements.** Only transitions on stars in U are used. In the numerator replace the edge term by the actual number of grey incidences there, and the moment by \(\sum_{C\in{\cal B}}|V(C)\cap U|\,|C|^t\). One may also assign minimum thresholds separately to different connected components of the grey transition graph. If the packing uses first exits from A alone, the argument remains valid starting with **the actual red edge**. The realized cycle has the chosen unsaturated contact immediately after its unused A site. The proof needs exclusion for *all* choices of first contact from A, not one arbitrarily selected contact per pair.

## 2. How many contacts can be shielded by excluded endpoints?

There is a further restriction. With the same hypotheses, take centers in \(U\cup D\) and now give edges to \(A',B'\) their red and blue colors only at the **end outside** these sets. Keep all other incidences grey, as before. Seek walks starting at an edge from \(A'\) to U and ending at any edge from \(U\cup D\) to \(B'\). An interior visit to another red or blue name is inappropriate if a red edge from D could be substituted for the initial edge. Thus the proof of §1 does not automatically extend to arbitrary centers in D. In particular a physical path with used endpoints internally might require a cycle through three prescribed edges. A theta graph prevents that inference.

There is an exact stronger conclusion when **every** physical cycle is allowed. If both unused shores are nonempty, every unsaturated v satisfies
\[
                           N_H(v)\subseteq S\cup D .             \tag{2}
\]
Indeed for an edge from v to an unused A site choose any unused B site. They lie on a common cycle by 2-connectivity. The edge supplies a first contact from A. The symmetric direction requires first contacts from either end or the broad list. Thus \(\sum_{v\in U}\deg_H v\le2|E(H[W])|\). In particular for a maximal packing the number of unsaturated vertices of degree above D' is at most \(2|E(H[W])|/D'\), with no independent choice of an endpoint per incidence.

At any radius one can still bound the number of unsaturated vertices with **unused neighbors on both sides** by (1), since a path of length two must meet Y. With the maximum basis length l, each such site must have more than \(R/l-1\) grey incidences. A red-to-blue path in its local tree has at most g+1 transitions. This is local information even when the underlying star has enormous degree.

## 3. The exponent cost at a minimum

Use M/expander_basis_moment.md under the exact guarded path and cycle quotient inputs in [DependencyMap](DependencyMap.md). Put \(p=1/(1-\delta)>1,\ q=1+p\). For every **fixed** \(1<t<p\) a minimum-length basis has \(W_{1+t}=O_t(n)\). No endpoint moment is used. Since a proper induced subgraph of H is 2-degenerate and H has at most \(2n\) edges, (1) becomes
\[
                       |Y|\ll_t n^{1/t}(h+2j)^{1-1/t}/R .       \tag{3}
\]
If \(h+j=O(n^\omega)\), the exponent is \(1-r-(1-1/t)(1-\omega)\). At \(R=\lceil n^{1/2-\delta/16}\rceil\), with \(\xi=1/2+\delta/16\), the regime \(h,j\le O(n^\xi)\) allows \(1-1/t=\delta/2\), giving
\[
                        |Y|\ll n^{1/2-3\delta/16+\delta^2/32}.
\]
This is a strict power below a square root. The guard on h is justified by E at a minimum balanced separator, or by restricting attention to the nonwinning case. At all radii (3) only charges the **unsaturated** part. It is not an upper bound on all of S. This distinction is decisive when \(T=S\).

For example let the two original shores have sizes at most \(2n/3\) and \(h\le n/12\). Such grouping is possible for a minimum half-balanced cut by taking an item of size at least \(n/3\) if present, or accumulating smaller items to first reach \(n/3\). Write \(\sigma_{3/4}\) for the least cost to leave components of size at most \(3n/4\). Then
\[
                        \sigma_{3/4}\le 2j+j/K+|Y| .             \tag{4}
\]
Every component after the deletion is contained in one original shore enlarged by S. This identifies the order of the error in replacing a triple cover by a true separator. Using a lower bound on \(\sigma_{3/4}\) here would require a separate proof.

## 4. A physical demand bound with no premise about eligibility

Let \(\lambda\) be the maximum number of vertex-disjoint A,B paths with endpoints in A and B respectively, equivalently the least cost to separate them allowing endpoint deletions. Without a given triple cover take those paths and trim them to interiors in S. For each such path connect its consecutive edges at its interior vertices in the **uncontracted** basis star trees. The union of the cycles used on the path yields a simple cycle through its first and last edges. These two endpoints and its first contact are eligible if the total cost is at most R. The paths have disjoint internal sites. Since each basis cycle was billed at most once per site,
\[
             p_1\ \ge\ \lambda-\frac{1}{R}\sum_{C\in{\cal B}}|C|^2 .  \tag{5}
\]
Here \(p_1\) denotes the optimal packing with contact load one. The same argument at an upper degree bound \(\Delta\) gives a loss at most \(R^{-1}(\Delta h)^{1-1/t}W_{1+t}^{1/t}\). A degree cap is unnecessary in (3). These statements are about physically witnessed assignments, with no demand that all selected cycles be disjoint.

The new obstruction is explicit. If \(j=o(n^\xi)\) then many surviving demands have cycles entirely avoiding U, and after deleting the few Y sites **all** residual physical paths between unused shores must use T or the excluded endpoints. This sharpens a statement about the chosen cycles. It leaves open the concentration at T itself, which could consist of just two vertices. No ceiling follows yet.

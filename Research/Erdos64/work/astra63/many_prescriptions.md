# Shortening through many simultaneous marks by at most four ears

31 December 2026 UTC. [Two prescriptions](two_prescriptions.md) gave a short common cycle. Here we get **small edits with a growing number of prescriptions**, including on cycles in graphs with cutvertices. The main change from [the physical mesh](physical_mesh.md) is to charge the whole of each pair of channels by an intrinsic distance test. Concentrated contacts now go on a cut cover. There is no need for a tour through the ends of the remaining intervals.

## 1. Statement

Let G be finite, simple, dyadic-free, of order \(n\le2N\), with N the least one-defect order (infinity allowed). For any fixed \(0<\epsilon\le1\), assume G has at most \(O(n^{1-\epsilon})\) sites of degree below three. Delete any \(O(n^{1-\epsilon})\) vertices and edges, obtaining F. There is a fixed \(\beta>0\) such that the following holds for all sufficiently large n. Set
\[
        g=\lceil n^{1-\beta}\rceil,\qquad r=\lceil\sqrt n\rceil,\qquad L=\lceil n^{1-5\beta}\rceil.
\]

Take **any simple cycle C** in F of length \(m\ge g\), with any \(O(n^\beta)\) prescribed vertices and edges of C. Then there is a strictly shorter simple cycle in F, containing all these marks, obtained by dropping fewer than g original edges in at most four intervals, inserting at most four proper C-ears of length at most L, and retaining the other edges (possibly reversing sections). The ears have mutually disjoint interiors. At most one of them is longer than r. They need not be adjustable independently. The theorem holds for any chosen marks on the initial cycle. Their cyclic order is not prescribed.

Consequently, for any such list of simultaneous marks lying on a common cycle, the gaps in the common cycle lengths **including the initial gap from zero** are at most g. In particular one common cycle has length below g. This is an order-scale saving with an unevaluated exponent. The two-mark estimate still has a more local dependence on the separation of the marks.

One may also use a simple path of length at least g in F between prescribed ends in place of C **provided all its sites have pairwise G-distance \(O(n^{1-\epsilon'})\)** for a fixed \(\epsilon'>0\). The exponent \(\beta\) may then also depend on \(\epsilon'\). This applies in particular at either actual order minimum or in a 2-connected G by the [diameter](biconnected_diameter.md) and [minimum](polynomial_three_paths.md) results. Use a formal closing link when judging whether the edit gives one route, and preserve both ends and this link. No numerical dyadic test uses the formal link. More generally one can connect disjoint paths by formal links into one ring, protecting every path end within the same total mark budget, if the distance and mark hypotheses apply. After erasing those links the prescribed end set is preserved, with the pairing free. This last assertion concerns one edit. Iteration needs the distance hypothesis to persist.

## 2. Two distance observations

Delete the indicated edges first. This new graph \(G_0\) has \(z=O(n^{1-\epsilon})\) low sites. For the cycle case there is some \(\lambda>0\) with
\[
            d_{G_0}(x,x')\ll n^{1-\lambda}
              \quad(x,x'\in C).
\]
Indeed take the 2-connected block B of \(G_0\) containing C. At most \(z+O(1)\) sites are bivalent in B. Each such site full in \(G_0\) has an attached component outside B, with just that site as contact. These components are disjoint. If it contains no low site, then together with the contact if there are at least two incidences to it, or on its own for one incidence, it is a one-defect comparison. Thus each such component has at least \(N-1\) sites, allowing only a bounded number. Now apply [two-connected diameter](biconnected_diameter.md) with \(n\le2N\). For the path variant use [the excursion bound](excursion_cover.md) from G to \(G_0\), since the ends of each tested distance are still connected along the path.

For any **connected induced** K in F whose cut in F is covered by k sites (on either side), and \(x,x'\in C\cap K\), we have
\[
            d_K(x,x')\ll n^{1-\rho}+(k n^2)^{1/3}                 \tag{1}
\]
with \(0<\rho\le\min(\epsilon,\lambda,1/4)/3\). Here and below C may also denote the formally closed path or paths. Take a shortest x,x' path in \(G_0\). In \(G_0\) induce on K, the outside cut-cover sites, the vertices deleted to get F, and all sites of this shortest path, and take the component of K. At most \(O(z+k+n^{1-\epsilon}+n^{1-\lambda})\) sites there are low. Every K site outside the cover that was full has all its old neighbors. Delete everything outside K in this component, at most \(O(k+n^{1-\epsilon}+n^{1-\lambda})\) sites. The [excursion estimate](excursion_cover.md) proves (1), including when the cover has sites of very high degree. The whole comparison still has order at most \(2N\).

Fix
\[
             \gamma=\min(\rho,1/10),\qquad \beta=\gamma/40.
\]
Implicit constants in the hypotheses affect the starting order. The statement for several formal links needs the distance bound only within each path, since K is tested on the ends of a single interval at a time.

## 3. Which contacts can interact

Suppose the required shortening does not exist. Protect the prescribed sites, both ends of every prescribed edge, and both ends of any formal link, in a set Z. Cut the remaining sites of C into consecutive bins of at most \(\lfloor g/100\rfloor\) sites each, using maximal unprotected runs and splitting them greedily. For a ring without marks choose any initial cut. There are \(k_0=O(n^\beta)\) bins. A gap **within** any bin may be dropped with no loss of marks.

A proper ear uses no ring edge and has no internal ring visit. Use these rules.

1. A proper ear of length at most L with tips in the same bin costs at least their separation. Otherwise substitute it.
2. Orient any two different bins in opposite senses around C. If two proper rungs between them have strictly inverted tip orders, and their combined cost is at most L with at most one cost above r, the sum of the two within-bin gaps is at most their combined cost. For internally disjoint rungs, use both to rejoin the two remaining portions of C into one ring. The four tips interlace in C order. For intersecting rungs use the two walks joining like-bin ends through one meeting. Their costs sum to the total cost and each dominates its own gap by rule 1 after removing loops.
3. Between two bins use **all** proper rungs of cost at most r. Call these links. For a fixed source bin I and a target J, a witness consists of two links with sources more than \(20r\) apart and different targets. Two witnesses towards different targets J and K cannot occur with both sources of the J witness more than \(20r\) earlier than both sources of the K witness, if J precedes K in cyclic order after I. Indeed all four links have private open parts by rule 1, and within each witness the arrivals run in reverse cyclic order by rule 2. In the ring order
\[
          x_1,x_2,y_1,y_2,a_1,a_2,b_1,b_2
\]
write the links as \(x_1a_2,x_2a_1,y_1b_2,y_2b_1\). After dropping only the four within-pair gaps follow
\[
           x_1,a_2,b_1,y_2,a_1,x_2,y_1,b_2,x_1.
\]
This [four-jump move](four_jump_interval.md) is one ring, drops fewer than g edges and saves strictly. Every marked site is retained. In the path case erasing the formal link recovers a simple path, irrespective of reversal.

## 4. Intervals with just one opposite partner

Use only the first part of [the earlier partition §3](quantitative_strip_partition.md#3-a-finite-list-of-centers-and-ordered-rectangles). For each ordered bin pair I,J, any link family without a witness can be covered on the ring by at most \(80r+2\) sites. Either all sources are within \(40r\) of one source, or two farther apart have the same target and every other source must also use that target. Add this cover to H, initially Z, if there is no witness. Otherwise let
\[
 l_{IJ}=\min_{\text{witnesses}}\max(x_1,x_2),\qquad
 u_{IJ}=\max_{\text{witnesses}}\min(x_1,x_2)
\]
in source coordinates. Add the covers for the witness-free families with sources strictly before l or strictly after u. Add the sites within \(50r\) in I of l and u. Do this for both directions, so \(|H|=O(k_0^2r+|Z|)\).

Every link neither of whose tips belongs to H has its source in
\[
                   X_{IJ}=(l_{IJ}+50r,u_{IJ}-50r)
\]
and its target in \(X_{JI}\), using just the actual bin sites in these open intervals. Use empty intervals when undefined. For fixed I these X intervals are disjoint. Otherwise a common point gives a witness wholly before it for the earlier target bin in cyclic order and a witness wholly after it for the later target, with more than \(20r\) separation. This violates rule 3.

For each unordered bin pair take its two intervals as partners, allowing one to be empty. Split the remaining parts of each bin into maximal intervals and use each with an empty partner. There are \(O(k_0^2+k_0)\) pairs covering all unprotected sites. Leave all H sites in place, even inside intervals. For each such pair X,Y, a link from a site in X outside H can only go to Y or to H, and conversely.

## 5. The intrinsic test on a whole pair

Consider a nonempty X and its partner Y. Measure distance from sites of \(X\cup Y\) outside H and more than r along their interval from both ends, leaving C and staying off C. Choose \(1\le j\le r-1\) with \(O(n/r)\) off-ring sites at distance j by averaging, allowing an empty level. Induce K on both intervals and all the off-ring sites reached through j. Its cut in F is covered by
\[
               k=O(|H|+r+n/r)=O(n^{1/2+2\beta})
\]
sites. Take H, the two end margins of each interval, and the last level. Indeed a departure from a permitted source reaching C outside the pair by at most r steps of a proper ear must end in H. Otherwise an arrival in the same bin violates rule 1 by the margin, and one in another bin violates §4. This also covers direct edges. Off-ring edges going farther than the last level are covered there. No induced component of K has a larger cut cost. By (1) each component has distance \(O(n^{1-\gamma})\) between sites on the same interval X or Y in that component. When both partners are nonempty each lies more than \(50r\) inside its bin, so a path from X to Y with no internal ring visit cannot be a ring edge.

Let p be the maximum number of mutually vertex-disjoint X,Y paths in K, counting tips in disjointness. It is zero if Y is empty.

* If \(p<n^{1-2\gamma/5}\), choose a vertex separator S of size p allowing ends, by Menger. In \(K-S\) take all components meeting \(X-S\), restore all X sites and induce D. This connected graph meets C just in X and its cut is covered by the preceding cover and S. Indeed restored sites of S cover their own additional incidences. By (1) the ends of X have D-distance \(O(n^{1-2\gamma/15})=o(L)\). A shortest such path splits at visits to X into pieces each costing at least its index displacement, by rule 1. Thus \(|X|=O(1+n^{1-2\gamma/15})\).
* If \(p\ge n^{1-2\gamma/5}\), trim those paths to proper rungs and keep ones of length at most \(Q=\lceil n^{\gamma/2}\rceil\). At most \(n/Q=o(p)\) are lost. The two intervals are in one component. Give each site of X or Y rank equal to the number of retained tips at or before it in the orientation of rule 2. On a shortest K-path between the ends of X, of length \(O(n^{1-\gamma})\), split at successive ring sites. Same-interval pieces change rank by at most their length by rule 1. A rung of length t on this path changes rank by at most \(t+Q+2\). Indeed if its X end has higher rank by d, at least d retained rungs go from at or before that X end to strictly after the Y end. Allow at most one tie at X. All the others invert it, so their distinct X tips are within \(t+Q\) by rule 2 since \(t+Q<L\) and \(Q<r\). Exchange X,Y for the other sign. Hence the total change is \(O((Q+3)n^{1-\gamma})=o(p)\). But between the ends of X the rank change is at least \(p-o(p)-1\). This is impossible.

Summing the sparse bound over both sides of every pair gives
\[
         m\ll |Z|+n^{2\beta}n^{1-2\gamma/15}=o(g)
\]
since \(3\beta<2\gamma/15\). This proves the result.

Two separate reviews checked the diameter transfer, contacts, edits and rank test. The [local checks](check_many_prescriptions.txt) concern the cut, contacts and edits. They do not evaluate the diameter constants or formally verify the asymptotic dependencies. The theorem still leaves the possibility that every dyadic in range lies in a small gap. The four ears can belong to one indivisible edit.

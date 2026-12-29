# A weighted diameter theorem with exceptional regions

29 December 2026 UTC. Use integral or real gap prices and real traversal references. This version of the diameter argument uses **total reference** for the tuning radius. The [regular-site reduction](relative_trail_radius.md) gives that property from a first-moment bound on two physical rail orders. The present theorem still contains the largest gap. It permits exceptional sites to be charged by the cost of a few connected regions.

## Statement

Let \(H\) be a finite connected loopless even multigraph of maximum degree four, with at least one edge. Keep edge identities. Every gap edge \(e\) has weight \(w_e\ge100\). Give each possible passage at a vertex a nonnegative reference charge at most 21, depending only on its unordered pair of incident edges. Any two complementary passages at a site can be used simultaneously. Add the charges separately, including at a double visit. A trail reference is the sum of its edge weights and charges of its passages, with no turns at the two ends of an open trail.

Assume there is a \(K\ge2\) such that **no** nonempty closed trail of reference \(F\) has a power of two of size at least four within \(F/K\) of \(F\). All references on all specified tours must satisfy this exclusion. In particular this hypothesis is valid in the appropriately scaled retained graph of the regular-site reduction. Let
\[
                      S=\sum_e w_e,\qquad D=\max_e w_e.
\]

Suppose every nonempty proper vertex set disjoint from a specified exception set \(B\) has at least four edges leaving it. Cover \(B\) by \(t\) connected subgraphs of \(H\) of total gap bill \(X\), allowing isolated vertices as covering subgraphs. One can use a union of trails, counting the price of each trail. Then
\[
         \boxed{\quad S\le O(K^3X)+(t+1)D\,2^{O(\log_2^{3.1}(2K))}.\quad}       \tag{1}
\]
For individual exceptional sites use \(X=0,\ t=|B|\). For two edge-disjoint Hamiltonian paths with common endpoints one can take these two endpoints as the only exceptions.

## A geodesic carrying a large part of the bill

Let \(d\) denote the diameter for edge weights alone. We first prove
\[
                           S=O(K^2(d+D)).                           \tag{2}
\]
Take a shortest-path tree in that metric, and grow it in connected prefixes. Continue after the full tree by adding every remaining edge in any order. Every nonempty prefix \(A\) has diameter at most \(2d\) within the prefix.

After deleting the **edges** of a prefix \(A\), take any shortest path \(Q\) in a remaining component, measured by edge weight. Its price is \(O(K(d+D))\). Indeed from every position \(z\) of \(Q\), go in \(H\) to a first vertex of \(A\) at cost at most \(d\), and truncate at the last visit \(z'\) to \(Q\). Before the hit of \(A\) all edges were outside \(A\), so the segment of \(Q\) from \(z\) to \(z'\) costs at most \(d\) by shortestness. Two such exits can be joined in \(A\), then loops erased, giving a connector between the adjusted positions avoiding every edge of \(Q\) at cost at most \(4d\). Visits to other sites of \(Q\) are allowed.

If \(Q\) is too expensive, take the largest power at most its open reference. From the start stop at the first position whose cumulative reference reaches that power, overshooting by at most \(2D\). Adjust the two ends of this segment to exits and close as just described. The positions remain distinct for a sufficiently long segment. This gives one closed trail. Original interior turns remain unchanged, even at additional intersections with the connector. The reference differs from the power by \(O(d+D)\), accounting for both end displacements, the added connector and their turn charges. The radius forces the power, a contradiction.

For each prefix let \(f(A)\) be the minimum reference of a single Euler tour containing the prefix edges, with \(f(\varnothing)=0\). A candidate always exists by evenness of \(H\). As in [the bridge test](shallow_tree.md#every-bridge-is-already-compulsory), a newly added edge whose ends have become disconnected after removing the enlarged prefix was already compulsory. Indeed it was a bridge after deletion of the old prefix, so it could not belong to the even complement of a candidate there. Otherwise this edge plus a residual shortest path gives a circuit of gap bill \(O(K(d+D))\) avoiding the old prefix. Toggle it on a minimizing old support if the new edge is absent. Keep the component with the enlarged prefix. The [single-tour argument](flexible_cost.md#a-compulsory-support-calculation) changes \(O(1)\) passages per vertex on the circuit in total. Specifically, keep old pairings off the circuit, then join the resulting circuits at shared sites. Each initial circuit touches a changed site, so their number is at most twice the number of vertices on the added circuit. Thus \(f\) increases by at most \(O(K(d+D))\). This also handles the first step by taking just that circuit. Since \(f\) ends at least \(S\), crossing the largest power at most \(S\) proves (2).

Assume (1) fails with both ratios \(S/(K^3X)\) and
\[
          \log_2(S/((t+1)D))/\log_2^{3.1}(2K)
\]
unbounded on a common sequence, tending to infinity. Use infinity for the first if \(X=0\). Such a sequence follows by letting both putative constants in (1) increase. We can take \(K\to\infty\), enlarging it sufficiently slowly on a bounded subsequence if necessary. By (2), a shortest reference walk between sites at weighted distance \(d\) has reference
\[
                            M\gtrsim S/K^2.
\]
Call it \(P\). It is simple since repeated vertices can be eliminated at a saving, as in [geodesic contacts](GeodesicContacts.md#geodesics-in-the-compressed-graph).

## The contact count in price coordinates

Use positions on \(P\) given by cumulative reference upon arrival, starting at zero and ending at \(M\). Consecutive positions differ by at most \(2D\). Removing the edges of \(P\) leaves one component with two odd vertices and all other components even. Fix an open Euler trail in the first and one Euler tour in each nontrivial other component. Write \(w_i\) for their references, with \(\sum_i w_i\le2S\). Call a site of \(P\) in a component a contact. The span between any two of its contacts in the price coordinates is at most \(w_i+100\le2w_i\). Indeed the intervening portion of the trail or tour can replace that part of the shortest path, with endpoint allowances at most 100. Repeated vertices on the replacement walk present no problem. Include the two ends of \(P\) among the exceptions by two further singleton covers.

Write \(\lambda=\log_2 K,\ V=2^{\lceil\lambda^{2.02}\rceil}\). For any dyadic \(R\ge D\), partition the coordinate range into intervals of length \(R\). Components with \(w_i>VR\) together touch, counting repetitions, at most
\[
                       O_c(S/(R K^c))                              \tag{3}
\]
intervals for every fixed \(c>0\).

For one component omit at most a constant number of endpoints or the site at which its tour was opened. Take one contact per every third occupied bin. Distinct selected contacts are separated on \(P\) by at least \(2R\), and along the other trail by at least \(R\) by shortestness with the 100 allowance. Put \(x,y\) equal to the respective cumulative arrival coordinates divided by \(R\). Then \(|\Delta x|\le|\Delta y|+1\). Closing the two portions gives a single closed trail of reference within 100 of \(R(|\Delta x|+|\Delta y|)\), by the same endpoint comparison. All edges are distinct and every visit at a repeated vertex has its own turn.

For \(|\Delta x|\ge8K\), a dyadic within \(|\Delta x|/(8K)\) of the scaled metric sum would therefore give a true forbidden target after multiplication by \(R\). Apply [the coarse cube estimate](contact_cube.md) with \(A=1\), \(8K\) for its tuning parameter and \(N\) the least power strictly larger than \(w_i/R\). If the selected count were at least \(N/K^c\), it would give \(\log_2 N=O_c(\lambda^2)\), contradicting \(N>V\). Bounded omitted counts are absorbed, and summing proves (3).

## Exceptional regions and aligned blocks

Take \(D_0\) the smallest power of two at least \(D\) and \(J=\lceil\lambda^{1.02}\rceil\). Put
\[
 r_j=D_0 V^{2j+1},\qquad R_j=Vr_j,\qquad
 g_j=2^{\lfloor(\log_2V)/2\rfloor}r_j
                         \qquad(0\le j\le J),
\]
and \(r_{J+1}=VR_J\). At level \(j\) use aligned half-open coordinate blocks of length \(R_j\). The central part of each excludes margins of length \(g_j\) at both ends. A block is clean if full and containing none of the following.

* A contact of a component of price above \(r_{j+1}\).
* A position in a covering subgraph or a contact of a component meeting such a subgraph. Include the two extra singleton covers of the ends of \(P\).

For the second condition, after excluding long components by the first, all positions from a given connected covering subgraph of bill \(X_\ell\) lie in a coordinate interval of length \(O(X_\ell+r_{j+1})\). Indeed join any two such positions in \(H\) by going to the covering subgraph through their respective components as necessary and crossing the covering subgraph. Use loop erasure and shortestness of \(P\). The cost is at most twice the gap bill on the walk plus bounded endpoint terms.

The total coordinate length lost to unclean blocks over all levels is
\[
 O\big((J+1)(S K^{-6}+X+(t+2)r_{J+1})\big)=o(M),
\]
by (3) and the contrary hypotheses since \(\log_2(r_{J+1}/D)=O(\lambda^{3.04})\). Doubled central margins cost \(O((J+1)M/\sqrt V)=o(M)\). Use a block only if clean and contained in the central parts, with **doubled** margins removed, of clean larger blocks at every coarser level. Call it admissible and let \(G_j\) be the union of the ordinary central parts of admissible blocks. The margins are aligned to all smaller block sizes. Thus \(|G_0|\ge M-o(M)\) by length. In addition every admissible level-\(j\) block, with a neighborhood of radius \(2r_{j+1}\), lies in \(G_{j+1}\) for \(j<J\).

## Charging spans instead of counting contacts

For each residual component having contacts take a fixed representative contact. Write \(S_j\) for the sum of \(w_i\) of components of price at most \(r_j\) whose representative lies in \(G_j\). Then
\[
                    M/3\le S_1\le\cdots\le S_J\le 2S.
\]
Here is the first inequality. Inside any admissible level-zero block at most one cut between consecutive positions on \(P\) in the block is uncovered by the spans of components meeting the block. Otherwise take all sites of \(P\) between two uncovered cuts and all the residual components meeting these sites. None of those components can meet \(P\) beyond either cut. The nonempty proper set misses all exceptions, and just the two cut edges of \(P\) leave it. This violates the cut condition. Interior sites of \(P\) in the block have residual degree two by the singleton cut condition.

Thus at least \(R_0-6D\) of the block in coordinate length is covered, allowing both end losses and the one missed edge. Each touched component has price at most \(r_1\). Its representative lies in \(G_1\) by the \(2r_1\) span bound. Adding coverage over these disjoint blocks counts each component for at most its full span, at most \(2w_i\). This proves the claim.

Since \(J/\lambda\to\infty\) and \(2S/S_1=O(K^2)\), choose \(1\le j<J\) with \(S_{j+1}-S_j=o(S_j)\). Write \(R=R_j,\ r=r_j,\ g=g_j\). Charge the short components counted by \(S_j\) to their representative positions, and let \(S_B\) be the charge of an admissible block \(B\) of this level. Every medium component of price above \(r\) meeting an admissible block is counted by \(S_{j+1}\), so their total cost is \(o(S_j)\). Other components meeting a block have price at most \(r\), although some need not have been charged. All such components are closed tours since the ends of \(P\) were excluded.

We use the following insertion rule. Given one closed trail containing a portion of \(P\), a closed tour of an unused residual component meeting that portion can be inserted at a contact. Join the two tours by changing the two passages there. Only the charges at that site change. Thus the reference increases by between \(w_i/2\) and \(2w_i\) since \(w_i\ge200\). Distinct residual components are vertex-disjoint. If the starting reference \(F\gg Kr\) with ratio tending to infinity, unused short tours of price at most \(r\) at such contacts must sum to at most \(2F\). Otherwise the increasing references cross a power at most \(2F\) in steps of at most \(2r\), smaller than the available radius.

If a medium component spans one or more whole admissible blocks, close its extreme contacts by one arc of its tour and their intervening path on \(P\). Its reference is at most \(4w_i\) by shortestness, and at least \(R/2\). All assigned short components in these blocks are insertable, so the blocks together have charge at most \(8w_i\). Removing all such blocks therefore costs \(o(S_j)\) charge. On remaining blocks each medium component touches at most two, the two partial overlaps. The blocks of charge less than \(R/10\) sum to at most \(M/10\). Thus some remaining block \(B\) satisfies
\[
            S_B\ge R/10,\qquad
        \sum_{\text{medium components touching }B} w_i=o(S_B).
\]

## Closing the weighted chain

At most one cut inside \(B\) is uncovered, by the same argument as at level zero. Choose a run with all cuts covered and at least \(S_B/2\) assigned charge. Since the run reaches at least one end of \(B\) and includes a central representative, it spans coordinate length at least \(g-2D\). Choose a minimum chain of component spans covering it, and let \(U_*\) be the sum of the chosen component bills. Use only components touching \(B\). Every chosen component is a closed tour and \(U_*\ge(g-2D)/2\gg Kr\).

Use the [three-strand construction](LargeDiameter.md#three-paths-through-the-chain) on this chain. Its hypotheses are exactly the strict overlap of consecutive spans and disjointness of nonconsecutive ones, from minimality and distinct contacts. It partitions the tours and the hull of the path into three edge-disjoint trails with common ends. Any two close, also on any consecutive subchain after restoring the two end overlaps if necessary. The hull gap bill is at most \(2U_*\) by the span bounds and at least \((g-2D)/2\).

If \(U_*<S_B/1000\), the unused assigned short tours in the run have total price at least \(S_B/2-U_*\). Attribute each to the strand using the path at its representative, which is not a contact of a chosen component. Attribute also the hull gap bill to the corresponding strands. Omit one strand losing at most two thirds of each amount, by minimizing the sum of the two lost fractions. The remaining two strands close at reference between \((g-2D)/6\) and \(10U_*\). The retained unused prices exceed \(20U_*\), impossible by insertion.

Otherwise choose two strands of greatest combined gap bill. As in the [cumulative layer calculation](LargeDiameter.md#two-ways-to-reach-the-target), their forward cumulative references before closing turns sum to at least \(U_*/3\), in increments at most \(10w_i\) at each layer. This counts turns after gaps and assigns a backward overlap to its preceding layer. Both path pieces of that layer lie in its span. Closing any consecutive range changes the corresponding difference by \(O(w_p+w_q)\) at its two end layers \(p,q\), since only end overlaps and boundedly many end turns change.

The increments from medium layers have total \(o(S_B)=o(U_*)\). In the cumulative interval of length \(F\ge U_*/3\), take a power \(P_*\in[F/4,F/2]\). Some \(z,z+P_*\) strictly inside the interval both lie inside short increments since the excluded translates have total length \(o(F)\). The subchain between those two layers closes at \(P_*+O(r)\). As \(P_*\gg Kr\), this violates the relative exclusion again. This proves (1).

The covers in (1) must be connected **inside the graph being tested**. An external path jumping between different even components is not a connected cover of any one component in the required sense.

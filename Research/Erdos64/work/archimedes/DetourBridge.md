# Broken Chain eliminates bounded detour across arbitrary physical label sets

**Conditional result.** For every fixed R, a connected open part of the true minimum in which every proper label-pair price ratio is at most R has two different labels at bounded proper distance, up to a linear charge for genuine lost stars. There is **no** dependence on the number of labels, their degrees, exterior distances, physical order or the largest price. In particular this conclusion applies even if no two labels can be joined through the exterior. The unbounded-arity step uses the geodesic construction of M/label_detour.md and the loss selection in M/radial_same_detour.md. The new input in place of an exterior is the connected estimate in §1.

We give two proof routes. BC-STRONG uses a one-block deletion and a guarded input D2. BC-RADIAL also suffices, by forcing bounded consecutive runs of bounded-price blocks and using actual smaller replacements. The second route adds a unit change input. BC-WEAK enters the second route via the [radial transfer](BridgeTheorems.md#1-what-follows-at-every-root). In particular the argument does not replace an initial BC-RADIAL assumption on one H by a claim about all its same-order rearrangements.

## 1. From 2-connected to connected, keeping actual lost stars

**D2 (import).** For every fixed \(\epsilon>0\) there is \(M_\epsilon\) independent of N such that for any 2-connected subgraph of H of order **strictly below N**, with t bivalent sites, between arbitrary distinct terminals the minimum and maximum simple path lengths satisfy
\[
                       d\le\epsilon p+M_\epsilon(1+t).
\]
This is the arbitrary-terminal form of [M/radial_uniform_detour.md §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance). Its uniform logical, local, gauge, stationary and price inputs are required. Taking the older unguarded finite-N absorption would be invalid. The proof here is also a standalone implication with D2 as an explicit hypothesis.

Call a site of an actual subgraph W **exposed** if it misses any H incidence or is the original defect. Count these sites once, including any deliberately omitted edge at either of its retained endpoints. Write z for an upper bound on the count. This is stronger accounting than counting degrees below three in W.

**Theorem 1.** Under D2 and BC-STRONG, for every fixed \(\epsilon>0\) there is \(C_\epsilon\) such that in **any connected** subgraph W of H, for any distinct terminals with extrema d,p,
\[
                          \boxed{d\le\epsilon p+C_\epsilon(1+z).}     \tag{1}
\]
Constants may depend on K. Theorem 2 below uses BC-RADIAL instead. We give the argument with a fixed \(R\ge1,\ p\le R d\), proving \(d\le C_R(1+z)\). For (1) take \(R=\max(1,1/\epsilon)\) and separate the case \(p>Rd\).

First suppose \(|W|<N\). In the block-site incidence tree take the unique route between the terminals. Every simple passage traverses its blocks in order with independent choices. In particular both extrema are the sums of the actual corresponding extrema over these blocks, with one for a bridge.

Mark both terminals and all exposed sites. A branch off the route attaching through a single joint must contain a mark away from that joint if it has any block there. Otherwise it would be a genuine nonempty part of H with no exit but one joint. For a block on the route, treat its two route sites as ports. An off-port site either has all its H incidences in that block and is full, or it can be charged to a mark there or strictly in an attached branch. A route joint with another incident block, a missing incidence, or an original defect has the same charge. These charges use disjoint parts of the incidence tree. Thus:

* At most \(O(1+z)\) nonbridge route blocks fail to have all off-port sites unmarked with their actual full stars there. Their total internal bivalent count is \(O(1+z)\), charging also two ports per such block.
* On removing these exceptional blocks and splitting at the exceptional joints we have \(O(1+z)\) clean strings. All open stars are present, there are no successive bridges, and both ports of each clean nonbridge term are bivalent inside it by strict comparison. A string can have a single block. The total bridge count is at most the number of clean nonbridge terms plus \(O(1+z)\).

For \(p\le R d\), use D2 with \(\epsilon_0=1/(8R)\) on the exceptional blocks and on each clean term. Choose \(J_0\ge 8R(3M_{\epsilon_0}+1)\). For \(p_i>J_0\), a clean term contributes \(d_i+1\le p_i/(4R)\). Charging the bridges as above and writing \(h_0\) for the number of clean terms with \(p_i\le J_0\) gives
\[
                d\le p/(4R)+(J_0+1)h_0+O_R(1+z).              \tag{2}
\]
Each string containing one such term has at most \(K+1+J_0\) terms. Indeed its true internal joining edges belong to a single ambient class, and its identifications are at most \(\min d_i\) by the [order-decreasing reallocation](BridgeTheorems.md#2-the-additional-force-of-bc-strong-off-balls). Hence \(h_0=O_{R,K}(1+z)\), proving the claim.

**Order equality.** At \(|W|=N\) take a shortest W path Q. If \(d\le2z+6\) there is nothing to prove. Otherwise each of the at least \(d-1-z>d/2\) full internal sites of Q needs an off-path neighbor, since a chord would shorten Q. Each off-path site sees at most three path sites by geodesicity. Thus there are at least \(d/6\) sites outside Q and hence at least \(N/9\) for \(d\ge6\). H has at most \(2N\) edges, since deleting each single vertex gives a 2-degenerate graph by strict order, and summing the bounds \(2(N-1)-3\) gives \((N-2)|E(H)|\le N(2N-5)\). Delete an off-Q site of H degree at most 36. Keep the component of Q. The minimum stays d, the maximum cannot rise and at most 36 new exposed sites arise. This gives strict order and proves (1) at equality, without a comparison with an unknown constant at N.

## 2. BC-RADIAL suffices without changing the ambient graph

**Theorem 2.** Under D2, BC-RADIAL and the ordinary unit-passage theorem at strict order (S/unit_passage.md), conclusion (1) holds. For this result no power path packing, quantitative cardinality bound, or uniform donor theorem is needed in addition to those inputs.

We first justify two finite facts.

1. Every ordinary nonbridge term of a clean string with \(p_i\le J\) has order at most \(V(J)=2\cdot4^{J-1}\). One can use M/radial_return.md §§1–2. In detail, an ordinary 2-connected graph with terminals x,y and maximum p has a tree of height at most p edges with every edge between comparable vertices, starting at x with only child y. Remove x and root the block incidence tree at y. In each block with parent site v choose, among the child sites whose descendants can reach a neighbor of x, a site u minimizing the greatest v,u price in that block. Such an exit exists by 2-connectivity. The sum of these selected prices on any block route from y is at most \(p-1\), by following the route on to a neighbor of x and taking longest passages through the actual exits. Use the same construction inductively in each nonbridge block with its chosen terminals, and the single edge on bridges. Attaching the resulting trees at parent sites and adding x above y gives the bound. After removing both ports, the open vertices have an ancestor forest of height at most \(p-1\) **vertices** and at most two exterior sites. For a descendant subtree T the deletion weight \(\sum_{u\notin T}|N_H(u)\cap T|/(\deg_H u-r_u+1)\) is at least one by minimality, where \(r_u=3\) except \(r_q=2\). Otherwise every retained site would keep its required degree. For the roots the summed weight is at most six, and for the children of any node it is at most the parent's weight plus three, hence at most four times its weight. The sum of site counts is at most \(2(4^{p-1}-1)\). This counts real vertices even at high ports.
2. For each fixed J there is a uniform bound \(L(J)\) on the number of consecutive clean terms of maximum at most J with **unit edge** joins between them. Take an actual interior site of a middle term in a run of l terms. A path to either run end must use at least \(\lfloor(l-1)/2\rfloor\) different joins before any possible outside shortcut. The ball at radius \(r=\lfloor l/4\rfloor\) is completed for large l and lies in the run. It has at most \(lV(J)\le4(r+1)V(J)\) vertices. BC-RADIAL at the single fixed multiplier \(4V(J)\) bounds l. No new layout is used.

Resume (2). If \(h_0=0\) we are done. Otherwise take an actual term counted there as donor, of order \(v\le V_0=V(J_0)\). By D2 choose one fixed \(J_1\ge J_0\) such that every clean term of price \(p_i>J_1\) has \(p_i\ge16V_0(d_i+1)\). For instance take D2 at \(1/(32V_0)\) and \(J_1\ge32V_0(3M_{1/(32V_0)}+1)\).

For every fixed integer \(B>J_1\) there are at most \(B+B^2\) positions with \(J_1<p_i\le B\) in **one** clean string. If more occur, select all such positions in that string. Their old menus sum to an interval up to a loss of at most \(B^2\) at either end. Indeed seed B unit pairs, then append every other menu by overlapping translates. All surrounding blocks and joins stay fixed. Replace each selected term i by \(\lfloor p_i/(2v)\rfloor\) fresh copies of the donor in series with ordinary edge joins. Their total order is at most \(p_i/2\), strictly smaller than the old term's. The new maximum is at most \(p_i/2\), and the new minimum is at least \(p_i/v-3\). Both ends therefore clear their old extrema by at least \(p_i/(4V_0)\ge1\). Summed clearance exceeds \(B^2\) on each side. All new prices lift on the old selected positions in aggregate. A crossing cycle using any selected position must use the entire string outside internal blocks, and all choices on that traversal are independent. If the string has only one term it cannot be the tested long list. Each new block is dyadic-free, its end degrees are unchanged, the open stars are full, and no new duplicated contact edge occurs. This contradicts vertex minimality. This is a fixed-cutoff version of the donor comparison of M/serial_neighborhood.md.

In any string counted by \(h_0\) the number of identifications is at most \(J_0\). Break at those and at every term of price above \(J_1\). The surviving consecutive runs have length at most \(L=L(J_1)\). Terms above B number at most \(p/B\) in total. Consequently
\[
                    h_0\le O_{R,B,L}(1+z)+ Lp/B.
\]
Choose \(B>4R(J_0+1)L\) **after** fixing L. In (2) the two price terms now cost at most \(d/2\). This proves the assertion, using the equality argument in §1 if necessary. In particular no circular dependence of a threshold on the price cap of the requested radial ball is used. The order of choices is \(R,J_0,V_0,J_1,L,B\).

**What this rules out physically.** In a large connected sparse-exposure test, a shortest traversal of unbounded length comparable to the longest traversal forces a near-linear ball at a fixed multiplier or violates the guarded two-connected input. The volume of the whole test can be arbitrarily large relative to the distance. The argument would fail if z counted only the remaining low vertices at an induced high-degree cut.

## 3. An unbounded number of actual labels

Take a connected open graph Z with actual incidences to a set T of at least two different exterior vertices, each used. No edges within T are needed. Count z sites **in Z** that miss any incidence of H in this test or are the original defect. On a component of \(H-T\) with all its edges to T, \(z\le1\). A proper passage has distinct ends \(x,y\in T\), at least one internal vertex and all internal vertices in Z. Let \(d_{xy},p_{xy}\) be the least and greatest proper prices and \(D=\min_{x\ne y}d_{xy}\).

**Theorem 3.** Use either route to (1). For every fixed \(R\ge1\) there is an absolute \(A_R\) under those hypotheses with
\[
       \boxed{\quad D>A_R(1+z)
           \quad\Longrightarrow\quad
           \exists x\ne y\in T:\ p_{xy}>R d_{xy}.\quad}          \tag{3}
\]
Both prices concern the **same pair**. There is no need for \(T\) to be connected outside Z or for a numerical upper bound on the other pair prices. In a true minimum the order of the closed test may be N. All calls to D2 occur through (1).

Here are details of the transfer, including the uniformity of the choice of a smaller test. The ladder part follows the method of S/geodesic_slots.md and M/label_detour.md, with an individual detour contradiction in place of comparing two signed menus.

Suppose all \(p_{xy}\le R d_{xy}\). This passes to any restriction using the original label set, for every pair still linked there, since maxima decrease and minima increase. Write \(C(r)\ge1\) for a constant from (1) in the form \(d\le C(r)(1+z)\) when \(p\le r d\). Choose integer constants
\[
 K_0=20+\lceil8R\rceil,\qquad
 M=10K_0+10+(12K_0+5)\lceil 32R\rceil,\qquad
 c=(M+5)^2,\qquad B=z+2(c+2)^2 .
\]
It suffices to consider \(D>100(1+C(16R)+C(4R))(B+5)\). Choose a smallest-order nonempty connected induced subset U of Z seeing two or more labels with **at most B exposed open sites**, restoring all listed label incidences there. This counts omissions relative to H. Z qualifies, and a proper connected induced subset with that exposure cannot see two labels. Choose a shortest proper passage Q in U, from s to t, of length \(d\ge D\). Its interior is geodesic in U. Index Q from 0 through d. Let A consist of positions 1 through \(\lfloor d/4\rfloor\), and F those from \(\lceil3d/4\rceil\) through \(d-1\). A cycle in U meeting Q in at least two sites has length at most \(2Rd\). Insert its longer arc at the first and last contacts along Q to obtain an actual proper passage with the two outer tails.

### 3.1. One bounded separator suffices

We claim A and F can be separated in U by at most c sites, allowing deletions on either rail. Otherwise take more than c vertex-disjoint paths between them by Menger, trimming each to one transit with interior off the rails. Each costs at least \(d/2\). Order by one foot and take a monotone subsequence on the other rail, reversing that rail if necessary. More than \(M+5\) rungs result by the increasing/decreasing subsequence bound (the two ending ranks distinguish all positions).

Use integer indices for the selected rungs, interpolating monotonically along the rails and extending constantly beyond the end rungs. Every path with two ladder ends and open interior off the ladder has index span at most \(K_0\). Indeed at larger span use the necessary portion of each end rung to get to a rail, and weave using the strictly intermediate rungs in order, dropping at most one for the ending side. At least the span minus four complete rungs can be used. The resulting simple route and the off-ladder path close a cycle meeting Q at least twice of length greater than \(2Rd\). A single extra edge is covered as well. In particular every component off the ladder has its contacts in an index interval of length at most \(K_0\).

Call a rung bad if its open component W of \(U-(A\cup F)\) contains another selected open rung or admits a return of length at least \(d/8\) between distinct positions of a single rail, internally in W. For each bad index not within \(2K_0+2\) of an end choose such a return as follows.

* With two or more rungs in W, connect the given rung interior to the first other rung hit, cutting the connection back to its last visit to the initial rung. The paths back to the two A feet or to the two F feet have total length at least d. Use the longer one. Its feet and its ladder sites have indices within \(K_0\) of the given index.
* With just one, use its asserted long return. All rail contacts of that W are within \(K_0\) of the index, by joining each contact to the first hit of the rung within W. The return stays in this W off its ends and can only use that rung as other ladder material.

Taking indices separated by more than \(5K_0+2\) guarantees disjoint returns including disjoint replaced rail intervals. In the first case even shared off-ladder components are impossible by their index bound, and in the second a single-rung W is private. Install them all instead of their rail intervals on the cycle of the two outer rungs and the two rails between their feet. The resulting simple cycle still meets Q at least twice. It can have at most \(16R\) installed returns. Greedy selection therefore bounds the number of bad indices by \(4K_0+6+(10K_0+5)\lceil16R\rceil\). Discard also the possible remaining W containing the gap between A and F on Q. At least two different W remain with no same-rail return reaching \(d/8\).

### 3.2. One short-return component contradicts connected detour

In such a W consider the contact sites on A. If there is only one, define its core as just that site. Otherwise take the contacts and all ordinary sites on paths between different contacts internally in W. Its W interior is connected and contains all neighbors there of its contacts. Indeed paths between neighbors of different contacts suffice to connect all of them. Each core site has a path in the core to the rail of length less than \(d/8\). Each component remaining in W off the core has only one neighbor in the core, counting the contacts. For two different core sites, there are disjoint approaches to two different contacts, possibly trivial. No single deletion separates both from the contacts since each lies on a contact path. Menger gives the approaches. An excursion through an omitted component between these two sites would enlarge the core. With a singleton contact the single-neighbor assertion is automatic.

Define the second core using F. The cores are disjoint and nonadjacent, by geodesicity and the \(d/2\) separation. Choose a component V off both joining them, for example along a shortest connection. By the one-neighbor property V has just two U neighbors x and y, one in each core. This includes the cases of one or two singleton cores, where the contacts themselves may be the neighbors. There are disjoint approaches of length less than \(d/8\) from A to x and from F to y inside the respective cores, avoiding V. They meet Q only at the two rail feet since this W misses the gap.

For at least one of the two different W the corresponding V has at most \(B-2\) of the B exposures. Restoring x,y and their listed label incidences gives a smaller connected induced test, omitting almost all of Q, with at most B exposures. It therefore sees at most one label. We need only the labels of V.

* If V sees no label, keep V with the two contacts and the edges meeting V. Its minimum x,y price is at least \(d/4\), using the approaches and geodesicity. Every such passage extends to a proper s,t passage with the two fixed approaches and tails, so its maximum is at most \(Rd\). There are at most \(B+2\) exposed sites. This contradicts (1) at ratio \(4R\).
* If V sees just r, add that actual label and its edges to V. For \(r\ne s\) use the x,r prices, allowing y as an ordinary site of this small test. The approach and Q prefix from s have total length below \(3d/8\). They extend every such route simply. In particular y, if on Q, is on the opposite rail. Thus the local minimum m is at least \(5d/8\), and its maximum is at most \(R(m+3d/8)\) by the proper s,r ratio in U. For \(r=s\) use y,r from the t end. The new exposure is at most \(B+3\), again contradicting (1).

This proves the bounded cut claim. The argument never uses an unlicensed route through a merged name or an unspecified path outside the open set.

### 3.3. Removing the most damaged component

Take one such cut S of order at most c. At most \(c+1\) components of \(U-S\) meet Q, by the number of surviving runs. Each misses A or F. Among them choose E containing the most U exposures. Retain S and all the other Q-meeting components, with all their listed label incidences. Before adding labels, the total number of exposed open sites in the retained test is at most B. If E removed at least \(|S|\) exposures this pays for any new losses at S. Otherwise the cost is at most \((c+1)c+c\). Every connected ordinary component retained is a proper induced subset of U and therefore sees at most one label. After adjoining the actual labels and s,t, there can be no path between two different labels. Repeated use of the same label may unite several components but cannot change this assertion.

Let \(H_s,H_t\) be the distinct components at s,t after adding the labels. On Q take the first occurrence v of \(H_t\), then the last occurrence u of \(H_s\) before v. The intervening segment misses both components internally. It costs at most \(3d/4+2\), since all missing Q sites lie in E, which avoids A or F, and the initial and final intact portions lead to those two components. Every choice on the s,u and v,t passages in their respective components now combines with this *one fixed segment* to a simple proper s,t path. Each maximum is at most \(Rd\), and their minima sum to at least \(d/4-2\). A coincident pair contributes zero. One end passage therefore has minimum at least \(d/16\), ratio at most \(16R\), and at most \(B+1\) exposures including its one label. This is the final contradiction to (1).

For example (3) holds with \(A_R=100(1+C(16R)+C(4R))(6+2(c+2)^2)\). The coefficients in D2 are unevaluated. The formula is a uniform transfer, not a numerical evaluation.

## 4. Consequences and limits

* At a component of a vertex deletion in H with at least two neighbors and **all** original label incidences included, a bounded ratio at every proper pair forces some pair to have minimum price at most \(2A_R\). The cap is independent of the number of different labels. In the bounded-global-ratio regime \(P\le RD\) it even bounds \(P\le 2RA_R\), where P is the overall maximum. The earlier external-diameter payment is unnecessary on this class.
* For any cut T, call a component regular for this statement if its overall extrema satisfy \(P\le RD\). Each such component has bounded proper maximum by the preceding point. At a proper separator every component has at least two contacts by 2-connectivity. By M/radial_return.md §3 the total order of all regular components is at most \(4^{\lceil 2RA_R\rceil}|T|\). To see the accounting, temporarily fold the contacts of one component into two nonempty classes and add their mutual edge for connectivity only. The resulting graph is 2-connected by the 2-connectivity of H. Its through maximum is at most the proper maximum or one. Delete both folded vertices in the ancestor-forest construction in §2. Combine these forests and apply the deletion weight bound **once** with the original T as exterior. Thus even an arbitrary sparse separator leaves almost all physical mass in components of large detour ratio. On choosing X to be an actual private part of a partition this loses no power to label multiplicity.
* Without a global ratio cap, if the maximum proper price is at most R times the minimum for **each** pair separately, (3) still bounds the shortest proper passage, not the largest one. A prescribed pair or prescribed color partition need not be the one obtained. This matters for using M/expander_cut_signed.md and M/radial_cut_power.md. A path of arbitrary length supplied by one maximization cannot be treated as a full interval of lengths.
* This conclusion leaves a real obstruction for the expansion contradiction. Alternatives in one highly detouring component may share all of their useful contacts. Neither the number of such components nor the number of independent crossings has been bounded below at the required scale. The new theorem does not by itself give an absolute ceiling.

# Effective cheap-body bound and pure expensive contacts

1 January 2027 UTC. This strengthens [Vivian 826](https://github.com/EvanDashRust/Conjecture-Killers/blob/c2e1e2e9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-826.md) in the true minimum. It removes the fixed-strip exception, allows an arbitrary number of boundary sites, and gives a concrete cardinality bound in terms of the maximum clean price. The selection of expensive contacts needs no isometry, terminal gap or independent reassembly of paths.

## 1. The deletion charge

Use either an ordinary vertex-minimal dyadic-free graph of minimum degree three, or the true one-defect vertex minimum (one allowed bivalent). Let H be that graph. Write \(r_u=3\) except \(r_q=2\) at its bivalent q if present. For every nonempty proper vertex set T put
\[
       W(T)=\sum_{u\notin T}
                   \frac{|N_H(u)\cap T|}{d_H(u)-r_u+1}.
\]
Then \(W(T)\ge1\). Otherwise at every retained site fewer than \(d_H(u)-r_u+1\) neighbors have been lost. The induced graph left over has every required degree and inherits dyadic-freeness, contradicting the same minimum. Disconnected remnants are allowed, or one may take a component. This argument uses the two minima separately.

Let X be a nonempty proper set with exterior contained in b distinct sites. Suppose there is a rooted forest on X in which every edge of \(H[X]\) joins comparable sites in the ancestor order, and with at most D **vertices** on any root path. Then
\[
                   \boxed{\displaystyle |X|\le b(4^D-1).}       \tag{1}
\]
Let \(T_v\) be the descendant subtree at v, including v. Different child subtrees have no edges between them. For roots the summed weights \(W(T_v)\) are at most \(3b\) since \(d/(d-r+1)\le3\). For a node with children indexed by w,
\[
                    \sum_w W(T_w)\le W(T_v)+3.
\]
Indeed the previous exterior contributes at most \(W(T_v)\) in total. The only additional label is v, with contribution at most three. Since \(W(T_v)\ge1\), each next level multiplies summed weight by at most four. Summing \(3b\sum_{i=0}^{D-1}4^i\) proves (1). The forest edges themselves may be absent in H.

## 2. A rooted tree-depth bound from a single terminal pair

Let J be 2-connected and x,y any two distinct vertices. If the greatest simple x,y price is K, there is a rooted tree on these vertices with the following properties.

* Every J edge has comparable ends.
* Its root is x, and every other vertex is in the subtree rooted at its sole child y.
* Its height is at most K **edges**.

No edge \(xy\) is required. Include also the case of one edge, immediate at \(K=1\).

To prove the assertion by induction on K, remove x. The resulting graph is connected. Root its block/site incidence tree at y, using every physical site and including bridges as blocks. For a block B let p be its parent site. Call \(q\in V(B)-\{p\}\) an exit if the q-subtree contains a neighbor of x, possibly q itself. There is an exit. Indeed the union of these child subtrees has no way out in \(J-x\) except through p. If none meets a neighbor of x, deleting p in J disconnects it from x.

Let \(r_B\) be the **minimum over exits q** of the greatest simple p,q price in B. On any chain of blocks from y to B,
\[
                         \sum_{B'\text{ on chain}} r_{B'}
                                      \le K-1.                   \tag{2}
\]
Extend the chain down to any site adjacent to x through an exit of B. In every block on the extended route the leaving site is one of its exits. Use a longest internal path between the two actual prescribed sites of each traversed block. All selected paths concatenate simply by the block tree, and the last site can go directly to x by the indicated edge. This proves (2). The minimizing exit used to define \(r_{B'}\) need not agree with the one taken on the route.

For each block use the inductive tree with first terminal p and second terminal a minimizing exit. Its height is at most \(r_B<K\), with the one-edge rule for bridges. Assemble these trees at their parent sites, beginning at y, and add x above y. In the assembled tree the portion of a root path after y follows a single chain of blocks, paying at most \(r_B\) edges per block, so (2) gives the height bound. Every edge not incident to x belongs to one block and keeps its comparable ends there. This proves all three assertions.

## 3. All cheap components at once

Now suppose H is 2-connected. Take any set S of \(m\ge2\) actual sites. A clean passage of a component Z of \(H-S\) goes between **distinct** S contacts with all its open vertices in Z and at least one such vertex. Each Z has at least two contacts by 2-connectivity. For each bipartition of these contacts into two nonempty groups measure the greatest clean price between groups. Denote the **minimum** of these maxima by \(K_Z\). In particular \(K_Z>K\) means the graph on all contacts joining pairs with a clean price above K is connected. For integer \(K\ge2\), take X to be the union of *all* Z with \(K_Z\le K\). Then
\[
        \boxed{\displaystyle |S\cup X|\le
                 L_K m,\qquad L_K=4^{K-1}.}                      \tag{3}
\]
No degree cap, choice of signature or bound on the number of S contacts of one component occurs here.

For such Z merge the contacts according to a minimizing bipartition, with labels x,y. Retain their incidences to Z, suppress parallel edges and add the single edge \(xy\). This auxiliary graph J is 2-connected. Deleting a boundary label leaves connected Z attached to the other. On deleting an interior vertex, each remaining component of Z still reaches a boundary label by 2-connectivity of H, and the two labels remain adjacent. Every simple x,y path in J has price at most K by lifting its two end edges to different groups, or is the single edge. No minimum comparison is used in J.

Use §2 with these terminals. Removing the first two tree vertices leaves an ancestor forest on Z with at most \(K-1\) vertices on any root path. Together the forests for all these Z serve X, with exterior contained in S. Equation (1) proves (3), immediate also for empty X.

## 4. Pure expensive exposure on disjoint cycles

Take S to be the union of the vertex sets of j vertex-disjoint simple cycles. Assume \(H\) is 2-connected as above and its order at most \(2N\) for the one-defect comparison as in [the uniform path theorem](radial_uniform_all.md#1-statement-and-order-convention). This includes the true one-defect minimum. For an ordinary minimum the order guard follows by joining two copies of the one-defect minimum by a single edge between their bivalents if needed.

Call a site of S **pure** if it is full in H, has no other edge in S beyond its two chosen cycle edges, and every other incidence goes to a component with \(K_Z>K\). Write \(B_K\) for these sites. With the uniform exponent \(0<\delta\le1/4\) and an absolute constant \(c_0>0\),
\[
                  \boxed{\displaystyle
       |B_K|+j+4\ \ge c_0 m L_K^{-(1-\delta)/\delta}.}          \tag{4}
\]
Indeed use \(Y=H[S\cup X]\). Every X site keeps its original star. Every S site already has its two cycle neighbors, so it can have degree less than three in Y only at the old bivalent or at a pure site. Every chosen cycle remains a 2-connected subgraph of Y. Open each at one edge and use the path estimate on Y, whose order w is at most \(L_K m\) and at most \(2N\). This gives
\[
                   m\ll w^{1-\delta}(4+|B_K|+j)^\delta,
\]
as asserted. At any fixed K the qualitative positive-proportion conclusion for one cycle also follows just by taking \(\gamma=1/(2L_K)\) in [Vivian 806](https://github.com/EvanDashRust/Conjecture-Killers/blob/c2e1e2e9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md), with its named finite-test dependency.

At each pure site, **every** adjacent component supplies a clean passage starting there with length greater than K. A spanning tree of its connected high-price graph gives a choice of end pairs covering all the contacts. The realizations of different edges need not be disjoint. Section 5 gives a simultaneous statement.

For one cycle of length m, and every fixed \(0<\eta<1\), one can take
\[
     K=\lfloor c_\eta\ln m\rfloor,\qquad
        c_\eta(\ln4)(1-\delta)/\delta<\eta
\]
to obtain at least \(m^{1-\eta}\) pure sites for all sufficiently large m. This uses the strict slack in the exponent and (3)–(4). Equations (1)–(3) give evaluated constants independently of the path theorem.

## 5. Disjoint long initial portions with actual completions

Keep the cycle family and S of §4. There are k **distinct** starts in S with simple clean passages back to different S sites (relative to their respective starts), each of length above K, such that the first K open vertices of the passages are pairwise disjoint. One can ensure
\[
       \boxed{\displaystyle
             (K+1)k+j+4\ \ge c_1 m\,4^{-(K-1)(1-\delta)/\delta}.} \tag{5}
\]
Consequently \(K=\lfloor c_\eta\ln m\rfloor\) as in §4 still permits \(m^{1-\eta}\) disjoint initial portions for a single sufficiently large cycle. The strict exponent slack absorbs \(K+1\). The passages may use the same contact as an end or overlap later in their routes.

Initialize the boundary \(B=S\), all starts unused. Whenever possible choose an unused start in S and a clean passage of length above K to another **current** boundary label through one component of \(H-B\). Record the first K interior sites as a path attached to this start, add them all to B, and mark that start used. These initial portions are disjoint since each avoids all previous ones and all other starts. The actual passage already ends in S or hits a site on an earlier initial portion. In the latter case follow that earlier portion back to its original start. This is a genuine simple clean completion to a different original S site. The open passage avoided B and its start was unused.

At termination let X consist of all residual components touching an unused S site. Each such component has at least two B contacts by 2-connectivity. Isolate one of its unused S contacts in the bipartition of §3. All crossings for this partition have length at most K by termination. Thus \(Y=H[B\cup X]\) has order at most \(4^{K-1}(m+Kk)\) by the same proof as (3). Every unused start and every X site retains its full H star in Y. The low count is at most \(1+(K+1)k\), allowing every used start and every added site. If \(Kk>m\) inequality (5) holds directly with \(c_1\le1\). Otherwise apply the uniform path theorem as in §4 to the j cycles retained on S, using order at most \(2m4^{K-1}\). This proves (5).

This construction works even when every start enters one connected component. All claims of disjointness stop after the initial K open sites. An example in the absence of the degree conditions is a subdivided star joined at its leaves to a cycle. Many starts can have disjoint long initial portions while every complete return has to visit the same central site.

## 6. A separate short proof removing the strip loss in the exchange case

For the specific [relative gap cycle](radial_exchange.md) of a series receiver, even the original finite-type proof of [Vivian 826 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/c2e1e2e9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-826.md) needs no \(h_*\) term. If a cheap unselected component Z meets the fixed strips F, take any of its cycle contacts u other than x,y and join u through Z to its first F site z. This initial route lies inside the receiver since leaving it first would require one of its two terminals, each on C or in F. If z is on the prefix, **continue along the actual prefix from z to x**. That whole substrip off x lies in Z by connectivity away from C. The route is simple by the first F visit and is a clean u,x passage, hence its full length \(r+h_z\) is at most K. The [strip ear inequality of Vivian 824](https://github.com/EvanDashRust/Conjecture-Killers/blob/05addd59/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-824.md) gives \(d_C(u,x)\le K\). The suffix case gives \(d_C(u,y)\le K\).

All cheap unselected contacts therefore lie within K of x or y on C, including those from the exterior alone. This gives at most \(4K+2\) sites independently of the lengths of the strips. Equation (4) goes further by allowing all cheap bodies in the counted graph at once. The expensive alternatives still include one large component supplying many contacts. A passage longer than K need not have a large gap in its own spectrum.

Run `python -B radial_return_check.py` with NetworkX for the [finite controls](radial_return_check.py) and [receipt](radial_return_check.txt). They compare 4,241 terminal pairs and 773 folded bodies, check the exact ancestor condition and path height, test optimal bipartitions and certify 447 selected initial portions including 61 completions through earlier portions. The deletion charge is tested only on fixtures passing the requisite induced degree test. These fixtures may contain dyadic cycles.

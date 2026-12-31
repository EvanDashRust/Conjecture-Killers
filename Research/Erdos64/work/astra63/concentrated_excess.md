# Concentrated excess inside one bounded 2-connected subgraph

31 December 2026 UTC. This removes the articulation allowance of [internal high payment](high_payment.md). It also permits an arbitrary prescribed sublinear penalty in the size of the extracted region. The conclusion uses no order comparison. It uses the written proofs leading to [the rounded quota](rounded_quota.md) and the cost changes verified below.

## 1. The statement

Fix an integer \(L\ge4\), and **any** nonnegative function F on the positive integers with \(F(a)/a\to0\). Put \(\rho=49/100\). A region is a 2-connected actual subgraph B, of order \(a\ge3\). Write \(b(B)\) for its number of bivalents. Require either
\[
  b(B)\le2,\quad\text{or}\quad
  \rho\sum_{v\in B}(d_B(v)-L)_+\ \ge\ b(B)+F(a).                \tag{1}
\]
There are finite K,C depending on L,F such that in every simple dyadic-free G with d sites of degree below three, if T meets every such region on at most K vertices by edges, then
\[
                              |G|\le C(d+|T|).
\]
Thus a maximal edge-disjoint packing of these regions of bounded order has size at least \((|G|/C-d)/\binom K2\). All degrees in (1) are **internal**. Thresholds and penalties are fixed before the constant K is obtained. For instance one may use \(F(a)=a^{0.99}\). The theorem does not give one fixed K for all penalties.

In the second case, writing c for the original rounded demand, we have
\[
        c(B)\le b(B)-\tfrac12\sum_{v\in B}(d_B(v)-L)_+
              \le -\,b(B)/49-(50/49)F(a).
\]
These deficits now hold in a single block. They cannot alone be read as minimum degree three.

## 2. Bounding order if (1) fails everywhere

Suppose first there is no such region of **any** order. Any nonempty set of full sites behind at most two vertices is impossible. By [contact pruning](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere) it gives a nonempty graph of minimum degree at least two with at most two bivalents. Any such graph contains a nonbridge block with at most two bivalents. Indeed an end block has at most one additional bivalent at its joint. If two different end blocks are present, one of them contains at most one of the original bivalents away from its joint, and a sole block works directly.

For a nonbridge block B, delete at most \((b(B)+F(a))/\rho\) edges to get maximum degree at most L. The resulting graph has at most \(b(B)+2(b(B)+F(a))/\rho\) sites below degree three. There is no nonempty clean region behind two or fewer exterior sites in this graph either, since it is a subgraph. Pad its low set to at least three sites, complete to a clique and apply [bounded-degree linear loss](linear_loss.md). As \(b(B)\ge3\), this gives
\[
                        a\le C_L(b(B)+F(a)).
\]
Thus \(a\le C_{L,F} b(B)\), absorbing the sublinear term at sufficiently large a and using the fixed cutoff at smaller orders.

For clarity the block sum has linear cost. In a connected component with q nonbridge blocks, \(q\ge1\), make the incidence tree with these block nodes, retaining all bridges as ordinary edges. Omit the private vertices belonging just to one block with no bridge. Each remaining ordinary leaf of the tree is low, of degree one in G. Writing l for their count, the sum of the degrees of block nodes is at most \(2q-2+l\), by summing degree minus two on the tree. Every private bivalent in a block is a low vertex distinct from those leaves. Thus with d now restricted to this component
\[
                   3q\le\sum_B b(B)\le d+2q-2 .
\]

In the single-block case the same tree may consist of just its block node. Outside the blocks, vertices of degree below three cost at most d, and the others number at most \(l+q\) by the tree leaf bound. Components without nonbridge blocks have order at most twice their low count. Summing gives \(|G|\le C'_{L,F}d\).

## 3. Repeating the part carried by distinct labels

Delete T, creating at most \(2|T|\) extra low sites. A denial now gives an increasing-order sequence, by §2, with \(d=o(n)\) and no region satisfying (1) through cutoffs tending to infinity. Use the [marked limit](rounded_walk_transfer.md#1-setting) off the sparse set Y with the same full-star, apex and occurrence conclusions. Every bounded nonbridge block has at least three bivalents. In this proof no cost lower bound on **all** connected graphs of the sequence is required.

On a finite connected pattern U with t specified distinct marks, define
\[
   P(U)=\sum_{v\in U}\psi(d_U(v)+{\bf1}_{v\text{ specified}}),
                \qquad \psi(j)=\max(0,2-\lceil j/2\rceil).
\]
Suppose we can use arbitrarily many copies on **one map** for these marks, as in [the determining-label test](rounded_walk_transfer.md#2-determination-of-one-destination-by-another). If the map has at least two different actual labels then
\[
                              P(U)\ge \rho t.                    \tag{2}
\]
A map may vary with the ambient order, its equality pattern fixed. As usual the entire test concerns a chosen finite configuration of positive probability.

Here are details that prevent artificial inflation of the demand at a cut vertex. Inside one copy before adjoining the labels, keep the core J consisting of the specified sites and all simple paths between distinct specified sites. Every removed open component attaches at just one joint by the through-core lemma using a new site adjacent to the specified sites. The operation does not increase P. Each open component pays at least one before removal, since the component with its joint has unmarked \(\psi\)-cost at least two, while the joint in it costs at most one.
 Indeed for an edge this lower bound is exact, for a tree it follows by leaves, and for a connected cyclic graph use **at least three bivalents per nonbridge block** and subadditivity of \(2-\psi\). After pruning the joint has degree at least two counting its potential selected edge, so it gains at most one. Every retained site is full or bivalent with the selected edges counted.

The block premise is essential for this cost reduction. For example, add a copy of \(K_4\) at just x of an edge xy, marking x and y. The resulting P is one and increases to two on removing the extra block. This graph has a square. The checker records pruning failures outside the premise separately.

If at least two labels occur, every vertex of J lies on an internal path joining marks with **different** images. For a witnessing path with equal images, bring in a mark of another image at a first hit on it, and continue toward one of the tips so as to retain the prescribed vertex. Any selected mark itself can simply be joined to one with a different image.

Now take p copies of J and their designated edges to the h actual labels, \(p>L\). This **single graph is 2-connected**. After deleting a label, every copy still reaches every other label. After deleting a vertex in a copy, another copy keeps the labels connected, and each remaining site of the damaged copy can escape to some label along its own witnessing path in one direction. This proof uses distinct sites even if many edges at a single copy reach the same label. Its order is \(p|J|+h\). Its bivalent count is at most \(pP(U)\) and the high excess sum in (1) is at least \(pt-Lh\). A strict violation of (2) would satisfy (1) at sufficiently large **fixed** p, a contradiction.

If all t marks have the same image, we use just **one** J with its actual label. For \(t\ge2\) this is 2-connected by the ordinary through-core argument. For \(t\ge3\) we obtain
\[
          \rho(t-L)<P(U)+F^*(|U|),\qquad
          F^*(n)=\max_{1\le a\le n+1}F(a)=o(n),                \tag{3}
\]
since the bivalent count is at most \(P(U)\). There is no assertion of (2) on an arbitrary one-label map.

## 4. Every finite branch test with a helper

A terminal block in the limit has at most one joint with the remaining graph. Mark all its bivalents except the joint if present. There are \(t\ge2\) such sites. Their labels are comparable by [the spare marked-pair test](spare_marked_pair.md) and [the determination lemma](rounded_walk_transfer.md#2-determination-of-one-destination-by-another), so one source supplies all in common. If on a single copy those t labels coincide, adjoining that actual label gives a 2-connected graph with at most two bivalents, namely the possible joint and the label. This is already prohibited. Otherwise (2) applies with \(P\le1\), forcing exactly two helpers, a bivalent joint, and no mark at the joint. For the last assertion, if the joint also carried a mark, include it and repeat the same argument on all bivalents. The other vertices have degree at least three. The difference gcd, arm and comparison proofs of [the finite-side argument](rounded_leaf_barrier.md#1-terminal-blocks) use only this full degree.

As a consequence, whenever the selected marks include both helpers of one such terminal block, a repeated map has at least two actual labels. In particular (2) applies throughout the following tests. Two branches at the same base or a branch with a marked base would give \(P\le1\) and at least three comparable marks, impossible. In a pattern containing w branches, r direct marked bivalents and an allowance E for the other sites, the [walk argument](rounded_walk_transfer.md#4-at-most-two-private-classes-on-a-path-or-in-a-block) is unchanged through private spacing. If there are two private classes take the larger as determinant, thus omitting a of the r positions, where a is the smaller class size. With one source take \(a=0\). The new cost rule is
\[
                  0\le E-2\rho w-\rho r+(1+\rho)a.             \tag{4}
\]
The branches counted here are included with both helpers and every source controls all helpers when more than one source is present. An unselected direct bivalent costs one, and each selected one costs \(-\rho\).

Here are all the places where a change in the cost might affect a finite exclusion. We retain the original hypotheses on branches, the common-apex distance-two test and the free-walk moduli.

* At a finite parent K of terminal branches, use \(E=1,w\ge1\). With \(a=0\), only \(w=1,r=0\) is possible, giving at most two bivalents in K. At \(a=1\), \(2w+r\le5\), giving the same at-most-five-bivalent case of [the parent argument](rounded_leaf_barrier.md#2-no-nonbridge-parent). Otherwise p private and j common direct bivalents give \(p\ge4\) and \(3(p-2)\le w+j+1\) by the same two-new-pole calculation. But
  \[
                \rho(2w+j)\le 1+(1-\rho)p/2 ,
                 \qquad 2w+j\ge 3p-6 ,
  \]
  impossible already at four and for all larger p.
* On N internal sites of a bivalent string, with a branch present, use \(E=2,\ w=N-r,\ r\le\lfloor(N+2)/2\rfloor,\ a\le\lfloor\lceil N/4\rceil/2\rfloor\). Formula (4) contradicts \(N=4\) and \(N\ge6\). For instance increasing N by eight raises the upper estimate for the right side by \(-12\rho+1+\rho<0\), so only the initial eight residue cases at six and above are needed. At five, \(r=3,a=1\) is necessary. This is exactly the centered modulus-twelve contradiction in [the string proof](rounded_leaf_barrier.md#4-short-bivalent-strings-and-cycles). At three internal sites we still need r equal to two. If there is no branch, three direct marks in a row are already forbidden.
* On a cycle with m sites, all but two bivalent, use \(N=m-2,\ r\le\lfloor m/2\rfloor,\ a\le\lfloor m/8\rfloor\) and \(r\le2\) at six. The same increment and initial cases exclude all \(m\ge6\).
* For a connected network of e four-links in one block, each has one branch and two adjacent direct marks, so \(a\le\lfloor e/2\rfloor\) by private spacing. In place of the earlier bound we have
  \[
           4\rho e-(1+\rho)\lfloor e/2\rfloor\le E\le e+1 .
  \]
  This still leaves exactly \(e=1,2,4\) with equality \(E=e+1\) by integrality. For \(e\ge5\) the left side is at least \(1.215e>e+1\). Each endpoint then contributes one to E, hence has degree at most two there. Thus [the congruence argument](rounded_congruent.md) still applies.
* In the two-ended cap, charge \(-2\rho\) per branch, \(-\rho\) per common direct mark and \((1-\rho)/2\) per private direct mark as an upper bound on the sum. Each internal four-link costs at most \(-3\rho+(1-\rho)/2=-1.215\), and each three-link at most \(-\rho+(1-\rho)/2=-0.235\). At most half as many two-links as middle bands can have positive cost, at most \(0.255\) each, by the same terminal adjacency restriction. Thus the boundary allowance of four cannot pay for arbitrarily many middle bands.

These computations cover the cost uses in [the finite-side reduction](rounded_leaf_barrier.md) and [the congruence proof](rounded_congruent.md). A site of degree above three contributes zero when estimating E. All the arithmetic of the walks and the [tree phases](rounded_tree_phase.md) is independent of (4). Hence the marked cases still reduce, by [the stationary part](rounded_quota.md#2-the-cases-with-a-core-of-turns), to the invariant exhaustion in a single one-ended block. Without terminal branches use the direct-mark argument there. Its two-site exclusion follows from §2 and (1).

## 5. One exterior image at the last exhaustion

Use the last exhaustion in [the marked limit proof](rounded_quota.md#4-a-single-end) on the event of at least one branch. Include in a finite connected U all branches at its sites and use their helpers, together with the direct marks at U sites. The common-map conclusion in that argument uses the gcd of remote changes and the actual free walks, independently of (2). When U has a branch the selected map has at least two images by §4 here. Then (2) bounds the number of selected marks times \(\rho\) by twice the number of U sites with an outside neighbor, measured before restoring branches. This follows because every other site is full counting its chosen marks and every branch vertex is full counting its helpers. It suffices to count branch bases in this case. If U has none the same bound on branch bases is automatic. The boundary fraction tends to zero in expectation by mass transport and local finiteness. This contradicts positive probability of being such a base.

Without branches, on the invariant event of any mark, use the [direct-mark exhaustion](absolute_window_edges.md#4-every-marked-pair-in-the-remaining-marked-component). The marks in a finite connected U have pair menus of difference gcd one or two in the full limiting graph. Enclose any needed finite witnesses. All are comparable under determination, so we can use a single source. Here the map may have only one label. For t marks and \(a=|U|\) the two possibilities (2),(3), and the trivial bound at \(t\le2\), give
\[
             \rho t\ \le\ 2|\partial_{\rm in} U|+\rho L+F^*(a).
\]
The boundary counts sites in U adjacent to the exterior. Divide by a and average over roots of the finite components of the increasing invariant exhaustion. Their sizes at a selected root tend to infinity since the component is infinite, connected and exhausted. Both extra terms divided by a tend to zero, and are bounded. The same boundary averaging gives zero probability of a marked root, impossible by visibility.

In the unmarked case use [the least-exposure proof](absolute_window_edges.md#5-no-marks) as in the full quota. For a bounded piece, the hypothesis of §2 holds throughout the piece since its order is eventually below the cutoff. A full interior behind two sites is likewise impossible by §2. These are exactly the two comparison inputs of that proof. This gives the final contradiction.

## 6. What this would force at a true minimum

Under absence of any small two-defect graph in the host, only the second alternative can occur. For example taking \(F(a)=K_0\) with arbitrarily large fixed \(K_0\) forces actual bounded 2-connected regions with arbitrarily negative rounded demand. They can overlap in vertices and need not be induced. At an order-then-size minimum for minimum degree three, every neighbor of any higher-degree vertex is cubic by edge minimality. The inequality must still be met on the internal degrees, with the excess only at independent high sites in this application.

A bounded two-defect graph itself could still survive at an unrestricted minimum. Also a physical block satisfying the second alternative may have many genuine bivalents, each needing extra incidences to be full. Neither case is an unrestricted counterexample by itself.

The [finite checks](check_concentrated_excess.py) and [receipt](check_concentrated_excess.txt) test the numerical claims and the core pruning and repetition operations. The limiting statements and their dependencies are written proofs.

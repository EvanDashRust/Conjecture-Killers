# Transferring a repeated second label to a private activated star

1 January 2027 UTC. The [prescribed activation theorem](shared_activation.md) gives two physical alternatives at a large center y. Here we reopen the second one. If a sparse set of other sites must also be visited, they themselves support a simultaneous family of cycles each visiting **only one** such site and missing y. No uniform degree integrability is needed.

## 1. Setting and conclusions

Use a 2-connected ordinary or one-defect minimum G of order n, and fixed integers \(J,r\ge1\). At a site x write \(p_x\) for the largest number of genuine adjustable cycles as in [the activation theorem](shared_activation.md#1-result) with supports pairwise disjoint off x, including every allowed alternative. Require the variable bodies to avoid x. For any y,
\[
         \boxed{\quad
               d_G(y)\ll_{J,r} (1+p_y)(1+\max_x p_x).
             \quad}                                               \tag{1}
\]
In particular there is a site carrying \(\Omega_{J,r}(\sqrt{\Delta})\) such cycles when the maximum degree \(\Delta\) diverges. More precisely in the **linear** regime \(d(y)\ge \alpha n\), for fixed \(\alpha>0\), either \(p_y\) is linear or a sparse set of sites can pay instead, in the following sense. If \(p_y=o(n)\) then for some \(S\subset V(G)-\{y\}\), \(|S|\le 2p_y\), there are \(\Omega_{\alpha,J,r}(n)\) actual simple cycles, each through a single site of S, avoiding y, with all supports disjoint off S. Each carries **two independent** sets of r adjustable bodies of the indicated maximum threshold. A linear subfamily can be required on bounded supports. These are genuine simultaneously private ordinary interiors, not separate counts that reuse one another's ordinary arms.

The [two lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) give the same high-degree consequences at an ordinary cutvertex minimum, using the lobe containing the center. A center of degree tending to infinity cannot be the cutvertex. The common bivalent is kept out of the adjustable bodies.

## 2. Marked exit arms

Apply [the two cuts](shared_activation.md#4-a-transversal-with-prescribed-starting-terminals) with \(H=\{y\}, R=T=N_G(y)\). Since the starting and terminal sets agree, the first transversal S suffices, with \(|S|\le 2p\) where \(p\le p_y\) counts the first green paths. Write K for the ordinary return core on \(T-S\) in \(G-y-S\). Every component off K in this graph meets at most one K site. The second selection of [the exit proof](shared_activation.md#5-exits-to-the-transversal-without-paying-its-degrees) gives k different joints \(x_i\in K\), with
\[
                         d_G(y)\ll_{J,r} 1+p_y+k .             \tag{2}
\]
Keep just the suffix from \(x_i\) through its private hanging component \(V_i\) to the actual label \(z_i\in S\). The \(V_i\) are pairwise disjoint. The first edge from K in that suffix can be the one containing the selected green incidence.

The usable body for each suffix lies inside \(V_i\cup\{x_i\}\). Indeed it avoids S and y, has some interior edge incidence touching \(V_i\), and is 2-connected. Extension beyond that group would separate it at \(x_i\). If \(x_i\) itself occurs in the body it is a port, since it has a neighbor in K or is a surviving T site, and no nonport can lose such a neighbor. Thus the x-to-label suffix itself carries all the indicated choices, independent of the prefix approach. This localization is essential.

For each fixed z, take a family of disjoint paths inside K joining pairs of distinct \(x_i\) with \(z_i=z\). Every such path closes with the two suffixes at z to a genuine simple cycle avoiding y and every other site of S. The two variable sections are independent. The open path lies in K and the two arms meet K only at its two ends. A packing of these paths has size at most \(p_z\).

## 3. Two ways to bound the payment

Write \(k_z=\#\{i:z_i=z\}\). By the ordinary A-path transversal theorem, for each fixed z one can delete at most \(2p_z\) sites of K, say \(D_z\), so no component of \(K-D_z\) contains two surviving targets of that z. This follows also from [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3), subdividing the edges and testing a visit to a subdivision site. Any deleted subdivision site may be replaced by an old end of that edge. Internal target visits can be split at consecutive targets.

Different components of \(K-D_z\) remain separate in \(G-(S\cup D_z\cup\{y\})\), by the one-joint property of all omitted parts. The [earliest-site count](shared_pairing.md#5-any-cut-including-weak-sides-well-below-the-minimum) bounds the number of components there by \(2(|S|+|D_z|+1)+1\). Hence
\[
                         k_z\le 6p_z+2|S|+3 .
\]
Summing over z and using (2) proves (1).

For the stronger simultaneous claim choose an inclusion-maximal family of vertex-disjoint paths in K, each joining two different targets with a common z, but allowing different z on different paths. Write l for its size and D for the union of its sites. The [all-scale path bound](../../astra63/all_scale_paths.md#1-the-result) in the **original 2-connected** G gives
\[
                          |D|\ll n((1+l)/n)^\delta
\]
with some absolute \(0<\delta<1\). Define \(B=S\cup D\cup\{y\}\). Each surviving target \(x_i\notin D\) reaches the actual label \(z_i\) from its component of \(G-B\), since its open suffix avoids D and S. No component of \(G-B\) can have two surviving targets of the same z, by maximality and the same one-joint argument. Therefore the [all-boundary-name estimate](../../astra63/all_boundary_names.md#1-result) counts each such target once, even when the same z serves many components. Decreasing \(\delta\) to work in both estimates,
\[
 \begin{aligned}
          k&\le |D|+O\big(n((1+|S|+|D|)/n)^\delta\big),\\
 \frac{d_G(y)}n&\ll_{J,r}
                   \left(\frac{1+p_y+l}{n}\right)^{\delta^2}.     \tag{3}
 \end{aligned}
\]
The latter follows from (2), \(|S|\le2p_y\) and the two powers, with \(n/N\le2\). At a linear y and \(p_y=o(n)\), this forces \(l=\Omega_{\alpha,J,r}(n)\). Close all these paths separately as in §2. Different paths have disjoint ordinary sites, and the attached arms use disjoint groups, even when their labels differ. The enlarged supports have total ordinary order at most n. Thus at least half can be taken on bounded order. This proves the claimed transfer.

## 4. A second choice deciding whether to visit y

A further linear subfamily of the bounded cycles above has two private approaches from y to **different sites** of its K path. To verify this, keep the original disjoint approaches in K from the second selection to its \(x_i\), restoring the starting edge from y. For a selected pair i,j trim both approaches to first hits s,t of its K path. The hits are distinct since the approaches were disjoint. These trimmed approaches avoid both activated suffixes and meet their own cycle only at the indicated ends. They may have met other selected cycles.

The summed order of all approaches off y is at most n. Keep a linear subfamily on which both original approaches are bounded in order. Form conflicts where one group's approaches off y meet another group's closed supports off S. Every group has only a bounded number of conflicts, since both the approaches and cycles separately have bounded orders and are individually disjoint off their permitted labels. A greedy selection leaves a positive fraction with no such conflicts.

For each retained group use the actual segment between s,t on its K path, or take the two trimmed approaches through y instead. The rest of the cycle through z stays fixed except for the independent choices in the two W bodies. Both options give genuine simple cycles. The choice through y can be made without changing either of the two designated edges at z. In addition the K segment and the two approaches themselves form a third cycle using y and avoiding S. This is a real theta between s,t. Its two competing costs can coincide. Selecting the option that visits y on several cycles does not convert them to a single simple cycle.

The argument passes from y to other centers only once. Those centers need not themselves be linear. Their cycle families can provide additive choices on each of many cycles, but no single cycle containing all their adjustments is supplied.

[Finite controls](shared_transfer_check.py) and [receipt](shared_transfer_check.txt) test 1,250 pairs of possibly crossing initial approaches, 10,000 choices of simple theta cycles, and every cycle in 180 projected physical path systems. These controls test the restoration geometry. Run `python -B shared_transfer_check.py` here.

# A circuit test without a growing price threshold in a cell

2 January 2027 UTC. The [bounded quotient theorem](cell_separator.md) assumes polynomial circumference. At the cost of allowing a subpower quotient, we can replace that hypothesis by **a sufficiently large constant** when the number of ports is bounded. In full generality we control the sum of clipped maximum prices along each long circuit by actual damage counts.

## 1. Physical settings and charges

Use X and [the short-span condition](cell_turns.md#1-the-interior-distance-at-actual-ports) at \(n\le2N\), retaining \(s=n^{o(1)}\) as obtained at bounded original damage on the [rank inputs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). Use also the finite comparisons for [the uniform damaged slope](shared_margin_damage.md#1-statement) with graphs **strictly below N**, [fixed unit changes](shared_label_connectivity.md#1-the-statement), [the factor-two gap](radial_jump_gap.md#1-statement) and [the cheap unit test](radial_local_differences.md#5-ordinary-counts-extremes-and-unit-changes).

Take a simple circuit of a contraction of vertex-disjoint induced 2-connected cells in X. Count l cell visits, F actual edges outside these cells, allowing additional single sites. Require each visited cell to have strict order. Write \(b_i\) for the number of its **inside** ports and \(z_i\) the number of sites below degree three within the cell, including deficient ports. The chosen exterior edges fix both inside port sites at each visit. Write \(p_i,d_i\) for the maximum and minimum length at this prescribed turn, zero for a coincidence. In particular
\[
                             d_i\le s b_i.                       \tag{1}
\]
This uses the exterior path on the rest of the lifted circuit.

Assume at least \(\lambda l\) visits use distinct ports and cells of order at least \(C_0(1+z_i)\), with fixed \(\lambda>0\), and \(C_0\) a sufficiently large absolute constant. At \(l\ge n^\epsilon\) for any fixed \(\epsilon>0\),
\[
 \boxed{\displaystyle
    \sum_i\min(p_i,l)\ll_{\lambda,\epsilon} F+\sum_i(1+z_i)
        +\sum_{i\in E}(d_i+z_i),}                              \tag{2}
\]
where \(E=\{i:1+z_i+d_i>c_{\lambda,\epsilon} l\}\) for a sufficiently small fixed positive coefficient. We will distinguish a simpler estimate when E is empty, where the implied constant need not depend on \(\epsilon\). This applies at \(\max_i (b_i+z_i)\le l n^{-\rho}\) for any fixed \(\rho>0\). Otherwise use (1) and allow the implied constant to depend on \(\epsilon\) as well.

## 2. A reserve at a controlled price

Write \(C_*\ge1,\ 0<\theta<1/4\) for fixed constants such that
\[
                         p_i-2d_i\ge2\theta p_i-C_*z_i.         \tag{3}
\]
This follows by rearranging the damaged slope, since the site deficit is at most three times the low count. At coincident ports it holds directly. Each distinct turn in the indicated \(\lambda l\) visits has a unit pair by the two-label test at one unit. Indeed the whole 2-connected cell is the through core since every site lies on some simple passage between the contacts. Choose \(C_0\) larger than the returned coefficient with padding for the two labels, one unit and order divided by N.

Fix \(0<\sigma<\theta\lambda/100\) and put \(H=\lfloor\sigma l\rfloor\). Call a turn ordinary for this proof if \(i\notin E\). Choose \(c_{\lambda,\epsilon}\) sufficiently small for all the following requirements. On each ordinary turn there is an actual price \(q_i\) such that
\[
    d_i\le q_i\le H,\qquad q_i-2d_i\ \ge\
                      \theta\min(p_i,H)-C_*z_i.                 \tag{4}
\]
For \(p_i\le H\) use the maximum. Otherwise apply [the factor-two theorem](radial_jump_gap.md#1-statement) in this cell at target H. Its additive term at exponent \(\epsilon/2\) is \(O_\epsilon(z_i+n^{\epsilon/2})\), less than \(H/4\) for sufficiently small \(c_{\lambda,\epsilon}\) and sufficiently large n. The actual minimum satisfies \(d_i\le H/40\). Thus some price is between \(H/3\) and H by testing the consecutive prices bracketing H if necessary. Choose it to obtain (4). In this second case use [the cheap unit argument](radial_local_differences.md#5-ordinary-counts-extremes-and-unit-changes) at this attained price, decreasing the fixed coefficient further if necessary. Its threshold is also \(O_\epsilon(1+z_i+n^{\epsilon/2})\). Hence every eligible ordinary seed turn can give a unit pair at cost at most \(10\min(p_i,H)\).

If \(|E|\ge\lambda l/2\), then \(l^2=O_{\lambda,\epsilon}(\sum_{i\in E}(d_i+z_i))\) and the general estimate follows. Otherwise use the H smallest \(\min(p_i,H)\) among eligible ordinary turns as a reserve. Write \(P=\sum_{i\notin E}\min(p_i,H)\). The sum R of these H smaller values satisfies \(R\le(2\sigma/\lambda)P\). The unit pairs give a full integer interval of width H with lower end at most \(10R\). For every remaining ordinary turn use just \(d_i,q_i\). The two translates of the present interval overlap or touch since \(q_i-d_i\le H\). Use the minima on E.

This is a genuine interval of physical cycle lengths, so its upper endpoint minus twice its lower endpoint is negative. By (4) it is at least
\[
               \theta(P-R)-10R-C_*\sum z_i -F-\sum_{i\in E}d_i.
\]
The coefficient of P before the other charges is greater than \(\theta/2\). Multiply by \(l/H=O_\lambda(1)\) and include the exceptional turns at expense \(O_{\lambda,\epsilon}(\sum_{i\in E}(z_i+d_i))\). This proves (2) with the stated distinction of constants. Neither end of a large turn was changed when constructing the reserve.

## 3. A bounded-port application at all growing orders

Take a graph X as in §1 with at most one original low site and high sites independent, for instance a 2-connected minimum at the edge tie-break. For each **fixed** B there is a finite threshold \(v_B\) as follows. Contract any disjoint family of induced 2-connected cells of orders in \([v_B,N)\) having at most B ports each. Omit unassigned sites, retaining every edge between different cells. Then the circumference of this multigraph is
\[
                                     n^{o(1)}.                  \tag{5}
\]
In particular no relation at all between a cell's largest price and its physical order is needed. This is an upper estimate, allowing every fixed exponent with its own order threshold.

For a contrary circuit of length \(l\ge n^\epsilon\), \(F=l\) and at least \(l/2\) turns have distinct ports by [the critical-end argument](cell_separator.md#1-the-contraction-has-bounded-circumference). All internal low counts are at most \(B+1\). Thus E is empty. Estimate (2) gives
\[
                               \sum_i\min(p_i,l)\le C(B+2)l
\]
with C independent of \(\epsilon\). Choose an integer \(k>4C(B+2)\). In each cell with distinct ports take these as the two labels in [the adjustable pair test](shared_label_connectivity.md#1-the-statement), now at k. For sufficiently large \(v_B\) the whole through core exceeds its linear bound on failure. Thus \(p_i\ge k\) at every such visit. The lower estimate \(kl/2\) contradicts the last display. In particular one fixed choice of \(v_B\) works before all the exponent choices.

As before the induced union has a separator separating **whole cells** apart from the cells meeting the separator, now at cost \(n^{o(1)}\) sites. More exactly [the centroid conclusion](cell_separator.md#2-width-actual-separation-and-a-lower-bill) applies with \(r=B+1,\ L=n^{o(1)}\). At a parent F of order m covered to at least \(3/4\) by cells each of order at most \(m/2\), if \(\alpha(F)m\ge n^\rho\) for any fixed \(\rho>0\), their outside neighbors in F must include at least
\[
                            (1/8-o(1))\alpha(F)m
\]
**distinct physical sites**. This applies also to volume-weighted lower tests whose sites outside the cells are concentrated at hubs. It does not identify a family of disjoint closed cells in an arbitrary minimum.

## 4. What growing port counts would have to pay

More generally require \(|K_i|\ge C_0(1+z_i)\) for each cell and \(b_i\le C n^\zeta\) for \(\zeta<1\). In any quotient circuit of length \(l\ge n^{\zeta+\epsilon}\) with only these cells, at least \(l/2\) turns use different sites, E is empty and
\[
             \sum_{\text{different ports}}\min(p_i,l)
                              \le C'\sum_{i=1}^l(1+z_i).        \tag{6}
\]
Thus if every cell has circumference at least \(A n^\zeta\) for a sufficiently large fixed A depending on C, the quotient circumference is at most \(n^{\zeta+o(1)}\). Here \(z_i\le b_i+1\), and the two disjoint approaches give \(p_i\ge A n^\zeta/2\) at distinct ports. For \(\zeta>0\) the cell order condition can also be guaranteed by this choice of A. The physical centroid cost in this case is at most \(n^{2\zeta+o(1)}\) plus exterior names. The constant-quotient proof applies earlier if the circumference is above \(n^{\zeta+\epsilon}\) with fixed power room on [the damage-sensitive inputs](expander_damage_gap.md#7-consequence-for-sparse-boundary-cells). The present argument needs only a sufficiently large constant factor and does not use those inputs.

For clarity, (6) charges only actual low sites to its right hand side. The condition making E empty also requires control on the minima. A large order alone cannot be used to infer a large circumference at growing B by the fixed-k argument in §3. [Finite controls](cell_clip_check.py) and [receipt](cell_clip_check.txt) exercise the two price choices and the distinct-port charge.

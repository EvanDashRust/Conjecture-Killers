# Pass 523 — Global short-parent switch budget, near-return parity, and an exact pentagon-cell descent

30 December 2026 UTC. This pass combines Mabel's new [short optimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/short_optimum.md) with [Pass 522](Pass-522.md). It removes the artificial upper cutoff in the far-switch packing estimate and quantifies the price of ignoring the truly large parents. In a complementary exact descent, a quotient made entirely of disjoint pentagons with private uniform seams always transfers a quotient dyadic to a physical dyadic, at factor **two or four depending on the circuit**. No fixed per-incidence turn calibration or prescribed port ordering is required. This strengthens one specific cell family of Mabel's [variable-turn models](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/turn_models.md), not the unrestricted conjecture.

## 1. Very few contaminating components at a global optimum

Let G be finite, simple, dyadic-free, of order at most N, and of physical circumference at most \(c\ge3\). Let X, of x vertices, include every original low-degree site. Use a nonempty cut (pad X if needed). Let \(\mathcal P\) maximize the **number** of disjoint cycles of length at least \(L\ge4\) in \(G-X\), with no upper limit. For the near-return test later, choose maximum total perimeter among such packings. The first arguments work with any tie-break.

Use \(K_0=C L^d\log_2(2c)\), increased to L, and the polynomial A(L) in [short optimum §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/short_optimum.md). Put \(R=4A(K_0+1)\) or any greater threshold. Let W consist of all the **short** packing members, of lengths at most R; write \(s=|W|\), r for their count. The remaining members are the large parents, of count k and total length M. Set \(S=X\cup W\), \(h=x+s\).

There are no large members meeting S. Choose any maximal packing of cycles in the small band \([L,K_0]\) in \(G-S\). It has at most k members, since otherwise replacing all k large parents and keeping the old short parents would increase the global packing count. Put their sites into a further set Z of order at most \(K_0 k\). All components of \(G-S-Z\) miss that small band. By Mabel's local incidence-width payment on the original large parent cycles (with possibly some vertices in Z) we get
\[
                 M\le A(h+K_0 k),\qquad kR<M\ \ (k>0).
\]
In particular
\[
           k\le \frac{Ah}{R-AK_0}\le \frac{h}{3K_0+4},
                \qquad M\le \frac{R}{R-AK_0}Ah
                                \le\frac43 Ah.                \tag{1}
\]
Here h is nonempty, so no padding term is needed. The strict inequality is irrelevant when k=0.

A component U of \(G-S\) is called **contaminated** if it contains any vertex of a large parent. That parent lies wholly inside U, since it is disjoint from S and connected. Thus there are at most k contaminated components, even if many parents share one component. A clean component avoids the entire old packing, and hence has circumference below L by its global maximality. Notice the difference from using the whole packing perimeter in every price estimate: the boundary being charged is just h, not \(M+h\), and the number of omitted contaminated components is only \(O(h/K_0)\).

## 2. Far-switch density with no long-parent price penalty

Choose one physical path switch per selected component of \(G-S\), each with both tips in W and all tips distinct across the bank. Its two available path lengths differ by one or two. Recall [preferred exit](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/preferred_exit.md) supplies such a switch in a cyclic U starting at any preferred label, and in a tree U starting at a repeated-incidence preferred label, though its other label may lie outside W or collide with other choices. These issues are not assumed solved here.

Discard every selected contaminated component, at cost at most k. All other supports avoid **every** parent, both long and short. For each clean component fix the true maximum \(p_i\) for its two chosen exits through that component. Apply the [local path-price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/local_path_cut.md) on just these marked components off S, with the actual exits prescribed. Every tested component has circumference below L, though the omitted contaminated components need not. There are at most \(s/2\) switches because tips are distinct. We have genuine simultaneous intervals with signed cost
\[
                 2l_i-u_i\le-\eta p_i+e_i,\quad
                  e_i\ge0,\quad \sum_i e_i\le B(L)(s+x),       \tag{2}
\]
where B is polynomial, not polynomial times a circumference factor.

For bin width \(A_0\ge2\), discard errors \(e_i>A_0\); their count is at most \(B(L)(s+x)/A_0\). Project the remaining prices \(p_i>3A_0/\eta\) onto consecutive path bins of at most \(A_0\) sites on each short parent. Their number is at most the number \(v\le s/A_0+r\) of bins: any simple projected circuit has interval excess positive since each turn costs at most \(A_0\), so they make a forest, even with loops or parallels. On the rest the true two-price witnesses have bounded price \(F=\lceil \max(A_0,3A_0/\eta)\rceil\).

A far switch either joins different parents or has both tip distances around one parent at least L. Thin the far bank by \(4L-3\) to obtain all same-parent tips separated in physical circular distance by at least L. In the physical union of selected parents and these connectors every cycle has length at least L. **There is now no upper length condition to verify**, unlike Pass 522. All cycles miss all unselected parents, including the omitted large ones. Thus for a pair of parents the constant rank bounds of [Pass 520 §4](Pass-520.md#4-vanishing-density-for-independently-tipped-far-switches) apply: at most 11 returns on one and at most 31 connectors between two. Remove the at most 11r same-parent returns, thin parallels in the resulting bin graph, and use [adjustable projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/adjustable_projection.md). For the number \(m_f\) of original far switches (including the discarded contaminated ones) we conclude
\[
 m_f\le \frac{x+s}{3K_0+4}
      +\frac{B(L)(s+x)}{A_0}
      +O\!\left(L(s/A_0+r)A_0^{7/9}\log^{14/3}(2A_0)\right).    \tag{3}
\]
Or retain the slightly better first term \(Ah/(R-AK_0)\) for an enlarged R.

For \(x\le s\), fixed L and any \(\epsilon>0\), increase R by a constant factor if necessary and choose \(A_0\) polynomial in \(L+1/\epsilon\) so that
\[
                          m_f\le\epsilon s+C_{\epsilon,L}r.  \tag{4}
\]
The constants multiplying r need not depend on c. Standard \(R=4A(K_0+1)\) already gives a vanishing contamination fraction as c grows. All price errors in (3) are charged only to short-parent mass and X. In particular a few enormous old parents cannot be used to inflate the price budget of many clean components. We still require a matching of tips; preferred-label choice does not guarantee this.

## 3. Two-step as well as unit near returns: finite phase confinement

For a clean switch on one parent, let d be the shorter circular arc between its contacts. Maximum total perimeter among maximum-count packings implies \(p_i\le d\): a longer passage through the clean component joined to the longer parent arc would increase the old perimeter without touching any other member. This assertion requires the perimeter tie-break, and holds without any maximum-price cutoff.

For a near return \(d<L\), its two true lengths \(p,p+\delta\), \(\delta\in\{1,2\}\), give a local shortening menu
\[
                   \{0,b-\delta,b\},\qquad b=d-p,\quad
                                  \delta\le b<L .            \tag{5}
\]
Thin a distinctly tipped near bank to vertex-disjoint shorter arcs at factor \(O(L)\), by the short-arc overlap argument of [Pass 520 §5](Pass-520.md#5-the-near-return-remainder-is-local-and-signed). Different components keep private open supports, so all these shortenings are genuinely simultaneous on that one parent. Let there be \(a_0\ge2L\) such returns and \(T=\sum_i b_i\) their total possible shortening.

* If at least L have unit step, activate L of them and keep their two nonzero-labelled options (the lower may be zero). The reserve supplies an integer interval of width L starting at \(a=\sum_{\rm reserve}(b_i-1)\le L^2\). Use zero or \(b_i\) in every remaining menu. Each translate overlaps the previous interval, giving **every integer in \([a,T]\)**.
* Otherwise there are at least \(L+1\) step-two returns. If there is any available odd shortening in the collection, reserve L step-two returns avoiding one return j with an odd choice \(z\), \(1\le z\le b_j<L\). The reserve supplies a parity progression \([a,a+2L]\) of step two, \(a=\sum_{\rm reserve}(b_i-2)\le L^2\). The choices zero and z of j give both parity classes on the common ordinary interval \([a+z,a+2L]\), of width at least L. Other returns allow zero or their maximum independently, so obtain **every integer from \(a+z\le L^2+L\) through \(T-b_j\ge T-L\)**.
* If no odd shortening exists, every return is step two and every b even. The same reserve gives every **even** integer from \(a\le L^2\) through T, since the remaining shifts are also even and at most L.

Let n be the parent circumference and \(D_0\ge4\) its preceding dyadic. If \(n-D_0\) lies in one of these actual intervals with the required parity, a physical cycle of length \(D_0\) follows. Thus a dense near bank of both types cannot be dismissed as arbitrary menu holes: beyond an explicit \(O(L^2)\) initial collar, there is only the total shortening budget or the single even-parity obstruction. This is a finite arithmetic restriction, not proof that every parent has enough shortening or the required parity.

## 4. Every dyadic quotient circuit of unit-seamed pentagons lifts

Mabel previously proved the stronger unconditional spanning cubic pentagon-factor statement by a longest-path rotation in [pentagon factor](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/pentagon_factor.md), and the physical overlap classification is in [Pass 247](Pass-247.md). The point here is a direct quotient-cycle transfer, independent of the quotient being regular or spanning, under the actual one-defect order comparison.

Let G contain a collection of vertex-disjoint physical pentagons. Select actual unit edges between distinct pentagons as seams, with each used seam contact on a pentagon distinct. Unused graph edges may simply be omitted from this test. Form the multigraph Q of the pentagon cells and the selected intercell edges.

**Claim.** Any simple circuit of Q having \(k=2^j\) edges for \(j\ge1\), including a parallel pair as k=2, lifts to a genuine simple physical cycle of length **either \(2k\) or \(4k\)**. No assignment of a fixed toll at the incidences is required, and there is no condition on the cyclic ordering of ports or on how many seam incidences each pentagon has (at most five when tips are distinct).

Proof: the two contacts at each visited cell have shorter distance one or two on that pentagon. Count a cells with adjacent pair, b with nonadjacent pair, so \(a+b=k\). Along the lifted circuit each cell is used only once; either arc on it gives a simple actual turn. Including its following unit seam, the available per-cell costs are
\[
                     \{2,5\}\ (a\text{ cells}),\qquad
                     \{3,4\}\ (b\text{ cells}).
\]
If \(b=0\), take every shorter arc; physical total \(2k\) is a power of two at least four. Otherwise want total \(4k\). Start with all longer arcs, total \(5a+4b=4k+a\). Switching one adjacent-type cell subtracts three; switching one nonadjacent-type cell subtracts one. Set \(u=\lfloor a/3\rfloor\) and \(v=a-3u\in\{0,1,2\}\). If \(b\ge2\) then \(v\le b\). If \(b=1\) then \(a=k-1\) and \(k=2^j\) is either one or two modulo three, hence \(a\bmod3\in\{0,1\}\) and again \(v\le b\). We can therefore subtract exactly a via u adjacent and v nonadjacent cells, giving \(4k\). The turns remain disjoint because the cells themselves are disjoint and each quotient circuit uses a cell once. For the parallel-pair case the two unit seams are distinct and both contacts on each pentagon distinct, so the same concatenation is a physical simple cycle. This proves the claim.

In particular if G is dyadic-free, Q is simple (no parallel pair and no intra-cell seam is used) and dyadic-free. Its order is strictly below N as soon as it has vertices, since each pentagon uses five original vertices and \(n\le N\). Therefore Q is 2-degenerate. **No dyadic-free minimal graph admits such a pentagon-cell quotient of minimum degree three**, or even minimum degree two with at most one bivalent vertex. This is a uniform rule for transferring *an arbitrary dyadic quotient circuit* in this cell family; it uses the existing one-defect comparison rather than the prior stronger unconditional factor theorem's longest-path proof. It also holds if every internal pentagon edge and each seam is instead a genuine private strand of common power-of-two price g; the physical cycles above acquire the common factor g.

### Boundary consequence for cubic hosts

Assume G has maximum degree three and all vertices cubic except for at most one bivalent. Take any \(q\ge2\) disjoint pentagons and all actual edges between them as seams. An extra chord within a pentagon would give a physical square and is absent. Every seam contact is distinct because each cycle vertex already uses its two cycle edges. Hence there are at most \(2q-3\) inter-pentagon edges. The total incidence count on external edges out of the pentagons is at least \(5q-1\), so at least \(q+5\) edges go from them to vertices outside their union. If the host is exactly cubic the bound is \(q+6\). With n the host order, the outside population is at least \(n/16\) (indeed \((n+25)/16\) in the first case under q>=2). This is an explicit density loss for a disjoint pentagon factor; it does not rely on covering a high-degree hub by an arbitrary small cell. High-degree outside sites need a separate counting argument.

## 5. A mixed small-cell calibration with adjustable seams

A related direct descent allows **both triangles and pentagons** as cells. Require distinct physical seam contacts on each cell; between any two different cells a seam is a private actual path with two options of lengths 2 and 3, both missing all other cells and seams internally. For every visited cell choose its shorter cycle turn, of length one or two. Choose the following seam to have length \(4-\text{turn}\), allowed independently on every seam. Thus any simple quotient circuit of k cells lifts to length exactly \(4k\), including a parallel pair. This supplies the same small-order contradiction for a minimum-degree-three quotient, without requiring each cell to be the same size or assigning fixed half-incidence numbers. More generally, any pair of distinct contacts with a physical path of length one or two works with those seam menus; for repeated tips a length-four seam choice must be available at zero turns. If a common dyadic D and an actual interval of seam lengths \([D-U,D]\) are available for each edge, any chosen cell turn in \([0,U]\) can be compensated exactly. These are sufficient local supply tests only.

The pentagon theorem of §4 is stronger in the absence of those interval seams: it needs just unit edges and exploits the dyadic quotient cycle count mod three. This illustrates why seeking a uniform multiplier at every port ordering can miss a valid exact-power descent.

## 6. Mixed pentagon/overlap menu arithmetic, with an explicit one-turn obstruction

Use the exact augmented turn menus from [Pass 247 §2](Pass-247.md#2-exact-physical-turn-menus) for the seven triangle/pentagon overlap classes. Omit isolated triangles T for this particular calculation, and count one seam per visited cell as in that table. Every turn in the other six types has one of the following three properties:

* G: menu contains \(\{2,5\}\) (ignore any additional choices);
* C: menu contains \(\{3,5,6\}\), and neither previous classification nor the next is needed;
* N: menu contains 4 and at least one of 3 and 5.

This covers the listed menus without inventing a different turn at any actual pair. On a quotient dyadic circuit of k cells use deviations from target price 4. The G menu gives \(\{-2,+1\}\), the C menu gives \(\{-1,+1,+2\}\), and N offers zero and at least one of the two unit changes. Let their counts be a,b,d. If \(b+d=0\), take price two everywhere: total \(2k\).

If \(b+d\ge2\), total \(4k\) is always available:

* At \(b\ge2\), the sumset of the b C deviations contains \(\{0,1,2\}\): this holds for two, and adding another \(-1\) or \(+1\) preserves those choices. The G turns can contribute \(a-3\lceil a/3\rceil\in\{0,-1,-2\}\), using at most a short choices. N turns contribute zero.
* At \(b=1,d\ge1\), adjust the G turns to \(+1\) if \(a\equiv1\pmod3\), or \(-1\) if \(a\equiv2\pmod3\), and cancel with the C turn. If \(a\equiv0\), use zero G contribution and a unit change at one N turn, canceling it with the opposite unit at C.
* At \(b=0,d\ge2\), if two N turns have the same unit sign, their available sum includes zero, that sign and twice it. Choose G deviation in the opposite-direction residue set of size three by rounding the count of short choices up or down. If the two N turns have opposite signs, the sumset contains \(\{-1,0,1\}\), which also cancels a representative G residue.

If there is exactly one exceptional turn (\(b+d=1\)), \(a=k-1\) is zero or one modulo three because k is a power of two. With N as the single exception, a zero G residue works, and a residue one is canceled if N admits price 3 (or price 6, by rounding the G contribution down to \(-2\)). With C as the single exception, residue one works using price 3; residue zero need not. In fact three G menus \(\{2,5\}\) and one C menu \(\{3,5,6\}\) on a four-cycle have total range nine through 21 and omit sixteen. Seven G menus and one N menu \(\{4,5\}\) on an eight-cycle omit 32. These finite failures are menu data, not counterexamples to the graph problem; extra available paths or another quotient circuit may repair them.

Thus a dyadic quotient circuit in the non-T overlap assembly is directly transferable if it has no such single exceptional turn, or has at least two exceptions. The remaining single-turn cases are explicit, and the pure pentagon result is a special all-circuit case. The controls replay the arithmetic on the actual reduced menu sets. We do not infer that a smaller quotient is forced to have a dyadic circuit visiting two exceptional turns, or conclude absence of all mixed assemblies from this test.

## Status

Mabel's global short-parent theorem resolves the broad upper-band rank issue of Pass 522 when supports avoid all other parents. Equation (3) explicitly pays for the components that can interact with the neglected long ones. The expanded near-return law now accommodates the two-step choices in preferred exit. The pentagon transfer is a separate closing mechanism for a real cell family, with a new quantitative boundary condition for cubic hosts. A universal supply of these cells and seams, or of a sufficiently dense independent switch bank, remains open. No unrestricted ceiling or new Lean closure is claimed.

# Polynomial losses in expansion now require a growing stable modulus

31 December 2026 UTC. This extends [the linear-rate comparison](weighted_linear_closure.md) into a power range of vanishing expansion by using [short terminal prices](short_power_scales.md). No upper order comparison is made on the graph obtained by physically merging different labels and pretending its cycles were original cycles.

## 1. Statement

Fix finite \(D\ge1\). For some \(\epsilon_D>0\) the following holds. Let the logical graph of order n, its private physical slots and the true degree and order conditions satisfy [the genuine weighted assumptions](weighted_modulus_three.md#1-setting). Allow expansion \(\alpha\ge n^{-\epsilon_D}\). Assume
\[
                     \max_e p_e\le n^{1+o(1)},\qquad
                      |G_e|\le n^D
\]
for each whole physical slot \(G_e\). A more general version, below, counts the slots whose individual raw constituents violate the order hypothesis. The price bound holds at a logical opening from a derivation with \(M\le n^{1+o(1)}\) by [the ordinary price bound](shadow_prices.md#1-results-and-scope). The physical expansion is only required to be strictly below N. The comparison does not require the full physical graph to have expansion.

Use \(t=\lceil n^{\epsilon_D}\rceil\), decreased in exponent beforehand so \(t\le n^{1/1000}\) eventually. Use weighted pruning with t, then the stable theorem as in [weighted receiver mass](weighted_receiver_mass.md). Then the stable modulus H must tend to infinity. In fact for some unbounded function \(h_D(n)\), for **each** fixed T the conclusion \(H>T\) holds beyond a threshold depending on D and T and on the upper price tail. Equivalently one can take \(H>h_D(n)\) using the explicit weakening \(p_e\le n^{1+\theta_D}\) from Section 2. This is not an explicit power bound on H.

## 2. An arm with a cheap correction

We give the exponents in the order needed. With the scale exponent \(2D+2\), take \(r_0\le10^{-6}\) from [signed growth](geodesic_power_growth.md#1-statement). Put \(\mu=r_0/8\), take \(\sigma>0\) supplied by [the fixed-modulus result](short_power_scales.md#2-a-fixed-modulus-application) with those parameters, and decrease \(\sigma\) to at most \(r_0/100\). Choose
\[
              \theta_D=\sigma/100,\qquad
              0<\epsilon_D<\theta_D/1000,\qquad
              P=n^{1+2\theta_D}.
\]
Assume \(p_e\le n^{1+\theta_D}\). The choices above do not depend on h in the fixed-modulus argument. The thresholds on n do.

By [the expensive-arm construction](weighted_receiver_mass.md#4-many-separated-expensive-arms), with \(R=\lceil3\sqrt t\rceil\), there are \(\Omega(n/R^2)\) records with private arm systems off the actual label set K. We can use either the path or matching construction there. Each record starts at a station i in a central link of price l, at a specified position of a chosen bare passage. The arm to its **actual** K label uses at most \(20R^2+2\) logical edges. Its full menu U on that one route satisfies
\[
   b=\max U\ge c n/R^{16},\qquad E(U)<R^5 .
\]
The second condition costs a negligible number of records by [Section 6 there](weighted_receiver_mass.md#6-a-large-weak-slot-and-a-private-descendant). Each maximum is below \(P/3\) eventually. The stable path upper endpoint can be taken as \(n_0/R^{14}\), with \(n_0\sim n\).

Here is a uniform estimate on one arm. For every constituent edge slot e put \(d_e=\min A_e\) and \(E_e=E(A_e)\). Its physical graph is connected with at most two low sites, of order at most \(P^{2D+2}\). Hence
\[
             E_e\ge\lambda d_e-(1+\lambda)P^{1-r_0}.
\]
This follows by the signed theorem for \(d_e\ge P^{1-r_0}\) and by the minimum singleton otherwise. Since intervals on the slots add independently, we have
\[
                 \min U\ \le C(R^5+R^2 P^{1-r_0})
                                =o(P^{1-2\mu}).                    \tag{1}
\]
All steps refer to the one genuine arm with the recorded last label.

As in [the large raw selection](weighted_linear_closure.md#3-an-individual-large-raw-on-the-selected-arm), some raw body X on this arm has maximum \(p_X\gtrsim b\). The argument allows \(O(R^2)\) extra bare steps: after unpacking the k independent raws the unit count is at most \(k+20R^2+2\), with \(R^2=o(b)\). If \(p_X=o(b)\), unequal interpolation and the two-unit margin still give \(E(U)\gtrsim b\). Thus \(p_X\ge P^{1-\sigma/2}\) eventually. Its circumference is at most \(2p_X<P\), and
\[
                        E(X)\le E(U)+\min U\le P^{1-\mu}
\]
by fixing minima on the other terms. The hypothesis \(|X|\le P^{2D+2}\) follows from the slot order bound. [Short fixed-modulus prices](short_power_scales.md) apply at normalization P, giving every residue of X modulo each fixed h at cost at most \(P^{1-\sigma}\). Holding all the other raw prices at their minima gives all these residues in U at costs
\[
                     O(P^{1-\sigma})=o(n_0/R^{14}).
\]
This is a power saving relative to the available stable range. The true expense of an activated slot can be larger than that range.

## 3. Closing

If H stayed bounded along a subsequence, take \(h=H\) in the preceding test. Take two records in different, suitably separated links at the same label. When using the path case one may first keep one record per link and a matching among successive links at a loss \(O(R^2)\). With bounded H the matching argument of [receiver mass Section 4](weighted_receiver_mass.md#4-many-separated-expensive-arms) also works directly, extending the constant 1000 there if needed. The \(O(R^{325})\) labels and the matching size \(\Omega(n/R^4)\) leave more than \(R^{10}\) records at a single label. The [two-link avoidance test](outside_residues.md#two-slots-and-an-actual-shared-label) therefore gives two suitable links.

Choose either approach from each station to its designated exterior anchor. Their bare costs are \(O(R^2)\). Choose a dyadic between \(n_0/(4R^{14})\) and \(n_0/(2R^{14})\). The two true arm costs can be selected so that subtracting them and the two short approaches leaves a price in the prescribed anchor class modulo H. The remaining price is in \([R^{40},n_0/R^{14}]\). Take that prescribed path off both links. This gives a genuine dyadic cycle, proving the claim.

For bounded H one can therefore drop the physical order premise and instead conclude that, among these \(\Omega(n/R^2)\) private selected arms, all but \(o(n/R^2)\) carry an individual raw of order above \(n^D\). In this last formulation the use of (1) requires care: the other edge slots of that arm might fail the volume test. A direct proof is to discard from the attempted correction all arms having **any** raw above \(n^D\). On each of the remaining arms the edge-slot order is at most \(O(n^{D+1+\theta_D})\), since a slot has at most \(p_e\) raw terms and at most one more unit than terms. This is within \(P^{2D+2}\) as required. The argument then bounds the number of remaining arms. Their expensive raw need not be the one attaining the largest price in an arm whose volume test failed.

This does not eliminate the case of a diverging stable modulus. In particular no claim of price correction modulo \(n^{\epsilon_D}\) follows merely by changing the fixed h after an asymptotic proof.

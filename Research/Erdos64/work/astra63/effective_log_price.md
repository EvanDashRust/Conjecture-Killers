# Effective subexponential pricing in the largest logical order

This supplies a numerical substitute for using an **unknown** multiplicative detour margin in a feedback bound. It uses the [whole-circuit calculation](whole_circuit_width.md), [weighted turn charge](weighted_turn_charge.md), [component offsets](component_offsets.md) and the [finite height and antichain proof](exceptional_price_bound.md). Bounds are intentionally coarse.

Work at a least ordinary failure of the [two-lead weak singleton test](bounded_gap_singleton.md) below the one-defect order N. Suppose all raw menus including the root in its actual derivation have successive differences at most R times the earlier price, for integer \(R\ge1\). Let b be the **largest order** of an opened rigid atom in the whole derivation. The largest logical circumference M is at most b, but need not be comparable. Every opening has at most \(2b\) real slots by logical 2-degeneracy. Every nonbare slot has an interval \([l,2l+1]\), of width \(w=l+1\). Choose the widest such interval on each slot, using width zero for bare. Let W be the maximum of one and all these widths. Let P bound all actual maximum prices, including the root terminal maximum.

## Result

For each integer \(u\ge1\) define
\[
 d=10000u,\quad T=2^{2d},\quad J=16dT,\quad
 c=1000R,\quad D=cb,\quad r=\lceil\log_2(1+c)\rceil .
\]
Then
\[
 \begin{split}
                    W&\le D^{J+3}(1+c)^{6300T+b/u},             \tag{1}\\
                    P&=2^{40}(4R)^2(b^2W)^9
                          \quad\text{is sufficient},            \tag{2}\\
 \log_2(2+P)&\le \Lambda(1+\log_2 b)+9rb/u,\quad
          \Lambda=100(r+1)(J+6300T+10).                         \tag{3}
 \end{split}
\]
Thus the logarithmic price divided by b goes to zero with an effective threshold for every fixed R. This is weaker in growth rate than the [bound using the detour margin](exceptional_price_bound.md), but it has no unknown constant.

## Only a small fraction of widths can exceed a polynomial

Fix one opening on at most b vertices. Among the J disjoint bands
\((D^i,D^{i+1}]\), \(1\le i\le J\), choose one containing at most \(2b/J\) widths. Delete those logical edges and mark their ends, the two incoming ends and up to one padding site so the number of marks is at most
\(z=3+4b/J\).
Every unmarked set has three outside neighbors. Use all widths above \(D^{i+1}\) as links. The rest are light, with bare price one or chosen interval of lower cost at most \(D^i\) and upper at most \(2D^i\). We show that the number of links is at most \(6300T+b/u\).

For clarity this is a weighted application, without restoring the unknown light volumes. Represent each light edge by a private unit path at its lower cost **only in the price calculation**. On each simple projected circuit after contracting light components, the shortest light turns total at most \(bD^i\), since each visited component is used only once and the lift uses at most b logical edges. The sum of link widths exceeds a hundred times this bound. Thus [whole-circuit interpolation](whole_circuit_width.md#interpolation) supplies additive preceding powers on shortest lifts and the lower inequality on every simple circuit using links, even with repeated visits to components. Subtract the link lows from the assigned coefficients. On any simple projected circuit, turns at maximum chosen upper costs total at most \(2bD^i\). The shift from the shortest lower lift cannot change the dyadic band since it is smaller than the available link width and the two intervals overlap. The upper endpoint on that lift must stay strictly below twice the assigned power. Each link pays excess one, so this gives exactly the upper inequality of [the weighted turn test](weighted_turn_charge.md#statement). Equivalently make the same argument on **each retained subgraph** used for the distance trimming. No lower-degree or connectivity comparison is applied to a unit subdivision.

Take ordinary distance levels from all link ends in the logical graph after the band deletion. For some \(1\le t\le T\), level t contains at most \(b/(dt)\) sites by summing the harmonic series, since \(\sum_{j\le T}1/j>d\). If there are no links the claim is immediate. Keep through that level and mark it. All links remain, and every surviving site is within t steps of a link end or mark. The same price comparison just proved applies afresh since the bounds are unchanged. By [the harmonic estimate](harmonic_neighborhood.md),
\[
   \#\{\text{links}\}\le2100t(z+b/(dt))
                     \le6300T+2100(4Tb/J+b/d)
                     \le6300T+b/u .
\]
Thus there are at most this many widths above \(D^{J+1}\) in the original opening. This part uses only the weak interval tests and the logical geometry. In particular it requires no size estimate on a bare turning component or its diameter in physical units.

## A bound from the sum below a cut, instead of the number of bands

Return to the **original** opening with every slot present. Sort the positive widths \(w_1\le\cdots\le w_m\), and put \(S_i=b^2+\sum_{j\le i}w_j\). For \(0\le i<m\) we claim
\[
                              w_{i+1}\le cS_i.                   \tag{4}
\]
Suppose not, and use the last \(m-i\) slots as links. Reserve the widest interval, of width \(w_m\), on a circuit through its edge and any fixed nonbare light slot f. Such a circuit exists by 2-connectivity of the opened atom. Then \(d_f=\min A_f\le w_f\le w_m/(4R)\). Any gap exceeding \(w_m+1\) on f would have preceding price \(x>w_m/R\). Using the prefix through the first such gap with the reserve would give excess greater than \(w_m/(2R)> b\) just on f. All other terms on the circuit can supply at least minus one each. This would hit a dyadic. Hence the whole price range on f can be absorbed into the reserve and \(p_f-2d_f\le b\), by the [same circuit proof](bounded_gap_singleton.md#a-width-bound-on-the-whole-opened-atom). No numerical margin was used.

Restore all light slots **in full**. Their cost in any simple lift of a projected circuit is at most
\[
             \sum_{f\text{ used, light}}p_f
                   \le b^2+2\sum_{j\le i}w_j\le2S_i .
\]
This counts at most b light traversals, since each is a private two-terminal slot and a simple lift does not repeat an anchor. Every projected circuit has link width above \(100(2S_i)\). Use [the whole-circuit bound](whole_circuit_width.md) once more. The longest turns remain in the band by the same overlap argument, now on actual physical paths. The resulting inequalities contradict [component offsets](component_offsets.md#statement) including its strict single-link case. Here the restored light graph has its comparison below N, the marker restores the anchor cut condition and [partial expansion is 2-connected](connected_exterior.md). No selected-width estimate is substituted for an actual maximum at this step. This proves (4).

The widths up to \(D^{J+1}\) contribute, including the initial \(b^2\), at most \(D^{J+3}\) since \(m\le2b\). Each remaining term multiplies the running total by at most \(1+c\), by (4). Apply the just-proved count to get (1) at this opening. Since b was common to all openings, it gives the same bound on W without multiplying by the number of atoms.

## The hierarchy and the logarithm

Use [the clock and antichain proof](exceptional_price_bound.md#an-antichain-bound-and-the-maximum) with baseline budget \(T_0=b^2W\), height allowance \(128T_0^2\) and
\[
         A_0=(128T_0^2+1)T_0\le129T_0^3,\qquad s_0=4R .
\]
It gives a final sum of at most \(A_0K_0\) terms, each at most \(8A_0+8\). The explicit antichain number there satisfies
\[
 K_0=8+4s_0\big(\lceil\log_2(s_0(A_0+3))\rceil+
             1+\lceil\log_2(4s_0)\rceil\big)\le128s_0^2 A_0 .
\]
The small-root case satisfies the same upper bound. Since any specified descendant maximum can be used on a terminal path through all its ancestors, \(2048s_0^2 A_0^3\) bounds every price, proving (2). Taking logarithms using \(\log_2 D\le r+\log_2 b\), \(2+P\le2P\), and (1) gives (3).

This numerical estimate depends on the two step inputs and the one-defect comparison used by the clock. It does not rely on a recursive invocation of the regional rounds. In particular \(u\) can be fixed **after** a required coefficient for \(\log(2+P)\) has been obtained independently.

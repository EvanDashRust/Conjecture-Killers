# Trimming true prices at large ratio without any raw interval hypothesis

29 December 2026 UTC. Written result using [the physical slot model](general_pole_geometry.md), [the one-defect comparison](terminal_comparison.md) and [the explicit sum interval](route_trim.md#an-explicit-interval-loss). The new comparison preserves the **whole** menu of every omitted raw body. An exterior slot of enormous cost need not have even one interval of positive excess.

## Setup

Use a simple circuit of j slots in an actual physical derivation below N. An actual parallel pair at a dipole is allowed. A slot is bare (one unit) or a series of 2-connected dyadic-free ordinary bodies with distinct bivalent poles and all other sites full, with each internal join and outer lead either one physical edge or an identification. Supports of slots on the circuit are private except at their named ends. Take \(p_i,d_i\) to be the longest and shortest true prices of slot i. We require only the order of the physical circuit support to be at most N, but each body and slot used in the individual comparisons must be strictly smaller. These hypotheses hold in a derivation strictly below N.

If there is any nonbare slot fix an ordinary donor P of order v below N, with minimum through price a. Put
\[
                   R=\frac v{a+1},\qquad
                   E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil).
\]
Here \(R>2\) by [the three-edge margin](full_third.md) and the order needed by a longest path. The [ordinary bare leaf](ratio_donors.md#fix-the-donor-before-the-gap-threshold) can supply absolute bounds on v and R even without a passing raw test. Indeed in any finite nonempty derivation one can descend to a childless body. A parallel node cannot be childless by physical simplicity, and a childless rigid node is an entirely bare graph completed to a simple 3-connected graph by adding the marker. Apply [embedded loss](embedded_loss.md) with its two poles marked. This does not require that the chosen donor be present on this particular circuit.

## A bound for every subfamily

Let S be **any** set of nonbare slots with \(p_i\le H\), for an integer \(H\ge1\). Then
\[
              \sum_{i\in S}(p_i-Rd_i)
               \le (R-1)j+(R+1)E(H)+3v .                     \tag{1}
\]
One may select just the positive contributions. There is no restriction on maxima, minima or ratios at the omitted slots.

Write \(D=\sum_S d_i,\ B=\sum_S p_i,\ E=E(H)\). By the explicit loss lemma the selected sum includes every integer in \([D+E,B-E]\), with nothing inferred if this interval is empty. This uses the unit pair and signed-count hypotheses on individual genuine menus. It holds simultaneously and independently of the exterior choices.

Unpack every omitted nonbare slot into its raw bodies. Denote the k resulting bodies by \(Y_i\), with order \(v_i\) and raw menu \(A_i\) (no leads). Write u for all the remaining actual unit edges outside S and these k bodies. A series of h bodies has at most \(h+1\) unit joins and leads, so \(u\le k+j\), including the bare edges. Put
\[
                   \ell=\min(u,k),\qquad w=u-\ell\le j.
\]
Thus every length in
\[
                    \sum_{i=1}^k A_i+\ell+[w+D+E,w+B-E]       \tag{2}
\]
is realized by a genuine cycle in the original graph. The physical support has at least
\[
                    \sum_{i=1}^k(v_i-1)+\ell+w+B              \tag{3}
\]
sites. To see this, keep all the omitted bodies, choose maxima on S and retain the rest of the circuit. In a cyclic concatenation each segment on v vertices contributes \(v-1\) sites, and each unit connector contributes one. This counts an identification just once, including an identified intermediate joint on a slot.

Set
\[
                     t=\max\{3,\lceil(w+D+E)/(a+1)\rceil\}.
\]
If \(w+B-E>tv\), build a comparison from fresh copies of the k bodies and t copies of P, in any cyclic order. Use a unit join at exactly \(\ell+t\) consecutive-body interfaces and identify the two meeting poles at the remaining \(k-\ell\) interfaces. There are at least three bodies. No two meet in more than a single joint, no two new edges duplicate one another or an old edge, and the result is simple. Every pole has degree three at a join or four at an identification. Every other site is full.

The comparison has order \(\sum_i(v_i-1)+\ell+tv\), strictly less than (3). It must contain a dyadic cycle. No cycle in an individual body qualifies. A cycle using more than one part must go all the way around the chain, by the two distinct poles of each body and simplicity. In particular it traverses every donor exactly once. The donor total with t of the join costs lies in
\[
                [t(a+1),tv]\subseteq[w+D+E,w+B-E].
\]
Consequently this dyadic occurs in (2), impossible. The donor copies have served only in a smaller comparison. On the original support (2) uses the indicated ordinary exterior transits together with the selected sum interval, with no attempt to preserve the donor wiring.

We obtain \(w+B-E\le tv\le R(w+D+E)+3v\), proving (1).

### A version independent of slot boundaries

In fact, take any k such raw bodies and a nonnegative integer u. Suppose an original support of order at most N has at least \(\sum_i(v_i-1)+u+B\) sites, and genuinely realizes **every** length
\[
                      \sum_i A_i+u+[D,B]
\]
by a simple cycle, with \(0\le D\le B\). Then
\[
                  B-RD\le(R-1)(u-k)_++3v .                    \tag{4}
\]
The same comparison applies with \(E=0\). If the order lower bound is verified for one realization using all the raw bodies with their full interiors available, the other realizations need only be individually simple. This allows alternative layouts, provided the stated sumset inclusion holds. It does not permit splicing a cost list from incompatible visits.

## Trimming

Let \(P_*=\max_i p_i\), and for fixed \(0<\epsilon\le1\) select slots with
\[
                       p_i\ge(1+\epsilon)R d_i .               \tag{5}
\]
Each contributes at least \(\epsilon p_i/2\) in (1). On this family, after omitting \(O_{v,\epsilon}(\log^2(2P_*))\) largest prices, the sum of **all remaining maxima** is \(O_{v,\epsilon}(j)\).

Indeed let \(T=1+\lceil\log_2(2P_*)\rceil\). Use (1) up to \(H=\lfloor j/T\rfloor\) if positive, capped at \(P_*\). Its loss is \(O(j)\). In each remaining doubling range \(H/2<p_i\le H,\ H\le2P_*\), restricted to the remaining prices, the count is at most
\[
        \frac4{\epsilon H}\big((R-1)j+(R+1)E(H)+3v\big)
                    = O_{v,\epsilon}(T).
\]
Here the nonempty ranges have \(H>j/T\). There are at most T of them. This proves the assertion. Taking \(\epsilon=1\) and [unrestricted true pricing](no_raw_prices.md), with M the maximum opened logical circumference of a genuine derivation, at most \(O(\log^8(2M))\) exceptions per circuit suffice with absolute constants.

### Allowing ratios arbitrarily close to R

The following consequence requires no uniform slack above R. Fix \(H\ge1\). If all slots with \(p_i>H\) are left out, the total of the positive parts of \(p_i-Rd_i\) over **all** remaining slots is
\[
                              O_v(j+H\log(2H)).
\]
In particular, for \(H\log(2H)\le j\) it is \(O_v(j)\). One cannot replace \(p_i\) by \(\min(p_i,H)\) on an omitted slot without further information on its menu.

## Sharper comparison when copy orders fit

Let b be the maximum through price of P. If the freshly constructed graph of order \(\sum_i(v_i-1)+\ell+tv\) is known separately to have order below N, replace R by \((b+1)/(a+1)\) and \(3v\) by \(3(b+1)\) in (1) and (4). Use \(t(b+1)\) as the maximum donor contribution. All other steps are identical.

In a denial sequence of unbounded physical order below N, every finite order comparison is available. Provided an ordinary body exists, let
\[
             \rho=\inf_P\frac{1+\max L(P)}{1+\min L(P)}
\]
over ordinary bodies, with \(L(P)\) their raw terminal spectra. The charged margin gives \(\rho>2\). For any **fixed** \(\eta>0\), choose the donor once with charged ratio below \(\rho+\eta/2\). The same trimming conclusion holds on the entire family \(p_i\ge(\rho+\eta)d_i\), with constants depending on this choice and on \(\eta\). There is no need for attainment of the infimum. This sharpening is conditional on the order test. At an individual finite minimum the unconditional ratio \(v/(a+1)\) requires no such qualification.

## What remains uncontrolled

The trimmed family can be empty. A slot in the complementary family has every relative gap bounded, but its minimum price may grow without bound, and the same may hold for its maximum. Equations (1)–(5) impose no universal bound on the total such minimum price. Taking that sum to be linear in the number of logical sites would bypass the main issue in transferring the earlier ceiling. The specific gain here is the removal of unbounded **ratios** up to a linear price bill and polylogarithmically many exceptions on each circuit, using actual degree and order comparisons throughout.

A separate reviewer checked the comparison geometry and the count of identifications. [Finite controls](check_donor_trim.py) test fresh wiring, rounding, and inclusion with arbitrary exterior totals. [Receipt](check_donor_trim.txt). They do not check the interval lemma or assume any actual ordinary witness.

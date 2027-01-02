# Separating whole access paths by the largest raw ear

2 January 2027 UTC. This gives a simpler choice in [the restart spacing](restart_spacing.md). Different depths can use the very same displacement. The point is to let the proposed shortcut at the largest **raw length** travel through all the later steps of the two access paths. One needs only a small bound on their sum. A short connector ending back near the start of that large ear is charged by a small loss in the separation required at each depth.

## 1. A common displacement rule

Use the tree of bases and intervals there, with a common type at each depth, at most h levels. At a short step take the first \(t-1\) internal sites as before. Each long step i uses one dyadic bin \([M_i,2M_i)\), with \(M_i\ge S\) and \(S\ge 10^6(h+1)^2(t+1)\). Set
\[
                     H_i=\left\lfloor
                           \frac{M_i}{1000(h+1)}\right\rfloor .
\]
Take the active \(t-1\) consecutive sites anywhere within \([H_i,2H_i]\). On entry the start is in its predecessor's active set, or is an original root start. The chosen long ear must be shortest from that start among all ears to a different current base site of price at least t. At a sibling split use different starts and first neighbors at distances above \(40(h+1)t\) off the common base.

At depth j put
\[
                            L_j=(10+4(h-j))t .
\]
For different nodes there, take any sites of the two active intervals and follow the access paths from them back to the last common base \(B_0\) along the earlier prefixes. Omit the final sites in \(B_0\). Each chosen site has distance **greater than \(L_j\)** from the whole opposite truncated path in \(X-V(B_0)\). In particular this supplies the separation required at the incidence tests. Nothing is asserted about intersections of unused ear tails.

The displacement constant may be decreased by any fixed factor if the lower bound on S is correspondingly increased. All requirements here are polynomial in h.

## 2. The shortcut

Induct on j. Each backward access is simple, since new ears have new interiors in their own history. If all steps after the common base are short, the two paths remain within ht steps of the respective first neighbors of the divergent pair, off \(B_0\). The conclusion follows from the sibling separation.

Otherwise choose a long depth k with largest \(M=M_k\) after divergence, including the divergent step itself if long. At that depth the two chosen starts are \(x_1,x_2\). On side i let \(U_i\) be the access **from \(x_i\) forward to its selected final site**, using the prefix of this long ear and then every intervening selected prefix up to depth j. Write \(A_i\) for the earlier access from \(x_i\) back to the first hit of \(B_0\). If k is the divergent depth then \(x_i\in B_0\) and \(A_i\) is trivial. Each \(U_i\) uses at least the first t edges of the chosen long ear. The entire concatenation of \(A_i\) in reverse and \(U_i\) has length at most
\[
                h t +\sum_{\text{long since divergence}}2H_l
                              < M/100 .
\]
In particular \(L_j<M/100\). If k is later than divergence, the induction hypothesis separates \(x_i\) from the opposite \(A_{3-i}\) off its final site by more than
\[
                             L_{k-1}\ge L_j+4t .
\]

Suppose the conclusion fails. We obtain a short simple path beginning at one of \(x_1,x_2\) with **at least t of its own initial edges intact**, as follows.

* If \(U_1,U_2\) meet, use the first meeting on the first path and return on the other to its start. The route is simple. At least one retained prefix has length at least t. Otherwise when k is later than divergence the two starts are too close, and at divergence the two first neighbors are too close off \(B_0\). Orient the route from a retained long prefix.
* If they are disjoint and a path of length at most \(L_j\) off \(B_0\) joins them, trim between its first hit of the second and last previous hit of the first. Use both prefixes with this connector. If both retained prefixes had length below t, either the two starts or the two divergent first neighbors would be at distance at most \(L_j+2t\) off \(B_0\), impossible as above. Orient from a prefix of length at least t.
* Otherwise the offending path goes from one final site, say the first, to \(A_2\) before its last site. This case can arise only after divergence. Trim it at its last \(U_1\) hit and keep the corresponding prefix from \(x_1\). The prefix has length at least t, or \(x_1\) would be at distance at most \(L_j+t\) from the opposite earlier access. This gives a simple route to \(A_2\).

Append the rest of the opposite earlier access back to \(B_0\). When the route needs this extension the induction hypothesis makes the first t steps disjoint from that entire earlier access. They are off \(B_0\), so even its final site is harmless. Loop erasure thus preserves the initial t steps of the simple route. When k was the divergent step no extension is needed and the route joins distinct base sites. The whole walk costs less than \(4M/100\).

Stop the resulting simple path at its first new visit to the base at the **beginning of step k on its starting side**. Such a visit exists since \(B_0\) is part of that base. The first t steps are inside the chosen long ear except at the start, so the cost is at least t. This is a strictly shorter qualifying ear than the chosen one of length at least M, impossible. The argument uses no geodesicity of the part of \(U_i\) after the first t steps.

## 3. Pay a constant per step, on average

Use exactly the powers and scales of [the quantitative restart](restart_amortized.md#1-uniform-difference-count):
\[
 h=\lceil2000m^2\rceil,\quad \theta=1-\tfrac1{4m},\quad
 \gamma=\tfrac3{8m},\quad\beta=\tfrac3{16m},\quad
 \omega_*=\tfrac5{32m},\quad b=11/12 .
\]
Keep \(S=\lfloor r^\gamma\rfloor,\ t=\lfloor r^\beta\rfloor,\ k=\lfloor r^\theta\rfloor\). In place of the uniform denominator in §1 take at each long step i
\[
                   H_i=\left\lfloor\frac{M_i}{1000 n_i^2}\right\rfloor ,
\]
where \(n_i\) counts occurrences of its own dyadic bin **up through i**. This is an online choice. At \(\ln r\ge C m^3\) with sufficiently large absolute C, all displacements are much larger than t, even at \(n_i=h\). On any contiguous range of steps containing a long one of largest scale M,
\[
             \sum 2H_i\le 2\cdot 2 M\cdot 2/1000
                                            \le .008 M ,
\]
by summing \(n_i^{-2}\) in each bin and then the geometric scales. Thus the proof of §2 works unchanged.

In the [backward budget scan](restart_amortized.md#2-an-online-choice-paid-against-the-running-total) start with \(U\ge S\), add \(l_i\) after every index without resetting, and call \(U_i\) the value just before i. With zero displacement at short steps,
\[
                   \prod_i\frac{U_i+l_i}{\max(U_i,H_i)}
                                      \le \exp(O(h)).            \tag{1}
\]
Indeed a short step costs at most two; a long step with \(U_i\ge M_i\) costs at most three. In any one bin only the **first** encountered index in this backwards scan can have \(U_i<M_i\). Its cost is at most \(6000 n_i^2\) by rounding. Across those costly indices the \(n_i\) sum to at most h, since the bins are different. This proves (1) by \(\ln n_i\le n_i\).

## 4. One regularity test for all smaller scales

Use the bands and admissible local price tests of [the price budget](restart_budget.md#1-geodesic-bands). At a band G of parameter H let D be its number of differences in the whole permitted test. At the root use \(H=r,\ D\le k\). For **all** dyadic scales s in \([S,H/10^4]\) keep the block tests there, requiring a regular site to satisfy
\[
                       |V_J-V_J|\le1+10^6 D s/H                 \tag{2}
\]
at the block J containing it, even when the block at the end is short. No logarithm is needed in this test.

List all failing blocks at all scales and mark on the coordinate line of G the interval of radius \(5s\) centered at the **first** site of each block. In descending s retain disjoint such intervals greedily. The original bad blocks are covered by the concentric triple enlargements of the retained intervals, since each rejected interval met one at least as long. For a retained block every change is in the X-neighborhood of radius \(2s\) of its first site, and all its affected G coordinates are within that same amount. The intervals' separation and geodesicity therefore allow choices from all retained blocks simultaneously. They avoid the previous base off G according to the individual price rules. Their total extra cost is at most \(\sum s\le H\), since the disjoint intervals lie in an enlargement by at most \(5H/10^4\) at either end of an eligible range of span at most H. Thus these prices are in the whole test. The difference sets add, and
\[
           10^6 D\sum s/H\le\sum_J(|V_J-V_J|-1)\le D-1 .
\]
Consequently fewer than \(H/1000\) eligible positions are lost in all. The larger collars are for this selection only; the individual price test has not grown.

Now repeat [the pricing argument](restart_amortized.md#3-regularity-and-repeated-pricing), using the same stop threshold \(10^7 U_i\). Each used index costs only the factor \(1+16\cdot10^6\) in addition to the corresponding term in (1) when passing to the density of its own whole band. Each skipped index costs at most \(10^7\) times the corresponding term. As there, the additive one is absorbed by using the floor density \(k/r\) since \(kS/r\ge1\). The resulting local count is at most
\[
                       (Sk/r)\exp(O(h))
                                         \le\lfloor r^{\omega_*}\rfloor
\]
at \(\ln r\ge C m^3\). Indeed the available extra exponent is \(1/(32m)\) and \(h=O(m^2)\). This is the reason for using both the repeated-bin rule and the simultaneous regularity check.

## 5. A quantitative consequence

Under the same fixed inputs as [the quantitative rate](restart_rate.md#1-result-and-input-choice), including the stated strict crossing choice there, one may replace its \(\Psi\) and local rank bound by
\[
 \boxed{\displaystyle
   \Psi_0(n)=\exp(C\ln^{3/4}(3n)),\qquad
   \tau_s\le z+n\exp(-c\ln^{4/3}(2s))\quad (z\le\sqrt n).}
\]
As there, one may omit the first term in the local bound if \(z\le1\), with a smaller c. A single guarded interval with strict gain follows at \(C_\epsilon z+\Psi_0(n)\), increasing constants. This is not a conclusion at constant distance. The free constants may depend on the fixed external comparison and price inputs. In particular this quantitative transfer does not assume uniformity in the label exponent in [the separate crossing argument](restart_unweighted.md).

Here are the parameter checks. In [the remaining restart steps](restart_amortized.md#4-uniform-branching-loss) all inequalities after the budget use fixed powers of \(h\ln(2r)\) against a gain of \(r^{c_0/m}\). The latter dominates at \(\ln r\ge C m^3\) by increasing C. The uniform displacements also preserve the disjoint active intervals, including across sliding lists with the same \(O(h)\) color loss. Thus the estimate \(b_0r\ll 1+z+\tau_r+n r^{-2m}\) holds at this reduced threshold.

Use in [the rank induction](restart_rate.md#2-the-induction-parameters) the initial log thresholds \(A m^3\) and \(A(m^3+m\ln l)\) instead of those containing \(m^3\ln(2m)\), where \(l=\ln(3n)\). The multipliers \((1+2/m)^j\le e^8\) are unchanged. The first scale losses \(O(\ln(m\ln D))\) are absorbed by the available order \((\ln D)/m\) slack. The factors \((C_1m)^{C_1m}\) and the local-log girth costs are absorbed by fixed positive powers of s, and \(s^{1/(100m)}\gg m^4 L_s\) at the local and global thresholds by the choice of A. The fixed amplification depth introduces no further m-dependent factors. These are the only changes needed for (3) and (7) there. Locally use \(m=\lfloor c_0(\ln s)^{1/3}\rfloor\) at sufficiently small fixed \(c_0\). Globally use \(m=\lfloor l^{1/4}\rfloor\), since \(m^3+m\ln l+l/m=O(l^{3/4})\). At sufficiently large C the final volume term in (7) there is below one.

[Finite checks](expander_restart_controls.py) verify 127,432 contiguous ranges with repeated scales, 250 exact products, 852 intact historical minima before added crossings, 72 forced shorter routes after collisions and 3,912 covered blocks. [Receipt](expander_restart_controls.txt). These test the finite geometry separately from any asymptotic estimate.

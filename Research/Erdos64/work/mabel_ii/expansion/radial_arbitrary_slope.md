# Protected intervals up to any fixed multiple of the distance

2 January 2027 UTC. The new upper endpoint applies to two-vertex-connected hosts, including guarded induced domains **inside** such a host. The two opened balls and the unchanged exterior remain available throughout. We use the short integral separators in place of the disjoint-path estimate in [the earlier frame calculation](ratio_frames.md), and include a separate interval for smoothing the individual large increases. This allows both the lower and the upper endpoint to be prescribed.

## 1. Statement

Let X be simple, dyadic-free and 2-connected of order \(n\le2N\) with z vertices of degree below three, under the strict one-defect comparison below N. Use the following inputs.

* Use the [protected power theorem](restart_power.md#4-physical-implications-and-remaining-gap) at each required fixed exponent, together with its [bounded path support](radial_extended_profile.md#5-uniform-interface-for-any-further-fixed-exponent). Either its original crossing hypotheses or [the unweighted substitute](restart_unweighted.md) suffice.
* For 2-connected graphs of strict order use the [arbitrary-terminal detour theorem](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance), with its stated local, donor and logical inputs.

Take any fixed \(c>0,\ A>2,\ 0<\epsilon<1/10\). Write \(L=\lceil\log_2(2n)\rceil\). Let J be a connected induced domain in X with specified poles u,v at intrinsic distance d. Require that every J site missing an X incidence have intrinsic distance at least \(d-1\) from at least one pole. Then
\[
             \boxed{\displaystyle
          d\ge C_{A,c,\epsilon}\big(zL^2+n^c\big)
               \quad\Longrightarrow\quad
      [(1+\epsilon)d,A d]_{\mathbb Z}
                            \subseteq {\cal L}_J(u,v) .}         \tag{1}
\]
One may require all open sites of every realizing path to be strictly inside both intrinsic d-balls, with the first and last edges fixed from an arbitrary given geodesic. A bounded number of simple paths, of lengths at most \(O_A(d)\) allowing dependence on the other fixed inputs, carry the whole interval in their union. The conclusion includes \(J=X\).

Under the stronger quantitative inputs of [the uniform rate](restart_rate.md#1-result-and-input-choice), the same result holds with \(n^c\) replaced by
\[
                    \Psi(n)=\exp(C\ln^{3/4}(3n)
                                               (\ln\ln(3n))^{1/4})
\]
on increasing C. No uniformity in A is used.

## 2. A single scale cut around a real segment

For the proof of (1) it suffices to consider any sequence with \(d/(zL^2+n^c)\to\infty\). We may take \(0<c<1\) by weakening. Write
\[
                            t=C_0(1+z+n^{c/2})
\]
with a large fixed coefficient. In the quantitative version use \(C_0(1+z+\Psi_0(n))\) instead, with \(\Psi_0\) given by the uniform rate, and choose the larger coefficient in \(\Psi\) such that \(L^2\Psi_0=o(\Psi)\).

All the following facts hold on this sequence.

1. In X all geodesic intervals of integer length \(s\ge t\) have the protected prices from \((1+\epsilon_0)s\) through \((2+\mu)s\) at fixed positive \(\mu\) and sufficiently small \(0<\epsilon_0<\min(\epsilon,\mu/10)\), with bounded path supports. All triangles of X geodesics are therefore \(O(t)\)-thin by [the three-side argument](radial_thin.md#3-trimming-an-arbitrary-triangle). Every level part about any root has ambient diameter \(O(tL)\) by [the bisection proof](radial_thin.md#4-layers-and-arbitrary-connected-pieces).
2. Along any X geodesic P with initial site o and final site p use
\[
   f(w)=d_X(o,w),\qquad
   g(w)=\max\{j:w\text{ is joined to p in }X[f\ge j]\}.
\]
This projection is 1-Lipschitz and takes the correct values on P. There exists a fixed \(W=O(tL^2)=o(d)\) such that at **every** interval \([i,i+W]\) of g-levels within the range of P some set of \(O(W)\) vertices strictly inside that interval separates \(\{g\le i\}\) from \(\{g\ge i+W\}\) in X. Indeed apply [the integral separator proof](expander_integral_routes.md#2-choosing-the-shortest-avoided-path) with window length \(s=\lceil C_1 tL\rceil\), for \(C_1\) larger than the diameter coefficient in item 1. Its exceptional levels do not occur. Its failed P windows and failed windows on a shortest avoiding path do not occur either. The proof with \(e=p_{\rm fail}=w_{\rm fail}=0\) there bounds any failed length by \(O(s L)\) by binary shifts of the actual route time. Increase W beyond this value. This single-scale use needs no uniform extension of a packing theorem with growing exponents.
3. Every nonzero binary functional on the cycle space of X is nonzero on a simple cycle of length \(O(t)\). To see this choose a shortest odd simple cycle for that functional. It is isometric, since a shorter path than the circular distance between two of its sites would split it into two shorter closed walks, one odd and containing a shorter odd simple cycle by decomposition. On an isometric cycle of length above a sufficiently large fixed multiple of t, take consecutive \(\lceil t\rceil\)-step sections, keeping one final remainder of length below \(\lceil t\rceil\). In the equal-section version open replacements at different sections are disjoint by isometry and the two strict ball bounds, using two ends at circular distance at least \(2\lceil t\rceil\). They miss the rest of the cycle by the same calculation. Their interval excess exceeds the unchanged remainder at a sufficiently large fixed multiplier. Their actual independent prices give a dyadic, impossible. This proves the claimed bound without an estimate for the supporting rank.

For the final disjointness check in item 3, two distinct complete sections along the circle either have a gap of length at least \(2\lceil t\rceil\) on both sides or one of the two gaps is shorter. In the first case use the facing poles. In the second use the opposite two poles via the shorter gap and both sections. Their other circular arc is still at least \(2\lceil t\rceil\). Thus the claimed distance bound is valid even at the final incomplete section.

## 3. Passing to many actual 2-connected blocks

Fix the given J-geodesic from u to v. Keep its central quarter P, rounding inward. This is an X geodesic and every X walk starting there of length at most \(d/3\) remains inside J, by [the first-exit guard](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing). Use the function g of §2 on P in X, with root at the first site of this quarter. Reserve its first \(s_0=\lfloor d/16\rfloor\) steps. In P coordinates starting at \(\lceil d/10\rceil\), use
\[
                      k=\lceil200(A+1)\rceil,\qquad
                      H=\lfloor d/(10k)\rfloor
\]
consecutive bands of H g-levels each. They fit inside P.

In a band use one of the cuts of §2 in an interval of W steps inside its first tenth, and a second inside its last tenth. Take the component after both deletions containing the middle half of the corresponding P section. Restore its neighbors in the two cuts and induce on this component and those neighbors. This connected graph F stays inside the band, since either escape would cross a cut. Its deficits beyond original X-low sites occur at most at the \(O(W)\) restored cut sites.

There is one actual nonbridge block K in F containing the central quarter of the P section of this band. Indeed if the two P edges at an internal site x of that quarter were in different blocks, the two neighbors would be separated after deleting x in F. Parity on the incidences to one component of \(F-x\) is nonzero on some cycle in X by 2-connectivity, but vanishes on every cycle in F. By item 3 of §2 a witness in X has length \(O(t)\). Its whole path remains in the component off both cuts, since the g-coordinate changes by at most one at each edge and \(t=o(H)\). This is a contradiction. Thus all the indicated edges are in one block by their successive overlaps.

The F from different bands are disjoint. Drop the at most two with order at least N. In each remaining K the internal low count \(z_K\) is at most \(z+O(W)=o(H)\). In fact each new bivalent due to the omission of a hanging part of F can be charged to a low site of F off K in that part. Otherwise the part with its sole joint, pruning that joint if a leaf, would violate the strict comparison at order \(|F|<N\). Different joints have disjoint such parts. These charges count actual sites, without any limit on the degree at a cut site.

Use as poles of K its **first and last P sites**. The entire intervening arc lies inside K since a path from the block back to it cannot leave through a hanging part. Its length \(d_K\) is the actual distance in K and \(H/5\le d_K\le H\). The poles of this K need not be terminals of any other component. An alternative between them in K is a physical replacement missing all other sites of P.

## 4. A single increase per band

Let \(p_K\) be the terminal maximum inside K. Then \(p_K/H\to\infty\) uniformly along the sequence. Indeed the [strict-order detour bound](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) at every fixed \(\rho>0\) gives \(d_K\le\rho p_K+O_\rho(1+z_K)\). Here \(d_K\ge H/5\).

Take a price \(b_K\) in K reaching \(d/100\) for the first time. It exists eventually, and has a predecessor \(a_K<d/100\) since the minimum is at most H. Apply [the adjacent-gap bound](radial_jump_gap.md#1-statement) inside K. Its error is \(o(d)\), using the one-scale test at \(C_0(1+z_K+n^{c/2})\), or \(C_0(1+z_K+\Psi_0(n))\) in the quantitative form. The order of K is at most n and the measured low count is its own. Thus \(b_K\le2a_K+o(d)<d/25\). Keep one actual transit of that price, giving an optional increase
\[
                          d/125\le b_K-d_K\le d/25 .
\]
Only this bounded **individual** price is inserted. In particular although K was selected in X, all sites of this alternative remain in J by the clearance at the beginning of §3. They are in both open intrinsic d-balls and miss the fixed parts of the longer geodesic off P. For the latter observation a meeting would imply a J path of length less than the original coordinate distance to an exterior site, since the band interval begins at or beyond \(d/10\) and ends by \(d/5+1\) in P coordinates. Both unused flanks are greater than \(d/25\) for large d.

On the first \(s_0\) steps of P use the original protected interval, of width greater than \(d/20\). Its open choices stay in J with the exterior fixed. Indeed every open site has witnesses to both of its ends inside J by clearance. It cannot be another geodesic site by the two strict distance inequalities, and its g-level lies strictly between 0 and \(s_0\). Thus it meets none of the band supports. All these alterations can be made simultaneously on one simple path.

Choose the lower tolerance \(\epsilon_0\) in §2 small enough that the bottom increment is below \(\epsilon d\). Adjoin the optional increases one by one. Each preserves a whole integer interval because its cost is less than the initial width. The top price is at least
\[
                      d+(k-2)d/125>A d.
\]
This proves (1) including the fixed first and last edges. For the bounded support, keep the original geodesic, the supporting paths of the initial interval extended with the frozen exterior, and a single path with all the optional increases. All are simple and of length \(O_A(d)\) with the stated fixed-input dependence.

## 5. Two applications

If a simple path P in X is geodesic after deleting a set Y, a long section whose vertices have X-distance greater than its length from Y can still be priced by (1). Use the intersection of the two open balls and the two restored ends. Both P-distance witnesses stay off Y, so the open portions miss every other P site outside that section. This permits simultaneous pricing on disjoint successive **equal-length** sections under just this clearance. Neither arbitrary degree nor an estimate on the number of new bivalents after deletion is required.

At an actual order-minimum block eligible for [the private donor substitution](ratio_frames.md#5-actual-substitutions-at-an-order-minimum), the through distance is \(O_c(zL^2+n^c)\), or \(O(zL^2+\Psi(n))\) on the stronger route. Use (1) at \(A=10v\) where v is the fixed donor order. If the supplied interval is \([l,u]\), then \(u>4vl\). The actual donor chain at l copies has order at most \(vl<u<|X|\) and every crossing price lies in \([l,vl]\). The comparison uses all true exterior contacts precisely as in the cited substitution and applies only to an entire private two-port block with the inherited port degrees. A graph with many exterior contacts does not receive this substitution rule.

[The finite checks](radial_local_prices_check.py) and [receipt](radial_local_prices_check.txt) cover 80 actual choices of central blocks and poles and 960 scale comparisons. They isolate the separation, retention and arithmetic conditions from the underlying detour and interval theorems.

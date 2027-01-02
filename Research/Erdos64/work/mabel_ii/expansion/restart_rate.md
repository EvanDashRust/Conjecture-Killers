# One quantitative rate for all the protected price scales

2 January 2027 UTC. We use the [uniform bounded-price count](restart_amortized.md), keeping a separate portion of the original geodesic for the proportional rises. The number of interval amplification rounds can then be fixed independently of the power being requested. This controls the growth of the thresholds in [the repeated-restart result](restart_power.md). Constants from the input theorems are not evaluated.

## 1. Result and input choice

Take a simple dyadic-free 2-connected X of order \(n\le2N\), z low sites, with strict comparison as in [the direct start](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). Use its short-rail, additive and fixed local inputs and the stated [multiplicative crossing inequality](../../astra63/weighted_damage.md#physical-conclusion) at some fixed \(2<\lambda\le5/2\). In particular this rate does **not** assume uniform constants in the [alternative label-power proof](restart_unweighted.md). Take \(\mu=(\lambda-2)/10^5\) and fix \(0<\epsilon<\mu/10\). Write
\[
      l=\ln(3n),\qquad
      \Psi(n)=\exp\!\big(C l^{3/4}(\ln l)^{1/4}\big)
\]
for a sufficiently large fixed C. For every guarded induced domain in X with prescribed intrinsic distance
\[
                           d\ge C_\epsilon z+\Psi(n)          \tag{1}
\]
the genuine lengths of paths within both open balls, restoring the ends, contain every integer between \((1+\epsilon)d\) and \((2+\mu)d\). A bounded number of paths of cost \(O_\epsilon(d)\) can carry this interval in their union. The guard is that any site missing an X incidence has intrinsic distance at least \(d-1\) from at least one prescribed end.

At \(z\le\sqrt n\), using also [the explicit partition](expander_partition.md#1-partition-statement), the codimension of the s-short cycles satisfies
\[
       \boxed{\displaystyle
          \tau_s\le z+n\exp\left(-c
              \frac{\ln^{4/3}(2s)}{\ln^{1/3}\!\ln(8s)}\right)}
                                                                    \tag{2}
\]
for all sufficiently large s. At \(z\le1\) one can drop the z by reducing c. Section 6 gives the global-log alternative with no partition or bound on z. None of these conclusions gives an order-independent maximum basis length.

## 2. The induction parameters

Use the integer m, \(\theta\) and h of [the uniform price count](restart_amortized.md#1-uniform-difference-count). Write
\[
       \alpha=1-1/(2m),\quad a=2-\alpha=1+1/(2m),
       \qquad q_j=\tfrac12+j/4\quad(0\le j\le4m-2).
\]
Use the following conventions throughout a run, with one sufficiently large constant A under the stated inputs.
\[
\begin{array}{c|c|c}
 & B_0 & L_s\\ \hline
  \text{local, }z\le\sqrt n
      & A m^3\ln(2m) & \ln(2s)\\
  \text{global}
      & A(m^3\ln(2m)+m\ln l) & l
\end{array}
\quad B_j=(1+2/m)^j B_0 .
\]
In particular \(B_j\le e^8 B_0\). We prove
\[
             \tau_s\le z+n s^{-q_j}\quad
                (\ln s\ge B_j,\ 3\le s\le n).                 \tag{3}
\]

Uniformly at these scales, any simple subgraph with M cyclic edges, girth greater than s and rank j' satisfies
\[
             j'\ll m L_s (M/s+n s^{-m-2}).                       \tag{4}
\]
For the global version use the entropy argument directly. For local logs use [the localized proof](quotient_iteration.md#3-back-to-short-span-codimension) at cutoff \(V=s^{3m+6}\). All logarithms of the local orders are at most \((3m+6)\ln(2s)\), the entropy divisor is at most 15 by the hereditary edge bound, and the separator cost is \(O(n s^{-m-2}m L_s)\) by that calculation. There is no further m-dependent constant. We always use (4) on a minimum connected representative of the quotient by the s-short span, with \(j'=\tau_s\), as in [the direct start](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). With \(M\le8n\) this gives (3) at \(j=0\).

## 3. A small reserve and a separate source of large increases

Assume (3) at q equal to \(q_j\le m\). In any family of disjoint guarded tests at distances \(d_i\ge D\) take
\[
          \ln D\ge(1+1/m)B_j,\qquad
                     r=\lfloor D^{1/a}m^{-30}\rfloor .
\]
All constants below may depend on the fixed final tolerance and crossing margin, and are uniform in m. In particular (1) of [the bounded count](restart_amortized.md) holds at r. Even the late unit-growth thresholds
\(\lfloor r/(100(j'+1)^2)\rfloor\)
through \(O(m\ln(2r))\) rounds have logarithm at least \(B_j\). Indeed
\[
       \ln r\ge (\ln D)/a-31\ln(2m),
       \qquad \frac{1+1/m}{a}=1+\frac1{2m+1}.
\]
The loss \(O(\ln(m\ln(2r)))\) fits this slack for large A, uniformly for larger D.

In the central quarter of each geodesic use central r-step starts spaced \(20r\) apart in its middle third, retaining centered sections of length \(Jr\), \(J=200(h+1)+1\), skipping a margin of \(Jr\) at both ends. Use its first and last thirds as further room, employing just the last third for the extra rises below. By [the clearance proof](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing), all these changes take place inside the indicated induced domains and extend with the rest of the given geodesic. Only whole, buffered sections are used. At this stage they can overlap.

As in [the three tests](cheap_seed.md#2-three-kinds-of-alternatives-on-the-same-window), require each section to have more than k differences in its bounded list, a unit pair, and a positive increase exceeding \(r/10000\) from the central r steps. The total number of section failures times r, also including failures of the additional rise tests below, is at most
\[
                O(1+z)+(C_1m)^{C_1m} n r^{-q}                  \tag{5}
\]
up to an additive \(O(r)\) for the two possible excessive orders in the rise proof. Here are the uniformity details.

* The difference count is [the sliding version of (2)](restart_amortized.md#5-sliding-centers-on-a-longer-geodesic), used on the root sections inside the guarded tests. Its \(n r^{-2m}\) term is harmless. The unit and proportional changes use the r-step centers with their disjoint closed \(4r\)-balls about the starts, including the one-r buffers for the unit test. For the simultaneous unit test use [the frontier proof](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged). At round \(j'\) the rank charge is at most
\[
                        z+(200(j'+1)^2)^q n r^{-q}.
\]
With fixed growth factor \(1+\xi>1\), the supremum of
\((200(j'+1)^2)^q(1+\xi)^{-j'}\)
is at most \((C_2m)^{C_2m}\) by maximizing on the positive reals. Thus growth from a sufficiently large multiple of (5) would exceed the hereditary linear edge bound within \(O(m\ln(2r))\) rounds. The z term still needs only a constant multiplier.

* For proportional increases use [the finite rise proof](geodesic_rise.md) at \(\lfloor r/20\rfloor\) in the rank bound. In the local case the order entering the logarithmic test is the size of each disjoint low union alone. Above \(2^{r/2000}\) the sum of the resulting charges is at most \(O(n r2^{-r/2000})\le O(n r^{-q})\). In the global case \(r\gg l\). Thus (5) also covers this test with the indicated additive exceptions.

In the last third of the central quarter take more r-step proportional tests with starts spaced \(10r\) apart, keeping their closed \(4r\)-balls away from the preceding alterations by skipping a margin \(2Jr\). Forbid all original geodesic sites outside each chosen interval as in the earlier proof. A domain is useful if at least \(c_1d_i/r\) main sections pass and at least \(c_1d_i/r\) additional rises are available for a sufficiently small fixed \(c_1>0\). Thus outside useful domains
\[
                \sum d_i \ll (1+z)+(C_3m)^{C_3m} n r^{-q}.   \tag{6}
\]
Indeed the number of failures required in any such domain tends to infinity uniformly, so the two additive exceptions are absorbed.

On each useful domain first select a most numerous color of successful main sections as in the sliding proof. This retains \(\gtrsim d_i/(Jr)\) simultaneous successes, with completely separate buffers, and at most \(O(d_i/(Jr))\) such sections. In this color take packets of
\(\ell_0=\lceil\log_2(32m)\rceil\)
good main sections. The [difference injection](price_difference_seed.md#2-from-differences-to-simultaneous-prices) gives at least \(r^\alpha+1\) ordinary choices per packet at large A, since \(\theta(1-2^{-\ell_0})\ge\alpha+1/(8m)\). Every packet has zero increase, a unit pair, width at least \(\ell_0r/10^4\) and maximum at most \(M_0=C_4\ell_0 Jr\) in increments. Only one partial packet is omitted.

The total packet width is \(\gtrsim d_i/J\). Apply [the binary selection](expander_binary_intervals.md#1-a-two-point-selection). Its required list count \(O(M_0/r^\alpha+\ln(2M_0))\) fits since the number of packets is \(\gtrsim d_i/(\ell_0 Jr)\) and the loss at each end is
\[
          O(M_0^2/r^\alpha+M_0\ln(2M_0))
                 \ll \ell_0^2 J^2 r^{2-\alpha}
                 \ll \ell_0^2 J^2 m^{-30a} d_i .
\]
Here \(r^{1-\alpha}\gg\ln(2M_0)\). This loss can be made smaller than any prescribed fixed multiple of \(d_i/J\) by taking m above a fixed lower threshold depending only on the inputs. Throughout the remainder of the proof use such m. Alternatively increase 30 by a fixed amount throughout. The resulting interval has width greater than \(4r\).

The separate rises now add either zero or a value between \(r/10000\) and \(3r\), preserving an integer interval. Thus the total upper increment reaches \(c_2 d_i\) at some **fixed** positive \(c_2\) independent of m. The lower increment can be kept below any prescribed small fixed fraction of \(d_i\). Two actual paths carry all these choices in their union by the two-point construction, each of length \(O(d_i)\): even using all the packet maxima costs only \(O(d_i)\), from the section length \(Jr\) and packet size \(\ell_0\). This resolves the issue that the main sections alone may supply too small a gain as h increases.

## 4. Fixed amplification depth

Use [three-child amplification](expander_sphere_middle.md#5-overlapping-intervals-and-the-exact-price-bill) with starting gain reduced to \(\min(10^{-7},c_2/2)\), and first crossing fraction one hundredth of that gain. Take the bottom tolerance sufficiently small for that argument and [the last strict gain](expander_sphere_strict.md#1-statement). All of these parameters are fixed before m. In particular all child distances are at least some absolute fixed \(c_3>0\) times the original one, using the entire fixed number of levels. A bounded number of actual supporting paths still suffice by [the aligned list proof](expander_binary_intervals.md#2-linear-support-for-the-protected-test).

Call \(F(D)\) the supremum of the total requested intrinsic distance on disjoint guarded tests at distances at least D failing this bounded-support conclusion. For
\(\ln D\ge (1+5/(4m))B_j\), we have
\[
          F(D)\le C_5(1+z)+(C_5m)^{C_5m} n D^{-q/a}.         \tag{7}
\]
Indeed (6) still holds at all distances down to \(c_3D\), with \(r^{-q}\le(C_6m)^{C_6m} D^{-q/a}\). The proof of [the crossing failures](aggregate_intervals.md#3-counting-the-current-crossing-failures) needs ranks only at a fixed positive fraction of D, and hence charges \(O(1+z)+O(1)^q n D^{-q}\), plus the local exponential exceptions \(O(n\exp(-c_4D))\). All comparisons use their original fixed tolerances. The latter error is absorbed since \(D\ge\exp(B_j)\). Use only one failed child per domain at each propagation, including the bounded-support requirement. Every charge is multiplied by at most a fixed constant independent of m through the final amplification.

## 5. A quarter-step and the local form

For \(\ln s\ge B_{j+1}\) take \(D=\lfloor s^{1-1/(100m)}\rfloor\). It meets the preceding threshold since
\[
              (1+2/m)(1-1/(100m))>1+3/(2m).
\]
At \(K=\tau_s\) the same minimum representative as in §2 has
\[
                           M\ll KD+F(D)
\]
cyclic edges by [the quotient coloring and averaging](quotient_iteration.md#2-a-constant-coloring-and-independent-changes) at this free scale. It uses the same strict margin each time. Combining with (4), the term \(O(mL_s K D/s)\) is at most \(K/2\). In fact \(s^{1/(100m)}\gg m^4 L_s\) in the indicated range, choosing A sufficiently large in both versions. Thus
\[
          K\ll m L_s\bigl((1+z)/s+
                   (C_7m)^{C_7m} n s^{-1-(1-1/(100m))q/a}
                             + n s^{-m-2}\bigr).
\]
When \(K\ge1\) the additive \(O(mL_s/s)\) can be absorbed on the left. The z multiplier is below one even after absorption. The exponent in the middle term satisfies
\[
                1+(1-1/(100m))q/a\ge q+0.49
\]
for \(q\le m\). All its coefficients fit the remaining 0.24 in the exponent under the same threshold. This proves (3) at \(j+1\).

At \(q_{j+1}=m\) the z multiplier from this calculation can in fact be kept at \(O(mL_s/s)\), and is absorbable in the local case if \(z\le1\). For large s take \(m=\lfloor c_5(\ln s/\ln\ln(8s))^{1/3}\rfloor\) with \(c_5\) sufficiently small and fixed. Then the last log threshold is satisfied locally, giving (2).

## 6. The single-test scale

Use global logs and take \(m=\lfloor(l/\ln l)^{1/4}\rfloor\) for large n, so that
\[
                  m^3\ln(2m)+m\ln l+l/m
                              \ll l^{3/4}(\ln l)^{1/4}.
\]
Thus the last threshold, including the extra factor \(1+5/(4m)\) in (7), holds at \(\Psi(n)\) with C sufficiently large. For example the whole iteration also gives
\[
                 \tau_s\ll m z l/s+n s^{-m}\qquad
                                       (s\ge\Psi(n)).
\]
In applying this last inequality keep the coefficient of \(n s^{-m}\) at most one by the slack in §5. In (7) at q equal to m and \(D\ge\Psi(n)\), the volume term is below one, using \(m\ln D/a\ge2l\) and \(m\ln(2m)=o(l)\). Thus total failed distance on disjoint tests is \(O(1+z)\), proving (1) after increasing its coefficients. Bounded n can be absorbed. At a minimum with at most one low site the required generator length is at most \(\Psi(n)\) by integer rank and increasing C.

Equivalently, in the absence of a strict price at distance d in a bounded-low test, its host order must obey
\[
                     n\ge \exp\!\left(c
                   \frac{\ln^{4/3}(2d)}{\ln^{1/3}\!\ln(8d)}\right)
\]
for all sufficiently large d. To invert, substitute this right side for n in \(\Psi\) and choose the coefficient c small enough that \(\Psi<d/2\). This is still a **lower** bound for the expense of a failure. No finite numerical value of the constant C has been extracted, and there is no uniform perfect-cover assertion at fixed distance.

## 7. Reproduction and scope

Run [the depth controls](restart_rate_check.py) with standard Python. [The receipt](restart_rate_check.txt) includes exact quarter-step, slack and packet exponents through m equal to 256, nonmonotone scheduling with earlier displacements charged to disjoint intervals, and a numerical check of the color selection on overlapping windows. For the finite path and parity steps use [the original restart controls](restart_check.txt) and [the intrinsic interval controls](interval_check.txt). These are finite checks only. In particular they do not certify a numerical threshold in (1).

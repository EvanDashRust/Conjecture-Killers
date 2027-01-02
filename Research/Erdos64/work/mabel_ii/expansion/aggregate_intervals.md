# A common rank budget for all the failed protected intervals

2 January 2027 UTC. This makes [the new seed](cheap_seed.md) and [weighted amplification](shared_weighted_spheres.md) simultaneous at the **actual order of the entire graph**. No packing across the stages of an amplification is needed. A failed parent demands just one failed child, or a certificate at the current scale. The applications to the original quotient tests use induced domains cut from a single physical graph.

## 1. Statement with a reusable input

Let X be simple, dyadic-free and 2-connected of order \(n\le 2N\), with z sites below degree three. Use the fixed numerical comparisons strictly below N. Write \(\tau_s\) for the codimension of the s-short span in X. Assume with fixed constants
\[
              \tau_s\le C\big[ z(1+L_s/s)+n s^{-q}L_s^A\big]\quad(s\ge3) .       \tag{1}
\]
Here \(L_s=\ln(2s)\) in the local version or \(L_s=\ln(2n)\) in the global version. We use (1) for \(3\le s\le n\). The parameters are independent of the comparison cutoff. Take \(2\le q\le7/3\), \(0<\theta<1/8\), and \(A\ge3\) initially. Section 6 extends the range. Use the [fixed local alternative](expander_local_alternative.md#1-the-local-alternative) and the other inputs for the [bounded-price seed](cheap_seed.md) except for its rank estimate, replaced by (1). In particular we require the two-ended multiplicative crossing bound at a slope \(\lambda>2\).

Take a family of pairwise vertex-disjoint connected induced subgraphs \(J_i\) of X, with two specified ends in each at intrinsic distance \(d_i\ge d\ge 2\). As in [the trimmed interval theorem](expander_sphere_middle.md#1-statement-and-the-inductive-guard) require that every site in \(J_i\) losing an incidence from X be at intrinsic distance at least \(d_i-1\) from one of the two ends. For fixed sufficiently small \(0<\epsilon<1/4\), let a failure mean absence of any integer in
\[
                      [(1+\epsilon)d_i,(2+\mu)d_i]
\]
from the physical path lengths in \(J_i\) between these ends, with \(\mu=(\lambda-2)/10^5\). We may require internal sites to lie in both open \(d_i\)-balls of \(J_i\). Restricting to this intersection with both ends restored, then taking the component containing a geodesic, preserves the distance and guard.

At \(Q'=1+q/(2-\theta)\), with a fixed finite log exponent B, we have
\[
            \boxed{\displaystyle
                 \sum_{i\ {\rm failing}} d_i
                    \ll z+1+n d^{1-Q'}L_d^B .}                 \tag{2}
\]
The implied constant and B can depend on all the fixed parameters of (1) and on the fixed crossing, unit and spread inputs. The whole z cost occurs once regardless of the number of scales represented. This is needed in the [quotient iteration](quotient_iteration.md).

## 2. Summed cost of the initial intervals

Take the seed coefficient \(c_0=10^{-7}\) and any fixed sufficiently small \(\xi>0\) below \(c_0/100\). A seed failure means absence of a full \([(1+\xi)d_i,(1+c_0)d_i]_{\mathbb Z}\) interval in \(J_i\). We first prove (2) for these failures.

Choose the same
\[
                           r=\lfloor c d^{1/(2-\theta)}\rfloor
\]
for every test, with c sufficiently small at the fixed tolerances. We may suppose d sufficiently large and \(r\ge1000\lceil\log_2(8n)\rceil\) in the global version, since otherwise (2) follows by disjointness after increasing B. In the local version the logarithm of n needs a separate check in the middle-spread and crossing tests; we address it in §5.

Use the central quarter of each geodesic as in [the three-price tests](cheap_seed.md#2-three-kinds-of-alternatives-on-the-same-window). The three families of window failures at that r through **all** the selected tests number, in total,
\[
             O\left(\frac{1+z+n r^{-q}L_r^{B_0}}r\right)
                       +O(1)                                      \tag{3}
\]
for a fixed \(B_0\ge A\).

* For bounded-price counting use [the successive-ear argument](cheap_geodesics.md#3-paying-the-later-prices-at-lower-scale) before substituting its estimate (1), hence with the present rank input at r and \(t\asymp r^{1-\theta}\). The factor \(k^3/t\), \(k=\lfloor r^\theta\rfloor\), absorbs \((r/t)^q\), and likewise the extra \(L_t/t\) for z since \(r\gtrsim L_r\). There is no use of the number of original geodesics in the rank estimate, only the number of tested sections with their true neighborhoods. Neighborhoods are disjoint across different \(J_i\), as each center has all its \(60r\) steps protected inside its own subgraph. Within one geodesic use exactly the last section of that proof.

* For unit changes, start [the growth proof](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged) with **all** failed middle r-step paths. They are disjoint. If their total length exceeds a sufficiently large fixed multiple of \(1+z+n r^{-q}L_r^A\), the same geometric growth proof applies. Indeed the test at round j uses \(s_j\asymp r/(j+1)^2\), so \(\tau_{s_j}\ll (1+j)^{2q}(z+n r^{-q}L_r^A)\) since \(L_r\le r\) in the range being used. Growth beats this polynomial uniformly, and the initial amount is at least a constant times \(n/r^q\), so only \(O(\ln(2r))\) rounds are needed. This proves the indicated bound.
* Apply [the finite rise estimate](geodesic_rise.md) on all proportional tests at once. The disjoint \(4r\)-balls allow common use of (1) at \(\lfloor r/20\rfloor\). This accounts also for the additive two in (3).

The final \(O(1)\) in (3) need not be paid. If there is at least one seed failure, the lower bound on failed sections below tends to infinity, so this additive constant is absorbed on the left.

Indeed each seed failure needs \(\Omega(d_i/r)\) failed sections, by [interpolation on the other sections](cheap_seed.md#3-interpolating-and-amplifying). Its only size requirement after the three tests is \(r^{2-\theta}\) sufficiently small compared to \(d_i\), by the choice of c. This gives (2) for seed failures.

## 3. Counting the current crossing failures

In the [three-child proof](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing) take any family of the current disjoint guarded domains, with distances \(D_i\ge D\) sufficiently large. The middle lengths satisfy \(m_i\asymp D_i\) with fixed factors. If all three requested crossings fail in a domain, at least one of its low union components Z has \(|Z|+2<N\) by that proof. The physical crossing estimate applied to this one F implies
\[
             D_i\lesssim 1+z_i+b_i+\ln(2|F|) ,
\]
where \(z_i\) counts X-low sites in its open part and \(b_i\) counts sites missing any X incidence there. Otherwise the proved upper price cap in F contradicts the factor-two slope at the prescribed tolerance. We used the actual finite size of F as the upper bound for both the label count and the proper prices in the logarithmic error.

At each missing site the incidence parity on F vanishes on all simple X cycles of length through \(m_i\) by the low-union argument and the guard. Take the union of just these F over the disjoint domains. The incidence rows are unchanged and the number of components is the number j of domains being charged. Hence
\[
                  \sum b_i\le 2j+2\tau_{\lfloor c' D\rfloor}
\]
by [the selected-row projection](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows), using \(c'>0\) small enough. The same argument works for a failure of all three [balanced-coordinate crossings](expander_sphere_strict.md#2-a-crossing-localized-to-an-original-geodesic-site) in the strict step. The Z localization in that proof is internal to its own domain.

Where \(\ln(2|F|)\ge c''D_i\) at sufficiently small fixed \(c''\), charge the entire \(D_i\) instead by \(O(|F|\exp(-c''D_i/2))\). The sum of such charges is \(O(n\exp(-c''D/2))\). For the other domains the logarithm is absorbed, as is the cost \(O(j)\) at large D. Using (1) this gives
\[
                  \sum D_i\ll 1+z+nD^{-q}L_D^A
\]
over crossing failures, whenever \(D\ge L_D\) in the range used. All cut sites charged are inside the original domains.

## 4. Propagation

Fix the final tolerance for the strict step, hence also the smaller tolerance of the midpoint induction needed for all its short tiles. Use the fixed list of coefficients from [the overlap proof](expander_sphere_middle.md#5-overlapping-intervals-and-the-exact-price-bill), starting with §2. If one of the requested intervals fails, either the preceding interval on the same domain fails, the current crossing test fails, or one of the specified induction children fails. In the last case choose just **one** failed child. Its distance is at least a fixed positive fraction of its parent's, by the trimming test in that proof. The chosen children from different domains are still disjoint and guarded, irrespective of any possible overlaps inside a single parent. Therefore a bound (2) for the preceding coefficient, plus §3, implies the same form for the new coefficient. In particular the number of stages never grows with n. We use a common lowered threshold \(c'''d\) at each step rather than adding a copy of z in every size band.

The last [strict step](expander_sphere_strict.md#4-the-price-interval-on-that-side) has the same alternatives. Its tiles have length a fixed fraction of the current distance up to integer rounding. For a failed tile take the component of the two open X-balls with the ends restored that contains the indicated geodesic. By the clearance proof there the whole needed domain stays in the parent, as does any pair of distance witnesses for a chosen replacement, so these are again valid disjoint guarded tests. This proves (2). The same argument works at the improved [weighted endpoint margin](shared_weighted_spheres.md) if using that alternative: take the unmarked incidence rows of its one strict trial, and bound the fresh-label logarithm by the log of the parent order (all labels used are in that parent). The two trimmed outer children have comparable distance.

## 5. Logarithms and disjointness

For the local version of (1) at \(r<1000\lceil\log_2(8n)\rceil\), use the tests of §2 without assuming \(r\gtrsim\ln(2n)\).

* The bounded count and the unit growth require only large r. The first uses the **actual** \(L_r\) in the rank bounds. The local unit alternative only needs n above its fixed cutoff. The second can use \(s_j=\lfloor r/(100(j+1)^2)\rfloor\) through a fixed multiple of \(\ln(2r)\) rounds.
* Each failed proportional test builds its own F. The log of the **order of F** is all that is needed in [the middle lemma](middle_spread.md#1-statement). These F are vertex-disjoint. Dropping those of order at least \(2^{r/2000}\) costs \(O(n2^{-r/2000})\) failures, absorbed in (3). The remaining ones satisfy the required logarithmic test eventually. The two possible order-cutoff exceptions are paid just as before.
* In §3 the log of the individual physical graph has already been charged. In the global version the comparisons through finitely many decreases of d work by requiring the initial r to be a sufficiently large multiple of \(\ln(2n)\), or using the trivial bound n with a larger B.

For applications in which the ends are shared but no open sites are shared, one can trim a fixed fraction of each end of an original geodesic and use (2) at slightly smaller error, provided the smaller guarded domains are disjoint and the resulting paths still extend with the frozen ends. A convenient sufficient condition is disjointness of the closed neighborhoods of radius \(2d_i\) around each prescribed geodesic. Families admitting a fixed number of colors with disjoint domains within each color cost only that factor. We have no bound here for an arbitrary family of intersecting domains. In [the quotient application](quotient_iteration.md) we show the required geometry directly.

## 6. With the simultaneous tree count

Using [the short-tree forest argument](shared_cheap_forest.md#6-a-third-power-with-constant-size-neighborhoods), including [the common threshold and rail costs](shared_cheap_full.md), the same results hold with
\[
                      2\le q\le5/2,\qquad 0<\theta<1/3.
\]
Choose one fixed depth h with \(1-\theta+(h-1)(1-3\theta)>q\) and use \(C'_h=40(h+1)+1\) instead of 201 throughout the seed. Indeed the bounded price count then starts from
\[
                     b_0 r\ll_h 1+z+\tau_r+n r^{-q}.
\]
This is exactly the first contribution to (3), with no smaller rank scale needed. Its proof uses the larger fixed buffers and neighborhoods verified there. The number of good sections needed in each domain is at most \(D_i/(4C'_h r)\) where \(D_i\) here denotes the length of the tested central quarter. Thus the new fixed seed gain can decrease, and the required failure fraction in §2 remains fixed and positive. Disjointness follows as before by taking d sufficiently large. Sections 3–5 are unchanged with a smaller fixed ratio for the first crossings, including in the weighted test. The log exponent in (2) can increase. Every parameter in this extension is fixed before using (1).

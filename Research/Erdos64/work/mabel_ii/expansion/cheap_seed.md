# Strict terminal intervals below the square-root scale without the path power

2 January 2027 UTC. The new inputs are the [successive-ear count](cheap_geodesics.md), [middle rise](geodesic_rise.md) and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). They give a price scale strictly below a square root even with the trivial path estimate in the rank proof. The strict factor **above two** uses the additional weighted physical margin. All statements concern genuine terminal prices close to their minimum.

## 1. Distance threshold

Use X simple, 2-connected, dyadic-free of order \(n\le2N\) with z vertices below degree three. Use the strict numerical one-defect comparison, the [fixed local alternative](expander_local_alternative.md#1-the-local-alternative), the finite crossing and rank inputs as in [the two-sphere argument](two_sphere_interval.md#1-the-theorem), and the [bare spread estimate](middle_spread.md). For \(0<\theta<1/8\), put
\[
  q=1+1/(1-\delta),\qquad 0\le\delta\le1/4,\qquad
  T_\theta(n)=n^{(2-\theta)/(q+2-\theta)}
        \ln^{(2q-1)(2-\theta)/(q+2-\theta)}(2n).
\]
At \(\delta=0\) use only the trivial path estimate in the [connected representative proof](expander_quotient_support.md#1-the-support-bound). At positive \(\delta\) use a guarded exponent.

Let J be any connected induced subgraph of X with two prescribed sites u,v at J-distance d. Require each J site missing an X incidence to have J-distance at least \(d-1\) from one of u,v. The case \(J=X\) is included. For any fixed \(0<\epsilon<1/4\), suppose
\[
                         d\ge C_{\epsilon,\theta}(z+T_\theta(n)).
\]

Then every integer in the interval below is the length of a genuine simple u,v path in J,
\[
              \boxed{[(1+\epsilon)d,(2-\epsilon)d]_{\mathbb Z}.}
\]
Under the additional [multiplicative crossing bound](../../astra63/weighted_damage.md#physical-conclusion) of slope \(2<\lambda\le5/2\), at a sufficiently large coefficient depending also on this input, one has the stronger interval
\[
            \boxed{[(1+\epsilon)d,(2+(\lambda-2)/10^5)d]_{\mathbb Z}.}   \tag{1}
\]
All internal sites can be required to have J-distance **strictly** less than d to both u and v. Just keep the component on a geodesic of the intersection of the two open d-balls in J with u,v restored. Previous losses still satisfy the guard, and new ones have the required distance by being adjacent to an omitted site.

At \(q=2\), for **every fixed \(b>15/31\)** it suffices throughout to take \(d\ge C_b(z+n^b)\), with the fixed comparison and tolerance dependencies. Indeed \(15/31=(2-1/8)/(4-1/8)\). Use a slightly smaller \(\theta\) and absorb logarithms. This is a distance threshold. The constants are not numerically evaluated.

## 2. Three kinds of alternatives on the same window

Use a J-geodesic and take its central \(D=\lfloor d/4\rfloor\) steps. By [the missing-star check](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing), at large d all X paths of length at most \(d/3\) out of these sites stay in J, and this central segment is a geodesic in X. Put
\[
             r=\left\lceil C(n/D)^{1/q}\ln^{2-1/q}(2n)\right\rceil ,
                         \qquad k=\lfloor r^\theta\rfloor .
\]

Choose C sufficiently large, and take the coefficient in §1 sufficiently large after C. Then \(z/D\) and \(r^{2-\theta}/D\) can be made arbitrarily small. For the latter use
\[
          r^{2-\theta}/D\ll C^{2-\theta}
                          (T_\theta(n)/d)^{1+(2-\theta)/q}.
\]
In particular \(r=o(d)\), \(r\ge1000\lceil\log_2(8n)\rceil\) for large n, and \(D/r\) diverges. Take consecutive whole sections of length \(201r\). Test each for the following.

* Use all the paths with the protection in [the bounded-price count §4](cheap_geodesics.md#4-windows-with-prescribed-geodesic-exteriors). Except on at most \(D/(10^5r)\) sections they give at least \(k+1\) different lengths. Indeed (2) there applies since \(n r^{-q}\ln^{2q-1}(2n)\le D/C^q\).
* Require a pair differing by one on the central \(3r\) steps, by [the cheap unit construction](expander_geodesic_windows.md#1-statement) with the [damaged growth check](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged). Again at most \(D/(10^5r)\) fail. In that proof one starts at \(m_0\ge D/10^5\) edges if the indicated number fail. The marks and rank can still be made smaller than the required fractions of that lower bound by the stated choices.
* Require an increase above \(r/10000\) and at most \(3r\) on the central r steps by [the proportional rise test](geodesic_rise.md). Again at most \(D/(10^5r)\) sections fail by its (3) using (1) of the cheap count at \(\lfloor r/20\rfloor\). The balls are disjoint. Forbid the rest of the J-geodesic at each test.

As in the guarded seed proof, proximity to the central quarter gives the true coordinate distances in X to every potentially interfering old geodesic site near a test. Thus all three tests stay in J, avoid the unchanged exterior, and have support disjoint from the changes in all other sections. Inside one section we require only **alternatives**.

## 3. Interpolating and amplifying

At least \(D/(215r)\) sections pass all three tests eventually. In each use the set of price increments over the original \(201r\) steps, including zero, from the union of the three lists. There are no negative increments by geodesicity. Each price set has gcd one by its unit pair. At \(s\) successes, the sum W of widths and the sum K of cardinalities minus one satisfy
\[
            D/(215\cdot10^4)\le s r/10^4<W\le s C_h r,
                         \qquad K\ge sk.
\]
Here \(C_h=10^6(h+1)^2\) with \(h=5\). By uneven addition a full interval of increments from \(12 C_h r W/K\) to \(W-12 C_h r W/K\) is available, taking integer points. The loss is \(O(r^2/k)=O(r^{2-\theta})\) at each end. Thus the original seed
\[
                  [(1+\xi)d,(1+10^{-7})d]_{\mathbb Z}
\]
holds for any fixed sufficiently small \(\xi>0\) after increasing the coefficient in §1, since \(D/(215\cdot10^4)>1.1\cdot10^{-7}d\) at large d. Simultaneous choices on the successful sections are genuine concatenations. There is no requirement that any of the k alternatives use a unit support of another alternative.

Run [the three-child recursion](expander_sphere_middle.md#4-three-independent-children) with this seed and threshold \(T_\theta\) in place of T, and then [the localized strict crossing](expander_sphere_strict.md#2-a-crossing-localized-to-an-original-geodesic-site) under the additional input for (1). We spell out the two uses of the threshold.

1. At any fixed fraction \(m\asymp d\), \(m\ge C'(z+\tau_m+\ln(2n))\) on increasing the starting coefficient for the given \(C'\). Indeed (1) of the cheap count applies and \((2-\theta)/(q+2-\theta)>1/(q+1)\). This is the entire price and rank requirement for both crossing arguments after the seed.
2. All retained children, including the third child when it is used, have distance at least a fixed positive fraction of the parent distance, depending only on the tolerances. The recursion takes finitely many levels at fixed tolerances. The additional strict crossing uses only a further fixed factor of reduction in the lengths of the protected sections. Hence one sufficiently large coefficient in the original d threshold pays every use. The order, X and z stay fixed throughout.

This proves §1. The [protected-interval transfer](protected_interval.md) is valid with this threshold and the slope of (1) as well. If working at an **active** boundary cut of the ambient host, compare also the upper charge in [the joint parity proof](radial_rank_cover.md#2-cut-packing-inside-the-genuine-regions). In particular the locality of an interval in one block can be essential. A physical return may be outside that block.

## 4. Finite controls

[The script](cheap_check.py) checks the leaf signatures, simultaneous disjoint tree turns, both orientations implicit in the power reversals, physical cut maxima, the entrance eccentricity and the exponent calculations. [Receipt](cheap_check.txt). For the independent interval geometry use [the carrier checks](interval_check.txt) and [the three-child checks](expander_sphere_checks.txt). The thresholds for the local input theorems have not been evaluated by these controls.

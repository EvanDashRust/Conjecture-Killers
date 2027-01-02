# Exact terminal prices through twice the distance, in both open balls

2 January 2027 UTC. The [short seed interval](geodesic_interval.md) can be amplified by a fixed number of uses of [the two-sphere crossing](sphere_crossing.md). At each new crossing the ends may have changed. We first select its actual ends and only then form the two smaller price intervals, in disjoint physical sets. The construction gives prices relative to the **distance** with a prescribed upper scale. It does not pay for an arbitrary terminal maximum.

## 1. The theorem

Let X be simple, 2-connected and dyadic-free of order \(n\le2N\) with z sites below degree three. Require the numerical one-defect comparison strictly below N. Use the [seed interval inputs](geodesic_interval.md#1-result) with
\[
       0<\delta\le1/4,\qquad q=1+1/(1-\delta),\qquad
          T(n)= n^{2/(q+2)}\ln^{(4q-2)/(q+2)}(2n).
\]
Use \(\lambda=2\) from [the finite crossing test](sphere_crossing.md#1-a-finite-crossing-test), or \(2<\lambda\le5/2\) with the additional [physical slope input](../../astra63/weighted_damage.md#physical-conclusion). For each fixed \(0<\epsilon<1/4\) there is a finite \(B_\epsilon\), independent of the numerical comparison order N, with the following property.

Let H be a positive integer bounding the diameter in X of each part of [each distance level](physical_squares.md#4-a-tree-of-thin-layers-at-every-root), where a part means sites connected at that level or higher. For **every pair** u,v at distance \(d\ge B_\epsilon (z+T(n)+H)\), the lengths of simple u,v paths whose internal sites are all strictly within distance d of **both** u and v contain
\[
               \boxed{\displaystyle
               [\, (1+\epsilon)d,\ (\lambda-\epsilon)d\,]_{\mathbb Z}.} \tag{1}
\]
The notation means every integer within the given real endpoints. One can take
\[
               H\ll z+n^{1/(2+s)},\qquad s=\delta(q-2)/4
\]
by the [square estimate](physical_squares.md#1-statement) with its guarded inputs. Thus for \(\delta>0\) the unrestricted scale \(d\ge C_\epsilon(z+n^{1/(2+s)})\) suffices, since \(s<(q-2)/2\). With H supplied separately, the conclusion holds also at \(\delta=0\) and the corresponding T using the trivial-path rate in the quotient bound and the same local fixed test. Only the stronger guarded path input gives \(2/(q+2)<1/2\).

## 2. Starting with the original low sites still charged

We record the damage modification to [the seed proof](geodesic_interval.md#2-two-different-uses-of-the-section) explicitly. It applies on a geodesic of length D when \(z\le cD\) at sufficiently small fixed c and \(D\ge10^8 r^2\), with
\[
              r=\left\lceil C (n/D)^{1/q}\ln^{2-1/q}(2n)\right\rceil .
\]
Use the [unpartitioned estimate](expander_inherited_cover.md#2-the-interfaces)
\[
          \tau_s\ll z\ln(2n)/s+n s^{-q}\ln^{2q-1}(2n).          \tag{2}
\]
Thus \(\tau_{\lfloor r/20\rfloor}\le D/10^7\) on increasing C and decreasing c. For \(z\le D/10^7\) the [proportional tests](geodesic_rise.md) still succeed on at least \(D/(40r)\) windows in the final third.

For [the initial unit tests](expander_geodesic_windows.md#2-why-a-seed-stays-useful), suppose there are at least \(D/(1000r)\) failures in the first third. The union of middle r-edge paths then starts at \(m_0\ge D/1000\) edges with at most \(m_0/r\) components. At each growth round mark the missing stars and up to z original low sites. Since all encountered subgraphs have at least a fixed multiple of \(m_0\) sites by hereditary sparsity, \(z\le cD\) is below half the allowed marked fraction. Thus failure still requires a fixed positive frontier fraction. For \(s_j=\lfloor r/(100(j+1)^2)\rfloor\), (2) gives up to any fixed multiple of \(\ln(2r)\) rounds
\[
              \tau_{s_j}
                   \ll D\{c C^{-1}(j+1)^2+C^{-q}(j+1)^{2q}\}.
\]
All thresholds exceed three eventually. Fix a sufficiently small growth factor \(1+\alpha>1\) from [the frontier inequality](expander_front_rank.md#1-lower-bound-for-any-edge-wave) with the indicated frontier fraction. By choosing C large this last rank bound is below any prescribed fraction of \(m_0(1+\alpha)^j\) for all j. Thus growth by this factor follows inductively, exactly as in [the window proof](expander_geodesic_windows.md#3-rank-and-independence), contradicting the linear edge bound within a sufficiently large multiple of \(\ln(2r)\) rounds since \(n/D\le r^q\). The prescribed-edge moves and all admissible windows are unchanged. The seed interval therefore still holds.

Now restrict the construction to the central \(\lfloor d/2\rfloor\) edges of a u,v geodesic. Every changed site lies in both open d-balls because the extra radius is only \(4r\) at this new D. Every path still avoids the original geodesic outside this section. Put \(c_0=10^{-7}\). For every fixed
\(0<\xi<\min(c_0/100,\epsilon/10)\), increasing the absolute coefficient in \(d\ge B(z+T(n))\) ensures \(3r^2\le \xi d/2\) and \(D\ge 10^8 r^2\) there, since
\[
                 r^2/d\ll C^2(T(n)/d)^{1+2/q}.
\]
Thus the entire interval \([(1+\xi)d,(1+c_0)d]_{\mathbb Z}\) is available in both open balls.

## 3. Two short collars

Fix u,v and a geodesic P of length d as above. Use [the sphere test](sphere_crossing.md#3-choosing-one-interval-at-arbitrary-true-terminals) with tolerance \(\xi\) and \(m=\lfloor\rho d\rfloor\), \(\rho=c_0/100\). For \(d\ge B_0(z+T(n)+H)\) it applies on increasing \(B_0\) by a fixed factor, by (2). Indeed \(n m^{-q}\ln^{2q-1}(2n)=o(m)\) at these scales since \(2/(q+2)>1/(q+1)\). It gives one fixed crossing from x to y at price
\[
             (\lambda-\xi)m\le p\le 10m,\qquad
            f(x)=i,\quad g(y)=l,\quad i+l=d-m,\quad i,l\ge d/4 .
\]
As there, f and g are distances to u and v respectively. Importantly the open component W used contains the original open middle segment of P. Thus x and \(P_i\) are in the same part of level i about u. The path joining them via W never goes below level i. Likewise y and \(P_{d-l}\) are in the same part at level l about v. This gives
\[
              g(x)\le d-i+H,\qquad f(y)\le d-l+H .              \tag{3}
\]
We explain how to avoid spending H separately on every visit of a long crossing.

Take any geodesic Q from u to x. The two points \(P_{3H}, Q_{3H}\) are on the same level about u and connected at that level or higher, by the two remaining sections of P,Q to \(P_i,x\) and the connection inside or via W. Hence there is a path between them of length at most H in X. There is no need for this last short path to stay on high levels.

Set \(t=5H\), taking \(B_0\) large enough that \(t<d/100\). Follow P to \(P_{3H}\), the short path to \(Q_{3H}\), then Q to \(u'=Q_t\). Erasing loops gives a fixed simple u,\(u'\) path of length \(t+e_1,\ 0\le e_1\le H\). All its sites have \(f\le t\). Every site except u has \(g<d\), by the following three estimates.

* The original P portion has strict inequality after u.
* Along the connection \(g\le d-3H+H\).
* On the final part of Q we have \(g(Q_j)\le i-j+g(x)\le d-j+H\) for \(j\ge3H\).

Thus this fixed portion can be followed by **any** simple \(u',x\) path internally in both open \((i-t)\)-balls about \(u',x\). Each internal point w of the latter has \(t<f(w)<i\), using \(f(x)=i\) for the lower bound and \(f(u')=t\) for the upper one. Also \(g(w)<d\) by (3) via x. This verifies disjointness even if the connection used a point off the two geodesics. The actual distance between \(u'\) and x equals \(i-t\).

Repeat from v to obtain a fixed segment of length \(t+e_2,\ 0\le e_2\le H\), leaving actual distance \(l-t\) to y. The two modified paths use the disjoint balls \(f\le i,\ g\le l\), respectively. Only x and y touch the crossing, and the crossing itself is in both open d-balls. We obtain one simple u,v path for **every** combination of the two smaller choices. The construction always uses ambient distances in X, including in the two smaller calls.

## 4. Extending the interval

Set
\[
              a=1+\xi,\qquad b_0=1+c_0,\qquad L=\lambda-\xi,
              \qquad b_{j+1}=b_j+(\rho/4)(L-b_j).
\]
We claim every length in \([ad,b_jd]_{\mathbb Z}\) is available under the open-ball constraint whenever \(d\ge B_j(z+T(n)+H)\). Take \(B_{j+1}=8B_j\) and choose \(B_0\) as above, increased by a further fixed factor below.

Assuming the claim for j, stop if \(b_j\ge\lambda-\epsilon\). Otherwise use §3 and apply induction to the two actual pairs of distances \(i-t,l-t\), each at least \(d/8\). Their consecutive intervals add to an interval because all combinations are legal. Including the fixed sections, the new interval starts no higher than
\[
                   a(d-m-2t)+10m+2t+2H+2\le b_0d ,
\]
using \(\xi<c_0/100\) and increasing \(B_0\). Its upper endpoint is at least
\[
       b_j(d-m-2t)+Lm+2t-2
            \ \ge\ b_jd+(L-b_j)m-15H-2\ \ge\ b_{j+1}d .
\]
Here \(m\ge\rho d/2,\ L-b_j\ge\epsilon-\xi\), so a single choice \(B_0\ge 1000/(\epsilon\rho)\) beyond the previous conditions suffices. Combine the new interval with the previous interval for u,v. This proves the claim. The number of amplifications is finite since \(L-b_j=(1-\rho/4)^j(L-b_0)\), with all parameters fixed independently of n and N. This proves (1).

## 5. Independent controls

The [finite checks](interval_check.py) include actual unions of cheap paths, projections of the binary cycle space to subsets of the incidence rows, simultaneous choices on adjacent geodesic segments and the collar calculations. The [receipt](interval_check.txt) includes a regression for the rejected direct opposite-ball step. Its two distinct approaches land on the same sphere. The second can take a first step farther from the opposite endpoint than the original distance. No universal geodesic collinearity of the adjusted labels was used.

See also the [three-segment induction](expander_sphere_middle.md), [localized crossing](expander_sphere_strict.md) and [independent weighted crossing](shared_weighted_spheres.md) which remove the layer-diameter term at a smaller final slope, with [the improved seed](cheap_seed.md).

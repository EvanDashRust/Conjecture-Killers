# A third recursive interval in the middle crossing

2 January 2027 UTC. This is an independent repair at the [seed price scale](geodesic_interval.md#1-result), without a thin-layer or square input. The conclusion reaches a factor arbitrarily close to two. Instead of assuming that new sphere labels are on an old geodesic, pay the two slacks explicitly. When they are large there is a **third** protected interval inside the middle crossing. The proof uses the [unweighted crossing at factor two](sphere_crossing.md#1-a-finite-crossing-test). It gives no factor strictly above two.

## 1. Statement and the inductive guard

Use the assumptions of [the damaged seed construction](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged), with
\[
                  q=1+1/(1-\delta),\qquad
                  T(n)=n^{2/(q+2)}\ln^{(4q-2)/(q+2)}(2n).
\]
In particular X is simple, 2-connected, dyadic-free on \(n\le2N\) sites, z sites below degree three, the numerical one-defect comparison is strict, and we use the same basis, unit, and physical spread inputs. The version with \(\delta=0\) uses its trivial-path variant.

Let J be any connected induced subgraph of X containing distinct sites u,v at **intrinsic** J-distance d. Put \(f=\operatorname{dist}_J(u,\cdot),\ g=\operatorname{dist}_J(v,\cdot)\). Assume
\[
    w\in V(J)\text{ missing any X incidence}
                \quad\Longrightarrow\quad
                    f(w)\ge d-1\ \text{or}\ g(w)\ge d-1 .       \tag{1}
\]
We do not require 2-connectivity of J or any comparison at its own order. For every fixed \(0<\epsilon<1/4\), for sufficiently large \(B_\epsilon\), at \(d\ge B_\epsilon(z+T(n))\) the genuine simple u,v prices **in J** include
\[
                     [(1+\epsilon)d,\,(2-\epsilon)d]_{\mathbb Z}.
                                                                    \tag{2}
\]
In particular in X the paths can be required to have their open parts inside both open d-balls. Apply (2) to the component containing an original geodesic in the induced intersection of the two open balls with the two terminals restored. Its distance is still d and every lost star has original distance at least \(d-1\) to one of the ends. Intrinsic distances cannot decrease.

## 2. The initial interval and the middle crossing

Keep the central \(\lfloor d/4\rfloor\) edges of a J-geodesic. Its sites have both f and g at most \(5d/8+2\), so by (1) every X walk of length at most \(d/3\) starting there stays in J at large d. This follows by considering the first lost incidence and using intrinsic distances up to it. In particular the central segment is an X-geodesic, and every X distance of at most \(d/3\) from it is the actual J distance too. Use [the seed construction with z charged](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged) on this quarter, with D there equal to its length. For the rise tests forbid the other sites of the original J-geodesic. Any such site in a test ball has its true coordinate distances from the test ends, since the radius plus the section length is \(o(d)\), so the forbidden-site condition is valid. Likewise if a unit support touched the old exterior it would do so at the original coordinate distance, which is excluded by the window buffers. All supports are in J.

Consequently, with \(c_0=10^{-7}\), and at any fixed \(0<\xi<\min(c_0/100,\epsilon/10)\), the initial interval
\[
                      [(1+\xi)d,\,(1+c_0)d]_{\mathbb Z}          \tag{3}
\]
is available at sufficiently large coefficient in the order threshold. The quarter leaves room for this constant since the seed gives a gain \(\lfloor D/10^6\rfloor\), with bottom loss at most \(\xi d/2\) by the same increase of threshold. Only z of X was used for the rank and window arguments.

Put \(\rho=c_0/100,\ m=\lfloor\rho d\rfloor\). Use the [three sphere trials](sphere_crossing.md#3-choosing-one-interval-at-arbitrary-true-terminals) with f,g in J and tolerance \(\tau=\epsilon/10\). They provide a proper crossing of price p with first and last labels x,y and
\[
 \begin{gathered}
      (2-\tau)m\le p\le10m,\qquad
      f(x)=i,\quad g(y)=l,\qquad
      i+l=d-m,\quad \min(i,l)\ge d/4 .
 \end{gathered}                                                   \tag{4}
\]
The open part lies in a component W of \(\{f>i,\ g>l\}\) in J.

Here are the checks allowing J in this test. Use the real labels adjacent to W **inside J**. The Lipschitz bounds and the geodesic portion give the minimum crossing m there. At a trial without a desired crossing, every open site w in the component of the low union has \(f(w)\le i+2m,\ g(w)\le l+2m\). Thus every X cycle of length at most m containing w lies wholly in J, by (1) at its first possible exit. The [trace argument](sphere_crossing.md#2-the-low-crossing-component) at each such mixed turn is therefore unchanged. In particular when forming the parity map on these selected sites use the cycle space of **X** and its 2-connectivity. The low union itself is connected, and the selected-site rank calculation uses no connectivity premise on J. The real crossing comparison needs only the open order plus two below N, exactly as there. Its three possible exceptions cannot all occur since the open parts are in disjoint intrinsic f bands. The rank threshold holds at large enough coefficient: by [the unpartitioned bound](expander_inherited_cover.md#2-the-interfaces),
\[
        \tau_m(X)\ll z\ln(2n)/m+n m^{-q}\ln^{2q-1}(2n),
\]
so \(m\ge C_\tau(z+\tau_m(X)+\ln(2n))\) after increasing the fixed coefficient, using \(2/(q+2)>1/(q+1)\). This proves (4).

## 3. Trimming asymmetric losses

In any connected induced subgraph F of X with poles a,b at intrinsic distance D, suppose that at every site w missing an X incidence one has
\[
     \operatorname{dist}_F(a,w)\ge D-\beta-1
       \quad\text{or}\quad
     \operatorname{dist}_F(b,w)\ge D-\alpha-1 ,
\]
for nonnegative integers \(\alpha,\beta\), \(\alpha+\beta<D\). On one F-geodesic freeze its first \(\alpha\) and last \(\beta\) edges. Retain the component containing the intervening segment in the graph induced by
\[
       \operatorname{dist}_F(a,w)\ge\alpha,\qquad
       \operatorname{dist}_F(b,w)\ge\beta .
\]
The two new poles on the geodesic have distance \(D'=D-\alpha-\beta\) there. They satisfy (1) at this distance. For an old loss use the triangle inequality at the corresponding pole. For a new loss at the first cut the F-distance to a is exactly \(\alpha\), so its distance to the new b-side pole is at least \(D-\beta-\alpha\); the second cut is symmetric. Removing other components creates no additional losses. Every price in this new test extends by both frozen portions, since all other sites of the frozen portions were excluded by the respective inequalities. We will call this the trimming operation.

## 4. Three independent children

For the two new labels in (4), put
\[
          s_x=g(x)-(d-i),\qquad s_y=f(y)-(d-l),\qquad S=s_x+s_y .
\]
They are nonnegative by the triangle inequality. Take also a **shortest** x,y crossing of cost \(p_0\) with the same labels through W. This is the distance in the induced graph on \(W\cup\{x,y\}\), since a direct edge is impossible at \(m>1\). Then
\[
                      m+\max(s_x,s_y)\le p_0\le p\le10m .       \tag{5}
\]
For example traveling from x through y to v costs \(p_0+l\), at least \(g(x)\).

For the left outer child work in the component from u in the subgraph of J induced by \(f<i\) with x restored. It includes x at distance i. A lost site either has f at least \(i-1\), or is an old loss of J with g at least \(d-1\), in which case its distance to x is at least \(i-s_x-1\). Apply §3 with \(\alpha=s_x,\ \beta=0\) to get a guarded distance \(i-s_x\), freezing \(s_x\) edges at the u end. Reflect at the other side from v to y, using \(g<l\) and y, giving guarded distance \(l-s_y\) and a fixed cost \(s_y\). Both distances exceed \(d/5\).

For the middle child take \(F=J[W\cup\{x,y\}]\). Its two poles have distance \(p_0\). A new loss other than x,y has \(f=i+1\) or \(g=l+1\). In the first case its F-distance to y is at least \(m+s_y-1\), by measuring f. In the second its F-distance to x is at least \(m+s_x-1\), by measuring g. For an old loss of J, \(f\ge d-1\) gives distance to x at least \(d-i-1\ge m+s_x-1\), and similarly for g. At x,y use (5). The trimming lengths
\[
             \alpha=p_0-m-s_y,\qquad\beta=p_0-m-s_x
\]
therefore leave the guarded distance
\[
                                 L=2m+S-p_0                    \tag{6}
\]
whenever \(L>0\). We use this child only when \(L\ge\epsilon m/8\). Its costs are independent of the two outer children: every middle path is in W except for x,y, and the two outer pieces are in disjoint closed spheres, with no other visits to the boundary levels. When not using the middle child we take the original price p, keeping all choices on the outer two.

## 5. Overlapping intervals and the exact price bill

Inductively assume the available interval for every guarded pair at a fixed threshold is \([(1+\xi)d, c d]_{\mathbb Z}\) with \(1+c_0\le c<2-\epsilon\). Apply it to the chosen children, increasing the threshold coefficient for the parent by a fixed factor so that every child meets the previous one. This is possible by the size tests in §4 and \(m\ge\rho d/2\). All children use the same ambient \(n,z\) and N.

Write \(s=2-c\ge\epsilon\). Use the original price p if \(S\le s m/4\) or if \(L<\epsilon m/8\). In this case the new upper price is at least
\[
          p+S+c(d-m-S)-2
                  =c d+p-cm-(c-1)S-2 .
\]
For the first condition the gain before rounding is at least
\((s-\tau)m-(c-1)sm/4\ge sm/2\). For the second, \(p\ge p_0=2m+S-L\), giving gain at least \(sm+sS-L\ge sm/2\).

In the remaining case use all three children with \(p_0-L\) frozen in the middle. The upper price is at least
\[
 \begin{aligned}
         S+c(d-m-S)+p_0-L+cL-3
              &= c d+(2-c)(p_0-m)-3\\
              &\ge c d+s^2m/8-3 .
 \end{aligned}
\]
Indeed \(p_0-m\ge S/2>sm/8\). This identity is the reason to reuse the middle, instead of assuming either of the two new labels is on an original shortest route.

In each case the new interval starts no higher than
\[
                           d+9m+\xi d+3 ,
\]
since the corresponding sum of child distances plus frozen prices is \(d+p-m\) or \(d+p_0-m\), and the summed child distances do not exceed d. Hence the interval overlaps the old one by (3). All sums are of independent integer intervals on disjoint open pieces of a single simple path. The rounding costs are at most one per child.

We can increase c by the fixed amount \(\rho\epsilon^2/100\) at every such stage at sufficiently large threshold, since \(m\ge\rho d/2\). Finitely many stages prove (2). The number of stages and threshold factors can be large but are fixed before applying the result at any order. The coefficient \(2-c\) changes sign past two, so this recurrence alone does not give a strict multiplicative margin.

## 6. A strict margin at the ambient root

Under the additional [multiplicative crossing assumption](../../astra63/weighted_damage.md#physical-conclusion), let \(2<\lambda\le5/2\) be the available slope and put \(\omega=\lambda-2\). In **X itself**, without an opposite-ball requirement on the output, the T-scale already gives
\[
              [(1+\epsilon)d,\,(2+\omega/10^5)d]_{\mathbb Z}     \tag{7}
\]
at every \(d\ge C_{\epsilon,\omega}(z+T(n))\). Apply the ordinary [sphere test](sphere_crossing.md#3-choosing-one-interval-at-arbitrary-true-terminals) at \(m=\lfloor d/1000\rfloor\) and tolerance \(\omega/4\). Take the crossing of cost \(p\in[(2+3\omega/4)m,10m]\). In the left subgraph induced by \(f<i\) with x restored, every lost star is at f-distance at least \(i-1\), since there are no inherited losses at the ambient root. Thus (1) holds at full distance i, with no trimming. The right subgraph at \(g<l\) and y similarly satisfies (1) at distance l.

Use (2) separately on both with tolerance \(0<\xi<\min(\epsilon/2,\omega/10^5)\). The new upper end is at least
\[
                 (2-\xi)(d-m)+p-2
                       \ge 2d+3\omega m/4-\xi d-2,
\]
above the advertised endpoint. The lower end is at most \((1+\xi)d+9m+2\), overlapping the earlier (2) on X. This proves (7). No proof of simplicity relied on an opposite-ball constraint; the two actual domains are disjoint off the crossing ends as in §4.

## 7. The strict margin with one guarded side

In fact (7) holds in J whenever **every** lost star satisfies \(f\ge d-1\). This version can require the resulting path to stay in the open d-ball about u, except for v itself, by the same induced restriction at the start. It still does not claim the opposite-ball requirement at the enlarged upper endpoint.

Use \(m=\lfloor d/1000\rfloor,\ i=\lfloor d/2\rfloor+4jm,\ l=d-i-m\) for \(j=0,1,2\). This time take the following sets rather than opposite distance balls.

* The first side is \(A=\{f\le i\}\).
* In the component of \(\{f\ge i+m\}\) containing v take its **intrinsic** closed ball B of radius \(2l\) about v.
* Use the component W of \(J-(A\cup B)\) containing the intervening open part of the original geodesic.

The two sets of exterior contacts have distance at least m by f, with equality along that geodesic. A contact x on A has \(f(x)=i\). At a contact y on B either \(f(y)=i+m\) or y has intrinsic B-distance exactly \(2l\) from v. Indeed if \(f(y)>i+m\), its neighbor in W is in the same high-level component and outside that intrinsic ball. The [low crossing proof](sphere_crossing.md#2-the-low-crossing-component) at \(\lambda,\omega/4\) still applies inside J. Every tested low-union open vertex has \(i<f\le i+3m\), far from every f-loss, so all cycles of length at most m through it are in J. The real labels, order comparison and three-trial count are unchanged. Thus we have a crossing of the same price p as in §6.

On A use (2) at tolerance \(\xi\) with full distance i. Its boundary is at \(f=i\), so (1) holds there. An internal visit to a **different** site of level i creates no conflict: only the site x is on both the crossing and A. On B write \(L'=\operatorname{dist}_B(y,v)\in[l,2l]\). If \(2l-L'<\xi d\), keep an actual geodesic there. Otherwise \(f(y)=i+m\). Any B site missing an X incidence lies at \(f=i+m\), at intrinsic B-distance \(2l\) from v, or at \(f\ge d-1\). The first two types are at distance at least l from v. The last is at distance at least \(l-1\) from y by f. Use §3 at \(\alpha=\beta=L'-l\). This gives a guarded child of distance \(2l-L'\ge\xi d\).

Consequently B supplies an interval, possibly a singleton, of upper endpoint at least \(2l-\xi d-1\) and lower endpoint at most \(2l+1\). In the trimmed case this follows by adding \(2(L'-l)\) frozen steps to (2) with tolerance \(\xi\). A and B are disjoint and their paths join simply with the fixed crossing. The new upper price is at least \(2d+3\omega m/4-2\xi d-2\); the new lower is at most \((1+\xi)i+2l+10m+2<1.6d\). Use also (2) on J to overlap the two intervals, proving (7). The radius cap in B is needed for this price estimate. Without it one might first meet a label whose only admissible path to v above the cut is arbitrarily expensive.

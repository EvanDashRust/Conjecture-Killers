# A strict interval beyond twice the distance at the seed threshold

2 January 2027 UTC. The crossing need not end on an original shortest route. We price the two slack variables on the **actual exterior incidences**, moving the troublesome near-boundary sites onto the label list first. This upgrades [the factor-two argument in an induced region](expander_sphere_middle.md) under the separate [weighted multiplicative input](../../astra63/weighted_damage.md#physical-conclusion). There is no level-diameter term in the result.

## 1. Statement and exact dependencies

Use the damaged seed hypotheses of [the geodesic interval proof](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged). In particular X is simple, dyadic-free and 2-connected of order \(n\le 2N\) under strict numerical comparison, with z sites below degree three. Use
\[
        q=1+\frac1{1-\delta},\qquad
        T(n)=n^{2/(q+2)}\ln^{(4q-2)/(q+2)}(2n),\qquad 0\le\delta\le1/4 .
\]
At \(\delta=0\) use the stated trivial-path variant of the seed and rank assumptions. Take \(2<\lambda\le5/2\) supplied by the **two-ended physical** conclusion of [weighted damage](../../astra63/weighted_damage.md#physical-conclusion), with its earlier dependencies. Put
\[
                     \eta=(\lambda-2)/10,\qquad \sigma=5\eta=(\lambda-2)/2.
\]
Use any connected induced J in X with two sites u,v at intrinsic distance d, writing \(f,g\) for the two distances in J from u and v respectively. At every site w of J missing an X incidence assume
\[
                           f(w)\ge d-1\quad\text{or}\quad g(w)\ge d-1.     \tag{1}
\]
For every fixed \(0<\epsilon<1/4\), some finite \(B_\epsilon\) independent of the numerical cutoff suffices for
\[
 \boxed{\displaystyle
           d\ge B_\epsilon(z+T(n))\quad\Longrightarrow\quad
         [(1+\epsilon)d,\,(2+\sigma)d]_{\mathbb Z}
                          \subseteq\mathcal L_J(u,v).}                    \tag{2}
\]
For an actual pair in X the same interval is available with **all internal sites strictly in both open d-balls**. Take J to be the component containing a geodesic in the induced intersection of those open balls with u,v restored. Any lost star has original distance at least \(d-1\) from some end, and intrinsic distances cannot decrease.

This is a fixed improvement of the factor two, possibly smaller than the slope supplied by the weighted input. It is conditional on that input and on the stated seed and rank ingredients. The proof neither uses nor proves a strict slope in a system with arbitrary vertex losses not satisfying (1).

## 2. A middle crossing with both endpoint slacks paid

Set \(c_0=10^{-7}\), \(\rho=c_0/10^4\), \(m=\lfloor\rho d\rfloor\) and \(r=\lfloor\eta m/100\rfloor\). We can take \(d\ge B_0(z+T(n))\) with a sufficiently large fixed \(B_0\). In particular \(m\ge\rho d/2,\ r\ge1,\ 2r<m\). At each of the three positions
\[
                    i=\lfloor d/3\rfloor+25jm,\qquad j=0,1,2,
                    \qquad l=d-m-i,
\]
take the component W of \(\{f>i,\ g>l\}\) in J containing the open part of the middle m steps of one fixed u,v geodesic. Its exterior neighbors in J are in the two disjoint nonempty classes
\[
              A=\{x:f(x)=i\},\qquad B=\{y:g(y)=l\},
\]
restricted to sites adjacent to W. This follows from the two Lipschitz bounds and \(f+g\ge d\). A proper crossing has different endpoints in A,B and nonempty open part wholly inside W. At its two ends define
\[
           s_x=g(x)-(d-i),\qquad s_y=f(y)-(d-l),\qquad S=s_x+s_y .
\]
All slacks are nonnegative integers. Every x,y crossing has length at least \(m+\max(s_x,s_y)\), by checking both distances. The original shortest crossing has length m.

**Claim.** For one trial there are x,y and a single actual proper crossing of price p satisfying
\[
        \boxed{\quad 0\le s_x,s_y\le21m,\qquad
              (\lambda-2\eta)m+\tfrac\lambda2 S\le p\le400m .\quad}                    \tag{3}
\]
We will use the strict gain even when both slacks are large.

## 3. Keeping all losses away from the central component

Suppose (3) fails at all three trials. Work at one trial. Call exterior labels with slack at most m low and the others high. Take the union of the edges of all proper crossings between **low** ends with price at most \(20m\). Let Z be the component of the ordinary part containing the open middle of the geodesic. Write F for this component with all the incidence edges of this union there, with their real ends. Each F edge belongs to a witnessing crossing completely retained in F, by connectivity of its open part. Every ordinary site w in Z satisfies
\[
                   f(w)\le i+20m,\qquad g(w)\le l+20m .         \tag{4}
\]
In particular every X cycle through w of length at most r lies inside J. Otherwise at its first departure the bounds (4) plus r contradict (1).

Mark an ordinary site of Z if it has an approach of length at most r to some high label with the whole path before its final edge in W. Give it that label's color. The two colors cannot both apply, since two such approaches would give an A,B crossing of length at most \(2r<m\) by simplifying in W. None of the geodesic's middle sites are marked, since \(f+g=d\) there and \(f+g>d+m\) at a high label. Keep a choice of such an approach at each marked site.

Let \(\tau_r\) be the codimension of the span of all X cycles of length through r. At most
\[
                                 2+2\tau_r                      \tag{5}
\]
**unmarked** ordinary sites of Z can miss an X incidence in F. Indeed at each such site w any short simple X cycle using both an F edge and an edge missing from F there lies inside J by (4). Consider the part containing that turn between successive visits to the exterior of W, or the whole cycle if it stays in W. In the former case both ends are low by the absence of a mark at w, and are of the same color since the price is below m. They may be the same site.

Fold each of the two boundary colors into its own separate label for this substitution only. The indicated part is a simple cycle, possibly a digon, meeting a witnessing low path on the common F edge at w. In the direction of the missing edge follow this cycle from w to its next meeting with the witnessing path. The next meeting is distinct from w by the common edge. Substitute that portion, or exchange parallel incidence records in the digon case. It gives a single path retaining the missing edge at w, at cost at most \(20m+r\). Opening its two boundary edges gives a genuine crossing between low ends, even if the label on one side has changed. If it costs more than \(20m\) it satisfies (3) already, since both slacks are at most m. Otherwise its interior still contains w, so the missing edge was present in F, impossible.

The parity of the F incidences at each selected w therefore vanishes on the short span. Apply the [selected incidence rank calculation](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows) to the connected F inside 2-connected X. Its projected rank at b selected sites is at least \(b/2-1\), proving (5). This argument uses the cycle space of X, with no connectivity assumption on J beyond its statement.

## 4. Moving the marks to the actual boundary

Remove the marked sites from the ordinary graph Z and take the component \(Z'\) containing the open middle of the original geodesic. Keep precisely the F edges meeting \(Z'\), including **all** incidences from \(Z'\) to old low labels and to the removed sites. No F edge joins \(Z'\) to another unmarked ordinary component by definition. Thus in the resulting subgraph \(F'\) of X the actual low count on \(Z'\) is at most \(z+2+2\tau_r\). Every exterior site of \(F'\) is called a new label, with its old color or its mark color. Both colors occur by the original geodesic.

For each new label a fix a route to its associated original label \(\pi(a)\). Use the trivial route at an old low label. At any marked site use its fixed high-label approach. This has length at most r. Every site of Z it meets is marked, by the remaining part of the same approach. Thus it misses \(Z'\) entirely. Two such routes of different colors cannot intersect, by the same minimum m. Each nontrivial route sees only one original boundary label and avoids every new label of the opposite color. It follows that **every** proper crossing of \(F'\) between the two colors extends to one true proper A,B crossing by adding at most \(2r\). A marked site encountered on the extension is no longer ordinary in \(F'\).

The original slacks now attached to the new labels are at most \(21m\). In fact for a removed A site a use \(g(a)\le l+20m\) by (4) and \(g(\pi(a))\le g(a)+r\), subtracting \(d-i=l+m\). The B case is symmetric. This upper bound is what makes a fixed cutoff on **ordinary** crossing lengths usable with the weights below.

One further point is important. Every site of \(Z'\) has distance at most \(20m\) to **some** new label inside \(F'\). Follow the original short F crossing witnessing that site to its first exit from \(Z'\), in either direction. If a marked site is hit then it is already a new label. The traversed portion has used only retained edges. The two exit labels in this reasoning do not need opposite colors.

## 5. Why the largest crossing is bounded

In \(F'\) assume some proper crossing costs more than \(100m\). Choose one of least cost p above this threshold. If \(p>300m\), take the site at coordinate \(\lfloor p/2\rfloor\). Reach a label by a simple route of cost at most \(20m\) using §4, stopping at its first label. We claim that **every** hit on the chosen p-path lies within \(20m\) of the middle coordinate along that path, even if the route does not visit it monotonically.

Indeed cut at consecutive visits to the p-path. A portion shorter than its coordinate span would substitute on that path to give a shorter proper crossing, since the portion has private open interior off the path and no internal label. Thus its span must exceed \(p-100m\), or the new crossing would contradict the choice of p. Such a portion would have one tip in the first \(100m\) coordinates and the other in the last \(100m\). Before the **first** such portion, the coordinate displacement from the middle is at most the cost already spent, at most \(20m\). Hence a first such portion is impossible. The claim follows.

The attained label is therefore neither endpoint of the p-path. Use the final segment from the last hit to that label, and the half of the p-path from this hit to the endpoint of the opposite color. These portions are disjoint off their common end. This is a simple proper crossing costing at least \(\lfloor p/2\rfloor-20m>100m\) and at most \(\lceil p/2\rceil+40m<p\). This contradiction proves \(p\le300m\). But such a crossing then lifts by §4 at price between \(100m\) and \(300m+2r\), satisfying (3) already. We conclude that all proper crossings in \(F'\) cost at most \(100m\).

## 6. Weighted comparison on this component

The three possible open sets \(Z'\) of the trials are disjoint since by (4) they occupy different f bands. At least one satisfies \(|Z'|+2<N\), since otherwise \(3(N-2)\le2N\), impossible at the orders in question. All low sites for this test are paid by §4. All proper paths between any two distinct labels in \(F'\) cost at most n by simplicity, so n can be the crude all-pairs parameter in the logarithmic error term. Only the opposite-color **crossings** need the much stronger §5 cap.

On the chosen trial give every incidence at new label a the nonnegative integer weight
\[
                   11m-\lfloor s_{\pi(a)}/2\rfloor .
\]
For an A,B crossing after restoration at x,y, the original metric gives \(p\ge m+S/2\). Thus its price \(p'\) before restoration obeys
\[
                  p'\ge m+S/2-2r .
\]
In particular the minimum of \(p'\) plus both new weights over the true two-color test in \(F'\) is at least \(m-2r+22m\). Apply [weighted damage (1)](../../astra63/weighted_damage.md#physical-conclusion) in that test. Its conclusion, after cancelling the common shift, gives one choice satisfying
\[
 \begin{aligned}
             p' &\ge \lambda(m-2r)
                  +\lambda(\lfloor s_x/2\rfloor+\lfloor s_y/2\rfloor)
                  -O_\lambda(1+z+\tau_r+\ln(2n))\\
                &\ge \lambda m+\tfrac\lambda2 S-2\lambda r
                  -O_\lambda(1+z+\tau_r+\ln(2n)).
 \end{aligned}
\]
The two terminal weights refer to the very labels of this passage. No exchange between two minimizing or maximizing choices is used.

For clarity, the rank estimate in [the seed computation](two_sphere_interval.md#2-starting-with-the-original-low-sites-still-charged) is
\[
            \tau_r\ll z\ln(2n)/r+n r^{-q}\ln^{2q-1}(2n).
\]
As \(r\gtrsim_{\rho,\eta}d\), increasing \(B_0\) makes the displayed error at most \(\eta m\), using \(2/(q+2)>1/(q+1)\). The cost \(2\lambda r\le\eta m/20\) is absorbed as well, since \(\lambda=2+10\eta\). Consequently \(p'\ge (\lambda-2\eta)m+\tfrac\lambda2 S\). By §5 the restored price is at most \(100m+2r\), contradicting denial of (3). This proves the claim at fixed coefficients independent of the ambient order.

## 7. Amplification with two trimmed end sections

By [the intrinsic seed argument](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing) the interval
\[
                         [(1+\xi)d,(1+c_0)d]_{\mathbb Z}
\]
is available under (1) at sufficiently large threshold, for any \(0<\xi<\min(\epsilon/10,c_0/100)\). This uses the geodesic and rank inputs only. Suppose inductively that the upper coefficient is c for some \(1+c_0\le c<2+\sigma\), with the same lower coefficient. Increase the current threshold coefficient by a factor of eight before the next step.

Take x,y,p as in (3). Use the two outer children of [the trimming argument](expander_sphere_middle.md#4-three-independent-children). We include the guard details. In the component from u induced by \(f<i\) with x restored, take one geodesic from u to x. Its length is i. Freeze the first \(s_x\) edges and cut away all sites at distance below \(s_x\) from u in that component. Retain the connected component of the remainder containing the final segment. The new ends have intrinsic distance \(d_1=i-s_x\), by geodesicity. Every site losing an X incidence obeys (1) at these new ends with distance \(d_1\).

* At a loss from the first restriction the site has f at least \(i-1\), so its distance from the new initial end is at least \(i-1-s_x\).
* At an old loss in J, (1) gives \(g\ge d-1\) since \(f\le i\). Its distance from x is at least \(d-1-g(x)=i-s_x-1\).
* A new loss on trimming has distance exactly \(s_x\) from u before trimming. Its distance from x is therefore at least \(i-s_x\).

The child is induced in X. Its variable path attaches to the frozen first portion only at their common site. Apply the same construction from v to y with \(d_2=l-s_y\). The two ambient closed sets \(f\le i,\ g\le l\) are disjoint. They meet the chosen crossing only at x,y respectively. Both child distances are at least \(d/5\) by the slack cap. Thus the two inductive intervals are independently realized on one simple u,v path, with fixed total cost \(p+S\).

The sum interval starts at most at
\[
                     p+S+(1+\xi)(d-m-S)+2
                              \le (1+\xi)d+400m+2 ,
\]
which overlaps the seed interval by the choice of \(\rho\). Its upper end is at least
\[
 \begin{aligned}
                 p+S+c(d-m-S)-2
                  &\ge cd+(\lambda-2\eta-c)m+(1+\lambda/2-c)S-2\\
                  &\ge cd+3\eta m-2\\
                  &\ge (c+\eta\rho/10)d .
 \end{aligned}
\]
Indeed \(1+\lambda/2-c\ge0\), \(\lambda-2\eta-c\ge3\eta\), and the original threshold may absorb rounding. This is the strict gain past coefficient two. Finitely many steps, with a fixed threshold enlargement per step, give (2).

The use of nonnegative integer weights in §6 is solely a comparison to obtain one **physical** middle crossing. Neither its labels nor the prices of the two recursively chosen paths are changed after their joint choice. This proof does not supply a numerical value of the original multiplicative input or an absolute vertex ceiling.

## 8. Retaining more of the strict slope

There is a further improvement at the same price scale. For any fixed \(0<\zeta<1/(2\lambda)\), one can replace \(\sigma\) in (2) by
\[
                 \sigma'=\left(\frac{\lambda+1}{2\lambda}
                                             -\zeta\right)(\lambda-2).
\]
The extra estimate is that a short crossing going near a high label has to pay the slack **in both directions** along that crossing.

Put \(\omega=\lambda-2,\ \theta=\zeta\omega/100\). Retain \(\rho\), use \(r=\lfloor\theta m/100\rfloor\), and classify a low label by slack at most \(\theta m\). Keep F up to price \((\lambda+4\theta)m\) in §3. Seek (3) with \(\theta\) in place of \(\eta\) in the lower price bound and with each slack bounded by \(((\lambda-1)/2+3\theta)m\). The original geodesic avoids the marks since \(2r<\theta m\). At an unmarked mixed turn, if a new price between low ends exceeds the F cap it already exceeds the desired lower bound, since \(S\le2\theta m\) and \(\lambda\le5/2\). Thus (5) holds unchanged at the new r.

For an A-colored new marked label a with true label x choose a witnessing original F path of price \(p_0\) from low \(x_0\) to low \(y_0\) through a. On both parts measure g. Since \(g(a)\ge g(x)-r\),
\[
     (\lambda+4\theta)m\ge p_0
           \ge 2g(a)-g(x_0)-g(y_0)
           \ge m+2s_x-s_{x_0}-2r .
\]
This gives the required slack cap. Similarly use f on the other side. The shorter F witnesses still give the distances through \(20m\) in §4, and the bound of §5 is unchanged. Increase the coefficient on the threshold in §6 for the smaller r. The resulting weighted price with \(\theta\) in place of \(\eta\) proves the new (3).

In the final induction put \(c_*=2+\sigma'\). For every \(c\le c_*\), the gain before rounding in §7 is at least
\[
 \begin{aligned}
  (\lambda-2\theta-c_*)m+(1+\lambda/2-c_*)S
   &\ge m\{\lambda-2\theta-c_*+
                           (1+\lambda/2-c_*)(\lambda-1+6\theta)\}\\
   &\ge m(\lambda\omega\zeta-5\theta).
 \end{aligned}
\]
Here the coefficient of S at \(c_*\) is negative with magnitude at most \(1/2\), and \(S\le(\lambda-1+6\theta)m\). The last quantity is a fixed positive multiple of m. Use a fixed sufficiently small increment of c until reaching \(c_*\). This only changes constants.

All versions are modular in the scale of the initial interval. In particular if using [the improved seed](cheap_seed.md) at \(0<\theta'<1/8\), one may use its threshold function \(T_{\theta'}(n)\) throughout with the additional seed inputs there. The intrinsic initial interval is the only use of the larger T, apart from absorbing the rank error in §6. The latter still works because
\[
                      \frac{2-\theta'}{q+2-\theta'}
                                      > \frac1{q+1}.
\]
This last extension uses just a seed with some fixed positive gain and its bottom arbitrarily close in ratio to one. If its gain differs from \(c_0\), decrease \(c_0\) and \(\rho\) together before applying §§2–7.

[Finite checks](shared_weighted_spheres_check.py) and [receipt](shared_weighted_spheres_check.txt) cover 10,200 old witnesses cut at new labels, 1,134 actual lifts, 6,000 midpoint splices or first-shortcut tests and 24,000 exact weighted amplifications. The fixtures test local path and arithmetic steps independently of the global theorem inputs.

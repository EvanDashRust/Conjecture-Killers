# Growing stretch, actual deletions and the expansion cost of a level gap

2 January 2027 UTC. We give the growth dependence in [the fixed-stretch proof](radial_fixed_stretch.md) and several consequences. The radial lower cost concerns all paths from the **whole initial ball** to one whole high component. No maximum degree or uniform routing congestion appears as an assumption.

## 1. Constants and a growing price ratio

Use the same hypotheses, \(f,i,d,D,P,B(r)\) as [the fixed-stretch statement](radial_fixed_stretch.md#1-statement), with \(r\ge r_0\) an integer large enough for the protected interval calculation. There is a finite constant \(K_0\) depending only on the analytic inputs such that for every \(C\ge1\), with
\[
                              F(C)=\exp(K_0 C\ln(2C)),
\]
the implications there hold with
\[
      \boxed{\displaystyle
             F(C)(r+B(r))\le d
                \quad\Longrightarrow\quad
         \sum_v w(v)\le F(C)r,\qquad w(W)\ge1\quad(|W|\le Cd).}        \tag{1}
\]
All paths W have the indicated ends in \(\{f\le i\}\) and D. The constant \(r_0\) does not depend on C. To see this explicitly, in §2 of that proof use \(K=20C\), giving
\[
              \ln A+\ln(1/\kappa)=O(C\ln(2C)).
\]
In §§3–5 the preliminary weights have total at most \(4d\). The two smallness parameters c and \(c_C\) can both be taken to be \(c_*/(A+\kappa^{-1}+1)\) at small fixed \(c_*>0\), since the lost length divided by d is bounded by
\[
     1/20+O\left(A(r/d+c)+(1+\kappa^{-1})(B(r)/d+c)\right).
\]
The prescribed usable windows, endpoint rounding and the sumset comparison require only \(r\ge r_0\) independently of C. This proves (1) after increasing \(K_0\).

In particular put
\[
                          T=\frac{d}{r+B(r)}.
\]
Along \(T\to\infty\), for any fixed \(0<\gamma<1\) one can use
\[
        C=c_\gamma\frac{\ln T}{\ln\ln T},\qquad
        \sum w\le T^\gamma r=o(d)
\]
by choosing \(c_\gamma>0\) sufficiently small. At \(d\ge n^b,\ b>1/(1+p)\), \(r=\lceil n^\rho\rceil,\ (1-b)/p<\rho<b\) and \(z\le n^{b-\eta}\) for fixed \(\eta>0\), the ratio T grows by a fixed power. Thus the allowed stretch is at least \(c'\ln n/\ln\ln n\). With [the difference-count inputs](price_difference_seed.md#3-iteration-consequence) any fixed \(1<p<2\) is allowed. For example, at distance comparable to \(\sqrt n\) and \(z\le n^{1/2-\eta}\), any fixed \(\rho>1/4\) below one half can be used after choosing p. By first taking a slightly smaller admissible exponent and then \(\gamma\) small enough, the final weight is at most \(n^\rho\).

## 2. Traffic and ordinary separators

Let \(\mathcal P\) be any fractional family of genuine routes across the given gap, with unit site capacity at the sites strictly between the two indicated levels. The ends and all other sites can have unlimited capacity. Its total weight on paths costing at most \(Cd\) is at most \(F(C)r\), by (1). For longer paths charge only the open traversal between the last visit to level i and the first subsequent visit to D, choosing the last visit before the first D hit. The following slightly stronger version makes this volume charge precise.

Let \(A=\{f\le i\}\). Every A-to-D path has a portion from its last A site before its first D hit to that hit. It has nonempty open interior entirely in
\[
                 U=C_i-D-\{f=i\},\qquad
           C_i=\text{the component on levels at least i containing D}.
\]
It stays there because after the last visit it cannot drop below i and must reach D. This U may include sites above level \(i+d\) belonging to other branches. If unit capacity is imposed throughout U, every fractional family of total mass k satisfies
\[
                     \boxed{\displaystyle
              |U|\ge (Cd-1)\,(k-F(C)r)_+ .}                         \tag{2}
\]
Use (1) on these trimmed paths. The paths of price above \(Cd\) each charge more than \(Cd-1\) open sites in U. The support of w on levels between i and \(i+d\) suffices, since a trimmed path uses just U there.

In particular there is an **actual vertex separator** in U of order at most
\[
                           F(C)r+|U|/(Cd-1) .
\]
This follows by Menger with unrestricted ends at the two sets. There is also a fixed list of weights making every A-to-D route expensive. Give every vertex its unit traversal cost plus the extra toll \(Cd\,w(v)\). The sum of extra tolls is at most \(Cd\,F(C)r\), and every crossing now costs at least \(Cd\).

## 3. An actual hitting set at every additive slack

Let \(0\le j\le(C-1)d\) be an integer. The paths of cost at most \(d+j\) in §1 all have an **integral** hitting set of at most
\[
                             (j+1)F(C)r                             \tag{3}
\]
sites, still in the support of the weights. Use the directed graph on states \((x,k)\) where k is the excess of the number of edges spent over the increase in f, taking \(0\le k\le j\). For an X edge from x to y the update adds \(1+f(x)-f(y)\ge0\). Start at the allowed initial sites at slack zero and accept at a site of D with any allowed slack. A path of length at most \(d+j\) across the gap fits because its final increase in f is at least d. Conversely take the first D visit from an initial site. On the directed path ending there the final level is exactly \(i+d\), since D is a whole component above that threshold. If the initial level was below i, use the last level-i visit before this first D hit. Its remaining path has cost at most \(d+j\), by nonnegative slack increments. Erase loops to obtain a simple path covered by (1).

Give each state a copy of the weight of its original site. The directed state paths therefore have a fractional vertex cut of cost at most (3). To restrict the allowed cut sites split all states into gates and give unit capacity just at copies of positive-weight sites, arbitrarily high integral capacity elsewhere. The same fractional solution is feasible in the dual distance problem on these gates. Equivalently each directed flow path spends unit weight on charged gates, so every flow has value at most (3) by their unit capacities. Integral maximum flow and minimum cut gives the stated gate cut. Returning to original sites can only decrease its size. This is useful up to additive errors well beyond a fixed window. Formula (3) alone does not give a cheap integral hitting set for every fixed relative error.

## 4. A quantitative demand on ordinary expansion

Suppose the ball A and the high component D have at least \(\alpha_0 n\) sites each for some fixed \(\alpha_0>0\). Let \(\alpha(X)\) denote the original outside vertex expansion. For the separator in §2, the smaller side after deletion still has at least \(\alpha_0n\) sites. More precisely take the reachable side from A and the remaining side with the cut removed. Both have boundary contained in the cut and one has at most half the order. Thus
\[
                       \alpha(X)\le
           \frac{F(C)r+|U|/(Cd-1)}{\alpha_0 n}.                     \tag{4}
\]
There is a stronger estimate using the guarded [path power](radial_uniform_all.md#1-statement-and-order-convention) at any \(0<\delta\le1/4\), \(p_0=1/(1-\delta)\). If k vertex-disjoint open crossings exist, at least \(k-F(C)r\) cost more than \(Cd\). Apply that theorem to their open parts in the original X. If their count exceeds \(1+z\), their summed order is at most a constant times n times the count divided by n to power \(\delta\). Otherwise pay just \(1+z\). Hence Menger and the same split give
\[
                  \boxed{\displaystyle
           \alpha(X)\ll_{\alpha_0}
                  \frac{1+z+F(C)r}{n}+(Cd)^{-p_0}.}                  \tag{5}
\]
Without the positive path power use \(p_0=1\) and (4). The conclusion also rules out excessive traffic through **one** high component even when other branches pay nothing.

For example take \(z=O(1)\), \(d\asymp n^b\) and
\[
                \frac1{1+p}<b<\frac{p-1}{p p_0-1}.
\]
Choose \((1-b)/p<\rho<1-p_0 b\), also \(\rho<b\). The above logarithmically growing stretch with \(\gamma\) sufficiently small absorbs the first term in (5). Thus
\[
         \alpha(X)\ll_{\alpha_0,b}
              d^{-p_0}\left(\frac{\ln\ln n}{\ln n}\right)^{p_0}.        \tag{6}
\]
This gains a logarithmic factor over the direct disjoint-path count. It gives an upper bound on expansion in this geometry, or equivalently an upper bound on a radial gap at a given internal lower witness. It does not force every balanced physical separator to have such a radial gap.

## 5. Many disjoint stretches of one root path

Fix the root o and one geodesic. Use any list of intervals of its levels with nonoverlapping interiors. In each interval use the high component containing the geodesic end at that level. In (1) the total of lengths of the intervals of gap at least \(F(C)r\) **failing** the claimed weighted conclusion is at most \(O(F(C)B(r))\), increasing \(K_0\) if necessary.

Indeed the [fixed-stretch proof](radial_fixed_stretch.md#4-last-visits-to-the-intermediate-levels) uses B only for the number of poor levels on the interval and the summed edge cost of the failed r-step windows on its own central half. The former sum over all intervals is bounded by the common width profile, and the latter by two applications of the aggregate test, alternating the order of the selected windows along the whole geodesic. If the gap-size condition without B holds, a failure therefore requires that interval's own loss at least \(d/F(C)\), after taking \(K_0\) large enough. This gives the assertion. The support of w at a successful interval lies strictly in its level range. For disjoint intervals on this same branch, U in (2) is also disjoint by nesting of the high components, so the simultaneous volume costs in (2) add.

[Finite controls](radial_stretch_check.py) and [receipt](radial_stretch_check.txt) cover 65,812 exact cube subsets, 7,000 induction and 5,994 dyadic rounding inequalities, 16,857 trimmed contacts, 1,044 simple connector cycles and the additive-slack state graphs. Run `python -B radial_stretch_check.py` with NetworkX. These are controls on the finite interfaces, without assuming the fixtures are minima.

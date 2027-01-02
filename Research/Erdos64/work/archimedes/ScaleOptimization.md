# Radius and congestion exponents

Use a fixed guarded exponent \(0<\delta\le1/4\) at the physical minimum of order n. Keep the lower bounds from [M/cycle_neighborhood.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2827b579552d9b02c81098cc9ac4b7c4336fe88/Research/Erdos64/work/mabel_ii/expansion/cycle_neighborhood.md) and its generator and path inputs. Write
\[
 q=1+\frac1{1-\delta},\quad \rho=\frac{\delta q}{q+1-\delta},\quad
 L=2-1/q,\quad \Phi=n^{1/q}\ln^{1-1/q}(2+n).
\]
At \(C\Phi\le R\le n\) with the specified large constant, the lower test uses
\[
 H_R=R\left(1+\frac{R^{1+1/q}}{n^{1/q}\ln^L(2+n/R)}\right)^\rho,
 \quad \kappa(J_R)\gtrsim\min(n,H_R).
\]
At \(R=\lceil n^r\rceil,\ 1/q<r<1\), set
\[
 s=1+\rho(1+1/q),\quad c=\rho/q,\qquad
 g(r)=sr-c,\quad G(r)=\min(1,g(r)).
\]
The lower scale is \(\min(n,n^{g(r)}\ln^{-L\rho}(2n))\) up to fixed factors. Thus any \(\xi<G(r)\) is usable. When \(g(r)>1\) the missing-pair argument in M §2 implies completeness, since the supposed intervening set would have to contain more than n vertices. At equality do not discard the log. Under the same path estimate, **all** physical cycles already qualify at \(r>1-\delta\), since one opened cycle in H costs \(O(n^{1-\delta})\). This also makes the stronger complete-product regime available under its additional inputs.

## Exact table

Here f is a guaranteed auxiliary exponent, with a minus sign meaning any fixed strictly smaller exponent. The two thresholds are strict. A negative or zero threshold does not suffice at nonnegative load exponents. The net from a single-contact law is \(f-\theta\), deficit \(1/2-f+\theta\). With a pair law replace \(\theta\) by \(\nu/2\).

| Radius | f | Single contact \(\theta\) must be below | Pair \(\nu\) must be below |
|---|---|---|---|
| \(C\Phi\) | \((1/q+\rho/q^2)^-\) | \(1/q+\rho/q^2-1/2\) | \(2/q+2\rho/q^2-1\) |
| \(n^{r_0}\), \(r_0=(1/2+c)/s\) | \((1/2)^-\) | 0 | 0 |
| \(n^{1/2-\delta/16}\), conservative | \(1/2+\delta/16\) | \(\delta/16\) | \(\delta/8\) |
| same, full estimate | \(g(1/2-\delta/16)^-\) | \(g(1/2-\delta/16)-1/2\) | \(2g(1/2-\delta/16)-1\) |
| \(n^{1/2}\) | \(g(1/2)^-\) | \(\rho(1-1/q)/2\) | \(\rho(1-1/q)\) |
| \(n^r,\ 1/2<r\le1-\delta\) | \(G(r)^-\) | \(G(r)-1/2\) | \(2G(r)-1\) |
| \(n^r,\ 1-\delta<r\le1\) | 1 | \(1/2\) | 1 |
| \(n\), no generator input | 1 by 2-connectivity | \(1/2\) | 1 for ordinary pairs |

All fixed-power radii use ceilings. The algebraic crossing \(g(r)=1\) is at
\[
          r_c=\frac{1+c}{s}=\frac{3-2\delta}{3-\delta^2}>1-\delta .
\]
At the standard radius the available surplus before taking slack is
\[
       \frac{\delta(q-1)}{2(q+1-\delta)}
             -\frac{\delta}{16}\left(1+\frac{\delta(q+1)}{q+1-\delta}\right)
       >\delta/16 .
\]
This uses \((q-1)/(q+1-\delta)\ge1/3\) and \(\delta(q+1)/(q+1-\delta)\le1/3\). At \(r=1/q\) the pure power fails the generator guard. The first line of the table has the actual generator log included.

## Optimization, not a proposed estimate

If a separately proved load bound has exponent \(a+br\), the slope of the net is \(s-b\) until the all-cycle threshold and \(-b\) afterwards. For \(0\le b\le s\), the best limiting exponent is \(1-a-b(1-\delta)\), approached from the complete side. For \(b>s\), also compare the left endpoint \(1/q+\rho/q^2-a-b/q\). For \(b<0\) the best is at r equal to one. These statements concern the stated piecewise lower certificate and power losses. Slacks must be fixed away from endpoints in an application. For any piecewise affine candidate one compares the endpoints of each segment and the all-cycle jump. If one uses the auxiliary formula alone, replace \(1-\delta\) by \(r_c\) and keep \(\xi<1\) at \(r_c\).

| Candidate | Best certified net **if supplied** | Gap \(1/2-\text{net}\) |
|---|---|---|
| \(K=O(1)\) | 1 | \(-1/2\) |
| \(K=O(R^{1/2})\) | arbitrarily close to \((1+\delta)/2\) from below | near \(-\delta/2\) |
| \(K=O(R)\) | arbitrarily close to \(\delta\) | near \(1/2-\delta\) |
| \(K=O(n^\theta)\) independent of r | \(1-\theta\) | \(\theta-1/2\) |
| unrestricted real choices, trivial bound \(K=M\) | 0 | \(1/2\) |

In particular even a square root of the physical cycle allowance would be enough in the all-cycle regime under the path input. It has not been obtained. Applying this table to a rule such as \(K\sim M/|S|\) merely inserts the missing bound.

For the physical error [SeparatorCongestion §3](SeparatorCongestion.md#3-the-exponent-cost-at-a-minimum), rather than load, the exponent at \(h+j=O(n^\omega)\) is \(1-r-\theta_0(1-\omega)\), \(0<\theta_0<\delta\). Taking \(\omega\) close to \(g(r)\) gives slope \(-1+\theta_0s<0\). Longer radii provably lower that **error**. They do not give an upper bound on the number of demands that must remain on the saturated set. No numerical value of the actual \(\delta\) is assumed.

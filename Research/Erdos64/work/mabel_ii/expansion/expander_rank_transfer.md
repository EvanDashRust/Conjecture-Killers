# How a uniform stronger signed-distance exponent feeds the two-price argument

1 January 2027 UTC. The [six-thirteenths proof](expander_six_thirteenths.md) uses the armed-bin route and only its local tests. This separate calculation records what follows from the stronger quantitative input. Use no fixed-N absorption in that input. A finite-test repair of the path estimate is described in [uniform all-scale paths](radial_uniform_all.md).

Suppose [the signed-distance estimate](signed_power.md#1-result) holds uniformly with exponent \(1/2<\beta<3/5\) in the stated numerical comparison class. Put \(Q=1/(1-\beta)>2\). Then the same expansion, separator and partition assertions hold for all
\[
                   a<\frac{1}{2+1/(2+2Q)} .                     \tag{1}
\]
This is a conditional transfer. The earlier argument avoiding this stronger input is unaffected by its status.

Here are the changes. Fix
\[
                1/(2+2Q)<\rho<\theta<\gamma<1/6
\]
as close to \(1/6\) as desired, and \(x=y-\rho\) in the geometric ladder. For \(y<2\rho\) use the earlier direct quadratic-diameter argument with the partial-link arming proof, unchanged since \(3x<2y,\ 3x<1+\gamma,\ 4x<1+y\). For \(y>1/2\) the full aggregate test still works. At \(2\rho\le y\le1/2\) use the [two-price construction](expander_two_prices.md) with
\[
                   0<\lambda<\mu<\nu<\rho,\qquad
                             \lambda+\mu>1-Qy.
\]
Such choices exist because \(2\rho>1-2Q\rho\).

First suppose \(y\le1/Q\). The number of heavy links is \(O(k t^{1-Qy+\zeta})\) at every fixed small \(\zeta>0\). Otherwise take m such links in [the separate-link test](long_links.md#2-exposing-the-right-comparisons) using \(w\le u=o(m t^{Qy})\). The signed estimate gives positive summed excesses on these m separate components, since
\[
        z+w^{1-\beta}O(m^\beta)=o(m t^y).
\]
In fact some component has an interval of width at least a fixed positive multiple of its distance \(d_e-2\gtrsim t^y\). Restore the two first and last edges. This contradicts the absence of a doubled price difference in \([t^x,t^y]\). For \(y>1/Q\) the same contradiction rules out even \(m=\Omega(k)\). The [high-price incidence proof](four_ninths.md#2-a-gap-with-upper-exponent-greater-than-one-half) then concludes, since it needs only \(x<y\) and \(o(k)\) heavy edges.

In the remaining range, take \(\zeta>0\) small enough in the heavy count that \(1-Qy+\zeta-\lambda<\mu\). The aggregate greedy paths of [§2](expander_two_prices.md#2-excluding-short-routes-with-many-good-links) have summed distance D at least \(c b\ell B\), initial low bill \(o(D)\), order \(O(b\ell U)\), and at most b old labels when b is the chosen list size. The new signed error without the low bill satisfies
\[
                  (b\ell U)^{1-\beta} b^\beta=o(b\ell B)
\]
by the choice of \(\lambda+\mu\). Therefore **one whole chain** has positive signed excess. Its terminal menu contains an interval of width at least its distance, at least \(c\ell B\). Choose two prices there differing by \(\lfloor B/4\rfloor\). The light links are fixed, and the chain contains at most \(\ell\) good heavy steps. The doubled difference is the sum of at most \(\ell\) signed doubled individual differences in real prices, each available at constant arithmetic cost by its theta. This is a successful **weighted** request since \(A\ell=o(B)\). No individual link has been assumed to realize the whole difference. In particular the argument needs no bin-specific information about the stronger signed proof.

The remaining geometric steps use only the class count \(m/\ell=O(k t^\mu)\), \(\lambda<\mu<\nu<\rho\). The final long chain still has \(2x+\max(\nu,2\lambda)<2y\), so its former partial-link arming argument suffices, without a second application of the improved exponent. The later scale at \(y>(1-\rho)/2\) but \(y\le1/2\) is covered by the earlier incidence-group request independently. The bounded initial request, all physical activation counts and the structural stop are unchanged. This proves (1) under the stated uniform hypothesis.

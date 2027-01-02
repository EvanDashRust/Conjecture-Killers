# Superlinear growth through a prescribed edge on a long cycle

2 January 2027 UTC. We measure where the **same real edge** can be taken on a single cycle with little increase in price. The relevant size is a union over alternatives. The growth also supplies many *different* independent sets of switches, one set at a time on a cycle with that edge.

## 1. Result

Use X simple, dyadic-free and 2-connected of order \(n\le2N\), with at most one site below degree three. Use the [uniform path exponent](radial_uniform_all.md#1-statement-and-order-convention) \(0<\delta\le1/4\) and the [localized basis tail](expander_basis_moment.md#1-statements) at the same exponent, including the [guarded comparison inputs](radial_uniform_turn.md#4-uniform-inputs-to-the-quotient-estimate). Put
\[
   a=\frac{1-\delta}{\delta},\quad q=1+\frac1{1-\delta},\quad
   L=2-1/q,\quad \rho=\frac1{1+a(1+1/q)}=\frac{\delta q}{q+1-\delta}.
\]
Take any h vertex-disjoint true simple cycles \(C_i\) of lengths at least d, each with one arbitrarily designated edge \(e_i\). Write
\[
                     U=hd,\qquad
         F=(n/U)^{1/q}\ln^L(2+n/U),\qquad
                         1\le D\le d .
\]
Let J be the union of all simple cycles containing some \(e_i\) of length at most \(|C_i|+D\), using its own length for the comparison. There is an absolute constant with
\[
                    \boxed{|V(J)|\ \gtrsim\
                           U\big(1+D/F\big)^\rho.}                \tag{1}
\]
No comparison between the lengths of different seeds is needed. In particular one seed with \(n\le d^q\) and \(D=d^{1-\xi}\), \(0<\xi<1/q\), gives order at least \(d^{1+\rho(1/q-\xi)-o(1)}\) on cycles through its prescribed edge.

Under [physical section packing](../section_packing.md#1-statement), for any fixed \(J_0\ge1,\ k\ge3\), when \(D/F\to\infty\) there are also
\[
                    \boxed{\Omega_{k,J_0}\big(U(D/F)^\rho\big)} \tag{2}
\]
pairwise vertex-disjoint bounded two-terminal bodies off the designated edges. For each such body some \(e_i\) can be kept on one cycle through that body with k independently variable disjoint full sections of maximum at least \(J_0\). The k within this one body are copies of the same graph. Every combination, in particular all integer lengths of an interval of width at least k, costs at most \(|C_i|+D\) on this cycle. Unused supports do not need to be visited. The proof uses only the [finite-input version of the packing step](shared_all_edges.md), with its other local and compression hypotheses. Formula (1) is independent of that additional step.

## 2. Growth within the price allowance

It suffices to work with \(D/F\to\infty\), hence \(d\to\infty\). The other ranges of (1) follow by taking the original union. Set \(s=c_0(D/F)^\rho\), where \(c_0>0\) is a small fixed constant. The path estimate in X on the seed cycles gives
\[
                      U\ll n(h/n)^\delta,\qquad
                         n/U\gtrsim d^{1/a}.
\]
In particular \(s\ll d^\rho=o(d^{1/a})\) and
\(\ln(2+s)\ll\ln(2+n/U)\). We have \(s\to\infty\). These comparisons also ensure \(U/s^a\gg h\) with a diverging ratio.

Start P with the union of the seeds. In one step admit every actual cycle of price at most T meeting P in an **edge**. Each edge reached by a chain of such steps belongs to some true cycle through the associated seed's \(e_i\) with price increased by at most the sum of the thresholds. This is the [marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices).

Let v be the current order and b count its sites missing incidences of X. There are at most \(b+1\) actual low sites of P. The seed cycles remain disjoint and each is still contained in a 2-connected subgraph of P, even if several components of P just touch at a site. Thus [the same path bound applied to P](radial_uniform_all.md#1-statement-and-order-convention), with \(v/N\le2\), gives
\[
                        U\ll v^{1-\delta}(b+h)^\delta .
\]
Consequently while \(v\le s U\) we have \(b\ge c_1 U/s^a\) for some fixed \(c_1>0\). At a fixed sufficiently large K use
\[
                          T=\big\lceil K F s^{a/q}\big\rceil .
\]
The [basis estimate](expander_basis_moment.md#1-statements) gives
\[
                      \tau_T\ll nT^{-q}\ln^{2q-1}(2T)
                                      \le c_1 U/(8s^a).
\]
In this choice first fix K. For sufficiently large parameters the logarithm is at most a fixed multiple of \(\ln(2+n/U)\) independently of K by the preceding scale comparison, and \(qL=2q-1\).

Since P has at most h components, the [interface rank inequality](expander_front_rank.md#1-lower-bound-for-any-edge-wave) gains at least \(c_2 U/s^a\) edges per step. The hereditary linear edge bound therefore gives \(v\ge sU\) in \(O(s^{1+a})\) steps at most. The total possible price increase is
\[
                    O(K F s^{1+a+a/q})=O(K c_0^{1/\rho} D)
                                    \le D/4
\]
for sufficiently small \(c_0\) chosen after K. If the threshold is already met at the outset no steps are needed. This proves (1). The calculation does not convert the union of cycles into a single long path.

## 3. A low-loss stage and actual alternatives

With \(J_0,k\) fixed, choose a small constant \(\epsilon>0\) in terms of the coefficient of the section packing theorem. Once \(v\ge sU\), continue until \(b\le\epsilon v\). For these additional steps use
\[
                      T_j=\lfloor T/(1+j)^2\rfloor,\qquad j\ge0.
\]
We need at most \(O_\epsilon(\ln(2+n/U))\) such steps, so \(T_j\ge3\) eventually, by the factor \((n/U)^{1/q}\) in F. Throughout these steps
\[
                        \tau_{T_j}\ll U s^{-a}(1+j)^{2q}.
\]
While \(b>\epsilon v\), edge counts increase by a fixed factor \(1+c_\epsilon\). Indeed after j such increases v is at least a fixed positive multiple of \(sU(1+c_\epsilon)^j\), by sparsity, and this makes \(h+\tau_{T_j}=o(v)\) uniformly since \(s\to\infty\). Apply the interface rank inequality again. Continuing the factor beyond the stated count would exceed the edge bound for X. The extra cost is at most \(2T=o(D)\).

At this stage every block of P contains a seed, as we added only cycles sharing actual edges with the previous P. All edges are cyclic. Hence there are at most h blocks and at most h cutvertices. Mark all the cutvertices, the original low site if any, the two ends of each designated edge and the b sites missing incidences of X. These are at most \(b+3h+1\) marks, and \(v/N\le2\). Section packing now supplies \(\Omega_{k,J_0}(v)\) bounded bodies, with all sites off the marks and disjoint on their closed supports. All their nonports thus have their actual full X stars.

For each body choose an edge incident with a nonport and use the marker move to it. The resulting simple cycle has one designated edge outside this body and some interior of the body. It must therefore traverse the body once between its two contacts.
Use the furnished through passage with all k changes independently on that passage. Its extra length is bounded by a fixed constant, so all prices fit the original allowance D. Fixing all but the unit choices gives the interval. This proves (2).

## 4. A uniform version for many seeds

Assume \(D/F\to\infty\). At least half the seed cycles can be given **disjoint lists** of
\[
                     \Omega_{k,J_0}\big(d(D/F)^\rho\big)
\]
bounded bodies each with the property of (2), retaining closed-support disjointness across all lists. To prove this, greedily choose one remaining seed which admits that many disjoint available bodies outside all used supports and all originally designated endpoints. Such a seed need not have an average share of a packing across many different seed choices in general. Here assign each new body in the simultaneous packing to one witnessing seed. For every remaining subfamily of at least half the original size, replacing h by its size changes F by at most a fixed factor. Hence its packing has at least \(cU(D/F)^\rho\) members, at one fixed \(c>0\). Excluding all previously used supports removes at most their total order in bodies, because this new packing is vertex-disjoint. The additional endpoint exclusions cost only \(2h\). Taking the per-seed constant sufficiently small relative to c and the bounded body order, at least half the packing remains, so one seed has enough members. Continue until at least half are assigned.

The exponents here compare activation of **alternative cycles through a specified edge** with actual support order. These bodies need not lie on the seed itself. A thin neighborhood with \(\Omega(U)\) initial sites now needs additional vertices as (1) grows. There is still no lower bound on the internal expansion of the union at its own order. Superlinear growth of this union does not supply that step.

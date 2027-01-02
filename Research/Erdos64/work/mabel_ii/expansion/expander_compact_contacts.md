# Simultaneous access to all contacts at a compact terminal matching

2 January 2027 UTC. We retain the geometry of [the hanging arm test](expander_hanging_arms.md#1-parameters-and-conclusion). A costly connection between two nearest incidences in an off-matching component need not join two different arms. Even a **single** expensive choice at many of the links would force the aggregate degree charge. This includes an expensive last approach to an actual label.

## 1. Parameters

Use the same X, h, e, matching price exponent \(\omega\), degree threshold \(\tau\), and high degree budget (1) of that test. Allow an additional exponent \(\nu>0\) and strengthen the margins to
\[
    0<\omega<\lambda<\mu<\rho,\qquad
     0<\nu<\lambda,\quad \max(\omega,\nu)+\tau<\mu,\qquad
                                \mu+\tau<\rho<e<1/2 .
\]
In particular one can have \(\tau=\omega<1/6\). Write \(U\) for the compact matching support, Z for the fixed explicit list, and T for the union of any collection of old transits \(C_i\) on a matching in the stabilized B. They have disjoint poles. Write \(s\) for the stabilized divisor, \(g=s/\gcd(2,s)\). Then
\[
            |Z|=O(h/L^7),\quad |T|\le|U|\le h^{1+\omega+o(1)},
                       \qquad \operatorname{diam}_X U=o(h^\lambda).
\]

Let V range over components of \(X-(Z\cup T)\) with an incidence at a nonzero position of \(C_i\). We first show that, except for \(O(h^{1-\delta})\) links for some \(\delta>0\),

1. every such V misses all other selected transits **even by adjacency**, and
2. inside each such V, for every nonzero \(C_i\) contact the neighbor used there is within \(h^\rho\) of every site of V seeing T.

Indeed a violation of assertion 1 supplies a violation of 2, since otherwise the passage of length at most \(h^\rho+2\) to another selected transit would contradict confinement at the nonzero start. If 2 fails at \(h^{1-o(1)}\) distinct links take one violating pair per link. Take a geodesic in V between the indicated neighbors. In \(X-(Z\cup T)\) their closed \(h^\rho/4\)-balls about the first ends are disjoint, even when the components were equal: a meeting would give a short connection between nonzero positions on different old openings. Use [the private-ball calculation](expander_long_turns.md#2-many-private-balls-at-a-common-deletion) at exponent \(\epsilon=\rho\) and common deletion \(Z\cup T\), taking S to contain the indicated endpoints at distance one from U. The enlarged deletion count is permissible since \(\omega+\tau<\mu\). Its conclusion at threshold \(\tau\) contradicts the high degree budget. This proves the two assertions.

For each remaining i the **whole** union of \(C_i\) and all its indicated components is therefore private away from Z and the positions of \(C_i\). It contains all X incidences at every site except the zero positions when one restores the actual incidences to Z. The union does not require a price cap or a bound on its order.

## 2. A uniformly chosen small additional deletion

Except on a further \(o(h/L^2)\) links the following holds **for every choice** at i. Take an indicated V and any connected set K in V of at most \(h^\nu\) sites containing an initial neighbor at a nonzero position of \(C_i\). Permit K empty as well. For any component W of \(V-K\) meeting \(K\cup T\) by adjacency, let
\[
                      R_W=W\cap N_X(K\cup T\cup Z).
\]
Then
\[
                           \operatorname{diam}_W R_W\le 2h^\rho . \tag{1}
\]
Each pair of sites is tested separately. Paths witnessing different distances are not required simultaneously.
Suppose otherwise on \(\gtrsim h/L^2\) different links. Keep at most h of these, one choice per link, still with that many links. The chosen \(V_i\) are disjoint by §1. Put
\[
                         Y=Z\cup T\cup\bigcup_i K_i .
\]
All the \(W_i\) are distinct components of \(X-Y\). The size of Y is at most \(h^{1+\max(\omega,\nu)+o(1)}\). A reference neighbor \(p_i\in W_i\) touching \(K_i\cup T\) is within \(h^\nu+2\) of U. By failure of (1) some \(q_i\in R_{W_i}\) has W-distance greater than \(h^\rho\) from \(p_i\). Let \(P_i\) be such a geodesic in \(W_i\).

If \(q_i\) sees \(K_i\cup T\), its ambient distance from U is through \(h^\nu+2\). Otherwise fix one neighbor \(z_i\in Z\). Discard indices whose chosen label occurs only once in this second case, at cost at most \(|Z|=o(h/L^2)\) indices. Keep the original list for the other connections. For each remaining i in that case, choose a partner j with \(z_j=z_i\). Thus there is a return from \(p_i\) to \(q_i\) using a portion close to U, a path inside \(W_j\), and the indicated edges at \(z_i\). Indeed connect \(p_i\) to \(p_j\) by a walk of length \(2(h^\nu+2)+O(dL^3)=o(h^\lambda)\) via U, then use \(P_j\) and \(z_i\). This comparison walk may be simplified. Its purpose is only to force metric proximity. For first-case indices use just the short connection via U.

Every position on the initial \(h^\rho/8\) edges of \(P_i\), at distance more than \(2h^\lambda\) from U, is therefore within \(10(T_X+1)\) of Y in X, where \(T_X=n^{o(1)}\) is its bisection bound. Otherwise the subarc of radius \(2\lceil T_X\rceil+1\) is geodesic in X, since a shortening could not use the deletion. Its middle point is farther than \(T_X\) from the short part of the return. It is that far from the other \(W_j\), since every route there must hit Y. The two remaining flanks are too far by geodesicity in \(W_i\), as any shorter approach at this price also avoids Y. This contradicts bisection, as in [the distance proof](expander_long_turns.md#2-many-private-balls-at-a-common-deletion).

An initial portion reaching ambient distance \(h^\mu/4\) from U would consequently pay \(\gtrsim h^\mu/(T_X+1)\) different physical incidences to Y. Use positions separated in distance from U in the interval \([h^\mu/8,h^\mu/4]\) and stop each short approach at first contact with Y. The last ordinary sites all belong to the indicated \(W_i\), so the charges are separate across i. The high-degree assumption and \(|Y|h^\tau\le h^{1+\mu-\eta'}\) at some fixed \(\eta'>0\) imply this discards only a power-smaller number of indices.

Use the remaining first \(\lfloor h^\rho/8\rfloor\) edges as disjoint paths. All cross distances of their two endpoint sets are at most \(h^\mu\) in X. In \(X-Y\) they are at least \(\lfloor h^\rho/8\rfloor\), or infinite, by geodesicity and the different components. The marginal argument of the [private-ball test](expander_long_turns.md#2-many-private-balls-at-a-common-deletion) now applies. The number of exposed sites is bounded by the same total Y degree just estimated. It gives the prohibited aggregate degree sum, proving (1).

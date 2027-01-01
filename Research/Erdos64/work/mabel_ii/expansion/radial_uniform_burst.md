# At the first active radius, quadratic growth or many new long turns

1 January 2027 UTC. This strengthens [Vivian 813](https://github.com/EvanDashRust/Conjecture-Killers/blob/f8295f5c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-813.md) at the **actual delay scale**. It uses [the first-turn representative](radial_uniform_turn.md) and [the finite all-scale path estimate](radial_uniform_all.md), with the same stated dependencies. It also applies at an activation in a host with no thin-ball premise. There are no repeated names in its cuts.

## 1. One activation

Let H be finite simple dyadic-free and 2-connected, of order \(n\le2N\), with at most one vertex below degree three. Use
\[
     0<\delta\le1/4,\qquad b=1/(2-\delta),\qquad
              p=1/(1-\delta),\qquad q=1+p>2 ,
\]
where \(\delta\) is at most the uniform all-scale exponent. Write \(B_t,S_t\) for actual balls and spheres about an arbitrary root, keeping the whole graph at radii beyond its eccentricity.

Suppose a site x has a partition of its incident edges into two nonempty parts. Let T be the first integer radius at which a simple cycle in \(B_T\) uses one edge at x from each part. This exists by connectivity off x. Assume
\[
                         \operatorname{dist}(v,x)\le T/2
\]
where v is the root. In particular this holds for every early test of [the thin-ball construction](radial_uniform_turn.md#2-one-early-turn) at its first activation, however much T exceeds the original ball radius. Put \(F(T)=T^q/\ln^p(2T)\). For all sufficiently large T,
\[
 \begin{split}
       &n\gg F(T),\qquad |B_{2T}|\gg T^2,\\
       &\boxed{\quad |B_{2T}|\gg T^{2+\delta}
                   \quad\text{or}\quad
                       n\gg T^{\,2+p}/\ln^p(2T).\quad}         \tag{1}
 \end{split}
\]
The second global alternative has an exponent strictly greater than three. The upper constants in comparisons written with \(\gg\) are absolute given the written inputs.

In fact at every integer \(L\ge8\), writing \(w=|B_{T+L}|\),
\[
 \begin{split}
       w&\gg\min\{F(T),TL\},\\
       w&\gg\min\{F(T),TL^{1+\delta}\}
                      \quad\text{or}\quad n\gg T F(L).           \tag{2}
 \end{split}
\]
When y is a noninteger radius argument in asymptotic consequences round it up. In particular once \(L\) exceeds a sufficiently large fixed multiple of \((n/T)^{1/q}\ln^b(2+n/T)\), the first local bound in the second line applies. This last statement follows by inverting \(F(L)\), using \(p/q=b\).

## 2. A small cut would preserve the activation

Let \(\phi\) take the parity of the selected incidences in one of the two parts at x. It is nonzero on \(B_T\) and zero on \(B_{T-1}\). Every witnessing simple cycle in H must reach depth at least T. Both directions from x to a furthest point cost at least \(T-\operatorname{dist}(v,x)\). In particular the length is at least T. Thus **every** actual activation subgraph X of H, of order u and with z low sites, satisfies
\[
                      T\ll z+u^{1/q}\ln^b(2+u) .               \tag{3}
\]
Indeed use the rank-one support in [the joint representative bound](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) with this new lower cost. The proof there uses only nonzero evaluation on a simple circuit and the indicated edge count. Equivalently one can use just the nonbridge block of a witnessing cycle, charging its additional low sites at the distinct sole-contact branches. A consequence of (3) is \(n\gg F(T)\) on H itself.

Fix a sufficiently small absolute \(c_0>0\). If \(w\ge c_0 F(T)\) both local conclusions in (2) hold. Otherwise the sphere at every level \(t\in[T,T+L]\) has size \(\gg T\) by (3) on \(B_t\), since new low sites occur only in its last sphere. Take \(c_0\) small enough for the \(u^{1/q}\ln^b(2+u)\) term to be at most half the required bill for every \(u\le c_0F(T)\). Here \(\ln(2+F(T))=O(\ln(2+T))\) and \(b=p/q\). This gives the first line of (2).

We need more than the sphere counts. For every \(T<t\le T+L\), a minimum vertex separator S in \(B_t\) between \(B_T\) and \(S_t\), with terminal deletions allowed, has
\[
                                    |S|\gg T .                 \tag{4}
\]
To see this keep all components of \(B_t-S\) meeting \(B_T-S\) and restore all sites of S. The induced graph X on that union contains all of \(B_T\) including its edges. Each retained site off S lies strictly before the last sphere, since the cut separates the sets. It therefore has its full H star, including all its former neighbors in S. Thus \(z(X)\le1+|S|\). Apply (3) at order at most w. This argument works even when S meets most of a designated route or contains one vertex incident to a large fraction of the cut edges.

## 3. Either long paths remain in blocks or many branches separate

Choose \(t\in[T+\lceil L/2\rceil,T+L]\) minimizing the sphere size. Put \(W=H[B_t]\), so \(z(W)\le1+2w/L\). By (4) and Menger take \(m\asymp T\) **vertex-disjoint** paths in W from \(B_T\) to \(S_t\). Stop each at its first last-sphere visit and begin it at its last \(B_T\) visit. Paths stay disjoint and each still has at least \(L/2\) edges.

Use the first \(l=\lfloor L/4\rfloor\) edges of every path. If at least half these prefixes lie individually in nonbridge blocks of W, then the uniform all-scale estimate gives
\[
    T L\ll w^{1-\delta}\big(1+w/L+T+w/N\big)^\delta
                   \ll wL^{-\delta}.
\]
Indeed \(|W|\le w\le2N\), the paths are disjoint and \(TL\ll w\) by the current case of §2. Thus \(w\gg T L^{1+\delta}\).

Otherwise there are \(\Omega(T)\) prefixes with a transition at an internal vertex \(x_i\) between two different original blocks in W, allowing bridges. The successor and predecessor there are separated in \(W-x_i\), or those two edges would be on a simple cycle. Write \(D_i\) for the component towards the successor. It misses \(B_T\) since the latter is connected, \(x_i\notin B_T\) by the trimming, and the prefix came from \(B_T\). Moreover all these \(D_i\) are pairwise disjoint. For \(j\ne i\), the chosen path to \(x_j\) avoids \(x_i\), so \(x_j\notin D_i\). If two \(D_i,D_j\) intersected, their union would connect \(x_j\) to \(D_i\) off \(x_i\), using an edge from \(x_j\) into \(D_j\). This contradicts the previous observation.

For each i take the parity of incidences at \(x_i\) into \(D_i\). This functional is nonzero in H by 2-connectivity. Every witness cycle in H must leave W via \(D_i\) in the designated direction, since \(x_i\) is the only exit from \(D_i\) inside W and a simple cycle cannot return to it halfway. The depth of \(x_i\) is at most \(T+l\). Therefore the witness pays at least \(t-(T+l)\ge L/4\) edges of W in that direction, all in \(D_i\) after its first edge. These payments are disjoint, even if many chosen functionals have the same witnessing cycle.

Use the joint quotient argument in H once at rank at most m. The charged cyclic edges of one common representative give
\[
               T L\ll 1+n\big((T/n)\ln(2+n/T)\big)^b .
\]
If \(n/T\ge L^q\) the second global alternative of (2) already holds. Otherwise \(\ln(2+n/T)\ll\ln(2L)\), so \(n\gg T L^q/\ln^p(2L)\). This proves (2). At \(L=T\), \(q=2+\delta/(1-\delta)>2+\delta\), proving (1).

## 4. Combined activation bills

The same proof applies more generally when \(B_T\) carries any activated family imposing at least D **disjointly counted** cyclic edges on every representative of the joint quotient of rank at most h, including on every subgraph containing \(B_T\). Let \(D\ge h\ge1\) and use the bound from [the genuine representative](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) with \(z(X)\) for the subgraph tested. This holds, for example, for disjoint initial charges in disjoint small balls with their chosen tests active in \(B_T\). Every witnessing cycle must then contain the required initial portion, without a demand on its continuation elsewhere.

Use \(D\) in place of the cost T in (3) with its second term replaced by \(u((h/u)\ln(2+u/h))^b\). The saturation threshold is an absolute small multiple of
\[
                  V=D^q\big/\big(h^p\ln^p(2+D/h)\big).
\]
Indeed if \(u<V\), the logarithm at \(u/h\) is \(O(\ln(2+D/h))\). For D sufficiently large the old one possible low site can be absorbed. With \(w=|B_{T+L}|\), (4) now gives \(\Omega(D)\) disjoint paths whenever \(w\) is below that threshold. All the other estimates are unchanged, so
\[
   w\gg \min(V,D L),\qquad
   w\gg \min(V,D L^{1+\delta})\quad\text{or}\quad n\gg D F(L).
\]
The new outward components, if present, are disjoint **inside the newly chosen ball**. Their future witnesses must be activated before using this last comparison again with their joint cost. There is no automatic update of the activation radius, and no unrestricted upper bound on n follows.

[The geometric cut selection](radial_uniform_annuli.md) strengthens \(L^{1+\delta}\) to \(L^p\), hence reaches the \(F(T)\) threshold already at \(L=T\) unless the stronger global order alternative holds. Run `python -B radial_uniform_burst_check.py` with NetworkX for [finite geometric controls](radial_uniform_burst_check.py) of the annular and series-class arguments. [Receipt](radial_uniform_burst_check.txt). The controls test first activation, restored vertex cuts, distinct outward supports, projection of initial sites and exponent arithmetic. The examples need not be dyadic-free.

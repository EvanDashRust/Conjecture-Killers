# A gap parity test at every receiver price

1 January 2027 UTC. In a real terminal menu the [lower-end propagation argument](gap_direction.md) needs a large ratio to start. A minimum-perimeter exchange as in [Vivian 824](https://github.com/EvanDashRust/Conjecture-Killers/blob/05addd59/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-824.md) starts a stronger parity test at *every* adjacent pair. The test lives in a graph with specified terminal strips removed. Section 4 exhibits an infinite dyadic-free obstruction to dropping that qualification at the original gap threshold.

## 1. The physical exchange and its price threshold

In a finite simple connected graph G with distinct terminals s,t, let \(a<b\) be adjacent attained simple path lengths and \(g=b-a\). Color each simple s,t path low or high according as its price is at most a or at least b. An elementary exchange changes one contiguous portion, with the new open portion missing the whole old path. Choose a low and high pair related by such an exchange, minimizing the **perimeter** M of the exchanged cycle. Write
\[
             C=U\cup V,\qquad |U|=\ell,\quad |V|=L,\qquad
             M=\ell+L,\quad c+\ell\le a,\quad c+L\ge b,
\]
where the two tracks run from x to y, lengths count edges and c counts the unchanged prefix and suffix edges. Their vertices excluding the two contacts form F of size c. Set \(R=G-F,\ A=a-c,\ B=b-c\). Each x,y path in R extends through these same fixed strips to a genuine simple path in G. An elementary exchange there extends to an elementary exchange with identical perimeter.

For completeness, an exchange exists by repeatedly taking a price-a path toward a price-b path by restoring the target's prefix until its first subsequent contact with the current path. Each new arc is internally disjoint from that path, the common prefix strictly increases and every exchange uses only edges of the initial union. Hence \(g+2\le M\le a+b\), as in [Vivian 825 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/05addd59/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-825.md). By [relative isometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/05addd59/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-824.md), distances between C sites in R are their circular distances. Indeed, an ear shorter than both arcs gives a third path differing from the originals by the two smaller cycles, by substituting on one track or crossing between tracks. One comparison must cross. Splitting a general shortcut at its C contacts completes that argument.

Call an R edge available if it lies on a simple x,y path of length at most A. The whole U is available. A site \(V_j\) at coordinate j on V has distance sum to x and y in R equal to
\[
                        \min\{L,\ell+2j,\ell+2(L-j)\}.
\]
This follows by taking both possible circular routes in each distance. Thus every site with
\[
                  \lfloor(A-\ell)/2\rfloor<j<
                        L-\lfloor(A-\ell)/2\rfloor                 \tag{1}
\]
is on no such low path. There are at least \(L-1-(A-\ell)\ge g+\ell-1\) consecutive such sites. All incidences at these sites are unavailable, including at least \(g+\ell\) consecutive edges on V.

## 2. Sharp local propagation using both budgets

Put
\[
            \lambda=\max\left\{
                    \left\lceil\frac{M+g}{2}\right\rceil,
                                     M-A\right\}.
\]
Any R cycle of length at most \(\lambda\) is monochromatic for availability. More precisely, if a proper ear of a low x,y path uses an unavailable edge and has length r, and the replaced section has length d, then
\[
                 r-d\ge g,\qquad r+d\ge M,\qquad d\le A.
\]
Indeed the new path must be high, and the lifted exchange is elementary. In particular \(r\ge\lambda\). For a cycle meeting any edge of a low path, every edge off that path lies on an arc between successive path contacts along the cycle. There are at least two contacts by the common edge. Each arc has length at most the cycle length minus one, proving the claim.

At any change along C take the binary functional counting available incidences at that change site modulo two. It is one on C and zero on every simple R cycle of length at most \(\lambda\). Thus
\[
      \boxed{\displaystyle \Lambda(R)\ge\lambda+1\ge g+2,}      \tag{2}
\]
where \(\Lambda\) denotes the least length threshold for generating the binary cycle space. The conclusion holds for **every subgraph of R containing C**, using the very same functional. More generally every simple cycle on which that functional is one has length at least \(\lambda+1\). This is a statement about shortest generators, stronger here than chordlessness or relative isometry alone. A long isometric cycle in an unrestricted graph can be filled by short cycles.

For a bare cycle with complementary tracks of lengths \(\ell,L\) and terminals x,y, we have \(g=L-\ell,\ \lambda=L\), so equality holds in (2) when \(\ell=1\). The test may begin earlier than the deletion of all c sites. Keep any initial part of the prefix and final part of the suffix fixed and shift the terminals to their inner ends. In the corresponding residual graph, replace A by a minus the new fixed price. The same proof of propagation applies since every exchange still lifts. If C still has any unavailable edge, it remains mixed and gives (2) with this replacement. The available edges on C can only disappear as more of the strips are fixed.

## 3. Quantitative charges in the original receiver

Suppose G is dyadic-free, of order \(n\le 2N\) for the one-defect minimum N, with z low sites counted **before** deletion. The [deletion-stable rank estimate](robust_rank.md#1-supporting-any-quotient) applied with one coordinate gives
\[
             \lambda+1\ll z+n^{1-\beta}(1+c)^\beta,\qquad
               \beta=\tfrac12+(\delta/4)^2/10^5.
\]
Here \(\delta\) is from [guarded all-scale paths](radial_uniform_all.md). This counts labels once and does not require bounded multiplicity of their incidences. The same bound with c replaced by the smaller fixed price applies at any earlier mixed stage in §2. These numerical exponents depend on the cited quantitative proofs.

One may instead take *any* activation host in R, meaning a subgraph on which the chosen incidence test is nonzero. If it has w vertices and d sites low in this host, the [one-coordinate support estimate](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) gives
\[
                   M\ll d+w^{1/q}\log^{p/q}(2+w),\qquad
                       p=1/(1-\delta),\quad q=1+p>2.           \tag{3}
\]
Indeed the support proof there for an arbitrary quotient supplies a simple witness, and \(\lambda\ge M/2\). Thus at \(d=o(M)\) this host costs \(\Omega(M^q/\log^p(2M))\). For a host induced on a set W containing C, one may bound d by the original z plus the **number of sites of W** adjacent to the exterior in G. Equivalently, every induced W containing C below a sufficiently small fixed multiple of this order scale has \(\Omega(M)\) such sites if \(z=o(M)\). The original F labels can still supply many of them.

There is a version using exterior **vertices** instead. Add the exterior neighbors to the host, keeping their incidences, and delete those neighbors in the rank test. With \(h=|N_G(W)\setminus W|\), the pre-deletion low count is at most \(z+h\), so
\[
                   M\ll z+h+(|W|+h)^{1-\beta}(1+h)^\beta .     \tag{4}
\]
This works for an activation host on W without requiring C itself, since the same parity test is available on the induced graph on W. Equations (3) and (4) have different hypotheses on losses. Neither equates lost stars with the number of labels.

## 4. Why a whole-receiver test of the same size fails

Use five principal sites \(s,t,u,v,w\). Give \(st,sv,ut,wt\) length one, \(uv,vw\) length k, and \(su,sw\) length \(k+1\), realizing all lengths by internally disjoint subdivisions. Take \(k\ge3\). The actual simple s,t prices are
\[
                          1,\quad k+2,\quad 3k+2.
\]
Indeed after leaving s one can use the direct edge, either of the two outside sites u,w, or the middle v. The only long choice uses both outside sites through v. The graph is 2-connected, as seen by starting with the cycle \(s,u,v,w,t,s\) and adding the remaining ears. Its cycle rank is four. The four cycles
\[
                  stus,\quad stws,\quad stuvs,\quad stwvs
\]
have length \(k+3\) and are independent by their respective private subdivided edges \(su,sw,uv,vw\). Thus \(\Lambda(G)\le k+3\) while \(g=2k\). For dyadic-free instances subdivide every unit edge into three. Every simple cycle then has length divisible by three and the same ratio persists. This defeats a universal bound \(\Lambda(G)\ge g+2\) even with dyadic-freeness. The family has many bivalent sites. It does not defeat such a bound under minimum degree hypotheses.

[Deterministic controls](radial_exchange_check.py) and [receipt](radial_exchange_check.txt) check the physical exchanges and short cycle tests.

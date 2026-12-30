# Linear demand for short disjoint exterior resources on a path with switches

30 December 2026 UTC. Written extension of [Vivian 541 §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b1b33a6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-541.md). It strengthens the exponent on the number of resources when their supports are disjoint. There is **no bound on the degree of a receiving vertex**. It uses vertex expansion as in [the small core test](unit_bin_core.md#choosing-f) and a path with a short return as in [adjustable projection](adjustable_projection.md). No raw price or order comparison is required.

## 1. Actual data and conclusion

Use a finite simple dyadic-free physical graph. Along one path system are positions \(v_0,\ldots,v_s\) in order, with a base passage and another longer by two between successive positions. Let the lower costs be \(d_i\ge1\). The full supports of the steps are disjoint apart from consecutive joins, so choices on disjoint index intervals are simultaneous. Write
\[
           y_j=\sum_{i<j}d_i,\qquad x_j=y_j+j,\qquad L=x_s.
\]
The cost from i to j in order therefore takes **every** value of parity \(y_j-y_i\) within \(j-i\) of \(x_j-x_i\). Use some subset of regular positions, meaning for every retained pair
\[
                      j-i\ge(x_j-x_i)/A
\]
for a fixed \(A\ge1\). The same proof works if just this interval and its simultaneous use on disjoint sections are given. Denote the union of all step supports by Q.

Let t regular positions each be assigned once to one of h pairwise disjoint trees. Each tree meets Q exactly in its assigned positions, as leaves. Distances between any two assigned leaves in the same tree are at most H, with \(H\ge1\). One leaf alone is harmless. In particular this includes actual direct slots to h labels outside Q, with different arms otherwise disjoint and with one chosen price at most \(H/2\) per arm. No uniform bound on the slot maxima is needed. More generally one may specify pairwise paths per resource, of length at most H and with open interior off Q. Paths for the same resource need not be simultaneous, but they must have a common endpoint parity rule \(\chi_i+\chi_j\bmod2\), and different resources must use disjoint supports. Edges of these paths must not be edges of Q.

For a constant \(\beta>0\) depending only on A,
\[
             \boxed{t\ \le\ C_A(1+L)^{1-\beta}
                               \big((h+1)(H+1)\big)^\beta.}       \tag{1}
\]
In particular \(t=\Omega(L)\) requires \(h+1=\Omega_A(L/(H+1))\), with the implicit constant also depending on the specified density. This proves a **linear** label demand at fixed H, in contrast to applying the one-resource estimate h times. The price assumption is on real passages, not the distance of their logical images.

## 2. Thinning at a scale R

Take an integer \(R\ge H+1\) and partition the midpoint axis into half-open intervals of length R, called bins. For one tree inside one bin, [Vivian's short-return argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b1b33a6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-541.md) gives at most
\[
                        C_A R^{1-\alpha}(H+1)^\alpha            \tag{2}
\]
contacts, for \(\alpha=1/\log_2 P\) and P the least power at least \(32A\). To recall the proof, separate the two phases \(y_i+\chi_i\). Two contacts of one phase cannot have midpoint displacement within \(D/(8A)\) of a power \(D\ge16A(H+1)\). The return adds at most H, and the passage interval then contains D with the correct parity. On an enclosing dyadic interval of length at most \(4R\), divide a cell of length \(2D\) into P equal children. At most half are occupied since children paired at displacement D cannot both be occupied. Repeat while the test applies. The last cells still have length at least one and the occupied fraction is \(O_A(((H+1)/R)^\alpha)\) by this geometric subdivision. Integer counting gives (2).

Put
\[
       z=\left\lceil R\left(\frac{H+1}{R}\right)^{\alpha/2}\right\rceil,
                         \qquad B=R/z .
\]
Thus \(z\ge H\) and \(B\asymp_A (R/(H+1))^{\alpha/2}\). In each bin greedily retain contacts, deleting after each choice all remaining contacts of its resource there and all within midpoint distance less than z. Each selection costs at most \(C'_A z\) contacts by (2) and injectivity of the integer coordinates. The simple bipartite graph J of bins and resources therefore has at least \(t/(C'_A z)\) edges. There is one selected contact per edge and the contacts of one bin are spaced at least z.

Choose a parity bit on each bin and each resource, keeping an edge at i when the two bits sum to \(y_i+\chi_i\bmod2\). Some choice retains at least half the edges. Every simple cycle in the kept graph has the following physical realization. At a bin use the available section between the two contacts, with center its midpoint difference in \([z,R]\) and radius at least that difference divided by A. At a resource use its prescribed passage of length at most H. The bin supports are disjoint because their position intervals are disjoint, and each resource is used just once. The result is a simple physical cycle. Its total lower length is even by summing the parity condition, and all even prices within the sum of the bin radii of its total center are available. If w is the sum of the midpoint differences, its available radius is at least \(w/A\), while its center is at most \(2w\).

## 3. Density bound independent of label degrees

We claim that the kept graph has \(O_A(|V(J)| B^{.9})\) edges. The trivial bound \(O(|V(J)|(1+B))\) follows on the bin side by spacing. Suppose B tends to infinity and the claim fails, and use \(d=B^{.9}\). There is an induced subgraph F of least order \(n\ge2\) with
\[
                 e(F)\ge d(2n-f(n)),\qquad
                 f(n)=n/\log_2(2n).
\]
Use \(K=\log_2(2n)\). The usual deletion test gives minimum degree greater than d. Indeed n is large by simplicity and \(f(n)-f(n-1)<1\). Every nonempty set of x sites with \(x\le n/2\) has at least \(\nu x\) outside neighbors, \(\nu=c/K^2\) for an absolute c. If their count y is below \(x/2\), apply minimality to the set with its neighbors and to its complement. They cover the edges. This gives \(2y> f(x+y)+f(n-x)-f(n)\ge x/K^2\), as in the cited core test. No bound on any resource degree enters.

### Small K

Suppose \(K\le B^{.05}\). Delete any at most \(u+2\) vertices for \(u=\lfloor\sqrt d\rfloor\). The remaining graph has diameter \(O(K^3)\). At sizes above \(2(u+2)/\nu\) through half the remaining order the expansion is at least \(\nu/2\). At smaller sizes the minimum degree still gives more than this threshold in outside neighbors, since \(u K^2=o(d)\). Grow balls to over half the order.

In F grow a simple path of u edges. At every internal bin require its outgoing contact to be at distance at least \(dz/8\) from the arrival contact. Fewer than \(d/4+2\) choices can be too near by spacing, and simplicity costs at most u previously used neighbors. At each internal resource use any fresh neighbor. Sum centers of all internal turns, using the fixed lengths at resources. The total U satisfies
\[
                         U\ge c_1 u d z.
\]
Every increment is at most R. Take a power D in \((U/4,U/2]\) and stop a prefix when its internal turn sum first reaches D. The overshoot is at most R. Close the prefix by a shortest path after deleting its internal vertices. This is a simple logical cycle for large B because the prefix has more than two edges. Its center differs from D by at most \(O(RK^3)=o(U)\), including the two new end turns. Here \(ud\) has order \(B^{1.35}\), whereas \(BK^3\le B^{1.15}\). Its available radius is at least \(D/(2A)\), which forces a dyadic.

### Large K

Suppose \(K>B^{.05}\). Then \(B<K^{20}\). A depth-first search gives a simple logical path Q' of \(q=\lfloor\sqrt n\rfloor\) edges. Indeed when \(\lfloor n/3\rfloor\) sites have finished, all outside neighbors of the finished set lie on the active stack, which has at least \(\nu\lfloor n/3\rfloor\) sites. Take the required subpath.

After deleting Q' prune further sets with fewer than \(\nu/2\) times their size in outside neighbors in the remaining graph, always of size at most half the current order. The final deleted set W has \(O(q/\nu)\) sites and the remainder Y has diameter \(O(K^3)\). To check the count, if the union of pruned sites has size p at most \(n/2\), its external neighborhood is at most \(q+1+\nu p/2\), so \(p\le2(q+1)/\nu\). One next set could cost at most \(2(q+1+p)/\nu=o(n)\) by its original expansion, so the union cannot first cross half. The remaining diameter follows by growing balls.

There are \(\Omega(\nu q)\) internal sites on Q' able to reach Y in \(O(K^3)\) steps with no further Q' site. Otherwise delete both ends and all such accessible sites, fewer than \(\nu q/8\) altogether for large n. Starting a ball from all remaining Q' sites, the initial size is at least \(q/2\), so at most half the original expansion is lost. Within \(O(K^3)\) steps the ball must reach Y since its complement W has size \(o(n)\). Trim the path at its last Q' visit. This contradicts inaccessibility, taking the implicit length threshold large enough. Any two accessible sites admit a simple return of length \(O(K^3)\) with no internal Q' site by going through Y and simplifying.

Index Q' in order from 0 to q. At internal sites i denote the positive turns by \(c_i\), the bin midpoint differences or the fixed resource lengths. Put \(X_j=\sum_{1\le i\le j} c_i\) for internal j. These points lie on an axis of length at most \(qR\), and any two successive increments have sum at least z.

For two accessible positions \(i<j\), their X displacement cannot be within \(D/(16A)\) of a power
\[
                                D\ge C_A R K^3.
\]
Indeed such a pair is separated by more than two logical edges, and closing the Q' segment by the short return changes the center from the displacement by at most \(O(RK^3)\). The dropped end turn and the two new ones are charged here. For sufficiently large \(C_A\) the center is within \(D/(8A)\) of D. The radius and parity of Section 2 give an actual dyadic.

Apply the dyadic subdivision from Section 2 to an enclosing interval of length between \(2qR\) and \(4qR\), taking a power-of-two subdivision factor at least \(32A\). The surviving fraction is \(O_A((K^3/q)^\alpha)\) with the same \(\alpha>0\). Each final cell has length at least z for large n and contains at most four times its length divided by z in X positions by the two-increment spacing. The number of accessible points is therefore
\[
                       O_A\big(q B(K^3/q)^\alpha\big)
                                      =o(\nu q),
\]
since \(B<K^{20}\) and \(q\) grows exponentially in K. This contradiction proves the density claim.

## 4. The combined count

There are at most \(1+L/R\) bins and h resource vertices. The density claim and thinning give
\[
            t\le C_A(1+h+L/R)\,R\,B^{-1/10}.
\]
Use \(R=\lfloor(1+L)/(h+1)\rfloor\) when the ratio is at least \(2(H+1)\). It gives (1) with \(\beta=\alpha/20\). At lower ratios the trivial \(t\le1+L\) suffices. The same proof works on disjoint path systems with disjoint supports, summing L and using the number of paths in place of the additive one in the bin count.

The large-resource case \(H\gtrsim L/(1+h)\) requires a further argument. No conclusion about a return that can hit the unchosen alternatives in Q has been used. The proof is written and has no formal certification.

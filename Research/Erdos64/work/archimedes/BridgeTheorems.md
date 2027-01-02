# Ball growth, private chains and a test on one induced region

Use the [dependency labels](DependencyMap.md). Write \(B_R(v)=\{x:d_H(v,x)\le R\}\), \(S_R=B_R-B_{R-1}\). A completed integer radius has \(0\le R\le\operatorname{ecc}_H(v)\), including equality. Outside expansion is the minimum of \(|N_X(A)-A|/|A|\) over \(1\le |A|\le |X|/2\). Write \(d(X)=|\{x:\deg_X x<3\}|\).

## 1. What follows at every root

**Proposition 1 (R).** BC-STRONG implies BC-WEAK, which implies BC-RADIAL.

Fix \(A\ge1\). If \(|B_R(v)|\le A(R+1)\), average separately at depths between one quarter and one half of R and between three quarters and R, excluding R. For large R both choices can be made with last spheres of order at most \(32A\). The balls are proper, so their orders are strictly below N. Mark their last spheres and the possible original defect. No loss of degree occurs off the marks. In the first ball a geodesic of length at least \(R/4-O(1)\), split at its block transitions, forces \(\Omega_A(R)\) actual blocks by W with tolerance sufficiently small in terms of A. The block incidence tree has only \(O_A(1)\) branching sites, marked sites and incident special blocks. An omitted unmarked branch beyond one joint would contradict 2-connectivity of H. The remaining chains are private and have actual exterior bypasses. Those with a bypass inside the second ball contribute \(o_A(R)\) blocks in total by W there, using one end-trimmed traversal per chain. Thus one delayed chain of order \(O_A(R)\) contains \(\Omega_A(R)\) blocks. This is the particular V808 extraction.

No two consecutive bridges occur within this chain since an unmarked joint has full degree. In each nonbridge block both ports are bivalent by the strict comparison. After trimming at most two end bridges we have \(g\ge c_A R\) such blocks. The reallocation argument below shows that the number f of identified joins is bounded by the smallest port distance, hence \(f\le 2A(R+1)/g=O_A(1)\). Therefore \(j=g-1-f\ge c'_A R\) for large R. Every one of these actual edges must occur on every cycle using any of them because the open stars are private. H is bridgeless, so any pair forms a genuine two-edge cut. They are all in a single maximal ambient series class. This recovers the needed V815 conclusion without the three-coordinate rounding. If BC-WEAK is phrased only for the precise V815–819 extraction, retain those passes with their hypotheses.

A bound \(K_A\) on these classes suffices at \(R>\max(R_0(A), K_A/c'_A)\). It has no required relation to \(K_{A+1}\). Choose increasing integer thresholds \(T_m\ge m\) above the bounds at the positive integers m. Use
\[
              F(R)=\max(\{1\}\cup\{m:T_m\le R\}).
\]
The baseline follows from a geodesic. This gives \(|B_R|\ge (R+1)F(R)\), and conversely \(F(R)\to\infty\) gives the strict inequality at every fixed A. In this proof no rate of escape, sphere monotonicity or doubling property is needed.

## 2. The additional force of BC-STRONG off balls

**Proposition 2 (G).** Let W be a proper connected induced region in the true minimum, of order w with z marked vertices covering all omitted incidences and any original low site. Let \(b(W)\) count all blocks, including bridges. Under BC-STRONG with \(K\ge1\),
\[
                         b(W)\le 40(K+1)z+8\sqrt{wz}.
\]
More precisely, except for \(O(z)\) special blocks, for every \(L\ge1\) the number of blocks in strings containing a pole of port distance at most L is \(O((1+K+L)z)\). The bounds add over regions with the **sum of their orders and mark occurrences**, by Cauchy. They need no bounded degree, detour divergence, or power estimate.

Use the bipartite incidence tree with all block centers and all sites, retaining the hull of the marked sites. Every block center and articulation survives when \(w>1\), since a leaf block without a mark off its joint is impossible by 2-connectivity. In the single-block case two different marks are necessary, since otherwise H has a cutvertex. Every center has degree at least two. Split at all marked and branching site nodes and all branching centers. There are at most \(z\) branching nodes and the sum of their degrees is at most \(3z\). The remaining degree-two block centers lie on at most \(4z\) strings (suppress the degree-two nonsplit nodes and count edges). The sites at either end of a string are the true adjacent sites, even if the neighboring split node is a center. Each string is full off its ends. Isolated bridges and single blocks are allowed. Use \(w=1\) separately.

In a string with g nonbridge blocks, discard any leading and trailing bridge for the reassembly. For \(g\ge1\), write f for identified internal joins and j for unit joins. Then \(g=1+f+j\) and \(j\le K\). If \(f>d_i\), where \(d_i\) is the shortest port distance of one term of order \(w_i\), remove that term and remake the string with \(j+d_i\) unit joins and \(f-1-d_i\) identifications. This is S/reallocated_joins.md in the internal convention. At least two terms remain. Their end ports retain the same two incidences, the internal sites are full and the graph is simple. Crossing cycles lift by fixing the removed term at its shortest traversal. The order decreases by \(w_i-1-d_i>0\), since the shortest path in a nonbridge block cannot span it. This contradicts minimality. Thus
\[
                 f\le\min_i d_i,\qquad f^2\le fg\le\sum_i d_i.
\]
Across strings the last sums are at most \(2w\) by the block-order identity. There are at most \(g+j+2\le f+2K+3\) blocks per string including end leads (an all-bridge string is a single edge). Summing proves the claims. Only the internal **real joins** are priced by K. An identified port is a vertex, not a member of a series class.

**Local weak paths (G + W).** For every fixed \(\epsilon>0\), every family of m vertex-disjoint paths in W has total vertex count
\[
                   S\le\epsilon w+C_{\epsilon,K}(z+m).
\]
Split at the traversed block changes, of which there are at most \(b(W)\) by disjointness at articulations. Discard bridges and singleton fragments at cost \(O(b(W)+m)\). One may assign an articulation to just one of its two consecutive pieces. Apply W locally, paying \(O_\epsilon(z+b(W)+m+1)\), then absorb \(O_\epsilon(\sqrt{wz})\) by Young's inequality. Here \(z\ge1\) and \(w/N\le1\). For H itself W already applies. This removes the ambient-order error for a tiny region. It gives intrinsic diameter \(o(w)\) when \(z=o(w)\), without identifying ambient distances with intrinsic ones.

Under the separate P inputs, M/radial_uniform_bridges.md and radial_uniform_annuli.md give the sharper local price estimates. With \(p=1/(1-\delta)\) from P, BC-STRONG gives \(|B_L|\gtrsim_K L^{(1+p)/2}\) for every completed radius, and \(\gtrsim_K L^p\) with the additional serial detour and donor hypotheses. These exponents are warranted only under those inputs. They do not follow here from BC-WEAK.

## 3. A direct lower certificate with no structural transfer

**Proposition 3 (G).** Let X be induced, \(u=|X|\ge2\). Assign to each ordered pair of distinct sites a distribution on paths in X, or use a fractional subtransport. For a nonempty set A through half the order let \(D(A)\) be the total transported mass from A to its complement. Let L be the maximum over vertices of the total mass of paths visiting that vertex, with endpoints included. Then
\[
                         \alpha(X)\ge
             \frac1L\min_{0<|A|\le u/2}\frac{D(A)}{|A|}.
\]
Charge each departing path at its first vertex outside A. This pays at most L per actual vertex, even at a hub. No disjoint linkage, cycle substitution or ambient path shortcut is inferred. For one unit per ordered pair this gives \(\alpha\ge u/(2L)\). With at most \(D_0\) marked stars covering all losses,
\[
    L=O(u^{1+a}),\quad D_0=o(u^{1-a}),\quad 0\le a<1/2
\]
suffice for E using any \(a<b<1/2\). Alternatively \(L=o(u^{1+b})\) and \(LD_0=o(u^2)\) suffice at that b. More generally \(d\le D_0\) alone is enough if counted from actual internal degrees. At integer \(t\ge 2L/u\), the conditions \(u\ge 2^{50000} t^3\lceil\log_2(2u)\rceil^3\) and \(D_0<u/(128t)\) give the separate F test. All parameters refer to X. Paths in H with endpoints in X but otherwise leaving X are ineligible.

With E, a qualifying sequence would satisfy
\[
            1\le C_b\left(\frac{d}{\alpha u}+\frac1{\alpha u^b}\right)=o(1).
\]
For the first test divide instead by \(u^{-a}\). These contradictions are uniform when the lower witness is uniform. Without transport or other regularity, 2-connectivity alone gives \(\alpha(H)\ge 2/\lfloor N/2\rfloor\) at \(N\ge4\), because the outside has at least two sites and a unique neighbor would disconnect H. This falls short by a power.

## 4. When the volume dimension really is critical

Suppose one has a growing region X with intrinsic mean distance \(\bar r=O(u^{1/D})\) and a choice of unit pair routes with maximum vertex load at most C times the average load of shortest paths. Then \(L\le C(u-1)(1+\bar r)\), so one obtains \(\alpha(X)\gtrsim u^{-1/D}\). Thus \(D>2\) suffices with \(d=o(u^{1-1/D})\). At \(D=2\) this yields only the endpoint. B with an exponent strictly below half does not remove this obstruction. T can do so with its large-block and damage conditions. Even F suffices for \(D>3\) at large order. A uniform intrinsic lower volume bound \(cR^D\) at every completed radius in X gives the stated mean-distance bound by applying it at a diameter endpoint. It does not give the maximum-load hypothesis.

One sufficient regularity condition is vertex transitivity **of X**. Average arbitrary all-pairs geodesics over the automorphism group. Every vertex then has exactly the mean load. This proof is for comparison only. It does not impose transitivity on H. More generally a load ratio \(O(u^\tau)\) incurs the exponent \(1/D+\tau\). The sharp examples and a failure even at exponential ball growth are in [Obstructions](Obstructions.md).

## 5. A single balanced cut price is equivalent to the primary target

This transfer is elementary and uses **neither** the large-block exclusion B **nor** any path power. It can stop before testing all the small sets in the initial region. It controls the ratio of actual losses to expansion times order even when that ratio must tend to zero.

For a graph G of order m let \(\sigma(G)\) be the least number of vertices whose deletion leaves every component of order at most \(m/2\). Let \(\nu_G(U)\) be the maximum matching size across \(U,V(G)-U\), and put
\[
      \mu(G)=\min_{m/4\le |U|\le 3m/4}\nu_G(U).
\]
Both prices are paid with actual vertices. In particular \(\mu\le\sigma\). Regard each deleted site as an extra singleton, take one item in the range or accumulate items of size below \(m/4\). Every crossing touches the deletion. This direct proof works at any cost.

**Theorem 4 (one descent).** Let \(m\ge4,\ \lambda\ge4,\ D\ge d(G)\) with \(D>0\). If
\[
                    \sigma(G) > D(\exp(\lambda)-1),             \tag{4}
\]
there is an induced X of order \(m/2<u\le m\) satisfying
\[
            \boxed{\alpha(X)u\ \ge\ \lambda(D+J),\qquad
                 d(X)\le d(G)+J,\qquad
                  0\le J\le D(\exp(\lambda)-1).}               \tag{5}
\]
In (4) one can replace \(\sigma\) by \(\mu\), or even use the lower matching bound only for a nested sequence of peeled sets as described below.

Start at G, maintaining a current induced graph X of order u and an initially zero sum J. While \(u>m/2\), either (5) holds, or choose a nonempty A of size \(x\le u/2\) with exterior Y of size \(y<\lambda x(D+J)/u\). Remove **only A**, keeping Y. Count \(J\gets J+y\). Off Y no retained vertex lost a current incidence, so the damage claim follows by induction. Regardless of repeated boundary names, the potential satisfies
\[
 D+J_{\rm next}\le(D+J)(1+\lambda x/u).
\]
For any prefix, let its last step start at size \(u_*>m/2\). The earlier factors have \(\sum x/u\le\ln(m/u_*)\) by integration. Use \(1+y\le e^y\) there and keep the last factor, bounded by \(1+\lambda/2\). This gives
\[
             D+J_{\rm last}\le D 2^\lambda(1+\lambda/2).
\]
For \(\lambda\ge4\), \(2^\lambda(1+\lambda/2)\le e^\lambda\) by evaluation at four and the logarithmic derivative. For \(0<\lambda<4\) use \(2^\lambda(1+\lambda/2)\) in place of \(e^\lambda\) throughout. Only \(\lambda\ge4\) is needed below.

If there is no success, delete in G the union of all recorded Y. Every surviving component lies in one removed A or in the final remainder, each of size at most \(m/2\). Indeed an edge from an earlier A to a later part had its later endpoint in the earlier Y. This gives \(\sigma(G)\le J\), contradicting (4). The process terminates because every A is nonempty. For the matching formulation stop already when the removed union has size at least \(m/4\). It then has size at most \(5m/8\), the retained side at least \(3m/8\). All its crossing edges are covered by the recorded Y. At this stop even \(\sum x/u\le\ln(8/3)<1\) follows directly by integration. Therefore the \(\mu\) test with \(e^\lambda\) works for **every** \(\lambda>0\). It suffices to demand the cut lower bound just on unions first crossing the quarter mark in this procedure. Earlier low vertices can disappear. J overpays them safely.

**Corollary 5 (exact equivalence).** Fix \(0<b<1\). Along any family, existence of growing induced X with
\[
               \alpha(X)u^b\longrightarrow\infty,\qquad
                         d(X)=o(\alpha(X)u)                    \tag{6}
\]
is equivalent to existence of growing induced G with
\[
           \frac{\mu(G)}{d(G)+m^{1-b}}\longrightarrow\infty,    \tag{7}
\]
and equally to the version with \(\sigma\). To get (6) use \(D=d(G)+m^{1-b}\) and \(\lambda=\tfrac12\ln(1+\mu/D)\), or use \(\sigma\) instead. The same X satisfies both tests in (6). In the converse take \(G=X\). Choose any crossing and a minimum vertex cover Z of that bipartite cut, of size \(\nu\) by the bipartite matching theorem. In the smaller side, at least \(m/4-\nu\) sites remain after removing Z. Their exterior **in G** lies in Z. Thus \(\nu\ge \alpha m/(4(1+\alpha))\), using also the trivial case \(\nu\ge m/4\). Since \(\alpha\le2\), (7) follows. This direction also shows that \(\sigma\) is large. All thresholds and constants are uniform.

For the fixed-exponent formulation, suppose a balanced crossing costs at least \(c m^{1-a}\) at every split in the definition of \(\mu\), with \(a<1/2\) and \(d=o(m^{1-a})\). The same holds with \(\sigma\) as hypothesis. Take \(a<b<1/2\) to obtain (7). One can even retain the original exponent a in (5) **if there is divergent slack over** \(m^{1-a}+d\), by using b equal to a there. Without slack, (6) suffices. No assertion that the induced witness contains one large block is required.

**Necessary cheap cut under E.** At every such induced G of order \(m\le2N\) and fixed \(0<b<1/2\),
\[
                  \sigma(G)\le (e^\lambda-1)(d(G)+m^{1-b})
             \quad\text{with}\quad\lambda=\max(4,2C_b).
\]
Indeed (5) contradicts E directly with this D, since \(m^{1-b}\ge u^{1-b}\). Only the upper expansion inequality is used. No marked partition is needed for this deduction.

## 6. A finite check using only balanced cuts

Fix \(m\le2N\), \(L_m=\lceil\log_2(2m)\rceil\), and an integer T with
\[
               1\le T,\qquad m\ge2^{50001}T^3L_m^3 .
\]
Set \(\lambda=512,\ D=d(G)+m/(512T)\). If \(\mu(G)> 2^{768} D\), or even if \(\sigma(G)>2^{768}D\), then (5) yields \(\alpha(X)\ge1/T\) and \(\alpha(X)u\ge512d(X)\). Here \(e^{512}<2^{768}\) by \(e<\sqrt8\). Put \(t=\lceil1/\alpha(X)\rceil\). Then \(1\le t\le T\), \(t\alpha(X)<1+\alpha(X)\le3\), and
\[
       d(X)\le\alpha(X)u/512 < u/(128t),\qquad
       u\ge 2^{50000} t^3\lceil\log_2(2u)\rceil^3.
\]
This is exactly the F contradiction. One chooses the **largest feasible** T at the observed order to minimize the right side. No numerical bound on \(C_b\) occurs. A ceiling for N would follow if this condition were proved somewhere whenever N exceeds a fixed threshold. Its failure only limits the balanced price, not N.

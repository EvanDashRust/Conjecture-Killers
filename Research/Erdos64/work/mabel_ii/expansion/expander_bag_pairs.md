# Every polynomial physical width has a short fan or a split of one small-diameter bag

2 January 2027 UTC. This removes all cell, covering, label count and outside-neighbor hypotheses from the first dichotomy of [port pressure](expander_port_pressure.md). In the new second branch the long paths can share the same shortcut obstruction. We do not assert that they give disjoint long punctured geodesics.

## 1. Robust terminals in one metric bag

Suppose X is a finite simple connected graph with bisection parameter T. In any subgraph H of X with \(w(H)=1+\operatorname{tw}(H)\) sufficiently large there is a set A of \(h\gtrsim w(H)\) sites with
\[
         \operatorname{diam}_X(A)\le 12(T+1)
\]
such that for any \(j<h\) sites removed from H, one remaining component retains at least \(h-j\) of A. Distances are ambient, retention is in H.

First let \(a=\lfloor(w(H)-1)/2\rfloor\) and take a set Y of a robust terminals in H by [the elementary width argument](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). After at most \(a/10\) deletions E, call the component containing at least \(a-|E|\) of Y the giant \(G_E\). All these giants intersect pairwise in Y.

Use [the ambient level tree](port_induced_width.md#4-an-induced-path-back-to-a-short-metric-bag). To check the diameter constant, in one level i identify sites connected above or at that level. A geodesic in X between two sites in this part stays at levels at least \(i-T\) by bisection. Its middle vertex is also within T of the walk following two shortest root paths through the root, by erasing loops before comparison. The nearby vertex of the walk is at level at least \(i-2T\), hence the middle is within \(3T\) of some end. Thus the part has diameter at most \(6T+1\). Every part has a unique parent in the preceding level and edges occur within parts or between adjacent parts. Take as bags each part and its parent, restricted to H. The ambient diameter of each bag is at most \(12T+3\) since there is a true edge to the parent.

The subtrees of bags meeting the giants have a common node by pairwise intersection. Indeed a deepest of their highest nodes belongs to every one of them. Let B be that bag and put \(h=\lfloor a/10\rfloor\). For any set U of H sites put
\[
                r(U)=\min\big(\{h\}\cup
                        \{|E|: |E|<h,\ G_E\cap U=\varnothing\}\big),
\]
where the second set contains the **sizes** of eligible deletions. This rank is monotone, is zero at the empty set, and is h on B.

Here is a direct proof of submodularity. For two ranks below h take minimizing deletions \(E_i\) and separations
\[
             (L_i,R_i)=(V(H)-G_{E_i},\,G_{E_i}\cup E_i).
\]
The sets whose ranks are measured are contained in the respective \(L_i\). Use
\[
         (L_1\cup L_2,R_1\cap R_2),\qquad
         (L_1\cap L_2,R_1\cup R_2).
\]
These remain separations and their orders sum to \(|E_1|+|E_2|\) by inclusion-exclusion. In either one of order below h its left side contains at most \(2h\) sites of Y, so after deleting the overlap the corresponding giant must miss the entire left side. At order at least h the rank cap suffices. This bounds the sum of the ranks of the union and intersection, and if an original rank is already h use monotonicity.

Every singleton has rank at most one. Starting from the empty set add sites of B increasing rank until none remains. The resulting A has size h and rank h, since all increments were one and submodularity would otherwise force \(r(B)<h\). Every subset likewise has rank equal to its size by the one-step bound. The part of A missed by \(G_E\) has rank at most \(|E|\). This proves §1.
## 2. The dichotomy

Let X be simple, dyadic-free and 2-connected of order \(n\le2N\), with at most one low site, strict numerical comparison, bisection at \(T=n^{o(1)}\), and the inputs of [the compact support test](expander_port_pressure.md#3-a-compact-support-or-a-fan-at-one-site), including the [activated fan](radial_terminal_fan.md#1-result-and-scales) and [long disjoint paths](radial_terminal_paths.md#1-result). Suppose \(w(H)\ge n^\beta\) in a physical subgraph H for some fixed \(\beta>0\), allowing H equal to X. Use the A of §1. Fix
\[
          0<\xi<1/4,\qquad a=1+\xi/100,\qquad
          0<\lambda<\chi,\qquad 1+\lambda<a(1-\chi).
\]
For example take \(\lambda=\xi/500,\ \chi=\xi/250\). Put
\(k=\lceil h^{1-\chi}\rceil,\ D=\lfloor h^\lambda\rfloor\).
Then one of the following holds at sufficiently large n.

* There is a subgraph P of X with
\[
              |P|\ll hD\ln^2(2h),\qquad
                       w(P)\gtrsim k/\ln^2(2h).
\]
It lies in the D-neighborhood of A in X. In particular a **single real y** receives \(\gtrsim k/\ln^6(2h)\) paths from distinct sites there, disjoint except at y, of length \(n^{o(1)}\). For each fixed number of unit changes these can be required in each path, retaining disjointness even with the alternatives. Also X contains \(\gtrsim k/\ln^5(2h)\) disjoint paths of length \(\gtrsim(k/\ln^2(2h))^{1-\xi}\) beginning in P. These two tests do not have to use the same paths.
* There are disjoint \(A_1,A_2\subseteq A\), each of size at least \(c_0 h\) with \(c_0=10^{-6}\), and an actual set Z of fewer than \(k(D+1)=o(h)\) sites such that
\[
          d_{X-Z}(A_1-Z,A_2-Z)>D .                               \tag{1}
\]
In fact \(H-Z\) still contains \(\Omega(h)\) disjoint paths between the two surviving sets. Before deletion each such path has its ends at X-distance at most \(12(T+1)\). Z can be chosen inside the D-neighborhood of A. Every X path of length through D between the two original sets meets Z, even if it leaves H.

Apply [the partial matching proof](expander_balanced_paths.md#1-statement) in X. Ask at each step for k vertex-disjoint paths **each** of length at most D. If the proof finishes, it gives the first support P as stated, with all paths inside the D-neighborhood. For \(h'=\lfloor w(P)/3\rfloor\), the strict exponent inequality gives
\[
                    |P|\le (h')^a,\qquad h'\ge n^{c}
\]
at some fixed \(c>0\). Apply [the compact support test](expander_port_pressure.md#3-a-compact-support-or-a-fan-at-one-site). Here and below the physical low count used in that test is in X, not in H or P.

If some step is impossible, take a maximal disjoint family of paths through D at that step. Z is the union of their vertex sets. It meets all proposed paths, proving (1). Neither set of terminals can be separated from the other even by \(c_0h/2\) further deletions at large h, since the combined cost would still be less than \(c_0h\) and the giant of §1 must meet both. Use Menger's theorem in \(H-Z\).

Moreover in this failure every \(2k\) disjoint X paths joining \(A_1\) and \(A_2\) have total length **larger than \(kD\)**. Otherwise at least k of them have length at most D, a contradiction. Existence of such a family without a cost restriction follows from retention. This extra statement is on the original unpunctured X.

## 3. Scope

No partition of H into good regions or marked covers is required. This result also applies to any polynomial physical width achieved well below the limiting upper exponent. At maximum degree \(o(k/\ln^6(2h))\) only the second alternative remains. There is no deduction here that the obstruction at Z itself costs linear size or that the disjoint paths of (1) must be individually geodesic.
[Finite controls](expander_bag_checks.py) and [receipt](expander_bag_checks.txt) test the escape ranks, trace step and balanced cut calculation. The small floating-point matrix optimizations are separate from the exact proof.

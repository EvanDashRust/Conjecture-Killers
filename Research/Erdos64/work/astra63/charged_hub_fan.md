# A price exponent above one at repeated charged arms

29 December 2026 UTC. Written argument using [the cone capacity bound](cone_capacity.md) with its exact arithmetic certificate, [optimal donors](optimal_raw_trim.md) and [actual series slots](general_pole_geometry.md). This concerns an activated horizontal chain. A bare horizontal path alone does not satisfy the hypotheses.

## 1. An interval and arm criterion

Use a finite logical path with actual independent slots and stations in its order at coordinates
\[
                         0=x_1<\cdots<x_m=H.
\]
Write \(G\ge1\) for an upper bound on successive coordinate gaps. Here G is a number. At each station i there is a genuine arm with menu \(A_i\) of positive integer prices, from the station to one of h actual labels off the path. Every arm misses the path except at its own station and misses all labels except its terminal one. The arms have private supports off these contacts. Use \(P=\max_i\max A_i\), and put \(n=H/(hG)\).

Suppose \(n\to\infty\) and the following hold for fixed constants \(\rho>2,C\).

* For each station i and every real \(r\ge G\), there is a power of two D and \(p\in A_i\) with
\[
                            r\le D-p\le \rho r+CG.              \tag{1}
\]
* Call stations good except for a set whose closed G-neighborhood on the coordinate line has length \(o(H)\). For good \(i<j\) with \(d=x_j-x_i\ge G\), between i and j on the horizontal path we can take **every** integer price in
\[
                         [(1+\zeta)d+CG,\ (\rho-\zeta)d-CG],  \tag{2}
\]
where \(\zeta\to0\) is nonnegative. These passages stay on their own closed horizontal segments and all slot and arm options in a test are independent.
* At equal arm labels the two arms and horizontal passage make a simple cycle avoiding all dyadics. At distinct labels they make a genuine path with those ends. For any one power of two above two, paths of that length on pairwise disjoint closed station intervals number \(O(h)\).

Then, using natural logarithms,
\[
          \boxed{\displaystyle
            \ln(1+Ph/H)\ \ge\
               \left(\frac{\ln 2}{.684}-o(1)\right)\ln n.}       \tag{3}
\]
The coefficient is above 1.013. This gain uses the full scale of the intervening prices, not merely an option at one large power. Neither the price at an arm nor the choice of donor in a test is required to be the same at different scales.

## 2. A lower cutoff on powers

Put \(L=\ln n\) and \(T=H/(hL)\), so \(T/G\to\infty\). Among good stations with a common label those with \(\min A_i<T\) have coordinate diameter \(O_\rho(T)\), with a constant also allowed to depend on C. Indeed if their separation d is a sufficiently large multiple of T, use those two minima with (2). Accounting for integer rounding, the resulting interval has upper minus twice lower at least
\[
                    (\rho-2-3\zeta)d-3CG-3-2T>0,
\]
so it contains a dyadic, impossible. Discard those stations, losing \(O(hT)=o(H)\) even including the G-neighborhoods separately for the h groups.

Test (1) at radii
\[
                        GL^2\le r\le T .
\]
Only powers D between T and \(P+\rho T+CG\) need now be considered. Their number k satisfies
\[
                k\le\frac{\ln(1+Ph/H)+O(\ln L)}{\ln 2}.        \tag{4}
\]
We may assume \(k=O(L)\), since otherwise a subsequence with \(k>2L\) already satisfies (3).

## 3. Reflected intervals and the label cuts

Set \(\lambda=10(1+C)(\zeta+1/L)\), which tends to zero. At each retained i use all witnesses \(z=D-p\) occurring in (1) over the tested radii. Thus
\[
                        GL^2\le z\le \rho T+CG .
\]
For each such witness let
\[
                 I_z=[z/\rho+\lambda z,\ z-\lambda z]
\]
and color the intervals \(x_i-I_z\) blue and \(x_i+I_z\) red in the layer of its power D. An overlap of two opposite colors at this layer requires, for some \(i<j\) and their corresponding \(z_i,z_j\),
\[
              (1/\rho+\lambda)(z_i+z_j)
                   \le x_j-x_i\le(1-\lambda)(z_i+z_j).
\]
In particular \(x_j-x_i\ge G\) and \(z_i+z_j\) is available by (2). Indeed both endpoint margins dominate CG as \(\lambda(z_i+z_j)\ge 20(1+C)GL\). The two arm prices and the connecting path then total \(2D\). Thus equal labels are impossible. For different labels this is a path of the one power \(2D\).

At this layer a disjoint family of closed station intervals \([x_i,x_j]\) from such overlaps has size \(O(h)\) by hypothesis. Hit every overlap span with \(O(h)\) points by the first-right-endpoint algorithm and split the coordinate interval at these points. Discard stations at the cut points in **all** layers, at most \(O(hk)\) stations, with total neighborhood length \(O(hkG)=o(H)\). Within each open piece of the D partition the two unions of intervals there from all remaining stations are disjoint. They may extend beyond the piece by \(O_\rho(T)\) on either side. Counting each piece separately the total length of containing intervals in this layer is therefore at most \(H+O(hT)=H+o(H)\).

## 4. Counting covered centers

For all x in \([0,H]\) outside a set of length \(o(H)\), fix a remaining station i within G. This follows by the original mesh and the discarded-neighborhood bounds. By (1) the witness intervals
\[
                             [(z-CG)/\rho,z]
\]
cover \([GL^2,T]\). One may use just \(O_\rho(L)\) of them. In logarithmic coordinates they have lengths bounded above and below by positive constants for large L. In an irredundant subcover no interior point is covered more than twice, since among three containing it the two extreme ones cover the third.

Shrink these chosen radius intervals to
\[
                       [z/\rho+2\lambda z,\ z-2\lambda z].
\]
Each loses \(O_\rho(\lambda+C/L^2)\) in log measure and its endpoint ratio still exceeds two eventually. Each shrunken interval J gives
\[
                         x-J\subseteq x_i-I_z,\qquad
                         x+J\subseteq x_i+I_z
\]
because \(\lambda z>G\). Thus every radius in J is covered in the sense of the [capacity lemma](cone_capacity.md#the-estimate), using the layer and piece of this witness. Across all layers the log measure of covered radii at x is at least
\[
                         L-3\ln L-o(L)=(1-o(1))L .
\]
Apply the capacity lemma separately to each piece in each layer and sum. The covered area in \(dx\,dr/r\) obeys
\[
                        (1-o(1))HL\le .684\, k (H+o(H)).
\]
Together with (4) this proves (3).

## 5. Supplying the hypotheses in a genuine derivation

Consider a growing sequence of actual ordinary derivations of order below the [one-defect minimum N](terminal_comparison.md). All fixed-order tests are then licensed and \(N=\infty\), since arbitrarily large finite orders below N are in use. This is important for the comparisons with arbitrarily many fresh donor copies. Assume the stations lie on a simple logical subpath with true slot minima as coordinate lengths. A station arm consists of any simple logical path of length at most G, including a single chord, with the disjointness stated at the start relative to the horizontal subpath. In particular a common target elsewhere on a larger circuit is allowed.

Use the [attained charged ratio](optimal_raw_trim.md#optimal-raw-charges)
\[
           \rho=\min_Y\frac{1+\max L(Y)}{1+\min L(Y)}>2
\]
over actual ordinary bodies. Choose an attaining donor with charged extremes a,b. Its order and prices are fixed. To test one arm, let k be its number of raw terms after expanding just the serial slots on that path and u its unit cost outside these raw bodies. We have \(u\le k+G\). Retain all k bodies and put \(\ell=\min(k,u)\). Join them with m fresh donor copies cyclically, using exactly \(\ell+m\) unit interfaces and identifications at the other interfaces. Take
\[
                  m=\max\{3,\lceil(r+u-\ell)/a\rceil\}.
\]
The result is simple with all degrees full. A forced dyadic must traverse every body as in [the donor comparison](donor_trim.md#a-bound-for-every-subfamily). Writing p for the resulting actual arm cost, it gives
\[
              D-p\in[ma-(u-\ell),mb-(u-\ell)]
                                    \subseteq[r,\rho r+CG]
\]
with C depending only on the donor. This includes \(k=0\). This comparison is made separately per arm at the given radius. No physical realization of the donor wiring is asserted.

For disjoint spans connecting different labels the physical paths go between the h labels with open interiors disjoint and free of labels. At one power the projection is simple by the doubled-power cycle and has no dyadic cycle, by actual equal-cost lifting. Thus it has at most \(2h\) edges by N, since a nonempty subgraph of minimum degree three would be a counterexample. The equal-label case closes on the path itself.

### An adequate horizontal bill

Fix a constant \(B_0\) at least the largest raw maximum of the optimal types, finite by the cited ratio result. Suppose the horizontal logical length plus the **sum of raw minima** for terms of raw maximum above \(B_0\) on the horizontal path is \(o(H)\). This supplies (2). Indeed on a station interval of length d let v be its logical length, k its number of raw terms and u its unit charge. Thus \(u-k\le v\). Let D' count the above omitted minimum sum on it. Using charged prices, fix the omitted terms at minima and activate all the bounded raw terms by [explicit endpoint loss](route_trim.md#an-explicit-interval-loss). Their lower prices plus the fixed contributions total d, with bounded loss. The charged upper of each bounded term is at least \(\rho\) times its charged minimum. Consequently the actual upper is at least
\[
                    \rho d-(\rho-1)(v+2D')-O_{B_0}(1)
\]
because the fixed omitted charged minima total at most \(2D'\). If the sum is too small for the endpoint-loss interval to be nonempty the asserted subinterval can be taken empty. Equivalently take a singleton at the minimum in this case with the same order of error by increasing the constant.

Give the coordinate intervals between adjacent stations their corresponding nonnegative taxes \(v+2D'\), additive and of total \(o(H)\). Choose \(\xi\downarrow0\) slowly with total tax \(o(\xi H)\). Whenever a station interval of length at least G has tax above \(\xi\) times its length, declare both end stations bad. For the G-neighborhood bound choose closed bad intervals disjointly by decreasing length, marking all intersected intervals as paid. The chosen lengths sum to \(o(H)\) by disjointness of their taxes. Every bad station with its G-neighborhood is contained in one of the chosen intervals enlarged each way by twice its length. This proves the required bad-set bound. All remaining tested intervals meet (2) with \(\zeta=(\rho-1)\xi\) and bounded C.

For a subpath of a logical circuit of length at most M, the tax hypothesis follows in particular if \(M=o(H)\) and the path avoids the \(O(\log^2(2P_*))\) exceptional **individual raw terms** of [optimal trimming](optimal_raw_trim.md#uniform-comparison-on-arbitrary-subfamilies), where \(P_*\) bounds all actual slot prices. The omitted nonoptimal maxima then sum to \(O(M)\), and the bounded optimal terms were included in the activation. The arm terms need not pass any corresponding test for their own costs.

## 6. Consequence at large spacing on a dominant strip

For example in one opening suppose the arms are chord slots, \(H/(hG)\ge M^{1-o(1)}\) and \(H/h\ge K M^{-o(1)}\), where K is the global maximum logical circuit sum at true minima. These inequalities require \(h=M^{o(1)}\) when \(H\le K\). Suppose also the horizontal bill condition just proved. This is impossible on a growing sequence. Indeed [the section price theorem](section_prices.md) gives \(P\le O(K M\log^C(2K))\), and the [polynomial price estimate](polynomial_logical_prices.md) makes \(\log(2K)=O(\log(2M))\). Therefore
\[
          \ln(1+Ph/H)\le(1+o(1))\ln M,
\]
contradicting (3). More generally (3) gives the same exclusion whenever the two sides have fixed strict exponent separation.

The lower bound does not say that a dense strip of enormous slots or a common label exists. If K is much larger than the entire horizontal bill H, an arm maximum controlled only by K may still meet (3). No conclusion about a fixed finite minimum is obtained without checking the donor-copy orders. The certificate here is for the numerical capacity bound; the physical transfer and covering argument are written proofs.

# Paying for all earlier-band changes only once per scale

2 January 2027 UTC. This makes the dependence on depth in the [repeated restart](restart_power.md) quantitative. Combining the loss for a single failed regularity test separately at every recursion would overcharge the same displacement many times. Instead we charge only disjoint ranges of a running allowance.

## 1. Uniform difference count

Use the [bounded-price hypotheses](restart_power.md#1-a-bounded-price-comparison). For an integer \(m\ge4\) put
\[
 \begin{gathered}
    \theta=1-\tfrac1{4m},\quad\gamma=\tfrac3{8m},\quad
    \beta=\tfrac3{16m},\quad \omega_*=\tfrac5{32m},\quad b=11/12,\\
     h=\lceil 2000m^2\rceil,\quad k=\lfloor r^\theta\rfloor,\quad
             S=\lfloor r^\gamma\rfloor,\quad t=\lfloor r^\beta\rfloor .
 \end{gathered}
\]
Here m is an exponent parameter, not an order. At
\[
                           \ln r\ge C m^3\ln(2m)                  \tag{1}
\]
the number of poor r-sections with differences at most k obeys
\[
               \boxed{b_0 r\ll 1+z+\tau_r+n r^{-2m}.}           \tag{2}
\]
The threshold coefficient C and the implied bound are absolute under the indicated fixed inputs. Use the same buffers and query prices as in that proof, hence each has original length \(O(hr)\) and every query costs \(O(hr)\). No input with a growing price ratio, unbounded arity exponent, or growing number of required unit changes is invoked.

Here and below absolute constants can be increased finitely many times. No uniformity in a parameter from a qualitative induction will be assumed. The only forest exponent used is the fixed \(11/12\).

## 2. An online choice paid against the running total

Keep \(J=10^7(h+1)\) from [the spacing proof](restart_spacing.md#1-a-tree-of-choices). At a long step i with length \(l_i\in[M_i,2M_i)\), use the **first** admissible displacement
\[
                    H_i=\lfloor M_i/(200J^{4u})\rfloor,
                       \qquad u=0,1,\ldots,h .
\]
All candidates are large since (1) gives \(S/(400J^{4h})\gg ht\) on choosing C sufficiently large. Any earlier long displacement violates the required ratio at at most one candidate. Set \(H_i=0\) at a short step.

On a chain up to some level, start a backwards scan at any integer \(U\ge S\), increasing U by \(l_i\) at each index scanned. Write \(U_i\) for the value just before index i. On any contiguous range of such a scan,
\[
            \boxed{\displaystyle
                 \prod_i\frac{U_i+l_i}{\max(U_i,H_i)}
                                    \le (10^4 J^{20})^{2h}.}    \tag{3}
\]
Indeed fix \(B_i=\max(U_i,H_i)\). A short step or \(l_i\le B_i\) costs at most two. Otherwise consider the unrounded candidates in \((2JB_i,l_i/(2J))\). Each exceeds the chosen value before rounding, was rejected, and supplies an earlier true displacement strictly inside \((B_i,l_i)\). They supply distinct ones. Moreover across all i the open intervals \((B_i,l_i)\) under consideration are disjoint because \(U_{i-1}=U_i+l_i\). Hence the total number of such candidates is at most h. If an individual interval counts w candidates, then \(l_i/B_i\le 10^4 J^{8+4w}\). To see this use the geometric grid starting between \(l_i/400\) and \(l_i/200\), with ratio \(J^4\). Its first member below the upper threshold is at least \(l_i/(2J^5)\) since J exceeds 400.

Continue until passing the lower threshold. The grid never needs to be extended past the chosen candidate since \(H_i\le B_i\). This proves the individual bound including rounding, and multiplication proves (3). It is the count of earlier *displacements*, not of all pairs of levels, that matters.

## 3. Regularity and repeated pricing

Keep all tests and clearance conventions of [the local budget proof](restart_budget.md). Write \(D_i\) for the number of differences in the whole band test of a long step i, and \(D_0\le k\) for the root test, with \(H_0=r\). Instead of the predetermined slack at different depths, at each dyadic scale \(s\in[S,H_i/10^4]\) require regular sites to have local block difference count at most
\[
                      1+C_1\ln(2r)\,D_i s/H_i.                 \tag{4}
\]
The six-color proof there bounds the number of rejected sites by \(6H_i/(C_1\ln(2r))\) per scale. Taking \(C_1=10^6\) suffices for the combined loss below \(H_i/1000\) and hence the existence of an eligible interval containing a regular site. This applies even if there are no scales in the list. At the root at most \(r/1000\) starts are lost. The \(O(htk)\) additional initial omissions are still \(o(r)\) uniformly by (1).

For a short price request at depth j as in [§4 there](restart_budget.md#4-the-ordinary-tests-at-a-current-interval) use trial count \(K=\lfloor r^{\omega_*}\rfloor\). Start with \(U=S\). In the backward scan at a positive i, if \(H_i<10^7U_i\), pass that index adding \(l_i\) to the allowance. Otherwise use the local base at i. Each price request reaching i, of difference count D, has
\[
                      D\le1+16C_1\ln(2r)D_i U_i/H_i            \tag{5}
\]
by selecting the dyadic scale in \([8U_i,16U_i)\).

To continue pricing \(D_i\), **do not reset U**. Substitute the whole G-band test at i into a fixed path through its ear, and use the enlarged allowance \(U_i+l_i\) on the next step. This is legitimate since pricing that whole band from scratch needs just \(S+l_i\le U_i+l_i\). Any intervening ears again lie within the price and clearance limits of the next selected earlier band. At each restart it is only one band being substituted, with its own single fixed exterior. A larger accounting allowance does not permit any expansion of that test or require several tests on different branches to operate simultaneously. At index zero use (5) with \(i=0\) when eligible, and otherwise simply use the root bound k, which is at most \(10^7 kU_0/r\) in that case.

Divide each price count on arrival by the allowance U then in force, replacing any smaller density by \(k/r\). Since \(kS/r\ge1\), a skipped index costs at most \((U_i+l_i)/U_i\) in this density. On using (5) the cost is at most
\[
          (1+16C_1\ln(2r))\,\frac{U_i+l_i}{H_i}
\]
against \(\max(D_i/(U_i+l_i),k/r)\). Each factor is covered by the corresponding factor of (3) times \(10^7+16C_1\ln(2r)\). At zero the same fixed factor times \(k/r\) suffices. Thus the initial count satisfies
\[
             D\le (Sk/r)
                 \exp\big(O(h\ln(2h)+h\ln\ln(3r))\big)
                      \le \lfloor r^{\omega_*}\rfloor .
\]
For the last inequality \(\gamma+\theta-1=1/(8m)\), leaving \(1/(32m)\) in the exponent. Under (1) the log cost divided by \(\ln r\) fits even half that margin by increasing C, since \(\ln x/x\) decreases for \(x>e\).

## 4. Uniform branching loss

We check the constants in the remaining uses of [physical branching](restart_power.md#2-physical-branching-with-a-scale-chosen-for-the-generation).

* On any positive level the number of steps in an ancestry is at most h, the root length is \((200(h+1)+1)r\), and the price queries use at most \(O(hKt)\) additional edges in the tree test or \(O(Kt)\) in the power test. These are below S since \(\gamma-(\omega_*+\beta)=1/(32m)\). The radius of the first-neighbor trees is \(40(h+1)t\). Thus the requests are inside the allowances used in (5), including the fixed constant in the power-rail count.
* The difference forest coefficient is needed only at \(b=11/12\). In the [power record count](shared_cheap_full.md#2-paying-for-all-tips) there are \(O(h)\) covering paths. Each costs \(O(\ln(2hr))\) cutting levels for on-path tips. Off-path tips use \(O(h)\) elementary pieces, two access vertices, two directions, and two possible sides per piece. The extra multiplicity costs \(O(\ln(2r))\) by the true power projection, and all rail constants are absolute. Hence the per-level count coefficients are bounded by fixed powers of \(h\ln(2r)\). The elementary contact-forest and spacing estimates require only the order and radius inequalities already checked. The number of scale bins is \(O(\ln(2r))\).
* Here \(\nu=\beta-\omega_*/b>1/(64m)\). Thus the direct and full-component term is absorbed, and the multiplier at every positive depth, including grouping, can be bounded by \(r^{-\nu/2}\). This follows uniformly from (1), even with any of the indicated fixed powers of \(h\ln(2r)\).

Writing \(E=1+z+\tau_r\), the initial estimate has \(b_0r\ll E+b_1\ln(2r)\) with absolute implied coefficient by its three-leaf count. At positive j take \(b_j\le r^{-\nu/2}(b_{j+1}+E)\), with \(b_h\le n/(t-1)\). The payments of E sum geometrically even after the initial logarithm. The final cost is at most
\[
             O(n\ln(2r)) r^{-\beta-(h-1)\nu/2}\le n r^{-2m}
\]
by the choice of h at large enough absolute C. This proves (2).

## 5. Sliding centers on a longer geodesic

In particular (2) remains valid for the following overlapping lists. On each longer geodesic take central r-step starts spaced \(20r\) apart. Keep a full root and its buffers at each start. Require that the \(30(h+1)r\) neighborhoods of all these central sections on different geodesics lie in mutually disjoint domains and that intrinsic length up to \(1000(h+1)r\) along any of these geodesics gives the true X distance there. For more distant pairs on the same geodesic also require X distance greater than \(100(h+1)r\). Both conditions follow in a central quarter of a guarded domain of distance \(\gg hr\) since a short path there cannot exit the domain.

At the first step sum the three-leaf counts and rank test over **all** roots before any grouping. Only the centers, adjacent steps and the chosen incomplete low unions at radius \(2t\) enter this [initial count](restart_power.md#2-physical-branching-with-a-scale-chosen-for-the-generation). Their separation suffices even when unused exterior portions meet. This gives
\[
                     b_0 r\ll E+u_1 .
\]
Color the roots by their index along each geodesic modulo \(J_0=200(h+1)+1\). The full buffers within each class qualify. Starting at the first grouping apply §4 separately in each class and sum the retained counts. Then
\[
           u_1\ll b_1\ln(2r),\qquad
           b_j\le r^{-\nu/2}(b_{j+1}+J_0 E)
              \quad(1\le j<h),\qquad b_h\le J_0 n/(t-1).
\]
The extra \(J_0\) is absorbed with the logarithm since the E payment affected by it already has a factor \(r^{-\nu/2}\). The terminal exponent has ample slack. This proves (2) for the sliding lists. To install changes simultaneously, use a single color on the geodesic.

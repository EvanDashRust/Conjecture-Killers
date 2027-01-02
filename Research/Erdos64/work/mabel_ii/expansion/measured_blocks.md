# Nested blocks using their measured internal expansion

2 January 2027 UTC. This lower construction gives a tree of actual induced 2-connected regions, with a bounded ratio of **all exposed names** to expansion times order. We can use one tree at every stopping scale. It does not require choosing an expansion exponent for the recursive step. The upper proof is used only at the end to limit possible jumps in order. On the new path inputs, at every polynomial order scale the lower and upper order exponents of the extracted blocks now coincide.

## 1. Statement

Take a 2-connected physical minimum X, ordinary or one-defect, of its own order n. Use [the small-block estimate](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) with the serial, strict comparison, true donor and minimum-order inputs there, always in X. Mark the possible original degree defect. In the case of an ordinary minimum with a cutvertex apply this to each actual one-defect lobe with the joint marked. We count physical vertices and use outside vertex expansion through half the order **inside each block**.

Fix \(0<\gamma<1/2,\ \rho=1-\gamma\). For a connected block H of order m put
\[
        w(H)=m\alpha(H),\qquad
        r(H)=m/(K w(H))^{1/\rho}.
\]
Here K is sufficiently large depending only on \(\gamma\), specified below. In particular \(w(H)\ge2\). We will produce a finite nested tree with root X. For every parent H whose r is sufficiently large its children F have orders v satisfying
\[
 \boxed{\begin{aligned}
 v&> r(H)/\ln^8(2r(H)),          & r(F)&\le r(H)/4,\\
 w(F)&\ge c_\gamma(v/r(H))^\rho, & b(F)&\le C_\gamma w(F).
 \end{aligned}}                                                     \tag{1}
\]
The b marks cover **every** missing X incidence, all occurrences of earlier marks, all original lows and all intersections with other children. All parents and children are induced and 2-connected. A vertex with many missing neighbors costs one mark at its occurrence. Marks are paid anew wherever copied.

For an arbitrary sufficiently large R, stop each descent at its first member F with \(r(F)<R\), treating the root as such if appropriate. All but
\[
                             O_\gamma(n/\ln^2(2R))                \tag{2}
\]
original vertices survive privately without any exposure along their whole chain to this stop. This bound allows actual loss at many levels. It is simultaneous over all larger stopping thresholds. No lower bound on the order of a root already below the threshold is intended.

When \(r(X)\ge R\), put \(W=\max_{F} w(F)\) over the tree, or use any upper bound. For every stop F, writing \(d(F)\) for its actual number of sites of degree below three,
\[
 \boxed{\begin{gathered}
    R/\ln^8(2R)<v<R(K W)^{1/\rho},\qquad
     d(F)\le b(F)\le C_\gamma w(F),\\
     \alpha(F)>K^{-1} R^{-\rho}v^{-\gamma}.
 \end{gathered}}                                                    \tag{3}
\]
The number of stops plus their total marks is \(O_\gamma(n\ln^8(2R)/R)\). We can discard stops of marked fraction exceeding \(R^{-1/2}\) at a further cost \(O_\gamma(n\ln^8(2R)/\sqrt R)\).

## 2. A single refinement

We give the details of the transfer from [the fixed slope refinement](full_mass_lower.md#2-refinement-with-exposure-paid-on-every-appearance), since its original initialization used a different partition and required the top order to be small. In that calculation take \(\epsilon=\gamma/2,\ c=\epsilon/16\), choose C and the large constant \(H_0\) there (called H in that calculation), and take \(K=32 H_0\). In (1) we may use \(c_\gamma=1/H_0\) and \(C_\gamma=\max(2/c,H_0/c)\).

Start at **the whole parent** of order m with \(b_0\le C_\gamma w(H)\) marks, an invariant initially true at X. Put
\[
                 r=r(H),\qquad T=\lfloor r/\ln^8(2r)\rfloor .
\]
Increase the absolute stopping cutoff for r to ensure \(T\ge3\), monotonicity of \(r/\ln^8(2r)\) and the smallness conditions below. Use expansion threshold
\[
             \theta(l,b)=r^{-\rho}l^{-\gamma}+cb/l
\]
on a connected current piece of order l with b marks, stopping on order at most T. Below threshold duplicate the actual exterior of a witnessing side and mark it on both sides. Above threshold finish a small-value leaf if \(\alpha l<H_0\). Otherwise use the centroid on the block incidence tree. Split out its central block and all single-joint groups with their joints marked on both sides. Finish the central block directly if its order is above half the current order. Continue the other children. Separate connected components for free and retain all old marks. Use exactly the rules of [§§2–3 there](full_mass_lower.md#3-when-the-region-expands). The only fact about inheritance needed for the centroid is that a group missing every mark would have no X exit other than its one joint, contrary to 2-connectivity of X. No retained parent is assumed to be a new minimum.

The early cost is bounded with the same potential \(C(l/T)^\epsilon b\) for \(l>T\), charging b at a finished piece. Indeed
\[
    (m/T)^\epsilon b_0
       \le (C_\gamma/K)m r^{-\rho}T^{-\gamma}
                                  (T/m)^{\gamma-\epsilon}.
\]
At a weak split of side x the decrease in the weight pays the \(cbx/l\) term twice, leaving a bill at most \(2C(l/T)^\epsilon r^{-\rho}l^{-\gamma}x\). The centroid operation does not increase the potential. Summing over bands of l as in [the occurrence count](full_mass_lower.md#4-the-cost-over-all-scales) gives final total marks
\[
           Z_H\ll_\gamma m r^{-\rho}T^{-\gamma}
                        \ll_\gamma m\ln^{8\gamma}(2r)/r.        \tag{4}
\]
The absorption uses \(r^{-\rho}T^{-\gamma}=o(1)\). It is valid at arbitrary ratio \(m/r\), since the geometric sum has ratio \(2^{\epsilon-\gamma}<1\).

Discard small stops of order at most T. Each has at least one mark, since a proper connected set with no missing incidence has no edge out of it in X. The parent cannot itself be such a stop. The lost volume is at most \(T Z_H\). In small-value leaves use all nonbridge blocks above T, marking also their joints. These leaves have order at most \(H_0^{1/\rho}r\), **strictly below N** since \(m\le n\le 2N-1,\ w(H)\ge2\) and \(K=32H_0\). The one-joint charge gives at most \(H_0/c\) marks on any resulting block. Thus (1) holds for these children by \(w(F)\ge2\). For a finished central block of order \(v>l/2\), the [centroid transfer](full_mass_lower.md#5-recovering-induced-blocks-without-an-additional-density-loss) gives
\[
        \alpha(F)\ge\tfrac12\big(r^{-\rho}l^{-\gamma}+cb/l\big),
                        \qquad b(F)\le b .
\]
Hence \(w(F)\ge(v/r)^\rho/4\) and \(w(F)\ge cb(F)/4\). For the displayed choice of \(C_\gamma\) we have \(H_0\ge 16\), so this also gives the required mark bound. These central blocks had order above T whenever kept. Discard any through T, charging them too to the leaf marks. Every marked occurrence stays covered, including every inherited shared site.

For either kind of kept block \(r(F)\le r/(Kc_\gamma)^{1/\rho}\le r/4\). This proves (1) and the reset of the mark bound. It also prevents a retained copy of the same parent from recurring. In fact the initial threshold exceeds \(\alpha(H)\), since \(r^{-\rho}m^{-\gamma}=K\alpha(H)\). Subsequent cuts are genuine reductions.

The total number of kept blocks plus their marks from this parent is \(O_\gamma(m/T)\). The central marks cost at most (4) and each small-value block has a bounded number of marks. The sum of all kept block orders is at most twice the sum of leaf orders by the block incidence tree, hence \(O(m)\). Intersections of distinct blocks in one leaf were marked at their joints. This proves the accounting assertions for one refinement.

## 3. Paying for the whole hierarchy

Take all parents with \(l\le r(H)<2l\) for \(l=2^jR,\ j\ge0\). By (1) they are incomparable. Any two such parents meet only at sites marked in both, by propagation from their first different children. And
\[
          b(H)/m \le C_\gamma w(H)/m
                    =(C_\gamma/K)m^{-\gamma}r(H)^{-\rho}
                    \le C_\gamma/(K l).
\]
So their total orders are at most \(2n\). The marks in their final leaves before the block split cost
\[
                           Z(l)\ll_\gamma n\ln^{8\gamma}(2l)/l.
\]
The previously discarded whole leaves of order at most T cost \(O_\gamma(n/\ln^{8\rho}(2l))\). Pay all kept child marks and child counts in the band at cost \(O_\gamma(n\ln^8(2l)/l)\).

Apply [the strict small-block estimate](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) **once to the whole band** of small-value leaves in X, with a common upper cutoff \(O(l/\ln^8(2l))\) dominating their T. Different leaves meet only at actual marks. No loss estimate at an individual parent uses the ambient n term. Including the costs of bridges and articulation incidences as in [the simultaneous calculation](nested_lower.md#3-all-levels-of-the-loss-estimate), the omitted sites cost at most
\[
       O_\gamma\left(
           n\ln^{1-8\rho}(2l)
          +n\sqrt{\ln^{1+8\gamma}(2l)/l}
                    \right).                                     \tag{5}
\]
If there are no such leaves the cost is zero. Otherwise use monotonicity in the actual mark total. In this step the cited estimate needs the genuine order comparison for a reduction in X. We have not applied that minimality to a child of X.

An original vertex failing to survive privately is lost in a discarded piece or appears in one of the charged mark sets, including the root marks. The losses in (5) sum to \(O_\gamma(n\ln^{2-8\rho}(2R))\) plus a smaller term. This is bounded as in (2), since \(\rho>1/2\). All other costs are summable within (2) as well. The count estimate in §1 follows by summing the child count and mark bills over the same bands. The same exceptional set covers all higher stopping thresholds. The lower order in (3) follows by monotonicity at the last parent. Its upper order and the lower expansion inequality are just the strict stop inequality. This proves the statement.

## 4. Physical consequences at large and small scales

At either true minimum apply [the path result](four_landings.md#4-consequence-at-the-physical-minima) on its complete inputs. With L the maximum simple path order in X we can take \(W=8L=n^{o(1)}\) by the induced centroid bound. Thus \(r(X)=n^{1-o(1)}\). At any fixed \(0<\tau<1\) take \(R=n^\tau\). The following conclusions hold.

* On **one tree**, the blocks at first crossing have \(v=n^{\tau+o(1)}\), \(d(F)\le b(F)=n^{o(1)}\) in the upper-bound convention, and \(d(F)\le C_\gamma\alpha(F)v\). Their total number plus all exposures is at most \(n^{1-\tau+o(1)}\). At least \(n^{1-\tau-o(1)}\) different blocks are needed to hold the privately retained sites. These claims are uniform in any closed subinterval of \(0<\tau<1\).
* Every privately surviving vertex through the lowest such threshold sees all these order scales in succession. No assertion about mutually independent choices across these blocks is used. Each such chain takes at least
\[
          \frac{\ln(r(X)/R)}
             {\ln\big( (8K L)^{1/\rho}\ln^8(2n)\big)}
\]
steps, since by (1) no ratio of consecutive r values exceeds the argument of the denominator logarithm. This bound diverges for fixed \(\tau<1\).
* More generally the order guarantee is \(v=R^{1+o(1)}\) whenever \(R\to\infty,\ R\le r(X)\) and \(\ln(2L)=o(\ln R)\). This includes scales of subpower order in n. The logarithmic gap in the **order exponents at R** is at most
\[
        \frac{\ln(8K L)/\rho+8\ln\ln(2R)}{\ln R}.
\]
In particular every fixed power in this size gap is removed on polynomial scales. At every scale (3) gives a lower expansion exponent \(\gamma+\rho\ln R/\ln v\) in v up to the constant. This exponent tends to **one** in the matching-order regime. The improvement in order does not give an exponent below one half for expansion.

For scales with R small relative to L one can also use [the ratio exclusion with terminal retention](mass_terminals.md#2-lift-through-an-actual-block) at its exponent A under its separate inputs. Take \(\gamma<A\), discarding high marked fractions as in §1. Then uniformly on the remaining stops
\[
               v=o\left(R^{\rho/(A-\gamma)}\right).
\]
Otherwise (3) gives a fixed positive coefficient of \(v^{-A}\) in the expansion estimate with \(d=o(v),\ d=O(\alpha v)\), exactly the excluded result. Thus the tree has both upper bounds available. The proof of (1)–(3) did not require the path or ratio exclusions.

## 5. The remaining lower problem

Suppose a growing family of stops has \(v\ge c R^{\rho/(a-\gamma)}\) for some fixed \(\gamma<a<1/2\) and has \(d=o(v)\). It already supplies the requested ratio witness. If a stop has a path of length at least \(v^\lambda\) at fixed \(\lambda>0\), the [local obstruction](shared_damaged_paths.md#5-connected-closures-and-a-local-scale-test) requires \(d> v^{\eta(\lambda)}\) at large v for some fixed \(\eta(\lambda)>0\), on its inputs. In particular the latter situation forces \(w(F)\gg v^{\eta(\lambda)}\) because of the mark reset. These alternatives leave room both for a long hierarchy with few marks **and** very short paths, and for growing damage at the smaller scales. The exponent of damage allowed by the local comparison is not quantified relative to the measured expansion. This is a structural restriction and does not establish existence of a qualifying region.

[Controls](measured_blocks_check.py) and [receipt](measured_blocks_check.txt) test the local reset, scale drop, repeated charges and stopping inequalities.

# A quantitative gap bound with a physical return

## Statement

All graphs are finite simple. Let H be 3-connected and \(W\subseteq X\subseteq H\) with X and W connected, X dyadic-free and \(|X|\le N\) for the [one-defect minimum](terminal_comparison.md), infinity allowed. Let B tend to infinity and bound the circumference of X. For some fixed \(\delta>0\), assume at most \(O(B^{1-\delta})\) sites of X have lost any H incidence, **and** at most that many sites of W have lost any H incidence. One may take \(W=X\) or remove a fixed number of edges while keeping W connected.

Allow the further deletion in W of a bounded number of connected pieces of total order \(O(B^{1-\delta})\), including no deletion. Let G be a component after this deletion. Use distinct terminals s,t in G and assume a simple s,t return in X, edge-disjoint from G and meeting it only at s,t. Its length is unrestricted. There is no incidence bound on the deleted pieces. Put \(0=k_0<k_1<\dots<k_m\) for the **ordinary** simple terminal spectrum in G with an artificial initial zero. Thus \(k_m\le B\).

Under the inputs of [the arbitrary-return bound](arbitrary_return.md) and [gaps after connected deletions](connected_gaps.md), there is a constant \(\kappa=\kappa(\delta)>0\) such that eventually
\[
      \max_{1\le i\le m}(k_i-k_{i-1})
              < B\,2^{-\kappa\sqrt{\log_2(2B)}}.              \tag{1}
\]
In particular this is \(o(B/\log^A B)\) for every fixed A. This is a **written asymptotic** deduction under the earlier structural and computer-assisted comparison results. We use the same contrary-sequence convention. Orders in a failure sequence tend to infinity, so every finite one-defect comparison is available in that contradiction. Neither a finite exclusion threshold nor an unconditional solution of #64 follows.

The new point compared with [the fixed relative argument](no_macro_gap.md) is that the average cell maximum can be much larger than its distance. To force short exits we use a known outside return and transfer the other losses to marks on a strictly finer scale than the cell count. We must also pay for a smaller density of contact positions after selecting a common tail bin.

## Separation at two different scales

Write \(\Xi(\gamma)>0\) for the exponent of [the arbitrary-return theorem](arbitrary_return.md#the-first-side) at damage exponent \(\gamma\). Choose
\[
\begin{split}
 \mu&=\min(.05,\delta/2),\qquad \nu=\min(10^{-10},\mu/10),\qquad
 \tau=\nu/10^6,\\
 a&=\tfrac18\min(\tau,\Xi(100\tau)),\qquad
 \kappa=\sqrt a/100,\qquad L=\log_2(2B),\qquad
 R=2^{\kappa\sqrt L}.
\end{split}
\]
In particular \(R=B^{o(1)}\). Assume a gap \(g=k_i-k_{i-1}\ge B/R\) below price \(p=k_i\) of a path P. All forbidden shortenings below refer to **G**, while cycle upper bounds and dyadic exclusions hold in X.

Use [the extraction](gap_leaf.md) with cutoff \(\lfloor B^{4/5}\rfloor\), and the qualifications for [connected deletions](connected_gaps.md#the-deletion-statement) with W as the graph cleaned off P. Its vertex-disjoint rungs have original fans in W at their internal sites, and isolated private components meeting a deleted piece cost only the bounded number of pieces. More explicitly we clean W first and use the disjoint rungs in the cleaned graph off the deleted pieces. A short ear found in a private W component avoiding the deleted pieces is in G, so can be used for a forbidden saving. The rank test uses the cycle bound in X. The cutoff is \(o(g)\), the number of bins is now \(O(B/g)\), and the noncrossing and leaf arguments have no dependence on that number. The only multiplication by it in the extraction is the union of the corresponding separators. This gives a geodesic I on P of length \(d=\Theta(g)<g/10\) in a physical section F meeting P exactly in I, with marks u and labels Y on the two P tails or in the deleted pieces. The bill is
\[
             u+|Y|=O(B^{1-\delta}+(B/g)B^{4/5})
                         = O(B^{1-\mu}).
\]
As in [the deletion proof](connected_gaps.md), any simple path in the cleaned block has length polynomial in B. Indeed any terminal path in W splits at P sites into \(O(B)\) portions, each bounded by the cycle bound plus one. Then use the capped block and the vine bound. Any simultaneous choice across disjoint subinterval sections that substitutes on P has total price at most B since the outside return is available.

Take \(k=\lfloor B^a\rfloor\) cells and put \(h=d/k\). Use intervening gaps of \(\lceil B^{1-1000\tau}\rceil\) vertices, **independent of the smaller exponent a**. Their total size is \(o(d)\), so all cell lengths are \((1+o(1))h\). Use the [two-cut proof](gap_sections.md#disjoint-sections-retaining-the-original-labels-only). For clarity the local approach and splitting costs are as follows.

* The first pair separators have union of order \(O(B^{4000\tau+2a})\) by running the long-rung bound at half the new gap length, omitting the same bounded number of exterior components. Short P ears between different intervals there would have positive saving below g.
* For a single new site or one deleted interval Z the [local bound](gap_sections.md#proof-of-1) costs \(O(B^{1-\nu}+(B^{1-\mu}+|Z|)\log(2B))\). Its proof needs the cleaned path bound, full incidences except for marks and labels, geodesicity in F, the cycle and substitution bounds, and the stated comparisons. All hold here. The long-pair test uses \(\nu\le10^{-10}\). Sum over the new sites and the k gaps. The second separator with all restorations, including old marks, costs at most
\[
 O\big((B^{4000\tau+2a}+k)(B^{1-\nu}+B^{1-\mu}L)
                     +kB^{1-1000\tau}L\big)=O(B^{1-900\tau}).
\]

Thus we have disjoint sections \(F_j\) meeting P exactly in the respective intervals \(J_j\) of I, each geodesic, with only the original Y as labels. The displayed mark budget is in total. The end sites of a section have a genuine outside return in X by using both remaining tails of P and the given s,t return.

## Every cell has many short exits

If some cell has at most \(B^{1-500\tau}\) disjoint approaches to Y, with repetition allowed only at final labels, separate its interval from the neighbors of Y in the cell at this cost. Here use actual label edges allowed in the section, in W. A common site counts as a zero-length linkage before the last edge. Trim every path at its last interval site to justify the packing bound. Drop components not meeting the surviving interval, restore the cut with induced edges, mark all its sites and keep the component of the interval. All unmarked sites have their H incidences there, since away from the cut the retained components see no Y. This graph has \(O(B^{1-500\tau})\) damaged sites, retains its geodesic, and has the same outside return. Its distance is
\[
               (1+o(1))h\gtrsim B^{1-a}/R
                            \gg B^{1-\Xi(100\tau)} .
\]
Apply [the arbitrary-return theorem](arbitrary_return.md) at exponent \(100\tau\), with **X** as the ambient graph. The two damage budgets meet its hypotheses because \(100\tau<\delta\). This contradiction proves the assertion about approach counts. A stopping test using bounded maximum-to-distance ratio would not yield it.

Combine the approaches in all cells and shorten simultaneously in F as in [the deletion argument](connected_gaps.md). The third tips are classified into two tails and a bounded number of deleted components, regardless of the number of tail bins to be used later. The transversal, hanging tests, power projection and long-pair exceptions together cost
\[
                      O((B^{6\nu}+B^{1-\mu+\nu})L).
\]
In this calculation the outside connector in each third-tip class gives a genuine cycle in X of price at most B. In the long-pair test the arms to the same target are grouped by distance scale and start bins on I of that scale, at most \(O(B^\nu)\) bins per large scale. No assumption that I has length comparable to B is required. Discard also shortened approaches meeting section marks, at cost \(O(B^{1-900\tau})\) by simultaneous disjointness. Every remaining one stays in its own section until its label edge. The total discards are \(o(B^{1-500\tau})\), so choose one arm of price \(\ell_j\le B^{1-\nu}\) per cell.

## Ordinary gains and the position class

At least \(k/2\) cells have maximum at most \(H_0=2B/k=O(Rh)\). In these cells the distance is \((1+o(1))h\), with combined mark and label bill \(o(h/L^{202})\). The [exterior estimate](exterior_potential.md) gives width and signed size each \(\gtrsim h/L^{202}\). The [congruence estimate](congruent_section_distance.md) gives change gcd one or two, transferring marks in pendant components to their attachments as in [the ordinary menu proof](no_macro_gap.md#independent-cells-with-two-kinds-of-choices). For any t such cells of a common gcd, \(t\ge B^{a/3}\), the choices give every even gain between
\[
                   C_1 R^2 h L^{204}
                    \quad\text{and}\quad c_1 t h/L^{202}.     \tag{2}
\]
Indeed after normalization in that proof the \(O(\log\log B)\)-cell blocks have excess cardinality \(\gtrsim h/L^{202}\), maximum block width \(O(H_0\log\log B)\), and aggregate width between \(c\,th/L^{202}\) and \(tH_0\). The [uneven sumset bound](uneven_sumsets.md) costs \(O(H_0^2 L^{204}/h)\) at each endpoint. This is negligible at the top since R is subpolynomial. Only distinct, compatible ordinary menus are used.

Select one cell index parity, one gcd, and a common tail bin of length at most \(g/4\) or one connected deleted piece, then one bit as follows.
For a tail, write \(x_j,y_j\) for the start and target P coordinates and take the bit of \(x_j-y_j+\ell_j\). For a deleted piece, take the bit of \(x_j+\ell_j+\operatorname{depth}(y_j)\) using a fixed spanning tree there. There are \(O(B/g+1)=O(R)\) classes, so one contains at least \(c_2 k/R\) cells. Their start coordinates have spacing \(\gtrsim h\).

In a tail class the target coordinates are nonincreasing by [the reversal](no_macro_gap.md#order-forced-by-the-gap). An increasing pair has disjoint ends and would save a positive amount less than g in G, since the two prices are \(o(h)\). Put \(z_j=x_j-y_j\). In a deleted piece put \(z_j=x_j\). In both cases the positions are increasing, with spacing \(\gtrsim h\) and range \(O(d)\). The straight price between two starts with both arms and the tail or tree connector equals their position difference plus a nonnegative \(O(B^{1-\nu}+B^{1-\delta})\). It is even by the bit choice. This formula allows a common target.

## Paying for the density loss

Apply the [forward scan](no_macro_gap.md#hitting-slightly-below-a-power) on this class, with threshold \(C_2 R h\) per index advance. A disjoint collection of skipped intervals costs \(O(d/(C_2 R h))\) indices, so at least \(c_3 k/R\) positions remain for suitable constants. For two of these at distance \(S\gg Rh\), at least \(c_4 S/(Rh)\) original class members intervene.

Let \(q=\lceil\log_2(R L^{205})\rceil,\ n=2^q\). There are two remaining positions with difference S and a dyadic \(D\ge d B^{-a/2}\) such that
\[
                      4D/n\le D-S\le 8D/n .                   \tag{3}
\]
Indeed start in a translated cell of dyadic length \(\Theta(d)\) enclosing all the positions. In each tested cell of length \(2D\), use n subcells and pair subcells at index distance \(n/2-3\), the first \(n/2-3\) with the next \(n/2-3\). An occupied pair gives (3). Otherwise at most \(n/2+3\le 3n/4\) are occupied. Continue to the given D cutoff. There are at least
\[
          \frac{a}{4\kappa}\sqrt L
\]
divisions eventually, since \(q=(\kappa+o(1))\sqrt L\) and the available logarithmic length range is \((a/2)L+O(1)\). The surviving length in the failure case is at most
\[
         O(d)(3/4)^{a\sqrt L/(4\kappa)}=o(d/R)
\]
because \((a/(4\kappa))\log_2(4/3)>\kappa\). Every final subcell still has length at least \(2d B^{-a/2}/n\gg h\). Spacing would imply \(o(k/R)\) positions, a contradiction. This is the quantitative replacement for just counting a divergent number of divisions.

The pair in (3) has \(t\gtrsim D/(Rh)\gtrsim B^{a/2}/R\) intervening class members, more than \(B^{a/3}\) eventually. The arm and possible tree error is \(o(D/n)\), since \(\min(\nu,\delta)>a/2\) and \(d\gtrsim B/R\). The required gain is even and between \(3D/n\) and \(8D/n\). It fits (2) by
\[
    R^2 h L^{204}=o(D/n),\qquad
                D/n=O(D/(R L^{205}))=o(t h/L^{202}).
\]
Use the indicated substitutions only between the two end cells. Their arms avoid all these supports, and the connector lies on a disjoint tail or in a deleted component, possibly just one vertex. This constructs a simple cycle in X of length exactly D and proves (1).

## Reading the conclusion

* For a nonbridge edge e of X take \(W=X-e\), with the endpoints of e as terminals and e as the return. The cycle lengths through e have gaps bounded by the right side of (1), with at most one extra unit for the first length, using **ambient** circumference B.
* For the [bounded odd reserve](connected_gaps.md#reserving-parity-on-a-bounded-odd-cycle), take the component after deleting Q and either of the two fixed returns. The same proof now gives error \(O(c\,2^{-\kappa\sqrt{\log_2(2c)}})\) in the approximation of every point of \([0,2c/3]\) in each cycle parity, including the bounded endpoint losses. This application retains the additional linked-obstruction and odd-cycle packing inputs.
* If a **separately justified** collection of compatible outside returns supplies every integer in \([r_0,r_1]\) with \(r_1-r_0\ge B/R\), the translates of this interval by the actual prices overlap or abut. They cover \([k_1+r_0,k_m+r_1]\), so any dyadic there is hit exactly. A pair of opposite-parity returns alone gives no such conclusion.

These implications do not settle a smaller missing window, produce a long adjustable return in general, remove the embedded hypotheses, or decide an arbitrary finite least counterexample. No new Lean proof is asserted.

[Checker](check_return_gap_rate.py) · [receipt](check_return_gap_rate.txt). Run **python -B check_return_gap_rate.py**. It tests strict power margins at 61 rational damage exponents and exact avoidance counts and endpoint bounds for 15 finite subcell sizes. The analytic estimates above, including the \(o(1)\) terms, are separate from these finite tests.

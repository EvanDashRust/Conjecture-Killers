# Separated boundary classes spend disjoint physical approaches

1 January 2027 UTC. Here is a version of [the first-turn estimate](radial_uniform_turn.md) for every incidence of a cut, with an improved logarithm in [the radial profile](bond_profiles.md). Instead of accounting for the entire set of long basis members, select one quotient and charge each separated contact class for its own physically disjoint initial portion. This applies equally when many labels occur at a single high-degree site.

## 1. Disjoint sides

Use the hypotheses and notation of [the blockwise representative](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). In particular take any **connected** simple dyadic-free graph X on w sites with \(w\le2N\), z sites below degree three, and put \(p=1/(1-\delta),\ q=1+p>2,\ b=p/q\). Consider any number of nonempty proper pairwise disjoint vertex sets \(A_i\). Let \(a_i\) and \(b_i\) count the components of \(X[A_i]\) and \(X-A_i\), respectively. Use one token per crossing edge, with its foot in \(A_i\). Within each component on that side put
\[
              d(e,f)=2+\operatorname{dist}_{X[A_i]}(x_e,x_f)
\]
for distinct tokens e,f with feet \(x_e,x_f\), allowing equal feet. Join tokens by pairs of price at most L and count the resulting classes \(k_i(L)\), including singletons.

For integer \(L\ge 3\) one has
\[
        \boxed{\displaystyle
        \sum_i(k_i(L)-a_i-b_i+1)_+
                      \ll z/L+w L^{-q}\ln^p(2L).}                 \tag{1}
\]
The coefficient is independent of N, the cut family, maximum degree and individual numbers of incidences. The same bound holds for the total number of nonzero token-class parities, counting **all** the active classes, not just the excess over the allowances. When the complementary side of a cut is connected, every class in a component with at least two classes is active.

For \(L\ge8\) put \(r=\lfloor(L-2)/3\rfloor\). On the binary cycle space take the functional giving the parity of selected crossing edges in one token class. Any functional which is nonzero has a witnessing simple cycle. One portion of this cycle inside \(A_i\) must join that class to a different one, since portions with both ends in the same class contribute even parity. The distance between their feet is greater than \(L-2\) in the side. Retain only the initial r edges at the chosen class of one such portion. These lie in the closed radius-r neighborhood of its feet **inside the side**. Different classes have disjoint such neighborhoods by the distance test. Different sides are disjoint by hypothesis. There is no restriction on overlapping middle portions or on the other side of the cut.

Take all M nonzero class functionals together and let h be their joint rank. By the [blockwise minimization](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host), one union of selected subgraphs carries simple witnesses for each, with cyclic edge count
\[
                    O\!\left(z+w((h/w)\ln(2+w/h))^b\right).
\]
Each witness spends its own r edges inside that union. It follows that
\[
                    M L\ll z+w((M/w)\ln(2+w/M))^b .
\]
We used only \(h\le M\) and monotonicity. If the first term pays half, \(M=O(z/L)\). Otherwise first dispose of \(M<wL^{-q}\), then use \(\ln(2+w/M)\ll\ln(2L)\) and \(b/(1-b)=p\). For bounded L the absolute linear edge theorem on X suffices since each edge crosses at most two disjoint sides.

On unrestricted crossing-edge vectors the \(k_i(L)\) class parities have rank \(k_i(L)\). A vector extends to an even set exactly when it has even parity on every component on either side. Pair each component's odd sites and toggle paths in the component for sufficiency. The conditions cost at most \(a_i+b_i-1\) independent equations by summing all of them. Thus at least \((k_i(L)-a_i-b_i+1)_+\) functionals are nonzero, proving (1). For a connected complementary side, two tokens of different classes in one component can be joined there and in the complementary side to give a genuine simple cycle, so both their class parities are nonzero.

In particular a cut of one high-degree site from all other vertices gives the per-center estimate for the long transitions in its neighbor metric off that site. Applying the same proof to \(X=G[U\cup\partial U]\) and its U-side gives (1) with z no greater than the actual exposed count plus any original low sites in U. If this closure is disconnected, take the componentwise version: sum only within the corresponding host components, counting the two component allowances in each. The sum of the extra large-block exceptions in the representative proof stays \(O(1+z)\) by \(w\le2N\), and for a contributing block collection the additive constant can be absorbed into its positive rank term. There is no allowance computed from the number of missing edges.

## 2. Every layer simultaneously

Root X at any connected nonempty set. For each integer \(j\ge1\), take the components S on the sites of distance at least j, with their tokens entering from distance \(j-1\). Each is a bond. The complementary lower ball is connected and each other component has an inward edge. Then
\[
        \boxed{\displaystyle
            \sum_{j,S}\big(k_S(L)-1\big)
                           \ll z+w L^{-p}\ln^p(2L).}              \tag{2}
\]
Indeed at a fixed j the charged neighborhoods in §1 are disjoint. All are contained between levels j and \(j+r\), since their feet lie at exactly j. On each residue class of j modulo \(r+1\) the same disjoint charge applies to **all** those cuts together. Multiply the resulting right side of (1) by \(r+1\). This proves (2) for \(L\ge8\). For smaller L the crossing edges over all levels are distinct.

Both (1) and (2) remain valid up to an absolute factor for **actual passages** in the respective linear orders of [the whole-cut proof](shared_cut_returns.md#1-finite-comparison-with-any-simple-cycle-basis), counting the transitions of price above L. Indeed a minimum-price token spanning tree in each side component has exactly \(k_i(L)-a_i\) edges above L in all. Drop the \(b_i-1\) greatest costs, or all if fewer. A subsequent contour passage costs at most the sum of three tree prices and each tree price is used at most twice, so use the original estimate at \(L/3\). The passages are genuine, with physical edge congestion at most two **within** each one cut. Successive passages sharing a target label need not concatenate to a simple path.

At a true minimum, \(z\le1,\ w\le2N\). For the disjoint sides, the longest needed passage costs \(O(w^{1/q}\ln^b(2w))\) by the separate rank-one argument of [the turn proof](radial_uniform_turn.md#7-consequences-without-a-thinness-premise), or by (1) at a single threshold. Thus at nonempty thresholds the z term can be absorbed in the other term. Likewise in the all-depth bound. Summing over dyadic thresholds gives, for the indicated actual d,
\[
 \begin{aligned}
       \sum_{\text{disjoint sides},\,d>L}d^a
           &\ll_a w L^{a-q}\ln^p(2L) &&(0\le a<q),\\
       \sum_{\text{radial},\,d>L}d^a
           &\ll_a w L^{a-p}\ln^p(2L) &&(0\le a<p).
 \end{aligned}
\]
The improvement over using the uniform basis tail in the second line is from \(\ln^{2p+1}\) to \(\ln^p\). The claims concern the direction into each incident side. No simultaneous reversal with the same contact order is inferred.

# Forbidden separations at the forced offsets and at the powers themselves

All positions and prices are integers. The base of log in estimates can be two. This is a way to use an ordinary pole comparison at many lengths **even when its prices have no uniform bound**.

## A counting fact

Let \(S\subseteq[0,m]\cap\mathbb Z\). Fix \(0<\alpha<\beta\). Say that scale R is missing at i in S if S has no point strictly to the right at distance in \([\alpha R,\beta R]\). If each point has at least k missing scales between \(R_*\) and \(C m\), using at most one R per dyadic bin, then
\[
                     |S|\le C' m\exp(-c k).                 \tag{1}
\]
Here \(R_*\) may be taken sufficiently large in terms of the fixed \(\alpha,\beta\). Constants may depend on C too. The scales can depend on the point.

Use a dyadic tree of cells on the integers, with a uniform common integer shift modulo the largest cell length. Take that length between \(K m\) and \(2Km\), K sufficiently large. At the first cell length \(s\ge4\beta R\), the interval from i through \(i+\beta R\) stays in i's cell with probability at least 1/2. If so, some whole descendant cell q levels down is empty, for a fixed q with \(8\beta 2^{-q}<(\beta-\alpha)/4\), taking \(R_*\) large to handle rounding. Each level can arise a bounded number of times per point. Fix a shift giving at least \(c_0 k|S|\) incidences of point and level having a missing q-descendant, and retain a level class modulo q with at least a \(1/q\) fraction. There are at most two occupied top cells. To see the cost, start at the highest retained level and partition down in steps of q. Pass weight equal to cell length, multiplying the descendant weights by \(1/(1-2^{-q})\) on splitting an occupied cell with a missing descendant. Carry all previous multipliers and ignore empty cells. The sum never increases. At the end each point receives at least the product of its multipliers (use the final occupied cell's length to pay for all its sites). Taking the geometric mean proves (1).

## Two scales of obstruction

Fix constants \(0<a<b,\ C\ge1\). Use distinct ordered positions \(x_i\in[0,m]\), binary colors \(\sigma_i\), and sets \(U_i\) of positive prices. For every dyadic B in
\[
                         [m^{1/4},m^{1/3}]                     \tag{2}
\]
assume that each i has a chosen price
\[
             p_i(B)=P_i(B)-t_i(B)\in U_i,\qquad
             P_i(B)\text{ a power of two},\qquad
             B\le t_i(B)\le CB .
\]
Allow repetitions of the same P. Assume all P are at most \(C m\). Suppose no two distinct i,j with separation \(s=|x_j-x_i|\ge m^{1/5}\) have
\[
                 p_i+p_j+g\text{ dyadic},\qquad
                 as\le g\le bs,\quad
                 g=\sigma_i+\sigma_j\bmod 2,\quad
                 p_i\in U_i,\ p_j\in U_j .                    \tag{3}
\]
Then for large m
\[
                        \#i\le m\exp(-c\sqrt{\log m}).          \tag{4}
\]
There is no ordering or comparability assumption on P across scales. Only the prices actually guaranteed are needed. The fixed interval constants can in particular correspond to a ratio strictly **less** than two.

**Proof.** Choose \(a<a'<b'<b\). If \(L>0\) and a desired price \(g=L+o(L)\), every separation in
\[
                               [L/b',L/a']                   \tag{5}
\]
places g inside the interval in (3), for large m. A sufficiently small fixed relative error works as well. We always arrange equal bits \(p_i+\sigma_i\) and \(p_j+\sigma_j\) modulo two. Thus g given by subtracting the two arm prices from a dyadic has the right parity.

* If some chosen price at i is at most \(m^{1/2}\), fix one such choice and split these i by their bit. Within either class (5) is forbidden for each dyadic \(L\in[m^{2/3},m]\), using \(g=L-p_i-p_j\). These classes have size \(O(m^{1-c_1})\) by (1).
* For remaining i keep a majority bit of their choices, retaining \(\Omega(\log m)\) different B, and split according to the bit. Every retained P exceeds \(m^{1/2}\). Let \(u=\lfloor\sqrt{\log m}\rfloor\). First take sites where a single P occurs at least u times. Group by this P and the dyadic bin of the **least** t among those choices, say \([T,2T)\). There are \(O(\log^2 m)\) groups. For any i and each such t at i with \(t\ge K_0 T\), pair with the least offset at any other j of the group. To make \(2P\) we need \(g=t+t_j\). Thus (5) with L=t is forbidden, taking \(K_0\) sufficiently large. The B producing t are dyadic with \(t/C\le B\le t\), so only boundedly many are lost to \(K_0\) or counted in any one bin. Each point has \(\Omega(u)\) missing scales.
* Otherwise each site uses at least \(c_2\sqrt{\log m}\) distinct P. Group now by the **least** such \(P_0\), taking \(O(\log m)\) groups. At i take any larger P and at j a retained choice with \(P_0\). Now to make \(2P\) we need
\[
                       g=P-P_0+t_i+t_j.
\]
Here \(t_i+t_j\le2C m^{1/3}=o(P-P_0)\). Use (5) with \(L=P-P_0\). Since \(P/2\le L<P\), this gives \(\Omega(\sqrt{\log m})\) missing scales again. The comparison uses only the two actual prices. It never requires either pole to realize the other pole's power.

All forbidden intervals have lower endpoints above \(m^{1/5}\) eventually, and all L are at most \(O_C(m)\). Summing (1) and absorbing the logarithms proves (4).

### Changing the scale band

For any fixed \(1/5<r<s<1\) we can use \([m^r,m^s]\) in (2). Replace the small-price exponent \(1/2\) by \(v=(1+s)/2\), and \(2/3\) by \((1+v)/2\). In the distinct-power test the error is then \(O(m^s)=o(m^v)\) while all tested separations still exceed \(m^{1/5}\). The constants in (4) may depend on r,s. In the physical criterion replace \(m^{1/3}\) in the order test by \(m^s\) and require the access cost to be \(o(m^r)\).

### A local variant for very expensive arms

Suppose instead that the set of powers among the chosen prices has size at most \(C\log m\), with **no bound on their sizes**. When the number of those powers per point is bounded by a fixed constant, drop those choices in the last case and use the least remaining P. This works because in that case no single P accounts for u scales. In fact the same proof works whenever at most \(o(\sqrt{\log m})\) distinct powers above \(C m\) occur per point. The first repeated-power case still uses \(O(\log^2 m)\) groups by the bound on the global number. Retain the global bound on the number of powers throughout. Otherwise even one power per point can defeat the result. Take \(x_i=i\) for \(1\le i\le m\), \(P_i=2^{m^2+i}\) and \(U_i=\{P_i-B:B\text{ in (2)}\}\). For large m every pair sum plus any allowed g lies strictly between the larger power and its double. Under the global count alone one must allow the exceptional points which use \(\Omega(\sqrt{\log m})\) **different** powers above the interval scale.

## A physical criterion

Let each module have a spare and some actual label edges. As in [the shifted-power construction](shifted_spoke_windows.md), assume an individual fold to one apex gives a dyadic-free ordinary two-pole \(G_i\). Require a fixed ordinary comparison pole F, with extreme prices d,f, and the one-defect comparison
\[
       |G_i|+\big\lceil 3m^{1/3}/(d+1)\big\rceil |F|<N.
\]
A spare is reached from position \(x_i\) by a fixed private path of cost at most \(m^{1/6}\). For a dyadic B in (2), join the terminals of \(G_i\) by a chain of \(k=\lceil 3B/(d+1)\rceil\) copies of F with k+1 single connecting edges. No old terminal loses degree, all degrees are at least three, and the graph is simple. A forced dyadic P traverses the chain and a single terminal path in \(G_i\), because cycles confined to a copy or \(G_i\) are excluded and all connections are series. Unfold this last path to a **specific physical label**, and prepend the private access. Its price is \(P-t\) with
\[
              3B+1-m^{1/6}\le t\le k(f+1)+1=O_F(B).
\]
In particular for a module consisting of a genuine three-socket W (all degrees at least three except possibly three specified sites of degree at least two), use W itself with the spare and **one prescribed** other socket joined by the same chain. The unused socket can be bivalent. The one-defect test still applies, so after restoring the edge from the prescribed socket the cost is again \(P-t\), now subtracting one more from t. This does not require an individual fold for that operation.

A single F can be chosen once in a contrary sequence admitting at least one ordinary pole under the full one-defect comparisons at every finite order. For individual finite applications the size and comparison must be checked.

For (4), bound the maximum arm price including access by \(O(m)\), and suppose all ends are at a **single common label**. For \(i<j\) sufficiently separated suppose the two accessible bases have physical simple routes of **every** price g in the interval and parity in (3), with interiors disjoint from both selected arms and avoiding the label. The two arms must be disjoint except at the label, and meet the route only at their respective bases. These conditions are required only pairwise. Then a success in (3) is exactly one physical simple dyadic cycle. For two or any fixed number of permitted labels, split at each i by a most frequent label among the chosen scales and then by the majority bit as before. The proof needs only a fixed positive proportion of the scales per i. In particular the orientation of the individual fold is not prescribed. A second fixed division by side can be made to keep a label on the ordered path outside the intervening route.

In an optimal packing of h paths on m sites with these arms off the packing except at the two ends, an arm price never exceeds \(m/h+1\), by replacing the shortest path by the interior of the arm. In applying this fact require that the full h paths have been used, which is automatic if a nonempty new interior path is available. An interval system must still be on actual physical routes. Concatenating the h paths by formal edges gives no closing path claim.

This is a written projection-free argument for the stated geometry. It does not supply the interpolating routes, uniformly bounded access, a constant number of target choices for the whole family, or the price-to-span bound in a general sparse cut.

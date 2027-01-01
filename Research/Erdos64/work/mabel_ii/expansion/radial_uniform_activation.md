# Thin balls force a quadratic activation bill or thick spheres

1 January 2027 UTC. Using the [guarded all-scale estimate](radial_uniform_all.md) with its stated inputs gives quantitative versions of [Vivian 807](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-807.md), [808](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-808.md), [809](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-809.md) and [810](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-810.md). The new point is to count every delayed chain visited on one geodesic, and then to debit the actual last layer at every radius after activation. This works at any root and also when the thinness multiplier grows as a fixed small power. There is no hypothesis about the maximum degree.

## 1. Mixed-radius tail at almost every root

Take a connected simple dyadic-free graph W of order w, with z low sites and b original blocks including bridges. Use the one-defect comparison N and let
\[
        \rho=(1+z+b)/w+1/N,\qquad
        0<\delta<1/2,\quad p=\delta/(1-\delta),
\]
where \(\delta\) is at most the exponent of [the all-scale theorem (1)](radial_uniform_all.md#1-statement-and-order-convention). For m arbitrary disjoint paths of summed order S in W,
\[
                          S\ll w(\rho+m/w)^\delta .
\]
Indeed split at actual block changes, of which at most b occur across the family. Each such change needs a visited articulation, used once. Drop shared endpoints and bridges at cost \(O(m+b)\), and apply the theorem to the resulting disjoint paths in blocks. If \(\rho+m/w\ge1\) the assertion is trivial.

Suppose each of the paths has order at least L. Then \(m\le S/L\), so
\[
               S\ll w\{\rho^\delta+L^{-p}\}.                    \tag{1}
\]
If the second term in the parenthesis of the previous display dominates before taking the power, divide by \((S/w)^\delta\). The improvement from exponent \(\delta\) to p uses the observed S, rather than charging all w possible sites.

Write \(D=\max(1,\rho^{-(1-\delta)})\). For \(0\le a<p\), \(A\ge1\), the number of roots with **any** completed intrinsic radius \(t\ge R\ge2\) satisfying
\[
                 |B_t|\le A(t+1)\min(t+1,D)^a
\]
is
\[
                 O_a\big(Aw\{R^{a-p}+D^{a-p}\}\big).            \tag{2}
\]
Use the variable-radius selection of Pass 807. Choose one witnessed t per bad root. In decreasing t keep disjoint inner balls of radii \(\lfloor t/2\rfloor\), rejecting intersecting inner balls. Each rejected center lies in the corresponding selected **full** ball. Take one geodesic inside each selected inner ball of order \(x=\lfloor t/2\rfloor+1\). Summing the volume upper bounds on the full balls costs at most \(2^{1+a}A\sum x\min(x,D)^a\). These paths are disjoint. For dyadic L up to D, (1) bounds the mass above L by \(O(w L^{-p})\). The mass above D costs \(O(wD^{-p})\). Summing the dyadic budgets proves (2), also when \(R>D\).

In a 2-connected minimum of order \(n\le2N\) with at most one old low site, \(\rho=O(1/n)\) and every path has order \(O(n^{1-\delta})\) by the preceding one-path estimate. Therefore one may omit the clipping at D, with a constant adjustment. For any fixed \(a<p\) the bad fraction above R is \(O_a(A R^{a-p})\), uniformly over the entire radius range. Here and below we require the host to be 2-connected. An ordinary minimum that has a cutvertex would require applying the intrinsic statement to its genuine blocks.

## 2. Delay at one arbitrary root

Let H now be a 2-connected dyadic-free host of order \(n\le2N\) and with at most one low site. Fix \(A\ge1,\ 0\le s<\delta\). Suppose one root has a sufficiently large completed radius R with
\[
                          |B_R|\le A R^{1+s}.                  \tag{3}
\]
All thresholds in this result are independent of N. There exist radii \(R/4\le b\le R/2\), \(3R/4\le c\le7R/8\) and a family of \(h=O_A(R^s)\) genuine multi-block chains \(Q_i\subset B_b\) such that

* each has full open H stars and an actual exterior bypass in H, but no such bypass inside \(B_c\),
* the chains have mutually disjoint open interiors, meet only at shared ends, and are used in order on one root geodesic,
* for true extrema \(d_i,p_i\) and actual intervals \([a_i,b_i]\) of terminal prices, all \(E_i=b_i-2a_i>0\), and
\[
 \begin{split}
              \sum_i E_i&\ge c_0 R,\\
              \sum_i\big((a_i-d_i)+(p_i-b_i)\big)
                   &\ll_A R^{1+s-\delta}.
 \end{split}                                                   \tag{4}
\]
Here \(c_0>0\) can be fixed absolutely by increasing the starting R depending on A and s. The interval choices concatenate independently on the indicated geodesic with the other portions fixed. We make no such assertion for any set of bypasses.

Choose b,c by averaging so \(|S_b|+|S_c|\ll_A R^s\). In the induced W on \(B_b\), name those exposed sites, any old low site, and both ends of a geodesic of length b. There are \(O_A(R^s)\) names. Use [the genuine terminal forest](radial_uniform_all.md#7-true-layouts-and-universal-consequences) on W. Each clean region visited from end to end costs its actual minimum on this geodesic. Indeed a shorter traversal there could be substituted. The total frozen price, the total of largest individual block prices and the total losses in the actual intervals on the clean chains are
\[
              O_A\big(|W|^{1-\delta}R^{s\delta}\big)
                                      =O_A(R^{1+s-\delta})=o(R).
\]
The exponent calculation uses \(|W|\le A R^{1+s}\), \(|W|/N\le2\). Additional large blocks were made special. Drop single-block regions at this same cost. Every open vertex of the remaining chains has its full H star since no marked site is there. Each has an exterior bypass by 2-connectivity, as in [the return test](radial_uniform_all.md#6-returning-the-paths-to-g).

Call a chain active if it has an exterior bypass in \(B_c\). Its true maximum path together with that bypass is a simple cycle in \(B_c\). Take all the active maximum paths and drop their two endpoints so they are disjoint. They lie in actual blocks of \(B_c\). The low count there is \(O_A(R^s)\), so [all-scale paths](radial_uniform_all.md#1-statement-and-order-convention) bounds the sum of the active maxima by \(O_A(R^{1+s-\delta})\), also allowing the removed endpoints. No bound on the block count of either ball entered this calculation.

The remaining chains have summed minima at least \(b-o(R)\). By [the chain interval (2)](radial_uniform_all.md#2-a-chain-interval-with-one-block-of-error), their total positive reserve is at least a fixed positive multiple of \(b-o(R)\) less the foregoing one-block errors. Retain only positive chains. This proves (4). Every one of their exterior bypasses costs at least \(2(c+1-b)\) by the ordinary distance levels, and at least \(E_i+3\) by the integer gap of [the private-site bound](radial_uniform_hall.md#the-subfamily-gain). In particular one retained chain has signed excess \(\Omega_A(R^{1-s})\). For fixed linear thinness this gives the positive reserve and delayed return in one chain with total endpoint loss \(O_A(R^{1-\delta})\).

## 3. Activation costs volume or exposure

Take any actual subgraph X of H of order w containing the retained chains and exterior bypasses for a subfamily of total positive excess at least \(c_0 R/2\). Only inclusion of this subfamily is necessary. Let \(z_X\) count its sites below degree three. Then
\[
                 z_X\gtrsim R
                \qquad\hbox{or}\qquad
                 w\gtrsim_A R^{2-s}/\log(2R).                   \tag{5}
\]
Apply [the sharper common-forest estimate (5)](radial_uniform_all.md#optional-sharper-budget-at-every-order). Its proof uses the additional signed-section comparison there. Since \(w/N\le2\), its right side is \(O(z_X+\sqrt{w(1+h\log(2+w/h))})\). For \(w\ge R^{2-s}\) there is nothing to prove, and otherwise \(\log(2+w/h)\ll\log(2R)\). Use (4) and \(h\ll_A R^s\). In particular the whole host has
\[
                           n\gtrsim_A R^{2-s}/\log(2R).
\]
At \(s=0\) this is a quadratic cost up to a single logarithm at **any root exhibiting a thin ball**. The constants in (5) do not require an effective numerical value of the one-defect order.

There is a second written budget using only [the finite common-forest estimate (4)](radial_uniform_all.md#3-a-common-forest-with-a-load-cutoff), with a load cutoff just below N and (3) there obtained by the local signed comparison below N. Alternatively take \(L=\lfloor\sqrt{N/2}\rfloor\) and (3) from the squared-order metric ledger. These latter versions need the corresponding \(w/L\) term and give weaker exponents. The displayed (5) uses the sharper estimate.

### Once the reserves activate, failure of the volume bill gives actual radial growth

For each retained region use its first activation radius, meaning the least t with an actual exterior bypass inside \(B_t\). Let \(t_*\) be the first radius with cumulative activated excess at least \(c_0R/2\). This exists since H is connected and each chain has a bypass, and \(c<t_*\le\operatorname{ecc}(v)\). Activation is monotone. For every \(t\ge t_*\) while
\[
                            |B_t|<c_1 R^{2-s}/\log(2R),
\]
the actual sphere satisfies
\[
                                   |S_t|\ge c_2 R.              \tag{6}
\]
Use (5) in the induced ball, where the only possible new low sites are on its last sphere, and adjust fixed constants for the one old low site. Consequently the volume threshold is attained by radius
\[
                 \min\{\operatorname{ecc}(v),\
                          t_*+O_A(R^{1-s}/\log(2R))\}.
\]
This follows by adding the **distinct** last spheres, and using (5) on H at the final radius. A long shared path or a high-degree endpoint of many bypasses is counted just once in the activation host. Before activation no such sphere conclusion follows from this proof.

For a disjoint family of thin balls, possibly at different radii, one may use all the selected chains together. In a common activation host of order w with \(z_X\) low sites, if they all have genuine bypasses there then
\[
       \sum_i R_i\ll_A z_X+
                 \sqrt{w\big(1+(\sum_i R_i^s)\log(2+w)\big)} .
\]
The same chain and forest tests apply because the original balls were disjoint. Independently, [the unrestricted Hall allocation](radial_uniform_hall.md#2-the-actual-vertices) supplies \(\Omega(\sum_i R_i)\) distinct internal vertices outside all these open chains on **any** designated choices of their returns, since the count of chains is \(O_A(\sum_i R_i^s)\).

The estimates control activation and its aftermath. They give no upper bound on \(t_*\) short of the actual eccentricity and no proof that a particular large weak side must contain a ball satisfying (3). Thus they do not imply fixed-step doubling, ambient expansion for arbitrary subsets or an absolute vertex ceiling.

# A short-return cover despite many defects in the current host

2 January 2027 UTC. The [sparse cyclic cover](expander_cycle_cover.md) can be installed in a genuine parent block with many inherited defects. A basis of its entire cycle space need not fit the desired price. First count the interfaces of the short-generator classes. A ball unable to grow can then be charged to its own bivalent vertices.

## 1. Statement

Assume the [guarded path and quotient inputs](radial_uniform_turn.md#1-parameters-and-statement). Use \(0<\delta\le1/4,\ q=1+1/(1-\delta),\ L=2-1/q\). Take X simple, 2-connected and dyadic-free of order \(m\le2N\), with \(z\le\sqrt m\) sites below degree three. Put
\[
            R=\lceil m^{1/2-\delta/16}\rceil,\qquad
            H=m^{1/2+\delta/40}.
\]
There are
\[
                    O\big(z+m^{1/2-\delta/40}\big)             \tag{1}
\]
actual edges, with endpoint set Y, such that **every other edge** belongs to a simple cycle of length at most R with one of the selected edges. Consequently for any \(Y'\supseteq Y\), every edge meeting \(X-Y'\) occurs in a proper passage between two different vertices of \(Y'\) of length at most R. Delete the selected edge on its witnessing cycle and split at the visits to \(Y'\). Neither a degree bound nor any private packing theorem is used in this statement.

## 2. The interfaces

Write \(\tau_D\) for the codimension of the D-short simple cycles. Use the unpartitioned estimate from [the damaged frontier proof](expander_front_rank.md#6-localizing-in-a-host-with-its-own-damage),
\[
                 \tau_D \ll
                  z\ln(2m)/D +mD^{-q}\ln^{2q-1}(2m).          \tag{2}
\]
Indeed choose a minimum connected representative for the quotient, injective on its own cycle space. Its cyclic edges have girth above D. The [rank-girth estimate](expander_sparse_prices.md#2-girth-in-terms-of-rank) and [connected support bound](expander_quotient_support.md#1-the-support-bound) give (2), using \(\tau_D=O(m)\) by sparsity.

Take \(D_0=\lfloor R/10000\rfloor\). Partition the edges by overlap on simple cycles of length at most \(D_0\), including singleton edges. Each incidence of a class at a site shared with another class gives a parity coordinate nonzero by 2-connectivity and vanishing on the short span. As in [the contact estimate](expander_basis_moment.md#3-occurrences-at-shared-sites), a representative for the quotient needs an actual cyclic edge at each such incidence, counting at most two incidences per edge. Thus if more than one class exists, the number of classes is at most
\[
                O\big(z+m^{1/q}(\tau_{D_0}\ln(2m))^{1-1/q}\big).
\]
Every class has at least one such incidence by connectedness. At zero rank there is just one class. By (2), \(\tau_{D_0}\ll m^{\delta/16}\ln^{2q-1}(2m)\) since \(1/q<1/2-\delta/16\). The last display is \(O(z+m^{1/2-\delta/8})\) by \(1/2-1/q\ge\delta/4\), absorbing the logarithms. These arguments count all shared incidences even when many occur at one physical site.

## 3. Disjoint small balls and their actual damage

Use the [physical edge metric](cycle_neighborhood.md#2-the-short-cycle-separating-the-two-sides). Take a maximal collection of centers at mutual distance greater than \(2r\) where \(r=\lfloor R/10\rfloor\). Their closed r-balls are disjoint and their \(2r\)-balls cover every edge. A center whose entire short class is in its r-ball can be charged once to that class. For every other center e, move toward a class member outside the ball in steps of at most \(D_0\). At the first distance crossing of \(r/4\) take a cycle through e of length between \(r/4\) and \(r/4+D_0\). This is the seed for that center.

Put
\[
              d=\lfloor r/4\rfloor,\quad a_0=(1-\delta)/\delta,
              \quad s=H/d,\qquad b_* = d/s^{a_0}.
\]
Here \(s=O(m^{7\delta/80})\), so
\[
           b_*\gtrsim m^{1/2-\delta/16-7/80}
                         \gtrsim m^{3/8} .                      \tag{3}
\]
Call an r-ball expensive if at least \(c b_*\) X-low sites are incident to its edges, for small fixed c chosen below. Each X-low site has degree two, so at worst two disjoint balls pay it. Thus only \(O(z/b_*)\) centers are expensive. For cheap balls every subgraph without isolated sites using only edges in the ball has fewer than \(c b_*\) original low sites.

We claim that each cheap ball with a seed contains \(\Omega(H)\) edges. Start with that seed and grow by adjoining all cycles through price
\[
            D=\left\lceil K (m/b_*)^{1/q}\ln^L(2m)\right\rceil
\]
sharing an edge with the current graph P. Write v for its order and b for its sites missing an X incidence. While \(v\le H=sd\), by [the uniform path test](radial_uniform_all.md#1-statement-and-order-convention) on P, applied to the original seed inside a nonbridge block,
\[
                    d\ll v^{1-\delta}(b+c b_*+1)^\delta .
\]
Thus \(b\ge c' b_*\) at small enough c and large m. By (2) the ambient \(\tau_D\le c'b_*/8\) for K sufficiently large. The first term in (2) divided by \(b_*\) tends to zero: \(D b_*\gtrsim m^{1/q}b_*^{1-1/q}\gtrsim m^{3/8+5/(8q)}\), with exponent above \(1/2\). The second term uses \(Lq=2q-1\).

The [frontier rank test](expander_front_rank.md#1-lower-bound-for-any-edge-wave) therefore adds \(\Omega(b_*)\) edges at each step. In \(O(H/b_*)\) steps the order must exceed H by hereditary sparsity. All the reached edges still lie in the r-ball. Indeed by subadditivity of the metric their distances to the center are at most the seed cost plus the sum of the thresholds. For the latter,
\[
                   (H/b_*)D
               \ll m^{7/80+5/(8q)}\ln^L(2m)
               \le m^{2/5}\ln^L(2m)=o(r).
\]
Here \(H/b_*=s^{1+a_0}=O(m^{7/80})\). Induction verifies the ball restriction even at the last step. Thus all remaining centers cost \(O(m/H)\) in number. Together with §2 and the expensive centers this gives (1). The covering property follows straight from the \(2r\)-balls. No simultaneous activation of several different centers was needed.

## 4. One heritage step at every scale

Use the hypotheses and alternative (1) of [the nested extraction](nested_lower.md#1-physical-statement-and-the-returned-alternative). Choose
\[
       1/2<a\le1/2+\delta/40,\qquad
       0<\gamma< 2a-1,\qquad
       1/2<\nu<\mu<t=(a-\gamma)/(1-\gamma).
\]
In particular one can use \(a=1-1/(2+\eta)\) from the terminal-majority input. In the absence of the lower certificate (1) there, we can require all the same retained children and mass guarantees with the following extra condition. At a parent of order m every retained child K of order v, with mark set B of size b, has
\[
 \begin{gathered}
     \text{every edge of K meeting } K-B
       \text{ lies on a proper passage in K between two distinct B sites}\\
            \text{of length at most }R=\lceil m^{1/2-\delta/16}\rceil ,
                  \qquad Rb/v\le 2m^{-(\nu-1/2+\delta/16)} .    \tag{4}
 \end{gathered}
\]
This is at the scale of each **own parent**, not the original order. The cap is less than the child order by a fixed power.

At a parent call the inherited list has size at most \(m^{1-a}\) as before. Apply §§1–3 on the actual induced parent, with at most this many low sites. Before any refinement append Y from §1 to the marked list, obtaining a starting count at most \(C m^{1-a}\) for one fixed C by (1). No descendant was assumed 2-connected after the removal of Y; in fact no such removal occurs here.

For the charge calculation put \(\rho=1-\gamma,\ T=\lfloor m^\mu\rfloor\), with a fixed weight exponent \(0<\epsilon<\gamma\) from [the refinement](full_mass_lower.md#2-refinement-with-exposure-paid-on-every-appearance). The initial cost is at most
\[
           O(C m^{1-a}(m/T)^\epsilon)
                 \ll m^{1-(a-\gamma)} T^{-\gamma}.
\]
Thus the [single-step proof](nested_lower.md#2-one-refinement-from-the-parent-itself) gives the same total leaf mark estimate
\(O(m^{1-\mu-\omega})\), \(\omega=\rho(t-\mu)>0\), changing only its absolute multiplicative constant. All new occurrences are charged and the marks stay permanent. In the central-block and small-leaf cases respectively the **actual child mark count**, now including the new charges, is still at most \(C'\alpha(K)v\) by that proof. Discard \(b/v>m^{-\nu}\) as before. A residual \(b>v^{1-a}\) itself supplies the expansion certificate, since \(\alpha(K)\ge b/(C'v)\) and actual low count is at most b. Thus the next parent starts with coefficient one, before adding its **own** covering list.

For completeness, over all calls in \(l\le m<2l\) the parents are incomparable and the sum of their orders is at most \(2n\), using the reset *before* adding Y. The sum of the new lists there is \(O(n l^{-a})\); it was already included in \(O(n l^{-\mu-\omega})\) for leaf marks because \(\mu+\omega=a-\gamma(1-\mu)<a\). The bounds for the discarded small leaves, high mark ratios and joint occurrences are unchanged by [the common-band calculation](nested_lower.md#3-all-levels-of-the-loss-estimate). The entire loss therefore still sums to \(O(n M^{-\xi})\) through the first child order below M with \(\xi\) from that calculation. This verification uses the original order minimum only on the pooled strict-order leaves, never as a fresh minimality assumption on the parent.

Every unmarked site of K has all its true incidences in K. Starting from an edge meeting \(K-B\), use its covering path between the parent Y sites. Follow both directions until the first hits of B. They must occur: the path cannot leave K through an unmarked site, and a Y site in K is itself marked there. Simplicity gives distinct first hits, and the intervening segment is the asserted proper B passage. The final inequality in (4) is just \(b/v\le m^{-\nu}\).

## 5. One global set of short paths through the hierarchy

The following strengthens (4). There is one set D of original physical vertices, with
\[
                        |D|=O(n M^{-\chi})
\]
for some \(\chi>0\), such that the following holds for every vertex outside D. It survives privately at every level through the first child below M. At **every** retained parent-child step \((m,K)\) there is a path Q on at most R edges lying in K and wholly inside D, and the vertex is on a Q-ear in K of price at most
\[
              C m^{1/2-\delta/16}\ln(2m),               \tag{5}
\]
In fact all its incident edges have this property, each with its own Q and ear. Q joins two child marks and is a proper passage between marks. Each ear has distinct Q ends, though it may have further visits to D off Q.

To verify the assertion with no loss of demands, use the following sparse analogue of [the marked-pair forest](expander_cycle_cover.md#5-a-linear-list-of-marked-pairs-inside-each-retained-block). For a child K with b marks, choose a witnessing path from (4) for **every** edge meeting an unmarked site. Make a simple graph on the marks with these endpoint pairs. Select a subgraph by scanning its edges and keeping the current one when the ends do not yet have distance at most \(2l-1\), with
\[
                           l=\lceil\ln(2b)\rceil .
\]
Every pair is at distance at most \(2l-1\) in the final subgraph. No cycle of length at most \(2l\) occurs, by testing its last edge. It has \(O(b)\) edges: otherwise remove vertices of degree at most four until a minimum-degree-five subgraph remains. Breadth-first growth from any vertex to distance l would then give more than b different sites by the girth bound. The assertion includes the trivial graphs on at most two labels.

Take **one** original path Q per kept pair, choosing it among the witnesses that supplied the pair. Each such Q has at most R edges. Their total sites per parent are
\[
                 O(R m^{1-\mu})=O(m^{1-(\mu-1/2+\delta/16)}),
\]
using the total child-mark count, without a factor for repetitions of a high-degree vertex. In the parent order bands of §4 this sums to \(O(n M^{-(\mu-1/2+\delta/16)})\). Include all their vertices in D, together with the exceptional vertices paid in the hierarchy. This proves the size assertion, taking \(\chi=\min(\xi,\mu-1/2+\delta/16)\).

For a demand edge f with at least one end outside D, start with its original proper passage. Between the two ends of that passage take a route of at most \(2l-1\) steps in the selected subgraph of the marks. Use the union of the original demand path and the chosen Q at each step. The [projection on the block containing f](expander_cycle_cover.md#5-a-linear-list-of-marked-pairs-inside-each-retained-block) gives a simple path through f between two consecutive labels on this route, costing at most \(2lR\). Both ends are on the chosen Q for that step. The edge f itself cannot belong to Q. Take the segment containing f between consecutive Q visits. This is the required ear at price (5). It lies on a simple physical cycle with the intervening portion of Q.

In particular the claim does not lose any fraction of the demands at this logarithmic stretch. The paths selected at different depths may intersect. The summable charge is for original physical vertices visited by the selected paths, not all vertices of their return ears.

## 6. At most a fixed number of intermediate marks

The same conclusion is possible with price \(O_\delta(R)\) and a fixed cap on the number of intermediate mark visits on each reassigned path. In the greedy construction take a fixed integer \(l>16/\delta\). The selected graph has \(O(b^{1+1/l})\) edges: otherwise a minimum-degree subgraph at degree above \(2b^{1/l}\) survives pruning, which is impossible by the first l breadth-first generations at girth above \(2l\). As \(b\le m\) the number of sites charged per parent now costs
\[
                          O(m^{1-\mu+1/2-\delta/16+1/l}).
\]
The loss exponent is still positive since \(1/l<\delta/16\) and \(\mu>1/2\). Sum over the same bands and decrease \(\chi\) if needed. The demand argument uses at most \(2l-1\) steps, with only their own \(2l\) or fewer actual labels available on the union of all chosen proper paths. The stated price and visit cap follow.

## 7. Checks

Run `python -B expander_cover_checks.py` with NetworkX. The [script](expander_cover_checks.py) checks 401 actual cyclic covers, 4,451 metric product entries, 45,377 assignments through a physical block including 5,190 changed pairs, 15,505 simple return ears, and 3,000 exact rational parameter tests. [Receipt](expander_cover_checks.txt). It includes both [the complete product construction](expander_paired_cores.md) and [the demand forest](expander_cycle_cover.md). These finite controls test the metric, assignment and exponent calculations separately from the analytic growth assumptions.

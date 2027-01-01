# Finite-test expansion through seven fifteenths

1 January 2027 UTC. We close the remaining visit and incidence costs in [the larger-class argument](expander_rich_circumference.md). The key extra step is to distinguish classes with short circulation from ones providing a choice through any edge. Only the former need high incidence girth. The latter are handled in [the two window tests for repeated visits](expander_large_visits.md). This argument still leaves a gap to a contradiction on vertex order.

## 1. Result and parameters

Let N be a numerical comparison cutoff, possibly infinite, below which no nonempty simple dyadic-free graph of minimum degree at least two and at most one bivalent exists. The comparisons at individual orders are strict. Let X be simple and dyadic-free of order \(2\le u\le2N\) and let d count its vertices of degree below three. Then for each fixed \(0<a<7/15\),
\[
                           \alpha(X)\le C_a(d/u+u^{-a}).         \tag{1}
\]
Here \(\alpha\) denotes vertex expansion. In particular at either genuine minimum the upper bound is \(o(n^{-a})\) for fixed \(a<7/15\) by applying the estimate at a slightly larger exponent, with n denoting the order in question. The conclusion for full-star regions and partitions in [the previous transfer](expander_finite_test_rate.md#4-full-star-consequence-without-block-escape) applies. The constants in (1) are uniform in the cutoff under the [single-bin inputs](expander_armed_only.md#2-which-price-results-are-actually-used) and the [listed activation inputs](expander_finite_test_rate.md#5-inputs-and-scope). Their numerical values have not been extracted. No stronger uniform bound on ordinary multiplicative margin, all-scale path length, physical circumference or signed excess is needed.

Take \(a=1/(2+\gamma)\) for
\[
             1/7<\rho<\theta<\gamma<1/6 .
\]
These exponents suffice by weakening. Use the [same geometric trials](expander_two_prices.md#1-parameters-and-new-request) with \(t\gtrsim u^{1/4}\), \(k=u/t\gtrsim t^{1+\gamma}\), \(L=\lceil\log_2(2u)\rceil\), at most \(t^\theta L^{10}\) previously occupied exterior labels Y and d of order \(O(k)\). We need a signed request in every current trial with
\[
      2\rho\le y\le (1-\rho)/2,\quad x=y-\rho,\quad
                 A=t^x,\quad B=t^y,\quad \Gamma=B/A .
\]
As in [the weighted activation](expander_two_prices.md#8-a-variable-signed-cost-still-pays-for-one-geometric-step), the request is for a price in \([a' A,B]\) using at most \(C a' L\) signed available terms, for any positive integer \(a'\le\Gamma\), C a sufficiently large absolute constant. Declare failure and work at these prices. In particular (i) every nonempty positive arithmetic test with a bounded number of true cycle prices or individual doubled prices avoids \([A,B]\), and (ii) after paying n additional doubled heavy prices a test in this range must have price below \(A(1+n)\). The latter conclusion at \(n+1>\Gamma\) is automatic. A base of \(O(L)\) cycle prices and n doubled heavy prices costs \(O((1+n)L)\) terms by the [theta and ordinary cycle identities](stable_palette.md#2-costs-for-actual-physical-cycles), using the cycle cutoff \(tL^{22}\).

Choose
\[
 \begin{split}
             &0<\mu<\nu<\rho,\qquad 0<\delta<\rho-\nu,\qquad
                  \rho<\lambda<2\rho,\\
             &\lambda+\mu>1-2y,\qquad 2y+2\rho+\mu>1 .
 \end{split}                                                     \tag{2}
\]
Such choices follow by taking \(\mu\) near \(\rho\) and \(\lambda\) near \(2\rho\), since \(7\rho>1\). Write \(\ell=\lceil t^\lambda\rceil\), \(s=\lceil t^\nu\rceil\).

## 2. Preparing the projected graph

Use the projection of [the two-skeleton construction](expander_two_prices.md#3-a-second-skeleton-retaining-the-old-paths), with the following specific adjustments.

1. The number m of old heavy links is \(O(k t^{1-2y+\zeta})\) for small fixed \(\zeta<\lambda+\mu-(1-2y)\), by [the original count](expander_five_elevenths.md#2-counting-links-when-a-signed-range-is-absent). Before repruning, include in the old anchor exclusion the poles of all links of minimum price above \(t^{1/2+\xi}\) for small fixed \(\xi>0\), with \(\lambda+1/2+\xi<1\). Their count is \(o(k)\) by [the high-price test](long_links.md#1-the-packing-result) applied to just those links. Their retained prices would be far above B, so the same doubled-difference contradiction applies. Keep also the ordinary old marked and label exclusions.
2. Use the old costly threshold \(t^{1-\mu}\) for open order. Perform the [greedy disjoint chain test](expander_two_prices.md#2-excluding-short-routes-with-many-good-links) at \(\lfloor\ell/2\rfloor\) good steps, allowing light bill \(A\ell L^{100}\) instead of B. This still costs \(o(\ell B)\) on each chain. The order remains \(O(\ell t^{1-\mu})\) per chain aside from the common Y, since \(x<1-\mu\). A list of \(\lceil t^{\theta+\sigma}\rceil\) such paths for sufficiently small fixed positive \(\sigma\) costs \(o(k)\) anchors, since \(x+\lambda<y+\rho<1\). The arming bin exponent can still be taken between \(\max(x,1-\mu-y)\) and \(y+\lambda\) by (2). Thus a maximal such list leaves no qualifying old path and its anchors are included in the preliminary exclusion. The comparison and genuine partial-visit tests here require no change in order.
3. Reprune once, obtaining the actual new graph and skeleton \(T'\). In each new link f keep a shortest path in \(H_f\) at **old** prices as in [the projection](expander_two_prices.md#3-a-second-skeleton-retaining-the-old-paths), which lifts all simultaneous choices in the original trial. Keep the red count there, including exceptional edges. The count \(m/\ell=O(k t^\mu)\) follows from (2). Use now [the stronger edge bound](expander_local_ears.md#6-a-stronger-blue-edge-cutoff) with \(L^{50}\) in place of \(L^{10}\) in its threshold. It costs \(O(k t^\mu)\) additional red edges, by (2), because \(A\ell L=o(B\Gamma/L^{50})\). Thus every remaining blue edge has old light price w and old good count r with
\[
      2w<A(1+r),\quad r<\Gamma/L^{50},\qquad 1\le p=w+A r\le B/L^{40}
\]
eventually. Every retained nonexceptional red edge has **actual new** through minimum \(>B/2\). Red edges added by this bound have projected price at least \(B/4\), hence above \(B/2\) by the individual price test. The total red count is \(O(k t^\mu)\). Write \(S=B/L^{16}\) below.

All simple blue cycles of auxiliary price \(p\le100T_*\), with
\[
                           T_*=A\ell L^{50},
\]
are genuine eligible prices. They lift at old minima to simple cycles in the original trial. Each individual lift costs at most
\[
                     100T_*+100\ell L^{50}t^{1/2+\xi}=o(t)
\]
by the first exclusion. Their relevant doubled heavy prices are available separately. Thus the two arithmetic tests of [the visit lemma §1](expander_large_visits.md#1-data-and-goal) hold with \(T=T_*\). In particular if \(p\le B/2\), the doubled light price is at most B and is obtained by subtracting the heavy prices from twice the cycle price. Also any simple blue path with price at most \(A\ell L^{100}\) has fewer than \(\lfloor\ell/2\rfloor\) good steps, by its old subdivision and the greedy test. These are exactly the assumptions for the [rich-class circumference proof](expander_rich_circumference.md#1-data). Consequently every S-class has auxiliary circumference at most \(T_*=o(k)\), with \(S=o(T_*)\). Here S-classes are defined by chains of cycles of p-price at most S overlapping on whole edges, as in that proof.

## 3. Grouping only the small classes

The [rank via a small metric net](expander_rich_rank.md) gives \(O(k t^\mu)\) incidences in all for these S-classes, including the red singleton centers. To recall the volume comparison, put \(S_0=B/L^{25}\) and \(q=\lfloor S_0/(A L^5)\rfloor\). If there were \(k t^\mu\) disjoint blue paths of p-price at most \(S_0\) and charge at least q, their old subdivision would have aggregate order at most u, distance at least \(c k t^\mu q B\), and negligible light and old mark bill. The bin exponent between \(\max(x,1-\mu-y-\rho)\) and \(y+\rho\) exists by (2). Thus the aggregate contradiction applies at \(q\ge\Gamma/(2L^{30})\), giving the required packing count there.

Call an S-class small for diameter grouping if its auxiliary circumference is at most \(D=A t^\delta\), using its price for a singleton. Retain just the small class centers and their incidences with shared sites. This incidence graph has girth greater than \(2S/D\). Indeed a cycle through at most \(S/D\) centers would give an even edge set by joining the two indicated contacts in each class along a path of price at most D. The total price is at most S. Every simple cycle in an edge decomposition is then confined to one S-class, impossible since the indicated two sites in each class have odd degree in its restriction of the edge set. This parity argument concerns an auxiliary incidence obstruction. It is not a test for a dyadic physical cycle.

As \(\nu+\delta<\rho\), partition the small incidence graph into groups of diameter at most \(2s\), charging actual site endpoints of
\[
                         O(k t^\mu L/s)=o(k)
\]
crossing incidences by the [ball argument](expander_five_elevenths.md#3-a-light-forest-inside-small-diameter-incidence-groups). Isolated centers are allowed. The subgraph of each group consists of its entire small classes. Even after restoring all their contact sites it is a tree of classes, since an extra contact between two centers in the group would give a cycle in the small incidence graph of length at most \(2s+2\). Thus its auxiliary diameter is \(O(D s)=o(S)\) and its circumference at most D. In particular no rich class was split and no diameter control is required on any group containing several rich classes.

Remove temporarily the charged endpoints, the exceptional new anchors, and the two poles of every exceptional red edge as in [the two-price search](expander_two_prices.md#6-a-cycle-in-the-second-skeleton). These exclusions cost \(o(k)\) sites. The long cycle from a fresh pruning projects onto a genuine simple \(T'\) cycle with at least \(c_0 k\) edges, for fixed \(c_0>0\). Every small run stays in a single group, since a switch between classes at an uncut site uses two uncut incidences. Also \(k/(B^2L^{100})\to\infty\) by \(2y\le1-\rho\). Apply [the repeated-visit result](expander_large_visits.md) with \(c_0 k\) as its length lower bound. We obtain one actual simple cycle in \(T'\), retaining the same nonexceptional red links, with
\[
               J=j+r\gtrsim k/(B^2 L^{100}),\qquad w=o(BJ).    \tag{3}
\]
Here j counts red steps and r counts projected old heavy steps in the blue portions. Only the initial search avoided the new anchor exclusion. Replacements may use all the blue classes of \(T'\) since the real red steps never change. Every old heavy edge on a replacement still avoids all the **old** preliminary exclusions by the definition of the projected graphs.

## 4. Final arming comparison and ladder

Use the mixed lift of [the two-price proof §7](expander_two_prices.md#7-returning-to-real-links). Every retained red step uses its actual new link, and each blue step uses the indicated path of old links at original prices. With the mixed open-part disjointness checked there, the J heavy parts are genuine private regions in series. All ordinary, marked and reached-site exceptions have the same order controls as in that proof. The aggregate minimum heavy price is at least \(BJ/2\). Drop a cheapest heavy visit and use the physical chain after restoring only the original incidences to Y. Its distance \(D'\) after deleting Y and order w' satisfy
\[
              D'\gtrsim k/(B L^{100})\gtrsim t^{1+\gamma-y}/L^{100},
              \qquad w'=O(D' t^{1-y})
\]
since \(J\to\infty\) and (3) pays a negligible light bill. The low bill before deletion is \(o(D')\). The actual subgraph has \(w'\le u\le2N\). Choose a bin exponent b with
\[
                         1-y<b<1+\gamma-y-\theta .
\]
As \(x<y<1/2\), this exceeds x. For a sufficiently small fixed \(\epsilon>0\), \(H=\lceil t^b\rceil\) satisfies \(w'H^{\epsilon/20}=o(D'H)\) and \((1+|Y|)H^\epsilon L^{1000}=o(D'/H)\). The [armed-bin test and partial-link extensions](expander_chain_scale.md#4-partial-link-visits-suffice) now give the contradiction, retaining the aggregate comparisons with one-defect threshold N exactly as in that argument. This proves the request in the middle range.

For \(y<2\rho\) the [quadratic light-diameter proof](expander_chain_scale.md#2-selecting-the-heavy-parts) applies, since \(2x<y,\ 3x<2y,\ 3x<1+\gamma,\ 4x<1+y\). For \((1-\rho)/2<y\le1/2\) use [the first incidence grouping](expander_five_elevenths.md) since \(x<3y-1\). For \(y>1/2\) use [the full high-price test](four_ninths.md#2-a-gap-with-upper-exponent-greater-than-one-half). Use the same bounded positive request for the initial grid. In the variable-cost signed batches of [the activation ladder](expander_two_prices.md#8-a-variable-signed-cost-still-pays-for-one-geometric-step), the last unused dyadic classes of costs have total \(O(\Gamma)\) before the logarithms, because we explicitly require \(a'\le\Gamma\). This is at most \(B_{\rm next}/A\), where \(B_{\rm next}\ge B\) is the next target. We do not sum the unused costs up to \(\ell>\Gamma\). With \(y_1=\theta,\ x_i=y_i-\rho,\ y_{i+1}=\theta+x_i\) until \(x_i+\theta>1\), choosing parameters avoiding exact equality, all scale budgets are \(O(t^\theta L^2)\). The unchanged [physical activation and low-site transfer](expander_finite_test_rate.md#3-installing-the-test-and-paying-low-sites) applies by \(t^{1+\theta}L^{43}=o(k)\). This proves (1), since \(1/(2+1/7)=7/15\).

## 5. Dependency boundary

The argument uses [the old local-ear coverage](expander_local_ears.md) to ensure that all remaining blue edges are individually much smaller than the S-class cutoff. The [circumference bound](expander_rich_circumference.md) supplies short closures even after a large displacement in a former passage. The [metric-net rank](expander_rich_rank.md) pays for the preliminary cut, which involves only small classes. The [new minimum route calculation](expander_large_visits.md) never uses the incidence girth of the entire S-class graph. For a further gain, the obstruction in these parameters is \(2y+2\rho+\mu>1\) in testing many separate short rich paths or new links, together with \(\mu<\rho,\ y\ge2\rho\) at the bottom of the middle range. These conditions do not assert a geometric obstruction for an actual minimum.

## 6. Finite controls

Run `python -B expander_visit_checks.py` with NetworkX. The [control script](expander_visit_checks.py) independently minimizes simultaneous passages on 918 small prescriptions including 118 repeated classes, checks actual interval closures and interference in 1,000 three-passage constructions, and verifies 6,039 parameter choices by exact fractions. [Receipt](expander_visit_checks.txt). These small fixtures test local shortcut and contact implications, without assuming the full numerical scale hypotheses or testing the original one-defect inputs.

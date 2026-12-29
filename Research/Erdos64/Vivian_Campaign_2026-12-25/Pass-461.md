# Pass 461 — Extremal-gap price trapping and aggregate exit rank in the corridor

29 December 2026 UTC. **Written extension of the extremal-gap normalization and a scale-free rank lower bound for the new corridor construction.** Mabel's new work at [8d38c4b](https://github.com/EvanDashRust/Conjecture-Killers/commit/8d38c4bd0281459ecd28fb18fffa16055707f4d5) gives [extremal collapse](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/gap_collapse.md), [finite strips](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/finite_strips.md), [conditional corridor conversion](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/corridor_conversion.md) and an [extremal repeated-exit exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/extremal_exit_interval.md) with arbitrary slack. Her remaining corridor premise is a source of short rungs at the scale of the individual untraversed bands, not merely at scale p. We give a new simultaneous lower bound on the rank of exits from those bands, even when their widths have unbounded ratios. We do not yet show that the exits can all be turned into the required short rungs.

## 1. The extremal inheritance rule for a whole product of menus

Use the extremal class in Mabel's gap collapse: finite simple 2-connected dyadic-free physical graphs of order at most N, with actual terminal maximum \(p\to\infty\), \(o(p)\) bivalent sites. Let \(\rho>0\) be the supremum of the normalized limiting consecutive additive gaps in this class. Select a sequence with consecutive prices \(a<b\), \(g=b-a=\rho p+o(p)\), and P of length b. Write \(\sigma=p-b\).

We will use the [extremal terminal-chain observation](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/extremal_exit_interval.md#extremal-normalization). For any actual connected support of order at most N in the same host, with \(o(p)\) sites of degree below three, each nonbridge on its terminal chain has \(o(p)\) bivalents. Indeed every internal bivalent which was not already deficient is paid by a separate hanging component containing a deficient site, by the smaller-order comparison. Thus, if the true terminal maximum of that block is at most \((1-\epsilon)p\) for some fixed \(\epsilon>0\), its internal consecutive gaps have maximum at most
\[
                         (1-\epsilon)\rho p+o(p).
\]
This holds uniformly over the supports under a common \(o(p)\) bound on total degree-loss sites, by choosing a contrary sequence and normalizing by the block maximum if it is a positive fraction of p. For blocks of maximum \(o(p)\) it holds immediately. A series sum cannot have a gap exceeding the greatest constituent gap: starting at any representation of a nonmaximal price, raise one nonmaximal coordinate to its next choice. In particular an actual connected support of maximum at most \((1-\epsilon)p\) obeys the same gap upper bound. The support may have cut vertices; a bridge is a fixed unit, not a variable price.

Now suppose a real terminal path template allows a list of independent connected physical support menus to be substituted in it, possibly with a growing number of terms. The independence condition is physical: all choices in the resulting additive menu give simple terminal paths of the original graph. Suppose every support has \(o(p)\) deficient sites uniformly. Let the fixed outside unit cost be T, and set
\[
                     {\cal A}=T+\sum_i A_i .
\]
If this menu contains a price at most a and a price at least b, it has a consecutive step of at least g. Hence some support has a nonbridge block whose maximum is \(p-o(p)\); otherwise the preceding strict gap bound obstructs the step. Its order and bivalent count are those of the actual block, not of a glued graph. All other independent support maxima, as well as the fixed cost T, then total \(o(p)\), since all maxima can be realized simultaneously and their sum cannot exceed p.

In particular, in any replacement system with each support maximum at most \((1-\epsilon)p\), **the entire product menu is confined to one side of the extremal gap**. One low choice traps all choices below or at a; one high choice traps all choices at or above b. The number of supports is immaterial, since the sum of independent finite menus has maximum successive step no larger than the largest constituent step. This is a product statement, not merely the test of varying each support once while the others stay fixed.

### Two actual templates

Suppose two genuine terminal path templates share such independent support menus, with fixed costs \(T_{\rm low}\) and \(T_{\rm high}\). Write \(d=\sum_i\min A_i\), \(u=\sum_i\max A_i\), and assume one realizes a low length and the other a high length. If no support contains an almost-full-p block, then
\[
                  T_{\rm low}+u\le a,\qquad
                  T_{\rm high}+d\ge b,\qquad
                  u-d\le T_{\rm high}-T_{\rm low}-g.          \tag{1}
\]
In particular two templates of length \(a-o(p)\) and \(b+o(p)\), using identical actual price choices on their shared pieces, constrain the **sum of all their support widths** to \(o(p)\). This applies to a growing number of independent microscopic sections; it is stronger than selecting just one narrow section by counting against p. It does not apply to overlapping supports, nor to a large high-degree hub omitted in a way that leaves linearly many low sites in a support. In the latter case the gap inheritance hypothesis must be restored or a different argument used.

### Strengthened stability under sparse edge deletion

Delete any \(o(p)\) edges off P. The short-route persistence theorem used in [gap collapse](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/short_route_coverage.md) ensures a low route remains, because P survives. Write \(a'\) for the highest remaining low price and \(p'\) for the new terminal maximum. The residual connected gap ends at b and has width \(b-a'\ge g\). The terminal-chain argument gives a block of maximum \(p-o(p)\), hence \(p'=p-o(p)\), and gives
\[
                              a'=a-o(p).                       \tag{2}
\]
Indeed if \(a-a'\) were a positive fraction of p the residual gap would contradict the extremal ratio. Thus sparse deletions preserve a **near-uppermost low route**, not just an unspecified short path. The path may change completely; this does not imply a near-a route through any prescribed long subpath.

### Application to private spare menus

The successful spare components of [Pass 460](Pass-460.md) have leaf ends and otherwise all degrees full, actual through menu \(L_i\), extrema \(d_i,b_i\), no interval surplus at least one, and genuine private lifted choices. Assume the original starts are in a macroscopic-gap interval, old prefixes have uniformly sublinear prices, and the receiving vertex \(w_i\) is on P. When it is exterior to the starts' interval by a fixed positive margin, (4) of that pass and \(b_i\le p\) imply an actual short ear from \(x_i\) to \(w_i\) by choosing its minimum. It is therefore a shortcut giving a low terminal route. If the two contacts leave at least \(\epsilon p\) edges of P outside their span, then \(b_i\le p-\epsilon p\) by substitution. Extremal price trapping forces
\[
                           t_i+b_i\le |x_i-w_i|-g.             \tag{3}
\]
In contrast to the high-spectrum slack argument, this holds even when \(p-b\) is linear. It controls the **whole actual spare menu**, including the power-price offer, not just its minimum.

If \(w_i\ne y\) is itself on P, the one edge \(yc_i\) plus each spare passage forms a proper P-ear between y and \(w_i\), missing the rest of P. If their normalized separation is positive and leaves at least \(\epsilon p\) edges of P outside the span, the same comparison gives
\[
                              1+b_i\le |y-w_i|-g.              \tag{4}
\]
Here the minimum spare price is \(o(p)\), so it is indeed a shortening in that test. In particular such distinct hubs must be separated by at least \(g\), and if their separation is \(g+o(p)\), the **entire spare menu** is sublinear-price. These tests are not valid for \(w_i=y\), which would give a cycle instead of a proper ear. They are also not asserted for spans approaching all of P. This is a new bound on the two-hub branch for an *available* successful bank; it does not establish Pass 458's bank at higher slack.

## 2. A short exterior closure pays for arbitrary local detour ratios

We next give a quantitative use of [general signed distance](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/general_signed_distance.md) in the untraversed bands of a corridor. This section needs neither extremality nor near-maximality of P.

Take pairwise vertex-disjoint literal P intervals \(I_i\) of lengths \(0<L_i<g\). Suppose we have actual paths \(C_i\) between their endpoints, internally disjoint from the union of the \(I_i\), with lengths \(r_i\). They need **not** be mutually disjoint. Think of the two inexpensive reference rungs and the intervening opposite-rail portion in a corridor. Require a closure to be edge-disjoint from the I path, including when the interval is a single edge.

Take connected physical subgraphs \(F_i\), pairwise vertex-disjoint, each retaining its \(I_i\), no other P vertices, with internal sites of \(C_i\) omitted and its edges to the opposite part omitted. Their actual minimum terminal prices are \(L_i\), by the gap on P. Write \(b_i\) for their maxima and \(z_i\) for their counts of sites below degree three. The same simultaneous price ledger as in Pass 457 gives
\[
                             \sum_i b_i\le p.                 \tag{5}
\]
Any passage on \(F_i\) closes with \(C_i\) to a simple physical cycle. Consequently every integer interval in the menu of \(F_i\) has upper endpoint minus twice its lower endpoint at most \(r_i-1\): if the excess were at least \(r_i\), closing by \(r_i\) would give an interval reaching twice its lower endpoint and hence a dyadic cycle. The initial cycle length is at least three.

Apply the general signed estimate on each actual \(F_i\):
\[
 a_0 L_i-\eta b_i-K_\eta(z_i+1)\le r_i-1 .
\]
Here \(a_0>0\) is the absolute constant of that theorem, unrelated to the lower gap endpoint a. Adding over the family, dropping a favorable minus sign, and using (5), yields
\[
       a_0\sum_i L_i
          \le \eta p+\sum_i r_i+K_\eta\Bigl(\sum_i z_i+k\Bigr),
                       \quad k=\#\{i\}.                      \tag{6}
\]
There is **no individual ratio hypothesis** on the \(b_i/L_i\), and no requirement that \(L_i\) be a positive fraction of p. This is useful precisely for a collection of microscopic bands with unbounded scale ratios. If their total length is linear in p, their total exterior closure length is \(o(p)\), and their count is \(o(p)\), then for fixed sufficiently small \(\eta\) the local supports must contain linearly many deficient sites in total.

## 3. The aggregate bound is on an actual rank, not just star losses

For each interval \(I_i\) as in Section 2, first allocate a connected region \(H_i\) with \(I_i\subset H_i\), containing no other P sites and avoiding all the open protected closure paths. The regions are pairwise vertex-disjoint. For instance, if the protected paths' interiors miss all retained rail intervals, delete those open vertices, take the remaining P vertices as breadth-first roots, and assign each tree to its root. A region is the induced union of trees rooted on its interval. Components without any P root are not assigned. All missing edges from a region are measured relative to original G, including edges into the protected open paths.

Let \(T_i\) be the sites in \(H_i\) missing any original G incidence. Let \(r'_i\) be the **vertex rank** of disjoint paths within \(H_i\) from distinct sites on \(I_i\) to distinct sites of \(T_i\), allowing zero-length paths, not yet appending the outside incidence. A minimum separating set \(Z_i\) in \(H_i\) has size \(r'_i\), by vertex Menger including endpoint cuts. Keep the components of \(H_i-Z_i\) meeting surviving \(I_i\) sites, restore Z_i and all of \(I_i\) with induced edges, and take the connected component containing \(I_i\). Denote this subgraph by \(F_i\). Every site in \(F_i-Z_i\) now retains its entire original G star: a boundary site in any such original component would meet the target set \(T_i-Z_i\), contrary to separation; any missing incidence inside \(H_i\) would have led to a vertex in that same component or in restored Z_i. This remains true at arbitrary original degree. The number of new possibly low sites there is thus at most \(|Z_i|\), and the old low sites are counted in the original z. All \(F_i\) remain disjoint and preserve the protected exterior closures.

Substitute into (6):
\[
  \boxed{\displaystyle
     \sum_i r'_i
        \ge {a_0\sum_i L_i-\eta p-\sum_i r_i\over K_\eta}
                            -z-k .}                          \tag{7}
\]
Enlarge \(K_\eta\ge1\) if necessary. Hence if \(z=o(p),k=o(p),\sum L_i\ge\delta p,\sum r_i=o(p)\), the sum of the actual disjoint-access ranks is \(\Omega_\delta(p)\). No estimate at a single microscopic band is invoked and no uniform local scale for the graph maximum is assumed.

Choose realizing families within each \(H_i\), trim them at their last \(I_i\) hit, and append one actual outside incidence at each boundary end. To handle possible overlap of that last neighbor with another region, color the regions independently red or blue. Retain paths from red regions whose added last site is in blue regions or outside all regions. Every record survives with probability at least one quarter. At least a quarter of the whole bank can thus be made disjoint except at their **last** sites, which are outside every selected red region. Their interiors avoid all P sites other than their own start (the appended end may or may not be on P). The disjointness is not inferred from the existence of a breadth-first forest for different regions. The coloring charges the actual final edge and its actual endpoint.

This changes the missing corridor premise from an unspecified mass of degree damage to a bank of linearly many genuine outward routes at distinct P starts. It is a rank lower bound, not a sublinear length bound on these routes.

## 4. Connection with the microscopic corridor bands

In [Mabel's corridor conversion](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d38c4bd0281459ecd28fb18fffa16055707f4d5/Research/Erdos64/work/astra63/corridor_conversion.md#2-long-intervals-and-their-interior-rungs), the short traversal yields alternating unpaid intervals with total width equal to the two rail lengths minus \(o(p)\). Each interval has two actual bracketing rungs whose prices plus their paid opposite increment sum to a number \(s_i\), with \(\sum s_i=o(p)\). On a retained interval these prices and the discrepancies of actual versus adjusted coordinates are \(o(L_i)\).

For any subfamily in which the protected references miss the other retained literal intervals, trim near each end only enough to put the two old contacts outside the literal open interval. There is then a genuine exterior bridge of length \(O(s_i+1)\): follow the short margin to the first actual bracket, follow its rung and the short opposite-rail interval to the other bracket, then return by the other short margin. If the two bracket paths meet in their interiors, use their connection instead, erasing loops; the remaining literal interval is untouched. This produces the closure needed in Section 2 with total length \(o(p)\) for \(o(p)\) intervals. The requirements are on the actual supports of the bridges, not just on their coordinate rectangles. At fictitious end rungs an appropriate real end buffer is needed, as in Mabel's conversion statement. We do not charge a fictitious rung as an actual edge. A fixed-fraction trimming can be used provided the total real bridge cost remains small enough in (7).

Thus, under those protecting conditions, for any bad subfamily of bands of total width linear in p in a two-rail isolated strip, (7) forces a linear bank of physical exits. It uses no scale ratio restriction and still holds if each individual length \(L_i=o(p)\). If the perturbing rung exits fail to exist at the required fine scale, one must now explain these outward routes: they may be long relative to their own band's width, reach off-rail protected sites, or share high targets. One needs a simultaneous shortening or charging argument before turning them into the fine-scale rungs. In particular choosing a short path to P in the original graph and attaching it to every outward route is **not** justified by extremal metric collapse, which is an \(o(p)\) statement and does not give \(o(L_i)\) at a shrinking scale.

The additional product-gap rule in Section 1 can be used when two independent real templates share these small sections and have respective prices near a and b. If one obtains that hypothesis with low-defect physical supports, then their total allowable detour width is \(o(p)\), even if there are many sections and even if \(\sigma\) is large. That gives a further route towards fine-scale charging, rather than assuming the slack above P is small. The construction of such two compatible templates for every isolated strip is still unproved here.

## Scope and reproduction

The new results are the extremal product price trap, preservation of the near-uppermost low route under sparse deletion, the strengthened spare price inequalities, and the aggregate linear exit rank (7) under actual exterior-closure hypotheses. Mabel's finite-strips perturbation and general positive extremal-gap exclusion remain incomplete. The unrestricted vertex ceiling is not established.

[Controls](Pass-461-controls.js) test the menu stepping argument, restored Menger separator hulls, and the quarter-retention coloring for independent outward regions. [Receipt](Pass-461-controls.txt). The proofs use the cited extremal/signed comparisons; the controls are finite synthetic wiring and arithmetic tests, not Lean verification.

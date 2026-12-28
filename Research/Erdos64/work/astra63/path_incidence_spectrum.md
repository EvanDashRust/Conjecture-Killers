# A linear single spectrum from degree control on the reference path

Use the [one-defect comparison](terminal_comparison.md) at order N, possibly infinite. For a finite simple dyadic-free graph G of order **at most N**, take a longest simple path P between its prescribed distinct ends. Write m for its number of edges, k for the number of attained lengths between these ends, z for the number of vertices of degree below three in the whole graph, and \(b(x)\) for the number of incident edges from a P site x to the exterior of P.

**Written theorem conditional on the cited localization inputs.** Suppose \(m\to\infty,\ z=o(m)\) and
\[
      \lim_{H\to\infty}\limsup \frac1m
              \sum_{\substack{x\in P\\ b(x)>H}} b(x)=0.        \tag{1}
\]
Then \(\liminf k/m>0\). In particular for every fixed integer \(\Delta\), there exists \(C_\Delta\) such that
\[
                         m\le C_\Delta(k+z)
\]
whenever \(b(x)\le\Delta\) on P. No degree cap off P and no order ratio are used. The result is for the ordinary menu, before taking any sums. Constants are unevaluated and no bound on gaps follows just from cardinality.

Indeed a failure in either assertion gives a sequence satisfying (1) with \(m\to\infty,\ k+z=o(m)\). Restrict to the connected component containing P. We show that the number of exterior components is \(o(m)\). This is the missing hypothesis of [the reduction to bounded physical volume](ear_localization.md). Chords of P have distinct-site count \(O(k-1)\) by [the common-price estimate](volume_spectrum.md#two-ways-to-pay-for-marked-positions). Even if degree in the full graph is used in the localization assumption, the chord endpoints have total degree into the chord graph \(O(k)\) by 2-degeneracy below N, or by deleting one vertex first at N. Thus chord degrees do not affect the required uniform integrability.

## One power pair per component with boundedly many incidences

Suppose instead that at least \(\alpha m\) exterior components exist on a subsequence, with \(\alpha>0\). Components containing a low vertex cost at most z. By (1) choose a fixed H so that at most \(\alpha m/4\) components meet sites with \(b(x)>H\). Of the remaining components at most \(H(m+1)/D\) can have more than D incident edges to P. Choose D fixed large enough to leave a positive proportion. Keep only these full components with at most D incidences, counting multiplicity.

Choose a power ear per component as in [the comparison at N](length_growth.md#7-at-the-comparison-order-and-through-every-edge). Each has span strictly exceeding its chosen price since equality would close a dyadic. A fixed positive fraction of bounded prices would give one fixed price and, after thinning by at most H, private ears with different left tips. This contradicts the common-price estimate. We may therefore restrict to a family of size \(\Omega(m)\) with minimum chosen price diverging, and again keep distinct left tips. Mark just the left tip. Repeated right tips are allowed.

In each component F keep **only** its selected pair \(u,v\) of contacts, but retain every edge from F to them and **all** u,v paths through F. Call this connected graph X. No edge of P is included in X. It has order strictly below N because \(m\ge2\), and the total internal deficit after dropping the other contacts is at most D. Let a,b be its least and greatest u,v path lengths and S the span on P. Longestness gives \(b\le S\), while [the site deficit estimate](site_deficit.md) yields
\[
                  S\ge b\ge 2a+1-\lfloor3(D+2)/2\rfloor .
\]
The two additional units cover possible terminal leaves. Since S diverges uniformly the shortest option saves at least \(S/3\).

The gcd of the price differences is at most two. To verify this, take the union Y of all simple u,v paths in X. Adding uv gives a 2-connected graph since it is the union of cycles with a common edge. Every component left off Y attaches to just one joint. With two different contacts on Y, two disjoint paths from them to the two ends within Y would extend an excursion through that component to a u,v path. These paths follow by Menger since after any one deletion a surviving contact still has a route to one of the ends by a defining path. Every such off-Y component contains a vertex with internal degree loss in X, by the one-defect comparison on the component with its joint, pruning the joint if a leaf. And every edge within the sites of Y belongs to Y by the same two-link argument. Thus Y has at most \(2D\) internal bivalents, charging the old losses and at most one joint per such component. In [clean strands](clean_strands.md) mark **all** of them exceptional. A constant spectrum or a common difference divisor larger than two would give
\[
                          |V(Y)|+|E(Y)|\le3000(2D+1).
\]
The chosen long power ear itself lies in Y, a contradiction.

## No cost for the number of power scales

Apply the [mark induction](volume_spectrum.md#an-induction-on-marked-positions) to the supports X. For each nonempty subfamily let Q be its subsystem savings, \(g=\gcd Q,\ q=|Q|-1\). We have \(q>0,\ g\le2\) by the single-component tests. Greedily select disjoint closed spans in decreasing order. Their extreme savings can be used simultaneously, so their span sum is at most \(3\max Q\). Every marked left tip is in a threefold enlarged selected span. Hence the mark count is at most \(12\max Q\le24\max Q/g\).

At each cut take just the chosen power ear of each straddling support. Their private interiors and distinct left tips meet [the unequal-price rail theorem](power_rails.md), giving at most \((q+1)/\rho\le 2q/\rho\) such marks, without separating the power scales. Thus the mark count is \(O(k-1)\), contradicting positive density. This proves the component bound. The [localization](ear_localization.md) and [order-sensitive theorem](volume_spectrum.md) now contradict \(k=o(m)\), as claimed.

## What is used and what is still missing

The preceding proof of the component bound uses the site deficit and clean strand inputs, including their stated dependencies. The localization uses the separate [ordinary embedded theorem](embedded_loss.md) and [physical boundary comparison](matched_shores.md), the private-arm projection and the marked-path transversal. It does not need a uniform interval assumption on slots. The [nested examples](nested_control.md) show why a degree requirement on P alone would be insufficient without charging **the other defects**. They do not settle removal of (1).

For a least one-defect graph of maximum degree at most a fixed \(\Delta\), every actual edge e lies on \(\Omega_\Delta(c_e)\) different cycle lengths, where \(c_e\) is the longest cycle length through e. Indeed delete e and use its two ends. At most three sites are low, and the terminal path lengths increase by one on closing. This includes every edge of the defect-free cubic branch. The number of **distinct odd parts** through every e is also \(\Omega_\Delta(c_e)\). In fact if at least \(\eta c_e\) lengths occur, choose a fixed integer r with \(2^{-r}\le\eta/2\). Discard multiples of \(2^r\), losing at most \(\eta c_e/2\) lengths. Each remaining odd part has at most r representatives. In particular, under a uniform upper bound on those odd parts, the circumference at bounded degree is at most a constant times that bound, taking an edge of a longest cycle. The constant inherits the unevaluated localization inputs. This conclusion complements [Vivian 314](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0099200762f2f67866f13379a8c2aac6f266d6c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-314.md), which uses no such localization and gives explicit bounds without limiting degrees.

With no degree restriction on the minimum at N, the [almost-linear count](length_growth.md#7-at-the-comparison-order-and-through-every-edge) gives \(c_e^{1-o(1)}\) different odd parts through e, by losing at most \(1+\log_2 c_e\) in passing to odd parts. Therefore if all the odd parts are at most B then the circumference in that class is \(O_\epsilon(B^{1+\epsilon})\) for each fixed \(\epsilon>0\). No upper bound on the odd parts themselves or membership of odd part one follows from these lower counts.

# A large logical circuit inside each of many ordinary station decorations

2 January 2027 UTC. The [whole half estimate](shared_whole_half.md) can use **both** incidences at the folded end. This removes the extra bivalent from the ordinary menu being estimated. A comparison graph is never taken as a physical cycle when its last incidences end at different real sites.

## 1. Statement

Use the hypotheses and actual constructions of [the common power at one true label](shared_same_power.md#1-statement), including the signed input giving the small ordinary price there. In particular the original longest price m tends to infinity, the upper tail satisfies \(1+W=o(\sqrt m/\ln(2m))\), the empty savings range reaches a fixed positive fraction of m, and the original numerical comparison is at order at most \(2N\). We keep its list of \(\Omega(m)\) independent power stations i with power \(P\asymp m\), fixed prefix \(u_i=o(m)\), and a final decoration at which the price P uses a common real hub q.

Restore the **entire** final decoration with its single folded endpoint at each i, as it occurred in its successful strict test. Denote this two-terminal graph by \(F_i\) and take its translated whole menu
\[
                              A_i=u_i+\mathcal L(F_i).
\]
With the [absolute half estimate](../../astra63/width_absolute_half.md#1-formula), linearly many of the \(F_i\) each contain a genuine ordinary opening with a marker-free logical circuit whose sum of **true minimum** prices is \(\Omega(m)\). With the additional [linear minimum pricing input](../../astra63/cardinality_prices.md#1-statement) this may be taken as a marker-free logical circuit containing \(\Omega(m)\) **bare edges**. In particular an opening of linear logical order is required *in each of linearly many separate ordinary derivations*. The latter conclusion is conditional on that input, with its separate margin dependencies. The former will not need the general physical vanishing-gap theorem.

Each of the ordinary circuits can be traversed in its own comparison by a simple cycle at true minima. When unfolded back to the original graph this is either a simple cycle or a simple path between two different real terminal labels. The true open supports are private across the selected stations. In the bare version there are \(\Omega(m)\) genuine unit edges on each such cycle or path. There need be no one outside closure of all these paths. The result supplies no general vertex ceiling.

## 2. The physical comparisons being used

The [last-decoration construction](shared_same_power.md#3-the-physical-prefixes-and-the-large-split-count) gives a connected simple dyadic-free \(F_i\) of strict order below N, all internal vertices full. Both terminals have at least one incidence. The terminal at the fold has at most two incidences by the strict degree test. Retaining only q there had yielded the previous one-spare menu. Keeping **all** label edges in the original successful local comparison gives the current ordinary menu. The fixed prefix misses its open part and the complete service rail after the start. Every terminal path of \(F_i\) unfolds, on using its final edge only, to an actual arm with this same prefix.

By [ordinary decomposition](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) this full two-terminal graph is a raw or a genuine nonbare serial list, with the actual outer leads or identifications. Indeed a component hanging at just one joint away from the through chain contradicts strict comparison after restoring and possibly pruning the joint. No two successive bridges can meet at a full internal site. In a nonbridge block the two chain ends must be bivalent there by comparison in the block itself. The edge-only case cannot attain \(P-u_i\to\infty\). One can thus use any physical derivation of these full graphs.

The [whole-arm pricing test](shared_min_power.md#3-whole-arm-options-at-a-service-station) and the original q menu give, uniformly,
\[
                   P\in A_i,\quad p_i=\max A_i\le m,\quad
                                    \min A_i=o(m).              \tag{1}
\]
Write \(B_i\subseteq A_i\) for the choices actually available with their last label in the fixed bounded set Q outside the service rail. This includes the price P to q. There is at most **one** remaining terminal incidence, since one at q is mandatory. If its label is temporary, [the coordinate comparison](shared_fat_growth.md#5-which-temporary-powers-to-remove) puts all corresponding prices in a single interval of length \(O(1+W)=o(m)\). Thus \(A_i-B_i\) is contained in such an interval, empty if necessary. This is stronger than merely discarding \(o(m)\) arbitrary prices.

Consecutive stations, and any two stations after the prior independent selection, have private original arm supports off their final labels. We use the same physical rail throughout. At a pair \(i<j\) an equality
\[
                    x+y+j-i=D,\quad x\in B_i,\ y\in B_j,\quad
                              D\in\{4,8,\ldots\}               \tag{2}
\]
would give a forbidden simple cycle if the two selected labels agreed. Otherwise it gives a **single simple path** of length D between two different real labels. Its open part avoids Q. Two such equal-price paths on disjoint closed station intervals with the same unordered pair of labels would form one simple cycle of length \(2D\), impossible. Here one uses also that different selected supports have no internal visits to a label, as in the whole-arm construction.

## 3. Discarding the coincidences at different real labels

Write \(k=|Q|\). For a fixed D, all station intervals giving (2) for a particular unordered pair of labels intersect. Therefore a single real coordinate hits them all. There are at most \(\binom k2\) such coordinates for this D. On deleting these positions if occupied and splitting the rail at them, (2) is impossible **within** each resulting part at D.

There is also a simultaneous price count. At each i let \(C_i(D)\) count the x in \(B_i\) for which \(D-x\) belongs to \(B_i\), allowing different labels. Then
\[
                              \sum_i C_i(D)\ll_k m .            \tag{3}
\]
Use the map \((i,x)\mapsto i+x\). In each part for D this map is injective on all the indicated prices. Equality \(i+x=j+y\) at \(i<j\) would give (2) at \(D-x,y\). Each omitted position costs at most m and every image range has length \(O(m)\). This proves (3), including when the incidence used by x differs from the one used by its partner. For \(C_i\) counting all prices with any dyadic partner this gives \(\sum_i C_i\ll_k m\ln(2m)\).

It follows that **no positive-density sublist** can have
\[
                                  |A_i|\ge p_i/2-o(m)          \tag{4}
\]
uniformly. Suppose there were such a list. On deleting the temporary-price intervals we have \(|B_i|\ge\max B_i/2-o(m)\) by (1), whether or not the maximum changed. On at least half the sublist \(C_i=O(\ln(2m))\) by (3) summed over all powers. Choose one dyadic scale R with \(3R/4\le\max B_i\le3R/2\) for a positive-density further sublist. There are only boundedly many possibilities since \(P\asymp m\), and \(R\asymp m\). Use the splitting above at D equal to R and \(2R\) only. Take one further interval of length at most \(R/8\) still with \(\Omega(m)\) sites. The proof of [the whole half estimate](shared_whole_half.md#2-paying-for-the-reflection-at-any-cap) through its §4 requires just these two distinct-station tests once the individual \(C_i\) are given. This is worth distinguishing from the all-powers self budget of that proof, still valid inside the numerical \(B_i\) by definition. Use (3) of that estimate with deficit plus budget \(o(m)\), obtaining \(o(m)\) stations, impossible.

This step forbids the near-half count even on the **full folded menus**. It does not rely on any assumption that all but a bounded number of folded prices end at q.

## 4. A large width would force a large gap

Suppose on a positive-density sublist the largest gap between consecutive entries of \(A_i\) were \(o(m)\) uniformly. Then by (1) the distance from zero counts as \(o(m)\) too. On this sublist the maximum width of a consecutive interval in \(A_i\) must be \(o(m)\) after dropping \(o(m)\) stations.

Indeed suppose a linear number have \([a,b]\subseteq A_i\) of width \(w=b-a\ge\alpha m\) for fixed \(\alpha>0\). At any such site put \(p=p_i\), take \(v=w/4\), and take a dyadic D in
\[
                               [a+v,\ p+b-v].
\]
It exists since \(p+b-v-2(a+v)\ge 2w-3v>0\). The reflected interval \([D-b,D-a]\) meets \([0,p]\) in an interval of length at least v. Delete from this overlap the temporary-price interval of §2 and its reflection under \(x\mapsto D-x\). A real interval of length \(\Omega_\alpha(m)\) remains. Every price of \(A_i\) there is in \(B_i\) and has its reflected price in \(B_i\). By the gap hypothesis and (1) there are a diverging number of such prices, uniformly. But \(D\in[\alpha m/4,2m]\) has only boundedly many possibilities, contradicting (3). A diagonal choice of \(\alpha\) proves the assertion.

## 5. The circuit inside the ordinary graph

Let \(K_i\) be the maximum sum of slot minima on a marker-free logical circuit anywhere in that ordinary derivation, raised to at least three. If a positive-density sublist has \(K_i=o(m)\), all gaps of the serial or raw menu are at most \(K_i\) by [switching at physical minima](../../astra63/v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). This follows by one simple-cycle exchange at a time between logical routes at their true minima, and by changing the choices on a fixed route through their own menus. Thus §4 gives width \(o(m)\) on a positive-density list. Also the logical circumference in each derivation is at most \(K_i\), since every through price is positive. By [absolute half density](../../astra63/width_absolute_half.md#1-formula),
\[
                           |A_i|\ge(p_i-u_i)/2-o(m)
                                          \ge p_i/2-o(m).
\]
This contradicts §3. Hence some \(c>0\) gives \(\Omega(m)\) sites with \(K_i\ge c m\), since otherwise a positive-density sublist with \(K_i=o(m)\) could be taken. If using [linear minimum pricing](../../astra63/cardinality_prices.md#1-statement), one of the logical circuits in each such derivation has \(\Omega(m)\) bare positions.

A logical circuit here has no marker. Restoring the actual slots at their minima therefore gives one simple cycle in \(F_i\), including for an interior descendant that has no external edges to traverse. A cycle using the folded endpoint has exactly two edges there. If both labels coincide the lift remains a simple cycle. If they differ, split that occurrence into the two actual ends. All remaining sites were kept in the original private support, and no other final label was used. This proves the physical assertion of §1.

The hypotheses on the individual order comparisons matter. The ordinary raw derivations are in their strict folded tests. The ambient host can be up to \(2N\) only through the specified construction of those tests. No fresh order comparison is made on a union of the folds.

[Finite controls](shared_whole_check.py) and [receipt](shared_whole_check.txt) include 16,382 prefix bounds, 3,000 grouped offsets, 125,313 overlap checks and 600 lists with several possible labels. They test the finite steps of this argument separately from the graph inputs.

# Short approaches and extensive menus at a sparse transversal

1 January 2027 UTC. This is a quantitative alternative for the [adjustable return theorem](radial_packet_returns.md). We require one adjustable change here. The exterior can meet arbitrary high degrees, and the large terminal prices in the result are ordinary **physical** prices.

## 1. Statement

Use a simple 2-connected dyadic-free H of order \(n\le2N\) under the one-defect comparison at strict order. Prescribe a real simple cycle S with m sites, \(m\to\infty\), and let z count sites below degree three in H, \(z=o(m)\). Put
\[
                            L=\ln(2+n/m).
\]
Either there are \(\Omega(m/L)\) vertex-disjoint paths between different sites of S, internally off S, with a unit change on disjoint supports, or there are \(\Omega(m)\) arms with the following properties.

* Their distinct starts are on S. They end in a set Q of \(o(m)\) real labels, possibly including S sites, and are disjoint on their full supports except for the final labels. Starts lie off Q. The open parts miss \(S\cup Q\). One can require at least two arms per used label.
* Their actual price sets \(A_i\), with \(p_i=\max A_i\), have a pair differing by one. For absolute \(c,C>0\),
\[
       \boxed{\quad |A_i|-1\ge c p_i-C L,\qquad
                        p_i-2\min A_i\ge c p_i-C L.\quad}        \tag{1}
\]
Thus above a fixed multiple of L one has positive linear cardinality and a proportional margin past twice the minimum. Only the first inequality and the unit pair are needed for the [rail cardinality test](crossed_stars.md#2-linear-cardinality-on-a-rail). The second uses the additional [damaged slope](shared_margin_damage.md#1-statement).

One may use \(\ln(2+|R|/m)\) in place of L in **(1)** for the actual surviving return core R specified below. If its order is \(O(m)\), all the arms supplied in this alternative have \(|A_i|-1\gtrsim p_i\), by the unit pair at bounded price. A disjoint path or pair of arms can be closed on the cycle with the hub convention of [the packet proof](radial_packet_returns.md#1-statement). The direct path count here can be smaller than linear. The assertion does not require the cost of an entire arm to be bounded.

## 2. Marking one-switch interiors and taking the cut

Let Z contain the z low sites. Use every inclusion-minimal connected nonempty \(U\subseteq V(H)-(S\cup Z)\) with two exterior sites and \(|U|+2<N\). Any eligible U contains a minimal one by descent. Its closed body, with the edge between contacts omitted, has a unit change by [the minimal-shore argument](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative). Distinct minimal interiors are disjoint. Indeed two intersecting ones have intersection and union with boundary at least two by 2-connectivity and the protected cycle in the complement. Submodularity forces the intersection to have boundary two, and each nonempty component has those two contacts. The strict guard here is for the *intersection*, inherited from either original set, regardless of the union order.

Let T be the union of the minimal open interiors. Every simple S-path meeting T traverses an entire corresponding body between the two contacts, with ends of the path outside the open interior. Disjoint such paths retain disjoint supports for their switches as in [the disjoint substitution argument](radial_packet_returns.md#5-restoring-the-simultaneous-choices). Let p be their maximum packing size. In the rest of the proof assume \(p=o(m/L)\). This suffices for the dichotomy by the usual sequence test, taking sequences on which the normalized direct bound tends to zero. Section 6 specifies the uniformity.

By [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) take Q of size \(h\le2p\) hitting every S-path through T. Let \(R\) be the induced return core on \(S-Q\) in \(H-Q\), including all remaining S sites and every vertex of a path between two of them. It misses T by splitting at successive S contacts. A component outside R in \(H-Q\) has at most one attachment to R, by [the return-core lemma](../transversal.md#2-connecting-a-set-of-sites-to-itself). We call components with a single such attachment hanging components. Each has at least one incidence into Q, by 2-connectivity. For every attachment v with a hanging component choose **one** such component \(V_v\). Other hanging components will need no charges.

## 3. Folding only the final labels

Follow [the one-joint calculation](shared_tree_joints.md#3-one-real-arm-at-each-private-low-joint) with v private and Q as the actual labels. Exclude attachments whose chosen \(V_v\) contains an old low site or satisfies \(|V_v|+2\ge N\). There are \(O(z+1)=o(m)\) exclusions by disjointness and \(n\le2N\).

Keep \(V_v\), its incidences to v and to Q, and merge the latter labels to y. Do not include direct edges between v and y. A duplicate gives a two-edge path between distinct Q labels. A dyadic cycle in the simple fold must use y and opens to a dyadic path between distinct Q labels, since returning to one actual label would be a forbidden cycle in H. These witnesses may use v, but their open interiors are pairwise disjoint and avoid all Q labels. Each fixed price supplies at most \(2h\) records. Two at the same pair would give a simple dyadic cycle by joining them, and any dyadic circuit of the simple projection on Q would lift to one physical dyadic cycle by using the private paths once each. The projection is 2-degenerate by \(h<N\).

For \(h>0\) charge prices at most \(2n/h\) by the fixed-price test, and larger ones by their disjoint open parts of order at least \(n/h\). For \(h=0\) there is no hanging component. The number of failed folds is therefore
\[
                  O\big(h\ln(2+n/h)\big)=o(m),                  \tag{2}
\]
using \(hL=o(m)\) and \(h\ln(1+m/h)=o(m)\). Collect all excluded or failed attachments in E. All other attachments form D.

For each \(v\in D\) the fold is simple and dyadic-free, of order below N, full on \(V_v\). Each of its two ends has degree at most two by the one-defect comparison, pruning a possible leaf at the other end. Choose a longest v,y route and restore its actual final label \(q_v\), keeping all incidences in the group to \(q_v\) and dropping at most one incidence to another label. This gives a real v,\(q_v\) menu \(M_v\) of maximum \(b_v\). It has a unit pair, and for absolute \(c_0,C_0>0\)
\[
                 |M_v|-1\ge c_0 b_v,\qquad
                 b_v-2\min M_v\ge c_0 b_v-C_0 .                \tag{3}
\]
These are exactly the [one-spare check](shared_tree_joints.md#3-one-real-arm-at-each-private-low-joint), [ordinary cardinality](../../astra63/linear_terminal_unbounded.md#1-statement) and [damaged estimate](shared_margin_damage.md#1-statement) there. The maximum exceeds two by the folded square and sole-joint test. The restored graph has at most one internal low site, and possibly two terminal leaves. The unit pair absorbs the bounded-price error in the first inequality. The choices all end at the very same \(q_v\). Distinct v give private interiors and distinct roots, with no restriction on the final label multiplicities.

## 4. Expansion away from the successful attachments

For any \(U\subseteq V(R)-D\) let \(B=\partial_R U\). Then for one absolute constant \(C_1\)
\[
                  |U|\le C_1(1+m+|B|+h+z+|E|).                 \tag{4}
\]
Form the induced graph on U with \(S\cup B\cup Q\cup E\) restored. Mark the restored labels and all low sites in H. Every other U site has its entire H star, because the only attachments allowed in U lie in E. It misses T.

To justify (4) even at the largest orders, any such induced graph with marked fraction tending to zero admits [finite extraction](shared_weighted_cutoff.md#1-finite-lemma) at unit weight and a sufficiently large fixed s. All fixed comparisons are valid since \(N\to\infty\). The extracted order is strictly below N, the marked fraction counting all additional lost stars is at most \(2/s\), and all unmarked sites are in R away from T. No connected nonempty unmarked set can have at most two outside neighbors in the extracted graph. Indeed its actual H exterior is the same. Two neighbors would give an eligible set containing a minimal interior and hence meeting T, while fewer are impossible by 2-connectivity and the preserved S sites outside the set. This contradicts [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound) after choosing s larger than four times the fixed coefficient. At least one site must be marked by strict comparison. This proves (4).

There is an additional absolute \(\epsilon>0\) such that, for all sufficiently large instances,
\[
            |(S-Q)-U|\le\epsilon m,\quad U\cap D=\varnothing
                     \quad\Longrightarrow\quad |B|\ge\epsilon m    \tag{5}
\]
for U in R. Otherwise take a sequence where both losses tend to zero relative to m. The very same induced graph of (4) has order \(O(m)\), but its **actual** low count is at most \(|S-U|+|B|+h+z+|E|=o(m)\). Indeed all S sites in U outside E keep their actual stars. The graph contains the whole real S cycle, contradicting [the weak path estimate](radial_uniform_all.md#1-statement-and-order-convention) at order at most \(2N\). The argument uses actual exterior labels even at unbounded degrees.

## 5. Unit capacities and short prefixes

There are \(\Omega(m)\) vertex-disjoint approaches in R from \(S-Q\) to D, of length \(O(\ln(2+|R|/m))\). A zero-length approach is allowed. We give the cost argument since ordinary unweighted Menger alone need not bound the price.

Maintain l disjoint paths, trimmed so their only start-set and destination-set visits are their ends, admitting length zero. Use vertex splitting with capacity one on \(v_{\rm in}\to v_{\rm out}\), unbounded capacities on directed adjacencies between output and input sites, and unbounded arcs from the source to start inputs and from destination outputs to the sink. Use both directions for each underlying edge. In the residual network give cost one only to a **forward unused vertex** arc. All other residual arcs, in particular every reversed used arc, have cost zero. Let \(A_j\) consist of sites whose outputs are reachable at cost at most j, initially ignoring outgoing sink arcs.

For \(j\ge1\), \(A_j\) contains every unoccupied start, hence all but at most l of \(S-Q\). On each used path its sites form a prefix by following zero-cost reverse arcs. If an unused vertex is adjacent to \(A_j\), its output is reached at cost at most \(j+1\). For an occupied neighbor outside \(A_j\), its input can be reached for free from an adjacent reached output. Its predecessor on its used path, if present, therefore has reached output via a reverse arc. Each used path has at most one such outside neighbor, its first unreached site. Consequently
\[
                        |\partial_R A_j|
                              \le |A_{j+1}-A_j|+l .             \tag{6}
\]
If \(A_j\) meets D the sink is already reachable. Otherwise (5) gives \(|\partial_R A_j|\ge\epsilon m\) as long as \(l\le\epsilon m/2\). Equation (4) also gives \(|\partial_R A_j|\ge |A_j|/C_1-2m\) eventually. Thus before reaching the sink the sets grow first by a fixed multiple of m per step, then by a fixed factor once their size is at least \(8C_1m\). An augmenting path exists with cost at most \(C_2\ln(2+|R|/m)\), uniformly in this range of l.

Choose such a simple augmenting path. Increasing the integral flow by one adds at most that many new occupied physical sites. Cancel directed cycles, decompose into disjoint paths and trim their ends again. The number of used sites never increases in these cleanup steps. Iteration to \(\lfloor\epsilon m/2\rfloor\) and averaging gives the claimed family on retaining the shorter half. This is a bound on actual path lengths after cleanup. No concatenation of attempted residual paths is counted as a physical approach.

## 6. Assembly and constants

Append at each distinct reached v any of its actual choices in \(M_v\). Different approaches are disjoint within R. Their final groups are disjoint outside R and Q, meeting R only at their respective ends. Thus every arm retains the whole menu
\[
                      A_i=l_i+M_{v_i},\qquad
                          l_i\ll\ln(2+|R|/m).
\]
Equation (1) follows from (3). Prune at most one arm per label to keep at least two at each, since \(h=o(m)\).

The sequence argument gives absolute coefficients in the alternatives. Indeed if simultaneous choices of a positive lower coefficient and finite upper coefficients failed, take a sequence violating them with the direct lower coefficient tending to zero, the arm lower coefficients tending to zero, and upper coefficients tending to infinity. One has \(pL/m\to0\). Then the preceding proof gives fixed coefficients from (3)–(6), a contradiction. To state a finite cap on the hub count in this argument use \(h\le 2m/L\) on the second branch after increasing the large-order threshold. One has \(L\to\infty\) by the disjoint path estimate on S with \(z=o(m)\). No absolute cutoff on the connector costs is inferred at growing \(|R|/m\).

[Replay](radial_packet_check.py) and [receipt](radial_packet_check.txt) include 942 capacity networks, with 1,863 augmentations and 170 reversals of used arcs. They compare every tested frontier against (6), verify the prefix property after reversals, and count distinct occupied sites through trimming and cycle cancellation. They do not test the asymptotic embedded-loss coefficient.

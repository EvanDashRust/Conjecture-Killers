# The polynomial tail bill inside a width block with only its true lows charged

2 January 2027 UTC. We localize [the compact tail proof](expander_compact_tail.md). Three points require changes. Separated failures of bisection replace the pointwise ambient test at long contacts. A local short span on the actual blocks of a through core gives its unit test. Finally we remove whole private interiors when too many true losses prevent the power-offer argument; previous barriers in the removed interiors disappear from the next bill.

## 1. Statement

Let X be the original 2-connected physical host of order \(n\le2N\) with at most one site below degree three, and let G be any subgraph. Set
\[
          w=1+\operatorname{tw}(G)\ge n^\beta,\qquad
                   z_G=\#\{v:\deg_G v<3\}=O(w)
\]
for fixed \(0<\beta\le1\). Use the strict numerical one-defect convention, the inputs of [the actual-low comparison](expander_actual_lows.md) and [the compact tail estimate](expander_compact_tail.md), also [the packing of failed bisections](expander_damage_packing.md#6-physical-scale) in a 2-connected block at this low count. Use the indicated global short-rank bounds and ordinary price inputs on the genuine and successfully folded blocks below. Put
\[
                         J'=\lceil32/\beta\rceil+5 .
\]
For every fixed \(0<\tau<\lambda<1/(16J')\),
\[
                  \boxed{\qquad
             \sum_{\deg_G v\ge w^\tau}\deg_G v
                              \ge w^{1+\lambda-o(1)}. \qquad}    \tag{1}
\]
This requires neither a bound on the maximum degree nor any bound on losses of original X incidences other than the actual low count. We keep the stronger separate maximum-degree bound in [the actual-low result](expander_actual_lows.md#1-statement).

Take a 2-connected block K of G attaining w. Its low count is at most \(z_G+4\) by [the joint charge](expander_actual_lows.md#2-the-charge-on-a-width-block). Use the \(h\asymp w\) actual terminals A in K of [the metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag). We have \(h\ge n^{\beta/2}\) eventually. At every balanced demand on A, meaning disjoint lists of size at least \(10^{-6}h\), there is a linkage of rank \(\lceil10^{-6}h\rceil\) in K by retention and Menger. If a demand fails to have half that many paths, rounded up, at individual order through \(w^\lambda\), the [actual-low timed test](expander_actual_lows.md#3-large-linkage-cost) gives (1) directly in K.

Thus assume all the short matching answers. Fix \(\lambda<\omega<1/(16J')\). All these paths cost at most \(h^\omega\) at large order. We show the stronger conclusion
\[
                    \sum_{\deg_K v\ge h^\omega}\deg_K v
                              \ge h^{1+1/8-o(1)}.                \tag{2}
\]
Suppose instead the sum is at most \(h^{1+1/8-\eta}\) along a sequence with fixed \(\eta>0\). Thus any list D in K of size at most \(h^{1+\omega+o(1)}\) satisfies
\[
                      \sum_{v\in D}\deg_K v
                           \le h^{1+1/8-\eta_1}                  \tag{3}
\]
for some fixed \(\eta_1>0\). Here \(2\omega<1/8\). All statements below are uniform over the resulting choices of supports.
## 2. Histories and representatives

A stage starts at an induced subgraph R of K obtained by deleting earlier private interiors. Maintain an active set F in R of order \(o(h)\) containing every R site missing any K incidence. We do not count K-low sites in F just for being low. Assume R contains the A-giant of \(K-F\), that is the component of the [retention proof](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag) carrying all but at most \(|F|\) terminals of A. Initially \(R=K\) and \(F=\varnothing\). We verify the maintenance in §7.

In \(R-F\) every balanced demand on A still has \(\gtrsim h\) short disjoint paths. From the answer in K drop the paths meeting F and any that start outside the giant, costing at most \(2|F|\) since all endpoints are different. The remaining paths stay in the giant. As in [the reuse calculation](expander_local_reuse.md#2-a-stage-and-its-possible-charges), terminal names missing from this working graph may be isolated names before the initial endpoint pruning. Build U on these retained lifts, induced **relative to R**, and use the [matching support proof](expander_double_renewal.md) at \(e=2/5\), \(r=\lceil h^{2/5}\rceil,\ L=\lceil\log_2(2h)\rceil\). All stabilization and initial closure tests are still in X. We use the notation of [the full-host calculation](expander_compact_tail.md#2-short-representatives), in particular its cleaned P, central block B, exclusion list Z in X, divisor s and \(g=s/\gcd(2,s)\), with
\[
                 |Z|=O(h/L^7),\quad
                 g\longrightarrow\infty,\quad s\ll h^\omega L^4.
\]
The divergence is uniform by the single-block wave in X.

Take the short representatives \(C_i\) on old links as there, putting aside the old links initially costing over \(h^{2\omega}\). Minimize total length in **\(R-Z\)** with their original caps, their disjoint interiors off all old anchors, and their original B visit restrictions. Impose also the following requirement: inside P a representative may use only its old opening and poles in B, and sites of first-round groups of P with joints in that same opening or at those two poles. Original B representatives qualify. We do not prohibit visits at F outside P.

Write T for the union of the chosen transits and all old anchors, \(T\subseteq V(R)\). The old two-flank confinement proof is unchanged. Any path in \(X-Z\) of cost through \(20r\) from a nonzero position of \(C_i\), otherwise missing \(C_i\), cannot meet another representative or B outside the open link, by the [same sign comparison](expander_compact_tail.md#2-short-representatives). A prescribed terminal passage satisfying the B restrictions and avoiding Z through this cost still has the required residue modulo s. The extra P restriction is for choosing the representatives, not for testing corrected prices. As before,
\[
                 |T|\le h^{1+\omega+o(1)},\qquad
                 \operatorname{diam}_K(T)\le h^{2\omega+o(1)}.
\]
For the diameter use the paths of U inside K and the length caps of the representatives.
## 3. Long contacts with only a packed bisection bound

As in [retention of whole components](expander_compact_tail.md#3-retaining-all-components-behind-nonzero-positions), except at \(o(h/L^3)\) links i every component of \(R-(Z\cup T)\) touching a nonzero position of \(C_i\) sees no other member of T outside \(C_i\). Suppose there are \(\gtrsim h/L^3\) failures, taking at most h. Take the indicated geodesics in \(R-(Z\cup T)\), each from a site \(u_i\) at a nonzero position to a site adjacent to a different T contact outside its transit. Lengths are at least r, and the initial closed \(r/4\)-balls in that deletion are disjoint by confinement. All their endpoints lie in the set S of sites of K at distance at most one from T, of K-diameter at most \(h^{3\omega}\). Write
\[
                  D_*=(Z\cap V(R))\cup T\cup F .
\]
The degree charge (3) holds for \(D_*\).

Use an integer \(s_0=n^{o(1)}\), sufficiently large that the [packing of failed bisections](expander_damage_packing.md#6-physical-scale) in K bounds any \(4s_0\)-separated list of bad sites at scale \(s_0\) by \(O(h)/s_0\), and \(s_0\gg L^{10}\). More precisely at any fixed small power of n we can use its global estimate \(O(1+z_K)\) for the product of scale and count. Diagonalize slowly or absorb the constant into a second subpower factor, requiring the count \(o(h/L^8)\). Only the latter count is used.

Any point of the first \(r/8\) edges which is farther than \(2h^{3\omega}+10s_0\) from S and \(10s_0\) from \(D_*\) in K is bad at scale \(s_0\). Indeed the centered subarc of radius \(2s_0\) is geodesic in K: every shorter path misses \(D_*\), hence cannot leave R or use the omitted labels. The two flanks are at K-distance at least \(s_0\) by the same reasoning. A shortest connection in K of the original ends costs at most \(h^{3\omega}\) and stays near S. The alternative walk along the flanks and this connection, simplified, gives the claimed failure. Selecting one such point per index gives a \(4s_0\)-separated list in K since its short balls stay in the respective disjoint initial balls. Thus this discards only \(o(h/L^8)\) indices.

Among the rest any first \(r/8\) portion reaching K-distance \(h^{1/8}/4\) from S uses \(\gtrsim h^{1/8}/s_0\) distinct incidences to \(D_*\). Use points separated in distance from S between \(h^{1/8}/8\) and \(h^{1/8}/4\), as in [the simultaneous distance proof](expander_long_turns.md#2-many-private-balls-at-a-common-deletion). If the point itself is in \(D_*\), charge an incidence there, for instance the incoming edge of its geodesic. Otherwise stop at the first hit of \(D_*\) on a path of length through \(10s_0\). Every charged ordinary neighbor before the last step belongs to that index's initial ball. Taking spacings above \(30s_0\) gives the distinct charges on one index. Across indices the choices with the point itself in \(D_*\) can be counted separately, since those points are in the disjoint balls. By (3) this discards a power-smaller number of indices.

Finally pair the two ends of each remaining initial portion as in the cited proof. Use X for the upper distance \(h^{1/8}\) and **\(R-(Z\cup T)\)** for the lower distance \(\lfloor r/8\rfloor\), retaining F sites that are still present there. The missing X incidences in this graph need not be few. Instead work in K for the wave and X for the return as in [the actual-low joint proof](expander_actual_lows.md#6-all-time-intervals-can-share-one-rank-payment). Count the missing K-star sites in the linkage graph as paid sites, by [localization of the time test](timed_inside.md#2-one-payment-including-the-active-exits). They number at most \(|F|+\sum_{D_*}\deg_K v\), since all sites of R missing a K incidence already belong to F. This is \(o(M)\) at total linkage price \(M\ge h^{1+2/5-o(1)}\). More explicitly the original weighted wave now pays both these \(b_I\) and the K rank defect. At a subpower generator scale the latter is \(o(h/L^8)\) by [the low-count calculation](expander_actual_lows.md#2-the-charge-on-a-width-block). We can even pay this and \(z_K=O(h)\) at **every** short interval, since the rank j of the linkage is \(\gtrsim h/L^3\) and those intervals have polynomial length. Nonterminal incidence tests and private markings refer to K. All updates are in \(R-(Z\cup T)\).

The [longer-return argument](expander_long_turns.md#1-paying-for-longer-returns-on-the-linkage) at \(\epsilon=1/4,\mu=1/8,\tau=\omega\) therefore gives the prohibited degree bill inside K. This proves the asserted no-crossing property.
## 4. The local graphs and the payment threshold

Use [the same link graphs](expander_compact_tail.md#3-retaining-all-components-behind-nonzero-positions) now in \(R-Z\), writing \(F_i\) for the graph on \(C_i\) and all components attached to its nonzero positions, with their edges to \(C_i\) and the chords meeting a nonzero site. Its zero positions form \(Q_i\). Except at the discarded links, the open interiors are disjoint across different i. Every R edge incident to \(F_i-Q_i\) is retained or goes to Z.

These link graphs still meet B only in the old opening and poles. As there, any included component containing another B site would have an incidence to T elsewhere, by following a passage of the other old link to a different pole. They also meet P only in this same opening or poles and the groups attached there. Otherwise follow the path from an offending P site in its first-round group to that group's B joint. It cannot hit \(C_i\) earlier, by the extra restriction in §2, and the joint is outside the allowed part of B. Either it meets another T site or extends the component to the excluded B site. This verifies the restriction for **all** paths within \(F_i\). Thus the shortest price between the poles within \(F_i\) is \(\ell_i\) by the joint minimizing choice. A shorter path would have been a legal substitute, disjoint from the other representatives even on links later discarded.

Write \(D_R\) for the union of F and all original K-low sites remaining in R. Fix a sufficiently small constant \(\gamma>0\) for the damaged service bound below. Call i expensive for the stage if
\[
                   |(V(F_i)-Q_i)\cap D_R|\ge\gamma\ell_i .
\]
If there are \(\lfloor h/L^3\rfloor\) or more such indices, make one payment step as in §7. Otherwise discard all of them, leaving only \(O(h/L^3)\) old links discarded in total at this point.
## 5. Testing the through cores and the actual colors

Suppose a stage does not pay. In the [through-core test](expander_compact_tail.md#4-the-whole-through-core-is-affordable) take \(J_i\) the union of pole paths in \(F_i\). Charge \(b_i\) marks including all zeros, the sites of \(D_R\) there, the sites reaching Z by an incidence, and the joints of hanging components. Each such component either contains an element of \(D_R\) or reaches Z. Otherwise it would be a nonempty part of K with just one exterior joint. No hanging component contains zeros and its joint is not a pole, as in the cited proof. Thus
\[
                  \sum_i b_i\ll |U|+|D_R|+\sum_{z\in Z\cap K}\deg_K z
                                     \le h^{1+1/8-\eta_2}
\]
for some \(\eta_2>0\), counting contacts at any poles only as zeros. Remove the \(o(h/L^3)\) links with \(b_i> h^{1/8}\).

We still have \(|J_i|=O(1+b_i)\). Indeed all K-star losses and lows in \(J_i\) are marked. Its actual nonbridge blocks have at most \(b_i+2\) low sites each. Its block tree is a chain, so the two chain contacts are the only possible additional losses within a block. The global short-rank bound in [the low-count test](expander_actual_lows.md#2-the-charge-on-a-width-block) gives full short span on these blocks through \((1+b_i)n^{o(1)}\), uniformly: at any fixed small positive power in place of the subpower factor, use the rank exponent making both terms less than \(1/2\), or all cycles if the threshold exceeds the order. These block cycles generate all cycles of \(J_i\).

For the marker completion add only the cycle using \(C_i\) and the marker if a pole edge was absent. When present the actual edge itself serves as marker. Thus full generation in the completion costs \((1+b_i+\ell_i)n^{o(1)}\). Use the [edge wave at that marker](expander_cell_wave.md#3-a-local-unit-change-reached-cheaply), with all components kept as in the through-core proof. The rank argument uses the completed graph, and the private test is in the physical K with only actual incidences. A violation of the stated size bound yields unit prices through
\[
                  (1+b_i+\ell_i)(1+b_i+\ln n)n^{o(1)}
                                 \le h^{1/4+o(1)}=o(r).
\]
This contradicts stabilization exactly as before.

Call a hanging component clean if it misses \(D_R\). Its open sites retain all K stars in the local test with contacts restored. We claim that, after another \(o(h/L^3)\) old link exclusions, **all clean hanging components** have every true joint-to-Z proper price below \(h^{1/4}\). Use the [individual fold and same-label partner proof](expander_compact_tail.md#5-hanging-prices-with-each-actual-last-label-tested-separately) just for the clean components, with the extra verification below. Delete the bounded number of links of order at least \(N-3\). An unsuccessful individual fold at a clean hanging component still gives a true power between Z sites, so only \(O(|Z|\ln n)\) more links need be excluded. The fixed-label comparison tests in X give the absence of an interval of width s through \(r/100\) on each genuine last list, after at most \(|Z|\) further exclusions.

### Obtaining an inexpensive first route
Take a subpower scale \(s_K\) on K with \(\tau_{s_K}(K)=o(h/L^8)\), as before. Only \(o(h/L^3)\) old links can have a clean hanging component without a proper route through price \(s_K\) from its joint to any true last label. Select one failed component per such link. At its joint count modulo two all incidences to the component. This functional vanishes on every \(s_K\)-short cycle: an odd count at that joint requires a proper route from it to a different contact of the component, necessarily a Z label.

All the selected joints are connected together in K off the selected open sets and off Z. To see this, connect each joint to an old pole through its own \(J_i\). B itself misses the selected open sets. In fact a B site inside one such component would be in the old opening of i. The two directions of an old passage through it lead to different poles. Cut both at their first T sites. Before the hits the paths stay in one included component of \(R-(Z\cup T)\), so these are two disjoint approaches off the starting site to \(C_i\), impossible at a hanging component with one joint. Thus B connects all the required poles.

At each selected component choose one actual last label and any proper route to it. For two choosing the same label, taking these routes and the connection between their joints produces a binary even set with functional values one at those two indices alone. Thus the simultaneous functional rank is at least the number of selections minus \(|Z|\). This is at most \(\tau_{s_K}(K)\), proving the claim. This parity argument has used K only and does not require global full short span there.
### Localizing the color comparison

We detail the use of [the colored rate](shared_rank_rate.md#1-inequality), since K itself need not have subpower damage. Use a remaining clean hanging component with one true price at least \(D=h^{1/4}\). Its individual successful fold is of strict order with only the joint and merged last vertex potentially below degree three. Its block chain has total shortest length through \(s_K\), verified above. Choose a nonbridge block A with terminal maximum at least \(D/s_K\), fixing shortest prices elsewhere. These changes preserve a common last color when that block is not last. If it is last, the true color is determined by the final incidence. One can split a single color further into the two individual incidences without losing the separate interval denials.

Now use A itself as the 2-connected physical host. It has just its two possible bivalent poles and hence subpower short span and bisection by the same bounded-damage inputs as in [the two-color proof](shared_rank_colors.md#2-a-single-ordinary-block-and-the-two-ending-colors). All its internal sites are genuine K sites. In a parallel root or with a direct pole edge, take a component carrying the indicated maximum. It has a true bypass in A, and the ordinary rate applies at cap \(D/(2s_K)\) up to rounding, since its last incidence is fixed if the block is last. Otherwise use [the upper rigid case](shared_rank_colors.md#3-the-upper-rigid-case) directly with the two actual incidences as colors. The least terminal price of A is already at most \(s_K\). Its formal marker is used only for connectivity and time, as in [the marker verification](shared_rank_colors.md#4-a-marker-used-only-for-connectivity-and-time). In the smaller logical circumference case every proper interior ordinary child has its real bypass within A by 2-connectivity after removing the logical marker. Its terminal tests are again in A, where all required rank and bisection inputs hold. Thus no step requires pointwise subpower bisection in K.

This is exactly the rate calculation at \(D\ge n^{\beta/8}\), with the preliminary cheap chain price \(s_K=n^{o(1)}\). In particular the ordinary child cap there is at least \(\sqrt D\ge n^{\beta/16}\), and \(J'=\lceil32/\beta\rceil+5\) pays the two-color exponent. The obtained receiver is internal to A, so the physical degree counted is also present in K, even if one chain end represents a merged label. As the separate interval widths are below s, the degree is at least \(h^{1/4-J'\omega-o(1)}>h^{3/16}\). By (3) or the initial high-degree assumption applied directly to these different receivers, this excludes all but \(o(h/L^3)\) old links carrying any such large clean price. This proves the claim about clean hanging components.

## 6. The error in damaged service

Keep the current strings and the proof of [affordable offers](expander_compact_tail.md#6-power-offers-on-the-current-graph), with the following changes. Ignore all hanging components that are not clean, and at all sites of \(D_R\) require no offer. At an internal bivalent of \(J_i\) away from zeros and \(D_R\), a required decoration is a direct incidence to Z or a clean hanging component. The exceptions arising from unclean hanging components are paid by distinct sites of \(D_R\) in their open sets. The exterior of a through-core site off these exceptions is indeed restored, since no K deficiency or missing K incidence remains there. The successful fold at a current string uses only the graph of its through cores, the chosen clean decorations and the recorded real ends of their last incidences. A failure gives the same actual power projection at a matching of current links and costs \(O(|Z|L)\) sites.

On a retained string let \(l_j\) be the sum of its old representative lengths, the minimum by the constrained choice and the projection check of §4. The total number of exceptional bivalents is at most
\[
                    2 l_j/g+\gamma l_j .
\]
Thus on the actual service passage of length \(a_j\ge l_j\ge g\) the loss bound is \(110 a_j/s+O(1+2 l_j/g+\gamma l_j)\). Take \(\gamma\) sufficiently small for this to cost less than \(0.1a_j\) at large h. The service theorem allows arbitrary missing bivalent decorations at these exceptional sites. No unclean component need be traversed.

All choices therefore fit the original short prices of the compact-tail proof. The \(O(h/L^3)\) old link exclusions from the payment threshold have negligible cost here, since the current skeleton has bag size \(\gtrsim h/L^2\) by the sharper terminal retention in [the matching supports](expander_wired_fan.md#2-working-graphs-geometric-trials-and-terminal-counts). Every old link can occur in at most one selected string. Thus [the optional power proof](expander_compact_tail.md#7-closing-at-the-actual-prices) gives a forbidden cycle in X. Every stage that can be started must consequently pay at §4.
## 7. Deleting the paid interiors

At a payment keep \(t=\lfloor h/L^3\rfloor\) of the expensive links. Put
\[
       m_*=\sum_{i\ \mathrm{kept}}\ell_i,\qquad
       O=\bigcup_{i\ \mathrm{kept}}(V(F_i)-Q_i),\qquad
       Q=\bigcup_{i\ \mathrm{kept}} Q_i .
\]
The removed sites in O are different across these selected open sets, even at incident links. Every previous active site inside O will be removed too. We have
\[
       |O\cap D_R|\ge\gamma m_*,\quad m_*\ge gt,\qquad
                 |Q|+|Z|\le 2m_*/g+O(h/L^7)=o(m_*).
\]
Every neighbor of O in \(R-O\) is in Q or Z, since every incidence off a zero site in \(F_i\) is retained or goes to Z. Replace
\[
          R\ \text{by}\ R'=R-O,\qquad
          F\ \text{by}\ F'=(F\setminus O)\cup Q\cup(Z\cap V(R')).
\]
The active list still contains every site of \(R'\) missing a K incidence. In particular neither the number of deleted ordinary vertices nor the number of physical sites behind a removed earlier barrier is charged by itself.

Use the potential equal to the number of original K-low sites lost from R minus \(|F|\). It starts at zero and is at most \(z_K\). This step increases it by at least \(\gamma m_*-|Q|-|Z|\ge\gamma m_*/2\). A site in both lists may help twice, which is harmless for the lower bound. Consequently all payments through this step satisfy \(\sum m_*=O(h)\). Uniform divergence of g makes **all** insertions into F together \(o(h)\).

It remains to check the direction of the giant, because R may have lost many whole components. P has at least \(3h/4-o(h)\) current terminals from A. By the extra P restriction in §4 the union of all \(F_i\) used in the payment meets at most \(O(tL^2)=o(h)\) of them: each old opening and its two pole groups together carry at most \(O(L^2)\) active terminals. Thus \(R'-F'\) still contains more than \(h/2\) members of A. No edge of \(K-F'\) leaves \(R'-F'\), by the incidence invariant. Its A-giant must therefore lie inside \(R'-F'\) because the giant misses only \(o(h)\) of A.

Formally allow a stage whenever \(|F|\le c_* h\) for a sufficiently small fixed \(c_*>0\) in the original matching guarantee and the giant position holds. All uniform estimates (including \(g\to\infty\)) hold on this larger input by the same deletion argument. The potential calculation above proves inductively that \(|F'|=o(h)\) and justifies the giant test at every step. Hence stages can continue while the contradictory hypothesis is maintained. This is impossible since each step increases a bounded integer potential. This proves (2) and hence (1).

All stars used to count the local degree sum are in K. No assumption that K, R or a cleaned trial was minimal has been used. The final obstruction is still compatible with low width, and does not give a ceiling on the order of a minimum.
[Finite controls](expander_low_tail_check.py) and [receipt](expander_low_tail_check.txt) test joint parity at repeated labels, the preservation of the physical terminal giant and accounting for deleted barriers, and the projection of off-block groups to their joints. The power transfer uses the [compact tail controls](expander_compact_tail_check.txt).

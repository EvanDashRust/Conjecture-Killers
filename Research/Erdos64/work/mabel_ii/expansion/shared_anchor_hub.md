# A single physical hub is necessary to suppress activation at a tested price

2 January 2027 UTC. If a terminal price band admits no traversal carrying a bounded k-adjustable network, a **single vertex of the original path** receives many private adjustable ears. The estimate allows the relative band size to decrease. We use [the localized anchored wave](shared_anchor_local.md) and [separation of private ears](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports). No bound on the actual terminal maximum relative to the tested price is assumed.

## 1. Statement

Use the ordinary, prescribed-edge or full two-contact setup of [the local wave](shared_anchor_local.md#1-path-and-price-data) with strict numerical comparison below N, ambient 2-connected simple dyadic-free X of order \(n\le2N\), and the inputs there for a fixed \(k\ge1\). Let P be an actual path of length m in the test. Denote the number of X sites below degree three by z, and the short-span codimension by \(\tau_s(X)\) as there. Put
\[
               R=\lceil C_k s\ln(2n)\rceil,\qquad s\ge3 .
\]
Let \(0<\eta<1/4\) and assume
\[
                  \eta m\ge C'_k(1+z+\tau_s),\qquad
                  \eta^4 m\ge C'_k R                           \tag{1}
\]
with sufficiently large fixed coefficients. Call an occurrence useful if its bounded two-contact network carries k independent unit choices on a genuine test path, with all their prices inside \([m-\eta m,m+\eta m]\). The location of the network and the path can be chosen. At a prescribed closing edge use path prices before adding it back.

If there is no useful occurrence, some P vertex h receives at least
\[
                         \boxed{c_k\,\eta^4 m/R}                \tag{2}
\]
different simple P ears, with positive \(c_k\) at the fixed inputs. Their following properties hold together.

* Their other tips are all distinct. Each is at P distance above \(\eta m\) from h.
* Every ear has a bounded adjustable network and all its k changes are possible at prices at most R on that same ear.
* They meet one another only at h, including the supports of those changes. The open supports miss all of P.

In particular the same lower bound holds on the degree of h in the working graph since the ears have nonempty open parts. In a full two-contact piece of strict order with all open vertices full, h cannot be one of the exterior labels once the count exceeds two. A label of degree three or more there would leave at most one other deficient vertex, pruning it first if a leaf, against one-defect comparison.

For example write \(\Delta\) for the maximum working degree on P. A useful occurrence is forced within additive error
\[
                    O_k\big(1+z+\tau_s + m^{3/4}(R\Delta)^{1/4}\big)       \tag{3}
\]
whenever this displayed order is sufficiently small compared with m. Indeed take \(\eta\) to be a sufficiently large constant times the expression in parentheses divided by m. At bounded z and polynomial m, one may choose \(s=n^{o(1)}\) with \(\tau_s=0\) under [the fixed-power inputs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) by diagonalizing the exponents. Thus \(\Delta\le m^{1-\epsilon}\) for any fixed \(\epsilon>0\) suffices for activation at each fixed k and every fixed relative band there. With [the ordinary mesh](metric_jump_mesh.md) one can first choose an attained price close to any target between the ordinary extrema subject to the mesh's scale assumptions. This does not prescribe an exact total price.

## 2. Matching at very close physical tips

Call a P ear active when it has the k changes above with the **whole** off-P support order and all indicated prices at most R. Include its chosen route, its bounded network and its tips when checking disjointness of active ears. Ordinary ears of price at most R need not have any change. They include single chords, subject to the working edge convention. Take R large enough for [the wave selection](shared_anchor_local.md#2-the-localized-wave), including its support bound.

A failure of useful activation excludes immediate adjustability on P, since a bounded substitution changes the price by \(O_k(1)\). It also implies every active ear has span above \(\eta m\), since replacing the P interval by the options would otherwise work.

If a vertex-disjoint family of active ears joins two given disjoint coordinate intervals of lengths at most \(d=\eta m/100\), their matching order is reversed. An increasing pair gives one reversal, omitting at most \(2d\) and adding at most \(2R\), with k changes on one of the two ears. Furthermore their open supports are at pairwise distance greater than \(20d\) off P in the working graph, by [the connector proof](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports). In particular **one ordinary R-ear can meet at most one of those open supports internally**. This includes ordinary ears with no activation.

Take four disjoint intervals in P order, each of length at most d. If five disjoint active ears link the first and third intervals then there cannot be two disjoint ordinary R-ears linking the second and fourth. The same holds on exchanging which link group is active. Indeed keep the two ordinary ones and two active ones missing their open parts, possible by the preceding paragraph. The two active ears have reversed order, while the two ordinary ones may have either order. The [three path rows](shared_anchor_matching.md#4-actual-third-destinations) apply to these eight tips. Each uses both active ears, costs at most \(4R\) beyond its P portions and omits at most \(4d\) P steps. This gives a prohibited useful occurrence. The proof needs different actual tips on each side. They may be arbitrarily close on the normalized axis. A slight lengthening works as well as a slight shortening.

## 3. A shortest separation in bins

Increase \(R\) so that every output of [the localized wave](shared_anchor_local.md#2-the-localized-wave) is eligible as an active ear if it ends on P. Let \(A\ge1\) be the constant in its inequality (2). Use \(C'_k\ge10^{16}A^3\) in (1), increasing for any fixed small thresholds. Divide the P vertices in order into bins of \(\lfloor l\rfloor+1\) positions, with a possible shorter final bin, where
\[
                 l=\eta m/(1000A),\qquad
                 H=\#\text{bins}\le2000A/\eta .
\]
Call a bin pair rich if it has five vertex-disjoint active ears, including both actual tips and all the support sites in the disjointness test. No diagonal pair is rich since spans exceed \(\eta m\).

If no pair is rich take all P positions as a region J. Otherwise take a rich pair of smallest difference of bin indices, and let J consist of all the positions in bins strictly between its two bins. We have \(|J|\ge\eta m-2(l+1)\) even in this latter choice. Every bin pair within J or from J to either of the two defining bins fails richness by minimality.

A bin pair from J strictly beyond the two defining bins has no two disjoint ordinary R-ears, by the crossing argument in §2 with the chosen rich pair. Thus it too fails richness. This use of a **passive** crossing test will prevent charging a linear number of first exits outside J. The defining bins themselves are allowed as full error margins.

For every bin pair meeting J take a maximal vertex-disjoint list of active ears of size at most four. For each bin pair strictly crossing the rich pair also take a maximal vertex-disjoint list of ordinary R-ears, of size at most one. These choices need not be disjoint from one another between different lists. There are at most
\[
                          B_0=5H^2
\]
selected arms. Let Z consist of their open supports, B the set of all their P tips and \(B_*\subseteq B\) the set of tips of the selected active ears alone. Keep the support edges of all arms as a graph, deleting P when accounting for its open components. Ordinary single chords have empty open support. Initially there are at most \(B_0\) such components, each selected arm having a connected open part when nonempty. We have
\[
                  |Z|\le B_0R,\qquad |B|\le 2B_0,\qquad
                  B_0R\le 2\cdot10^{-9}\eta^2m/A .             \tag{4}
\]

## 4. The localized wave can always restart

Allow Z and B to grow by adding the new open supports and all their P tips. The list \(B_*\) stays fixed. Keep both ends of P blocked as well. At any step use
\[
                       I=J-(B\cup\{\text{ends of P}\}) .
\]
In (2) of [the wave proof](shared_anchor_local.md#2-the-localized-wave) take its extra mark list empty. One may there count **only** boundary sites reachable by a P edge or by an R-ear *with open part avoiding Z*. Indeed all the witnesses of the proof stop at the first terminal of \(P\cup Z\), so all the actual P positions counted outside I are reached that way. Use the graph on P with this restricted edge rule at the current Z.

Its boundary of I has size at most
\[
                           |B|+2+2(l+1).
\]
An ear from I to a position off J and outside the two defining bins, with both tips outside B and open part missing Z, would contradict the maximal ordinary list at its crossing bin pair. All other exits go to a blocked position or a margin bin. If J is all of P there is no crossing to check.

Carry out
\[
                      j_*=\left\lfloor\frac{\eta m}{10^4 A R}\right\rfloor
\]
steps. Before any such step
\[
                   |B|\le 2(B_0+j_*),\qquad |Z|\le (B_0+j_*)R.
\]
By (1),(4) and \(A\ge1\), we have \(|I|>\eta m/2\), whereas the right side of the localized wave threshold with this boundary is below \(\eta m/10\). Thus an adjustable path starts at a new I site and reaches P or Z. A P arrival **must** be in \(B_*\). Otherwise the new active ear would be vertex-disjoint from the selected active list for its bin pair, since its open support avoids Z and its starting tip is unblocked. This contradicts maximality. All costs and all open support counts are at most R.

## 5. A bounded charge per open component

At a P arrival count a new open component and record the ear. At a Z arrival the new support attaches to just one current component and never merges two. As in [the private extension](shared_anchor_wave.md#4-preserve-privacy-and-stop-at-previously-used-sites), the new arm with its options can continue to **any** earlier P tip of that component by one fixed path with cost at most the current \(|Z|\). The new start was never used before. The concatenation is simple through every adjustment, and is internal off P. Its price is at most \(R+|Z|<\eta m\). If the old tip and the new start were within \(\eta m\) of one another, replacing this short P interval would give the excluded useful occurrence.

Consequently the newly charged starts in any one component have pairwise P separation above \(\eta m\), even if its initial seeds were overlapping. At most \(1+1/\eta\) new steps are charged there, including its creation if new. If N' steps were recorded as new ears at P, it follows that
\[
          j_*\le(1+1/\eta)(B_0+N'),\qquad
                N'\ge\eta j_*/4 .
\]
For the second bound use \(j_*\ge\eta m/(2\cdot10^4 A R)\) and (4). Every recorded step ends in the fixed \(B_*\) of size at most \(2B_0\). One site therefore receives at least \(\eta j_*/(8B_0)\) recorded steps, which gives (2) since \(B_0\le 2\cdot10^7 A^2/\eta^2\). All those steps have private open supports as they were created separately before adding them to Z. Their new starting tips are distinct and cannot be old arrivals.

This argument allows an actual high-degree site to receive the entire reported list. It does not turn the different ears of that list into independent choices on a path through that one site. It also gives no proof here that one of those ears must itself have price comparable to its P span. The underlying obstruction is a family of affordable marked approaches at a **single** physical vertex.

The [first-hit checks](shared_anchor_check.txt), [localized tests](shared_anchor_cut_check.txt) and [four-link tests](shared_anchor_matching_check.txt) address the local operations. The [bin and growth checks](shared_anchor_hub_check.py) with [receipt](shared_anchor_hub_check.txt) test the finite separation choices and integer charges.

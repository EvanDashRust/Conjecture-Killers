# Only successful two-label attachments survive the price recurrence

1 January 2027 UTC. This is a different route to the conditional logical ceiling. There is **no half-density test, at any price**. The requirements are structural control of repeated attachments and of the degrees in the high adverse bands, and a fixed comparison below those bands. The new step is to bound the price of a failed fold by passing to a much higher threshold and charging the nonadverse edges in that passage separately.

## 1. Setting and conclusions

Use a rigid opening X on n anchors with a real circuit of at least \(cM\) steps, strictly below N, with the [qualification for terminal paths](../astra63/clipped_routes.md#1-scope). Write \(G=X+e_0\) for the simple 3-connected completion. Work with all true slot maxima p and signed excesses E. A slot of price one may instead be restricted to its actual unit at the outset, with this same choice throughout. This keeps the logical anchors and their full logical stars, at least three physical incidences at every unmarked anchor, and every retained interior star.

Take a sufficiently small fixed \(\gamma>0\). A high band at dyadic s consists of
\[
                      F_s=\{e:s\le p_e<2s,\ E_e<\gamma p_e\}.
\]
Let \(m_s\) be its maximum matching size, \(\Delta_s\) its maximum degree and \(H(t)=\#\{e:p_e\ge t,\ E_e<\gamma p_e\}\).

For two different real labels y,z consider the [chambers](chambers.md#1-definitions-and-result) at this pair with mark in \(F_s\). Require their open regions and joint x to miss the marker ends, and call one **successful** if merging y,z on that chamber with x, keeping all slots from or inside the open region and no edges between contacts, leaves a simple dyadic-free graph. Put \(J_s\) equal to the maximum number of such successful chambers at one pair with mutually disjoint interiors **and joints**, all off y,z. For an upper bound it suffices to test one chosen maximum matching of \(F_s\) as the allowed marks in this definition. The merging is an individual comparison only.

There are a fixed integer A and a fixed starting scale, depending only on the comparison data, with the following bound for every fixed integer \(a\ge2\):
\[
  \boxed{\quad
      m_s\le C_a(1+\log(2s)+J_s)^A
                       \big(1+n/s+H(s^a)\big).
          \quad}                                                         \tag{1}
\]
There is **no** factor involving the global price logarithm in (1). For instance A can be taken to be \(6\cdot10000k\), where k is the absolute number of comparable adverse marks needed by the donor test, increased to at least five.

Consequently for any fixed \(\eta>0,B<\infty\), if
\[
             \Delta_s(1+\log(2s)+J_s)^A\le B s^{1-\eta}                  \tag{2}
\]
in every band beyond a fixed floor, then \(H(t)\le C n t^{-\eta/2}\) above a sufficiently large fixed floor, taking \(0<\eta<1\) by decreasing it. In particular bounded \(J_s\) and any bound \(\Delta_s=O(s^{1-\delta})\), \(\delta>0\), suffice. A more direct exception rule at §5 avoids estimating \(J_s\) on individual edges outside a chosen remainder.

For the M ceiling fix the cheap cutoff and positive comparison **first**. Assume the high tests (2) with their fixed parameters. Require the fixed test on the intervening bands below a sufficiently large fixed threshold as specified in §4. Then M is bounded. Applying this premise hereditarily at the qualified maxima of [the transfer argument](hereditary.md#3-stronger-transfer-without-the-parallel-premise) removes a terminal restriction on the initial root. The size of the finite band has not been computed.

## 2. The high-price detour cannot mostly consist of arbitrarily expensive positive edges

For each large dyadic s delete only the \(H(s^a)\) adverse edges above the higher threshold. Mark their ends and the marker ends, padding to at least three sites. The remaining real graph is 2-degenerate, with fewer than \(2n\) edges, by the strict physical comparison. It has
\[
                         O(1+H(s^a))\text{ bridges}.                        \tag{3}
\]
This is [the marked block count](../astra63/nonisolated_layer.md#4-the-block-count-in-a-prefix); every unmarked star is intact in the original 3-connected graph. No assertion of 3-connectivity for this deletion is made.

On all remaining simple cycles the sum of the best interval excesses is negative, by using one independent interval per edge and dyadic avoidance. Every remaining negative term costs at most \(s^a\), even using just its minimum singleton. Take a uniform even set and decompose into simple cycles, giving each nonbridge inclusion probability \(1/2\). Thus
\[
     \sum_{\substack{\text{remaining nonbridges}\\E_e\ge\gamma p_e}}
                       p_e\ \le\ 2n s^a/\gamma .
\]
The number of original real edges with \(p_e>s^{a+1}\), with no qualification on E, is therefore
\[
                         O_\gamma(1+H(s^a)+n/s).                          \tag{4}
\]
Indeed the removed list and bridges pay (3), and every remaining edge that high must be positive. The construction in this section is for a count only. In the packing step next we restore the entire original G.

## 3. Active joints at every vertex cut

Use a maximum matching in \(F_s\) as marks. Write \(\nu=\nu_k\) for its integral packing value in G. By [the fixed-number donor calculation](inverse.md#2-the-payment-with-a-fixed-larger-number-of-terms), every simple real cycle using j of these marks with \(j\ge k\) has at least \(\beta s j\) logical edges. In detail [signed pricing](../astra63/logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess) permits \(R d_e\le p_e/2\) at all sufficiently large adverse edges, R now the fixed donor ratio. Actual unit differences and linear excess cardinality give endpoint losses \(O(s)\) on the marked sum by uneven interpolation. Keeping the full exterior, the donor compares its logical length to this surplus. The argument is on the original slots if price-one edges were restricted, since no such edge is marked. An edge-disjoint packing uses the marker on at most one cycle, contributing \(O(1+M/s)\) marks by the qualified simple-path clipping test. Thus
\[
                               \nu=O(1+n/s).                              \tag{5}
\]

Let S be **any** cut of at least three vertices and use the [return core on a base in \(G-S\)](transversal.md#2-connecting-a-set-of-sites-to-itself). From every active joint x choose its private off-core component D with a mark f internal or joining it to x. The different \(D\cup\{x\}\) are disjoint. Discard at most two containing marker ends. At the others fold all the actual S neighbors together, keeping D and x with the genuine slots, excluding any edges between contacts. There are at least two S neighbors by 3-connectivity. At success the merged terminal has exactly two incidences and x at most two, by [the one-defect comparison](chambers.md#5-physical-returns-and-the-marker). Thus there are precisely two S sites y,z, one physical incidence at each, and both reachable through f by [the two-exit rule](connectivity.md#3-what-a-component-or-a-private-attachment-can-offer). These are successful chambers of the specified kind.

A failure gives a true power path, allowing two, between distinct S sites through the retained system, possibly using x. It has no other S visits. Each logical edge used is traversed as a whole slot. At a given power there are \(O(|S|)\) such paths by [equal-power projection](../astra63/many_hub_fans.md#charging-witnesses-on-different-hubs). Indeed two with the same pair would double to a dyadic, and a projected dyadic would lift. All supports off S, including possible x's, are disjoint. Above physical price \(s^{a+2}\) a path has more than s logical steps or contains an edge counted by (4). Hence there are just \(O_\gamma(1+H(s^a)+n/s)\) such higher failures. Summing the lower powers now costs **\(O_a(|S|\log(2s))\)**.

For the successful joints only, take a maximum disjoint pairing in the core. Extend each path via both prescribed marks to different real labels. Use [the small list of sets](label_sets.md#2-recording-a-small-list-of-sets) with \(l=\lceil k/2\rceil\). Apart from \(O_k(|S|+\nu)\) suppliers, one of the two label pairs of each supplier is on a list of \(O_k(|S|)\) pairs. Each such pair can account for at most \(J_s\) suppliers, by the privacy just verified. Thus the pairing number is \(O_k((1+J_s)|S|+\nu)\). A Gallai cut in the core and \(c(G-T)\le2+2|T|\) now bound the number of successful joints by \(O_k(1+(1+J_s)|S|+\nu)\). The cut separates the remaining joints also in \(G-S\), as established in the core proof. Success is required only for the original chambers before this auxiliary cut.

Combining, the active count for every S and base is at most
\[
            C_a\,L_s\big(|S|+R_s\big),\qquad
       L_s=1+\log(2s)+J_s,\quad R_s=1+n/s+H(s^a).
\]
The rest is [the integral path-pair induction](any_k.md#2-two-real-receiving-sites) with the component bound and these \(L_s,R_s\) in place of \(L_2,1+\nu_k\). Explicitly the cut on p reference paths costs \(O_a(L_s(R_s+p))\). At the first pairing, \(p_i=O_a(L_s(R_s+t))\) for pairing size t. In the even case the second pairing's cut costs \(O_a(L_s(R_s+p_{i+1}))\), hence at most \(O_a(L_s^2(R_s+p_{i+1}))\) active joints. This gives \(p_i=O_a(L_s^3(R_s+p_{i+1}))\) in all cases. Start at \(20000k\) by [the path bound](four.md#1-fixed-k-on-a-path-family) and (5). The number of iterations is fixed. This proves (1).

## 4. The recurrence and the fixed threshold

At every large s a maximum matching gives the cover by its ends, so by (1)–(2)
\[
                  |F_s|\le C_a s^{1-\eta}\big(1+n/s+H(s^a)\big).          \tag{6}
\]
The original upper price satisfies \(p_{\max}=O(n\log^C(2n))\) by the [circuit price bound](smooth_slices.md#1-result-and-scales), since each real edge lies on a real cycle and \(M=O(n)\). Hence for nonempty bands \(s^{1-\eta}\le C n s^{-3\eta/4}\). Fix \(a>6/\eta\). We show \(H(s)\le Dn s^{-\eta/2}\) by descending induction over dyadic s, starting above the last band. In (6) use the proposed bound already proved at \(s^a\), a strictly larger dyadic. This gives
\[
              H(s)=|F_s|+H(2s)
              \le 2^{-\eta/2}Dn s^{-\eta/2}
                 + C_a n s^{-3\eta/4}+C_a Dn s^{1-\eta-a\eta/2}.
\]
Both last terms together fit the unused fraction of \(Dn s^{-\eta/2}\) above a fixed scale, first taking \(D\ge1\). Empty bands need no other estimate. This proves the tail uniformly, enlarging D and rounding thresholds for other t if desired.

Fix a cheap cutoff \(J_0\) for the marked comparison, and use the small fixed \(\gamma\) above. Take its marked constant \(C_0\) in \(n\le C_0(1+z)\) by [marked loss](../astra63/marked_slot_loss.md). Choose a fixed dyadic T above the tail floor with \(2C_0D T^{-\eta/2}<1/2\). If every edge of price below T passes the fixed choice (cheap, actual unit, positive interval of margin \(\gamma\), or a guarded exact donor qualification with its own fixed data), delete the high adverse edges, marking their ends. The guarded comparison must be included when choosing \(C_0\). Then
\[
                           n\le C_0(3+2H(T)),
\]
giving the claimed ceiling. Equivalently a sufficiently small fixed fraction of n endpoints of intervening failures can be allowed. The constants of (1) did not presuppose a bound on the size of the intervening band.

## 5. Allowing an exceptional part per band

One can split \(F_s\) at each large band into two parts. On the first assume (2), measuring \(\Delta_s\) and the permissible chamber marks on just this part or its chosen matching as appropriate. On the second require **at most** \(C n s^{-\eta}\) distinct edges. The proof still goes through: use all adverse edges in H and (4), apply (1) to just the first part, and add the count on the second part to (6). It is not enough here to bound only the number of endpoints of that second part unless the resulting edge count also follows.

The count distinguishes a failed fold from a genuine two-label arm. Only the latter can escape the power projection at a small label budget. Very high positive edges on a failed fold are paid by (3)–(4), independently of any degree bound away from designations. The method still allows arbitrary repetition on two successful labels or high marked degree at a single site to obstruct (2).

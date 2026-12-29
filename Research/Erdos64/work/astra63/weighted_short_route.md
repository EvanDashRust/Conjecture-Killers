# Geodesics with a linear budget of extra edge weights

29 December 2026 UTC. This is an alternative way to complete [short-route agreement](short_route_agreement.md), retaining the power saving on the original damaged sites. The new metric is used only for comparisons between positions on a geodesic. No weighted walk in that metric is asserted to be a physical path of its numerical length.

## Result

Use a finite connected logical subgraph G of a finite simple 3-connected host, with genuine private slots and a simple dyadic-free physical expansion of order at most N as in [uncapped logical detour](uncapped_logical.md). Prescribe distinct terminals. Let p tend to infinity and bound from above the actual maximum terminal price. Count by z the logical sites missing any host incidence, and assume \(z=O(p^{1-\epsilon})\) for some fixed \(\epsilon>0\). On each retained edge let \(p_e\) be the true maximum slot price. For any fixed C, give the edges auxiliary weights satisfying
\[
                  1\le w_e\le C p_e,\qquad
                    \sum_e (w_e-1)\le C p .
\]
**Claim.** A shortest path P for these weights has \(o(p)\) logical edges. Its weight can be comparable to p. The weights need not be integers.

**Application.** Suppose in addition two edge-disjoint logical paths join the terminals. The minimum physical terminal price is \(o(p)\). In particular at a growing rigid opening with its marker omitted the actual terminal maximum cannot stay within a bounded factor of its minimum. This application also uses [bounded-ratio signed surplus](bounded_ratio_surplus.md). The geodesic claim itself needs only the uncapped theorem and its dependencies.

## 1. The choice of weights for the application

There is a simple short terminal route A, meaning \(|A|=o(p)\), by the claim at unit weights or by the original uncapped theorem. Write \(d_e\) for the true minimum on e, and \(d(S)=\sum_{e\in S}d_e\). We show that any \(E\subseteq A\) avoided by some simple terminal route has \(d(E)=o(p)\), uniformly.

Suppose \(d(E)\ge c p\) for a fixed \(c>0\) on a subsequence. For every simple terminal route S use [the even-set estimate](short_route_agreement.md#1-the-cost-of-a-circuit-union) on \(A\triangle S\). This gives
\[
    c p\le d(E\cap S)+d(A\triangle S)
         \le d(E\cap S)+(2\eta/\gamma)p
                      +(C_\eta/\gamma)(|A|+|S|).
\]
Indeed the total maxima on the symmetric difference cost at most \(2p\). Choose \(\eta\) small in terms of c. For a fixed \(c_1>0\) and all sufficiently large p,
\[
             L(1)\ge c_1 p,\qquad
       L(t)=\min_S\big(|S|+t\,d(E\cap S)\big).
\]
At every \(t\ge1\) we have \(L(t)\le p\) from the avoiding path, which need not be short. Take an integer \(K>4/c_1\). For some \(t\in\{2,4,\ldots,2^K\}\),
\[
                         L(t)-L(t/2)\le p/K.
\]
At a minimizer S for \(L(t)\) the left side is at least \((t/2)d(E\cap S)\). Consequently \(|S|\ge c_1p-2p/K\). But S is a shortest path for weights \(1+t d_e\) on E and one elsewhere. These satisfy both cost conditions of the claim with \(C=1+2^K\), since \(d(E)\le p\). This proves the desired contradiction. With two edge-disjoint routes every edge of A is avoided by at least one of them. Thus \(d(A)=o(p)\), giving the application.

## 2. Moving split in this metric

Suppose conversely for the proof of the geodesic claim that the number n of steps of P satisfies \(n\ge\delta p\) for a fixed \(\delta>0\). Necessarily \(n\le p\), since the logical route lifts. Write f for distance from the first terminal in the w metric. At consecutive P sites its increase is the exact weight of that edge. In particular any path in G joining P sites has w-length at least their **index** separation on P. An interval will always be measured and partitioned by indices, not by w-length.

Use the [logical split](logical_geodesic_split.md#one-moving-split) with the [additional price test](uncapped_logical.md#2-one-more-test-on-a-child) on this single owner, normalizing counts by p. Choose the fixed splitting factor k sufficiently large that \(\log_k 9<\min(.001,\epsilon/2)\). Keep the logical hanging radius \(D^{1.02}\), logical hanging path bound \(D^{2.04}\), and physical slot maximum cap \(D^{5/4}\) at nominal size D as in that proof. We make the following further deletions.

* In the initial root and at each child **before** its own hanging tests, remove every edge outside P of weight above \(D^{.004}\) in the section or joining it to a listed exterior label. Mark its incident sites inside the section, unless already marked. Ignore such exterior incidences at marked sites. The deletions remain in force on descent. No deleted edge is restored at a later split. At a fixed scale the extra marks total \(O_C(pD^{-.004})\). Indeed the weight budget bounds the total number of offending edges by this amount. The sections are disjoint in vertices at that level, and every edge has at most two ends in them, even for an outside label which is a restored marked P site. Maintain only the component containing the whole current interval. Any resulting missing incidence of the original host is marked or goes to a listed label.
* At each new interval also mark its two ends, costing \(O_k(p/D)\) sites per generation. We do not use the two original outward edges of P at these ends as incidences to labels. This convention prevents a single very heavy edge of P from affecting the proximity check. The full **internal** interval and all its weights remain.
* Trim hanging components bearing marks and transfer marks as before. At the root, take the original terminal core first. Every initial interior slot costs at most p and there is no unmarked direction to an omitted site after trimming. Its physical cap follows from \(n\ge\delta p\), even after the new deletions. At a child, any new hanging component was in its parent's graph, so simple logical path bounds and the per-slot price cap needed to test it still apply. Discard a child with maximum through cost \(l>D^{1.005}\) as before.

### The rail separator

Use the [physical rail split](geodesic_slots.md#split-lemma) with the original \(D^{.92}\) omitted sites per gap. Its costs are now in weighted lengths for the comparison of paths. In particular use \(l_w\le C l\), and take B the maximum w-length of the tested extended circuits. The split applies with \(K=10+(l_w+B)/L\), where L is the gap length in omitted sites. Here are the metric checks.

* Every rung between separated rails has w-price at least L. No single edge joins them since an edge outside P costs at most \(D^{.004}\). All length comparisons in the ordered-rung argument are additions of lengths along the same simple passages. Thus the weaving estimate uses \(\lceil B/L\rceil+4\) as before. In a component used by two rungs the two same-rail returns have total w-price at least \(2L\). For the other ordinary components the defining same-rail test is at w-length \(L/3\). The packing and Menger counts are unchanged.
* In the second type, each of the two same-rail cores is within w-distance less than \(L/3\) of its own rail, by the original path argument. They cannot intersect and no edge joins them. A joining edge here would be outside P, since this component misses the intervening gap sites, and \(D^{.004}<L/3\). Thus the same two-neighbor regions and all their incidences exist.
* The common deletion of pieces bearing marks, and the accounting for the outside labels, depend only on this separation and on the weaving test. All unmarked stars include the required incidence in G except for listed contacts. Further deletions made on an interval site always have the mark convention above.

### Overlap and degree costs

Every site in a continuing terminal core has an approach to its interval of w-price at most \(Cl\), by taking a portion of a terminal path. Every retained hanging site has a logical approach to its joint of length at most \(D^{1.02}\) using only edges outside P. Thus every tested exterior label and every adjacent portion of a section can be reached from the interval within w-cost
\[
                         O_C(D^{1.024}).
\]
This uses the non-P weight cap on the final incidence. In particular the f-coordinate of the label is within that distance of the f-coordinate of some interval site.

For labels on P this implies index proximity, and for a shared off-P label it bounds the distance between two intervals by the sum of the two proximity bounds. A fixed label meets \(O_{C,k}(D^{.024})\) sections at this scale. Color the enlarged intervals in that many colors. Within one color take the longer weighted arcs of the test cycles between their extreme hits on P as simultaneous terminal substitutions. The physical maximum on each is at least \(1/C\) times its weighted length. Hence \(\sum B=O_{C,k}(pD^{.024})\). The cutoff \(B>D^{1.04}\) loses \(O_{C,k}(pD^{-.016})\) interval length per generation.

All other exponents can now be checked directly. We have \(K=O_{C,k}(D^{.12})\). The off-P label count is \(O_{C,k}(pD^{-.52})\) and its adjacent-section total is \(O_{C,k}(pD^{-.496})\). Therefore the P-label count is \(O_{C,k}(pD^{-.08})\), by summing the new terms
\[
                   O_{C,k}(pD^{-.08}+pD^{-.76}
                                       +pD^{-.496}D^{.24})
\]
geometrically. Its adjacent-section total is \(O_{C,k}(pD^{-.056})\). The price range in the physical fold is still \(O_k(D^{3.29})\), giving the same logarithmic projection charge. All openings use genuine slot prices and all power projections count powers in **physical** lengths.

The extra test for oversized physical slots in a small hanging component uses the same rank operation and actual prices as [the uncapped argument](uncapped_logical.md#3-the-extra-high-rank-discards). The rank links after trimming at the interval have at most \(2l\) logical edges by the original [first-return proof](geodesic_weak.md#shortening-disjoint-approaches). They have w-price at most \(2D^{1.009}\), since they have no P edge. The alternative radius test reaching the same final label h thus costs \(O_{C,k}(D^{1.024})\) in this metric.

In the charge for overlapping spans or repeated labels, use f rather than logical distance on G to locate common labels. The absolute difference of two P indices is at most the absolute difference of their f-coordinates. Selected large-arm returns each still earn \(D^{5/4}\) in physical price, so this loss is \(O_{C,k}(pD^{1.024-5/4}+pD^{-.49})\).

Consequently all ordinary losses down to any sufficiently large fixed lower scale T are \(O_{C,k}(pT^{-.004})+o(p)\). The internal mark recurrence is bounded by
\[
                  Z_{j+1}\le9 Z_j+O_{C,k}(pD_j^{-.004}),
\]
including the new weight deletions. Since \(\log_k9<\min(.001,\epsilon/2)\), their total at the fixed lower cutoff is \(O_{C,k}(pT^{-.004})+o(p)\). The physical order bound at fixed scale and localization on surviving sections follow exactly as in [the uncapped proof](uncapped_logical.md#4-physical-localization-at-every-fixed-surviving-cutoff). In particular we include the new marks in the outside boundary and retain the interiors of all slots at incidences of unmarked sites. The logical geodesic's lifted designations have length at most p and order at least \(\delta p\). The physical localization contradiction uses the designated paths and their bounded physical maximum ratio to their number of logical steps, not isometry in the unweighted logical metric. The weighted optimization there refers to its separate finite reward on designated physical edges.

## 3. Paying for the active intervals

By the same active-fraction diagonal argument, if \(n\ge\delta p\) there are active intervals of total logical length \(\Omega(p)\) at uniformly diverging scales D. Otherwise a positive proportion of surviving P is localized, which was excluded in Section 2. Their records are the actual successful three-contact W's, with approaches in the terminal core, a possible lead, all of W, and the two exit slots. Each interval has at least \(D^{.97}\) records with distinct starts a. The supports in that level are edge-disjoint outside P, and use no P edges. Count the entire W of each record and all edges in its approach and exits. Reuse of a label as endpoint does not reuse its incident edge.

At scale D discard records on which the total excess of w over one on those edges exceeds \(D^{.2}\). This discards \(O_C(p/D^{.2})\) records. If fewer than half remain in a section, set it aside at cost \(O_{C,k}(pD^{-.17})\) in total length at that level. The loss over the escaping scales is \(o(p)\).

In a remaining record, use either label h and let j be its inward contact in W. For the entrance u write \(B_{uj}\) for the actual terminal maximum inside W. Then
\[
                    B_{uj}\gtrsim D^{1.02},\qquad
 |f(a)-f(h)|\le 2D^{1.005}+2+
                  \operatorname{dist}_{W,\mathrm{logical}}(u,j)+D^{.2}.
\]
Indeed any fixed logical shortest path in W is included in the support just tested for total excess. The first estimate uses the original logical hanging violation. The [uncapped theorem](uncapped_logical.md) applies to W itself with its true slots and at most three damaged sites. Thus the logical distance is \(o(B_{uj})\), uniformly by subselection (bounded distances already suffice). We obtain
\[
                        D+|f(a)-f(h)|=o(B_{uj}).                 \tag{2}
\]
The approach giving proximity can differ from the passage priced at maximum.

Use a single arm to a P label in each section where one occurs. For the remaining sections assign one off-P label per record. Discard singleton occurrences at each scale, costing \(O_{C,k}(pD^{-.49})\) in sections left without starts, by the off-P label count. At any surviving start take the pair formed with a partner at that label. Choose one candidate per section. Carry the value V equal to the sum of its one or two inner maxima \(B_{uj}\).

Select greedily by decreasing V forbidding closed-span overlap on P or reuse of an off-P label. The maximum physical prices of the selected arms are feasible together on one terminal path, so their values sum to at most p. By (2) each selector pays for disjoint source intervals within \(o(V)\) of its own start, using f at both occurrences of any repeated label. This is in ordinary P positions, as f-distances dominate index distances. Therefore the selected and blocked sections have total logical length \(o(p)\), a contradiction. This proves the geodesic claim and the application.

## Scope

The edge budget condition is global on the extra weights, even if the physical expansion has far more than p sites. Only the proof of the application uses the fact that the weight is supported on one previous short path. The proof does not license deletion of an arbitrary hub's incident edges at unit cost, and does not show that a pole's distance is bounded when its maximum grows. The [finite checks](check_weighted_short_route.py) test the metric grid, weighted separator incidences on small graphs, and exponents. See the [receipt](check_weighted_short_route.txt). They are not a proof-assistant verification of the localization inputs.

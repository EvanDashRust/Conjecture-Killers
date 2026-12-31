# Pass 602 — Dense banks of long physical arms cannot remain regular at many hubs

31 December 2026 UTC. **Conditional price-bank obstruction.** The expensive-slot escape now has a quantitative dichotomy: with sufficiently cheap actual connections in a robust core, a large same-scale bank cannot have both wide actual intervals and uniformly small true minima and gaps. Even without an interval hypothesis, the ordinary dense menus cannot remain rich at too many different real exterior labels. The new count uses distance between large *sets of targets*, rather than the diameter of the whole core. This does not supply the missing geometric reduction of all high-volume slots to such arms.

## 1. Collaborator advances and an audit of the new tail

Mabel's [matched expansion labels](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ea46b15e52d96fe9879bdfaa079e695e4df28ac/Research/Erdos64/work/astra63/matched_expansion_labels.md) is a substantial strengthening of [Pass 601](Pass-601.md). A maximal matching between the omitted labels and the surviving logical graph lets her restore only the matched exterior labels with distinct representatives, losing expansion by a constant instead of the number of labels. Any surviving site adjacent to an unmatched omitted label is itself matched, so its possible lost star is paid just once. For logical expansion \(\alpha\), true open volumes \(v_e\), and \(f_B\) original marked sites or anchors incident to a slot with \(v_e>B\), she proves under the one-defect order comparison
\[
 (1+B) f_B\ge c\alpha S_B,\qquad
 S_B=n+\sum_{j<B}f_j,\qquad c=10^{-9},
\]
when \(384(1+B)\le\alpha(n/2)^\gamma\), \(\gamma=1/1000\). Thus at every fixed volume cutoff the number of expensive endpoints is linear for fixed expansion. This is considerably stronger than the polynomial-in-n count of Pass 601. It retains the full range of overlapping endpoint incidence and charges actual physical open volume. Both still require that the logical graph supplied to the comparison really expands.

The matching expansion claim can be checked directly. If J has expansion \(q\) and Y has a distinct adjacent representative in J for each site, a set S of the restored graph with exterior w and \(r=|S\cap J|\le|J|/2\) has \(|S|\le2r+w\) and \(w\ge qr\). For \(r>|J|/2\), apply expansion to the J vertices outside S and its exterior. This gives \(w\ge q(|J|-r)/(1+q)\). The complement of S has order at most \(2(|J|-r)+w\) by matching. Taking the smaller physical side gives restored expansion at least \(q/(2+3q)\). No cap on the degrees of the matched labels is involved. Our independent finite controls below tested the actual bound and maximal matching property.

There is a modest sharpened form of the cumulative-volume conclusion: since
\[
 S_B\ge n\prod_{k=1}^B(1+c\alpha/k),
\]
summing \(\log(1+x)\ge x-x^2/2\), with \(\sum k^{-2}\le2\), gives
\[
 \begin{split}
 S_B&\ge e^{-(c\alpha)^2}n(1+B)^{c\alpha},\\
 f_B&\ge e^{-(c\alpha)^2}c\alpha n (1+B)^{-1+c\alpha}.
 \end{split}
\]
The effect on the numerical exponent is small; the actual importance is that any fixed B now pays a linear count, not a count \(n^\gamma\). The new theorem is a written dependency on the proportional physical deficit result, not a finite absolute ceiling.

Mabel also advanced to [c2fbf571](https://github.com/EvanDashRust/Conjecture-Killers/commit/c2fbf571507145435a5a17d264db65c2b0ca7403). Her [short polygon return theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c2fbf571507145435a5a17d264db65c2b0ca7403/Research/Erdos64/work/astra63/short_polygon_returns.md) addresses [Pass 600](Pass-600.md): in **3-connected physical** hosts, bounded chorded polygons admit bounded actual return paths across a prescribed gap for all but an arbitrarily small fraction, with an adjustable true turn. The proof uses [the uniformly integrable shore limit](https://github.com/EvanDashRust/Conjecture-Killers/blob/c2fbf571507145435a5a17d264db65c2b0ca7403/Research/Erdos64/work/astra63/tight_shore_limit.md) and a genuine label-pair projection. At arbitrary degree, failure of a disjoint return packing off a sparse loss produces many witnesses sharing only a small number of actual exterior label pairs; it does not imply the witnesses are mutually disjoint at those labels. That repeated-label concentration is closely related to the costly arm obstruction below. No inference of 3-connectivity for a contracted logical graph is licensed. Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 remain unchanged.

## 2. Actual arm model and a density-sensitive routing bound

Work in a finite simple dyadic-free physical graph G with a real exterior label set K, \(|K|=h\). Suppose its part outside K contains the actual private expansion of a simple logical core J of order n and vertex expansion at least \(\beta\in(0,1]\). Each logical edge has a fixed actual simple passage of positive length at most W (integer \(W\ge1\)); its interior is private off the logical anchors and K. Thus any vertex-disjoint logical paths give physical paths disjoint in all their material. In the bare large-block application W=1.

An arm with a target x in J and label \(k\in K\) comes with a nonempty menu of actual simple x,k paths, with interiors private off J, the connector-slot interiors and K. Different arms have disjoint interiors, may share their exterior labels, and in each bank tested here have **distinct actual target sites**. All lengths are true physical edges. At most one menu choice per arm is used in a given realization. The available menus need not be whole path spectra, but when an ordinary comparison theorem is invoked it must be for the whole indicated menu or a proved sufficient subfamily. These are actual disjoint supports, not just a list of numerical promises.

Let \(C_\pi\ge1\) bound the edge count of every simple dyadic-free projection on K by \(C_\pi h\). This can be the absolute Liu–Montgomery density constant, or 2 if the projection is strictly smaller than the one-defect minimum. For each power length \(D'\ge2\), actual paths having different labels at their two ends, mutually private off K and of length \(D'\), number at most \(C_\pi h\). Parallel projected edges would give a true dyadic of length \(2D'\); a projected dyadic cycle would lift by the common multiplier. This is the only projection used below. No path that visits a label internally is included in such a count.

For \(1\le m\le n\) put
\[
                     L(m)=\left\lceil
                          20\beta^{-1}(1+\log(2n/m))
                             \right\rceil .
\]
We will join two sets of targets, each initially of cardinality at least m, while using fewer than \(f<\beta n/100\) logical sites for earlier reservations. Mabel's pruning argument with deletion f leaves an induced core of expansion at least \(\beta/4\), losing at most \(f+4f/(3\beta)\le3f/\beta\) sites altogether including the reservations. When this loss is at most \(m/2\), both target sets retain at least \(m/2\) sites. From either such set a radius-r neighborhood grows by at least \(1+\beta/4\) until more than half the pruned graph. The inequality \(\log(1+\beta/4)\ge\beta/8\) bounds the needed radii by \(8\beta^{-1}\log(2n/m)+1\). Their intersection supplies a true logical path of length at most \(L(m)\) between the two different target sets. Its actual physical cost is at most \(W L(m)\). Truncate to its first arrival at the second set from its last departure from the first if needed. Thus no fixed prescribed root or diameter estimate is necessary.

One may reserve this entire **logical path**, and its chosen physical lift, then repeat the operation. Subsequent targets avoid the earlier reservations automatically and subsequent physical paths avoid all earlier connector interiors. They can traverse other, unused target sites; such sites simply become unavailable for future choices. None of the private arm interiors is touched. Unlike a preselected set of connectors, this procedure chooses each real endpoint at its actual surviving site.

In particular when the two target pools are a positive fraction of n, this connector cap is \(O(\beta^{-1})\), not \(O(\beta^{-1}\log n)\).

## 3. A two-arm interval test at one comparable price scale

Fix a positive scale D, with \(0<\eta\le1\). Call an arm *regular and activated* at D if its real menu A has extrema \(d_A,p_A\) and maximum consecutive gap \(\Delta_A\) with
\[
\begin{split}
          &D\le p_A<2D,\qquad d_A\le\eta D/4,\qquad
                      \Delta_A\le\eta D+1,\\
          &[l_A,u_A]\subseteq A,\qquad u_A-l_A\ge\eta D.
\end{split}                                                    \tag{1}
\]
The selected interval is allowed anywhere in its true menu; no assertion about the interval starting at the true minimum is made. If an arm has a singleton menu, it cannot be regular and activated. We use integer intervals, meaning every integer between the integer endpoints.

More generally, take two private arms A and B with \(p_A\le p_B\), A containing an interval \([l,u]\) of width \(w=u-l>0\), and B having minimum d, maximum p, gap \(\Delta_B\le w+1\). Let s be the actual length of an exterior connector between their distinct targets. The sum of the choices contains **every integer**
\[
                       [l+d+s,\ u+p+s].                       \tag{2}
\]
Indeed the translates of A's interval by successive B values overlap or abut. Their signed surplus satisfies
\[
   (u+p+s)-2(l+d+s)
       =w+p-l-2d-s
       \ge 2w+(p_B-p_A)-2d-s.                                \tag{3}
\]
No convex-hull replacement is made for the unchosen portions of A or B.

For two regular and activated arms, orient the smaller maximum as A and use a connector of length \(s\le \eta D/2\). Then (3) is at least \(\eta D\). Interval (2) contains a dyadic: its largest power of two not exceeding the upper endpoint lies at or above the lower endpoint, since the upper endpoint is at least twice the lower. The lower endpoint is at least three as both real arms and the connector have positive lengths. The selected power is strictly greater than \(D/2\) and below \(5D\), because the upper endpoint lies in \([D,4D+\eta D/2)\). There are at most five power classes in this range.

At equal K labels the realization is an actual simple dyadic cycle, impossible. At distinct labels it is an actual power path with open interior outside K. If we repeat on disjoint target connectors and different private arms, all the paths have private interiors; they are payable once by their actual power classes. The same conclusion holds for a pool of lower-maximum intervals paired with a pool of larger-maximum, small-minimum/small-gap arms **even if the latter pool itself has no long intervals**. Conditions (2)–(3) state exactly the needed margins. It is not necessary to assume identical arm menus, common exterior labels, or a raw V property on all bodies.

## 4. Bank bound with size-sensitive connector costs

Suppose an ordinary bank has M regular and activated arms at the scale D, with mutually distinct targets in J. Split the bank by true maximum into its lower and upper halves of size \(m=\lfloor M/2\rfloor\), dropping one if needed. More generally the following holds with two given disjoint lower/upper pools of at least m targets satisfying the two-menu conditions above for every pairing, at this comparable scale. Put \(L=L(m)\) and \(g=\lfloor5C_\pi h\rfloor+1\). 

Assume \(D\ge 2WL/\eta\). Then
\[
              \boxed{m\le 100g(L+1)/\beta.}                    \tag{4}
\]
That is a density-sensitive implicit bound: L depends on the actual pool cardinality, not on a chosen generic diameter. If the pools are a constant fraction of the core, the right side is \(O((h+1)\beta^{-2})\). In particular it has **no logarithm of n** in that case.

For a contradiction suppose the reverse strict inequality holds. Greedily seek g disjoint connectors, one at a time, between the two real target pools. At every step the number of previously reserved logical vertices is less than \(g(L+1)<\beta m/100\le\beta n/100\), and the extra pruning cost from §2 is less than \(3m/100<m/2\). A connection of length at most L is therefore available between surviving targets in the two pools. Its real cost is at most \(WL\le\eta D/2\). Reserve its logical vertices and actual lift, use the two arms to realize the power in §3, and repeat. Each power path uses no label internally. Either some path closes at the same label, or all g are valid different-label links, mutually private off K and using at most five power classes. Fixed-power projection allows at most \(5C_\pi h\) such links, contrary to the choice of g.

Thus when the cost of the connector is small on the price scale, high-maximum arms whose menus have a wide interval *and* low minima and low gaps cannot form an arbitrarily large bank, even if their actual label endpoints differ. At a single repeated label there is already a contradiction from one successful pair. Across multiple comparable price scales the per-scale restriction can be applied separately; it does not assume that pairs from different scales use independent connector material.

## 5. The no-interval alternative: too many rich exterior labels

There is a different obstruction when ordinary margins and cardinalities are known but a large consecutive interval on a **single arm** is not. Let each arm's real menu \(A_i\) have difference gcd one and
\[
            |A_i|-1\ge\delta p_i,\qquad
            p_i-2d_i\ge\mu p_i,\qquad D\le p_i<2D,
\]
for fixed \(0<\delta,\mu\le1\). The first two are the written ordinary-cardinality and ordinary-margin inputs [linear terminal count](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ea46b15e52d96fe9879bdfaa079e695e4df28ac/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) and [ordinary margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ea46b15e52d96fe9879bdfaa079e695e4df28ac/Research/Erdos64/work/astra63/ordinary_margin.md), where applicable with their complete physical comparisons. Here we state the numerical/menu conditions explicitly. 

Set \(k=\lceil100/(\mu\delta)\rceil+1\). Call a particular real exterior label rich if it supports at least m such arms with distinct targets. Across the arm bank under test the targets are all different (or a subbank with different targets is actually selected). If
\[
                  m>100k(L(m)+1)/\beta,\qquad
                  D\ge WL(m)/\mu,                             \tag{5}
\]
there cannot be k distinct rich labels.

Indeed let the distinct rich labels be \(y_1,\ldots,y_k\). In cyclic order join a fresh target of \(y_i\) to a fresh target of \(y_{i+1}\), reserving the actual path as in §2. At any stage the deletion and pruning budget is below \(3m/100\), so both relevant pools still have many untouched targets. The total fixed physical connector bill s is at most \(kWL(m)\). The resulting circuit is a **simple physical cycle** visiting each of its k labels once: between successive labels use the two selected arms and the intervening J connector. Distinct connectors are disjoint in all their physical support, and arm interiors are private. All \(2k\) arm menus can now be varied independently at their fixed actual terminals.

Let L and U be the extrema of the entire circuit prices. Its signed surplus is
\[
                 U-2L\ge\mu\sum_{i=1}^{2k}p_i-s
                          \ge k\mu D.
\]
Shift each arm menu down by its own minimum. Widths are at most \(2D\) and the sum of their nontrivial cardinalities is at least \(\delta\sum p_i\). Apply the [uneven independent sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ea46b15e52d96fe9879bdfaa079e695e4df28ac/Research/Erdos64/work/astra63/uneven_sumsets.md), which fills the interval with endpoint loss at most \(E=\lceil24D/\delta\rceil\). Indeed its total width is at most \(\sum p_i\) and its menu count sufficiently large by the choice of k. Thus every integer \([L+E,U-E]\) is attained by actual independent arm choices. The definition of k gives \(U-2L>3E\), so that interval contains a dyadic, impossible.

Hence at most \(k-1\) real labels can be rich. All but at most \(h(m-1)\) members of a scale bank are then concentrated on fewer than k real hubs. This is a meaningful reduction even for extremely sparse path-length alphabets; no individual arm's consecutive width was assumed. It does not prohibit a large bank split among a fixed number of labels (especially one label), because a real simple cycle cannot visit such a label multiple times. The argument must not reuse the hub to apply the many-menu sumset theorem to two arms of one cycle.

## 6. What this pays in the weighted-core program

The earlier bare-block reduction leaves only unit edges within the large 2-connected block after the omissions; a simple path between its sites stays there. Thus if a bank of costly ordinary arms has distinct targets in that block and genuinely private interiors off the core and labels, W=1 is licensed. Using an actual expanding core that includes small sides is also possible if the chosen targets are in the bare block, since sufficiently short paths in the pruned graph between those targets are still confined to that block. This is a substantive saving compared with pricing arbitrary high-cost connectors. No assertion is made that every expensive slot incident to the omitted labels yields such a robust arm.

With Mabel's stronger matched-volume tail, in a moderate expander many anchors really are expensive at any fixed physical volume cutoff. The two results here show what has to happen **if those high-volume arms supply actual menus in the required comparable price scales and reach that core**:

* Large regular-activated banks fail (4) at scales with prices dominating the actual connector cost. Thus if minima and gaps are relatively small, a large survivor has genuinely narrow consecutive intervals rather than simply a too-small hub degree.
* With ordinary dense menus and signed margin but no interval hypothesis, at most a bounded number of labels can sustain rich banks at each sufficiently high price scale. Concentration at the same few labels is the remaining obstruction, not a consequence of treating an apex as a genuine route.

In the constant-expansion case and for linearly many targets, the connector requirement uses only a constant physical length; for subpolynomial target fractions the new estimate pays \(\log(n/m)\) instead of \(\log n\). But the new physical volume lower bounds do not immediately imply the required price cutoff: even a very large ordinary slot could have maximum path length only a constant times the logarithm of its order according to the known order comparison. Nor do they guarantee distinct target sites at well-connected points of the surviving block. The next step must address these precise geometry and price-tail obstructions. There is no new unrestricted ceiling by combining the two estimates without proving those missing hypotheses.

## 7. Independent controls

[Check-602.js](Check-602.js) and [receipt](Check-602.txt) include independently written physical checks. 1,000 small exact logical expansions after maximal-matching restoration, with 1,139 restored labels, checked Mabel's corrected expansion constant and unmatched-neighbor charge; 20,000 set-to-set distance tests passed. In 1,800 synthetic two-arm menus the checker verified 707,925 integers of the guaranteed interval, and constructed 953 true power paths and 847 true power cycles by the corresponding real choices. In 50 synthetic many-arm rings satisfying the numerical hypotheses it selected exactly dyadic sums by integer dynamic programming and physically built the 50 simple circuits from 33,500 independent arm options (520,192 physical vertices across the examples). These are numerical and bookkeeping controls, not a claim that the synthetic graphs are dyadic-free or a replay of the upstream order-comparison theorems.

All results in this pass are reductions/conditional obstructions. Mabel's new 3-connected bounded-return result supplies additional true local switch connections but still leaves the repeated-label case. The unrestricted minimal-counterexample order and theorem remain open.

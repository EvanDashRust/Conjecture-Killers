# A polynomial detour alternative with an interval of unbounded ratio

Let G be a finite simple connected dyadic-free subgraph of a finite simple 3-connected H, of order at most the [one-defect minimum](terminal_comparison.md) N, infinity allowed. Prescribe two distinct sites with distance d and maximum simple path length b. At most \(C d^{1-\delta}\) sites of G have lost a host incidence, for fixed \(C,\delta>0\). Include all structural and finite inputs of [recursive saturation](recursive_saturation.md), [congruent sections](congruent_section_distance.md) and [the local parity change](section_parity.md).

**Theorem.** Put \(\epsilon=\min(10^{-8},\delta/100)\). Along any sequence with \(d\to\infty\) and \(b\le d^{1+\epsilon}\), the simple terminal lengths include a whole integer interval \([a,c]\) with
\[
                     d=o(c),\qquad a=o(c).                     \tag{1}
\]
In particular, if a return of length \(O(d)\) internally outside G gives a dyadic-free augmentation, then eventually
\[
                             b>d^{1+\epsilon}.
\]
Require the return to complete any sufficiently long terminal path to a simple cycle, for example a fresh two-edge path. The return may be in a comparison graph. This second assertion follows by taking a power of two in the translated interval. We do not claim that a new return lifts to the original physical host.

We may pass to subsequences throughout. More precisely, maximize \(\min(c/d,c/a)\) over integer intervals of attainable prices. Any subsequence on which this objective is bounded must give a contradiction. Use distances and lengths counted in edges.

## The scale choices

Put \(M=d^{.05},\,J=d^{.4},\,I_0=d^{.25}\). The following two facts will be used repeatedly.

* For any of the three-contact W pairs in the moving split with minimum p and maximum q, \(p=o(q)\) uniformly as \(q\to\infty\). Indeed for growing p this is [recursive saturation](recursive_saturation.md) with at most three losses, and for bounded p it is immediate. The same is true after attaching both leads at a record of scale D tending to infinity, since \(q\gtrsim D^{1.02}\) and the leads cost \(O(D^{1.005})\). A path to a specified label uses only the two required leads. An unused third lead plays no part in it.
* For independent integer menus, each of difference gcd one and width at most H, with total width W, [the uneven sumset bound](uneven_sumsets.md) gives all integers in the sum with loss at most \(12H^2+1\) at each end. Indeed \(\sum(|A_i|-1)\ge W/H\) for positive widths. For gcd two divide all translated sets by two and double back to obtain all prices of the fixed parity with \(O(H^2+1)\) endpoint loss. We use \(H=O(J)\), so the losses are \(o(d)\). Constant menus can be fixed separately.

At a node write n,m for distance and maximum, P for a geodesic. The root is G. All processed nodes have \(n\ge I_0\). Run the [moving split](geodesic_weak.md#Splitting-with-a-moving-threshold) at each node down to the last level in \([M,kM)\). Choose k fixed so \(\log_k3<\min(.005,\delta/4)\). Record the active sections and leave the surviving final sections in place. Discard final sections exceeding the terminal threshold \(D^{1.005}\) also. We work with the polynomial estimates **before** the limit step. The only cost in them that needs the maximum m rather than n is in the two price discards. At a level their P loss is
\[
                  O_k\big(mD^{-.005}+mD^{-.02}\big).           \tag{2}
\]
Indeed the terminal maxima sum to at most m, and the extended cycle tests sum to \(O_k(m D^{.02})\) by the enlarged interval coloring. On sections passing the thresholds the splitting and projection bounds use only those thresholds, n and previous marks, exactly as there. Initial losses are the given ones for the root and at most three in each other node. We allow m to be much larger than n.

## A single interval per off-spine label

In each active section of scale D there are at least \(D^{.97}\) starts a with disjoint approaches to their weak pieces. Across a level of one node at most \(O_k(n D^{-.08})\) different labels occur. Use the privacy and W conclusions of [the split](geodesic_weak.md#Splitting-with-a-moving-threshold). The following selection guarantees that every used inner maximum q is at most \(m/2\).

If a record has an off-P label h, assign it to one such h. At a given h at most one record has full maximum price to h above \(m/2\), since a pair makes a proper P ear by concatenation at h. Discard this exception. Discard singleton groups at each level also.

If both labels are on P, choose one with full maximum price at most \(m/2\), discarding the record if impossible. There are at most three discards per left label y, writing \(y<z\). Indeed suppose two discarded starts \(a_1<a_2\) have the same relative type among
\[
                       a<y<z,\qquad y<a<z,\qquad y<z<a .
\]
Take the first to y and the second to its z. In the first type the intervals cross, in the second they are disjoint, in the third they are disjoint, touching, or cross (the second z is strictly greater than y). In each case the two private ears can be used on one terminal path, reversing the common P segment for a crossing. Their two prices alone exceed m. A label shared but not used by one of the ears does not enter its interior.

At each D make these further discards.

* Discard a chosen on-P arm of span at most \(D^{1.01}\).
* For off-P records group by h at this level. Discard a whole group if its extreme starts have separation at most \(D^{1.01}\).

The length of sections lost to the few per-label exceptions is bounded by \(O_k(nD^{-.05})\), charging \(D^{.03}\) times the discarded start count. For the short spans and short groups use the [short-section argument](geodesic_weak.md#Paying-whole-escaping-sections). One on-P ear or the two extreme arms at h give a price \(\gtrsim D^{1.02}\) inside a spine neighborhood of radius \(O(D^{1.01})\). For distinct groups the hubs differ. Select disjoint neighborhoods at this level, paying at most \(O_k(mD^{-.01})\) for the sections of **all** these discarded starts. The assertions also cover sections with several kinds of discard, since any section meeting a short discard can be charged that way.

Now combine all surviving records at the **same off-P h across all levels**. Use just the two extreme starts to form one proper ear through h. Its span covers all the other starts at h and exceeds \(D^{1.01}\) for every represented scale D, by the within-level test. Use also every surviving assigned on-P ear. No record is used twice, and no two ears use the same off-P hub. The supports off P are disjoint. Let V be the union of their intervals, and take a minimum subcover in each component. Install the selected ears with reverse connectors on overlaps. As in [the interval argument](extremal_mesh.md), only consecutive selected intervals meet. In particular the installation is simple for **every** path choice in the individual W pairs. All surviving active sections lie in V apart from protrusions totaling \(O_k(n M^{-.01})\) at component ends. Write O for the sum of overlaps, so the selected spans sum to \(|V|+O\).

## Descent and the cost of all fixed connections

For every W pair used, write p,q as above, with leads excluded. Recurse if \(q>J\) and \(p\ge I_0\). Otherwise leave a terminal menu. Call terminals with \(q\le J\) small. Fix the other terminal menus at their minima. Every child has \(q\le m/2\) by construction. The depth is \(O(\log d)\), and at any one depth the sum of node maxima is at most b, since all choices there are simultaneous on an original simple terminal path. All terminal menus of the tree are available together as well. Thus the total of the fixed nonsmall terminal prices is at most \(b I_0/J=o(d)\). The sum of the leads over the tree is \(O_k(b\log d\,M^{-.015})=o(d)\).

In each node keep, for later use, the surviving final sections **wholly in the gaps of V**. Let U denote their combined spine length at that node. Then, summed over nodes,
\[
                           \sum(n-|V|-U)=o(d).                \tag{3}
\]
For (3), sum (2) and the preceding bills down to M. All are \(O_k(m M^{-.005})\) per node or smaller. There are at most \(2n/M^{1.01}\) selected spans since their total length is at most \(2n\). The loss to final sections straddling a boundary and to rounding therefore fits this estimate too. The mark recurrence is unchanged, with inherited term at most \(O((n/M)^{\log_k3})\) times the initial loss count. Its root contribution is \(o(d)\), and the other inherited contributions remain \(o(d)\) even on continuing to fixed levels by \(n\ge I_0\) and the total maximum bound. These estimates allow the root to retain its original z losses.

Let
\[
                 Q=\sum U+\sum_{\rm small\ terminals}p .
\]
In each node the sum of all immediate p's and leads is at least \(|V|+O\) by isometry. Summing and cancelling all nonroot node distances against the respective parent terms gives
\[
                       Q\ge d+\sum O-o(d).                    \tag{4}
\]
The assembly at the minima, with the retained sections on their geodesics, costs at most \(2Q+o(d)\), by (3), (4), the lead cost and the fixed nonsmall prices. Thus \(d-o(d)\le Q\le b\). No factor for the number of generations multiplies Q.

If the sum of small-terminal widths divided by Q is unbounded, pass to a subsequence where it tends to infinity. Their [spare units](spare_unit.md) and the sumset bound give (1) immediately. Otherwise their maxima total \(O(Q)\) since \(p=o(q)\) uniformly, and their minima total \(o(Q)\). In this case
\[
                             \sum U=(1-o(1))Q.                 \tag{5}
\]

## Opening room around the retained sections

Switch to a second assembly. Within each node keep just those selected intervals that contain an arm of that interval with \(q>J\). This includes all recursions, including the case where a second, small arm joins the first at a hub. Take the corresponding subsequence of the chain, using P for the resulting gaps. This remains simple. The cost at fixed minima is still \(O(Q)\). Indeed the omitted spans in the tree have total length \(o(Q)\) by isometry, the lead bound and the sum of small minima. The increase in gaps is at most that amount and the reverse connectors can only decrease. Off-P supports are no longer needed for omitted intervals.

Remove U-sections at distance at most \(M^3\) on their own spine from an end of a kept interval or from the distance coordinate of a kept off-P hub. Use distance from the initial endpoint in that node. This costs
\[
                        O_k(b\log d\,M^3/J)=o(d)
\]
since the number of kept intervals in a node is at most \(m/J\). Thus the remaining sections of (5) can use extensions by \(O_k(M^{2.04})\) on P inside the new gaps, clipped to P. Their off-P extensions to a single exterior label cannot use a kept hub, since the label is within this same distance bound of its section. Other off-P supports of kept intervals were inside separate active sections and unavailable as exterior labels. These properties hold in every owner. Parent and child can meet at the entrance x in the two-lead version, but that site if on P of the parent is at a kept end. No operation of the parent's pool can use it.

For an initial U-section F in this pool let \(n_F,\ell_F,u_F,Y_F\) be its spine length, terminal maximum, internal mark count and actual adjacent exterior labels. Its distance is \(n_F=\Theta_k(M)\). Its paths have length \(O_k(M^{2.04})\) by the parent bound, and \(\ell_F\le (kM)^{1.005}\). The total number of initial marks and exterior labels **counting copies** is \(o(d/\log^4 d)\). More explicitly the label totals before copying are at most
\[
       O_k(b\log d\, M^{-.52}),\qquad O_k(b\log d\, M^{-.08})
\]
for off-P and P labels, respectively. Copying costs \(O_k(M^{.02})\) by isometry. The initial mark term other than the inherited term is \(O_k(b\log d\, M^{-.03})\) by the moving split. The inherited term has a fixed polynomial saving by the choice of k, also after continuing the splits to fixed levels. Hence we can discard sections with
\[
             1+u_F+|Y_F|>n_F/\log^3 d
\]
at cost \(o(Q)\), including the unit per section. Order slack for the section tests follows from the rest of its owning spine of length at least \(I_0\). Each relevant hanging component has at least two distinct exterior labels by its complete stars and 3-connectivity.

Consequently every surviving section has change gcd one or two and offers a parity flip within the stated margins, by [the distance test](congruent_section_distance.md) and [the parity argument](section_parity.md). The two properties will be used differently.

### When the section maxima already suffice

If \(\sum_F\ell_F/Q\) is unbounded, pass to a subsequence with this ratio growing to infinity. The sum of the widths also dominates Q by (5). Choose one gcd class with that property. In the gcd-one case take just these spectra independently in the assembly, fixing other sections at their geodesics. The endpoint loss is \(O_k(M^{2.01})=o(d)\), proving (1).

For gcd two reserve one section for the parity change. Keep every other section in its owner within \(O_k(M^{2.04})\) positions of it fixed on P, with the constant large enough to contain its whole extension. The lost maximum total is \(O_k(M^{2.04+.005}+M^{1.005})=o(d)\) by disjointness of the spine intervals. Use either the unmodified P segment or the parity change throughout that extension, with cost difference \(O_k(M^{2.04})\). This is compatible with all the other chosen section spectra. In particular an off-P label used for the parity change is not inside another section. The two translates of the available parity interval give consecutive integers, losing at most the shift plus two at the ends. This proves (1) in this case too.

## The pool of bounded total maximum

It remains to consider
\[
             \sum_F n_F=(1-o(1))Q,\qquad \sum_F\ell_F=O(Q).
\]
We continue [the pooled splits](recursive_saturation.md#Pool-the-remaining-sections-once), using Q as normalization. Keep induced sections as allowed by the split. In each initial F inherit precisely the labels in \(Y_F\). Continue with those and labels arising from the subsequent splits of that same F, never importing a new label from a sibling merely because of a marked site. An unmarked site retains its required star by the original split. Count a common old label once per node owner for the global label estimates, using copies for the local loss and adjacency tests. There are two changes needed because \(b/Q\) may now grow.

1. The initial logarithm in each copying and mark estimate is accompanied by \(b/Q\le2d^\epsilon\). The loss of .01 in the label exponents still absorbs this, since \(M=d^{.05}\). The initial mark error \(O_k(b\log d\,M^{-.03})\) remains \(o(Q)\) even after the remaining \(O_k(M^{\log_k3})\) amplification. Descendant section maxima sum to at most \(\sum_F\ell_F=O(Q)\) at each level by installation in each **initial** F.
2. At bin scale D continued below M the extended-cycle bound in (2) is paid as follows. At \(D\ge M^{.01}\) use the actual new gaps and extensions as in [the pooled proof](recursive_saturation.md#Uniform-bills). The total cost over these levels for the extended-cycle discards is
\[
                    O_k(b M^{-.0002})=o(d)
\]
since \(.05\cdot .0002>\epsilon\). At smaller D, discard every section passing the terminal threshold which still sees any **old** label from outside the initial F. Such a section has its spine within \(O_k(D^{1.02})\) of the distance coordinate of that label in the owner. Thus even over all these levels the cost is at most \(O_k(b\log d\,M^{-.06}M^{.0102})=o(d)\), using the copied label count. Every remaining extended-cycle test uses only initial F sites. This includes an interval between two label contacts on the same side, since the initial spine interval contains both. Apply the enlarged-interval coloring separately within each initial F, clipping to it. Its cost bound in the two tests uses \(\ell_F\) instead of the owner's m. Together the extended-cycle discards cost \(O_k(Q D^{-.02})\) per such level.

The counts of off-P and P labels by owner are thus \(O_k(QD^{-.51})\) and \(O_k(QD^{-.07})\). The mark recurrence, relative localization and contradiction to localized mass are exactly those in [recursive saturation](recursive_saturation.md#Localized-mass-is-impossible) with Q in place of d. In particular the weighted optima **inside the initial sections** have total length \(O(Q)\), which is what that contradiction needs. The new discards cost \(o(Q)\) plus the same summable tails. Hence there are escaping active sections with total spine length \(\Omega(Q)\).

### Use shortest prices for selection

In each such section take a start and an arm to an on-P label if possible. Otherwise choose one off-P label per start. Within each owner and level discard singletons as in the [pool](recursive_saturation.md#Escaping-mass-supplies-a-linear-integer-interval), at total section cost
\[
                   O_k\left(\sum_{\rm escaping\ bins}
                                   Q D^{-.07}D^{.03}\right)=o(Q).
\]
From each remaining section without an on-P choice take one start and a distinct partner at its off-P label at that level. The partner can be in another section. The resulting one- or two-arm candidate has an actual spine span at most the sum of its full shortest arm prices. Denote this sum by l and the sum of its full longest prices by t. Put
\[
                              R=l+D ,
\]
using the actual nominal scale of the level. Then \(R=o(t)\) uniformly, by the first scale fact and \(t\gtrsim D^{1.02}\).

Select candidates at decreasing R, forbidding closed span intersection and repeated off-P hubs within one owner. The charged sections have total length \(O(\sum R)\). Indeed each rejected section lies within \(O_k(R)\) positions of its blocker. This uses the two shortest-price bounds on the spans for an intersection and on the distance offsets to a common hub for a repetition. The selected sections' own lengths are covered by the D summand. Thus
\[
                      \sum R=\Omega(Q),\qquad Q=o(\sum t).
\]
The chosen returns are simultaneous in the second assembly. All prices are at most \(O_k(M^{2.04})\). In particular spans stay in the allowed gaps, and the margins exclude already used hubs. Within an owner all off-P supports are private apart from the chosen hubs, and closed span disjointness prevents reusing a record. These statements concern the inner W menus themselves, not just their extreme paths.

Use the chosen returns on P. Their base cost including fixed parts is \(O(Q)+\sum l=o(\sum t)\). The sum of the W widths is \((1-o(1))\sum t\). Each W has a unit, so the sumset bound gives a whole integer interval with end loss \(O_k(M^{4.08})=o(d)\). This proves (1) in the last case.

This written conclusion uses the cited inputs and no new Lean replay. The exponents are deliberately conservative. The argument does not handle arbitrary b at a given distance or provide a test threshold at a finite one-defect minimum.

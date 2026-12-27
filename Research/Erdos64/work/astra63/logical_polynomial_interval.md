# Interval excess measured in logical steps

In the [fixed-slot class](logical_extremal_mesh.md#class-and-two-length-conventions) let d be logical distance, b maximum physical price, and let at most \(C d^{1-\epsilon}\) original sites lose a host incidence for fixed C and \(\epsilon>0\). Use the earlier written and computer-assisted inputs of [logical saturation](logical_saturation.md), the [local change argument](logical_section_change.md) and [polynomial interpolation](polynomial_interval.md). Write
\[
                 \gamma=\min(10^{-8},\epsilon/100).
\]
As \(d\to\infty\), assume \(b\le d^{1+\gamma}\). The physical terminal spectrum contains an integer interval with excess, upper endpoint minus twice the lower, divided by d tending to **infinity**. Consequently it cannot have an independent outside return of \(O(d)\) logical steps in a dyadic-free system with the same slot data.

Indeed on a fixed logical route having w steps, each slot above \(J_0\) can contribute its true interval and every other slot a fixed price. The resulting interval has excess at least \(-J_0w\). Use this for every unused portion of a route below, including leads. The conclusion allows a return with arbitrarily expensive individual slots. The interval itself need not have lower endpoint of smaller order than its upper endpoint.

## A tree using two different size bounds

Suppose the greatest possible excess is \(O(d)\) from above on a sequence. Put \(M=d^{.05},J=d^{.4},I_0=d^{.25}\). Use the [scale choices](polynomial_interval.md#the-scale-choices) and [logical moving split](logical_geodesic_split.md#one-moving-split), with \(\tau=\log_k 3<\min(.005,\epsilon/4)\). Each node has a logical geodesic P of length n at least \(I_0\) and maximum **physical** price m. An arm through a successful logical W has inner logical distance h and inner physical maximum q measured from u to the chosen inward site. All other costs of that arm are leads. At its active scale D,
\[
  \text{logical lead length}=O_k(D^{1.005}),\qquad
  q\gtrsim D^{1.02},\qquad h=o(q).
\]
The last follows uniformly from [logical saturation](logical_saturation.md) for unbounded h, since the logical W has just three possible damaged sites. For bounded h it follows from the lower bound on q. The [physical margin](logical_extremal_mesh.md#input-from-the-logical-split) gives \(q-2\min P_W\ge\rho q\) for the actual turn menu \(P_W\), regardless of h.

Split to scales D in \([M,kM)\), testing also the final terminal maxima. At any scale the losses from excessive maxima and from excessive logical test cycles are
\[
                      O_k(mD^{-.005}+mD^{-.02})
\]
in logical spine sites. Section maxima sum to at most m. The test cycles use the enlarged-interval coloring and the longer logical arc still gives at least its logical price. All ordinary split estimates after the threshold tests use only n, the initial damage and the thresholds as in [the original proof](polynomial_interval.md#the-scale-choices). We do not assume \(m=O(n)\) here. The copies of logical paths in a single section lift on private slots. Each record with a successful W uses the physical fold and the opening count of [the logical split](logical_geodesic_split.md).

Use [the extreme-start selection](polynomial_interval.md#a-single-interval-per-off-spine-label). We spell out which half-cost comparison is needed.

* For a record with any off-P label assign one such h' and discard a record of **full** arm maximum above \(m/2\) if present there. At most one at h' can exceed that amount since joining two at the label makes a proper ear. Discard singleton groups at each level as well.
* For a record with both labels on P use one of full maximum at most \(m/2\). If impossible discard the record. At most three discards per left label y are needed. Otherwise two starts in order have the same relative type with respect to their labels. Use the first to y and the second to its right label, as in the cited proof. The spans are disjoint or interlace, and both full maxima occur on one terminal path.
* Discard assigned on-P spans of at most \(D^{1.01}\) and within-level off-P groups with extreme starts at most that far apart. The whole-section bills at each scale are \(O_k(nD^{-.05}+mD^{-.01})\). The first uses \(D^{.03}\) length per discarded start in a lost section and \(O_k(nD^{-.08})\) labels. The second selects disjoint neighborhoods of radius \(O_k(D^{1.01})\), each paying a simultaneous price \(\gtrsim D^{1.02}\) by a single arm or a two-arm return. Distinct hubs and the private supports are essential here.

Now take a single pair of extreme starts for each remaining off-P label across all scales in this owner. Their span covers all its retained starts and exceeds \(D^{1.01}\) at every represented scale. Keep all remaining assigned on-P ears. Take a minimum interval subcover on each component of the union V of these intervals. Use the selected turns in order with reverse connections at consecutive overlaps. These are simple simultaneous choices by [the chain construction](extremal_mesh.md#passing-to-small-simultaneous-passages). Every chosen inner maximum is at most \(m/2\), including when a single selected interval uses two W turns.

Recurse on each selected W pair with \(q>J,\ h\ge I_0\). Otherwise call it a terminal of the tree. Call such a terminal small if \(q\le J\). The depth is \(O(\log d)\), with the sum of node maxima at each depth at most b, and the sum of all stopped maxima at most b since all the stopped turns are simultaneous. On the nonsmall stopped turns fix a **logical shortest route** retaining its slot choices. Their combined logical length is at most \(bI_0/J=o(d)\). The total lead length is \(O_k(b\log d\, M^{-.015})=o(d)\), counting logical edges by comparison with q.

## The logical cost outside the stops

In each node let O sum consecutive logical overlap lengths, and U sum the spine lengths of final surviving sections wholly in gaps of V. Then
\[
 \sum(n-|V|-U)=o(d),\qquad
           Q:=\sum U+\sum_{\rm small}h\ \ge d+\sum O-o(d).             \tag{1}
\]
For the first estimate the ordinary losses, protrusions and boundary losses of [the original descent](polynomial_interval.md#descent-and-the-cost-of-all-fixed-connections) charge \(O_k(mM^{-.005})\) per node. There are at most \(2n/M^{1.01}\) selected spans since their lengths sum to at most \(2n\). Thus final sections at the boundary of V fit the same payment. The initial mark term at the last level is \(O_k((n/M)^\tau)\) times the initial loss count, at most three for nonroots. Even continuing down to fixed scale these terms total
\[
              O_k(d^{1-\epsilon+\tau}+b\log d\, I_0^{\tau-1})=o(d).
\]
The same terms have a fixed power saving. For the second estimate, each selected interval has length at most its actual **logical** leads plus the one or two corresponding h by geodesicity. Sum and cancel nonroot distances against the h's of their parent turns. The nonsmall stopped contributions and the leads are \(o(d)\).

When using the shortest logical passage at each stopped turn and the logical P portions between selected intervals, the resulting assembly has length at most \(2Q+o(d)\) in logical steps by (1). Indeed the gaps including U account for \(\sum U+o(d)\), and the reversed overlaps cost at most \(Q-d+o(d)\). Also \(Q\le b\) by the same assembly and the lower bound of one real step per logical edge.

If \(\sum_{\rm small} q/Q\) is unbounded, pass to a subsequence with this ratio tending to infinity. On small terminals alone use the real spectra, each with a unit change and maximum at most J. Their extreme excesses add to at least \(\rho\sum_{\rm small} q\). By [the uneven sumset estimate](uneven_sumsets.md) the sum has an integer interval with excess loss \(O(J^2)=o(d)\). On all other steps keep the logical routing and use the interval rule at the start, losing only \(O(Q)\). This contradicts the assumed upper bound. Otherwise
\[
                     \sum_{\rm small}h=o(Q),\qquad
                     \sum U=(1-o(1))Q.                                 \tag{2}
\]
The first follows from \(h=o(q)\) uniformly.

## Room for changes in the remaining sections

Use [the second assembly](polynomial_interval.md#opening-room-around-the-retained-sections). At each node retain only the selected intervals using an arm with \(q>J\), so in particular retain all recursions. Return to P in the new gaps. The discarded spans cost \(o(Q)\) by the logical lead bill and (2). Reverse connectors can only decrease. Thus the total logical cost at the indicated shortest choices remains \(O(Q)\).

Remove U-sections within \(M^3\) logical spine steps of any kept end or the distance coordinate of a kept off-P hub in their own owner. This costs \(O_k(b\log d\,M^3/J)=o(d)\) spine sites. Consequently extensions of size \(O_k(M^{2.04})\) lie within gaps, meet no used off-P hub, and avoid the older active supports. A child's own first endpoint may be a parent contact, but that position on the parent is excluded from its parent's work in the gaps. An operation at that endpoint in the child stays within the child.

Each remaining initial section F has spine length \(n_F=\Theta_k(M)\), physical through maximum \(\ell_F=O_k(M^{1.005})\), and logical simple path length \(O_k(M^{2.04})\). The number of marks and adjacent exterior labels, **counting copies**, is \(o(d/\log^4 d)\). Indeed the off-P and P label bills before copying are \(O_k(b\log d\,M^{-.52})\) and \(O_k(b\log d\,M^{-.08})\), respectively, by the logical split, and copying costs a factor \(O_k(M^{.02})\) by isometry. The noninherited mark bill is \(O_k(b\log d\,M^{-.03})\), with the initial losses estimated after (1). Remove sections with
\[
                    1+u_F+|Y_F|>n_F/\log^3 d
\]
at total cost \(o(Q)\) in spine length. Thus [the local change alternative](logical_section_change.md) is available for every surviving F. Use the respective **physical** spectra of K, the terminal core in each F. More generally even at a nonbare section their minima \(a_F\) satisfy
\[
              \ell_F-2a_F\ \ge\ \delta_*\ell_F-2J_0 n_F,\qquad
                        \delta_*=\min(1,\delta_0)>0 .                  \tag{3}
\]

## When the section maxima suffice

First consider a subsequence with \(\sum_F\ell_F/Q\to\infty\). Partition these sections into the following three classes.

* Terminal menu of difference gcd one.
* Terminal menu of difference gcd two.
* Remaining menus, for which the [local change lemma](logical_section_change.md) gives an extended consecutive choice. These have bare K.

One class has total maximum divided by Q tending to infinity after subselection. Take the other sections straight with the usual real-slot interval rule. The necessary extensions within any one class can be separated as follows. Every such operation stays within \(O_k(M^{2.04})\) logical positions of its section, including the distance coordinate of an actual off-P label. This follows from the logical bound for paths in the initial F, including both branches of any pair. In the same owner, excluding all initial intervals within a sufficiently large constant times this radius therefore suffices for privacy. The sum of section maxima lost per exclusion is \(O_k(M^{2.045}+M^{1.005})\) by interval disjointness. No exclusion in another owner is necessary by the preceding assembly. In particular an off-P extension label is outside all the open U-sections and outside the recursed supports in that owner. Ancestor sections only use their own gaps, missing the active parts that were recursed upon.

In the first class use [uneven sums](uneven_sumsets.md) to obtain an integer interval with endpoint losses \(O_k(M^{2.01})\), since \( \ell_F=O_k(M^{1.005})\). By (3) its excess divided by Q tends to infinity. For the second class use the same argument after parity normalization, reserving one separated section in the class for a parity change as in [the section proof](logical_section_change.md). Case 1 there cannot occur at gcd two. If the change comes by varying a slot on an extended route, use the two consecutive choices on that route. The modified portion costs \(O_{k,L}(M^{2.04})\) physically in either parity. All positions elsewhere can use identical fixed logical routing with real-slot choices. The two translates of the even-step interval give an ordinary interval with additional endpoint losses \(O_{k,L}(M^{2.04})=o(d)\).

In the last class reserve \(\lceil(kM)^{1.005}\rceil+1\) separated sections, choosing greedily. This exceeds every remaining \(\ell_F\). These choices exist since their exclusions together cost \(O_k(M^{3.05}+M^{2.01})=o(d)\) in maximum, while the class dominates Q. Use the extended unit choice in each. Their sum contains an interval wider than every remaining menu, with initial price \(O_{k,L}(M^{3.045}+M^{2.04})=o(d)\). For all other class members outside the exclusions add just the two terminal extremes, extending the interval by their entire width. Estimate (3) proves the required excess again.

For all three cases the other connectors and unused straight portions have \(O(Q)\) logical steps, costing only \(O(Q)\) in negative excess with their free slot choices. The prices of variable extended portions were charged separately. We obtain a contradiction.

## When the section maxima are bounded in total

It remains that \(\sum_F\ell_F=O(Q)\), with \(\sum_F n_F=(1-o(1))Q\). Use [the bounded-total pool](polynomial_interval.md#the-pool-of-bounded-total-maximum) with the [logical split and pooled localization](logical_geodesic_split.md). Each initial F inherits exactly its own actual adjacent labels. In later splits add only labels from that same F. Do not import an exterior neighbor from another section through an incidence at a marked site. Use the original shared labels of that owner for projection charges, and separate copies only for the localization test. Here are the points that change in the bills.

* The maximum and extended cycle tests at subsequent scales must use \(O(Q)\) rather than b. The physical through maxima sum to at most \(\sum_F\ell_F\). Test cycles going outside an initial F may use its old labels. At scales \(D\ge M^{.01}\) the enlarged-interval bound \(O_k(bD^{.02})\) suffices, since the total spine loss from those cycles is \(O_k(bM^{-.0002})=o(Q)\). At smaller scales discard sections still seeing any initial label after the through-price test. They are within \(O_k(D^{1.02})\) positions of its owner distance coordinate. Total loss is \(O_k(b\log d\,M^{-.06}M^{.0102})=o(Q)\). Now the \(O_k(D^{.02})\)-color bound applies within each F with \(\ell_F\) as the maximum, giving the required \(O_k(QD^{.02})\).
* In the initial label and copy bounds \(b/Q=O(d^\gamma)\) in addition to a logarithm is absorbed by the exponent allowance .01 since \(M=d^{.05}\). The initial \(O_k(b\log d\, M^{-.03})\) marks are negligible even after \(O_k(M^\tau)\) amplification. Inherited charges are negligible as checked after (1). The [remaining mark recurrence and localization](logical_geodesic_split.md#initial-and-subsequent-bills) therefore apply on scale Q. Weighted comparison paths are chosen inside the initial sections before adding the label copies.

Thus escaping active sections have total logical length \(\Omega(Q)\). At nominal scale D choose one arm to a P label in each such section where possible. In the others assign an off-P label to each start and discard singleton occurrences in that owner and level. Sections entirely lost to this cost \(O_k(QD^{-.07}D^{.03})\) per scale bin, negligible in total over escaping scales. Choose one start in each remaining such section with a distinct partner at its label.

Use [the shortest selection](polynomial_interval.md#use-shortest-prices-for-selection) with a change of units. Each candidate, a single arm or paired return, has value \(R=D+\sum h+\text{logical leads}\) and total inner physical maximum \(t=\sum q\). Hence \(R=o(t)\) uniformly. Each span is at most R, and both positions for a paired return are within R of the distance coordinate of its hub. Select at decreasing R, forbidding span overlap or shared hub in the owner. Disjointness of the charged sections and the preceding bounds give
\[
                   \sum R=\Omega(Q),\qquad Q=o(\sum t).
\]
The selected replacements are simultaneous. Each uses \(O_k(M^{2.04})\) logical positions by the parent bound, within the protected gaps, and the margins exclude any already used hub. The inner physical maxima are \(O_{k,L}(M^{2.04})\) by [the inner-arm estimate](logical_extremal_mesh.md#input-from-the-logical-split). The W choices have a unit each and supply total extreme excess at least \(\rho\sum t\), with endpoint loss \(O_{k,L}(M^{4.08})=o(d)\) by uneven sums. The remaining portions use \(O(Q)+\sum R=o(\sum t)\) logical steps, including the selected leads. Applying the interval rule once more proves the desired contradiction.

## Consequence for the largest individual slot

Let B tend to infinity and bound every physical cycle projecting to a logical circuit. Let the number of logical sites losing a host incidence be \(O(B^{1-\alpha})\) for fixed \(0<\alpha\le1\). Use the same class without an initial terminal pair. Take
\[
                      \sigma=\min(10^{-10},\alpha/1000).
\]
Eventually every nonbridge slot has \(p_e<B^{1-\sigma}\). Otherwise remove one such slot. Its logical ends remain connected. Their new logical distance satisfies \(d\ge p_e/L-1\), by closing a shortest logical route through the slot and applying the circuit bound. Hence the damage, including the two ends, is \(O(d^{1-\alpha/2})\) and the maximum physical terminal price is at most B. For large B,
\[
                  B\le d^{1+\min(10^{-8},\alpha/200)}.
\]
The removed slot alone is a one-step physical return with independent choices. This contradicts the interval result just proved. Bridge slots are expressly outside this inference.

If B counts all cycles of the expansion, the bound also applies. It gives a fixed power saving on the individual nonbridge price. It alone does not bound the sum on an arbitrary short logical route. The comparison remains a growing-order result with fixed slot parameters.

## Review and controls

An independent review checked the label orders, the half-maximum test, the logical cancellation, and the physical price bounds on changed branches. The scope of inherited labels in the second pool is explicit above. Run `python -B check_logical_polynomial.py` and compare [the saved output](check_logical_polynomial.txt). The [finite control](check_logical_polynomial.py) checks branch-edge coverage through three internal logical sites, arithmetic at 93 rational damage exponents and 800 mock assignments for the costs of unselected routes. It does not verify the limiting argument.

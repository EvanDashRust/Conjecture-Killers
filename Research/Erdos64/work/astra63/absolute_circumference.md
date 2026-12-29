# An absolute bound for the maximum opened circumference

29 December 2026 UTC. Written synthesis of the crossing, price and comparison arguments. The result is a **uniform finite bound by exclusion of a growing sequence**. Its numerical value is not evaluated here. This is not a proof of the unrestricted Erdős–Gyárfás conjecture. A first finite failure still has to be excluded or analyzed, even if its order is bounded by a constant.

## Comparison class

Let N be the least order of a finite nonempty simple graph with no dyadic cycle and minimum degree at least two with at most one bivalent, allowing infinity. A dyadic cycle is a simple cycle with length in \(4,8,16,\ldots\). Use [ordinary bodies and real slots](general_pole_geometry.md#physical-bodies-and-decomposition) of order **strictly below N**. An ordinary body is 2-connected, with two bivalent terminals, all other degrees at least three and no dyadic cycle. For its actual terminal price set A write
\[
         \text{(W)}\qquad [l,2l+3]_{\mathbb Z}\subseteq A
                             \quad\text{for some positive integer } l .
\]
Require (W) on **every** ordinary body of strictly smaller order than the given root. This includes comparisons not embedded in the root. A least-order (W) failure has this property.

**Theorem.** There is an absolute \(M_*\) such that, for every root satisfying these hypotheses, the maximum logical circumference M among all the actual atoms with their parent marker opened is at most \(M_*\). The assertion includes passing roots with that comparison. No bound on maximum degree, packing cardinality, relative gaps of the through spectra or replication of a label is assumed.

### Why the root itself need not fail

Use the [circuit-rooted version](fixed_labels_no_ratio.md#one-logical-cycle-and-its-return-core) of [absolute pricing](absolute_prices.md).

1. Every nonbare slot offers its true interval \([l,2l+1]\), since the smaller bodies in series all pass (W). A parallel opening would give a dyadic already by using two such intervals or a bare edge and such an interval. Thus every atom is rigid. Its opened graph is 2-connected, and the marker completion is simple and 3-connected. The one-defect and smaller-order hypotheses are available throughout genuine subcomparisons.
2. The circuit-rooted maximum bound \(2^{139}M^{76}\) holds for every slot, even at the top opening. A through path at the top uses at most \(M^2\) logical steps by [the elementary path bound](exceptional_price_bound.md#a-low-realization-on-every-slot). The maximum physical through length at the root is therefore at most \(P_*=2^{139}M^{78}\). By two disjoint terminal accesses every physical cycle in this root has length at most \(2P_*\), so every simple physical path has length at most \(4P_*^2\). In particular the ambient parameter \(1000L\), \(L=\lceil\log_2(2M)\rceil\), still suffices for every physical path or power count in the folded tests. Where a proof used the smaller exponent 76 for the root maximum, use 78 in this check.
3. We use [price trimming](route_trim.md) on **circuits**, including reassembled ones. Their sums are dyadic-free, which is the required upper bound on interval excess in that proof. The same applies to the [circuit tile inequality](circuit_tile_cut.md). We do not apply the sharper open-path estimates that use a failed root terminal menu. The [many-rim initial comparison](weighted_marks.md#application-to-high-logical-degree) invokes [original-core persistence](core_rims.md), using [the optimization on circuits](label_rims.md) and its stated smaller-order comparison. Neither the initial family nor its improving exchanges require a failed root terminal menu. The tests use the opening attaining M.
4. The [one-apex count](one_apex_count.md) is applied to successful, strictly smaller folded graphs. When working in many disjoint physical interiors of the original body at once, [the aggregate version](simultaneous_apices.md) requires (W) only strictly below the original order. Each identification is checked at the full physical spectra. The [bounded patch step](bare_return_patch.md) is used on an actual bare return core with its separate damage and label counts. The final disjoint-route and flexible-site arguments use only the specified real tests and true costs. A formal projection that gave a new dyadic at an untested price would not suffice.

Thus the least-failure terminology in the individual rim results below is used through these hypotheses. All asymptotic bounds refer to the same ambient M and the largest opening. In particular no smaller derivation is silently charged at the logarithm of its own circumference.

## A forced bank at separated scales

Suppose there is a sequence in this class with \(M\to\infty\). At each step take an actual logical cycle C of length M in its opening. Write \(\lambda=\log_2 L\) and
\[
 W=\lceil2^{\lambda^8}\rceil,\qquad
 e_i=10^{18i},\qquad
 a_i=\lceil2^{\lambda^{e_i}}\rceil\quad(i=1,2,3),\qquad a_0=1.
\]
The exponents are absolute integers. These scales are chosen to make the comparisons below strict, without any assertion that they are practical sizes. Although each scale dominates the preceding one, \(2a_3W=o(M)\) since every fixed power of \(\lambda\) is \(o(L)\).

For a count \(p(s)\) of maximum-cardinality vertex-disjoint C-ears of cyclic span at least s, use [the three-scale cut theorem](three_scale_cut.md#packing-conclusion). Hence at one \(i\) there is a simultaneous family of size
\[
                           \Omega(M/(WL a_{i-1}))
\]
and span at least \(a=a_i\). Keep one index along a subsequence. These spans are shorter cyclic distances in **logical steps**, not the length of the ear or the price of a passage.

Put \(f=\lceil (WL a_{i-1})^{10}\rceil\) and \(w=\log_2 f\). The [all-long-ear estimate](all_long_ears.md) gives at most \(O(M f^{-2/9}L^{12})=o(M/(WL a_{i-1}))\) of these ears with logical length at least f. The hypotheses \(f\ge2^{\lambda^8}\) and \(f\ge2^{\lambda^7}\) hold. Thus we have at least \(M/f\) vertex-disjoint ears with span at least a and length at most f.

For \(i=1\) we have \(w=O(\lambda^8)\); for \(i=2,3\) we have \(w=O(\lambda^{e_{i-1}})\). In every case
\[
                        w^{10^{15}}=o(\log_2 a).
\]
This provides the slack for all the fixed scale changes in the rest of the proof. In particular an exponent such as 12000 on \(\log F\) below must be **multiplied** by the cost of passing from w to \(\log F\), not simply compared with \(e_i\) in isolation.

## Exhaustion of the four outputs

Apply [the short crossing reduction](short_crossing_reduction.md) with [the first-position refinement](paid_two_prefix.md). We obtain at least \(M/F\) records for some \(F\ge f^2\) with \(\log_2 F\le w^{10^8}\). Every indicated through route has logical length at most \(F^{10}\). Their open supports are private across records, with all the C contacts distinct. Further subselection can fix one of the following types and any finite choice of roles.

1. **A bare direct edge or an active path.** Its span is at least \(a/2\). Put \(P=F^{10}\). Then \((\log_2 P)^{12000}=o(\log a)\), since \(12000\cdot 10^8<10^{15}\). Thus even the span and length thresholds in [arbitrary order for the active case](active_arbitrary_order.md) hold. The possible count \(o(M/P)\) contradicts the supply.
2. **A bare tripod with one designated arm of length one or two.** The pair t,u has span at least a. All three prices are at most \(F^{10}\), and the signed combination at t gives two or four. For the two-step case, the refinement supplies the specified arm into a set of at most \(M/2^{(\log_2 F)^{500}}\) real labels. The arm from t has an even price at most \(4F^{20}+1\). Apply [tripod closure](TripodClosure.md). Its upper scale needs \((\log_2 F)^{900000}=o(\log_2 a)\), valid since \(900000\cdot10^8<10^{15}\).

   More explicitly, the [spare rail](SpareRail.md) excludes three simultaneously separated contacts. Otherwise the [two-bin projection](CloseTripodProjection.md) places whole disjoint double contacts in one rail and isolated contacts on another. The [near-contact dichotomy](clustered_tripods.md) either gives many [ordered windows](OrderedTripodWindows.md), impossible even allowing contacts in rung interiors, or a family of fully [flexible sites](total_flexible_pair.md) with arbitrary intermediate order. In the latter calculation \(\log b_0=O(\mu^{220})\), \(\log U\asymp\mu^{8000}\) for \(\mu=\lceil(\log_2 F)^{110}\rceil\), and \(220\cdot34=7480<8000\). For the clustered case the common divisor is one or two. In the three-separated case it divides the signed power. Dividing *complete* prices by these powers of two preserves the implication from a scaled hit to a physical one. No division of individual physical edges or addition of a spare rail outside its private portion is assumed.
3. **The three-step arm or three-edge path with two external unit incidences.** Here and in the fourth case the number of labels is at most \(M/2^{(\log_2 F)^{100}}\). The [six-step argument](paid_six.md), including its [light-pair proof](paid_six_light.md), applies because \((\log_2 F)^{10}=o(\log_2 a)\). The additional two endpoint choices repair the possible factor three. Counting every nominal length-three connector as a power would be incorrect.
4. **An adjustable bare through menu or a length-two path with an arm from its middle.** The actual access offers from the designated contacts are private off the same small label set. Use [the one-rail discharge](paid_passage.md#the-paid-two-contact-alternatives) with \(P=F\), since \((\log_2 F)^4=o(\log_2 a)\). It uses an endpoint record separately from the records providing internal variation. For the step of four the approach prices are even.

Each alternative contradicts the indicated comparison for all sufficiently late members of the sequence. Therefore M cannot be unbounded. All constants were fixed before taking the sequence. This proves the theorem, conditional on the cited written results and their earlier computational inputs.

## Scope and verification

The maximum over the real derivation, not merely the circumference of the root graph, is bounded. The circuit-rooted price estimate and [price-to-order comparison](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) then bound the physical root order as well. The proof gives no small value for any of these constants. It supplies no enumeration of every smaller order.

In particular, no conclusion of the form “there is no growing sequence, therefore no finite failure” is used here. If the one-defect minimum N is finite, unbounded orders below N are already impossible. The useful assertion is the uniform implication including passing first-crossing roots with no prescribed bound on their order. A separate finite argument is necessary to deduce anything about a specific minimum. Failure of the raw interval requirement alone would not be a counterexample to Erdős–Gyárfás.

The [integration record](VisePacking.md) links the independent calculations and previous checkpoints. The adjacent check files test selected finite instances, topological exchanges, price identities and scale inequalities. They do not certify every dependency of this proof. There is no new Lean theorem here. In particular the limit and ordinary-margin inputs need to be treated as part of any full audit.
## Computing a sufficient cap in principle

[First crossing of a circumference threshold](first_circumference_crossing.md) gives the associated terminating procedure, conditional on the cited fixed-data regional theorem. In particular, for a threshold s inspect a **deepest** occurrence that crosses s. Its children have the price and order bounds computed at s, regardless of what the root will do. The regional comparison at those fixed data bounds this single transition, so admission at s is a finite question. The exclusion above applies to these first crossings even when the crossing root passes (W). Increasing s to the first empty round thus terminates without guessing an unbounded parameter. The finite graph searches in this procedure have not been run to completion.

[The scale check](check_absolute_circumference.py) and [receipt](check_absolute_circumference.txt) compare integer exponents in the hierarchy and check the slot inequalities over a finite sample. This is not an evaluation of a stopping threshold.

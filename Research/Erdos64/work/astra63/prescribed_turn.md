# A nonnegative turn for every prescribed start

**Finite theorem under the listed comparisons.** Let X be a simple 2-connected dyadic-free graph of order below N, the one-defect minimum. Prescribe three distinct vertices \(x,y_0,y_1\). At most one other vertex may be bivalent. The degree of x is unrestricted above two. There is a \(j\in\{0,1\}\) with
\[
               M(x,y_j)\ \ge\ 2d(x,y_j),                         \tag{1}
\]
using longest simple length and distance. The path may visit the other target. In particular for two pairs of contacts at a full four-contact region, every row and every column has a nonnegative turn. The [positive crossing](positive_cross.md) instead gives a **strict** gain somewhere. These different quantifiers will be useful for consecutive cuts.

## Eliminating a separated target

Assume both maxima are at most twice the associated distance minus one. Choose a counterexample of least order, then fewest edges, allowing the extra bivalent to disappear. Both targets and the extra site must be bivalent. Indeed otherwise one of the two turns has site charge at most one, and [the site estimate](site_deficit.md) suffices. Neither target is adjacent to x, since there is a longer route than an edge by 2-connectivity.

Fix one target y with distance D. Suppose \(X-\{x,y\}\) is disconnected. There are exactly two components since y is bivalent and each sees both ends. With x,y and only their incidences to that component, either side forms a block chain between the two ends by 2-connectivity. If one chain has no internal bivalent then it gives positive gain, since each nonbridge contributes at least three and there are at most one more bridges than nonbridges. In this no-spare case at least one nonbridge is necessary since x,y are nonadjacent. Hence the two chains have one spare each. By the [private single-loss count](spare_detour.md#the-single-loss-in-a-private-piece) their maxima are at least twice minimum minus two. Both minima are D, since otherwise one maximum is at least \(2D\).

Use C for the chain containing the other target z. If x has at least two incidences in C, its first block is nonbridge. Follow the block chain up to z. Every preceding nonbridge gives gain at least three, and a last block with z internal gives gain at least zero even allowing its unused chain exit as one spare. No consecutive bridges occur before reaching z. If z is a joint, include the whole block ending there, which is either an ordinary nonbridge or a bridge already paid by an earlier nonbridge. Thus the x,z turn in C has nonnegative gain, contradicting the assumption in X.

Otherwise x and y are both leaves in C. The y,z turn in C has maximum at least \(2s-1\) for its minimum s by the same argument allowing one initial bridge. It avoids x. A shortest y,x route and a shortest y,z route in C share their initial edge, so \(d_X(x,z)\le D+s-2\). Go from x to y by the other chain and then to z in C. This gives
\[
                  M_X(x,z)\ge(2D-2)+(2s-1)>2d_X(x,z),
\]
again impossible. This proves connectedness after deleting x and either target. In particular the use of two chains did not revisit a target at the join.

## The separate terminal distances

In \(X-x\) use its neighbors as the set of left marks, and the two targets on the right. Apply [arm pruning](core_detour.md#core-and-arms) with one auxiliary vertex at the targets for ordering. It only bundles left arms. A component missing all surviving left marks on deleting a site would already be separated after the same deletion in X, restoring each private arm at its attachment. The auxiliary vertex is not used for any graph comparison. The remaining K has at least two left marks by 2-connectivity of X, and every component after any one deletion meets both surviving mark sets. No target can be a left mark. This would give an edge from x to the target or a private interior disconnected on deleting x and the target, already excluded.

Write \(a_i,2a_i-1+\sigma_i\) for the minimum and maximum on the left arm at i, including an initial bare edge as a possibility. By the cited private-piece count \(\sigma_i\ge0\) except at most one arm with the spare in its interior, where \(\sigma_i\ge-1\). Put \(D_j=d_X(x,y_j)\). Every actual crossing price h in K from i to \(y_j\) satisfies
\[
                    D_j-a_i\le h\le2(D_j-a_i)-\sigma_i .         \tag{2}
\]
Use a shortest and a longest arm separately.

If K has a cut vertex use the [two-leaf selection](fixed_chart.md). If K is 2-connected and lacks an interior separating pair between the mark sets use the selection lemma of the same note. In either case choose two left marks and the two right marks for [complementary charts](chart_ports.md). If p,q are the two matching sums of proper minima, the charts give one matching of unrestricted maxima totaling at least \(2\min(p,q)+\max(p,q)\). Both matching sums of the lower numbers in (2) coincide and are at most \(\min(p,q)\). Thus (2) gives \(\max(p,q)\le1\), impossible with distinct contacts.

Thus K is 2-connected with an interior pair. If there are three or more left marks, every such mark has degree two in K. Otherwise delete that mark's arm except its two ends. At least two other arms still join x to the core. The result is 2-connected by the [arm deletion test](spare_detour.md#the-interior-pair), with the mark full and x of degree at least two. Neither target is deleted. The minima cannot decrease or the maxima increase, and order or edge count drops. This contradicts the specified minimization. No degree-two requirement on x in the original X was used.

## One lost unit in the transport

Use the notation and separator geometry of [the adjusted start proof](four_start_charges.md#transport-with-unequal-starts) and [the single-spare budget](spare_detour.md#budget-and-ordinary-approaches). Start on the left at x with its actual arms. Start on the right with the two real sites \(y_j\), charging \(-D_j\) for minima and \(-2D_j\) for maxima. This is the same two-score convention as in [the positive crossing proof](positive_cross.md#the-budget), with the stronger upper assumption of minus one on both complete routes. At every common interface we get
\[
                              I_L+O_R\le-2,                     \tag{3}
\]
and the same with the sides exchanged. Indeed the joined minima with their start charges are nonnegative and each joined maximum score is at most minus one. Each of the two paths compared separately is simple since at least one side is clean.

For precision take a maximal separator chain with an interior pair included. The left initial estimate precedes the last listed step at the targets. With two left marks, their initial \(H=F_0+F_1-2Z\) equals \(\sum\sigma_i-2\), giving \(I\ge-1\) without the spare in the arms and \(I\ge-2\) with it. There is no initial private gap without a step, by 2-connectivity of K. A larger left end up through its first pair, omitting pair resources, gives \(O\ge-1\) in the ordinary case by [ordinary approaches](spare_detour.md#budget-and-ordinary-approaches), and \(O\ge-2\) with the spare inside by [the larger-end estimate (6)](spare_detour.md#a-larger-end-containing-the-spare). Its core-degree assumption was checked above.

The initial right \(I\) is one. A rung, active overlap or disjoint step gives \(O'\ge I\) except for a possible loss of one on a step having the spare in its interior, by [the one-loss transport](spare_detour.md#transport-across-an-interval-containing-the-spare). The gaps give \(I'\ge O\) with the same one-loss allowance by [whole rails](paid_rails.md). The separate charges on the right are constant throughout an individual prefix extension, as in the adjusted start proof. The right pair is followed inward immediately by a listed step. In particular a unit rung is allowed.

Join just after that first right step, propagating the left estimates up to it. A spare in an arm, step or whole moving rail can be charged only once, because those open interiors are disjoint. A mere endpoint of a piece costs nothing. Hence
\[
                           I_L+O_R\ge-1+1-1=-1 .
\]
This contradicts (3), proving (1).

## How it will be used

With two pairs of distinct contacts in a 2-connected region, name any left contact x and take both opposite contacts as the two targets. The unused left contact can be the spare. This supplies a nonnegative gain continuing **any** specified state. One can repeat the test in the other direction. It is not a claim that the two input choices have distinct successful continuations. The proof retains the cited earlier computer-assisted dependencies. The simultaneous application on genuine physical cuts is in [the extended cut comparison](cut_continuation.md).

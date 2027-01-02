# A parity switch when several jump destinations are literal hubs

This is an independent finite strengthening of the [four-jump calculation](FourJump.md). At one actual hub, two different approaches can coexist if the original path is omitted on **both** sides of that hub. This permits a different obstruction even when no degree or post-deletion repair estimate is available.

## 1. A parity fact about attaching a list of segments

Take m vertices called junctions, two of them s,t different, and \(m-1\) distinct segments. At each of the two ends of each segment there are **two different** permissible junctions. Choices are separate for now. Suppose one assignment gives a spanning path from s to t through all segments. Then some other assignment does too.

Orient each segment arbitrarily in either direction and assign its ends according to their lists. Count the choices with exactly one arrow entering each junction but s and exactly one leaving each but t, using zero for the two exceptions. Such an object consists of a directed s,t path and possible additional directed cycles. If any cycle occurs reverse the cycle containing the lowest indexed vertex off the s,t path. This is a fixed-point-free involution even on a loop, since the two ends of the segment are distinguished. Every spanning assignment contributes exactly once.

For fixed orientations the count modulo two is the product of two determinants over the binary field. In one, each column is the incidence vector of the two choices at the head of one segment, with the s row deleted. In the other use the two choices at each tail with the t row deleted. Indeed the count for each is a permanent, and the head and tail choices are independent. A full column has even sum. Thus the determinant is independent of which one row was deleted, since the omitted row is the sum of the others. Reversing **all** segment orientations swaps the two factors up to this harmless row choice. Orientations pair off without fixed points. The number of spanning assignments is even and positive. This proves the claim.

## 2. A physical realization

Let P be a least high path as in [FourJump §2](FourJump.md#2-the-least-high-path-and-its-contacts), with gap g. Choose actual junctions on P in order, at least two. Keep the prefix through the first and suffix from the last fixed. In every interval between consecutive junctions trim a positive length from both ends, leaving a nonempty central segment. Each of its end sites now has two possible approaches.

* The default option is its trimmed stub of P to the original junction.
* The other is an actual ear to **another junction**, with price strictly less than the corresponding stub.

Suppose all ear interiors are off P and pairwise disjoint. Require the particular admissibility of the original test, including staying in the proper open set when required. Suppose the **sum of the trimmed lengths** is less than g. Then this configuration cannot occur. Indeed the default assignment is a spanning path in §1. Another spanning assignment lifts to a single simple physical path. Its chosen stubs are disjoint away from their junctions, its retained middle segments are disjoint, and no added ear uses a P site internally. A junction passed by two new ears uses no old stub, and still occurs only once on that traversal. An exterior end seed, if it coincides with a junction, still has degree one on the variable part. The new price has saving strictly between zero and g, impossible.

For example the three junctions \(0,h,2h\) can receive the four variable end positions in order at the other choices \(h,2h,0,h\). Both ears into h are needed for the change using all four alternatives. Keeping only a move with one new incidence at each junction misses this case.

## 3. No finite set can carry a full limiting interval by itself

In the notation of FourJump, take an interval I of positive limiting length with full tip coverage by \(r_n=o(g)\) jumps whose two tips lie in that interval up to vanishing errors. More precisely assume there are sets of such jumps with pairs tending uniformly to \(I^2\) in the sense that the distance of each tip to I tends uniformly to zero, and with the union of tip coordinates dense up to a vanishing mesh on I. These sets can be chosen on the entire limiting coverage component in the ordinary, cycle and two-contact tests of that note.

**Claim.** Their endpoint matching numbers tend to infinity. Here only P-tip multiplicities are used in a matching.

Otherwise there is a bounded list of actual junctions meeting every indicated jump at one or both tips, by a maximal matching on P sites. Use just the sites actually serving the indicated jumps. Pass to a subsequence so their number is fixed and all scaled positions converge. There are at least two distinct limiting positions. If there were just one position h, (4) of FourJump forbids variable tips in a punctured neighborhood of h even on the inward side of an endpoint of I, contrary to coverage.

Take the distinct limiting positions in their actual order. Treat the sites tending to one such position as a single **short interval of P** from its leftmost actual junction to its rightmost one. These intervals are disjoint with total length \(o(g)\). At every side between consecutive intervals, prescribe a small open range of possible trim lengths between \(\alpha g\) and \(2\alpha g\), with fixed \(\alpha>0\) chosen small enough that all ranges are disjoint, central segments remain nonempty and their total trim cost is at most \(g/2\). One may take the ear mouths at scaled positions in the middle half of these ranges. Every such range has arbitrarily many candidates at distinct, macroscopically separated positions for any required fixed finite number of choices. Their other tip must be in a different junction interval by the span bound.

The chosen ears can have disjoint open interiors. At any one range take more mutually separated candidates than the total number of arms sought. Their open parts are mutually disjoint by (4), using the near distinct tips. Each already chosen ear can hit at most one of these open parts, or joining the two tips via that ear gives the same forbidden shortening. Select greedily across the ranges.

Apply §1 with the junction **intervals** as vertices. Inside any one interval a spanning assignment requires just two visits of attachment ends, using a fixed exterior stub for the two outside ends. Join by the intervening P portion, allowing length zero. There is no repeated interval and no conflict with the chosen arms. The initial assignment uses the entire width of each interval. The alternative uses no more, and at least one real trimmed stub was replaced by an \(o(g)\) ear. The saving is positive and at most the total trim cost plus the total interval widths, less than g. This contradicts the same physical price gap.

Thus concentration on finitely many star tips throughout a full covered component is impossible even with unbounded degrees. In the uniform all-cycle-scale situation of FourJump, bounded degrees or a sufficiently small repair cost already contradict any such macroscopic gap. At lower scales the two arguments constrain **different** portions of the same configuration. The variable-tip regions cannot all use finitely many hubs, and without repair one cannot simply assume that a *local* concentration of jumps on a finite hub set is impossible.

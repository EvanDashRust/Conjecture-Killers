# Direct exits at a common occupied vertex force smaller width failures

31 December 2026 UTC. This strengthens [the fan scale test](fan_internal_scale.md). The distance between stations on different paths will use their **actual private prefixes**. The broad-interval comparison is on the internal logical scale, even if the physical price is much higher. Consequently the result has no loss depending on the number of occupied price classes.

## 1. A scale-sensitive serial bound

Give each ordinary slot the notation \(a,p,w,D\) of [the serial calculation](fan_internal_scale.md#2-a-serial-inequality) for minimum, maximum, consecutive width and largest bare count on a logical circuit in its own raw derivations. Write \(F=w+D\), and h for the largest gap of consecutive entries in the menu (internal gaps only). As \(F\to\infty\), uniformly,
\[
                  h=o(F),\qquad w\ge(1+\gamma)a-o(F)            \tag{1}
\]
for an absolute \(\gamma>0\). This includes slots with arbitrarily many raw summands. No parent obstruction or external bound is needed.

When \(D=o(F)\) this follows immediately from the [serial bound](fan_internal_scale.md#2-a-serial-inequality). On any other contrary subsequence we can take \(F=O(D)\). Regard the raw derivations in this one slot as a family with common parameters \(D\le M'\le K'\le C D\) from [cardinality pricing](cardinality_prices.md). Each individual raw root is qualified **at that common scale** by its numerical interval excess, since its entire menu occurs up to translation inside the slot, and \(E\le w=O(D)\). Thus [circumference mesh](circumference_mesh.md#3-descent-and-scope) gives both the gaps and the minimum \(o(D)\) uniformly on the individual raws. The bound on internal gaps passes to the sum.

Disregard for the lower bound on w all terms of maximum above \(\sqrt D\), fixing each at its minimum. Their total minima, and a unit per such term, cost \(o(D)\). Indeed at most boundedly many maxima exceed w, by [the list test](width_rank_budget.md#1-bounded-rank-along-a-descent), hence their minima are covered by the preceding uniform estimate. The other disregarded terms have total maximum \(O(w)=O(D)\) and each has minimum a vanishing fraction of its maximum by [ordinary detour divergence](physical_detour_diverges.md). On the remaining terms use the small-term argument of [the serial inequality](fan_internal_scale.md#2-a-serial-inequality), now with \(O(\sqrt D)\) endpoint losses in uneven addition. It gives width at least \(1+\gamma\) times the sum of their minima plus one unit per term, allowing the same factor on those units. All joining units beyond one per term cost at most a further one. This proves (1).

Here is the consequence for **two** such slots into one vertex with a simple real connecting path of cost s between their other ends, private off the ends. If their intervals have widths \(w_i,w_j\) each at least the opposite largest gap, then
\[
                         w_i+w_j\le a_i+a_j+s.                    \tag{2}
\]
Use the two separate translations in [the broad-arm test](fan_internal_scale.md#3-wide-arms-and-small-gaps). In particular at any fixed \(\epsilon>0\), two arms with
\[
      B\le F_i,F_j<2B,\qquad
      w_i\ge\epsilon F_i,\quad w_j\ge\epsilon F_j
\]
cannot have \(s\le c_\epsilon B\) for some fixed \(c_\epsilon>0\) and all sufficiently large B. This follows directly by substituting (1) in (2). We did not compare \(p_i\) to \(p_j\).

## 2. Families with no common upper scale

Take a physical path X of length \(O(M)\) and distinct bases \(x_i\) on it, with \(\Omega(M)\) bases. At each i there is a private physical path starting from \(x_i\), of length at most \(C d_i\), with \(d_i\to\infty\) uniformly. The other sites of all these paths avoid X and one another. On this path there are at least \(\eta d_i\) different positions with ordinary slots of maximum at least \(\eta d_i\) to the same vertex y. The slots are private off their specified contacts, meet the corresponding path at the nominated site alone and avoid the other paths and X off their specified ends. The vertex y is not on any of the private paths. It can be on X; in that case keep bases on one side of it. A bounded list of possible y's with the same total position count can be handled by pigeonholing one per path and then a linear sublist.

Suppose each internal scale F is at most \(O(M)\). It suffices even to bound its logarithm by \(O(M)\). Then on a linear number of these paths at least a fixed positive fraction of their \(d_i\) slots satisfy simultaneously
\[
                  D\ge\delta d_i,\qquad w=o(D)                    \tag{3}
\]
with \(\delta>0\) fixed. In fact the discarded fraction of paths can be required arbitrarily small within a fixed y and side.

The lower bound for D holds on all but an arbitrarily small fixed fraction of slots relative to \(d_i\) on **each** path by [the single fan test](fan_internal_scale.md#1-statement), for a suitable \(\delta\). Keep at least \(\eta d_i/2\) on each. For a fixed \(\epsilon>0\), count the slots with \(w\ge\epsilon F\) among these. We show that over the entire family their count is \(O_{\epsilon,\delta,C}(M)\).

At each dyadic scale \(B\le F<2B\), the stations on one private path are \(c_\epsilon B\)-separated by (2). Since \(d_i\le 2B/\delta\), there are boundedly many. The scales with \(B\le 4 C d_i/c_\epsilon\) therefore cost only a constant per private path, because \(B\ge\delta d_i/2\). At all larger scales there is at most one per path. Two of the latter from different paths at a common scale use their prefixes and the X gap as the real connecting path in (2). Both prefixes together cost at most \(c_\epsilon B/2\). Thus their bases are \(c_\epsilon B/2\)-separated on X. This costs \(O_\epsilon(1+M/B)\) at that scale. Geometric summation and the bound on the number of possible scales prove the total.

As \(\min d_i\to\infty\), for each fixed \(\epsilon\) only \(o(M)\) private paths can lose at least \(\eta d_i/4\) slots in this last deletion. Let \(\epsilon\) tend to zero sufficiently slowly. The remaining slots satisfy (3).

## 3. Actual width failures

In each retained slot choose one constituent raw attaining its D. Its open logical circumference \(M'\), measured over its own derivation, obeys \(D\le M'=O(D)\). The raw width is at most the slot width by fixing all the other choices. Hence every selected raw gives a new instance of sublinear width at **its own** logical scale. By [superlinear degree](repeated_receiver_degree.md) a lowest macroscopic opening there has maximum logical degree \(\omega(M')\). These statements are uniform on the array in the sequential sense: any contrary choice of one member per graph would give a contrary sequence of individual real raw bodies, still below N.

The open parts of just these slots now have total physical order \(\omega(\sum_i d_i^2)\), where the sum is on the retained paths. Indeed every such opening is simple with at least its maximum degree plus one sites, and only the two slot ends may need to be excluded from the charge.

For example this applies on proper x,u passages inside different W's of [the repeated-receiver comparison](repeated_receiver_degree.md#5-precise-remaining-case) if at least \(\eta d_T(x)\) internal sites on each have direct high-price slots as above to the bounded T, with \(d_i=d_T(x)\). Truncate each passage just before its u end; all internal sites remain and none of these passages uses any other label or any other base. The old rail X can be fixed at minima, and its total cost is \(O(M)\). On such a linkage the chosen slot scales are \(o(M)\) by the whole proper price bound, since a direct slot on a W to T can be reached from x and used at maximum, and any raw's logical circumference is at most twice its terminal maximum. Thus the newly forced width failures occur in strictly smaller bodies at uniformly sublinear **but diverging** scales. This conclusion is conditional on the direct high-slot alternative. It does not assert this alternative merely from a high degree, or license arbitrarily many recursive descents in a fixed finite graph.

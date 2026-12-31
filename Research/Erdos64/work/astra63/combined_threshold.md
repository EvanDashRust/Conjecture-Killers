# A combined two-slot threshold at the preceding power

31 December 2026 UTC. [Vivian 615, addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/886e5cea/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-615.md) improves the two individual thresholds by using an absolute margin in the movement count. Here the controlling quantity is the **sum** of two prices. We use [uniform windows](uniform_windows.md) at both ends of that sum and distinguish the position of the old bare count between dyadics.

## 1. Scope and statement

Use exactly the [lowest large opening under an interval-width failure](two_large_slots.md#1-setup-and-conclusions). The common logical scale is M, \(w=o(M)\) bounds the width of all terminal intervals in the initial menu, all strictly lower logical circumferences in the chosen occurrence are \(o(M)\), and \(D=\Theta(M)\) is the maximum bare-edge count on one marker-free circuit in the opening. A macroscopic slot has true maximum at least \(cM\) for some fixed \(c>0\). Consider two such slots g,h, with respective maxima p,q. Always require their individual lower bounds. Write \(\lfloor x\rfloor_2\) for the largest power of two at most x.

There is a fixed \(\delta>0\) such that, with
\[
                        J=\lfloor(1+\delta/2)D\rfloor_2 ,
\]
whenever
\[
                          p+q\ge J-\delta D,                   \tag{1}
\]
the two slots have a common endpoint y of logical degree \(\Omega(M)\), and no three-edge cut contains both slots. The constant \(\delta\) uses the absolute upstream counting constants. The starting threshold in a sequence may depend on c. Since \(J-\delta D\le(1-\delta/2)D\), a sum near D always suffices. On a sequence bounded away from the next power one can compare to the preceding power itself.

If a single macroscopic g has \(p\ge D-o(M)\), then **all** other macroscopic slots must form a star together with g. When another such slot exists their common endpoint has degree \(\Omega(M)\). With this stronger hypothesis on g, outside prices for each pair g,h have only \(o(M)\) distinct values. This permits the [common-end tests](residual_hub_returns.md) even when h has much smaller price than g.

## 2. A third slot and the actual outside cost

Let A and B be the menus of g and h. All the hypotheses of [the full sum test](uniform_windows.md#4-two-menus-through-their-whole-range) hold. In particular on every interval of length comparable to M inside \([0,p+q]\), all but \(o(M)\) values are in \(A+B\). This holds also in any shorter subinterval of a fixed such interval. On the circuit class through the marker e the [third-menu exclusion](half_addition.md#4-a-ban-on-three-large-independent-terms) applies unchanged, so there is no macroscopic third slot and there are \(o(M)\) different outside prices in total. These are true terminal prices with g,h omitted.

Let \(0<\delta<1/100\) initially. On an actual marker-free circuit containing both slots, suppose a third slot j has maximum at least \(3\delta D\). Minimize all remaining slots with sum s. By [the minimum-cost check](two_large_slots.md#2-combining-the-two-tests), \(0\le s\le D+o(M)\). In C, the menu of j, every interval inside \([0,3\delta D]\) of fixed positive length fraction of D has density at least half minus \(o(1)\). Thus
\[
          [\delta D/4,\ J+\delta D/4]_{\mathbb Z}
                                 \subseteq A+B+C .              \tag{2}
\]
Indeed for each target t in this interval, the intersection
\[
                [0,3\delta D]\cap[t-(J-\delta D),t]
\]
has length at least \(\delta D/4\). It supplies linearly many distinct prices in C. Their differences from t lie in \([0,J-\delta D]\subseteq[0,p+q]\), so one belongs to \(A+B\). All three choices are independent.

We have \(s+\delta D/4<2J\) eventually. If \(s+\delta D/4\le J\), use J, and otherwise use \(2J\). In either case the chosen power minus s lies in the interval of (2), impossible. Thus each further slot has maximum below \(3\delta D\).

Let \(B_0\) be the constant bound on the number of nonbare circuit slots with maximum above w from [width rank](width_rank_budget.md). All other nonbare slots have summed maxima \(O(w)\). Hence all outside prices of this marker-free class are at most
\[
                             D+3B_0\delta D+o(M).
\]
Among them, every \(v\le D\) in \([\delta D,J]\) or \([J+\delta D,2J]\) must correspond to a hole of \(A+B\) by subtracting v from J or \(2J\). These two sets have total cardinality \(o(M)\). The remaining values through D have total count at most \(2\delta D+O(1)\). Including the prices above D and the marker class gives
\[
                   |V|\le (2+3B_0)\delta D+o(M),                \tag{3}
\]
where one may even include the formal shift one or two on the marker class. The coefficient in (3) is independent of c and \(\delta\).

## 3. Excluding disjoint ends and small degree

For disjoint g,h the [formal two-track theorem](formal_track_edge.md) bounds the maximum movement by an absolute constant times (3). The last step in [Vivian 615](https://github.com/EvanDashRust/Conjecture-Killers/blob/886e5cea/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-615.md) therefore applies. In detail if no third edge completes a three-edge cut, all other real slots are compatible with g,h and their maxima are bounded by the movement maximum. The [weighted open-cycle bound](two_track_circumference.md) gives \(O(\delta D)+o(M)\) circumference in the physical remainder without g,h,e, including internal cycles of slots. If a marker-free circuit attaining D uses both slots, its outside cost is at least D, already impossible. If it uses neither, the circumference bound precludes it. If it uses exactly one, [linear omission](linear_omission.md) on the remaining path supplies interval excess at least \(aD-O(\delta D)-o(M)\), \(a>0\) absolute. At most six sites were damaged. Restoring the missing slot at minimum \(o(M)\) contradicts dyadic avoidance for sufficiently small fixed \(\delta\).

If either kind of pair is in a three-edge cut, use the two shores in [the cut proof](two_large_slots.md#4-excluding-a-three-edge-cut). Each nonsingleton shore has its two contact lengths counted in V up to a fixed translation by the other shore's turn. Its physical circumference upon omitting e is \(O(\delta D)+o(M)\) by the block argument in §3 of that note. Indeed each turn restriction has the same number bound, at most five lost sites in the shore and two additional joint losses in a block. The D circuit either stays in a shore, impossible, or crosses exactly twice. The two remaining paths then give the same omission excess after the two missing costs are restored at minima. This excludes the cut.

If g,h have a common end y, remove y and all its slots. With e restored when available, all turn prices between the other ends are counted in V. The same block argument now costs at most \(d_R(y)+4\) damaged sites at a block. Hence physical circumference after omission of e is
\[
                      O(\delta D+d_R(y))+o(M).
\]
The long circuit avoiding y gives the required degree bound immediately. A circuit attaining D through y gives it instead by the omission bound on the remaining path, since at most two of its D bare edges were lost and both restored minima are \(o(M)\). All constants in these order estimates are absolute. Fix \(\delta\) sufficiently small to absorb the terms in \(\delta D\) throughout, before using the asymptotic conclusions.

## 4. A single dominant slot

If \(p\ge D-o(M)\) and \(q\ge cM\), we can take arbitrarily small fixed \(\delta\) in §2. Formula (3) then gives \(|V|=o(M)\). The same proof shows every other slot of any circuit through g,h has maximum \(o(M)\). In particular a third macroscopic slot cannot occur on any circuit containing both.

Every further macroscopic slot must meet g by §3. If two use different ends of g, the triple with g has no common end. The three-edge criterion puts it on one circuit, since a cut containing g and either of the other two has been excluded. This contradicts the preceding paragraph. Thus if there is at least one other macroscopic slot, all of them share the same high end. The count, access and common-end tests still require their own hypotheses; in particular, a bound on the number of prices is not by itself a bound on their maximum after one high site is removed.

[Finite checks](check_combined_threshold.py) and [output](check_combined_threshold.txt) cover the two overlapping windows, omitted-price charge, and dyadic choice at transitions in J. The argument is conditional on the cited written graph and analytic inputs, and does not rule out a width failure.

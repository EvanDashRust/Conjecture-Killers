# Two large slots localize all remaining prices and exclude three-edge cuts

31 December 2026 UTC. Written application of [the two-prefix sum theorem](half_addition.md) to a rigid opening. The two complementary tests use different rights. With the marker, one has an actual terminal width bound. Without it, one has forbidden dyadics on genuine simple cycles. The proofs below use the union of both sets of complementary prices **only after** bounding each separately.

## 1. Setup and conclusions

Use the [lowest large opening of a width failure](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure). The whole ordinary derivation has order below N, its root terminal menu has maximum integer interval width \(w=o(M)\), and the chosen occurrence has a simple rigid skeleton R with unavailable marker e and a marker-free circuit of length \(\Omega(M)\). Every strictly lower opening here has circumference \(o(M)\), uniformly. All actual slot prices are those of the original physical graph.

Let D be the maximum **number of bare edges** on one marker-free circuit here, increased to three. Then \(D=\Theta(M)\). Indeed [linear minimum pricing](cardinality_prices.md) bounds M by a constant times the maximum bare count in the derivation starting at this occurrence. The lower openings have bare count \(o(M)\). Call two distinct real slots g,h large in this note when their respective maxima satisfy
\[
                         p_g,p_h\ \ge D-o(M) .                  \tag{1}
\]
Any two may be chosen on a subsequence. In particular the conclusions apply at threshold D itself.

For every logical circuit of R through g and h take the set of actual total costs **outside these two slots**, also excluding the marker if present. Denote the union of these sets by V. We prove:

1. Every other slot on any of these circuits has maximum \(o(M)\), uniformly. All values in V are \(O(M)\), and \(|V|=o(M)\).
2. The edges g,h cannot lie together in a three-edge cut of R. This includes cuts containing e.
3. If g,h have a common end y, then its logical degree is \(\Omega(M)\).
4. Any family of at least three real slots meeting the same lower bound in (1) must have one common vertex, of logical degree \(\Omega(M)\).

These are statements about a proposed sublinear **width**, not directly about small interval excess. In particular no inequality bounding the number of slots at one high vertex follows in item 4.

## 2. Combining the two tests

Put \(T=\min(D,p_g,p_h)\). On the whole actual g,h menus A,B the [two-prefix test](half_addition.md#3-all-prefixes-above-an-ordinary-bodys-logical-scale-and-width) applies with this T. Both widths are at most w since each slot occurs on a terminal template. The strictly lower logical scales are \(o(M)\). Hence
\[
                      |[0,T]\setminus(A+B)|=o(M).              \tag{2}
\]
All cardinalities refer to integer points.

On circuits containing e, first delete the marker. These are terminal templates through the two slots. Their outside menus may be taken in union, since every price permits every choice on both slots. By [the third-menu exclusion](half_addition.md#4-a-ban-on-three-large-independent-terms) no other slot maximum reaches any positive fraction of M on such a route. In fact all the outside prices here are \(O(M)\) since [width rank](width_rank_budget.md) gives \(O(M)\) logical steps and, on any simple path, a total of \(O(w)\) in maxima of nonbare slots at or below w, with only a bounded number of exceptions. Thus the same exclusion on a bounded number of intervals of length T gives \(o(M)\) distinct outside prices for the marker class.

On circuits missing e each slot has true minimum \(o(M)\) uniformly by [short minima](shadow_prices.md). Indeed the opening is qualified by its own excess at most w and its own logical circumference comparable with M. In particular on any of these circuits the **total** minimum on all nonbare positions is \(o(M)\), by the same width-rank bound (split the circuit into two paths).

Suppose some such circuit through g,h has a third slot j of maximum at least \(\delta M\), for fixed \(0<\delta<1\). Fix all positions other than g,h,j at their minima, of sum \(0\le s\le D+o(M)=T+o(M)\). Take a small constant
\[
              0<\sigma<\min(1/20,\delta/10),
\]
so \(4\sigma T\le\delta M\). The j menu C satisfies the same half-prefix estimate at every fixed positive fraction of T up to \(4\sigma T\).

If the first dyadic \(P\ge s+\sigma T\) has \(P-s\le T\), all prices of C up to \(\sigma T/2\) give \(P-s-c\in[0,T]\), and there are \(\Omega(M)\) such c. If \(P-s>T\), use instead the earlier dyadic \(P/2\) **when** \(P/2-s\ge\sigma T/2\); this case has a positive linear residual below T, so use prices up to \(\sigma T/4\). Otherwise \(P-s<s+\sigma T\le T+\sigma T+o(M)\), and the prices of C in \([3\sigma T/2,4\sigma T]\) number at least \(\sigma T/2-o(M)\). All give \(P-s-c\in[0,T]\). In every case (2) yields a genuine simple dyadic, impossible.

This excludes every further slot of maximum comparable to M. Again by width rank the sum of the remaining nonbare **maxima** is now \(o(M)\). Thus every outside value v on the marker-free circuits belongs to \([0,T+o(M)]\). Each \(v\le T\) gives an interval \([v,v+T]\) containing a dyadic from one common finite list. Indeed use the first power at least \(\max(v,T/2)\) for \(v\le T\); discard the \(o(M)\) possible integer values above T. The list of powers between \(T/2\) and \(2T\) has bounded size. At each candidate P the distinct differences \(P-v\) must be missing in (2). Thus the number of those v is \(o(M)\). This completes item 1. The tests are separate, so one may also charge the formal marker either of the lengths one and two for **counting**. The enlarged union would still be sparse. No physical cycle with such a formal price has been used.

## 3. A deleted edge in an ordinary two-site test

We give the auxiliary argument so that a lost marker incidence need not be charged by an artificial price on a physical cycle.

Let F be a connected finite simple dyadic-free physical graph of order at most N, with \(o(M)\) sites of degree less than three. Let \(s,t\) be distinct. Suppose F is 2-connected or becomes so on restoring one missing edge e, with the restored edge available **only in the test below**. For all simple s,t paths allowing e, record their lengths with e valued at zero. If the number of these lengths is \(o(M)\), then
\[
                             \operatorname{circ}(F)=o(M).      \tag{3}
\]
The 2-connected case follows by [ordinary counting](linear_terminal_unbounded.md) and two disjoint links to a cycle. Otherwise the block tree of F is a single chain between the endpoints of e. Indeed at each cut site the two endpoints must lie in distinct components, with no other components. Each nonbridge block has \(o(M)\) low sites counting its at most two joints too.

Every nonbridge block on the s,t chain in F permits all its turns between its two prescribed sites, by fixing the rest. For every nonbridge block off this chain take an s,t path **using e** in the restored 2-connected graph. Such a simple path exists by two disjoint approaches from the sources to the ends of e with truncation, or by placing the edge st and e on one cycle in the augmented graph. In the latter argument admit a parallel st if necessary. An off-chain block must be traversed between its two chain contacts, with an endpoint of e used at a chain end. Indeed after cutting at e the two portions go to opposite ends of the block chain and must traverse each whole intervening block in the corresponding end portion. This remains true when s or t itself is a cut site. Only one of the two portions uses the interior of that block, and its two contacts are distinct. Fix the rest, gaining all the actual lengths of this turn as a translated subset of the price test. In either situation [ordinary counting](linear_terminal_unbounded.md) in the **actual block** bounds the maximum turn by \(o(M)\) uniformly, and its circumference by twice that. This proves (3). In particular all degree and dyadic hypotheses for the counting theorem pertain to subgraphs of F without e.

## 4. Excluding a three-edge cut

Suppose g,h and a third edge j constitute a cut. After deletion there are two shores. A nonsingleton shore has three different contacts and is 2-connected by [the cut argument](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). This remains true after expanding its real internal slots. Use e for connectivity only if it is internal to a shore. Remove it before any physical test. The marker-free shore is connected with at most five damaged sites. If e belongs to the cut no restoration is needed in either shore.

In each nonsingleton shore take the turns from its g contact to its h contact. The other shore supplies an independent fixed turn, trivial at a singleton. Each choice of a turn in the first shore, even one using e as a formal passage, gives a circuit of R through g,h after restoring these two slots as logical edges. It never uses j. As usual a passage between distinct logical sites uses only whole slots. In particular item 1 gives \(o(M)\) different turn prices when e is valued at zero. Section 3 shows that each real shore has circumference \(o(M)\).

Take the given long marker-free circuit of the opening. It cannot stay within a shore, so uses exactly two cut edges. Delete those two entire slots from it. The remaining two shore passages have total physical price at least the logical length minus two. Use their actual fixed ends. Both shore menus are independent, including a singleton supplying just a zero. By [linear omission](linear_omission.md) the sum of their interval excesses is \(\Omega(M)\), since the total maximum is \(\Omega(M)\), the damage is bounded and the shore circumferences are \(o(M)\). If one side is a singleton use zero for its excess. With the two removed slots fixed at minimum, of combined cost \(o(M)\), the resulting physical cycle interval has positive excess. This is impossible. It proves item 2, including when the long circuit uses only one of g,h.

## 5. A common endpoint

Suppose g and h meet at y with \(d_R(y)=o(M)\). Delete y and **all** incident slots. In the remaining logical graph the marker, if still present, restores 2-connectivity by 3-connectivity of R. Expand the other edges and omit the marker. This is an actual connected graph F with at most \(d_R(y)+2=o(M)\) low sites. Put s,t at the other ends of g,h, which are different by simplicity. Each s,t passage in the restored graph completes a logical circuit with g,h. By item 1 and §3 again \(\operatorname{circ}(F)=o(M)\).

The long marker-free circuit thus uses y. Its complementary passage in F after omitting the two edges at y has maximum \(\Omega(M)\). The same omission test gives positive excess on restoring the two missing slots at minimum. This contradiction proves item 3.

Finally, if three large edges do not all share an end, the [three-edge criterion](two_track_circumference.md#the-three-edge-use) gives a common cycle unless the three form a cut. In the case of a triangle the cycle itself suffices, and if two share a site, remove that site and take a path between the other ends through the third edge in the remaining 2-connected graph. The cut case is excluded by item 2 and the cycle by item 1. Thus every triple has a common end, which gives item 4 by fixing two edges of the triple.

It remains possible here that two disjoint large slots with no third cut edge have very few outside lengths, or that several large slots use a single high site. The interval-width failure itself has not been excluded.

The [finite replay](check_two_large_slots.py) and [output](check_two_large_slots.txt) check the missing-edge block test, logical cuts and dyadic coverage arithmetic. No asymptotic assertion is verified mechanically.

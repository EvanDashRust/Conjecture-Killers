# Correcting a terminal progression with a single wire of unrestricted price

30 December 2026 UTC. A further way to use the [two-scale argument](all_span_activation.md). Once the proper crossings are localized in large separate cells, even the absolute price of the correcting wire can be dropped. The opening used in this proof is an actual terminal path. A common coefficient on the high prices is unnecessary.

## 1. Localized crossing theorem

Use the same stopping rail A. We will use the following properties.

* Between boundedly many protected steps the rail is realized at true maximizing prices with total length \(O(m)\). A polylogarithmic factor is harmless. Replacing sections there by compatible proper paths cannot increase the total, by maximality keeping the protected steps. The domain permits any actual simple path with the same terminal pair lying in it in the **width test**, even if a protected step of the original maximization has disappeared. At level zero take the actual terminal pair of B, at a nonzero stop use its given exterior. In both cases every such price translates into the original terminal menu with one fixed exterior price. The largest consecutive width w is at most \(m^{1-\kappa}\) for a fixed \(\kappa>0\). See [stopping placement](far_bare_returns.md#1-result-and-placement).
* Take \(U=m^{o(1)}\to\infty,\ \log\log m=o((\log_2 U)^{.01})\) and \(F=2^{(\log_2 U)^{.01}}\). Fix \(0<\eta<1/2\), and cut the unprotected sections into physical cells of \(S=\lfloor m^{1-\eta}\rfloor\) sites, leaving incomplete ends. Consider a matching of proper crossings with both tips x,y in a common complete cell, at separation at least U. Use a common price \(p\le F\). Allow \(|H|\le m/U\) actual labels either off or on A. Crossings avoid H.
* On each record there is also a path from x to a fixed actual label in H. It otherwise misses A and H, with the endpoint on A allowed. Its price menu contains a unit change and covers all residues modulo \(2p\), using prices in a range of width at most \(m^{1-\epsilon}\), for some fixed \(\epsilon>0\). It suffices that the residues have that width and the unit change be available separately. There is **no bound on the absolute wire price**. The two kinds of paths in a record can overlap. All record supports are private across records off H. Take genuine permitted material as in [activation §1](all_span_activation.md#1-scope).

Then the number of these records is less than \(m/F\) for large m. If the total rail length has an extra \(\log^{O(1)}m\) factor the same threshold works.

Suppose otherwise. A cell with at least \(S/F^2\) internal records is called dense. The other cells cost \(O(m\log^{O(1)}(m)/F^2)=o(m/F)\). For each dense cell its end-to-end savings K from the crossings and the cell alone satisfy
\[
           0\in K\subset [0,S],\quad |K|-1\ge S/F^3,\qquad
                          1\le\gcd K\le F^3 .                 \tag{1}
\]
This is the [cell count](short_span_activation.md#3-the-ordinary-price-count-in-one-full-cell), using the equal-price two-rail theorem at the first separating bisection of each pair. When a boundary is in a slot keep the partial slot fixed. Replacements stay on the maximizing path's unprotected sections and retain the protected steps. In particular only the actual lengths of the chosen crossings enter (1).

## 2. Local labels and one nonlocal wire

For a used off-rail label of degree one in the records under consideration, discard its single record first. This costs at most \(|H|\). Form dense cells after this deletion. Call a dense cell local if at least one of the following holds.

1. Some wire ends at an on-rail site of that same cell.
2. Some wire ends at an off-rail label all of whose records belong to that same cell.

In the first case the wire can replace the old interval between x and its own destination. In the second case use two wires to that label at different starts, replacing the interval between them. These options at different local cells are compatible. The label of the second case cannot be used for a different such cell. Each option gives a unit change, and we include (1) as separate options in that cell. All prices are at most S by maximality, since each of these paths can extend through the rest of A with the protected steps retained. An exterior label that cannot be used internally in the original domain is excluded by hypothesis.

If the local cells carry at least \(m/(4F)\) records, there are at least \(m/(4SF)\) such cells. Their menus have difference gcd one, and [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) gives consecutive width at least \(m/(4F^4)-24SF^3-O(1)\), greater than w. So a positive multiple of \(m/F\) records remains in nonlocal dense cells.

By (1) there is a single \(g\le F^3\) and a list of \(k\gtrsim m/(SF^4)\) nonlocal cells with that gcd. Take a median of this list in rail order. In this cell use [the many-crossing cut](all_span_activation.md#2-when-the-two-tips-are-close-relative-to-p). More explicitly one unit cut separates at least \(U/F^2\) records. Select a common x side and a common coordinate residue modulo \(2p\) on each side. There are more than \(10g\) records on each side of the median of a monotone sublist of those selected, by the increasing-decreasing estimate.

Use **that median record** as the wire. Every label in this cell permits the following construction. If it is on A, its position t lies outside the cell. Otherwise proceed from the label along a second record in some other cell to its x position t, at one fixed price. This is possible by nonlocality. These uses of the wire and mate are selected independently of the future modular correction and do not involve a crossing of the mate's record. The open connection from the chosen x to t misses A. The only common label is used exactly once in that connection.

If t is to the left of our median cell, come along A to t, use the wire connection to x, then exit the median cell to its right and finish along A. For t on the right reverse the description. For either exit direction use the g interior triples of the monotone sublist exactly as in the many-crossing cut. Thus all residues modulo g are possible in the partial cell and its connection to t. The unchanged mate cost is immaterial. The spread of these choices is only
\[
                    m^{1-\epsilon}+O(S+pg).
\]
Indeed the two moving rails lie inside the cell, and the number of used crossings is at most \(2g+1\). The wire can intersect its own crossing, which is unused. The possible other end of this record is not needed in the wire, even when crossed on the route out.

On the side of the exit there are at least \(\lfloor(k-1)/2\rfloor\) intact list cells on the retained portion, disjoint from the mate's cell. Use their full (1) independently. Their common-step progression of savings has width
\[
        \ge \lfloor(k-1)/2\rfloor S/F^3-24SF^3-O(g)
                           \gtrsim m/F^7 ,
\]
again by uneven interpolation after dividing by g. Their crossings avoid H and every other used record. In particular they do not repeat t. Vary the partial cell among its g representatives. The translates fill every integer of the central overlap up to rounding loss \(O(g)\) since the complete residue system was obtained on the same exterior. The remaining width exceeds w, a contradiction. This proves §1 even if the wire was too expensive to fit *any* of the individual cells.

## 3. Localization from a high crossing with a cheap power option

Suppose now the tips have logical separation at least U, allowing a protected break instead. Keep the wire and privacy hypotheses of §1. Assume the common p is a power of two (including 1 or 2). Each pair also permits an actual proper crossing of score at least \(D=\lfloor m^\delta\rfloor\), at a fixed \(0<\delta<1\), with the same joint privacy off H, avoiding A and H internally. We require the actual simple path score bound \(O(m\log^{O(1)}m)\) of [the placement](far_bare_returns.md#2-passing-the-nonbare-cut-to-a) on paths using these crossings. Then **without any cell condition** the number of records is \(O(m/F)\).

Take \(\eta=\delta/10000\) in §1. There are \(O(m^\eta\log^{O(1)}m)\) cells, losing \(O(S)\) tips at incomplete ends. Cell boundaries internal to a slot do not obstruct taking the logical interval from its first retained tip to its last. For any two distinct cells apply [the two-interval transversal](two_rail_tails.md#2-cut-at-every-scale-before-projecting) to just the high paths between these two logical intervals. Disjoint pairs on both rails would make one simple path using both high routes of each pair. Thus the cut and endpoint cost are \(O(m\log^{O(1)}m/D)\) and each pair of resulting pieces carries at most one surviving record. The cut is a subdivision of the **rails**, without permitting any travel between its two sides in a bin. The unused high passages play no further role.

Split further at physical size D, using the prescribed true prices. The same order suffices for the number of bins. Use the actual cheap paths of price p on this simple bin graph. The [power-link bound](SignedTripodSaving.md#statement) with multiplicity one costs
\[
                   O(m\log^{O(1)}m\,D^{-.001})
\]
per cell pair. It is applicable since \(p\le F<D\) and \(\log_2(2D)\le D^{.0001}\) eventually. The total over \(O(m^{2\eta}\log^{O(1)}m)\) pairs is \(o(m/F)\). What remains has both tips in the same cell and is impossible at count \(m/F\) by §§1–2.

The distinct-cell argument also holds for arbitrary fixed p when each crossing offers a private small menu of maximum at most D including p, with **no common odd prime divisor**, by using [menu projection](menu_projection.md#1-a-projection-for-private-link-menus) on the cut pair of rails. In particular the upper price and the small menu need not agree. No choice on the high option is presumed compatible with another choice in its own record.

## 4. Scope

A local link from x need not have the right price to supply a discount. The variation and the bound on its spread suffice here. A pressure on long alternatives in §3 requires both the high route and a cheap menu meeting the prime condition. No such small-prime hypothesis enters §§1–2. The [finite replay](check_terminal_correction.py) and [receipt](check_terminal_correction.txt) exercise the gap, direction and residue comparison, in addition to the [cell-exit check](check_all_span_activation.py). They do not certify the asymptotic bounds.

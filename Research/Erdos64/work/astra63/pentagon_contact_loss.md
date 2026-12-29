# A linear restriction on the attachments of a pentagon packing

29 December 2026 UTC. Written consequence of [the two-hole price theorem](three_port_holes.md) and [bounded-degree linear loss](linear_loss.md). All orders are allowed. The input about two holes includes its finite checks.

Let G be any finite simple **subcubic** graph without dyadic cycles. Pick any family of disjoint pentagons, and any family of disjoint triangles avoiding those pentagons. Count actual edges from each chosen triangle to the chosen pentagons. Keep every chosen pentagon and only the triangles with at least two such edges. Let F be the graph induced on the kept sites. Then for every nonempty set S of vertices of F,
\[
                         b(S)=3|S|-2|E(F[S])|\ge3.            \tag{1}
\]
Consequently with \(B=\sum_{x\in F}(3-\deg_F x)\) and some absolute C,
\[
                                 |F|\le C B .                   \tag{2}
\]
In particular the argument permits edges between the original triangles. A vertex of the ambient graph outside the chosen packing is not presumed to be on a short cycle.

## Whole sites

The occupied polygons are called sites. Each vertex has at most one other edge. There is no internal pentagon diagonal by square exclusion.

Suppose S is a nonempty union of complete sites. If all are triangles, each sends at least two edges to missing pentagons. This already costs four if there are two or more sites, and a singleton triangle costs three.

Otherwise retain just the pentagon subfamily in S for the socket test. Use their actual direct pairs. For a retained triangle with three attachments to these pentagons use a true triple. With two, use the two arcs of the triangle for a private pair with lengths three and four. All these choices use different sockets. No ignored seam between triangles is used as an additional option.

An unmatched socket either lacks its third incidence in S or sees a retained triangle with exactly one contact into the pentagon subfamily. In the latter case at least one incidence of that triangle goes to a pentagon in F outside S. Charge the lost degree there, on the triangle side of the crossing. This is injective because the triangle sees just one counted socket. These charges are distinct from the charges at the pentagons. Thus there are at most \(b(S)\) unmatched sockets and (1) follows from the two-hole theorem.

## Partial sites

Every partially occupied site costs at least two units from its own rim edges. In a violation exactly one such site would occur and exhaust the budget. Each of its k chosen vertices must have its remaining edge within S, hence leading to a whole site. Removing this partial site leaves a nonempty union of whole sites with deficit k. Thus \(k\ge3\). Adding the complete site back leaves deficit at most \(5-k\le2\), again impossible. This proves (1).

In particular every nonempty set of full sites of F, now counting **vertices** rather than polygons, has at least three different outside neighbors. Indeed if there were at most two, add each outside neighbor with at least two contacts into the set. Each costs at most one deficit and each omitted neighbor accounts for at most one missing incidence. This contradicts (1). Completing the bivalents of F to a clique now gives the 3-connected host used in [the linear loss theorem](linear_loss.md), when the order is at least four. Only those bivalents are missing host incidences. Since \(B\ge3\) for nonempty F, the additive constant can be absorbed, treating smaller orders directly. This proves (2).

## A constraint in the cubic factor case

In a cubic graph partitioned into designated pentagons and triangles let \(n\) be the order, and \(t_j\) the number of triangles having exactly j **edges** to pentagons. Write \(e_{01}\) for the number of seams within the collection of triangles of types zero and one, counting also seams between the two types. The exact boundary of F gives
\[
              n-3(t_0+t_1)\le C\big(3(t_0+t_1)-2e_{01}\big).
\]
Thus \(t_0+t_1\ge n/(3+3C)\). If pentagons occur, at least three type-one triangles are needed by the two-hole theorem itself applied on all those pentagons. The inequality need not force a positive fraction of **type one alone**. It does not assume that an unrestricted minimum has a spanning triangle-pentagon factor.

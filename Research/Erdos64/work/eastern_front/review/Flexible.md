# Counting a choice among three four-edge routes

**Written refinement to [Spokes](../incidence/Spokes.md).** Under its order-then-size minimum hypotheses, $26e\le49n$. There is no claim of a Lean verification of this bound.

## A projection with flexible choices

Take labels of size two or three on a terminal set $R$ of order $r<n$. For each pair in a label suppose a simple physical four-edge route between the pair is available, with interior outside $R$. Require disjoint interiors **between different labels** for any choice of routes. Routes belonging to one label may intersect. The numbers of two- and three-element labels satisfy $l_2+2l_3\le2r$.

Use the [binary incidence argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/research/erdos64-astra63/Research/Erdos64/work/astra63/linear_pocket.md) with all branches constrained. Give each incidence a binary variable. Impose parity zero at each label and impose $\sum x_i +\sum_{i<j}x_ix_j=0$ at each terminal, summing over variables incident with it. This excludes weights one and two. If the inequality failed, the number $2l_2+3l_3$ of variables would exceed the degree budget $l_2+l_3+2r$. The product of one plus each left-hand polynomial has degree below the number of variables. Every monomial misses some variable and sums to zero over the binary cube. Hence the number of common zeros is even and the all-zero solution has a nonzero companion. Every active label selects one pair, and each active terminal has at least three selected incidences. Parallel selected pairs would produce an octagon. The resulting graph on active terminals has minimum degree at least three and order below $n$. Every dyadic would lift simply at exactly four times its length, a contradiction.

## A sharper charge for the two ends

Use the choices and notation of Sections 1–3 of Spokes. If both ends of an affected designated path have their owner and a member of $R$ as contacts and the path has order at least four, orient from an end whose third site has a contact in $A$ whenever possible. This is among the allowed orientations. Write $S_2^+$ for $S_2$ together with owners in $A$ of order-four designated paths with both ends affected. Each such new owner has no contact at the two interior sites by square avoidance, and no triple of the starting packing on its own path. The proof of (7) holds on $S_2^+$. Every member has the two unused sites of its own path, all its $F'$ contacts are exterior, and a missing spoke pair charges a distinct unused exterior contact at another member. Thus $|S_2^+|\le y'$.

As in Section 4 let $\alpha$ count the affected end sites of the designated paths. These have both an owner in $A$ and a member of $R$. We claim
$$
 \alpha\le 2r+g+|S_2^+|.
$$
Here $g$ counts **additional exterior contacts** charged in the following list, disjoint from the charges for $F'[A]$ and $E'$.

* At order two, charge one affected end to $S_2^+$. If both ends are affected, take a two-element label on $R$ via the owner and both ends as well. For order four with both ends affected do the same.
* At order three only one end can be affected, by square avoidance. If the other end has a contact in $R$, take a two-element label via the whole path. Otherwise both contacts are in $A$ and exterior. Indeed there are no exceptional contacts on a designated path of a surviving owner, and the owner cannot meet that other end. No triple in $F'$ uses that site, and only one of its contacts is needed for its $E'$ edge. Add the other to $g$.
* At order at least four outside the preceding cases, if the chosen third site has a contact in $A$, add it to $g$ as in Spokes. It is exterior by square avoidance and unused in the preceding charges since it is a middle or uncovered and lies in $L_1$. If both ends are affected, take a two-element label via the owner and the ends as well.
* If the chosen third site meets $R$ and just one end is affected, take a two-element label via the first triple.
* If both ends are affected and both third sites meet $R$, at order at least six take **two** two-element labels, one from each end triple. They have disjoint interiors. At order five take a **single three-element label**, using the high contacts in $R$ at sites 1, 3, 5. The first and last triples realize the two consecutive pairs. The owner with the two ends realizes the outer pair. All three terminals are different, since equal ends of any of these routes give a square.

All labels use only their own designated path and possibly its distinct owner internally. Thus the flexible projection gives the claimed bound. The labels here are a separate count, with no disjointness required from $F'$ itself.

## Conclusion

Section 4 now gives $f\le x+2r+y'$. Therefore $h'\le x+5r+\delta$, and substituting (3)–(6) as in that note gives
$$
 q\le a/2+9x/2+5r+5B+2\zeta+5y+3j-2w_2 .
$$
Using (2) there and $2w_2\le x+2y$,
$$
 6\Delta-2q\ge 2a+18x+8y-8w_2+2r+2B+2\zeta
 \ge 2a+14x+2r+2B+2\zeta\ge0.
$$
Since $\Delta=9q-n$, this yields the stated result.

## Audit scope

I checked the starting and modified packings, exceptional deletions, reserved contacts and the final accounting in Spokes. No error was found. The [marked-triples argument](../projection/MarkedTriples.md) also passed independent review. Its two concatenated paths have only their common owner as an interior high vertex, and paths from different owners have disjoint interiors. The bounds using different lengths use independent projections throughout.

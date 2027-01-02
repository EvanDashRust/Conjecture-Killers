# A parity obstruction to finitely many hubs at a macroscopic gap

2 January 2027 UTC. The [occupied interval proof](jump_prices.md) can be extended to **any fixed** normalized path length as a structural condition. Here the short jumps are allowed to share old hub positions. We use a path version of the chord domination principle, motivated by [Girão, Kittipassorn and Narayanan, Proposition 2.2](https://arxiv.org/pdf/1709.04895#page=3). The [four-jump obstruction](#5-two-crossing-movable-pairs) is related to their Claim 3.3. Both arguments below are given directly, including the costs of physical changes and every disjointness check.

## 1. Data

Use an ordinary prescribed pair or cycles through a specified edge as in [the limit argument](jump_prices.md#2-a-normalized-set-of-short-jumps). Keep all the inputs for protected prices to arbitrary fixed multiples. Suppose the gap \(g=b-a\) satisfies \(g/t\to\infty\) and the high P paths have normalized lengths \(b/g\to L<\infty\), decreasing both prices by one in the cycle case as before. No upper restriction on fixed L is used. Let S be the compact set of limit jumps of price zero after normalization by g.

Thus each pair \((x,y)\) has \(y-x\ge1\). A finite list of pairs in S admits simultaneous approximations by actual jumps of prices \(o(g)\), with no initial disjointness claim. In particular the following test applies.

* A path of length \(o(g)\) between P positions with limiting separation strictly between zero and one, otherwise off P and missing any forbidden edge, is impossible. This follows immediately by substituting it in P, since the saving is strictly between zero and g.
S is nonempty. For the cycle case its projection covers the whole interval by [the clean-arc contradiction](jump_prices.md#3-one-open-interval-suffices), increasing the fixed upper multiple in that argument to dominate L. For an ordinary pair, if S were empty use [the near-time proof](radial_jump_gap.md#6-ordinary-terminal-prices-with-no-fixed-short-closing-path) with \(M>1000(1+L)/\mu\) and \(K>10M\) in place of the earlier constants. All jumps through \(K r=o(g)\) are absent, and its conclusion \(b\le(1+6/M)a+6r\) is impossible. As in [the jump-cycle application](jump_prices.md#4-the-terminal-test-without-an-exterior-price), on every component I of the union of the limit jump intervals the projections cover **all** of I. A component is a nontrivial closed interval. A pair with either tip there has both there.

## 2. A fixed-end parity fact

Put q ordered hubs on a line, \(q\ge2\). In each gap use three additional sites, in this order:

1. a satellite of the left hub,
2. a dummy site,
3. a satellite of the right hub.

Connect sites in successive order to form a path with the first and last hubs as ends. Add from each satellite exactly one edge to a hub **different** from its own. There is another Hamiltonian path with precisely those same ends. It uses both original edges at every dummy site.

Indeed put hubs and dummies in X and satellites in Y. They alternate with \(|X|=|Y|+1\). Join the extreme hubs l,r by one formal edge, the sole edge internal to a class. Consider all Hamiltonian paths beginning with \(l,r\) in that order. Each ends at a satellite since after the first edge all successive edges switch classes.
The last satellite has degree three. For any of its neighbors other than the predecessor and l reverse the path suffix strictly after that neighbor, using the new edge to the last satellite. This keeps the initial edge, gives different outcomes for different choices and is reversible at the same pivot. Hence the paths ending at a neighbor of l are exactly the odd-degree vertices of this finite rotation graph. Their count is even. They correspond one-to-one to Hamiltonian cycles containing the formal edge, including the original one. Remove the formal edge from another such cycle. This proves the assertion including the degree-two dummy sites.

## 3. Actual jumps and the missing short arcs

Take any finite ordered set H of at least two different positions in I. The following simultaneous condition is impossible:

> In each gap between successive H sites, arbitrarily close to its left end there is a tip paired in S to a member of H. The same holds arbitrarily close to its right end, inside the gap.

Choose one such satellite per side, at strictly positive fixed offsets whose **sum** is below \(1/4\), small enough to preserve the order of §2. They are paired to hubs different from their own since the minimum jump span is one. Choose actual jumps realizing these pairs. Every actual satellite is a different P site, and the tips at any one hub lie within a P interval of length \(o(g)\) containing its actual landings. Use the shortest such intervals, adding a nearest P site if needed, even for a hub with no landings. The intervals are disjoint and miss all satellites for sufficiently large g.

Group the chosen jumps by components of their open intersections. A chord with empty open part forms its own group. Within each group choose the true landing of **one** member as destination for all satellites of this group. In a group with nonempty interiors, the union of those interiors is connected off P, so each satellite can reach that destination by a simple route otherwise off P. Its length is \(o(g)\) since the group has bounded size. This would violate §1 if it assigned a satellite back to its own hub. The chord case already uses a different hub.
Apply §2 at these destinations, using actual P sites as the dummies well inside the gaps. Restore the long P sections and the short satellite-to-own-hub sections that the new path retains. Each hub is visited once. It requests at most two new spokes, with an unchanged exterior incidence also counted at either extreme hub.

* If both requested spokes are in one group, join the two satellites through its connected open support, without using the hub interval at all.
* Otherwise take the individual assigned routes and join the requested incidences within the short hub interval. Each retained P section uses its own side of that interval. At the extreme hubs also keep the outer prefix and suffix of P. There is a simple interval connecting the two actual sites, allowing length zero.

No group is needed at another hub. Different groups have disjoint open parts, and their contacts when used occur only at the requested satellites and hub intervals. Thus the result is one genuine simple path between the original poles. Every long section through a dummy is used in full. Some satellite-to-own-hub edge is missing, since the new Hamiltonian path uses an added edge at a satellite which still uses its dummy edge. Each such missing edge removes its positive fixed offset times g up to \(o(g)\). All other changes in cost are \(o(g)\). The resulting saving is strictly between zero and g, a contradiction.

In particular S on I **has no finite vertex cover**. Otherwise put the cover and both ends of I into H. Every tip in any open gap of H must have a partner in H, and the required satellite positions exist by full coverage. This argument includes stars with repeated destinations and does not count occurrences at a hub as distinct vertices.

## 4. A compact subfamily with arbitrarily many separate tip pairs

Call a member of S movable if each neighborhood contains arbitrarily many pairs with all their tip positions distinct. This condition concerns limit coordinates only. The movable family is closed, and it meets every component I under discussion. Indeed any list with bounded matching number is covered by the finitely many tips of a maximal matching. If there were no movable pair in I, a finite subcover of the compact list on I would give a finite vertex cover, contrary to §3.

## 5. Two crossing movable pairs

No two movable pairs have strictly interleaved tips. Suppose they do, and choose disjoint open intervals about the four successive positions, of summed length below \(1/2\). In each family take five pairs with distinct tips in these neighborhoods, one family joining intervals 1,3 and the other joining 2,4. For each family the matching order is reversed, by the displacement rule [in the limit](jump_projection.md#1-cover-lemma). The physical approximating jumps of a family have pairwise disjoint open parts since a meeting shortens between two different nearby first tips.

Keep two jumps of the first family. Each chosen jump can meet at most one member of the second family internally. Two such meetings would give a route of price \(o(g)\) off P between two different nearby first tips of that family by way of the chosen jump. Keep two of the second family missing both of the first. All four now have private open parts. In the order of their eight tips the matching is
\[
                        (1,6),(2,5),(3,8),(4,7).
\]
Keep the initial and final P portions and the portions with tips \(2,3\), \(4,5\) and \(6,7\). Using the jumps along with them gives the single simple path in the order
\[
                             1,6,7,4,5,2,3,8 .
\]
It omits four positive intervals of total limiting length below one, impossible.

## 6. What must remain

Choose a movable pair \((s,r)\) in I with smallest span, by compactness. Its span is at least one. No point strictly between those positions is incident with a movable pair. That would give either a shorter one or a strict interleaving. Consequently **on every closed interval strictly inside \((s,r)\)** the list of jumps incident there has a finite vertex cover, by the same compact-subcover argument. Away from those finitely many sites every position must be served by one of the cover sites at its other end.

More particularly there is a nonempty open interval J and a fixed, finite, nonempty set H such that at **every** point of J the set of its partners is exactly H. To see this, take a closed subinterval of positive length inside \((s,r)\) missing its finite cover sites, restricting from a slightly larger interval first. For each cover site its list of positions is relatively closed by compactness. Inside an open subinterval either that list fills the subinterval or one can restrict to a smaller nonempty open interval missing it. Use this once per cover site. Coverage gives \(H\ne\varnothing\).

A surviving gap therefore needs **both** arbitrarily large matchings in S and an entire interval of constant destinations. The latter statement is about normalized positions. The physical endpoints near one such position might still be many different sites. A finite hub argument on just J does not satisfy §3 unless it also supplies the inward satellite positions at every used hub.
The [parity controls](jump_switch_check.py) enumerate every destination rule through four hubs and a fixed sample with five, finding a positive even number of Hamiltonian paths with the required ends and checking preservation of every dummy edge. [Receipt](jump_switch_check.txt). The open-group routing and the compact subcover are proved above, not assumed from the enumeration.

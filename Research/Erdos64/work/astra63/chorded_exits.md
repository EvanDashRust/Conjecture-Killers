# A bounded chorded module with two real exits away from arbitrary sparse labels

31 December 2026 UTC. Written transfer with a finite 2-SAT calculation. This uses [the absolute chorded quota](absolute_chord_quota.md), so its global constants are unevaluated. The exit lemma in §2 is separate and local.

## 1. Global conclusion

There are absolute positive constants \(\varepsilon,\beta\) and integers D,B with the following property. In a finite simple dyadic-free graph G of order n, let Z be any sites such that \(|Z|+d\le\varepsilon n\), where d counts degrees below three. There are at least \(\beta n\) **vertex-disjoint** connected modules of order at most B. Every site of every module is outside Z and has original degree between three and D. Each module has two different terminals. Its terminal passages include all of the following, at the **same** terminals.

1. An actual path of length **four or eight**.
2. A menu P of path lengths with
\[
              \sum_{i=1}^4 a_i-\sum_{i=1}^4 b_i=2,\qquad a_i,b_i\in P.
\]
Prices may repeat in this identity. In particular the difference gcd is one or two. Only one path per module is a routing choice.
3. The menu, including both exterior edges, satisfies \(\max P\ge2\min P+1\) with just three possible internal exceptions. For the single-chord gap types \(4,5\) and \(4,9\) one has \(\max P\ge2\min P-1\). For \(2,4\) one has \(\max P\ge2\min P-2\).

Each terminal is a genuine site **off** the chorded polygon. Both terminal edges are fixed across all options and the intervening passages stay inside the polygon with its chords. By reducing \(\beta\) according to any fixed r, the modules can be mutually at distance greater than r in the graph with Z and the sites of degree outside \([3,D]\) deleted. The distance assertion is not made through the deleted labels. The assertion does not supply a joint external route.

## 2. Local exit lemma

Take a shortest cycle C with a chord in a simple dyadic-free graph. Shortest here may be relative to the induced graph on the sites of any given chorded cycle. Take C with all its chords, writing \(m=|C|\). The **ports** are the cycle vertices not incident with a chord. Mark some ports, with no simple path of length \(2,6,14\) in this graph between two different marked ports.

There are two different **unmarked** ports x,y, with simple internal lengths P' between them, such that

* \(P'\) contains two or six,
* a sum of four elements of \(P'\) minus another sum of four equals two,
* \(\max P'-2\min P'\ge3\), except for single-chord gaps \(4,5\) or \(4,9\), where the lower bound is one, and \(2,4\), where it is zero.

First any two chords must be disjoint and interlaced. Otherwise one remains a chord in a smaller cycle using the other chord and one arc. No two chord endpoints can be adjacent. For this last assertion consider the chords incident at such neighbors. In the cyclic order of their four ends, let the opposite gap have length b. If \(b=1\) there is a square. Otherwise replacing the two gaps by the two chords gives a smaller cycle with the old edge of the one-edge gap as chord.

There are at most two chords. Three pairwise interlacing chords have endpoint order \(123123\). Use chords 1 and 3, and both arcs from a 1 to the following 3 through a 2. Chord 2 is still a chord. Both omitted gaps have length at least two, so this is smaller. Thus the entire input is specified by two or four cyclic gap lengths, each at least two, with opposite endpoints joined. With four gaps these are the four successive gaps of the crossed chord pair.

### Long cycles

First ignore the signed lower bound for \(m\ge32\), as any pair with a two- or six-edge passage has \(\min P'\le6\) and \(\max P'\ge m/2\) by the longer circular arc. We seek different-gap ports with a two- or six-edge passage. Any two such ports are on opposite open arcs of some chord. Using that chord, the [four-path identity](short_chorded.md#5-short-local-choices-for-erdős-gyárfás) gives a two-against-two difference of two, which can be padded to four terms on each side.

For one chord with gaps \(2,b\) allow two ports in the same gap as well. Such a pair on the long arc has a unit change by turning through the chord or instead the two-edge arc. A unit change repeated twice gives two. For \(b\ge6\) a pair exists directly. If not, any two ports joined by a simple two- or six-edge path must have opposite mark states. Number the sites of the long arc \(0,\ldots,b\), with the ends at the chord. The pairs
\[
             (1,b-4),\ (1,b-3),\ (2,b-3),\ (2,b-2)
\]
have six-edge paths, using respectively the chord, the two-edge arc, the chord, the two-edge arc. This forces \(b-4,b-2\) to agree, impossible at distance two.

In all other long cases test the gaps only through 17. For if there is a failing pattern, shorten each gap longer than 17 to 17. Retain the mark states on the first and last five interior sites in each such gap, and leave all its other sites unmarked. All gaps already of length at most 17 stay unchanged. There is no new square or octagon since neither can use a shortened gap in full. Nor is there a new marked pair at path length two or six. The two retained segments in a shortened gap are at least seven apart along it. A short path between marked sites using this gap can only use the retained ends or stay within one retained segment. Any path of length at most six between ports in different gaps also uses only these retained ends of any shortened gap. It must spend at least one edge outside a gap containing an endpoint. Thus such a path with both ends unmarked would have already existed, contrary to failure.


### Finite tests

The [checker](check_chorded_exits.py) uses one Boolean value per port. For every pair linked at the forbidden distances impose that at least one end is unmarked. To deny the conclusion also impose, for every candidate pair, that at least one end is marked. The implication graph is contradictory when a literal and its negation are mutually reachable. The computation forms transitive closure using integer bitsets. This is a direct finite certificate of inconsistency. The input lengths come from simple paths enumerated without repeated vertices.

1. For the reduction of long cycles take every cyclic gap list in \([2,17]\) with two or four gaps, up to reversals and rotations, skipping the already treated case \(2,b\) with \(b\ge6\). Exclude squares and octagons. Use only distances two and six, with candidates in different gaps except for the allowed triangle case. All 92 remaining single-chord lists and 8580 remaining double-chord lists are contradictory.
2. For \(m\le31\) use the actual lengths, excluding also cycles of length 16. Use all three marking restrictions. As candidates use pairs with a two- or six-edge path and the required signed lower bound. In the two-chord case require different gaps. In the single-chord case also test directly that the fourfold sumset \(4P'\) has two elements differing by two, allowing either gap arrangement. All 140 single and 1266 double lists remaining are contradictory at the indicated bounds. Only \(2,4\), \(4,5\), \(4,9\) need the weaker inequalities.

The [receipt](check_chorded_exits.txt) records the counts. This is a computer-assisted local proof, without formal verification.

## 3. Restore true terminals

Let A,C be the constants of the absolute chorded quota. Let c bound the edge count divided by the order in every dyadic-free graph, as in [Liu and Montgomery](https://arxiv.org/abs/2010.15802). Form Y by adjoining to Z all low vertices and all sites of degree above D. Choose D sufficiently large and \(\varepsilon\) sufficiently small that
\[
       d+|Y|\le n/(2C),\qquad 3c|Y|\le n/(4AC).
\]
This is possible since the additional high sites number at most \(2cn/D\).

Take a maximal vertex-disjoint packing of chorded cycles of length at most A outside Y. Its union with Y hits all such cycles. Thus at least \(n/(2AC)\) members occur. Inside each shorten to a shortest chorded cycle on its own vertex set, retaining all chords. These cycles are still disjoint. Mark each port with an incidence to Y. If a forbidden pair for §2 occurs in one member, choose one such path and append the two incidences to Y. The ends must be different, since the total is four, eight or sixteen. All interiors are disjoint across members. At each of the three prices the projection onto Y is simple and dyadic-free by the common multiplier. Thus at most \(3c|Y|\) members are lost.

In each remaining member choose x,y as in §2. Each has an exterior neighbor since it has original degree at least three and only two internal incidences. These outside neighbors both avoid Y. Choose any one at each site. They are different by the indicated two- or six-edge passage and physical dyadic exclusion. Use them as the true terminals. All the corresponding through prices form \(P=P'+2\), so the signed bound decreases by two while the additive identity is unchanged.

Finally each physical vertex belongs to at most \(D+1\) proposed modules, counting its own polygon and one use per incident edge as an outer neighbor. Their orders are at most \(A+2\). Take a disjoint subfamily greedily, with loss at most \((A+2)(D+1)\). This proves §1 with \(B=A+2\) and \(\beta=1/(4AC(A+2)(D+1))\). A further fixed-radius thinning in \(G-Y\) has bounded cost by the degree bound there. No occurrence of a mark in the local proof requires identification of two actual exterior labels.


## 4. A test for an actual payment on one circuit

For any selected module at which the outside-label restriction is absent, one can make a different particularly simple choice. Use a chord \(uv\) with open arc lengths a,b between u and v, counting edges. At u the two immediate neighbors on C are ports, by the spacing proved above. They give the four true prices
\[
                           4,\ a+b,\ a+3,\ b+3
\]
including the two exterior leads. Those leads have different outside ends by the square test. This gives positive signed surplus except for \((a,b)=(2,4),(2,5)\) up to order, by exclusion of \(a+1,b+1,a+b\) equal to four or eight. In these exceptions the surpluses are respectively minus one and zero. In the subcubic application with \(d+|Z|=o(n)\), one can discard the \(o(n)\) packing members seeing a forbidden or low site at distance at most one and use this choice throughout. Choose these leads **before** disjoint thinning as their exterior endpoints can change. This choice needs no Boolean certificate in that application. See the [independent review](chord_quota_audit.md) for an alternate port argument and a \(10B+4\) threshold for the following reserve.

For either choice suppose a physical circuit uses m disjoint modules between their specified terminals with fixed outside material of cost s. The outside material must avoid all interiors and the choices must give a simple circuit independently. Let L and U be the costs with all menus at minimum and maximum, respectively. For
\[
                 m\ge3(2B+1)^3+4(B+1)
\]
and at least one even realization, every even price in
\[
                    [L+E,U-E],\qquad E=(4B+2)B
\]
is available. In particular \(U-2L<3E\). This assertion includes the two paid leads in every module and concerns **one visit** to each.

If any single menu has prices of both parities, set one such module aside. Choose one signed identity at each remaining module and group by the ordered four differences \(a_i-b_i\), giving at most \((2B+1)^3\) types since their sum is two. Each four occurrences of one type can be used to make an independent increment of two, using its ith difference in its ith occurrence. The displayed threshold leaves at least B groups of four even with the one module set aside.

Choose B of the groups, giving the reserve of even increments through \(2B\). Fix the other unreserved menus at minima and use the one set-aside module to correct total parity. If all menus have one parity there is no need to set one aside, since the whole circuit already has an even realization. The initial even price is at most \(L+(4B+1)B\). At each unreserved, non-set-aside module take its possible gain to its maximum. Pair odd gains, dropping at most one. All resulting increments are even and at most \(2B\), so the reserve absorbs them in order. The upper price reached is at least \(U-(4B+2)B\). This proves the interval claim. If \(U-2L\ge3E\), its guaranteed interval contains a power of two, proving the strict bound.

For example with m large as above, if \(s\) is even then the power choices ensure an even realization. Counting the numbers \(n_+,n_{-1},n_{-2}\) of modules according to the three guaranteed bounds in §1, dyadic avoidance requires
\[
                         n_+-n_{-1}-2n_{-2}<s+3E.
\]
Any realized larger surplus can be used on the left. This is a conditional obstruction. Disjoint modules alone do not pay for the exterior joins.

# Four independent choices of the rail receiving a rung

31 December 2026 UTC. Written finite argument for [the arbitrary-rung problem](permutation_rungs.md). There are two disjoint paths P and Q, and rungs between them whose open interiors avoid both paths and one another. The contacts are all distinct. No order minimum, degree or price hypothesis is used. The goal here is a path between the ends of P.

## 1. A local pairing on eight terminals

Use two disjoint intervals A and B of P. Keep their four end ports, denoted L,R on A and U,V on B in individually chosen directions. Four names \(1,2,3,4\) each have a choice of two rungs. One option lands on A and the other on B. On each interval the names occur in the indicated order, after orienting it. The Q ends of each name are in a private interval on Q, disjoint from all other such intervals used in the construction.

Choose one option per name, sending evenly many to A and to B. On each P interval take the ordered list of the assigned contacts with its two ports adjoined and pair consecutively. Use the corresponding actual subintervals of P. This gives a matching on the four ports and the four names. The Q locations within the private intervals do not matter as long as the exterior uses at most one access per name and can reach either option.

**Claim.** For every matching F on these eight terminals at least one of the eight local choices and F together give a single alternating circuit.

Here is a finite check. Work in the union of the external matching and the connections already made.

On a set of \(2h\) remaining terminals keep the perfect matching of the outside paths. For a prescribed local pair \(ab\), with \(h>1\), return failure if the outside already matches a to b. Otherwise remove a and b and match their former partners to each other. This is exactly suppression of the path through the new pair, since a proper closed component would be permanent. With \(h=1\) the last pair succeeds. Use this recurrence on the eight lists
\[
  (L,\ S^\uparrow,\ R),\qquad (U,\ \overline S^\uparrow,\ V),
           \quad S=\varnothing,12,13,14,23,24,34,1234 .
\]
The arrow means increasing order and the complement is inside the four names. The exhaustive recursion on the 105 matchings is in [the check](check_four_rung_options.py), including an independent connected-component check. The result is zero uncovered external matchings. Only the advertised pairings enter this finite claim.

## 2. Installing many groups at once

Suppose there are h such groups, with their \(2h\) P intervals mutually disjoint, and all \(4h\) private Q intervals disjoint. Then one P-end traversal uses at least \(4h\) rungs.

Close P formally by one edge and list the Q intervals in their order. Pair the first with the second, the third with the fourth, and so on. Between the paired names use the actual Q segment between the two chosen contacts. Its part outside their private intervals is independent of which options are taken. Different pairs have disjoint Q segments for every simultaneous choice.

Temporarily contract each group to one vertex with eight ports. The exterior consists of the fixed P sections and the indicated Q links. It is connected on the group names: the original P visits both intervals of each group, and the Q links only add edges. Pair the ports at each group by any allowed local choice, and minimize the resulting number of circuits. If more than one circuit occurs, some group meets at least two of them by connectivity. Removing its local pairs leaves one external matching of its eight ports from those circuits. Apply §1 to join the circuits at that group without changing other pairings. Changing the contacted Q sites changes only the ends of their Q segments within the relevant private intervals. This contradicts minimality. Hence there is one circuit. All the used P turns, Q turns and rung interiors are disjoint except for prescribed consecutive contacts. Strip the formal edge to obtain the path.

Each P interval may be trimmed to its outermost optional contacts. An end segment can have length zero. If an optional contact at an interval end is itself chosen, the external access and its selected rung are consecutive there. This also covers an interval touching an original P end.

## 3. A laminar family with arbitrary order on Q

Take m pairs of rungs such that their Q hulls are mutually disjoint. Their P hulls may be nested. Suppose they are laminar, meaning no two alternate on P. Then a single P-end path uses at least \(m/5\) rungs.

Order the P hulls by containment as a forest and let l count its leaves. At the leaves a direct shortcut down one rung and up the other replaces disjoint P intervals, using \(2l\) rungs. There are at most \(l-1\) nodes with at least two children. The nodes having exactly one child fall into at most \(2l\) maximal chains: each starts at a root or at a child of a branching node, and the sum of branching child counts plus the root count is at most \(2l\). Discard the nonunary nodes. On each chain make groups of four consecutive nodes in containment order, losing at most three nodes per chain. This retains at least \(m-8l\) nodes.

In a group, the four left ends of the P hulls and the four right ends give the two intervals of §1 in opposite directions. These intervals are disjoint across groups as well. Indeed between successive chosen hulls in a group there are no other hulls branching off, so every other chosen group is outside the largest hull, in the open interior of the smallest one or wholly disjoint. The Q options have exactly the required privacy. By §2 the second construction uses at least \(m-8l\) rungs. The larger of \(2l\) and \(m-8l\) is at least \(m/5\).

More generally if the crossing graph of the P hulls is k-colorable, keep a largest color for \(m/(5k)\). In particular this applies to an arbitrary pairing of consecutive contacts on Q and any bounded-degeneracy crossing graph. The directions of the pairs along Q, and the relative order on Q of different groups or nested chains, are unrestricted. The theorem does not require any monotone order in the original list of individual rungs.

## 4. What remains

If every P-end traversal uses at most r rungs, then **every** matching of rung contacts with disjoint Q hulls has at most \(5r\) pairwise noncrossing P hulls. Moreover any one family of disjoint pairs of P intervals, with disjoint Q options pairing one contact in each, has few options which can be grouped in fours in the indicated local orders. This argument gives no control yet when the contact pairs are dense in many different P intervals but no such simultaneous family has been found.


The [receipt](check_four_rung_options.txt) includes the local eight-port table and a separate six-name version, as well as tests of the containment accounting on laminar matchings through nine pairs.

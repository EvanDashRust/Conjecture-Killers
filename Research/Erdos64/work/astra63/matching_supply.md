# Paying for the seven short-cycle types by a matching

30 December 2026 UTC. Strict descent using [the five types with X](tt_angles.md). It handles arbitrary seams between isolated triangles. What matters is a sparse incidence condition involving only P and R2. The comparison permits two missing ports. The matching condition is sufficient and has a precise obstruction by excess edges in a component. General assemblies need not pass the test.

## Statement

Use the nonempty assembly of disjoint actual pieces in [the six-type table](six_types.md#1-physical-setting-and-conclusion), now allowing T as well. T is a triangle with one port at every vertex. Each seam is one actual edge between ports of different pieces. A port is used at most once. Edges outside this system do not matter. Define

* **suppliers** T, R4, R5,
* one demand group at each P, containing all its ports,
* two demand groups at each R2, namely 24 and 35.

The two groups at R2 are lists of ports, unrelated to the specific identifications in the comparison graph. The pieces X and R6 have no demand and need not supply anything.

Use this test. In each demand group designate one **free** port. Every present seam at any **other** port in that group must go to a supplier, and no supplier may receive two such seams in total. Call these other ports charged, including any that are missing. A missing port has no constraint on where it leads.

**Theorem.** If the test passes, with at most \(b\le2\) missing ports, a dyadic-free assembly yields a strictly smaller nonempty simple dyadic-free graph of minimum degree at least two and at most b bivalents. For zero holes the new graph has minimum degree at least three. Consequently such assemblies are excluded through the respective minimum orders \(N_3,N,N_2\), in that order.

### Checking the condition

Make a bipartite multigraph of demand groups and suppliers, with one edge for each demand incidence to a supplier. Add a mark at a group for each present incidence to a nonsupplier. Count a seam between two demand ports as **two** marks. In each connected component let \(v,e,m\) count its vertices, edges and marks. The exact criterion is
\[
                              e+m\le v.                         \tag{1}
\]
Indeed assign a mark to its own group. Assign a group-supplier edge either to its group using the free slot or to its supplier using the one charged slot. Each vertex has capacity one. Conversely a component passing (1) is a tree with at most one mark or a unicyclic component without marks. Direct edges out from a root (the marked vertex if present) or away from a consistently directed cycle. Each edge is assigned to its head. A group not using its free slot can declare any of its ports free, withdrawing an assignment at the supplier if needed. This proves the criterion, including two parallel edges forming the cyclic part.

There is a useful extension before building the test. One may select disjoint actions at distinct pentagons, removing **two** designated sockets of each of them from consideration. Both sockets must originally face other such removed sockets by seams or be unused. Drop all these seams. Call such P pieces shortened. The remaining three ports of each shortened P are **all charged**. In particular every surviving seam there must face a supplier before making the mark assignment. Apply (1) by omitting the shortened groups and putting a mark at the supplier for each present charged port of a shortened group. The number of holes can be counted after the designated removals. In particular with only P and T one can handle any family where the direct links form vertex-disjoint cycles and isolated P sites and every T has at most one P contact. The same test accepts more general distributions with shared T contacts in the unshortened part.

## 1. The comparison

Assume no physical dyadic. Use the replacements in [the five-type argument, §§1–2](tt_angles.md#1-doubles-and-replacements) at T, X, R4, R5 and R6. Thus T becomes a singleton and the others normally become triangles. Use all seams except for the following specific changes. As usual an augmented price is an internal length plus one outgoing edge.

* At an unshortened P number the free port 0 in cyclic order. Use a three-vertex path with center 0, leaves carrying 12 and 34.
* At a shortened P use a triangle, one remaining port on each corner.
* At an R2 reflect the drawing if necessary so port 3 of 35 is free. Use a triangle with corners \(2\mid34\mid5\). Port 5 and one of 2,4 are charged.

Here and below **A** means either of the pairs 34 and 56 in X, 67 in R6, or 34 in the reflected R2. Each A offers \(2,5,6\). The other R2 adjacency 45 has this menu too but is **not** called A.

The parallel pairs between nonsuppliers in [the six-type test](six_types.md#2-the-only-dangerous-simple-cycles) require on one side a D, i.e. X 36 or 45 or R6 or R2 24. The other side must offer its adjacent pair. A P has at most one nonsupplier seam, an R2 cannot use 24 here, and 45 in R2 needs a supplier. Thus only A opposite D at X or R6 is possible, with an R2 on the A side only when 4 is free. No piece lies in two such doubles, by the same crossings as in the five-type argument. In these crossings all A partners still offer internal length four or five. For R2 itself both its free ports would be spent. No triple is possible.

The two-site sums with a supplier exclude every double there except T against P on a diagonal. Such a double uses both a free and a charged P port by the test, hence different vertices of the path. No T has three seams to one P. Apply the five-type rules at nonsupplier doubles. With D at X omit one seam, always the seam at 4 of the partner if that partner is R2. With D at R6 separate 6 and 7 on its triangle as in that proof and replace both seams by one link from the third corner to the A corner of the partner.

Make one further deletion rule. Test only **single** seams between nonsuppliers.

1. At one end require either port 0 of a path P or free port 4 of an R2.
2. At the opposite end require a port in an A pair still grouped at one corner, with the **other** member of this A pair going to T.

Delete all such seams. When the center 0 loses its seam this way, suppress that center, joining the two leaves by an edge. The remaining four ports are still charged. Keep an ordinary missing center without suppression if it was not affected by this rule.

To check the degrees, each A corner can lose at most one incidence. It can lose as a recipient in step 2 only when its other seam goes to T. If it loses in step 1 it is an R2 at port 4. It cannot simultaneously lose 3 in step 2 since 4 would have to face T. A corner on the A side of a double had both slots there. At X on the D side each paired corner has one slot in the double. Neither such corner can lose by step 2, which would need one single nonsupplier seam and one seam to T. The D deletion costs at most one slot per paired corner. A split 67 of R6 is never tested as grouped. No deleted single touches a supplier.

Consequently the comparison J is simple, nonempty and strictly smaller, with total deficit below three at most b. This holds also when some unremoved ports were missing. At a shortened P the proxy has only the three remaining slots. Each lost incidence there counts just once.

## 2. Real routes and many suppliers

Take a simple dyadic cycle in J. It must use at least one connection between pieces. Write q for augmented logical price, p for augmented physical price and \(p-2q\) for deviation. Combine both visits whenever a piece is visited twice. All physical choices keep the same pairing and require vertex-disjoint paths for two visits. A supplier is always visited only once, and allows deviations 0 and 1. Let t count the visited suppliers.

Treat any used new link and its two pieces together. In addition to the five-type cases we have R6 joined to R2 at its 34. The latter then has only two other ports, so there is no simultaneous second visit. With the two actual seams in either order, the combined physical prices include every value from seven through fourteen. This suffices for deviations \(-1,0,1\) for \(q=4,5,6\). For links to X or R6 use those same three deviations by the five-type table, including the possible second X visit. For unused links we may ignore the physical double and use the original pieces separately.

At every nonsupplier entry the deviations have a nonpositive minimum, their maximum is at least \(-c\) where c counts the charged contacts used, and consecutive deviations are at most three apart. At pieces unaffected by the new rules this follows from the five-type menus, including the special 67 at the separated corners. For clarity the new entries are as follows.

* At P a single visit between distinct contacts offers augmented prices \(2,5\) on an adjacency and \(3,4\) on a diagonal. If \(q=1\) the pair is adjacent. If \(q=3\) both ports are charged. A double visit to the path is either two trivial adjacent pairs at its ends, priced at four together, or one such pair and a center-to-end passage. The latter combination has \(q=3\), at least three charged contacts, and physical price four or five by using the residual three-site path. A suppressed center permits only the two trivial visits in the double case. The shortened P has no double visit.
* At R2 a single visit offers \(3,4,5,6\) on 23 and 25, \(4,5\) on 24, \(3,4,5\) on 35 and \(2,5,6\) on 34 and 45. Only 34 has \(q=1\), the others have q two or three. The only turns with maximum physical price below \(2q\) use 24 or 35 with \(q=3\), each using a charged socket. The double visit uses 34 and 25 with \(q=3\) and physical choices five and six.

It suffices throughout to use submenus satisfying the listed properties. All charged incidences actually used lead to **different visited suppliers**, even at the new link block. Thus \(\sum c\le t\). When \(t\ge2\) the total deviations include zero. Indeed begin with the entire supplier interval \([0,t]\), then add the other menus. Each addition gives another interval since its translates overlap or are adjacent. The endpoints straddle zero by the bounds just proved. This is an actual lift to twice the logical length.

## 3. Few suppliers

Suppose \(t\le1\). There is at most one charged port in use. An ordinary entry in [the five-type arithmetic](tt_angles.md#3-cancellation-and-the-remaining-circuit) offers zero and at least one unit change, an exceptional entry offers both signs and one signed two, and a special entry offers \(-2,1,2,3\). A rigid entry consists only of A visits at \(q=1\) each. A used new link is ordinary with both signs.

With no charged visits P is absent. An uncharged R2 can only contribute the ordinary 23 or the rigid 34. For one charged contact at R2 the new possibilities not already covered by the five-type categories are

* a long 24 or 35 turn offering \(-1\),
* a short 45 turn offering \(-2,1,2\).

With a charged port at P one center-to-end passage is forced. The diagonal is ordinary, and the adjacent turn gives \(-2,1\). A shortened P or a P with suppressed center cannot be used since it would require two charged ports. A charged nonsupplier entry always has \(t=1\).

The long 24 or 35 takes \(-1\). Get \(+1\) from the supplier unless there is just one exceptional or special entry, in which case take \(+1\) there instead. With two or more such entries cancel them in twos and threes as in the five-type arithmetic.

Next consider either of the entries giving \(-2,1\). If any other nonsupplier entry supplies \(-1\) or \(+1\), one can cancel. More explicitly, with just one exceptional or special take \(+1\) there and \(+1\) at the supplier against \(-2\). With two exceptions or specials take \(+1\) at both against \(-2\). Any larger number can be reduced to one or two by packets. Without any such entries use \(-1\) at another ordinary entry against \(+1\), or take \(+1\) there and at the supplier against \(-2\). An R4 or R5 supplier alone offers \(-1\) or \(+2\) as well. So only T and otherwise rigid A visits remain.

In all cases using just the original categories, apply the five-type cancellation proof. In particular two or more exceptional or special entries cancel. A single uncancelled one leaves a circular list consisting of A visits and at most one other visit. No new link is traversed in these residual cases. If the only non-A is T there is also a 67 on a separated R6 corner pair. The proof there that a power occurs on a genuine physical-piece circuit applies without change. An additional possible non-A pivot at R2 is checked below. The ordinary diagonal at P cannot occur in this residual case, since it comes with a supplier, giving two ordinary entries. In this original-category residual a repeated piece can be X or an ordinary R6 with visits 67 and short 24. In either case the repeated pivot is not T. No R2 can afford two charged contacts.

### The remaining triangle

In the new residual list the T and the \(-2,1\) visit are **consecutive** since their charged seam is used. That visit is at P or R2. Both occur just once. All other visits are rigid A's. Repetition is possible only at X. If it occurs, take a shortest contiguous closed segment in the remaining linear A list. Its two ends coincide, its interior is simple, and the changed pivot X is met once on this circuit of distinct pieces. It has at least three sites, since the retained seams, away from T-P doubles, are simple between pieces and a single seam cannot be used twice. A pivot with at least two A's forces a power by the five-type calculation.

Otherwise put \(r\) for the number of A's. There is at least one since the logical prices at T and its specified neighbor sum to three, not dyadic. The physical menus include
\[
                 \{2,3\}+\{2,5\}+r\{2,5,6\}.
\]
These give a dyadic for all \(r\ge2\). For either pivot calculation check \(2\le r\le6\) directly and then use the interval \([2r+6,6r]\) in the A sum for larger r. With the extra two turns it gives \([2r+10,6r+8]\) whose upper end is at least twice the lower minus two. The same interval argument works for any single pivot in the previous paragraph, including R2. The extra small case at six matters for 24 of R2, whose maximum price is only five. The T pivot exception at \(r=2\) in that earlier calculation has a 67 providing seven.

For \(r=1\) the circuit uses a T, an adjacent P or the 45 of R2, and a grouped A. The A has one seam to T, the other to port 0 of P or port 4 of R2. The latter seam was single. Indeed no nonsupplier double touches P. At R2 such a double spends 34 together. With D at X we deleted the port 4 seam, and with D at R6 we would need the new link. Thus the single seam still required is precisely one forbidden by our extra deletion rule. This contradiction completes the lift.

Thus J has no dyadic. As usual, with total deficit at most two it has no isolate, and a leaf can be pruned leaving at most one bivalent. Its strict order decrease proves the theorem.

The [arithmetic and route check](check_matching_supply.py) with its [receipt](check_matching_supply.txt) supplements the earlier [five-type verifier](check_tt_angles.py). No numerical order limit or formal proof assistant is used. Condition (1) is the unresolved structural requirement of this descent. Even a large component of short shared T contacts can fail it by a single edge.

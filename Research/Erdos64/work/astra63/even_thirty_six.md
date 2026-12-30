# Uniform 36-cycles by testing short even suffixes

30 December 2026 UTC. This proof uses the [joined interval test at length 38](even_thirty_eight.md#2-joining-through-the-terminal). Here only unordered sets and a short prefix search are needed.

**Theorem.** Take a nonempty finite family of disjoint 36-cycles. Match all vertices between different cycles, with at most one matching edge per pair of cycles. The graph has a simple dyadic cycle.

## 1. Blocking a path

Use [the even factor test](even_center.md) with \(k=36,m=18,a=19,r=8,D=[1,15]\). Use distinct distances in every block of at most eight consecutive assigned turns. Every eight distinct gains include an odd one, since there are just seven even gains. Start with seven distinct fictitious distances to make every history long enough for the rule. None is used in a physical calculation. There are always eight candidate distances and hence sixteen exits.

The minimum radius on eight turns is 28. The eight smallest gains have sum 52. [The check](check_even_thirty_six.py) forms the E and \(\Delta\) lists by the center calculation and tests finite subsets in them. The following implications suffice.

* There are at most nine even blockers and ten odd blockers. If there are at least six even blockers their indices are all in \([1,9]\).
* If there are at least eight odd blockers, their indices have span at most nine.

Assume there is no dyadic and all exits are blocked. Let \(w_1,w_2,\ldots\) denote old assigned angles in order backwards from the terminal. The last seven-set \(S=\{w_1,\ldots,w_7\}\) determines which eight distances in \(D-S\) can be used for a final exit. A single even blocker at index h closes with \(w_1,\ldots,w_h\), one of these exit distances d and one arbitrary pivot angle. Its turn prices must avoid all powers and have even parity.

There must be at least six even blockers. For \(5\le h\le9\), form the following upper lists of possibilities. For h below seven, take any h-subset of S. Otherwise take all of S. At h eight and nine append \(w_8\) from \(D-S\) and if needed \(w_9\) from \(D-\{w_8\}\). Use any \(d\in D-S\) throughout. This relaxes the order and some of the separation constraints. At most three of the five indices can pass this single-return test for any one S. Whenever three pass, they are \(5,6,7\) or \(5,6,8\). Thus at most seven even blockers are possible. Equality requires every index from one through six.

## 2. Separation and the two interval lengths

Consequently at least nine odd blockers occur. There are two possibilities.

* If ten occur, they are consecutive within span nine. All six even blockers lie before them in increasing index order. This follows because the consecutive block of ten would cover the largest even index if its first index were no greater. There are two consecutive even indices among six choices from nine.
* If nine occur, every index from one through six is even and the seventh even blocker is at index seven or eight. The first six even indices are smaller than every odd index.

Use only the extreme odd indices. Between their pivots is a section of the path with q internal assigned angles, where \(q=7\) or 8. These angles form a set T of distinct allowed distances. The section avoids the part between the indicated consecutive even pivots. As in [the joined test](even_thirty_eight.md#2-joining-through-the-terminal), we may use this odd section with any disjoint section between two even pivots, or with a disjoint full even suffix up to the terminal. Two disjoint arcs in the terminal polygon join them into a single even circuit. Include two seam charges in a total terminal cost from 4 through 36. For c further arbitrary corners one can balance the signed gains to a number of absolute value at most 17. Thus the necessary avoidance test allows a shift \(19c\) followed by one further cost from 4 through 36, or else asks that **both** 3 and 37 work. This follows from the separation of the opposite signed choices by at most 34. Every success in the test means even parity and no dyadic price.

With \(q=8\) the joined test with two consecutive even pivots uses T and four arbitrary corners. No eight-set passes it. Thus \(q=7\). In particular there are exactly nine odd blockers and the first six indices are even.

## 3. Finite tests at seven internal angles

The [finite checker](check_even_thirty_six.py) retains the first six distances of every ordering of an eligible S for which a single even blocker is possible at each of indices one through six. For each such index j use the actual prefix of length j, allowing an arbitrary pivot and any terminal distance in \(D-S\). The 34 possible S give 4,992 different prefixes of length six after this test.

Require T to pass the ordinary even test with three arbitrary corners. This is the circuit using just the two extreme odd exits. For three unknown angles try all balanced gains through 17 with both signs. Require also the joined test with four corners, given by two consecutive even pivots. Among the first six even indices four different pairs are two apart. Their respective single intervening angles are \(w_3,w_4,w_5,w_6\), all different. Each adds one angle to T in a joined test with four arbitrary corners.

Only 21 choices of T permit four different angles for those tests. Retaining actual prefixes with those four angles gives 884 pairs of T and a prefix. For every \(j\in[1,6]\), require a joined test with T, the prefix of length j, and three arbitrary corners. For any \(1\le i<j\le6\), require the joined test with T, the intervening angles \(w_{i+2},\ldots,w_j\), and four arbitrary corners. The intervening list may be empty. All these tests are necessary on the same T and prefix, though each may choose its own terminal cost. No pair survives. This contradicts blocking all exits and proves the result by finite path extension.

The [receipt](check_even_thirty_six.txt) records the integer and finite enumerations. The graph proof is written.

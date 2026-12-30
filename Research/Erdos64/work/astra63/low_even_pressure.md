# A terminal with several short even returns

30 December 2026 UTC. Finite tests on the small even lengths left out of the [center argument](even_center.md). A circuit in the quotient is called even here if a physical lift using its prescribed seams and either arc at each polygon has even length. This parity is independent of the choices. The number of quotient sites itself can be odd.

## 1. Statement

Let k be one of the lengths in the table. Take a finite nonempty family of disjoint physical k-cycles whose vertices are matched by single edges between different cycles. Assume at most one matching edge per pair of cycles. Suppose no simple physical cycle has length \(4,8,16,\ldots\).

The simple quotient then contains an even circuit of order at most the listed limit. Where the limit is three, **at least the listed number of even quotient triangles occur at one common site, pairwise vertex-disjoint away from that site**.

| k | b | r | Exit count used | Order limit | Triangles at one site |
|---:|---:|---:|---:|---:|---:|
| 10 | 3 | 3 | 2 | 4 | |
| 12 | 5 | 4 | 4 | 4 | |
| 14 | 6 | 5 | 4 | 4 | |
| 18 | 7 | 5 | 6 | 3 | 1 |
| 20 | 7 | 4 | 8 | 3 | 1 |
| 22 | 8 | 5 | 8 | 3 | 1 |
| 24 | 10 | 7 | 8 | 3 | 2 |
| 26 | 11 | 8 | 8 | 3 | 2 |
| 28 | 11 | 6 | 12 | 3 | 3 |
| 30 | 12 | 7 | 12 | 3 | 3 |

Thus a simple quotient with no even liftable circuit of order three or four is impossible throughout the table. In particular a triangle-free simple quotient suffices to force a physical dyadic at every listed k from 18 onward. At lengths from 24 onward the listed restrictions on triangle overlaps suffice. Neither a minimum-counterexample assumption nor a bound on graph order is used.

## 2. The finite integer test

Follow the [even path rule](even_center.md#1-prices-and-paths). Use the alphabet \(D=[1,b]\), \(m=k/2,\ a=m+1\), and normalized gains \(g=m-d\) giving prices \(a\pm g\) for distance d. Require every at most r consecutive turns to use distinct distances. Require also at least one odd gain in every r consecutive turns. At least \(2\min(b-r+1,|\{d\in D:m-d\text{ odd}\}|)\) exits are available at the terminal, at different sockets and leading to different neighbors. Follow a longest simple path satisfying the rules, take the table's number of these exits and assume no dyadic. All are blocked by earlier sites.

We compute the E and \(\Delta\) supersets of [the two-class test](even_center.md#3-two-classes-at-a-blocked-terminal) by exact sums for short words. For \(q=hr+f,\ 0\le f<r\), the assigned turns satisfy the following.

* Each gain occurs at most \(h+1\) times and at most f gains occur \(h+1\) times.
* At least h **occurrences** are odd.

Both follow by using h disjoint blocks of r and the final partial block. Enumerate multisets subject only to these restrictions. For c additional arbitrary turns use \(c=1\) for a suffix with \(q\ge2\) or \(c=3\) for the portion between two indices of the same parity with \(q\ge0\). Let w be the sum of the assigned gains and S their subset sums. The possible prices include
\[
                         (q+c)a-w\pm j+2S
\]
for some \(0\le j\le m-1\), using **both** signs. Balance the c remaining gains by opposing the current signed sum each time and then negate all the choices. Allow every j consistent with even parity. If avoidance is possible, include \(q-1\) in E for one corner or \(q+1\) in \(\Delta\) for three corners.

For termination use the [interval test](even_center.md#2-a-symmetric-interval). Write \(b_0\) for the sum of \(\max(0,a-3g)\) over the r least gains. If part of the multiset of size n already gives radius \(u\ge m-2\), it can absorb all other gains. With C a lower bound on the sum of \(3g-a\) in the rest of the multiset, the sufficient test
\[
                              3u+C\ge (n+c)a+b_0
\]
ensures that every completion and every longer continuation of it force a power in the even case. To see this, each absorbed gain increases three times the radius minus the center by \(3g-a\). The c arbitrary gains have been charged their full center with no radius contribution. After the prescribed completion a longer run costs at most \(b_0\) in that same difference by the r-block rule. Thus the interval always reaches a doubling. The [checker](check_low_even_pressure.py) uses the least possible remaining gain sum under the count caps by greedily filling smallest gains first. Stop at the first q at which all multisets pass this sufficient test. The [receipt](check_low_even_pressure.txt) reports both stopping values and both finite exception lists.

## 3. Short circuits meeting in one site

For the even blockers add index zero, the actual entering edge. For odd blockers translate the indices by their minimum, if nonempty. Positive differences within either original parity class are in \(\Delta\). Selecting two indices from one class gives an even quotient circuit of order their difference plus two, including an ordinary suffix when using index zero in the even class.

For an integer \(s\ge2\), consider having no such pair closer than s. Then the remaining even indices other than zero belong to \(E\cap[s,\infty)\). In each class all positive differences belong to \(\Delta\cap[s,\infty)\). Bound the even count excluding zero and the odd count including its translated zero by the exact subset recurrence in [the earlier proof](even_center.md#4-reproduction). The receipt's savings at s is the table's exit count minus the sum of the two bounds. A positive result gives a pair at difference at most \(s-1\), proving the order limit \(s+1\).

For \(s=2\) one can take as many disjoint pairs of consecutive indices as the positive saving. Within each class split the indices into runs of consecutive integers and take alternating pairs. A run of length n supplies \(\lfloor n/2\rfloor\) pairs. A largest set with no consecutive indices in the same run has size \(\lceil n/2\rceil\), and for the even class one can always include index zero. The stated bound on the latter sets therefore proves the pair count. The selected pairs in the two classes use distinct index sites. Their triangles consist only of these two sites and the terminal. This proves all table entries except the upgrades for 10, 14, 18 and 20.

## 4. The shorter exceptions at 10 and 14

At 10 replace the distinctness rule by the prescribed periodic distances \(1,2,3,2,3\) repeated in that order. This is a separate path test. If the two prescribed exits are both blocked, either some suffix circuit is even, or the middle circuit is even since both suffixes are odd. An even suffix of order at least five has at least four assigned letters plus one arbitrary pivot. An even middle circuit of order at least five has at least two consecutive assigned letters plus two arbitrary pivots and the terminal angle. The latter is two or four since the two prescribed exits are at opposite signed positions of the same distance. The [angular checker](check_low_even_angles.py) tests all phases and shows that in either case a dyadic follows. It tries the exact sums through the first sufficient interval. No later debit is needed as each assigned letter has \(3g-a\ge0\). Thus the terminal must admit an even circuit with at most four sites.

At 14 take \(s=3\). Assuming no even circuit on three or four sites, the independent caps are one even blocker and three odd. Both bounds are needed for all four exits to be blocked. The only normalized triples of odd indices are \((0,4,9),(0,5,9),(0,5,10)\). Enumerate the assigned turns strictly between the two extreme odd sites. Every pair of the three odd sites needs a miss with three arbitrary angles and the corresponding intervening assigned turns. No triple has such a word.

## 5. The two ties at 18 and 20

Assume no even quotient triangle exists. The positive-difference restrictions must hold with \(s=2\). At 18 the maximum counts are one even and five odd, and at 20 they are three even and five odd. Both sums equal the assigned exit count. The only possible five odd indices after translation are \(0,2,4,6,8\). The [angular checker](check_low_even_angles.py) therefore enumerates the seven assigned distances strictly between the extreme odd pivots. Check each pair of odd pivots with its intervening assigned turns and three arbitrary corners, using the two balanced signed gains of §2. At 18 no word survives.

At 20 there are thirty surviving words. Enumerate every allowed triple of even indices as well, now with the actual path prefix of assigned angles up to the largest index. Test every pair in the even class with three arbitrary corners. For each individual index h test the first h assigned turns plus a possible final distance and one arbitrary angle. Use a final distance different from at least the first \(\min(h,r-1)\) assigned turns as required by the path rule.

Translate the odd positions relative to the even indices. For disjointly ordered lists it suffices to take the smallest translation putting all odd positions after all even positions. The tests with two of each color below then use separate runs within the respective lists, so the length of the intervening unused section is immaterial. For the other translations require all shared assigned angles to agree. At four indices with even total parity including the possible entering edge, use the [two disjoint intervals in index order](even_thirty_four.md#1-rank-patterns). The necessary joined test from [that same proof](even_thirty_four.md#2-angle-sets-and-prefix-tests) now uses unknown angle center 11 and terminal cost from 4 through 20, allowing the alternative that both 3 and 21 work. The [receipt](check_low_even_angles.txt) reports the 2,470 joint cases. No placement survives. Hence a triangle of the required parity exists.

All graph deductions are written. The computational checks concern integer sets, index choices and angle histories. They can be replayed with Python 3.10 or later and assertions enabled.

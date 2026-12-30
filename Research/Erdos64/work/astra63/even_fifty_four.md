# Uniform 54-cycles by counting the last ten parities

30 December 2026 UTC. This completes one additional length in the [even polygon test](even_center.md).

**Theorem.** Given a nonempty finite family of disjoint cycles of length 54, match all their vertices between different cycles, with at most one matching edge per pair of cycles. There is a simple physical dyadic cycle.

Use the paths, prices, parity classes and difference bounds of [the even factor proof](even_center.md). Here \(m=27,\ a=28,\ r=11,\ D=[1,22]\). The normalized gains \(g=m-d\) range from 5 through 26. Require each eleven consecutive assigned turns to have different gains with at least one odd. At the beginning one may prepend a fictitious history of ten different gains for the purpose of selecting the allowed continuations. Only actual angles are priced in any closing circuit.

The [subset calculation](check_even_fifty_four.py) gives these bounds on the symmetric interval radius in physical units on the parity lattice.

| Set of gains | Minimum radius |
|---|---:|
| Eleven distinct with at least one odd | 94 |
| Eleven distinct with at least one odd and at least nine even | 113 |
| Ten distinct with at least one odd | 55 |

Each is larger than the required 25 for subsequent arbitrary turns to preserve the interval. With \(U=94\) the exception lists of [the two-class test](even_center.md#3-two-classes-at-a-blocked-terminal) are
\[
\begin{split}
 \Delta&=[1,12]\cup\{24,25,26,52,53\},\\
 E&=[1,9]\cup\{11,12,25,26\}.
\end{split}
\]
Here intervals refer to the integers. The eleven least gains have sum 110, so \(3\cdot110>11\cdot28\) as needed for finite stopping. The largest subset of \(\{0\}\cup\Delta\) whose positive differences belong to \(\Delta\) has size 13. Thus at most thirteen blocked exits can be odd.

Two improvements apply at the current terminal.

* An even blocked exit with index nine has ten assigned turns, counting the closing angle. If they include any odd gain they have radius at least 55. With the one additional corner their center is \(11\cdot28=308\), at distance 52 from 256. This forces a dyadic. Consequently index nine in E requires **ten even gains**.
* If the preceding ten gains include at least nine even ones, every allowed extension completes an eleven-term suffix of radius at least 113. For each even blocker with eleven or more assigned turns, use that suffix and the budget for its additional consecutive initial part as in [the interval argument](even_center.md#2-a-symmetric-interval). Recomputing E with 113 gives only \([1,9]\). The old difference list \(\Delta\) is unchanged, since middle circuits need not use this particular suffix.

Let e count the even gains in the last ten before taking the extension. For \(e<10\) all twelve unused distances are available. At \(e=10\) all eleven odd gains are available. The possibilities now give the following counts.

| e | Possible even indices | Even blocker cap | Both classes together | Available exits |
|---|---|---:|---:|---:|
| 0 through 8 | \(E\setminus\{9\}\) | 10 | 23 | 24 |
| 9 | \([1,9]\) | 9 | 22 | 24 |
| 10 | \([1,8]\) | 8 | 21 | 22 |

In the first row there are fewer than nine preceding even gains. In the last row the added gain is odd. Both exclude index nine. The [receipt](check_even_fifty_four.txt) includes the maximum subset calculations for the positive-difference requirement. In every row a fresh exit remains, contradicting finiteness. All individual circuit tests use pairwise disjoint different polygons, with only one choice of passage at each.

The geometric proof is written. The integer checks can be reproduced under Python 3.10 or later with assertions enabled.

# Uniform polygon factors at 50 and 52 by pruning the distance choices

30 December 2026 UTC. Written proof with a finite calculation. This uses [the same two parity classes](even_center.md), allowing exceptional sets of r distinct distances to be dropped. At exactly r turns we also use the actual signed price set even where the guaranteed interval is insufficient.

## Statement

Take disjoint physical k-cycles in a simple graph and a matching across the cycles using every position, with at most one matching edge per pair of cycles. For \(k=50,52\) any such nonempty finite system contains a simple physical dyadic cycle. No order comparison is used.

## 1. The allowed r-subsets

Use \(k=2m,\ a=m+1,\ g=m-d\) as in [the interval argument](even_center.md#2-a-symmetric-interval). A turn contributes the prices \(a\pm g\) including an outgoing seam. Use allowed distances \(D=[1,b]\). Take the following parameters.

| k | b | r | t | U |
|---:|---:|---:|---:|---:|
| 50 | 20 | 10 | 10 | 71 |
| 52 | 20 | 9 | 9 | 55 |

Initially use all r-subsets R of D satisfying both conditions below.

1. If the normalized gains g total w and their subset sums form S, then S contains a central integer interval \([A,w-A]\) of width at least U.
2. For **each** \(c=1,3\), let \(L=(r+c)a-w\). For each integer \(j\in[0,m-1]\) with the parity of L, at least one of
\[
                          L+j+2S,\qquad L-j+2S
\]
contains a dyadic.

Condition 2 forces a dyadic on every even circuit with r assigned turns from R and c remaining arbitrary turns. To see this, choose signs on the c further gains, one at a time in opposition to the accumulated signed sum. Its absolute value stays at most \(m-1\) and ends at some j. Reversing all these signs gives the other value. The parity is fixed, so in an even circuit j has the parity tested. The choices among the r assigned turns remain independent.

For a family of r-subsets call a set of \(r-1\) letters a shadow if it is contained in some family member. Its codegree is the number of such members. While some shadow has codegree less than t, delete every member containing that shadow. The [checker](check_even_core.py) and [receipt](check_even_core.txt) give the following.

| k | Initial family | Remaining family | Remaining shadows | Minimum codegree |
|---:|---:|---:|---:|---:|
| 50 | 184741 | 184615 | 167936 | 10 |
| 52 | 167537 | 166803 | 125814 | 9 |

The minimum codegree is tested afresh on the final family. The proof only needs a nonempty family achieving it.

## 2. Extending and closing the path

At the start of a simple path in the quotient, prepend an **imaginary list of angles only** consisting of any ordered remaining shadow. At each step let the most recent \(r-1\) angles be the current ordered shadow. Permit any d which extends that set to a surviving family member. The next shadow, obtained by dropping the oldest angle, is again supported. Consequently at least \(2t\) exits lead to different polygons other than the predecessor, and every r consecutive assigned turns, including a prospective final departure, satisfy the two tests above. Shorter contiguous words use distinct angles as well. The imaginary list selects which exits to allow. No fictitious edge or angle is priced on a physical return.

Use the [blocked-exit test](even_center.md#3-two-classes-at-a-blocked-terminal) unchanged, except **omit q equal to r** from both exception lists by condition 2. Longer consecutive words still have the interval guaranteed by condition 1. With \(v_i=m-b+i-1\) for \(1\le i\le r\), the sum V and debit \(b_0\) have the definitions there. For q greater than r the same lower radius
\[
                          U+\lfloor(q-r)/r\rfloor V
                                 +\sum_{i=1}^{q\bmod r}v_i
\]
works. The stopping inequality and the parity addition for two blocked exits therefore still apply. The computed upper bounds are

| k | Even blockers | Odd blockers | Required if all exits blocked |
|---:|---:|---:|---:|
| 50 | 8 | 11 | 20 |
| 52 | 7 | 10 | 18 |

In each row there is a fresh exit at every step, impossible indefinitely in a finite graph. Every tested circuit is simple in the quotient, so the same independent choices produce a simple cycle of the asserted length in the physical graph.

Run the checker with Python 3.10 or later and assertions enabled. It tests finite integer calculations and distance families, without a formal verification of the graph proof.

# Allowing separated sets of turn prices in the rank test

31 December 2026 UTC. We take the **actual internal** lengths of one turn, before its unit link, in [the cubic assembly](rank_intervals.md#3-using-turns-instead-of-edge-costs). This is not a transfer of any terminal degree between comparison classes. The two exceptional sets are the ones suggested by [normalized profiles](normalized_profiles.md). The present condition is on the literal prices with no normalization.

## 1. A choice at each turn

Let Q be a connected simple cubic graph. Use disjoint physical regions with three distinct ports and one unit edge between the corresponding ports per logical edge. For each turn suppose the internal paths offer at least one row of this table. Other lengths may be present.

| offered lengths | allowed accounting values a |
|---|---|
| \([p,2p]\), any positive integer p | \(p\) |
| \(F=\{1,4,5,6\}\) | \(2,3\) |
| \(J=[3,5]\cup[9,14]\) | \(6,7\) |

Suppose one can select a row and value for each turn so that the three a-values at a vertex have sum of the same parity at every vertex. **Then the physical assembly contains a dyadic cycle.** A vertex where any one turn offers F or J permits either parity, regardless of other selections at that vertex. Intermediate prices in the exceptional rows have not been silently filled. In particular a itself need not occur.

## 2. Proof on a circuit

On a simple logical circuit of j vertices let S be the sum of the chosen a-values. We show that either its physical realizations yield a dyadic directly or the actual internal sums include \([S,2S]\). The unit link edges are added at the end.

Two F sets sum to \(\{2\}\cup[5,12]\). For \(f\ge3\) copies the sum contains \([f+3,6f]\): use \(i=1,\ldots,f\) of the long intervals to obtain \([f+3i,f+5i]\), which join. This contains \([2f,6f]\) for \(f\ge3\).

Two J sets give at least \([12,28]\) from unlike choices and the two long intervals. Inductively \(g\ge2\) copies give \([6g,14g]\), since adding one more J to that interval joins the two resulting intervals. A single F and a single J already give the entire interval \([4,20]\). Once there is an interval containing \([S',2S']\) with \(S'\ge3\), one further F or J always works. The two translated intervals join, their first endpoint at most \(S'+a\) and last at least \(2S'+2a\). If both kinds occur start with \([4,20]\), taking \(S'\) from 8 through 10.

It remains to add ordinary full intervals to one or two F, or one J. Write \([p,2p]\) for their sum. At a single F, \(p\ge2\) since \(j\ge3\), enough to join its two translated intervals. At two F, \(p\ge2\) works also. At \(p=1\) there are exactly three turns and the internal sum includes 13, so with the links we get 16. At one J, \(p\ge3\) works. At \(p=2\) the other two turns have \(p_i=1\), giving the physical length \(3+1+1+3=8\). This proves the assertion.

Unless a direct dyadic was already given, use \(A_C=S+j\) on each circuit. With the link edges the available interval is \([A_C,2A_C-j]\). We have \(A_C\ge2j\) and the same parity of the three local sums of \(1+a\) throughout Q. The incidence formula of [the rank theorem](rank_intervals.md#3-using-turns-instead-of-edge-costs) thus assigns integer weights to all edges with exactly these circuit sums. The theorem gives a dyadic. The argument uses no minimality.

The [small checks](check_split_turns.py) and [receipt](check_split_turns.txt) enumerate choices of rows and all allowed accounting sums. They also check the unit-link cost in the two exceptional combinations.

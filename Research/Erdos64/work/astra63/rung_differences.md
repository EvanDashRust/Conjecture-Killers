# Linear growth of actual terminal differences from two rails in any order

Let P and Q be internally vertex-disjoint simple paths with the same distinct terminals s,t in a finite graph with positive integer edge lengths. Orient both from s to t. Suppose m mutually vertex-disjoint paths join interior sites of P to interior sites of Q and miss the rails except at those ends. These are the rungs. Let K be the set of prices of simple s,t paths in the union. Then
\[
                    m\le 23\big(|K-K|-1\big).                  \tag{1}
\]
This holds for arbitrary positive rung lengths and arbitrary permutations. Both prices forming any difference are realized. We do **not** traverse a signed difference or require the two realizing paths to be disjoint from one another. Each must separately be simple. The same inequality holds for a larger ambient terminal spectrum by inclusion.

## An ordered list of rectangles

Use one coordinate for the position on each rail. A rectangle means a pair of closed intervals, one on each rail. We select rectangles disjoint and ordered the same way on both rails. Initially take all matches in their two given orders. Within a current subproblem replace both lists of coordinates by ranks \(1,\ldots,r\). Let h be the greatest absolute difference of the two ranks of one match.

If \(h\le1\), put this list aside. Otherwise choose an anchor i attaining h. There are at least h inversion partners j, meaning that their order relative to i on the two rails differs. Indeed if the Q rank is greater by h, at least h earlier Q matches must follow i on P. Reverse the orders for the other case. Every such j has both ranks within \(2h\) of the **P rank of i**, since each displacement is at most h.

Use the same rank interval of radius \(2h\) about that P rank in both lists, clipped to the lists. This rectangle contains i and all these j. Drop the matches with at least one end in this rectangle's two intervals, at most \(8h+2\) matches. No surviving match can go from strictly left on one list to strictly right on the other because its displacement would exceed h. Recurse on the left and right separately. In interpreting a rank interval on an actual rail, use the segment between the two indicated positions. Previously dropped rung tips in a segment cause no trouble since their incident rungs are unused. This produces the required ordering, also between distinct lists put aside.

## Two simple paths for all the inversion rectangles

Now let \(x_i,y_i\) be **physical** coordinates from s on P and Q and let \(p_i\) be the actual rung price. At an inversion rectangle choose a partner j of its fixed i. For the first terminal path stay on P except for going out on the earlier of the two rungs in P order, along Q between them, and back on the later one. The price increment is
\[
                  H_{ij}=p_i+p_j+|y_i-y_j|-|x_i-x_j|.
\]
These changes are simultaneous since all selected rectangles are disjoint on both rails.

For the second terminal path start on P. At each selected rectangle cross on the **partner** j alone, going forward on the current rail up to that tip and forward on the new rail afterwards. Finish at t on whichever rail is current. The crossing directions alternate, independently of the choices. This path is simple by the common rectangle order. Relative to a constant determined by its final rail, its price is the sum of the terms
\[
          U_j=x_j-y_j+p_j\quad(P\text{ to }Q),\qquad
          V_j=y_j-x_j+p_j\quad(Q\text{ to }P).
\]
Indeed the constant is the full price of the last rail, by telescoping all rail segments from s.

For \(x_i<x_j,\ y_i>y_j\) the two possible local differences are
\[
              H_{ij}-U_j=p_i+x_i+y_i-2x_j,\qquad
              H_{ij}-V_j=p_i+x_i+y_i-2y_j .
\]
For \(x_i>x_j,\ y_i<y_j\) they are
\[
              H_{ij}-U_j=p_i-x_i-y_i+2y_j,\qquad
              H_{ij}-V_j=p_i-x_i-y_i+2x_j .
\]
Use only the h partners on the one side given by the rank argument. In either crossing direction all h values are distinct, because both coordinates of the different partners are distinct on their respective rails. Thus up to translation an ordinary sum of sets of cardinalities at least h lies in \(K-K\). The inequality \(|A+B|\ge|A|+|B|-1\) for nonempty finite integer sets gives
\[
                     \sum(h-1)\le q=|K-K|-1 .
\]
For \(h\ge2\) we have \(8h+2\le18(h-1)\). All dropped matches together number at most \(18q\).

## Remaining matches

Suppose r matches were put aside. In each such list take every other match in P order starting with its first. Rank displacements at most one imply strictly increasing Q order on the selection, as Q ranks cannot tie. Together these lists give an increasing system of size \(a\ge r/2\). Pair its terms consecutively. For each pair use the two-rung detour on P or on Q. The two respective gains sum to twice the sum of the rung prices, so at least one is positive. Assign the pair to one such rail. For a fixed assigned rail the replacements are independent, giving at least one new price per assigned pair by taking successive prefixes. Consequently \(\lfloor a/2\rfloor\le 2(|K|-1)\le q\). Hence \(r\le4q+2\). With at least one rung we have \(|K|\ge2\) by exchanging tails across that rung in the two directions and comparing with the two original paths. Thus \(q\ge2\), and \(r\le5q\). This proves (1).

## What this buys at a cut

At any two-rail step of [the width proof](exterior_width.md), vertex Menger off the two terminals gives a separator of the two open rails of order at most \(23(|K-K|-1)\) for the actual current terminal spectrum. In particular k distinct terminal lengths bound the order by \(23k(k-1)\). This complements the [shortfall bound](rung_budget.md) and works even if the rungs themselves have no price flexibility.

The left side of (1) is an unsigned linkage count. The right side is an additive measurement of ordinary path prices. There is no claim that removing the separator **reduces** this measurement in proportion to its size. In a series of independent networks the difference sets do add. A nested application of cuts needs a separate payment argument or an independent source of price choices. A long arithmetic progression of differences alone does not prove a dyadic simple cycle.

Written proof. A [finite check](check_rung_differences.py) tests the identities and actual terminal paths, with [saved output](check_rung_differences.txt). No Lean verification.

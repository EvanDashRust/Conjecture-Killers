# Two-rail separators with arbitrary rung orders

Use exactly the hypotheses, cleaning and two types of disjoint
ears of [the paired separator](paired_rails.md), including the
ordinary maximum b for both through matchings. The bound in
that proof improves to

    O_Δ((1+b/L)^(7/3)).

As before the cleaning is common to all the cut tests.
Take R as in [the single-rail improvement](ordered_separator.md).
Among R disjoint rungs of length at least L between disjoint
paths in any order, the [permutation theorem](permutation_rungs.md)
gives a path along either specified rail between its ends
using more than 2b/L whole rungs. In particular it exceeds 2b.

## Cross ears

Use **all** n disjoint cross ears as rungs. Give the A tips
and B tips their respective ranks, interpolating on each rail
and extending constantly to its ends. The two ranks of a rung
can differ arbitrarily.

Consider any additional path from a rung interior to a site
of A, meeting the ladder just at its ends, in the original
graph. Its landing is within 2R of the rung's A rank. If not,
use the partial rung from A and this path to jump over an
interval of A with ≥R other rung tips strictly inside. Keep
the two remaining tails of A. In the other passage use the
permutation theorem along the **whole of B**, with just those
rungs and the open A interval. This gives two disjoint passages
of the original matching exceeding b. The same argument works
on B. For a path joining two different rung interiors, use
a partial rung at each end instead. Thus in that case **both**
rank distances are at most 2R.

Follow [the two cases for a local return](paired_rails.md#cross-ears).
An interior connection between rungs gives a return of length
at least L on one rail, within 2R of the corresponding rank.
An isolated component has all its contacts within 2R on their
respective rails by the landing bound. The original midpoint
fan and fixed-tip distance give a return there of length at
least ⌊L/2⌋. The tips in either case are distinct and the
interior is off both rails.

Select returns greedily at index distances greater than 10R
in **each** order, excluding O(R) candidates per choice since
each order has distinct ranks. The replaced intervals are
disjoint on each rail. The interiors are disjoint too. Any
intersection between the joining paths off the ladder would
connect two of the rung interiors across the forbidden distance.
Isolated rung components cannot interfere. The two through
passages obtained by simultaneous replacements show there are
at most b/⌊L/2⌋ choices, proving the bound.

## Ears between separated portions of A

In F−B use both portions extended to the outer ends of A and
oriented from them. With all the given rungs, the
[ordered separator proof](ordered_separator.md) works up to
its use of midpoint fans. In particular with ranks i and π(i)
one has |i−π(i)|≤R. Additional connections in F−B have span
at most 20R since cycles there meeting A twice have length ≤2b.

The extra exceptions are isolated rung components with an edge
to B. These are off the portions in F−B and contain no other
rung interior. Omit the one possible such component meeting
the middle of A. From each take a link from the rung interior
to B, otherwise missing both B and the ladder. At most Δ links
use a given B site.

Two such indices i<j with distinct B sites satisfy j−i≤10R.
Otherwise send the outer A ends to B via these rungs and links,
using the two outer B tails. The earlier B tip must go to
the right end of A and the later one to the left. Thus one
A portion stops at rung i and the other goes to j. On the
latter use the permutation theorem from its outer end to the
tip of j with rungs i+3R through i+4R−1. Their tips are strictly
between the corresponding i and j tips on **both** portions,
so on the former portion use just its open interval between
i and j. This gives a crossed through pairing exceeding b.

Compare to the least exceptional index and charge repeated
B sites, leaving O(R+Δ) exceptions. On all other indices the
[long local returns](ordered_separator.md#long-local-returns)
work unchanged. Indeed in an isolated component with no B
incidence the original fan must hit the portions of A before
it can hit B. When two rung interiors are connected off the
portions no fan was needed. Withholding the O(R) end indices
and packing returns on the outer cycle therefore gives
O(R(1+b/L)) other indices. This proves the bound.

The conversion to separators uses the same truncation and
vertex Menger argument as in the paired separator.

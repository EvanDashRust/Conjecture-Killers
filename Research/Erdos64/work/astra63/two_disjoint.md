# The two disjoint steps reduction

Work in the disjoint-mark case of the
[smallest critical graph](smallest_critical.md), with distance
\(d\ge8\) and terminal maximum \(2d+1\). Suppose a maximal
chain has two disjoint steps. By
[the terminal assignment](critical_chain.md) both ends have
two marks. By [the region bound](critical_center.md#consequence-for-all-regions)
there are no other regions.

**Claim.** Both disjoint steps give \(O'=1\) from their
respective terminals and have the data in the
[positive prefix lemma](disjoint_positive.md). Thus there
is no nonbare arm or moving rail anywhere in the chain.

## The two terminal comparisons

At each disjoint interval \(X\) use the
[disjoint transport gain](narrow_interior.md) \(O'\ge I+1\).
This holds in the smallest critical graph. The proof uses only
the two-contact minimum and spread comparisons and the
three-contact bounds, all available here. A prefix reaching
\(X\) from the other disjoint interval has \(I\ge0\), by
[first-region positivity](critical_chain.md) and transport.
Thus on the approach to \(X\) from its own terminal we have
\(I\le1\) by joining. The [prefix lemma](critical_one_active.md#prefix-lemma)
gives \(H_0\ge-2\) there, with equality only for the listed
bare patterns by the [terminal list](critical_one_disjoint.md#approaches-to-the-interval)
or its proof. On the other approach every estimate after
the previous disjoint interval, measured by \(O\) after
steps or \(I\) after gaps, is at most two by joining with
the positive or zero estimate from \(X\).

With \(A,G\) as in the [matching proof](small_matching.md)
and \(H_L,H_R\) the incoming clean sums at \(X\), we have
\[
                 2\ge H_L+H_R+G-2A.                       \tag{1}
\]
Indeed the two clean long approaches at either side can be
extended separately along the unrestricted longest matching,
whereas the two short matching comparisons give
\(2d\le Z_L+Z_R+A\).

## Excluding the exceptional zero

Suppose one of the disjoint steps produces \(O=0\) when taken
from its own terminal. By the
[exceptional prefix description](critical_chain.md#the-exceptional-prefix)
this side realizes paths of every length from two through
seven across its output pair and has
\((f_i,F_i,U_i)=(3,5,7)\). An immediate rung is impossible
by square exclusion for a unit edge and by \(H_0+11>2\)
for a longer rung. If the other disjoint step follows with
no move, use the deletion in that proof.

Consider the first gap after the exceptional prefix. If a single
rail moves with minimum \(m\), maximum \(B=2m-1+\sigma\),
the new clean minima are at most \(3+m,3\) and maxima
at least \(5+B,7\). Thus \(H_0\ge\sigma-1\). If both rails
move we have \(H_0\ge\sum\sigma\) from the maxima \(7+B_i\).
Both inequalities also follow from the
[clean sums at a gap](critical_center.md#clean-sums-at-a-gap).
The new \(I\le2\) implies \(H_0\le1\). In particular a
following rung could only be unit.

For one bare move a unit rung is impossible by the available
exterior length three. All paths between the corresponding
ports inside the next disjoint interval have length at least
six by the exterior lengths three through eight. Each
complementary chart traversal includes such a path. The
remaining legs, one from each traversal, form a proper
matching, so
\[
                     G\ge12+A,\qquad G\ge3A,
                     \qquad G-2A\ge6.
\]
Now (1) gives \(2\ge-1-2+6\), impossible.

For two bare moves the exterior lengths include seven, so no
unit rung is possible either. With any nonbare move there can
be just one, of surplus at most two and minimum \(m\ge8\)
by spread nine. A unit rung followed by a further gap is
impossible by the [balance test](critical_rungs.md#balance-at-either-end).
Indeed take \(x=m+3\) and \(y=3\) or \(4\) according as
the other rail stays or moves. The long choices above are
at least \(2x-1,2y-1\) and \(x-y\ge5\), whereas after any
further gap the clean sum is at most one.

Thus in all remaining cases the next disjoint step follows
with that same pair, possibly with a unit rung, and the
incoming clean sum from the exception is at least zero.
Since \(G-2A\ge4\), (1) forces \(G-2A=4\) and the
opposite terminal approach has clean sum minus two.
That approach consists of the bare patterns. The matching
classification now forces the other interval itself to be
the exceptional prefix. Indeed the two bare moves supply a
forbidden length four opposite an internal length four.
With zero or one move the exterior length two forces the
\(a,b\) side of the hexagon \(a,c,u,b,v,d,a\) with chord
\(uv\). The unrestricted matching comparison in (1) also
forces equality in the short bound
\(2d=Z_L+Z_R+A\). Thus if \(f_a=1\), the two clean minima
at \(c,d\), at most two each via \(a\), would have sum at
most four, strictly below the incoming short sum plus \(A\)
of at least five. Combining these shorter routes with the
opposite approaches contradicts the short equality. Therefore
\(f_a=2\) and this is the exceptional prefix as claimed.

But the two exceptional prefixes have minima three at both
ends of the single intervening gap. At least one rail is
stationary or bare, so \(d\le7\). This excludes a zero.

Both first regions now give at least one. The joining budget
forces equality and permits no positive moving surplus between
them. Apply [the local lemma](disjoint_positive.md) on both
sides to finish the claim.

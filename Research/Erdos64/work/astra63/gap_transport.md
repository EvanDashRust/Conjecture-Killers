# Transport with missing lengths below the maximum

Suppose a terminal graph of shortest and longest lengths
\(d,b\) has no length \(b-r\) for \(r\in\{1,2,3,5,6\}\).
The following strengthens the [separator budget](core_budget.md)
without any bound on \(b-2d\). It applies to the disjoint-mark
cores of the [serial](fork_blocks.md) and
[single-block](repeat_gap.md) cases of the repeating arm.

For a nonempty finite set \(L\) of lengths, write
\[
 E=\{0,4\}\cup\{7,8,\ldots\},\qquad
 h(L)=\min\{a\in\mathbb Z:a-L\subset E\},\qquad
 M_\lambda(L)=(1-\lambda)\max L+\lambda h(L)
\]
for \(0\le\lambda\le1\). The increment \(h(L)-\max L\)
is seven if there is a deficit one or two from the maximum,
four if neither occurs but one of three, five, six occurs,
and zero otherwise. Indeed only zero, four and seven need
be tested above the maximum.

For all prefix families from the left use \(M_\lambda\)
in place of the longest length for both clean \(F_i\) and
unrestricted \(U_i\). For suffix families from the right
use \(M_{1-\lambda}\). Keep the true clean minima \(f_i\)
and \(Z=f_1+f_2\). These new numbers need not be attained,
or even integral. They have three properties.

1. They are monotone under inclusion, since both extrema
   in the formula are. In particular \(U_i\ge F_i\).
2. If every path of a family can be extended by a fixed
   compatible route of length \(l\), the new number for the
   enlarged family is at least the old number plus \(l\),
   by translation and inclusion.
3. If all combinations from two opposite families \(L,R\)
   concatenate to simple terminal paths, then
   \(h(L)+\max R\le b\) and \(\max L+h(R)\le b\).
   Hence \(M_\lambda(L)+M_{1-\lambda}(R)\le b\).

Define
\[
 H_0=F_1+F_2-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad \Psi=U_1+U_2-2Z,\quad
 I=\max(\Phi,H_0+1),\quad O=\min(\Phi,\Psi-1).
\]
With disjoint two-element mark sets, a 2-connected core and an
interior separating pair, take any maximal separator chain
as in the budget. Require the ordinary two-contact bound
\(B\ge 2D-1\) on every private piece with maximum \(B\)
and minimum \(D\) used there, including all such pieces
inside the three-contact proof. Require ordinary interior degrees,
simplicity and exclusion of squares and octagons.
For the fork blocks this bound follows from the
[two-edge margin](detour_margin.md) on each nonbridge
block of each piece, since these have order below \(N\).
The three-contact estimates in the budget use minimality
only for their own two-contact pieces.

**Theorem.** At any pair separating the two parts, with pair
resources assigned to one side, \(I_L+O_R\le2(b-2d)\)
and likewise after reflection. Moreover, writing \(O_L,O_R\)
for the values just after the first listed step from
either end, one has
\[
                 O_L+O_R+\Lambda\le2(b-2d),
\]
where \(\Lambda\) sums the ordinary rail surpluses
between the two steps.

## Verification

At a common pair use property 3 at each site, first with
the unrestricted family on the left and clean family
on the right, then in the opposite order. Every concatenation
is simple because only the pair is shared and one path
avoids the other site. Taking the largest unrestricted
value on each side gives \(\Phi_L+\Phi_R\le2b-2(Z_L+Z_R)\).
Taking both clean values on the left gives the same bound
for \(H_{0,L}+\Psi_R\). The two clean shortest joins give
\(Z_L+Z_R\ge2d\), proving the first assertion.

The [rail proof](paid_rails.md) only extends an entire
family by a fixed rail path, or retains an unrestricted
family as clean at a fresh opposite site. Thus property 2
gives all its inequalities and \(I'\ge O+\sum\sigma\)
for the actual rail surpluses. A rung of length \(h\ge1\)
preserves clean data and gives \(U'_i\ge F_j+h\)
at the opposite site as well as \(U'_i\ge U_i\).
In particular \(\max U'\ge\max F+1\) and
\(\min U'\ge\min F+1\), so \(O'\ge I\).

For the other steps use the explicit four comparisons
\[
 \Phi'\ge\Phi,\qquad\Phi'\ge H_0+2,\qquad
 \Psi'\ge\Phi+2,\qquad\Psi'\ge H_0+3.
\]
In an [active overlap](active_overlap.md#consequence-for-transport)
the displayed extension inequalities there apply verbatim
by property 2. The second bound uses
\(N+\min(B,P)\ge 2D+2\) with the two clean families,
and the fourth uses \(M+N\ge 2D+4\).
In a disjoint interval the
[matching argument](transition.md) with the
[2-connected alternative](unprotected_matching.md)
uses a proper path after an unrestricted family or any
crossing after a clean family. This gives the first bound.
The [prescribed-input comparison](unprotected_plus_two.md)
in reverse and forward order gives the next two, respectively,
as in the [step calculation](core_budget.md#the-cost-of-one-step).
For the last bound extend the two incoming clean families
by the two complementary chart traversals. If the two sums
of proper minima are \(p,q\), the added lengths total at
least \(p+2q\) in some labeling. This is at least
\(2\min(p,q)+3\), since \(p=q=2\) would give a square.
The true short sum grows by at most \(\min(p,q)\).

These four inequalities imply \(O'\ge I\) also for
nonintegral values. The two extreme steps are distinct
by the interior pair and the
[chain geometry](core_budget.md#the-steps-and-the-numbers).
Compose from the left, using the empty gap \(I\ge O\)
as needed, and join just before the last step. This proves
the theorem. In particular when \(b\le2d+4\) and
\(\lambda=1/2\), **at least one end has \(O\le4\)**.

# Two one-sided estimates at the exit of a first interval

Use a physical first interval as in the
[weighted end proof](weighted_first.md), in the
[smallest critical graph](smallest_critical.md).
Call the exits \(x,w\), use the clean minima \(f_i\),
clean maxima \(F_i\), unrestricted maxima \(U_i\), and
write \(Z=f_x+f_w\). We do not assume any ordering of
the two clean maxima.

**Theorem.** If \(\max U+F_x\le2Z+1\), then
\[
           \alpha=f_w-f_x\le3,\qquad
           U_w+F_x\ge2Z-\alpha-2 .                         \tag{1}
\]
This applies in each of the following settings.

1. The left inputs are the actual marks, of any cardinality
   at least two. A bare arm has minimum one, surplus zero,
   and a nonbare arm has positive surplus.
2. The interval is a disjoint step starting at a pair.
   The incoming clean maxima sum to at least twice the
   incoming short sum minus one. Here \(\alpha\le2\).
3. The interval is a disjoint step after the bare configurations
   in [the first-region alternatives](critical_general.md#reaching-a-first-region).
   The two incoming clean length pairs (minimum, maximum)
   are \((1,1),(1,1)\), or \((1,2),(2,2)\), or
   \((2,3),(2,3)\), in either order.

In the pair cases omit resources of the two pairs themselves
from the interval. Input data include any prefix resources
that are used. The chart and deletion hypotheses for the
interval follow from [the interval proof](disjoint_core.md#the-intervals).
In particular after deleting one site each component sees
both surviving sides. Indeed a component must meet some side by cap
connectivity. If it meets only one side, delete also any
remaining site of that side outside the component. There
is at most one, so this gives a forbidden separator.

## Crossings with one incoming clean path

Use \(a_i\) for the minimum of an arm or the incoming
clean minimum to port \(i\). Write its maximum, or its
incoming clean maximum, as \(2a_i-1+\sigma_i\).
In a pair prefix the two incoming paths need not have
disjoint interiors. Each comparison below uses only one.
Every chosen crossing from a port can follow that port's
clean incoming path even if it then visits the other input.
For actual arms the disjoint interiors give the same rule.

As in the [weighted comparison](weighted_first.md#the-clean-maximum-and-the-opposite-traversals)
write
\[
 \begin{gathered}
   B=F_x-f_x+1,\quad r_i=B-a_i,\quad t_i=r_i-\sigma_i,\\
   z_i=f_x-a_i,\qquad p_i=f_w-a_i .
 \end{gathered}
\]
All \(x,i\) paths in the interval avoiding \(w\) have
lengths in \([z_i,z_i+t_i]\). They exist, so \(t_i\ge0\).
Write \(S_i\) for their maximum. All \(w,i\) paths avoiding
\(x\) cost at least \(p_i\).

For distinct inputs \(c,d\), put
\[
           C_d=2r_d-r_c+\sigma_c,\qquad
           C_c=2r_c-r_d+\sigma_d.
\]
A simple traversal in order \(x,d,w,c\), with total excess
\(e\) over \(z_d,p_d,p_c\), gives
\[
             C_d+e\le3,\qquad
             S_d\le z_c+3-\sigma_c-\sigma_d-e.             \tag{2}
\]
Indeed use the long input at \(c\) for \(U_x\), then use
the definition of \(B\) or the bound
\(F_x\ge2a_d-1+\sigma_d+S_d\). The reverse comparison
for a traversal \(w,c,x,d\) of excess \(e'\) over
\(p_c,z_c,z_d\) gives
\[
 \begin{aligned}
     C_c+e'-\alpha-2&\le U_w+F_x-2Z\le1,\\
     S_c&\le p_d+3-\sigma_c-\sigma_d-e'.                   \tag{3}
 \end{aligned}
\]
All excesses are nonnegative. The [fixed charts](fixed_chart.md)
give both orders with the same two inputs, upon naming them.

## The second bound and the general pair case

For those two chart inputs, it suffices to prove \(C_c\ge0\)
for the second bound in (1).

For actual arms, \(r_i\ge\sigma_i\ge0\).
If \(r_c\ge1\), (2) gives \(r_d\le(r_c+3)/2\le2r_c\).
If \(r_c=0\), the arm must be bare, so \(B=1\) and
\(r_d=0\). This also proves the bound for the equal data
in case 3, since there \(r_c=r_d\ge0\).
In the unequal data of case 3 the two \((r_i,\sigma_i)\)
are \((l,1),(l-1,-1)\), with \(l=B-1\ge1\) by \(t_i\ge0\).
The coefficients are \(l,l-1\), both nonnegative.

For case 2 write \(H_0\) for the incoming clean sum minus
twice the incoming short sum, and \(A\) for the smaller
proper minimum matching sum of the interval. The reversed
[prescribed-input bound](unprotected_plus_two.md) at \(x\)
gives
\[
                1\ge \max U+F_x-2Z\ge H_0+2\ge1 .
\]
Indeed the path to \(x\) avoiding \(w\) and the unrestricted
crossing to one of the exits use different input sites.
Each can follow its own clean prefix. Their length sum
inside the interval is at least \(2A+2\), and the short
sum increases by at most \(A\). Thus the local inequality
is an equality, and \(H_0=-1\). In particular
\(\sigma_c+\sigma_d=1\). Since
\[
                   C_c+C_d=t_c+t_d+2 ,
\]
we have \(C_c\ge0\) by \(C_d\le3\) whenever either
\(t_i\) is positive. Otherwise \(C_d=2\sigma_d\) is even
and at most two, giving the same result.

The [equality classification](input_equality.md) gives
a six-site interval in case 2. Thus each proper minimum
is at most three, since a proper route has at most two
internal sites. Use the shorter incoming minimum then a
proper route to reach \(w\). Every route to \(x\) must
reach its first input cleanly and spend at least one more
edge. Hence \(\alpha\le2\), proving both claims for case 2.

## Direct contacts for the remaining cases

In cases 1 and 3 trim the graph after deleting \(w\) as in
[the branch construction](weighted_first.md#branches-after-removing-the-other-exit),
retaining \(x\) and all inputs. Write \(H\) for this
trimmed graph. A contact to \(w\) has lengths \(k,T\)
with \(T\ge2k-1\), and a nonedge contact has
\(T-k\ge9\) by the [spread bound](disjoint_core.md#a-strict-spread-threshold).
If all traversals of a given order with fixed labels have
\(e<9\), both contacts in each such traversal are edges.
Varying one nonedge transit alone would give another
traversal of that same order with excess at least nine,
since its interior is private.

If an edge \(hw\) is available with \(h\ne x\), and
an \(x,i\) path in \(H\) through \(h\) exists, then
\[
                        \alpha\le t_i .                     \tag{4}
\]
Indeed its portion from \(h\) to \(i\) can follow \(wh\).
The original path has at least one edge before \(h\),
so \(p_i\le S_i\le z_i+t_i\). This permits \(h=i\).

**Two leaf interiors away from \(x\).** Choose marks
\(c,d\) in two such interiors. By the
[two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit)
both orders \(x,d,w,c\) and \(x,c,w,d\) are possible
with contacts in the respective interiors. For nonnegative
surpluses, applying (2) twice gives \(r_c,r_d\le3\).
Thus \(t_i\le3\) and every traversal in either order
has excess at most six by (2). For the unequal menus of case 3 both coefficients
are at most three so \(l\le3\), both \(t_i\le3\),
and (2) bounds all excesses by three. In either case use a
direct contact within one of the leaf interiors. The
required path through it to that leaf's mark is given by
a two-fan or the bridge case. Now (4) proves the result.

**The exit in one leaf.** With multiple blocks and no
two such leaves, use [the exit-leaf construction](weighted_first.md#the-chosen-exit-inside-a-leaf).
There is a traversal \(x,d,w,c\) with \(d\) in the
leaf containing \(x\) and \(c\) in the other leaf,
whose last channel uses a contact there. Let \(v\) be
the latter leaf's junction and \(t\ge2\) the maximum
length from \(x\) to \(v\) in \(H\).
For any contact in that leaf interior, use the two local
orders from the exit-leaf proof, now with (3), to obtain
\[
 t+1+p_c-k\le S_c\le p_d+3-\sigma_c-\sigma_d-(T-k).
\]
Therefore \(r_d-r_c\ge t-3+\sigma_c+\sigma_d\).
For nonnegative surpluses use (2) to get
\[
                     r_c\le5-3\sigma_c-2\sigma_d .
\]
This gives \(r_c\le3\) unless both surpluses vanish.
Then the minima are equal in the cases being considered
and (2) gives \(r_c=r_d\le3\) anyway. All traversals
with these labels in this order have excess at most six
by (2). For unequal menus in case 3,
the coefficient \(C_d\) is exactly \(t_c\), so
\(t_c\le3\) and every such excess is at most three. Thus
the last contact in the chosen traversal is direct, and (4) in that leaf
proves the result.

**One block.** Take the two selected charts. Since
\(H\) contains \(x,c,d\), it is a nonbridge. A two-fan
gives an \(x,d\) path through \(c\), so
\(S_d\ge z_c+1\). Equation (2) forces \(e\le2\)
for every traversal of order \(x,d,w,c\) with these labels,
since the surplus sum is nonnegative even in case 3.
Thus the chart at \(w\) has a direct contact off
\(x\), and the fan in \(H\) gives (4) for both marks.

In the unequal menus of case 3, \(C_d=t_c\le3\)
suffices. With nonnegative surpluses combine (3) with
\(\alpha\le r_d-\sigma_d\). This gives
\(r_c\le r_d+1-\sigma_d\) by integrality. Then
(2) gives \(r_d\le4-\sigma_c-\sigma_d\), at most
three unless both surpluses vanish. In that event
\(r_c=r_d\le3\) directly by (2). Applying (4) at
\(d\) gives \(\alpha\le3\) and finishes the proof.

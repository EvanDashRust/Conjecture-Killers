# A single disjoint interval cannot be the sole region

Take the disjoint-mark case of the [smallest critical graph](smallest_critical.md).
Write \(D\ge8\) for the terminal distance and \(2D+1\)
for the terminal maximum. Use any maximal chain from the
[budget](core_budget.md). Suppose the only region is a disjoint
interval \(X\). Then both ends have two marks.

## Approaches to the interval

Take all rungs and gaps from each side up to but excluding
\(X\). At either input write \(f_i,F_i\) for the shortest
and longest clean approaches, \(Z=f_1+f_2\),
\(\delta_i=F_i-2f_i\), \(H_0=\delta_1+\delta_2\).
The initial \(I\) is at least the sum of the arm surpluses
minus one. Rungs preserve the estimate and gaps add their
moving rail surpluses. The [strict interval gain](narrow_interior.md)
and joining give \(I_L+I_R\le1\) at the interval. Hence
on either approach the estimates before and after steps are
at most two, and the total arm and rail surplus on that side
is at most three. In particular \(H_0\le1\) at every input.
Each nonbare moving rail or arm has minimum \(m\ge10-\sigma\ge7\)
by spread nine and maximum \(2m-1+\sigma\), with \(\sigma\ge1\).

All rungs are unit. In fact before a first long rung there
are at most three gaps with a nonbare move. Between unit
rungs two consecutive entirely bare gaps are impossible by
[the square test](critical_rungs.md#the-budget-and-the-rungs),
so at most four such gaps precede the last gap into the long
rung. A single move loses at most \(1-\sigma\) in \(H_0\).
Two moves give \(H'_0\ge H_0+\sum\sigma\) by using each
clean long path, crossing the unit rung and then taking the
opposite rail, while the short paths need not cross. Thus
\(H_0\ge-2-5=-7\), inconsistent with adding at least eleven
at the long rung.

Here is the complete list needed at the interval. Always
\(H_0\ge-2\) and each \(\delta_i\ge-2\).

1. Two bare arms with possibly a rung and then up to one bare
   edge on each rail. Both \(f_i\le2\) and \(H_0=-2\).
2. One site \(i\) with \(f_i-f_j\ge6\) and \(\delta_i\ge-1\).
3. \(H_0\ge0\). If \(H_0=0\), both \(\delta_i=0\).
   In this equality case the approaches are two nonbare arms,
   or the terminal triangle followed by two nonbare rails,
   in each case with surplus one on each nonbare piece.
   Either pattern can also be followed by a unit rung and
   two bare moves.

To check the list, initial mixed arms have one minimum at
least seven and the other one. They cannot move further by
[the balance test](critical_rungs.md#balance-at-either-end),
since movement requires an initial rung. If the initial arms
are both bare, any movement starts after the terminal triangle.
For the first gap with one rail moving, the new short lengths
are \(1+m,1\) and the clean maxima are \(1+B,2\), where
\(B\) is the moving maximum. With both moving the data are
\(1+m_i,2+B_i\) at each new site by the two routes through
the triangle. An entirely bare gap cannot lead to another
rung, by the square through the terminal or through the two
moves. Exactly one nonbare move gives case 2 and prevents
a further gap by the same balance test. Rungs themselves
leave clean data unchanged.

It remains to start with two nonbare arms or the triangle and
two nonbare rails. Here both \(F_i\ge2f_i\). Whenever these
two inequalities hold at a rung, a single moving rail before
the next rung or the interval is impossible. Its stationary
mate has two edges ahead, either the next rung and a further
incidence towards the terminal, or two edges in the interval
by a doubled chart. Thus the [rung deletion](critical_one_active.md#a-deletion-at-a-rung)
applies at the moving site. The same deletion excludes a
rung leading directly into the interval with no move.

With two moving rails the clean sum cannot decrease. If the
incoming minima are equal, extension across the rung gives
both \(\delta'_i\ge0\). If they differ, at the successor of
the smaller one we get \(\delta'_i\ge2+\sigma_i\) by crossing
from the larger. At the other successor the straight path
gives \(\delta'_j\ge-1+\sigma_j\). Thus \(H'_0\ge1+\sum\sigma\),
forcing two bare moves, with no further rung by square
exclusion. This proves the list by iteration, since retaining
\(H_0=0\) permits only double bare moves, again with no
further rung.

## Short charts

Use the notation \(A,G,p,q,m_{ij}\) of the
[matching classification](small_matching.md). With
\(\theta=Z_L+Z_R+A-2D\ge0\) the terminal comparison gives
\[
         2\ge H_L+H_R+G-2A+2\theta .
\]
Here \(H_L,H_R\) denote the two clean sums. For the short
bound take a minimum matching with clean short approaches.
For the long bound take the two unrestricted paths in a
maximum matching separately, each with clean long approaches.
Each concatenation is simple. Hence \(p,q\le G-2A\le6\)
by complementary charts. In particular \(m_{ij}\le5\).

Case 2 cannot occur. Label its longer site \(a\), the shorter
\(b\), with chart order \(a,d,b,c\). Compare this traversal
with clean long approaches at \(a,c\) against a proper short
crossing from \(b\) to \(c\) with clean short approaches.
Then
\[
 12\le 2(f_a-f_b)
 \le 1-\delta_a-\delta_c+m_{bc}-m_{ad}-m_{bd}
 \le 1+1+2+5-1-1=7 .
\]
Two sides of case 1 would give \(2D\le4+4+6\), impossible.
Consequently \(G-2A\le4\). The classification gives equality,
with one side of case 1 and the other of case 3 with \(H_0=0\).

## The equality interval

Call case 1 the short side. With zero, one, or two bare moves
it supplies respectively length two, lengths two and three,
or lengths three and four between its sites. Each pair in
each classification graph has an internal path of length
four. Thus two moves give an octagon. In the two triangles
both pairs have length two as well, giving a square.
In the hexagon the pair \(c,d\) also has length two.
So the short side is \(a,b\) of the hexagon.

From either \(i=c,d\) there are paths of length five to
both \(a,b\), directly by inspection of the hexagon and its
chord. There is also an edge to \(a\). If \(f_a=1\) we
obtain \(2f_i+6\le 2D+1\) but \(D\le f_i+2\).
Thus the short side has the triangle \(s,u',b\) and
the edge \(u'a\). Its two clean maxima are two and
\(f_a=2\), so
\[
                      2f_i+7\le2D+1\le2f_i+7 .
\]
Both long-side minima are equal. Moreover the part
consisting of this short side and the interval realizes
every length two through seven between \(c,d\) by
[the explicit paths](critical_chain.md#the-exceptional-prefix).
Thus the optional two bare moves after a unit rung on
the long side are impossible, since they supply length
three opposite length five.

## Two private pieces

The long side now uses two nonbare pieces of equal minimum
\(m\ge9\) and maximum \(2m\). They are either two arms, or
two rails preceded by a terminal triangle. The physical
offsets for closing any pair of their lengths into a cycle
are respectively all of \([2,7]\) or all of \([3,9]\).
In the second case use also the edge or two-edge path in the
terminal triangle. These paths are on disjoint sides, and
each private piece is traversed just once.

Let \(P\) be the first dyadic strictly above \(m\).
When \(P-m=1\) use both maxima and offset four to reach
\(4P\). At difference two or three use both minima and
offset four or six to reach \(2P\). Otherwise the
[shifted comparison](core_detour.md#two-arms-on-the-same-side)
supplies \(P-1\) or \(P-2\) in either piece, as
\(m+1>P/2\) and \(2m+2<2P\). This suffices for two arms.

For the rails use the shifted comparison on one rail and
the following larger shift on the other. Its two leaf ends
are compulsory by [surplus one](smallest_critical.md#the-underlying-graph).
Remove those leaves, and join the exposed ends by one edge
each to sites 1 and 2 respectively of a fresh copy of
[Seven A](../reviewer/three_pole_networks.md). For clarity,
use a pentagon \(0,5,3,4,6,0\) with 1 joined to 3 and 5,
and 2 to 4 and 6. This graph has no square, as any cycle
besides a triangle follows the pentagon with possible
two-edge substitutions. Paths from 1 to 2 have length
between three and six by distance and order.

Only 0 can now be bivalent. Attach a fresh triangle there
with its two new sites as terminals. The order has increased
by seven over a single rail, less than the available space
since the opposite rail alone has a path of length \(2m\)
and is disjoint. By minimality of the least narrow graph
\(H\), a dyadic cycle is forced, as the new terminals have
distance one and maximum two. It must use both joins.
The joins account for the two deleted leaf edges, so the
rail supplies \(P-j\) for some \(3\le j\le6\), since
\(m+3>P/2\) and \(2m+6<2P\). Pairing with the other
shifted choice needs a closing offset from four to eight.
All are available. This gives a physical dyadic cycle and
finishes the exclusion.

# Ordinary transport from a short prefix

Let the ambient graph be finite, simple, 2-connected and
dyadic-free, of order at most the [one-defect minimum](detour_margin.md).
Its two terminals have degree two and all other degrees are
at least three. Use the disjoint-mark separator chain of [the budget](core_budget.md)
with all ordinary degree, order and two-contact hypotheses of
[the ordinary chart](bare_ordinary_chart.md). Let the terminal
distance and maximum be \(d,2d+2\). Use the **ordinary**
\(H_0,\Phi,\Psi,I,O\) of [transport](gap_transport.md),
with no missing length. In particular the total budget is four,
and any private rail of minimum \(m\) has maximum
\(B=2m-1+\sigma\), where \(\sigma\ge1\) unless it is an edge.
For a nonedge \(B\ge14\).

We consider these prefixes, including the left terminal \(s\),
up to a pair \(x,w\), omitting resources at that pair. Masks
use the [one-spare numbering](spare.md). Rows A and B are from
[the bare chart](bare_ordinary_chart.md), C and D from the
[triangle and one move](rung_predecessor.md#the-short-prefix-obstruction).
Exchange symmetric labels as necessary. Write \(f,F,U\) in
exit order, and \(L\) for the set of simple \(x,w\) lengths
inside the prefix. The intervals contain all integers.

| Row | Mask | \(s\) | \(x,w\) | \(f\) | \(F\) | \(U\) | \(H_0\) | \(\Phi,\Psi\) | \(L\) |
|---|---|---|---|---|---|---|---|---|---|
| A | 380208 | 0 | 1,2 | 2,2 | 4,4 | 6,6 | 0 | 2,4 | 2–6 |
| B | 91311172 | 1 | 0,2 | 3,2 | 5,6 | 7,7 | 1 | 2,4 | 3–7 |
| C | 48641120 | 2 | 0,1 | 2,2 | 6,6 | 7,7 | 4 | 5,6 | 2–7 |
| D | 91311172 | 0 | 1,2 | 3,3 | 5,5 | 7,7 | −2 | 0,2 | 2–7 |
| E | [moving triangle](ordinary_triangle.md#a-weak-active-step-after-two-bare-moves) | — | \(z,w\) | 3,2 | 5,5 | 6,6 | 0 | 1,2 | 2–6 |

For A–D the columns follow also by the simple-path recursion in
[the short-prefix table](bare_one_four.md#the-short-prefixes)
with no forbidden site for \(L,U\) and the other exit forbidden
for \(f,F\). For E the cited construction gives these values.
In all five rows the unrestricted minima at each site are
the displayed clean minima, and \(O\ge0\).

**Conclusions.**

1. Two such prefixes from opposite ends with distinct last
   listed steps are impossible, including the weak pairs D–D,
   D–E, E–E.
2. Suppose instead the opposite side supplies a distinct
   active or disjoint step \(Q\), in the remaining chain,
   with \(O_R\ge2\) after \(Q\) from that side. It suffices
   here to assume that the clean sum \(H_R\) just **before**
   \(Q\) from that side is at least \(-2\), with this extra
   condition when it is negative. Either the incoming side
   has a path of length two through six between its two
   sites, or \(H_R=-1\) and the two clean minima are unequal.
   Under these conditions none of A–E is possible. In
   particular this covers the [nonbare equality graphs](input_equality.md)
   with \(H_R=0\).

The extra conditions in 2 hold automatically for a region
entered with raw terminal arms or with a bare triangle and
one private gap as in [the terminal reduction](ordinary_triangle.md).
For raw arms \(H_R\) is their surplus sum minus two.
For a triangle with one moving rail the minima are \(1+m,1\)
and the clean maxima \(1+B,2\). With both moving the data
are \(1+m_i,2+B_i\). Again \(H_R\) is the surplus sum
minus two. If that sum is one, exactly one nonbare transit
has minimum at least nine by spread, giving unequal minima.
If zero, the raw arms give a two-edge path and the triangle
gives a path of length two to four between the new sites.

These statements concern nonoverlapping prefixes, which may
share their boundary pair. They do not address the same listed
step being counted from both directions.

## Data before the next step

Exclude C at once, since \(O=5\). Between this prefix
and the next listed step allow any [private rail run](paid_rails.md).
Let \(k\) be the number of rails moving, counting each whole
moving rail once, and \(\Sigma\) the sum of their surpluses.
For a moved rail add its minimum to \(f_i\) and its maximum
to \(U_i\). Its new clean maximum extends \(F_i\) if only it
moves, and \(U_i\) if both move. The stationary site now
has clean maximum equal to its old \(U_i\) if one rail moved.
These rules are exact since a private rail is attached only
by its two ends. They give the following new \(H_0\).

| Row | \(H_0\) after private gap |
|---|---|
| A | \(k+\Sigma\) |
| B | \(1+\Sigma\) for no move or only \(x\) moving, \(2+\Sigma\) otherwise |
| D | \(k-2+\Sigma\) |
| E | \(\Sigma\) |

Thus \(H_0\ge-2\), and it is nonnegative if any rail
is nonbare. When all moved rails are bare the available
inter-site lengths are the old \(L\) translated by \(k\).
Consequently an exterior path between the new sites costs
at least
\[
    l=7-k\quad\text{for A,D,E},\qquad l=6-k\quad\text{for B}.
\]
Indeed lengths one through \(l-1\) close to four or eight.
For D the exterior lengths \(l+2,\ldots,l+7\) are also
forbidden by sixteen.

Here and below a prefix is compared to a remaining side
with incoming \(I_R\ge0\) at every cut after a listed step.
This follows by transport from the other prefix or from
\(Q\), while the compared parts are disjoint. We use two
elementary consequences of [the join](gap_transport.md#verification).
First
\[
  H_{0,L}+\Psi_R+2(Z_L+Z_R-2d)\le4,\qquad
  O_L+I_R+2(Z_L+Z_R-2d)\le4.
\]
Second, if the two left clean minima differ by \(g\)
and the right has a path of length \(h\) between the two
sites, then \(Z_L+Z_R-2d\ge g-h\). The right ordinary
distances to its terminal differ by at most \(h\) and
are at most its clean minima. Each can follow the
corresponding left clean path. Equivalently, if the left
has a rung of length \(h\), one may instead use that rung
on the left to shorten the larger left approach when
joining the right clean minima, giving the same gain.

## Every further listed step costs at least three

Here the further step must be strictly before the other
prefix or \(Q\). Each assertion uses the incoming data just
computed after the private run.

**Rung.** A rung of length \(h\) gives \(O'\ge H_0+h\).
A pair component supplies \(h\ge14\). A unit edge is
excluded for bare runs by the exterior bound. With a
nonbare rail and \(H_0\le1\), only D or E is possible.
There is just one nonbare rail and its surplus is at most
two. Its minimum is at least seven by \(B\ge14\), so
the two minima differ by at least five, including a
possible other unit move. The unit rung gives at least
four units of short-sum gain in the join above, impossible.

**Active interval.** Use \(a,w\) for the input, \(z,w\)
for the output and \(D_0\) for the moving distance, to
distinguish it from row D. When \(H_0\ge0\),
[strict active transport](strict_active.md) suffices.
Otherwise we are in row D with \(k\le1\) bare moves.
In the notation of [active transport](fork_active.md),
every simple route from \(z\) through \(a\) to \(w\)
using an internal link has suffix length at least \(l\).
Such a route exists by a fan, so \(N\ge D_0+l\).
The [suffix comparison](fork_active.md#the-suffix-through-the-moving-input)
gives \(N+P\ge2D_0+\min(l,6)\), since if that sum is at
most \(2D_0+6\) the gain is at least the longest such suffix.
Also \(M\ge D_0+2,\ B\ge D_0\) with \(B\) here the
moving maximum. By the [output estimates](fork_active.md#charging-the-output)
these give \(O'\ge H_0+6\).

**Disjoint interval with \(H_0\ge0\).** Use the two matching
sums \(p,q\) of proper distances and \(A_0=\min(p,q)\).
Write \(G\) for the larger matching sum of unrestricted
maxima. The [matching bound](small_matching.md) gives
\(G-2A_0\ge\max(4,p,q)\).
Put \(\delta=Z+A_0-Z'\ge0\). By the matching join and
[reversed prescribed-input bound](unprotected_plus_two.md),
\[
 \Psi'\ge H_0+G-2A_0+2\delta,\qquad
 \Phi'\ge H_0+2+2\delta .
\]
Thus \(O'\le2\) forces \(H_0=\delta=0\) and equality
in the latter bound. In both [equality graphs](input_equality.md)
the two old inputs, called \(c,d\) there, have a return
of length two or three. This violates the exterior bound for
bare moves. With a nonbare rail, \(H_0=0\) forces row D
with one moving rail of surplus one. Its minimum is at
least seven. The minima thus differ by at least seven,
but every proper channel in the equality graphs has length
at most five. Both new sites can be reached strictly more
cheaply from the cheaper input than the other, contradicting
\(\delta=0\).

**Disjoint interval after D with no move.** Replace the
prefix by a temporary source adjacent to both sites,
using the available length two. The [bare estimate](bare_ordinary_chart.md)
applies to this interval with the temporary source.
Restore the original prefix. The short minima increase
by at most two each, while each long estimate increases
by at least four using clean approaches of length five.
Hence \(O'\) is at least the temporary value, which
can be two only for A or B. In these two graphs the
inputs adjacent to the temporary source have a path of
length three after its removal. Use \(5,3,2,6\) in A
or \(5,4,2,6\) in B. This violates \(l=7\).

**Disjoint interval after D with one bare move.** Call
the moving input \(a\) and the other \(b\). The data are
\[
      (f_a,f_b)=(4,3),\qquad (F_a,F_b)=(6,7).
\]
Every interval \(a,b\) path has length at least six.
Through either new site the two proper distances from
\(a,b\) sum to at least six, since joining their paths
and simplifying gives a walk of at least this length.
Thus \(\max(p,q)\ge6\) and \(\Psi'\ge5\).

Suppose \(\Phi'\le2\). Choose output \(u\) minimizing
\(F'\), and write \(v\) for the other, \(f=f'_u,\ r=f'_v\),
\(j=F'_u-f\). The complementary charts give a traversal
\(u,i,v,h\), where \(i,h\) are the two inputs. The
three legs cost at least \(f-f_i,r-f_i,r-f_h\).
Prepend the incoming clean maximum at \(h\) in the reverse
direction. In either ordering
\[
    f+2r-4\le\max U'\le f+2r+2-j .
\]
Thus \(j\le6\) and every such traversal has excess at
most \(6-j\) over its three lower bounds. Proper channels
from \(b\) to \(u\) exist by the charts. Their lengths
are in \([f-3,f+j-7]\) by the two incoming approaches.
Hence \(j\ge4\).

No interval path from \(u\) avoiding \(v\) visits both
inputs. Its length up to the first is at least \(f-4\),
the subsequent leg costs at least six, and a clean maximum
to the other costs at least six. This exceeds \(f+6\).
Thus in the chain of \(a,b\) paths avoiding \(v\), which
contains \(u\) by the complementary chart, the two leaf
interiors miss \(u\). Use the same
[two-leaf construction](fork_disjoint.md#two-leaves-away-from-x)
as in the ordinary chart. Every contact to \(v\) from a
leaf interior occurs on a traversal and is direct since
a nonedge would allow variation by at least nine.
In particular the leaf at \(b\) has spread at most \(j-4\)
from \(b\) to the junction by fixing the proper continuation
to \(u\). Its bivalents other than these two sites see \(v\).
A bridge gives \(bv\), hence \(r\le4\), and a triangle
gives \(r\le5\). By [width three](apex_width_three.md)
the only other possibilities are A,C of that list, with
spread two and \(r\le6\), requiring \(j=6\).

But the two legs at \(v\) cost at least six in total,
giving excess at least \(6-(2r-7)=13-2r\). This exceeds
\(6-j\) both at \(r\le5\) and at \(j=6,\ r\le6\).
This last contradiction completes the three-unit bound.

Consequently, against \(Q\) with \(O_R\ge2\) there
is **no** listed step between the prefix and \(Q\).
Between two prefixes A–E there is at most one, since two
distinct additional steps approached from opposite directions
would already cost six. If the lone step is a rung,
the long-rung exclusion and the unit-rung argument work
from either side with \(H_0\le1\), using \(I_R\ge0\)
from the other prefix. If both values are at least two,
assign the rung to one side. Its \(O\ge3\) then meets
\(I\ge3\) opposite, impossible.

## Directly against an opposite region of output at least two

Take the left data after the intervening private run, if
any. We must have \(I_L\le2\), and \(H_0+\Psi_R\le4\).
Since \(\Psi_R\ge3\), this requires \(H_0\le1\).

For a disjoint \(Q\), in its orientation from the right,
write \(p,q,A_0,G\) as above. The incoming value \(H_R\)
before that step gives
\[
 \max(4,p,q)\le G-2A_0\le \Psi_R-H_R\le4-H_0-H_R.       \tag{1}
\]
An output pair return costs at most \((p+q)/2\) by
joining two proper paths from the same input, using the
cheaper row, then deleting repetitions. For an active
\(Q\) the analog is
\[
                 M+N-2D_0\le4-H_0-H_R.
\]
Here there is an output pair return of length at most
\(M-D_0\le2-H_0-H_R\), by taking an input-to-stationary
route via the moving output using a fan to any link and
keeping its suffix.

If a nonbare rail moved on the left, \(H_0\ge0\).
As in the unit-rung calculation only D and E remain,
and their minima differ by at least **seven**.
The spread bound \(B-m\ge9\) gives \(m\ge9\) at
surplus one and \(m\ge8\) at surplus two. Row E with
\(H_0\le1\) allows only surplus one. Thus the right
return of length at most six saves at least one unit in
the short sum. But \(I_L\ge2\) here. For D with only
one move \(\Phi=2+B-2m\ge2\), and in all other cases
\(H_0=1\). The sharpened join
\(I_L+O_R+2(Z_L+Z_R-2d)\le4\) is impossible.

For bare runs a right active interval is impossible since
\(l+H_0\ge5\) but \(2-H_0-H_R\le4-H_0\).
For a right disjoint interval \(p+q\ge2l\), by joining
the two proper distances through each input. Thus (1)
excludes \(l+H_0\ge7\). This leaves only D, E with a
move, or B with just \(x\) moving. For the latter case
\(H_0=1,\ l=5,\ p=q=5,\ H_R=-2\) by (1), and
\(\Psi_R=3\). Thus \(Z_L+Z_R=2d\). There is also
equality in the right short comparison \(Z_R=Z_{\rm in}+5\)
by (1) with the omitted nonnegative term \(2\delta\).
Each proper row has sum five. Reaching both sites from
the same cheaper input shows that the two incoming minima
are equal. This would make \(Z_R\) odd, whereas
\(Z_L=6\), impossible.

For D or E, \(l+H_0=5\) or six, so \(H_R<0\).
If \(H_R=-1\), (1) forces \(p=q=l\) and
\(\delta=0\). As before both incoming minima must be
equal. Hence in every case under the extra hypothesis of
conclusion 2 an incoming path of length two through six
is available on the right.

Use the complementary chart traversals in the right interval.
Write \(h,j\) for the two matching sums of proper minima,
named so the two outer legs of a traversal belong to the
matching of sum \(h\). The opposite traversal uses those
same types in reverse order. Their middle legs are the
two different types in the other matching. Thus
\[
  h+j\ge2l,\qquad 2h+j\le G\le2\min(h,j)+l+1 .
\]
In fact \(h\le j\), since otherwise \(h\ge l+1\)
and \(2h-j\ge l+2\). Hence \(j\le l+1\)
and \(h\ge l-1\).

We can choose disjoint legs joining the two inputs to the
two outputs, of total cost \(l\) or \(l+1\). For
\(h\ge l\) use the actual outer legs of a chart. Their
excess over \(h\) is at most \(l+1-j\) by the same sum,
so their total is at most \(l+1\).

For \(h=l-1\) we have \(j=l+1\). Here use the
**other matching**. Name the outputs \(u,v\) and inputs
\(a,b\) so the outer types are \(ua,vb\), and let
\(m_{ij}\) be proper distances. Both input row sums
equal \(l\), since each is at least \(l\) by the
inter-output bound. Consequently shortest proper paths
from either input to \(u,v\) concatenate to a geodesic
in the interval. A repetition would simplify to a path
shorter than \(l\). In distance levels from \(u\),
the two inputs therefore lie at
\[
 q=m_{ua},\qquad m_{ub}=l-m_{vb}=q+1.
\]
Shortest proper legs of types \(ub,av\) cannot intersect, since
a common vertex would have level strictly between \(q\)
and \(q+1\). Neither leg visits the opposite input.
Thus these legs are disjoint as required, with sum \(l+1\).

Together with the incoming path the chosen legs give an
exterior length in \([l+2,l+7]\), impossible for D.
For E only \(l+2\) can escape the cycle of length sixteen,
since the prefix has lengths \([9-l,13-l]\). This requires
an incoming path of length two and \(h=l\), with
\(j\in\{l,l+1\}\). Here \(l=5\) or six. Add
a temporary source to the two right input marks by the
available two-edge path. Both unrestricted maxima to the
outputs in this temporary prefix must be at least fourteen. Indeed
the [short-prefix table](bare_one_four.md#the-short-prefixes)
would otherwise give an inter-output path of length at most
three, closing a forbidden cycle with E. Thus in the physical
interval each output has an unrestricted approach of length
at least thirteen from some input. If from different inputs
then \(G\ge26\), contradicting \(G\le3l+1\).
If from the same input, the other input has a chart traversal
to one output of length at least \(l+1\), since two of
its legs constitute a matching. Combine with the length
at least thirteen to the other output to get \(G\ge l+14\),
also impossible. This proves conclusion 2.

## One step between two prefixes

By the three-unit bound, only a single disjoint or active
interval between the two private gaps needs checking here.
Write \(H_i,Z_i\) for the data after each gap.
For a disjoint interval the [matching join](rung_two_gaps.md#joining-and-the-shared-step-cases)
gives
\[
 4\ge H_1+H_2+G-2A_0+2(Z_1+Z_2+A_0-2d).
\]
The bracket is nonnegative by the matching of two short
channels. If one gap has only bare moves, then
\(\max(p,q)\ge l\) there by the two row sums, while
\(H_i+l\ge5\). Thus the opposite gap must have negative
\(H\), requiring D with only bare moves. Applying the
same argument in reverse, both sides are D with only
bare moves. Then \(H_i=5-l_i\), so
\[
         G-2A_0\le l_1+l_2-6
              \le\min(l_1,l_2)+1 .
\]
Taking \(l=\max(l_1,l_2)\), the preceding chart proof
gives disjoint legs of total length \(l\) or \(l+1\),
using the other matching if \(h=l-1\). The opposite D
prefix, including its moves, has an inter-site length four,
giving a forbidden exterior length in \([l+2,l+7]\)
at the side of larger \(l\).

If each gap has a nonbare rail then both \(H_i\) must
vanish, by \(G-2A_0\ge4\). Each side is D with one
nonbare rail of surplus one. The proper channel minima
are at most three since \(p,q\le4\). In a shortest
matching the more expensive input at the first side,
dearer by at least seven, can be replaced by the cheaper
input in its short terminal path, retaining the same
opposite output. This proves \(Z_1+Z_2+A_0>2d\),
impossible.

For an active interval use the crossing maxima \(M,N\)
at the two moving ends and the short joins through the
moving path and the stationary site. Thus
\[
 4\ge H_1+H_2+M+N-2D_0+2(Z_1+Z_2+D_0-2d).
\]
The bracket is again nonnegative. For either bare gap
the fan bound at the opposite moving end gains at least
\(l_i\) over \(D_0\), since the suffix has to be an
exterior inter-site path on side \(i\). The gain is
at least two for any gap. This excludes even one bare
gap since \(H_i+l_i\ge5\) and the other \(H\) is at
least \(-2\).

With two gaps each having a nonbare rail, again \(H_i=0\)
on both sides. Each moving end has a route of length two
to the stationary site avoiding the other moving end, by
equality in the two fan bounds. Both short joins must
have length \(d\). On side one the more expensive site
costs at least seven more than the cheaper site. If it
is stationary, take the cheaper approach and the two-edge
route to the stationary site, shortening the stationary
join. If it moves, take the cheaper stationary approach
and the two-edge route to the opposite moving end, shortening
the moving join. Each contradicts minimal distance.

## Two prefixes joined only by private rails

Row C cannot occur by the budget. With both rails bare
or stationary, the inter-site lengths in the two prefixes
can be chosen to sum to eight minus the number of moving
rails, giving an octagon. With one rail nonbare and
the other stationary or bare, the short join there gives
\(d\le7\) whereas the long rail and clean approaches
give a length at least \(14+4+4\), impossible.

Thus both rails are nonbare and have distinct feet at
either end. On either rail we may extend both unrestricted
approaches simultaneously. For its minimum \(m_i\),
\[
 U_{L,i}+U_{R,i}+2m_i
    \le 2d+2\le 2f_{L,i}+2f_{R,i}+2m_i+2.
\]

The two values \(U_i-2f_i\) are \((2,2),(1,3),(1,1),(0,2)\)
in A,B,D,E respectively. Each paired sum must be at most
two. This permits only D–D or E–E, with opposite types
of exits paired for E–E. All inequalities are equalities.
The two rail minima are the same \(m\), and both maxima
are \(2m\). Put \(q=7\) for D and \(q=6\) for E. Then
\[
            d=m+q-1,\qquad 2d+2=2m+2q.
\]
The two inter-site paths can supply any total in \([4,2q]\).

Let \(P\) be the first power of two strictly above \(m\).
For \(m=P-1\), both maxima close with four to \(4P\).
For \(P-q\le m\le P-2\), both minima close with
\(2P-2m\) to \(2P\). In all other cases \(m<P-q\),
so the only power in \([d,2d+2]\) is \(P\).
Identify the two terminals of the entire graph. The
result is simple since \(d\ge7\), has minimum degree
at least three and is smaller than the one-defect minimum.
A forced dyadic cycle opens to a simple terminal path
of length \(P\). It crosses exactly one rail. Indeed
a transit moves between sides and cannot be used again
without revisiting a foot, so the number is odd and at
most two.

The other rail supplies a transit of length \(P\) as
well. For \(m=P/2\) use its maximum. Otherwise identify
the ends in the rail alone. This is simple by distance,
has ordinary interior degrees and the merged site is
the only possible bivalent. Hence a forced cycle gives
the unique power in \([m,2m]\). On each side the
approach used by the first terminal path has length in
\([2,q]\), all available as inter-site lengths on that
side. Take these two returns in the disjoint prefixes
and the two rail transits. Their union is a physical
simple cycle of length \(2P\), the final contradiction.
This proves conclusion 1.

# A single interval cannot serve both first steps

Use a block as in the [ordinary rung theorem](ordinary_rungs.md)
with minimum terminal length \(d\ge7\) and maximum \(2d+2\)
at order at most \(N\). Suppose the same active or disjoint
interval is reached from both ends, each approach consisting
of two raw terminal arms, or a bare triangle and one private
gap. In the triangle case at least one rail moves. All marks
and steps are those of the two-pair core reduction, and no
terminal length below the maximum is assumed missing.

**Claim.** This is impossible.

At either input pair write \(l_i,K_i\) for the incoming
clean minima and maxima, \(Z=\sum l_i,\ H=\sum K_i-2Z\).
As in [the nonbare approach calculation](nonbare_interval.md),
\(H=S-2\) for the sum \(S\) of the two arm or moving rail
surpluses. Each \(K_i-2l_i\ge-2\). If \(S=0\), the data
are
\[
 \begin{array}{c|c|c}
 (l_1,l_2)& K_1=K_2 & Z\\\hline
 (1,1)&1&2\\
 (1,2)&2&3\\
 (2,2)&3&4 .
 \end{array}
\]
A mixed pair has \(l_i-l_j\ge9-S\) at the long input,
by spread nine and the triangle formulas. With two nonbare
pieces put \(\theta=0\) for arms or \(1\) for rails.
For their actual minima and maxima \(m_i,B_i\),
\[
              l_i=m_i+\theta,\qquad K_i=B_i+2\theta .
\]

## A small remainder opposite two nonbare pieces

Suppose one side, at \(s\), has two nonbare pieces. Keep
the interval with the entire opposite approach, calling
this graph \(R\). Assume it is 2-connected with at least
four sites, that only its two contacts and \(t\) can be
bivalent, all other degrees being at least three, and
that some maximum simple length from a contact to \(t\)
is at most thirteen. These conditions lead to a contradiction.

By the [one-spare theorem](spare.md) all three are
bivalent. Write \(F=|R|-1\), and \(r\) for the distance
between contacts in \(R\). Each contact has maximum
length \(F\) to \(t\), and the two transits can close
with every offset from \(r+\theta\) to \(F+2\theta\)
by using a return in \(R\) and, for rails, one or two
edges on the triangle at \(s\). Set \(M=\max m_i\).
We have
\[
 \lceil(F-2)/2\rceil\le d-l_i\le
   \operatorname{dist}_R(i,t),\quad
 2m_i\le B_i\le2d+2-2\theta-F .
\]
Exactly as in [the small remainder table](arm_distance.md#the-small-remainder),

* if \(F=6\), \(M=d-2-\theta\), both minima are \(M\)
  or \(M-1\) and both maxima at most \(2M\). When \(r=3\)
  both minima are \(M\).
* if \(F=7\), \(M=d-3-\theta\), both minima are \(M\),
  both maxima at most \(2M+1\), and \(r=2\).

As before \(M\ge7\) by spread. Both the triangle and
seven-site comparisons of [the scale argument](arm_distance.md#the-scale-choice)
are valid even for a nonleaf end. Delete leaf ends and
replace the deleted edges by edges to the respective
comparison ports. Identify a nonleaf end directly with
its corresponding port. These operations are simple by
distance, keep all other interior degrees and leave at
most one bivalent, namely the third comparison port.
The other transit interior alone omits at least thirteen
sites. A forced dyadic therefore uses one transit plus
an offset one or two, or in the other test three to six.
Fusion of the two ends without any comparison piece
also forces a dyadic transit.

Let \(P\) be the first dyadic above \(M\). For raw arms
the [same scale proof](arm_distance.md#the-scale-choice)
now applies. For rails and \(P-M\ge4\) use the smaller
shift on one and the larger on the other, since
\(M-1+1\ge P/2\) and \(2M+1+6<2P\). Use the
smaller shift on a rail of minimum \(M\), so that the
lower inequality is strict in each actual comparison.
The sum of shifts is four through eight, all available.
For \(P-M=2,3\) the minima close with offset four through
seven. At \(M=P-1\) unequal minima close with offset
three. For equal minima the maxima close to \(4P\) with
offset three or four unless \(F=7\) and both maxima
equal \(2P-1\). Indeed \(r=3\) requires \(F=6\)
and both maxima \(2P-2\).

In that exception remove \(s\) from the terminal triangle
and identify one of its remaining corners with \(t\).
The original two corners have respective rail incidences
at least one and are still joined. Only the unmerged corner
can be bivalent. The identification is simple since any
path between the sites before merger has length at least
\(P-1+3>P\). A forced dyadic in this smaller graph
opens to a path between the merged sites. Such a path
uses one rail, zero or one initial edge and three through
seven last edges in \(R\). Thus the dyadic is \(2P\),
since the maximum is at most \(2P+7<4P\).
If the rail length is \(2P-j\), then \(3\le j\le8\).
The other rail supplies \(2P-1\), and offset \(j+1\)
is available, closing a physical cycle of length \(4P\).
This proves the small remainder exclusion.

## Shared active step

Let \(a,w\to z,w\) be the active step with moving distance
\(D\), and let \(M,N'\) be the unrestricted maxima to
\(w\) from \(a,z\) in this step. As in the
[active join](critical_one_active.md#the-two-incoming-estimates),
comparing the two switches with the stationary and moving
short paths yields
\[
  S_L+S_R+M+N'-2D\le8 .
\]
Since \(M,N'\ge D+2\), \(S_L+S_R\le4\).
It cannot be zero, since then \(d\le4\) via \(w\).
Thus \(M+N'\le2D+7\) and the [small active test](fork_active.md#local-comparisons)
gives a graph on the spare list, possibly with the leaf
\(w\) restored.

Neither side is mixed. Orient a mixed pair as the input.
Use the [mixed active proof](nonbare_interval.md#mixed-approaches)
with \(D\le3,\ Q_0\le4\). For a long moving input
\(K_a-l_a\ge9\) by spread, so the two clean maxima give
\[
 O'\ge2(K_a+1-l_a-l_w-D)-1\ge9.
\]
For a long stationary input the saving is at least
\(l_w-l_a-Q_0\ge5-S_L\), thus \(O'\ge S_L+1+2(5-S_L)>5\).
Either violates the join with opposite \(I\ge-1\).

If both sides have two nonbare pieces, then
\(M+N'=2D+4\) and both switches have length \(D+2\).
The [short-switch theorem](critical_one_active.md#two-short-switches-force-a-triangle)
gives a triangle with a leaf, \(D=1\).
Every incoming \(K_i\) is twice \(l_i\).
Each switch of length three thus gives an odd total
length at most \(2d+1\). Hence both corresponding sums
of minima are at most \(d-1\), while their total must
be at least \(2d-1\) by the stationary and moving paths.

Thus one side has two nonbare pieces and the other none.
The all-bare side cannot have a two-edge return, by the
same small active test. Hence it has a terminal triangle
and two bare moves. As in [the weak active calculation](ordinary_triangle.md#a-weak-active-step-after-two-bare-moves),
the other rows on the spare list give forbidden returns of
length four or five, leaving just the seven-site prefix.
This is a 2-connected \(R\) with only the indicated three
possible bivalents, a contradiction by the small remainder
exclusion. Indeed it consists of two triangles joined
by an edge and a second path of length two with separate
endpoints on each triangle.

## Shared disjoint step

Use the proper minima \(m_{ij}\) within the interval,
their matching sums \(p,q\), \(A=\min(p,q)\) and the
larger matching sum \(G\) of unrestricted maxima.
The [matching join](critical_one_disjoint.md#short-charts)
and [small matching bound](small_matching.md) give
\[
 S_L+S_R+\max(4,p,q)
   \le S_L+S_R+G-2A\le8,\qquad
 2d\le Z_L+Z_R+A .
\]
If the left is mixed, call its long input \(a\), its
other input \(b\), and choose the opposite names so a
chart \(a,d',b,c\) exists. With \(\delta_i=K_i-2l_i\),
comparison of that long traversal with the short \(bc\)
path gives
\[
  18-2S_L\le2(l_a-l_b)
 \le 2-\delta_a-\delta_c+m_{bc}-m_{ad'}-m_{bd'}
 \le 11-2S_L .
\]
Here \(\delta_a\ge S_L-2,\delta_c\ge-2\), and
\(m_{bc}\le7-S_L\). Hence neither side is mixed.

If both sides have two nonbare pieces, then
\(S_L=S_R=2,\ G=2A+4\) and all \(K_i=2l_i\).
Both short joins in a minimizing matching have length
\(d\), and both long joins in a maximizing matching
have length \(2d+2\), by equality in the matching join.
The [two small graphs](small_matching.md) suffice.
The hexagon has a matching with both unrestricted maxima
five, impossible by parity. In the other graph let \(a,c\)
and \(b,d'\) be the matched ports in the two triangles
respectively. The short joins use one edge, and the
crossed long joins use four. Thus
\[
 l_a+l_c=l_b+l_{d'}=l_a+l_{d'}=l_b+l_c=d-1 .
\]
The equal minima on one side and available returns of
lengths two through four in the interval contradict
[the first equality-graph argument](nonbare_interval.md#two-nonbare-pieces)
for either type of approach.

In all remaining cases take either side and retain the
interval and the opposite approach. This remainder \(R\)
is 2-connected. Indeed its interval is connected by the
charts and the cap, and after a single interval deletion
each component sees a surviving opposite input. A retained
arm or moving rail has 2-connected completion by its end
edge or is a single edge. Hence after an internal deletion
both surviving parts stay attached via the other approach
and the interval. Deleting a triangle site or a terminal
also leaves everything connected through the interval.
Both exposed contacts have at least two interval incidences.
Only they and the opposite terminal can be bivalent.

If the chosen side has two nonbare pieces the other side
has none. By the small remainder exclusion both contact
maxima to the opposite terminal are at least fourteen.
Therefore \(2l_i+14\le2d+2\), so \(l_i\le d-6\).
All opposite minima are at most two, hence all proper
crossings cost at least four. This forces \(A\ge8\),
inconsistent with \(S_L+S_R\ge2\).

## Two short sides

Now \(S_L=S_R=0\). Each remainder still has both
contact maxima at least fourteen. Otherwise the spare
list gives distance at most three to the opposite terminal,
so \(d\le2+3\). Thus for either side
\[
        14+Z-1\le2d+2,\qquad
        2d\le Z_L+Z_R+A\le4+4+8.
\]
It follows that \(d=7\) with \(Z_L=Z_R=3\), or \(d=8\)
with \(Z_L=Z_R=4\). In either case \(A=8\).
Every simple crossing between ports \(i,j\), even with
other ports internal, has length between \(d-l_i-l_j\)
and \(2d+2-(Z_L-1)-(Z_R-1)=12\), by the two clean
extensions. The two complementary traversals therefore
both cost twelve, with each leg attaining its lower bound.
Indeed their total is at least three matching sums of
leg floors, each eight.

Label the inputs \(0,1\) and the outputs \(2,3\), taking
one such traversal in the order \(0,2,1,3\).
At \(d=7\) we have \(l_1+l_2=3\) by its length, so
the vector of minima is \(1212\) or \(2121\).
At \(d=8\) it is \(2222\). The [short replay](check_shared_interval.py)
starts with these three paths. At \(d=7\) forbid paths
of length two, five or six across either same-side pair
because its exterior has lengths two and three. At \(d=8\)
forbid lengths four or five by exterior lengths three and
four. Keep the stated crossing bounds and forbid squares
and octagons. Use the [same extension proof](tight_chart.md#finite-verification)
with upper bound twelve, so no two-contact component is
possible. The replay physically inserts every tested ear
and compares with the jump calculation at every query.

Run `python3 -B check_shared_interval.py` with assertions on.
The output gives distance, minima, states, ear queries
and largest visited order.

~~~text
7 1212 4 119 16
7 2121 4 140 16
8 2222 17 514 18
~~~

No degree-complete state occurs. This finishes the proof.

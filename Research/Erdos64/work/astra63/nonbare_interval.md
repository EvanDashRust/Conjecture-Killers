# Nonbare approaches to the first interval at equality

Use the graph and step hypotheses of [the ordinary rung
argument](ordinary_rungs.md), in particular \(b=2d+2\),
with no missing-length assumption. Suppose the approach
to an active or disjoint interval consists of either

* the two raw terminal arms, with no rung, or
* a bare terminal triangle and one private gap.

Suppose at least one arm in the first case, or moving rail
in the second case, is nonbare. All estimates below are
ordinary. The private-piece predecessor assumption follows
from [the immediate predecessor theorem](predecessor.md).

**Claim.** The output \(O\) is at least three.
We first reduce a hypothetical smaller value to one
of the two equality graphs of the prescribed-input bound.
The two nonbare pieces in that graph would each consist
of one smaller block at equality between two leaf edges.
This lets us control path lengths by fusing after deleting
zero, one or both leaf edges.

## Incoming data

Write \(l_i,K_i\) for the incoming clean minima and
maxima. Put \(S\) equal to the total surplus of the
arms or moving rails. Then
\(H_0=K_1+K_2-2(l_1+l_2)=S-2\), as in
[the triangle computation](ordinary_triangle.md#consequences-of-an-extra-rung).
A private nonbare piece of minimum \(m\) and surplus
\(\sigma\) has \(m+\sigma\ge10\). The ordinary
step estimates give \(O\ge S\) in a disjoint step
and \(O\ge S+1\) in an active one.

## Mixed approaches

Suppose \(O\le2\) and just one piece is nonbare.
The long input has \(l_i\ge10-S\) and the other has
\(l_j\le2\), giving a difference at least \(8-S\).

In a disjoint interval let \(A\) be the smaller matching
sum of proper minima, \(p,q\) the two sums, \(Z'\) the
new sum of clean minima and \(e=l_i+l_j+A-Z'\ge0\).
From the [matching bounds](gap_disjoint.md#the-two-unrestricted-families),
\[
     \Psi'\ge S-2+\max(4,p,q)+2e,\qquad
     \Phi'\ge S+2e .
\]
These use only the two separate clean approaches, each
extended alone, with no joint disjointness of approaches
needed. Thus \(\Psi'\le3\) would give \(S=1,e=0\)
and both sums at most four. But via \(j\) alone,
\(Z'\le2l_j+p+q-2\le10\), whereas
\(l_i+l_j+A\ge12\).

So \(\Phi'\le2\). The [mixed disjoint proof](gap_disjoint.md#one-nonbare-arm-and-a-small-clean-maximum)
applies with \(a_i=l_i,\sigma=S\).
Indeed its inequalities (2) use only the sum of the two
clean maxima on the input side, and the two short
approaches extended separately. Hence even the weaker
assumption \(\Phi'\le4\) gives both inequalities with
\(6-S\). The proof uses only that the difference in minima
exceeds \(6-S\), first to force the order at the minimizing
exit, then to contradict either a second order, the
far-leaf comparison or the single-block comparison.
Our difference is at least \(8-S\).

In an active interval \(S=1\). By the
[ordinary alternatives for an active step](ordinary_triangle.md#a-weak-active-step-after-two-bare-moves),
either the gain is at least seven, or the links are direct
and the interval is a graph of the spare list, possibly
with a leaf restored at its stationary site. The reduction
to that list precedes the use of any exterior lengths.
In the latter case write \(a,w\to z,w\) with \(w\)
stationary. The moving distance \(D\) from \(a\) to \(z\)
avoiding \(w\) is at most three, and the distance \(Q_0\)
from \(a\) to \(w\) avoiding \(z\) is at most four.
Indeed the three bivalents in the nontriangle rows have
all distances two or three, so shortest paths avoid the
third site. In the triangle use edges. Restoration of
a leaf at \(w\) costs at most one extra edge to \(w\).

If \(a\) is the long input, both output clean maxima
are at least \(K_a+1\ge2l_a\), by the two proper routes
from \(a\). As \(Z'\le l_a+l_w+D\),
\[
       O'\ge2(l_a-l_w-D)-1\ge7 .
\]
If \(w\) is the long input, use both short routes
from \(a\), so \(Z'\le2l_a+D+Q_0\). The saving
\(e=l_a+l_w+D-Z'\) is at least \(l_w-l_a-Q_0\ge3\).
Retaining this saving in [strict active transport](strict_active.md)
gives \(O'\ge H_0+3+2e\ge8\). Both cases are impossible.

## Two nonbare pieces

Now \(S=2\), the step is disjoint and both surpluses
are one. We have \(K_i=2l_i\), whether the pieces
are raw arms or both rails move after a bare triangle.
By the matching bounds \(\Psi'\ge4\) and so
\(\Phi'=2,\ e=0\). The [prescribed-input bound](unprotected_plus_two.md)
in reverse at the minimizing exit is sharp. Use the
[two equality graphs](input_equality.md), naming the
outputs \(a,b\), with \(a\) minimizing the clean maximum.
Both graphs have \(A=3\), all four unrestricted maxima
five, and so
\[
  Z'=l_c+l_d+3,\qquad
  U'_a=U'_b=2\max(l_c,l_d)+5.
\]
These are exact because an approach using the opposite
input before reaching its own cannot improve a clean
approach. In fact raw arms have no such approaches, and
when both rails move, any approach to either new end avoids
the other until entering the interval. A path cannot
switch back through that other input and then continue
to an output.

In the first graph \(F'_a=2\max(l_c,l_d)+3\), so
\(\Phi'=2\) implies \(l_c=l_d\). Put \(m\) equal to
the common minimum of the two nonbare pieces themselves.
The interval offers input returns of lengths two through
four, by \(c,b,d\) and \(c,v,y,d\) with the option
to insert \(a\) between \(v,y\). For raw arms use the
[two-edge sibling test](weighted_strict.md).
For moving rails the triangle at the other end contributes
one or two more edges, giving closing offsets three through
six. With \(P\) the first dyadic above \(m\), for \(m=P-1\)
use both maxima \(2m\) and offset four to reach \(4P\).
For \(m=P-2,P-3\) use both minima and offset four or six
to reach \(2P\). Otherwise use the [scale comparison](arm_distance.md#the-scale-choice).
One rail supplies \(P\), by fusion or its maximum at
\(m=P/2\). The other, with two compulsory leaf edges
since its surplus is one, supplies a length three to six
below \(P\) using the seven-vertex graph in that comparison.
Indeed \(m+3>P/2,\ 2m+6<2P\), and the omitted rail
interior has at least thirteen sites. This also closes
to \(2P\).

In the second graph \(Z'=2\min(l_c+1,l_d+2)\);
the inequality in either direction follows from the
proper minima, since a shortest approach through both
inputs can be shortened or equalled by going directly
to the last one here. Alternatively each unrestricted
input-output minimum is already proper, of length one
from \(c\) and two from \(d\). Thus \(l_c=l_d+1\).
Setting \(q=l_c+1\), the clean maxima from \(c,d\)
within the interval are one and three to each exit.
Thus \(f'=(q,q), F'=(2q-1,2q-1)\),
\(U'=(2q+3,2q+3)\). The returns are
\(a,c,b\), \(a,y,k,b\), \(a,y,d,k,b\).

## Excluding the second graph

Let \(m,n=m+1\) be the two actual minima. The maxima
are \(2m,2n\) and each has its predecessor. The closing
offsets between the two complete transits include
\(\{3,4\}\) for raw arms or \(\{4,5,6\}\) for rails,
using also the terminal triangle in the latter case.

Let \(P\) be the first dyadic above \(m\). Both pieces
have two compulsory leaf edges. Use [the fusion and
shifted tests](ordinary_rungs.md#comparisons-with-two-nonbare-pieces),
and the seven-vertex test above. For \(m=P-1\), use
the maxima totaling \(4P-2\), lowering one by one
for raw arms or both by one for rails. For \(m=P-2\)
use the minima with three for arms or maxima with six
for rails. For \(m=P-3\) use \(m\) and the length
\(P\) from fusion on the longer arm with offset three,
or both rail minima with offset five.

Suppose \(m\le P-4\). The shorter piece supplies \(P-r\)
for some \(3\le r\le6\) by the seven-vertex test,
since \(m+3>P/2,\ 2m+6<2P\). For rails use the
longer rail's length \(P\) by fusion when \(r\ge4\).
When \(r=3\) use its shifted length \(P-1\) or
\(P-2\), since \(n+1>P/2,\ 2n+2<2P\).
This closes to \(2P\).

For arms the longer arm supplies all of \(P,P+1,P+2\),
except possibly at \(n=P/2+2\). Indeed fusion gives
\(P\). At \(n=P/2+1\) use its maximum and predecessor.
At \(n>P/2+2\), delete one or two leaf edges before
identifying the new ends. Each comparison forces \(P\)
between those ends since \(n-2>P/2,\ 2n-1<2P\).
All degrees off the identification are retained or at
least three, the exposed ends merge to degree at least
two, and the distances are at least seven. Restore the
deleted edges. This gives exactly the additional two
lengths. Now use offset three or four to close to \(2P\).
In the exception \(n=P/2+2\) exchange the roles.
The shorter arm supplies the three consecutive lengths
by the previous argument. The seven-vertex test on the
longer arm still gives \(P-r\) since \(P\ge16\) and
\(n\le P-4\). Thus this last graph is impossible too.

# A long terminal path with a gap must leave many vertices out

**Written theorem.** All graphs below are finite, simple and contain
no physical simple cycle of length a power of two at least four.
Let a simple path \(P=v_0\ldots v_m\) have no simple path with
the same endpoints of length in
\[
                   [m-\epsilon m,m),\qquad 0<\epsilon<1.
\]
As \(m\to\infty\), at least \(m/7-o(m)\) of its vertices
have **no chord on this path**. For bounded maximum degree the
bound improves to \(m/4-o(m)\), and for maximum degree three to
\(m/3-o(m)\). No longest-path hypothesis is imposed.
All error terms are uniform for fixed \(\epsilon\) and, where
used, fixed degree bound.

Consequently in graphs with minimum degree at least three apart
from \(o(m)\) exceptions, at least
\[
                  \frac{m}{14\lceil 4/\epsilon\rceil}-o(m)
\]
vertices lie **outside** the path. For maximum degree three the
bound is \(m/9-o(m)\), independently of the fixed gap fraction.
Equivalently, if such a path uses all but \(o(m)\) vertices,
it can be shortened by a positive \(o(m)\) amount with endpoints
fixed. This also applies to the terminal graphs after deleting one
site of a [least obstruction](terminal_comparison.md). No bound on
the parity of the saving is claimed.

## A variant of the three-rail lemma

Use the [bounded-mean proof](../shore_push/ThreeRailMeanOverlap.md)
at revision becce34. We spell out the two extensions needed here.
There are three vertex-disjoint paths \(C,O,R\) of total length
\(O(n)\). The last may be a single vertex. In each of \(n\) ordered
columns a site of \(C\) has an edge to \(O\), and a possibly
different site of \(C\) has an edge to \(R\). On \(C\) the intervals
between the two sites, possibly singletons, are disjoint and in
order. On \(O\) the contacts occur in strict order. On \(R\) they
are in weak order, allowing repeats. Orient the paths separately.
There is no sequence of these configurations with \(n\to\infty\).

Indeed group consecutive columns in fours. Reserve the first
column as a mark for a possible closing edge to \(R\). The next
three contacts to \(O\) have two consecutive gaps with lengths
\(d_1,d_2\) on \(C\) and \(q_1,q_2\) on \(O\). A positive fraction
of the groups have all four lengths bounded by a fixed constant,
by the total-length hypothesis. Choose a common quadruple occurring
linearly often and pair consecutive occurrences of it, dropping
a final singleton if needed. For each pair the baseline follows
\(C\) except that it takes the excursion along \(O\) across both
gaps of the first group via two edges. Instead take the first gap
of that group and the second gap of its partner as two excursions.
The total gain is exactly two since the two groups have the same
quadruple. All these choices are independent and physically simple
by the order and strict separation of the excursion endpoints.

Use the first column of each pair as a mark, at the socket for
\(R\). The intervening baseline and the arc on \(R\) between any
two marks, closed by two edges, form a simple cycle. When the
contacts on \(R\) agree, this uses the common site once and a
zero-length arc. No interior of a mark column is needed by an
excursion. Write \(F\) at each mark for the accumulated baseline
distance plus the accumulated distance on \(R\), measured from
the first mark. It is strictly increasing with span \(O(n)\).
Retain a parity class with linearly many marks. Between retained
ranks \(i<j\) there are at least \(j-i\) complete pairs whose
changes are available. Thus every even length from
\(F_j-F_i+2\) through \(F_j-F_i+2+2(j-i)\) occurs.

For completeness, pass to a subsequence with
\(2^{\lfloor\log_2 n\rfloor}/n\to s\in[1/2,1]\).
For some constant \(a>0\) the functions
\(F_{\lfloor nx\rfloor}/n\) on \((0,a)\), using ranks from zero,
are defined, nondecreasing and uniformly bounded. Select at
rational points diagonally, obtaining convergence at continuity
points of a nondecreasing limit \(f\) by squeezing. Its slopes
between continuity points are at least one. At an interior point
of differentiability let \(f'(x)=v\) be finite, hence at least one.
Such points exist by the differentiability theorem for monotone
functions. For a sufficiently small fixed \(\gamma=s2^{-j_0}\)
with integer \(j_0\), choose \(l>0\) arbitrarily close to
\(\gamma/(v+1)\) with \(x+l\) a continuity point. Then
\[
             f(x+l)-f(x)<\gamma<f(x+l)-f(x)+2l
\]
by differentiability, since the two margins at the suggested
scale are \(l+o(l)\). Take ranks at \(x,x+l\). The dyadic
\(2^{\lfloor\log_2 n\rfloor-j_0}\) lies strictly inside the
available interval for all sufficiently large indices, a
contradiction. This is qualitative and provides no numerical
order threshold.

## The order imposed by a missing interval

Divide the sites of \(P\) into \(K=\lceil4/\epsilon\rceil\)
consecutive bins as equally as possible. For large \(m\) their
diameters are at most \(\epsilon m/3\). A chord within a bin
would directly shorten the path by an allowed amount.
Between bins \(I,J\), with \(I\) first, no two chords can have
indices \(i<i'\) in \(I\) and corresponding indices \(j<j'\) in
\(J\). Traverse to \(i\), jump to \(j\), traverse backwards to
\(i'\), jump to \(j'\), then continue. This is simple and saves
\((i'-i)+(j'-j)-2\). The saving is small enough and positive,
since zero gives a square. Thus all chords between two bins
are weakly reversed, including at repeated endpoints.

Only \(o(m)\) sites have chords to two different bins. Indeed
otherwise fix a source bin and two target bins occurring together
at linearly many sites, choosing one edge to each at each site.
The ordered contact pairs are weakly monotone on both target
bins and no pair can repeat by square exclusion. Hence one
coordinate assumes linearly many values. Keeping one column for
each such value gives the three paths above, with this coordinate
as \(O\), a contradiction. For all such density arguments, pass to
a subsequence with positive lower density if the claimed little-oh
bound fails. There are only constantly many choices of bins.

Call these exceptional sites mixed. Give every other chorded
site the label of its unique target bin. Among three consecutive
labeled sites in a bin, only \(o(m)\) triples fail to have all
labels equal. To see this, take linearly many disjoint offending
triples with one fixed pattern, if possible. Select one chord
at each of the three sites.

* If the outer labels differ, their actual targets form weakly
  monotone ordered pairs in two bins. A pair cannot repeat, since
  the two disjoint length-four paths between the targets would
  give an octagon. Again one coordinate has linearly many
  distinct values. Retain columns with those distinct contacts
  and use the two outer sites of each triple as sockets.
* If the outer labels agree, the two outer targets in that bin
  are distinct by square exclusion. In their weak order, the
  first targets of successive triples are therefore strictly
  ordered. Use the first and middle sites as sockets, the outer
  label giving \(O\) and the middle label giving \(R\).

Both cases give the forbidden configuration. With bounded
maximum degree even adjacent differently labeled pairs are
\(o(m)\) in number, since from linearly many disjoint pairs with
a fixed pattern, one can retain linearly many distinct targets
in the first target bin.

## Counting gaps in the ordered incidence lists

Write \(U\) for the number of sites with no chord. Within bins,
the labeled sites form at most \(U+o(m)\) runs of consecutive
sites, with the constant bin boundaries absorbed in the error.
Splitting each run again at label changes gives at most
\(2U+o(m)\) constant-label runs. Indeed runs of length two need
at most one extra split each, while every change in longer runs
is in a nonconstant triple, with at most two changes per triple.
With bounded degree the count is at most \(U+o(m)\).

For each unordered bin pair that has chords, list **all** its
chords by the first coordinate, breaking ties by the second,
after reversing the order of the second bin. Both coordinates
are nondecreasing. Call the total number of distinct occupied
sites on the two sides \(S\) for this list. It is two plus the
number of positive coordinate advances, counting both coordinates.
Let \(G\) count advances of size at least two, again counting
coordinates. Each is a gap between occupied sites on that side.

A step with no gap must advance just one coordinate by one,
since advancing both by one gives a square. Two successive such
steps are impossible. Their sum would be \((2,0),(1,1)\) or
\((0,2)\), each giving a square with the first and last chord.
Thus at most \(G+1\) steps have no gap and the others contribute
at most \(2G\) positive advances. Hence \(S\le3G+3\). For
maximum degree three, only path ends can support multiple chords.
All but at most two steps advance both coordinates and must have
a gap, so \(S\le2G+4\).

Summed over the constantly many lists, the number of gaps is
at most the count of constant-label runs plus \(o(m)\).
Indeed in each bin and for each target bin, the occupied sites
are its runs with that label, augmented by some mixed sites.
Each mixed site contributes to at most \(K\) lists. The number
of gaps in that occupied set cannot exceed its number of pieces.
The sum of \(S\) is at least \(m+1-U\). This proves respectively
\[
       m+1-U\le 6U+o(m),\qquad 3U+o(m),\qquad 2U+o(m)
\]
as upper bounds in the three settings.

Finally every unchorded internal site of degree at least three
has an outside neighbor. An outside vertex has at most two
neighbors in any bin. Three would include a pair at distance two
on the path, giving a square, or at distance at least three,
giving an allowed saving via two edges. This proves the exterior
bound, using at most three neighbors overall in the subcubic
case. The argument preserves repeated contacts at a single host
and never suppresses edges.

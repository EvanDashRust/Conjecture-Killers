# Charging additional label contacts by actual tripod tests

30 December 2026 UTC. Written physical argument. Use the
[embedded assumptions](t3_positive_matching.md#1-hypotheses-inherited-under-refolding)
and the successful records of the
[positive matching extraction](positive_matching.md), without any
raw-interval assumption. The result applies to a **single** extraction,
including when its input apex already represents several real labels.
All bisections here use vertices and split each ordered set into two
consecutive disjoint halves.

## Statement

Let \(P\) have length m, and let K be the savings from m, including
zero. Put \(q=|3K-K|-1\). Keep one common extraction depth. In each
record, E is the open connected component off P, the fresh feet T
are those P neighbors outside the label set H, and the two fresh
clusters lie in opposite halves of a node I of this depth. The T
are disjoint across records. We assume the fold retaining E and
its fresh feet and merging its H neighbors at one vertex is simple
and dyadic-free. As in the extraction, each E is unexceptional and
one of its fresh pairs admits a positive saving.

Then among these records, the number having **any** incidence to
\(H\cap V(P)\) is at most
\[
                     4|H|+ 20 L^2 q .                         \tag{1}
\]
Here \(L\) bounds the number of bisection depths and the number of
dyadic powers through the physical path bound, including 1 and 2.
The cost concerns records, not incidences. In particular \(q+d+1
<m/L^{200}\) and \(|H|=O(L(q+d+1))\) make this deletion negligible
compared with \(m/L^{15}\). There is no loss proportional to the
number of nodes or ladders.

## A terminal price for a prescribed label

Fix one actual incidence of E to a specified \(h\in H\cap V(P)\).
Consider the return core on T in E with its T incidences, without
the folded apex. Take the union of all proper passages through E
between different T sites. All neighbors in E of T belong to it,
since E is connected. Every component off that core attaches only
at one joint by the block tree description of a return core.

If the incidence starts in the core at z, use its one edge.
Otherwise it is in a hanging component B with joint z in E.
By T3, B sees at least two distinct physical labels in addition
to z. Indeed its ambient exterior neighbors can only be z and
the labels represented at the merged vertex. There are at least
three exterior ambient sites since the fresh feet are outside B.
In the successful fold, the merged vertex has exactly two edges
into B. Otherwise keep only B, z and the merged vertex with the
incidences to B. Every site in B has degree at least three and
only z could have degree below three. Prune z if it is a leaf,
giving a graph below the one-defect minimum, a contradiction.
The same test excludes more than two edges from z into B. The
two label edges have distinct inward ends u and w by simplicity.
Name u as the inward end of the prescribed incidence to h.

* If z has two inward edges, delete the merged vertex. With
  \(a=z\), the resulting graph on \(B\cup\{a\}\) has minimum
  degree two and only a,u,w can be bivalent.
* If z has one inward edge, let a be its neighbor in B. Then
  \(a\notin\{u,w\}\). For example if \(a=u\), the nonempty
  \(B-\{a\}\) would have at most two distinct ambient neighbors,
  a and the label at w, contrary to T3. Delete z and the merged
  vertex. The graph on B has minimum degree two and only a,u,w
  can be bivalent.

If au is present, use it. Otherwise add au. This restores both
endpoints and leaves at most one bivalent, so below N there must
be a dyadic cycle using the new edge. Removing the edge gives
an actual a,u path of length \(Q-1\) for a dyadic Q. In the
adjacent case use \(Q=2\). Append the prescribed edge to h and
restore the lead za in the second case. Thus from z to h there
is a price
\[
                       Q+e,\qquad e\in\{0,1\},                 \tag{2}
\]
where the one-edge case on the core is \(Q=1,e=0\). The entire
open path avoids the return core and P. Any Q in (2) is bounded
by the physical path bound since h is a P site. This test uses
one smaller simple graph and fixes the actual terminal label.

The site z lies on a proper passage between opposite fresh feet
\(x<y\). Indeed if a proper passage through z has same-side
ends, link any opposite foot through E to the first hit on its
interior. Keep the part of the first passage from the hit to an
end through z. All three sites x,y,h are distinct. The two legs
from z to x,y and the arm (2) make an actual tripod, with lengths
\(\alpha,\beta,Q+e\). Every two branches give a proper passage,
and tripods from different records are disjoint off P.

## Two scans

For a node J let \(K_J\) consist of the savings in it using its
interval and the components assigned to J, including zero.
We assign a component only once in each application of a scan.
Every substitution must miss P elsewhere. Put
\(q_J=|3K_J-K_J|-1\). At a fixed depth, simultaneous substitutions
in disjoint nodes give \(\sum_J q_J\le q\) by addition of finite
integer sets, as in [the extraction](positive_matching.md#two-elementary-charges).
Any node receiving a record whose whole original I it contains has
\(q_J\ge1\), using that record's positive fresh-pair saving.

Recall the cancellation for interlaced \(a<b<c<d\). Use two
private proper returns \(a\to c,b\to d\) in separate records.
Both one-return substitutions and the reversal using the two
returns are available. Subtracting the reversal saving from the
sum of the individual savings gives \(2(c-b)\in2K_J-K_J\).

Choose one h for each record with the claimed extra incidence.
First count those with h in I, assigning them to I. If h is in
its right half, scan the distinct x in increasing order, using
both partners h,y. Whenever the larger partner exceeds the
running minimum u of earlier partners, the earlier return to u
and the current return to the larger partner interlace. This
gives \(2(u-x)\), positive and strictly decreasing at such events.
Thus there are at most \(q_I\) events. The uncharged rows,
including the first, have nonincreasing partner intervals with
pairwise disjoint interiors. These intervals have positive length
and each has an H endpoint. Any H site is such an endpoint at
most twice, including the two possible extreme incidences. This
costs at most \(2|H\cap I|\) rows. Reflect if h is in the left
half, scanning y in decreasing order. The total for all inside
labels is at most \(2q+4|H|\).

For every remaining record use the smallest bisection ancestor
J containing I and h. Its two halves separate h from the whole
of I. Suppose \(h<x<y\), so h is in the left half. The tripod's
three genuine savings satisfy
\[
\begin{aligned}
 s_{hx}+s_{hy}-s_{xy}
 &=x-h-\alpha-Q-e+y-h-\beta-Q-e\\
 &\hspace{1.8em}-(y-x-\alpha-\beta)\\
 &=2(x-h-Q-e)\ \in\ 2K_J-K_J.                              \tag{3}
\end{aligned}
\]
This use of (3) counts values of a signed set. It does not take
multiple passages through the same component on one path.

Scan the x in **decreasing** order. If the current h is smaller
than the earlier maximum u, take the earlier start \(x'>x\)
with partner u. The order \(h<u<x<x'\) gives the signature
\(2(x-u)\). These are positive and strictly decreasing, so the
number of such events is at most \(q_J\). All remaining rows
have h nondecreasing as x decreases, allowing arbitrarily many
ties at h, including any first or last run. Hence at fixed Q,e
the signatures (3) are strictly decreasing. There are at most
\(2L\) choices of Q,e. Even if the value zero occurs, the count
of signatures is at most \(q_J+1\le2q_J\) for a nonempty group.
Thus the count at J in this orientation is at most
\((1+4L)q_J\). Reflect if \(h>y\).

Summing at each of at most L depths and including the inside
labels proves (1). The distinct starts needed by both scans use
only disjoint fresh clusters, so the tripod need not use the
original matched pair. Its two feet may be chosen after h.

## End prices at a single actual apex

After (1), every retained E has only its fresh feet and the
original apex as external neighbors in the test. If the original
apex represents **one real site**, the return core on T now
contains all of E. A hanging part would have just its joint
and that actual site available, contrary to T3. Every E had a
neighbor of the original apex. A direct such mark in the core
therefore gives from any chosen fresh foot a true end arm of
price at most \(4D+1\). Use a proper passage through the mark,
reaching it from the chosen foot at a first interior hit. Both
the approach and the portion to the mark cost at most \(2D\),
since the approach extends to a proper passage. The arm avoids
all P sites except its start. No cut at the H sites between
rungs is needed to use this common original apex. For an input
with **several** real labels already at its apex, (1) still
holds, but a hanging part seeing two of those labels need not
be excluded by T3.

The [finite controls](check_ancestral_signatures.py) and
[receipt](check_ancestral_signatures.txt) check the tripod identity,
interlacing signatures, endpoint ties and the spacing in the
[unmerged transfer](unmerged_t3_count.md). These are arithmetic
checks on finite inputs, separate from the physical proof.

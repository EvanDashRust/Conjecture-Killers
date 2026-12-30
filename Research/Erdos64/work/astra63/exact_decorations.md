# A linear supply of long cycles inside the decorations of an exact passage

30 December 2026 UTC. Written finite-graph result, with asymptotic
constants. Both exterior leads are allowed on every private decoration.
We use the [power service theorem](large_gcd_service.md), its exact
series-parallel structure and [terminal omission](terminal_omission.md).
The new step deals with a long spoke through an **unused parallel
alternative**, without counting the long price of that spoke as the
price of its last decoration.

## 1. Result

Let a finite bare simple two-terminal piece become 2-connected on
adding its terminal edge, allowing the case of a single edge.
All simple through paths have the same length t. At every internal
bivalent put a direct edge or an arbitrary connected two-terminal
decoration from that base to a common outside vertex v. All internal
vertices of each decoration have degree at least three. Its terminals
need only have positive degree. Different decorations have private
interiors and meet the piece only at their bases. Assume the union
simple, dyadic-free and of order strictly below the
[one-defect minimum](terminal_comparison.md). Powers on individual
spokes include 1 and 2. No raw interval, pole size bound, or
three-neighbor assumption is made.

**Claim.** There are absolute \(c>0,t_0\) such that for \(t>t_0\)
at least \(ct\) different decorations contain a cycle of length
at least \(ct/\log(2t)\) **avoiding both terminals**. Thus the
cycles are mutually vertex-disjoint, off the entire bare piece
and v. In particular the union has order \(\Omega(t^2/\log(2t))\).

A second version, without terminal omission, says that at least
\(ct\) different decorations have true terminal maximum at least
\(ct\). In particular a uniform maximum B on the decorations gives
\(t=O(B+1)\), even for an arbitrary complete binary pattern of
successive parallel choices. The constants need not agree.

## 2. A cost reduction in one unused alternative

Use the exact case of [power service](large_gcd_service.md).
The bare graph is a series-parallel network. Each parallel node
has two alternatives meeting just in its poles. Each has only
one incidence at each pole, and both alternatives have the same
through length D. Every nested parallel node in one alternative
is strictly interior to it, and so has strictly smaller length.
The same facts are used in [the long-prefix lemma](exact_prefix_packing.md).
An exact coordinate increases by one on each forward bare step
from the first pole to the last. To assign coordinates start with
a bare edge, translate successive series factors and align both
parallel alternatives at their common ends. At series joints and
parallel poles the definitions agree.

Take a simple path from one pole x of an alternative to an interior
site z, missing its other pole. For every positive integer H there
is such a path whose length agrees with the given length modulo H
and is at most
\[
                             (2H+1)D.                          \tag{1}
\]
Also the original path has length at most \((2D+1)D\).

To prove this, orient x at coordinate zero and take a forward
through path visiting z at coordinate b. Trace the given path
recursively as in the long-prefix lemma. In series it must pass
the earlier factors in full and enter the factor containing z.
If z is a separating joint it simply stops there. In parallel
with z interior to one branch, it either enters the target
branch directly, or first traverses the other branch in full,
then enters the target branch from the opposite side. A return
to the near pole would repeat a vertex. The forward through path
can be taken in the target branch at each decision. Its choices
in series factors not containing z are immaterial because their
through lengths are exact.

Write \([x_j,y_j]\), in order of increasing depth, for those
nested parallel intervals at which a full traversal of the other
branch was made first. They strictly enclose b. Retaining any
subsequence of these traversals and entering the successive
target branches at the resulting sides still gives a simple
prefix. Indeed the remaining other branches have disjoint open
interiors, and each passage through a series factor on the way
to the target is made from its current side only. No retained
choice uses the far pole of the original alternative, since it
has a compulsory final edge. The path length for a list of k
retained traversals is
\[
      b+2\sum_{j=1}^{\lfloor k/2\rfloor}(y_{2j-1}-x_{2j})
              +\begin{cases}2(y_k-b)&k\ \text{odd},\\
                                0&k\ \text{even}.
                \end{cases}                                    \tag{2}
\]
In fact the net coordinate advance is b and each backward run
costs its length twice over the advance. The turns are exactly
at the displayed far poles. Strict nesting bounds k by D.
For (1) delete whole successive pairs of traversals from the
sum in (2) whenever a nonempty consecutive set of pair terms
sums to zero modulo H. Such a set exists among H terms by the
partial sums including zero. Deleting whole pairs leaves the
other terms unchanged, including an odd final traversal.
Fewer than H pair terms remain, proving (1). This argument does
not assume a short prefix is monotone before doing the reduction.

## 3. Large spokes and their actual last parts

Suppose the first claim fails. Pass to instances with \(t\to\infty\)
in which for every fixed \(\epsilon>0\), only \(o(t)\) decorations
contain an internal cycle of length at least
\(\epsilon t/\log(2t)\). This follows by taking the constant in
the failed claim to tend to zero. Similarly for the version with
terminal maxima use only \(o(t)\) decorations of maximum at least
\(\epsilon t\) at each fixed \(\epsilon>0\).

On a chosen through path P of length t, every internal site
receives a power spoke to v by
[the exact service theorem](large_gcd_service.md#assigning-the-arms).
It is in the site's own decoration, or in one unused parallel
alternative, missing the other pole, followed by the decoration
of a bivalent inside it. For the latter, call D the alternative's
through length. In the former put \(D=0\). The spokes miss P
except at their starts. Their only possible conflicts off v are
a matching of two requests on the same unused alternative, one
at each end. The alternatives along P used for these supplies
have disjoint open interiors. Terminal decorations used in
different classes are also disjoint outside v.

At least a positive fraction of the spokes have power
\(Q>t/100\). To check this take a dyadic C with \(4t/100<C\le8t/100\).
Each station i with a smaller or equal power a gives positions
\(i+a,i-a+C\). Equal signs between distinct stations would close
at twice the larger power. Opposite signs would close at C.
The two positions at a given station are different. A conflicting
pair of stations may lose one image, but cannot lose two since
the smaller image at each station is \(i+a\) and the larger
\(i-a+C\), and their sum \(2i+C\) determines i. Thus s such
stations need \(3s/2\) different positions in \([1,t+C]\).
This leaves \(\Omega(t)\) high-power stations. Retain just
one per conflicting pair among them.

For each such high station write p for the true maximum in the
last decoration alone. We may retain \(\Omega(t)\) stations with
\[
                            p\le C_1 D+o(t)                    \tag{3}
\]
uniformly, for an absolute \(C_1\). In the version about maxima
this is immediate with \(C_1=0\), by deleting a vanishing fraction
and diagonalizing in the fixed thresholds \(\epsilon\).

For the internal-cycle claim let \(C_0,c_0>0\) be as in
[terminal omission](terminal_omission.md). Fix \(\epsilon>0\)
and consider stations with \(p\ge\epsilon t\) and
\(p\ge4D/c_0\). Discard \(o(t)\) of them whose last decorations
have internal cycles of length at least
\(G=\epsilon' t/\log(2t)\), with \(\epsilon'>0\) chosen so
small that \(C_0 G\log(2G)\le c_0\epsilon t/4\). For each other
one, its last decoration has an actual interval of signed cost
at most \(-3c_0p/4\). Use a new approach from its station of
length at most D to the same decoration. Indeed its joint lies
on a through path of the unused alternative and can be reached
before that alternative's far pole. The resulting interval has
signed cost at most \(-c_0p/2\). These new approaches remain
private because we retained only one request on each unused
alternative. Two such stations within \(c_0\epsilon t/2\) of
each other on P give a true cycle interval with upper endpoint
above twice its lower endpoint. The cycle has at least three
edges, so this is impossible. There are only \(O_\epsilon(1)\)
remaining such stations. Apply this at successively smaller
fixed \(\epsilon\) to get (3) after \(o(t)\) deletions.

By (2), the high power at each retained station satisfies
\[
                    t/100<Q\le(2D+1)D+p .
\]
Consequently each station is served by an unused parallel
alternative and \(D\ge c_2\sqrt t\) for a fixed \(c_2>0\).
The associated intervals on P, one per selected alternative,
are laminar in edges. Nested intervals have **strictly** nested
endpoints. At each selected station, for any fixed H, (1) keeps
the true last approach to v and gives a new price congruent to
Q modulo H with upper bound
\[
                          (2H+1+C_1)D+o(t).                   \tag{4}
\]
Only the prefix was changed.

## 4. Locating a dense nested list

Here is the elementary selection needed on P. Given at least
\(\delta t\) laminar intervals of length at least \(c_2\sqrt t\)
with the strict nesting property, after a subsequence there is
a nested chain of w intervals, with all lengths between \(c_3 D\)
and D for some \(D\le t\), such that
\[
           w\ge c_4\sqrt t,\qquad w^2/D\to\infty,\qquad
           \text{outer length minus inner length}\le C_2 w.     \tag{5}
\]
Here and below constants in the subsequence argument are positive
and fixed, though they can depend on the subsequence. We reuse D
for the upper scale of a list. Each retained station has (4) with
this larger D. We may require all chosen stations to be at the
left ends of their intervals by thinning by two and reflecting P.

If at least a fixed positive multiple of t intervals have length at least
\(\eta t\) for some fixed \(\eta>0\) on a subsequence, one of a
bounded number of grid points in edge interiors is covered by a
positive fraction of them. They are nested and give (5) with
\(D=t\). Otherwise keep \(\Omega(t)\) of lengths \(o(t)\)
uniformly by diagonal selection. Their inclusion forest has
\(O(\sqrt t)\) leaves, by the lower length bound and disjoint
interiors. It has at most that many branching nodes. Divide the
nodes into \(O(\sqrt t)\) chains by retaining each parent-child
link whose parent has exactly one child. The total variation
of lengths within these chains is at most t. Indeed the removed
edge portions between a parent and its only child are disjoint
over all such steps. Discarding chains with fewer than a small
constant times \(\sqrt t\) nodes, or with variation larger than
a large constant times their count, leaves a chain with both
bounds. Its outer length D is \(o(t)\). Keep its first half from
the outside. The remaining lengths are comparable to D since the
last retained interval has length at least the original chain
size minus two by strict nesting, and the total variation is at
most a constant times that size. This proves (5).

## 5. A bounded step for the long gains

Suppose \(g_1,\dots,g_n\) are distinct positive integer gains in
\([c_5 D,C_3 D]\) of total range at most \(C_4 n\), with
\(n^2/D\to\infty\). The choices 0 or \(g_i\) are independent.
Then for an integer \(h\le h_0(C_4)\), the attainable sums
contain every multiple of h in \([u,v]\) with
\[
                       u=o(nD),\qquad v=\Omega(nD).             \tag{6}
\]
The bound on h depends only on \(C_4\). This is a small variant
of [the sparse gain calculation](sparse_apex_gains.md), without
a gcd assumption on any one rung.

Choose \(m=o(n)\) with \(m^2/D\to\infty\), for example the
integer part of \((Dn^2)^{1/4}\). Split the sorted gains into
groups of m consecutive entries. Some full group has range at
most \(2C_4 m\) by summing their disjoint ranges. In its first
half pair successive gains. At least a fixed fraction of the
pairs have positive difference at most \(32(C_4+1)\), hence
some single \(h\le h_0=\lceil32(C_4+1)\rceil\) occurs in at
least \(\gamma m\) of the pairs, with fixed \(\gamma>0\).
Use either member of each such pair, yielding a progression of
step h of width at least \(\gamma m\) before bounded deletions.

In the second half find a list of \(\Omega(m)\) entries in one
residue modulo h and in an interval of length at most
\(\gamma m/4\), by bounded subdivision and pigeonholing. Pair
smallest with largest, second smallest with second largest, and
so on. Each difference is a positive multiple of h of size at
most \(\gamma m/4\). The total of these differences is
\(\Omega(m^2)\) by distinctness, since a list of k different
integers has such a total at least \(\lfloor k^2/4\rfloor\).

The lower sum of the coupled choices must have residue zero.
In the two families together group the couples by their lower
member modulo h and drop fewer than h couples per class to
leave group sizes divisible by h. This loses \(O(1)\) couples
and at most \(O(m)\) total width. At the dropped positions
take zero. The first progression still has width above
\(\gamma m/2\). The second family now extends it by all of its
retained differences, as the two translates for each next
couple overlap or adjoin on that lattice. The resulting start
is \(O(mD)=o(nD)\), a multiple of h, and the width is
\(\Omega(m^2)\gg D\).

Group the unused gains outside the m-group by their residue,
into batches of h with at most \(O(h^2)\) losses. Each batch
may give zero or its total, a multiple of h at most \(h C_3 D\).
This extends the progression to (6).

## 6. Closing a power with two real endpoints

For the chain in (5) write the intervals \([x_i,y_i]\), in
order of increasing \(x_i\), with \(y_i\) strictly decreasing.
On P these give disjoint left and right rails. All endpoints
are actual sites. For each interval, an arbitrary transit in
its unused alternative costs exactly \(y_i-x_i\), and meets P
only at the two poles. Distinct unused alternatives are disjoint
outside their poles. On a segment of the left rail take any
consecutive pairs of intermediate indices with no overlap.
At a pair \(i<j\) one may go from \(x_i\) to \(y_i\) through
the unused alternative, return along P to \(y_j\), and take
the other unused alternative to \(x_j\). Instead one may stay
on the left rail. The independent gains are exactly
\[
                               2(y_i-x_j).
\]
These decrease strictly over the disjoint pairs, and lie between
\(2c_3D\) and \(2D\).

To control the period *before* choosing the endpoints, partition
the w records into J consecutive blocks of almost equal size,
for any fixed sufficiently large J. Call a block good if its
total endpoint variation (decrease of length) is at most
\(4C_2 w/J\). At least three quarters of the blocks are good
by (5). Pairing consecutive indices within a good block yields
\(n\sim w/(2J)\) gains of range at most \(8 C_2 w/J\), so one
may use \(C_4=32(C_2+1)\) independent of J in §5. In particular
\(n^2/D\to\infty\).

Fix H equal to the least common multiple of \(1,\ldots,h_0(C_4)\).
Now choose \(J>16(H^2+1)\) fixed. Take a candidate endpoint
from every other good block, skipping one good block between
successive candidates. Two candidates i,j in increasing order
have the same
\[
                           (x_i\bmod H,\ Q_i\bmod H)
\]
because there are more than \(H^2\) candidates. Use a whole good
block strictly between them for the varying gains. Use the two
end arms with prices \(a_i,a_j\) given by (4). With the starting
left segment they form a simple cycle through v. All intermediate
substitutions are simultaneous and avoid the selected end arms,
which do not visit the far poles of their alternatives. The
cycle baseline
\[
                  b=a_i+a_j+x_j-x_i\equiv 2Q_i\pmod H
\]
satisfies \(b=O_H(D+w)+o(t)=o(nD)\) by (5), since also
\(nD=\Omega(t)\).

By (6) the available simple cycles include every number in
\([b+u,b+v]\) of residue \(2Q_i\bmod h\), for some \(h\mid H\).
As \(Q_i>t/100\) is a power of two, its double is divisible by
the entire two-part of h for large t. On the odd part, the
powers in this residue have bounded successive ratios, by
periodicity of doubling modulo that fixed odd integer. More
explicitly use exponents congruent to
\(1+\log_2 Q_i\) modulo the multiplicative order of two on the
odd part, taking period one if that part is one. Once above
the two-part exponent these give the required residue even
when the exponent is below \(1+\log_2 Q_i\). The ratio bound
is uniform for \(1\le h\le h_0\). The lower endpoint is
\(o(nD)\) and the upper endpoint \(\Omega(nD)\), giving a
dyadic. This contradiction proves both versions.

## Limits

The result concentrates a linear number of individual large
decorations in an exact through network. It still allows a bare
path with large two-lead decorations at every interior site.
It does not control nonconstant through menus by itself. A power
spoke of high price through a disused parallel branch was never
counted as a high-price terminal decoration without the separate
test of its prefix. No formal verification is asserted.

The [local checks](check_exact_decorations.py) and
[receipt](check_exact_decorations.txt) cover finite nested prefixes,
residue-preserving shortening, matching collisions and the offset
and width arithmetic of the gain couples.

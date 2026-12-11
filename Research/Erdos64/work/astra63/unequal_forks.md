# Unequal binary forks at every depth

**Computer-assisted result, 11 December 2026.** Use arbitrary disjoint leaves,
each a finite connected simple graph with two distinct nonadjacent bivalent
ports, every other vertex cubic, and a 3-vertex-connected cap obtained by
adding the port edge. At each internal node take a fresh \(K_4-st\) with
ports \(s,t\), replacing **both** edges at \(s\) by the two children,
each with one joining edge at each end. Keep the other three edges.
Allow any finite full binary tree, arbitrary port orientations and
different leaf orders, spectra and depths.

If the resulting graph has no simple cycle of length \(2^k, k\ge2\),
its longest terminal path has length **at least \(2d+1\)**, where \(d\)
is its terminal distance. This closes the gap between
[the small-distance test](../shore_push/MixedForkStates.md) and
[the large-distance bound](../shore_push/MixedForkEntropyAudit.md).
It also holds for an arbitrary series of such trees, separated by single
edges or port identifications, since the excess over twice the distance
adds with loss one per joining edge. No reduction of arbitrary donors,
or of Erdős #64, to these constructions is asserted.

The proof uses rescaling by powers of two, a local charge bound
and a short computer-assisted classification by path length. The
historical four-pole catalog and ordinary-pole log referenced by the
earlier work were absent here. This proof replaces those inputs and
does not need the repeated-fork exclusion, its weighted circumference
bound, or any historical graph census.

## Physical lengths and inputs

Write \(S\) for the set of lengths in edges of simple port paths.
In one fork the transit set is \((S_1\cup S_2)+\{3,4\}\).
The graph contains cycles of every length in
\(S_1+S_2+\{5,6\}\). The two replaced arms meet only at \(s\).
At their far ends one may close by the edge or by two edges through
\(t\). Every choice uses private child vertices. In particular,
for two descendants \(m\) levels down, in opposite child branches,
their paths of lengths \(p,q\) realize all cycle lengths in
\[
                   p+q+[6m-1,8m-2].
\]
The other \(2(m-1)\) forks contribute independent shifts of 3 or 4.
A path of length \(p\) also gives every transit \(p+[3m,4m]\).

For a leaf put \(a=\min S,\ b=\max S,\ \delta=b-2a\). We will prove
\[
 b\ge19,\qquad \delta\ge3,\qquad X\ge a-2\delta-6=5a-2b-6,
 \qquad a+3i,\ b-i\in S\quad(0\le i\le X)
\]
for a nonnegative integer \(X\), with some additional short-menu
conditions below.

## A local calculation without an order cutoff

The checker [fork_ears.cpp](fork_ears.cpp) starts with one longest
path between specified ports \(s,t\) of a simple 2-connected graph.
It checks the following three statements.

1. With \(s,t\) bivalent, all others cubic, and no dyadic cycle,
   the maximum path length is at least 19.
2. With a third bivalent port, all others cubic, and no dyadic
   cycle, suppose the maximum between the specified pair is at most
   14. The three port-pair spectra, up to permutation, are as follows.
   Each interval is complete.

   | Order | Spectra |
   |---|---|
   | 3 | \([1,2],[1,2],[1,2]\) |
   | 7 | \([2,6],[2,6],[3,6]\) or three copies of \([2,6]\) |
   | 15 | \([3,14],[3,14],[5,14]\) |

3. For four distinct exits of a middle piece, the small-charge
   table and passage properties in the next section hold. This
   uses the same third-port test with all dyadic cycles through
   \(t\) permitted and the maximum specified path length at most 13.

Here is the coverage argument. Give the initial path labels
\(0,\ldots,b\), with the prescribed ports \(0,b\). Each initial
site lacks one incidence to reach its target degree. One interior
site may instead be marked as the third port, when needed. Every
new ear interior site has the same choice. Pick any remaining
unresolved site \(u\). In any completion, either it is the third
port or its missing edge starts an open ear to a distinct unresolved
site \(v\). For an outside neighbor, use connectivity of the real
graph after deleting \(u\) and stop at first contact with the
current chart. All other vertices of the ear are new. If no
unresolved sites remain the graph is saturated, so no connected
extension is possible.

The chart with a temporary \(st\) edge is 2-connected from the
start and remains so under adding ears. Thus some pair of disjoint
paths links \(s,t\) to \(u,v\) in some order by Menger, allowing a
trivial path at a shared site. Such a pair cannot use the temporary
edge. For **each** disjoint access pair of total length \(j\), the
new ear length is at most \(b-j\). The code finds the minimum of
these upper bounds by enumerating a simple path from \(s\) avoiding
\(t\) and then a path from \(t\) disjoint from its whole vertex set.
Every old \(u\)–\(v\) path can close with the ear. Exclude the
corresponding dyadic sums, ignoring paths through the exempt hub
in test 3. Exclude a length-one ear duplicating an edge and, in
test 3, a direct edge from either left exit to the retained hub.
The latter would be a port overlap treated separately. The third
port is likewise never marked at a hub neighbor in this test.

Choosing the site with the fewest available options only changes
branch order. All possible lengths, opposite sites and third-port
choices there are retained. New interior vertices are ordered along
the ear, requiring no other labels. The access bound and termination
tests use physical simple paths. The computation terminates with
peak chart orders 34, 32 and 30. Any attempt to overflow a 64-bit
mask aborts the check. The final spectra and turn properties are
checked by fresh simple-path enumeration. In checks against a separate
labeled degree-sequence enumeration through order seven, the sets of
completed graphs agreed up to relabeling of cubic vertices. Here
the comparison used 2-connectivity after adjoining the temporary
edge, as the ear test can retain graphs with this weaker property.
At order seven the two three-port modes gave four and nine classes.

## Local graph inequalities

We use only the rooted linkages, nested cut decomposition and local
inequalities of [the historical written argument](../shore_push/NarrowThreeConnectedExclusion.md)
at revision `becce34`. In particular, the decomposition itself
requires no bound on \(b\). In the cubic 3-connected cap the proper
cyclic three-edge cuts through the marked edge are nested by
uncrossing. After deleting the marked edge they give two-edge seams
between consecutive pieces. A real transit uses one of the two edges
of each seam, and paths chosen at fixed exits of distinct pieces
are compatible.

If there are no such cuts, take \(X=0\). For \(a\ge3\) the
parents of the marked edge are disjoint. The three-lane linkage
gives \(b\ge3a-4\). Indeed the chart has three internally disjoint
parent-to-parent lanes each at least \(a-2\), concatenating with
two outside edges into a simple terminal path. At \(a\le7\) use
also \(b\ge19\) by test 1, applicable since deleting one edge of
a 3-connected graph preserves 2-connectivity. Thus \(\delta\ge3\)
and \(a-2\delta-6\le0\). In fact \(\delta\le4\) is impossible
here. The only numeric option would be \(a=8,b=20\), with
three length-six lanes. The two outside lanes with their four
terminal incidences give a 16-cycle.

In the serial case let \(k\) be the number of seams. At an end
piece write \(d_i,B_i\) for the two minimum and maximum lengths
from the root to exit \(i\), \(D=d_0+d_1\), and
\(E=B_0+B_1-2D\). The linkage inequality gives \(E\ge D-4\).
If \(E\le7\), then \(2\min B_i\le 3E+8\le29\). The end piece
is 2-connected by removing the hub from its 3-connected cap.
Test 2 applies. A fifteen-site end has charge at least 12. Thus
each end is a triangle of charge zero, a seven-site end of charge
two or four, or has charge at least eight. In particular
\(D-2E\le2\), with equality only at a triangle, and \(D-2E\le-4\)
for every end outside these first two orders. A triangle or
seven-site end gives a one-step variation at either extreme of
any transit using it.

For a middle piece take the two sums of minimum cross distances
on the two matchings, writing \(m_i\le q_i\) for their sorted
values. Let \(B^*\) be the larger of the two corresponding sums
of maximum lengths. Use
\(E_i=B^*-2m_i-2\ge q_i-2\) by the linkage inequality.
The two complementary tracks through independent minimum
matchings and then through independent maximum matchings give
\[
 2a\le2k+\sum_{\rm ends} D+\sum_{\rm middles}m_i,\qquad
 B=\sum_{\rm all} E_i\le2\delta+2.
\]
For the second inequality use \(2b\ge2k+\sum_{\rm ends}(B_0+B_1)
+\sum_{\rm middles}B^*\) and \(k-1\) middles. The two tracks
need not be disjoint from each other. A rung is a two-site
double overlap, with \(m_i=E_i=0\).

For a nonrung \(E_i\ge1\). Here are all possibilities with
\(E_i\le6\), writing order and \(m_i\) in each entry.

| Charge | Possible \((\text{order},m_i)\) |
|---|---|
| 2 | \((4,1)\) called \(Z\), or \((6,3)\) called \(U\) |
| 4 | \((6,2),(8,4)\) |
| 6 | \((8,3)\) |

To verify the table for four distinct exits, some row or column
of the maximum-length matrix has both entries at most
\(\lfloor B^*/2\rfloor\). Otherwise entries exceeding this bound
meet every row and column of a two-by-two matrix, yielding a
contradictory matching. Orient this row on the left. Delete the
left hub from the 3-connected piece cap. The remaining graph is
2-connected, with three bivalent ports consisting of both left
exits and the right hub \(t\). The maximum from the selected left
exit to \(t\) is at most
\(1+\lfloor B^*/2\rfloor\le13\), since
\(B^*=2m_i+2+E_i\le3(E_i+2)\).
Only cycles through \(t\) can be dyadic. Test 3 therefore covers
this graph. It deletes \(t\) at completion and checks all four
cross menus in the actual middle. The lower bound \(E_i\ge1\)
here follows from \(q_i\ge3\), since four unit cross edges give
a square.

For a single overlap \(w\), its unique physical neighbor \(z\)
and the other two exits \(x,y\) are three distinct ports in the
2-connected remainder. This follows by cutting off the hub
triangle as in the linked local inequalities. Write \(d,B\) with
subscripts for the minimum and maximum lengths there.
Then \(m_i=d_{xy}\), \(q_i=2+d_{zx}+d_{zy}\ge4\), and
\(B_{zx}+B_{zy}\le E_i+2d_{xy}\le3E_i\).
Thus test 2 suffices. Its triangle gives \(Z\), a seven-site
remainder contributes only the possible charge-six entry, and
the fifteen-site one has charge greater than six.

A turn joins the two exits on the same side. Both turn sets
of \(Z\) are \(\{2,3\}\). It has disjoint cross passages with
total one or two, including a trivial path at the overlap.
Test 3 checks that the turn sets of \(U\) are \(\{3,4\}\) and
\(\{2,3,4\}\), and that simultaneous disjoint cross passages
exist with total three. Each cross menu of \(U\) is either
\(\{1,4,5\}\) or \([2,5]\). Every charge-four cell has turns
of lengths three and five on each side.

## Counting the six-site cells

Call \(U,Z\) low cells. Two consecutive rungs give a square.
A rung next to a triangle gives a square, and a rung next to
a charge-four cell or a seven-site end gives an 8-cycle via
its turn of length five. Two adjacent low cells with no rung
give an 8-cycle by their length-three turns. A low and a
charge-four cell cannot be adjacent for the same reason.
Two more useful exclusions are

* rung–\(Z\)–rung, giving length eight by four joining edges,
  two unit turns and a disjoint passage pair of total two,
* rung–\(U\)–rung–\(U\)–rung, giving length sixteen by eight
  joining edges, two unit turns and two disjoint pairs of total
  three. At the middle rung the two passages are trivial.

These cycles are simple. Either orientation of the paired
passages works since the two outside turns connect the tracks.

First, \(B\le6\) is impossible. A seven-site end cannot face
a rung, a low or charge-four cell, or another seven-site end,
by the turns just listed. It cannot face a triangle by turns
five and one, or a charge-six cell by budget. Thus both ends
are triangles. Without a nonrung, the neighboring triangle or
rung gives a square. A charge-six cell would be the only nonrung
and the total order would be 14, contrary to \(b\ge19\).
Neither \(U\) nor a charge-four cell can face a triangle, by
turns four and two or five and one. So the outer nonrungs
are \(Z\). At most three low cells are possible. With one or two
the total order is at most 16. With three the two intervening
rungs are forced. Close across the triple using eight joins.
For middle \(Z\) take two turns of three and a pair of total
two. For middle \(U\) use turns two and three and a pair of
total three. Both give 16. Hence \(2\delta+2\ge B\ge7\), so
\(\delta\ge3\).

Now let \(W\) count nonrungs and \(R\) rungs. There are
\(z=W+1-R\) gaps without a rung, including end gaps. Since
\(k=W+R+1\), the displayed two-track bounds give
\[
 2a\le2B+4+\sum_{\rm ends}(D-2E)
               +\sum_{\rm nonrungs}(4+m_i-2E_i)-2z.
\]
Each \(U\) contributes three, each \(Z\) contributes one,
a charge-four cell contributes at most zero and all other
nonrungs contribute at most minus one by the table and
\(m_i\le E_i+2\). Let \(X\) count the \(U\)'s.

Group consecutive low cells into runs, ignoring intervening
rungs. Every internal gap in a run has a rung. A run of length
four is impossible since its middle two cells must be \(U\)
by the first extra exclusion and then violate the second.
A run of length two or three has at least one empty boundary
gap, by the same two exclusions. Thus the run contributes at
most one after setting aside two per \(U\) and charging two per
empty boundary gap. These gaps are distinct across runs. Each
nonfinal run is followed by a nonrung of charge at least six,
since a charge-four cell could neither touch the run nor face
a rung. Its contribution absorbs this one. Hence
\[
            2a\le 2B+4+4+2X+1\le4\delta+13+2X.
\]
Integrality gives \(X\ge a-2\delta-6\). In each of those \(X\)
cells a shortest transit can be lengthened by three at fixed
exits and a longest one shortened by one. The choices in
different cells are independent. This proves the claimed
increments.

## Additional ordinary leaf conditions

* If \(\delta\le6\) and either \(\delta\le4\) or \(b<3a-4\), the
  leaf is serial by the primitive bounds above. Since
  \(B\le14\), some end is a triangle or seven-site end. Thus
  \(a+1,b-1\) occur.
* For \((a,b)\) among \((16,39),(16,40),(32,80),(33,80),(35,84)\)
  the leaf is again serial. Either \(X>0\), supplying \(a+3,b-1\),
  or a triangle or seven-site end supplies \(a+1,b-1\). For
  \((35,84)\) the former is required.
* When \((a,b)=(14,32)\) there is both a small end and \(X>0\),
  giving \(a+4\) by independent variation.
* For \((8,24),(14,35),(11,28)\) use a pair of lengths \(t,t+2\).
  The [two-apart theorem](general_steps.md) applies to the marked
  edge of the actual 3-connected cap. Deleting that edge gives
  the square-free leaf. We branch over every possible \(t\).

For the second and third bullets suppose \(X=0\). Each \(Z\)
borders a gap without a rung by the first extra exclusion.
Two \(Z\)'s cannot share such a gap since they would touch.
Thus the nonrung sum minus \(2z\) is nonpositive, strictly negative
when \(W>0\). Equality would require \(z=0\) and every nonrung of
charge four with \(m_i=4\), impossible next to a rung. Hence
\(2a\le4\delta+12\), excluding \((35,84)\). Equality for
\((14,32)\) needs \(W=0\), both ends triangles, and total
charge \(2\delta+2=10\), impossible. Without a triangle or
seven-site end we instead have \(2a\le4\delta\). Equality requires
\(W=0\) and both end charges eight by \(D\le E+4\), hence
\(2\delta+2=16\). This is incompatible with every remaining
listed pair, all of which have \(a\ge2\delta\) and none of which
satisfies both equalities.

## Rounding and sampling levels

Assume all root transit lengths lie in \([d,2d]\). For \(d\ge115\)
choose the smallest power of two \(m\ge1\) such that \(d/m\le115\).
Then \(58\le n=\lceil d/m\rceil\le115\).
Replace a physical length \(p\) by \(P=\lceil p/m\rceil\).
The rounded root lengths lie in \([n,2n]\).

Build a finite sampled tree from the root. If a real leaf is less
than \(m\) steps down, choose one and stop this branch. Otherwise
choose two descendants exactly \(m\) levels down, one in each child
branch, and continue in both. A sampled internal node inherits
the union of the child menus shifted by 3 and 4, since these
come from physical shifts \(3m,4m\). Every mixed sum \(P+Q+6\)
must avoid the dyadics. Indeed writing \(e=mP-p, f=mQ-q\)
gives \(0\le e,f\le m-1\), so
\[
 m(P+Q+6)=p+q+6m+e+f\in p+q+[6m-1,8m-2].
\]
This is a physical simple cycle of dyadic length whenever its
rounded sum is dyadic. No projected walk is used.

For a sampled leaf with actual leaf extrema \(a_0,b_0\) at residual
depth \(r<m\), set
\[
 a=\lceil(a_0+3r)/m\rceil,\qquad b=\lceil(b_0+4r)/m\rceil.
\]
Then
\[
 5a-2b\le(X+6+7r+5(m-1))/m\le X/m+12.
\]
Take \(x=\max(0,5a-2b-12)\).
For every \(0\le j\le x\), the original increments at \(i=mj\le X\)
give the rounded lengths \(a+3j,b-j\) with the same residual
shifts. These are the only leaf requirements used in the scaled
test. Here \(a,b\) can be interior values of the actual sampled
node's rounded menu.

One window, \(n=113\), needs a different starting depth. In this
case \(m\ge2\), and a physical subtree rooted \(m/2\) levels down
exists. In fact any original leaf at depth \(h\) satisfies
\(a_0\ge d-3h, b_0\le2d-4h\), hence
\(\delta\le2h\). Also \(a_0+3X\le b_0\) and
\(X\ge a_0-2\delta-6\) imply \(2a_0\le7\delta+18\).
Consequently \(2d\le20h+18\). All transit lengths at
that subtree lie in \([d-3m/2,2d-2m]\) by the two extreme shifts.
If \(112<d/m\le112.5\), use the rounded window \([111,223]\).
If \(112.5<d/m\le113\), use \([112,224]\). Restart exactly the
same sampling argument in this subtree.

## Exhaustive calculation

[unequal_forks.cpp](unequal_forks.cpp) tests ordinary windows
\([d,2d]\) for \(1\le d\le114\), rounded windows \([n,2n]\)
for \(58\le n\le115, n\ne113\), and the extra rounded
\([111,223]\). All return the empty family.

For a window \([L,H]\) at depth zero, every length at depth \(h\)
is in \([\max(0,L-3h),H-4h]\), so no depth above
\(\lfloor H/4\rfloor\) is needed. At each depth insert all
mandatory leaf sets described above with endpoints in the window.
For ordinary leaves take \(a\ge2,\ b\ge19,\ b\ge2a+3\) and the least
nonnegative integral \(X\) allowed by the increment inequality.
If \(a+3X>b\) the proposed endpoints are impossible. Apply the
additional leaf conditions only in ordinary mode. In scaled mode the
analogous endpoint test follows from the chosen physical leaf.

Add every union of two child sets translated by both 3 and 4,
unless some cross sum plus 5 or 6 is dyadic in ordinary mode,
or plus 6 is dyadic in scaled mode. Retain inclusion-minimal sets.
Inductively every real menu contains a retained set. Replacing
either child by a subset cannot create a forbidden sum, and the
translated union only shrinks. If one set can pair with itself,
the self-union suffices for every pair involving it. This is a
relaxation even if the self-pair has no physical realization.
The checker also compares all its intermediate antichains for
forty small windows with direct all-pairs, absolute-length checks
sharing just the source rules. Twenty of those relaxed small
windows have a nonempty root, so the check exercises positive
and negative outcomes.

## Replay

Run in this directory with assertions enabled.

```sh
for test in fork_ears unequal_forks
do
    g++ -std=c++17 -O3 -Wall -Wextra "$test.cpp" -o "/tmp/$test" && "/tmp/$test" || exit 1
done
```

The ear counts below include repeated labeled completions. In the
four-port mode they count all complete candidates before inspecting
the charge window. No ordinary graph completed. Each possible
leaf class above is covered by the written linkage reduction and
the two programs.

```text
2 ports, calls 141700, full 0, peak 34
3 ports, calls 73949, full 9, peak 32
4 ports, calls 71266, full 94, peak 30
40 small comparisons, nonempty 20
114 ordinary windows empty
57 scaled windows empty
shifted window [111,223] empty
```

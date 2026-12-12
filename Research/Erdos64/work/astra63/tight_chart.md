# Three rigid segments with one missing predecessor

Use the [first disjoint interval](fork_disjoint.md) with
both arms bare and no rung. Its four distinct ports are
inputs \(c,d\) and exits \(x,w\). The interval \(E\) omits
\(cd,xw\). Its completion by these two edges is 2-connected,
and its [separation and one-deletion properties](disjoint_core.md#the-intervals)
hold. All degrees off the ports are at least three, and those
at the ports are at least two by the [charts](chart_ports.md).
Include a vertex \(s\) joined to \(c,d\) for the prefix.
The prefix has no square or octagon. Use the two-contact bounds
of [two predecessors](two_predecessors.md#getting-to-two-disjoint-pairs)
for private pieces with nonempty interior, 2-connected completion
by the contact edge and minimum degree three in the interior.
Their maximum is at least twice their minimum, at least nine
above their minimum, and [at least fourteen](spare.md#replay-and-independent-checks).

For a finite nonempty family of lengths \(L\) set
\[
       \widehat L=\max L+{\bf1}_{\max L-1\in L}.
\]
This is [gap transport](gap_transport.md) with just deficit
one forbidden and half weight. Among simple paths in the prefix
from \(s\) to \(i=x,w\), let \(U_i\) denote the unrestricted
maximum and \(F_i,f_i\) the maximum and minimum avoiding
the other exit. Hats on maxima apply the displayed adjustment
to the corresponding families.

**Claim.** Write \(Z=f_x+f_w,\ W=\max_i\widehat U_i\).
Then
\[
  \widehat\Phi=W+\min_i\widehat F_i-2Z>2,\qquad
  \widehat\Psi=\widehat U_x+\widehat U_w-2Z>3.
\]
In particular \(\widehat O=\min(\widehat\Phi,\widehat\Psi-1)>2\).

## Reduction to three segments

Choose \(x\) minimizing \(\widehat F_i\). Put \(f=f_x,p=f_w\),
\(j=F_x-f,\ k=\widehat F_x-f\). As in the
[short-prefix table](bare_one_four.md#the-short-prefixes),
the two charts give
\[
 U_x\ge f+2p-2,\qquad U_w\ge 2f+p-2 .
\]
If either ordinary maximum is at most thirteen, the same table
applies. Each of the four maxima there has its predecessor.
Adding **one** to each, the pairs
\((\widehat\Phi,\widehat\Psi)\) in table order are
\((4,6),(5,6),(7,8),(4,6)\), proving both claims in this case.
Otherwise \(\widehat\Psi\le3\) is impossible since it forces
\(Z\le7\) and \(U_x+U_w\le17\). Suppose \(\widehat\Phi\le2\).
Then
\[
 14\le W\le f+2p+2-k,\qquad f\le p+4-k,\qquad
 W\le3p+6-2k,\qquad k\le4.                              \tag{1}
\]

First suppose \(j\le2\). In the chain of all \(c,d\) paths
in \(E-w\), containing \(x\) by the other chart, no path
from \(x\) can visit both inputs. Indeed the difference in
the clean lengths obtained at those two visits would be at
least three, since \(cd\) is absent and a two-edge route
closes a square with \(s\). Hence both leaves have interiors
missing \(x\). In a single block a fan gives the forbidden
order, and from within a leaf a fan through its mark followed
by the rest of the chain does the same.

Use the [two-leaf construction](fork_disjoint.md#two-leaves-away-from-x).
Every contact from a leaf interior to \(w\) can be used
in a traversal of order \(x,d,w,c\) or \(x,c,w,d\).
Each is direct, since varying a nonedge changes the length
by at least nine, whereas (1) allows excess at most \(4-k\)
over \(f+2p-3\) in the interval. The mark-to-junction
lengths vary by at most \(j\), by a fixed continuation to
\(x\), and internal bivalents of each leaf see \(w\).
Two bridges give a square through \(s,w\), since each
mark needs a second neighbor. A nonbridge must be T, A
or C of the [width-three list](apex_width_three.md). Thus
\(j>0\), and \(p\le4\) since a mark reaches a neighbor of
\(w\) within two edges in the block. All three types have
consecutive lengths. At \(j=1\) only T works and gives
\(p\le3\), contradicting (1) with \(k=2\). At \(j=2\)
the consecutive pair forces the middle length, thus
\(k=3\) and \(p\ge5\), also impossible.

Consequently \(k\in\{3,4\}\). Use local parameters
\[
 a=f-1,\qquad b=p-1,\qquad m=a+2b+4-k.
\]
We have \(1\le a\le b+4-k,\ b\ge4,\ m\ge13\).
Every simple path in \(E\) from either input to either
exit has length at most \(m\), even when visiting the
other input or exit. Avoiding the other exit, its length
lies in \([a,a+k]\) at \(x\), and is at least \(b\) at \(w\).

Name the marks so there is a traversal \(x,d,w,c\). Index
its three segments **from the inputs**, as
\[
 A:d\to x,\quad B:d\to w,\quad C:c\to w .
\]
Their lengths are \(a+e_A,b+e_B,b+e_C\) for nonnegative
integers with sum of extras at most \(4-k\). All traversals
in this order have the same length. Indeed, at \(k=3\)
both excesses zero and one would give consecutive lengths
ending at \(m+1\) after adjoining the arm, violating
\(W\le m+1\). At \(k=4\) this is automatic.

## A uniform bound on the second scale

An ear is a chord or a path between two chart sites with
interior off the chart. By replacing a subpath, **every
ear with ends on the same segment has length exactly their
separation**. No component off the chart has three contacts
on that segment. Otherwise take a tree in the component
joining three contacts as leaves. The sum of the first-middle
and middle-last path lengths exceeds the first-last length
by twice the middle branch, impossible. The cap implies at
least two contacts for each component and 2-connected completion
for a component with exactly two contacts, by the one-deletion
test. Such a component cannot have its contacts on one segment
by spread nine.

Suppose \(b\ge11\). Examine the three internal vertices
\(B_\beta,C_4,C_5\), where \(\beta=b-1\).
There is no ear between \(B_i\ne w\) and \(C_j\ne w\)
if either index is at least four. Following \(A\) from \(x\)
to \(d\), then \(B\) to the ear and \(C\) back to \(c\)
gives a clean path longer than \(a+k\).
This includes \(i=0\), the vertex \(d\). The common endpoint
\(w\) counts as a site on either segment.

Each of the three vertices needs an extra incidence.
There is no chord within a segment by rigidity. Any component
providing such an incidence must meet \(A-\{d\}\), since
otherwise it has only contacts on a single segment. Thus each
of the three vertices has an ear to a positive index of \(A\).
Any three such ears, one from each site, are disjoint off
the chart. A common component would either join \(B_\beta\)
to a selected \(C\) site or give a nondirect ear between
consecutive sites on \(C\).

Write \(\alpha_B,h_B\) for the index and length of a selected
ear from \(B_\beta\) to \(A\). For an ear from \(C_\gamma\),
\(\gamma=4,5\), write \(\alpha_\gamma,h_\gamma\).
The clean upper bound from \(x\) back to \(d\) via the first ear
gives
\[
      \alpha_B\ge e_A+\beta+h_B-k\ge e_A+b-k .
\]
We must have \(\alpha_\gamma\ge\alpha_B\). Otherwise go
from \(x\) via the first ear to \(B_\beta\), back to \(d\),
along \(A\) to \(A_{\alpha_\gamma}\), then by the other ear
to \(C_\gamma\) and back to \(c\). This is simple by the
strict ordering and has length at least \(\beta+\gamma+2\),
greater than \(a+k\) since \(a\le b+4-k\).
The clean lower bound from \(x\) to \(c\) via the second ear
alone gives
\[
           h_\gamma\ge \alpha_\gamma-e_A-\gamma .
\]
If \(\alpha_4\ne\alpha_5\), the two ears with \(C_4C_5\)
can replace the segment between their feet in the clean
path \(A\) from \(x\) to \(d\). This detour avoids \(w\)
and need not preserve the traversal. Hence
\[
  |\alpha_4-\alpha_5|+k-e_A\ge h_4+h_5+1
       \ge \alpha_4+\alpha_5-2e_A-8 .
\]
Thus twice the smaller index is at most \(8+k+e_A\),
contradicting the lower bound \(2(e_A+b-k)\).
Consequently **all** ears from these two \(C\) sites to
\(A\) end at one vertex \(u\).

In particular \(h_4\ge b-k-4\ge3\), so \(C_4\) cannot
have a chord. Take a component supplying its extra incidence.
It sees \(u,C_4\) and at most one other site \(v\) on \(C\),
possibly \(w\). Without \(v\), spread nine would contradict
the clean range from \(x\) via \(u,C_4\) to \(c\).
Take this component with the incidences at \(C_4,v\), omitting
\(u\). All \(C_4,v\) paths here have equal length by rigidity.

There is nothing hanging off the block chain of these paths.
Such a component with chain attachment \(y\) would have to see
\(u\) by 2-connectivity of the cap. Its only contacts would
be \(u,y\). Vary the passage from \(u\) to \(y\), then take
a fixed route from \(y\) to \(C_4\) in the chain, avoiding
\(v\). Here \(y\ne v\) since the original component stays
connected without its contacts. This again contradicts the
clean range. Every nonbridge block in the chain would have
rigid lengths between its chain ends, with all other bivalents
adjacent to \(u\), impossible by the [common-neighbor lemma](rigid_routes.md).
Thus it is a path, and its first internal vertex sees \(u\)
by degree. This gives \(h_4=2\), a contradiction. We have
proved \(b\le10\).

## Finite verification

The [search](check_tight_chart.py) starts with exactly the
three segments in every range above, for \(4\le b\le10\).
The partial interval with \(cd,xw\) added stays 2-connected.
Initially two cycles share a path. Every extension adds a
chord, ear or tripod with distinct old feet and new interior.
Test each proposed ear separately in the physical graph with
the cap edges **absent**. Keep the upper bound \(m\), the
clean bounds \([a,a+k]\) at \(x\) and lower bound \(b\) at
\(w\), and forbid squares, octagons and \(c,d\) paths of
length two or six. These constraints hold initially. Length
one is forbidden for duplicate edges and the omitted cap edges.

Each new ear is used by some crossing. Subdivide both cap
edges once and join the subdivision sites. A cycle through
this join and an ear edge exists by 2-connectivity. Its
physical part is a simple crossing using the entire ear.
Thus testing lengths through \(m\) suffices. The [path
routine](small_matching.py) requires a jump when first
visiting either foot and consumes both feet, adding the
ear length to the remaining cost. Every new crossing or
\(c,d\) path is obtained this way. New cycles use the ear
and one old path between its feet. Testing all three pairs
for a tripod suffices since any new path between old sites
or new cycle uses exactly two arms.

Choose a site with deficient degree (below two at ports,
three elsewhere) with fewest options. In any realization
a missing incidence there is a chord or enters a component
with at least two old feet, by 2-connectivity of the target cap.
With at least three feet choose a tree to any three of them
including the selected site, using one incidence per foot.
The minimal subtree is a tripod with positive integer arms,
enumerated from the three pair sums. With exactly two feet,
the piece satisfies the private bounds above by the one-deletion
test. Its shortest through length \(h\ge2\) passes the ear
test, as does a length at least \(\max(2h,h+9,14)\). Add
just the shortest ear. These alternatives cover every target,
allowing arbitrary later incidences at old vertices. Within a
row only identical labeled adjacency lists are merged. Each
extension adds edges. Encountering **any** degree-complete
state stops with an error, so no maximality or further
connectivity test is needed.

With Python 3 and g++ supporting C++17 run

~~~sh
set -e
python3 -B check_tight_chart.py > /tmp/chart64
diff -u tight_chart.txt /tmp/chart64
python3 -B check_tight_chart.py --audit > /tmp/direct64
diff -u tight_chart.txt /tmp/direct64
~~~

Both runs matched the [log](tight_chart.txt), with 251 rows,
4,364 states, 4,113 extensions and largest visited order 45.
The [direct auditor](tight_physical.cpp) inserts physical
paths and adds \(s\) to test cycles. It agreed on all
791,157 sets of allowable lengths. It shares the search tree,
so coverage relies on the argument above. No degree-complete
state exists. This proves the claim.

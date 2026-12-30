# Private pendant arms and the length needed to expose them

30 December 2026 UTC. Use [the surviving incidence graph](healthy_core.md)
with \(G\) 2-connected and dyadic-free of order at most the one-defect
minimum \(N\). The nonempty set \(H\) of \(h\) actual sites includes every
deficient vertex. The physical cycle band \([L,K]\) is absent, with
\(K\) sufficiently large as in that argument. Write \(X=G-H\). Let \(C\)
be the union of **whole actual classes** whose centers survive the
incidence 2-core, before any edges of the suppressed graph \(Q\) are
discarded. All statements below are degree-independent.

## A unit change with one fixed exit

At each \(x\) of degree two in \(C\) without a direct edge to \(H\),
choose a component \(U\) of \(X-V(C)\) incident to \(x\). It exists
by the full degree at \(x\). It meets \(C\) only through \(x\), by
the incidence-tree description, and sees \(H\) since otherwise \(x\)
would cut it off in \(G\). Distinct bases have disjoint hanging parts.
Keep \(U\), all its incidences to \(x,H\), and fold its label ends in
\(H\) to one extra site \(z\). This graph \(A\) has order strictly
below \(N\), since other core sites are omitted. The interior \(U\)
has circumference below \(L\) and its sites retain full degree on
success. Success means simplicity and dyadic avoidance.

At success one can select **one physical last edge** \(v h'\) with
\(h'\in H\), so the menu of simple \(x,h'\) paths through \(U\) ending
in this edge has a unit change. Indeed \(1\le d_A(x),d_A(z)\le2\)
by [terminal omission](terminal_omission.md). If one terminal had
degree at least three, pruning the other if a leaf would leave an
impossible smaller one-defect graph. There is no \(xz\) edge.

* If \(d_A(x)=2\), choose any neighbor \(v\) of \(z\). In \(A-z\)
  the roots \(x,v\) have degree at least two. Only a possible second
  neighbor of \(z\) may be bivalent elsewhere.
* If \(x\) is a leaf with neighbor \(u\) not adjacent to \(z\), use
  the roots \(u,v\) in \(U\) for any neighbor \(v\) of \(z\). The
  same degree conditions hold.
* If \(x\) is a leaf and \(u\) sees \(z\), then \(z\) has a second
  neighbor \(v\). Otherwise \(U\) has all sites full except \(u\),
  of degree at least one. Pruning \(u\) if needed contradicts \(N\).
  With this **other** \(v\), use \(u,v\) in \(U\) when \(d_U(u)\ge2\).
  Otherwise let \(s\) be the unique neighbor of \(u\) in \(U\).
  If \(s=v\), then \(U-u\) is full except possibly \(v\) of degree
  at least one, again impossible. So use \(s,v\) in \(U-u\). Both
  have degree at least two and everyone else is full.

In each case apply [the one-spare unit theorem](spare_unit.md) and
restore the fixed prefix of zero, one or two edges and the last
edge \(vz\), unfolded to \(vh'\). The exceptional leaf case explains
the choice of exit. The edge \(uz\) there would permit only \(xuz\).

Writing \(p\) for the maximum **at the selected final edge**, the
[prescribed-exit estimate](terminal_omission.md#recovering-the-arm-and-prescribing-a-label)
also gives a real interval of excess at least
\[
                          c p-C_0L\log(2L).
\]
Thus either \(p=O(L\log(2L))\) or the menu has interval excess
at least \(cp/2\). The unit pair and the interval need not use
the same prices. The two alternatives refer to the same physical
support and same final edge.

## Failure count, including openings through the base

A failed fold gives a power path between distinct actual \(H\) sites,
possibly using \(x\). A duplicate gives length two. To count these
failures color their bases with three colors in \(C\), possible
since their induced maximum degree is at most two. For the \(k\)
bases of one color enlarge the cut \(H\) by all their actual
neighbors in \(C\), adding at most \(2k\) sites. This avoids the
bases. In the complement each chosen base with **all** its hanging
parts is now a separate component of circumference below \(L\).
It includes the whole interior of the chosen opening.

By [local path pricing](local_path_cut.md#1-statement-for-paths) on
this enlarged cut the total interval error is \(O(L^{O(1)}(h+k))\).
The projection still has endpoints in \(H\) alone. If \(k\ge h\),
at most \(k/4\) paths above a sufficiently large polynomial price
can fail to have positive interval excess. The other paths above
that price project to a forest on \(H\), by simultaneous lifting of
any simple circuit including a parallel pair. The lower power prices
cost \(O(h\log(2L))\) by projection at each power as in
[the boundary count](healthy_core.md#counting-local-fold-failures-with-a-boundary).
Thus \(k=O(h\log(2L))\). Sum over colors. This proof does not
require different bases to have different core neighbors.

## Exposing all the active sites on a good string

Use the good \(Q\)-edges of [core string pricing](healthy_core.md#pricing-the-core-strings),
with \(P=L^2\) and greedy window threshold \(W=L^{O(1)}\gg P\).
Call a site with a selected successful arm active. On one list of
internal classes \(B_1,\ldots,B_s\) put \(D_i\) equal to the sum
through \(i\) of the maximum port-to-port prices, \(D_0=0\).
Assign an active site inside \(B_i\) the interval
\([D_{i-1},D_i]\) and an active joint the singleton \(\{D_i\}\).
Classes at original branch centers are handled separately, by
keeping their physical trees. A site interior to a string belongs
to no other such string.

Consider active intervals contained in \([2P,D_s-2P]\). If two
of them have a gap \(d\) larger than
\[
                        T=C_1(W+P+L\log(2L))
\]
there is a power opening between their actual labels. In fact
connect the earlier site to its right port and the later one to
its left port at total cost at most \(2P\), taking the empty
approach at a joint. Inside a nontrivial endpoint class a path
can avoid the opposite port by 2-connectivity. A bare class has
no nonport site. The intervening whole links have total maximum
\(d\). All complete successful windows contained there give
independent excess at least \(\eta\) times their price. The end
reservations, unfinished tail and at most two partly intersected
windows cost \(O(W+P)\) in all. Fix the other links at maximum.
Using the two arm intervals, the resulting full interval has
excess at least
\[
                  \eta d-O(W+P)-2C_0 L\log(2L)>0.
\]
No window uses a hanging part for its through choices. All joins
are actual, with the two arm interiors private. Equal final labels
would therefore give a dyadic cycle. Distinct ones give the claimed
power opening, using no further site of \(H\).

Select just one such pair per violating \(Q\)-edge. Buffer the
intervening list, including its endpoint classes, by one extra
whole link on either side, using the incident link outward at an
endpoint joint. The \(2P\) reservations keep the two new outer
ports strictly internal to the original list. Keep all hanging
parts at sites other than those two outer ports. Each region now
has circumference below \(L\), has full \(X\)-stars away from its
two boundaries and contains its opening off the boundary. The
regions of different original \(Q\)-edges are disjoint. The
boundary count therefore discards just \(O(h\log(2L))\) more
\(Q\)-edges.

On every remaining string the middle active intervals have a
common hull of length at most \(T+2P\), by taking the two extreme
ones. All other active intervals lie within \(3P\) of an end.
Expose every link meeting these at most three ranges, including
both adjacent links at an exposed joint when present. Use one
physical spanning tree per exposed class. The total number of
exposed links is \(O(T+P)\) since each maximum is positive, and
each tree has diameter at most \(P\). The at most two remaining
substrings may each be retained as one two-terminal slot. Both
inherit the polynomial-price or positive-excess alternative by
dropping at most two partial windows in each substring.

This gives polynomially many **steps of access** on each original
edge, even to any designated active site inside an exposed class.
The proof does not bound the number of sites in one physical
spanning tree by its diameter. Additional edge discards should
precede the final bounded resuppression, or be included among the
initial losses in its token count.

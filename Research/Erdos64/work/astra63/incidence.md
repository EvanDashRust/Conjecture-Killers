# The marked root has degree at most six

**Written reduction, 2026-12-11.** Let \(G\) be a finite simple triangle-free
graph of minimum degree at least three, with a marked edge \(rw\) and
\(d=\deg_G r\). Suppose \(|V(G)|-1\le 3d+8\) and no simple \(C_4\) or
\(C_8\) avoids \(rw\). Then \(d\le6\), so \(|V(G)|\le27\). No path
threshold, finite replay or minimality assumption is needed.

The starting label argument follows [the inactive-site proof](../shore_push/MarkedRootInactiveMatching.md)
at repository commit becce34c9485c3251fa008afb5a635cc0b16041d.
We keep **all** occurrences of every label and use degrees beyond them.

## Layers and incidence trees

Work in \(J=G-rw\). Write \(S=N_J(r)\), \(m=d-1\), and let \(A\) consist
of all vertices other than \(r\) adjacent to \(S\). Each host in \(A\)
sees exactly one label in \(S\), by triangle and square exclusion.
Every label occurs at least twice. Write \(|A|=2m+e\), \(e\ge0\), and
let \(B\) contain the remaining vertices after deleting \(r,S,A\).
Then \(|B|\le11-e\), and \(w\in B\) by triangle exclusion in \(G\).
In \(J[A\cup B]\) hosts have degree at least two and \(B\)-vertices have
degree at least three except \(w\), which has degree at least two.

Hosts joined in \(A\cup B\) by a simple path of length one or two have
different labels, while those joined by a simple four-edge path have
equal labels. Otherwise the two label edges and the route through \(r\)
close the latter path to a simple \(C_8\).

Call a host active if it has a neighbor in \(A\). If two distinct active
hosts \(a,b\) have the same label \(s\), any chosen host neighbors
\(a',b'\) are distinct by square exclusion and lie outside \(\{a,b\}\).
Their labels differ from \(s\) and must agree with each other, since
otherwise \(a',a,s,b,b'\) closes via those labels and \(r\) to a
\(C_8\). Fixing either choice shows the other is unique by square
exclusion. Applying this to \(a',b'\) as well makes both edges isolated
in \(J[A]\). This works for arbitrary label multiplicities.

Let \(q\) count labels with exactly one active host. These \(q\) hosts
induce a forest with no isolates and no four-edge path, by the preceding
rules and the absence of triangles and squares. Each component is a
star or double star, so the leaf count \(\ell\) is at least \(q/2\)
(count both ends of an isolated edge). For \(q=6\) it is at least four.
Indeed equality in the half bound requires every component to be a
four-vertex path.

Consider just the bipartite incidence graph \(D\) of edges between
\(A\) and \(B\). It is a forest. A six-cycle would give hosts joined by
paths of both two and four edges. A simple alternating six-edge path
with hosts \(a,b,c,d'\) in that order would give equal-label pairs
\(a,c\) and \(b,d'\) with different labels between pairs. Its first
and last two-edge segments together with the two paths through those
labels form a physical \(C_8\). This also excludes every longer cycle
in \(D\), and squares were excluded already.

Every tree of \(D\) contains at most one active host. If two shared a
\(B\)-neighbor, choosing one host neighbor of each would give a simple
four-edge path between those chosen neighbors (triangles and squares
prevent repetitions). Their equal labels then force the original two
hosts to have equal labels by the active-host rule, a square. At distance
four in \(D\) two active hosts would have equal labels and a second
four-edge route through their two host neighbors and the latter's
common label. The middle host of the first route is inactive by the
distance-two case, so the routes are internally disjoint and give a
\(C_8\).

## Counting through both layers

Let \(B^+\) consist of the nonisolated \(B\)-vertices of \(D\).
A tree meeting \(B^+\) with \(i\) inactive and \(a\) active hosts has
\(i+a+|B_{\rm tree}|-1\ge 2i+a\) edges. Thus it uses at least \(i+1\)
vertices of \(B^+\). Every inactive host occurs in such a tree.
Every active host other than the \(q-\ell\) nonleaves of the above
forest needs a \(B\)-neighbor, and these hosts require distinct trees.
Hence
\[
 |B^+|\ \ge\ 2m+e-q+\ell.
\]
Suppose \(m\ge6\). The right side is at least \(10+e\), by \(q\le m\),
\(\ell\ge q/2\), integrality and the \(q=6\) bound. Thus \(e=0\),
every label occurs exactly twice, and \(Z=B\setminus B^+\) has size at
most one.

Call a \(B^+\)-vertex a singleton if it has just one host neighbor.
In each tree of \(D\) meeting \(B^+\), at least a third of the
\(B\)-vertices are singletons. Indeed, if a site has at least three
host neighbors, no second nonsingleton can occur in that tree.
Otherwise the nearest second one shares a host with the first, and
four-edge paths via that host force two other neighbors of the first
to have equal labels. If instead all nonsingletons have degree two,
replace each by an edge between its hosts. The resulting tree on hosts
has maximum degree two, since any two neighbors of a host must share
a label, and has at most two edges by the six-edge path exclusion.
In either case, whenever a nonsingleton occurs, at least one terminal
host of the tree after removing singleton sites is inactive. It needs
a singleton neighbor to reach degree two in \(D\). This proves the
fraction bound, hence at least four singletons.

For the opposite count, any two distinct \(B^+\)-neighbors of a common
\(B\)-vertex are singletons with distinct equal-label hosts. This follows
by taking a host at each end, excluding coincidence by a square, and
applying the four-edge rule to every choice. Thus each \(B\)-vertex
has at most two \(B^+\)-neighbors. Even a path \(b_0,\ldots,b_4\) in
\(J[B^+]\) is impossible. Its five sites would be singletons with hosts
\(a_i\), where \(a_0=a_4\) since each is the other occurrence of the
label of \(a_2\). Then
\[
 a_0,b_0,b_1,a_1,\operatorname{label}(a_1),a_3,b_3,b_4,a_0
\]
is a simple \(C_8\). Here \(a_1,a_3\) are distinct and neither equals
\(a_0\) by triangle exclusion. So \(J[B^+]\) consists of paths on at
most four vertices.

In a three- or four-vertex component both leaves are singletons.
If \(Z\) is empty, at most \(w\) can have the resulting degree two.
If \(Z=\{z\}\), then \(z=w\) since it has at most two neighbors.
Both leaves must touch \(z\), giving a square in the three-vertex case.
In the four-vertex case this would force their hosts to have equal
labels. The two pairs of sites two steps apart also have equal-label
hosts, so all four hosts have one label. Adjacent sites cannot share
a host by triangle exclusion, sites two apart cannot by square
exclusion, and the leaves have distinct hosts since both touch \(z\).
This exceeds multiplicity two. Thus only isolated sites and edges remain.
Every singleton now needs a neighbor in \(Z\) unless it is \(w\).
There are at most two singletons, contradicting the lower bound.
This proves \(m\le5\), as claimed.

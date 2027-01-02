# Every large target set needs a large single-center fan

2 January 2027 UTC. Here is a finite lower bound for arbitrary target positions. Degrees elsewhere are unrestricted. A small fan obstruction at **each** site, possibly witnessed by different and overlapping cuts, suffices for a polynomial cycle bound. The proof selects a true subgraph with bounded degree at all sites while preserving simultaneous terminal connectivity after any two vertex deletions. A cycle of one of its rigid skeletons then lifts to a simple cycle.

## 1. Statement

Let F be a finite simple graph with a set Y of \(t\ge4\) vertices. Assume that after every deletion of at most two vertices, all surviving elements of Y are in the same connected component. In particular this holds for **any** such Y in a 3-connected F.

Write \(\lambda(v)\) for the largest number of paths from v to distinct vertices of \(Y-\{v\}\) disjoint except at v, with no other Y vertices after v along each path. Let \(\lambda=\max_v\lambda(v)\), taking the maximum over the whole graph. Then
\[
 \boxed{\qquad \operatorname{circ}(F)\ \ge\
            3+\frac12 t^{\,\log_{24\lambda+1} 2}.\qquad}           \tag{1}
\]
In fact there is a subgraph preserving the terminal hypothesis in which each v has degree at most \(6\lambda(v)\). Only the terminal hypothesis with **two** losses is needed.

The following external input will be used in (1). [Chen, Gao, Yu and Zang, Theorem 1.1](https://yu.math.gatech.edu/Papers/bound6.pdf#page=2) give \(3+\tfrac12 m^{\log_b2}\) as a circumference lower bound for simple 3-connected graphs of order \(m\ge4\) and maximum degree at most \(d\ge4\), with \(b=\max(64,4d+1)\). The bounded-degree graph to which this is applied below need have no dyadic exclusion property.

## 2. At most six possible last edges

Fix distinct sites z and v in any finite simple graph J. Count an edge of v if for some deletion of at most two vertices other than z,v there remains a z,v path, and **every** surviving z,v path ends with this edge. There are at most six different counted edges in total.

To prove this replace v by a separate leaf on each of its original neighbors. Write M for the new leaf set. For any counted leaf l, there is a set U of old sites containing z and a full path from z to the neighbor of l, with
\[
                           |N_{\rm out}(U)|\le3 .
\]
Take the z-component after the witness deletions and removal of the leaves. Its only neighboring leaf is l and the only possible other neighbors are the deleted sites.

We bound even the number of leaves for which such a U exists, allowing additional neighboring leaves. Let S be any forced set of old sites containing z and require \(S\subseteq U\). Write \(f(A)=|N_{\rm out}(A)|\) for sets of old sites, counting neighboring leaves as well. Minimize f over sets A of old sites containing S. Write m for the minimum and choose such an A of largest cardinality. If \(m>3\) no leaf qualifies.

For every qualifying U we can take \(A\cup U\) instead. Indeed f is submodular since \(f(A)=|N[A]|-|A|\), with the closed neighborhood formed by a union of vertex neighborhoods including their own vertices. Here \(A\cap U\) contains S, so \(f(A\cap U)\ge m\). Thus \(f(A\cup U)\le f(U)\), and the original path from z is retained. No connectivity condition on A itself is needed.

Every qualifying leaf outside \(N_{\rm out}(A)\) now has a witness containing some **old** vertex q of \(N_{\rm out}(A)\), by following its path from z. Recurse with \(S'=A\cup\{q\}\). The minimum f increases strictly by maximality of A. If \(j\) of the m neighbors are leaves, the number of choices at this step is at most j immediately, plus the sum of the \(m-j\) recursive counts. Hence at \(m=3\) the bound is three, at \(m=2\) at most six and at \(m=1\) at most six. At \(m=0\) no leaf qualifies. Starting at \(S=\{z\}\) proves the claim.

## 3. Keeping only needed edges

Choose an edge-minimal spanning subgraph J preserving the terminal hypothesis. Isolated sites off Y are allowed. For each v, vertex Menger in F gives a blocker \(Z_v\) of order \(\lambda(v)\) avoiding v and meeting all paths from v to \(Y-\{v\}\). Terminal deletions are allowed. Equivalently give a new sink with one edge from each target and use unit capacities on all old sites except v. Truncation at the first target gives precisely the fans in §1.

Consider any edge e incident to v in J. There is a deletion D of at most two sites after which removing e separates surviving terminals in J, by edge minimality. Neither endpoint of e is in D. In \(J-D\) the edge is therefore a bridge of the component containing the surviving terminals. The side away from v contains some surviving terminal. A simple path from v through e to that terminal has a hit \(z\in Z_v\) **after** e, possibly at its other endpoint. Every z,v path in \(J-D\) ends with e by the bridge separation. Thus each e can be charged to a member of \(Z_v\), each receiving at most six edges by §2 applied to J. We obtain simultaneously
\[
                              \deg_J(v)\le6\lambda(v).             \tag{2}
\]
In particular no induction on changing blockers or on the sizes of earlier reductions occurs.

## 4. The single physical cycle

All Y sites lie in one nonbridge block B of J by the one-loss condition. Indeed any two lie on a common cycle, using Menger or, for an adjacent pair, that no edge separating terminals can be a bridge. For a bridge the two sides contain at least four terminals in total, so deleting the bridge endpoint on a side with at least two leaves terminals separated. The block tree then puts the entire set in one block. Any path between two B sites lies in B since an outside component attaches to only one site there. Thus the two-loss condition applies also in B.

Take the [ordinary reduced tree of skeletons](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces) of B. Every tree edge separates its two sides at two vertices, so at most one side contains terminals off the separating pair, and at least one does. Orient the edge towards this side. A sink node contains all Y sites, since occurrences of each site are connected. A bundle cannot hold them. In a polygon with at least four marked sites, list four of them in cyclic order. Deleting the first and third would separate the other two, since all off-polygon expansions attach at consecutive sites only. Hence the sink is a genuine simple 3-connected skeleton T of order at least t.

For each T vertex its logical degree is at most its actual degree in B. Different incident links use separate first edges in their private expansions. Thus \(\Delta(T)\le6\lambda\) by (2). Also \(\lambda\ge3\) since any terminal cannot be separated from all others by two deletions. Apply the theorem in §1 at \(d=6\lambda\), giving \(b=24\lambda+1\). Expand every edge of its cycle on T by one real passage. The open parts of different expansions are disjoint and miss all T vertices, so the result is one simple physical cycle in J and hence in F. This proves (1).

## 5. Repeated contacts and uneven orders

Here are useful finite tests, including cases outside the strictly nested [three-contact argument](shared_three_orders.md). Suppose F is 3-connected.

* If for each v outside or inside Y there exists **some** site set \(A_v\ni v\) with
  \[
       |N_{\rm out}(A_v)|+|(Y\cap A_v)-\{v\}|\le r ,
  \]
  then (1) holds with r in place of \(\lambda\). These are actual blockers obtained by keeping the listed sites. They need not agree on any two tests and the \(A_v\) need not be disjoint or connected.
* Consequently a partition into \(t\ge4\) nonempty pieces, each having at most r **outside vertices** adjacent to it, gives (1) with \(r+1\) in place of \(\lambda\), by one choice of terminal per piece. No bound is required on edge multiplicities at each outside vertex.
* Consider any rooted tree of m distinct nonempty vertex sets ordered by strict containment below a parent, with disjoint sibling sets. Assume each node has at most \(k\ge2\) children and each set has at most D **edges** to its complement in F. No condition on the number of sites or components in each region is required. Partition F by the nonempty remainders after removing all children from a parent, together with the exterior of the root if nonempty. Every remainder has at most \((k+1)D\) outside neighbors and the exterior at most D. Every node with an empty remainder has at least two children, so there are at least \((m+1)/2\) pieces, by the leaf count. Thus for \(m\ge7\)
  \[
    \operatorname{circ}(F)\ \ge\ 3+\frac12
       ((m+1)/2)^{\log_{24((k+1)D+1)+1}2}.                      \tag{3}
  \]
  In particular (3) handles families of arbitrary three-edge shores with repeated contact vertices, at any orders and any shape of the bounded-branching tree. For three-vertex shores the same application works when the incidence count across each boundary is bounded. One can require just a bound on the number of distinct inward ends at each such shore, together with a bound on its outside neighbors, since the remainder sees the latter labels and the inward ends of its children.

## 6. Transfer and limitation

Use the guarded [subpower path conclusion](shared_damaged_paths.md) on a physical X of order \(u\le2N\) with \(u^{o(1)}\) actual low sites, and any genuine rigid skeleton F of X. Let p be its logical circumference, which is \(u^{o(1)}\) by real lifting. For **every** target list of \(t\ge4\) sites of this skeleton some single v supplies at least
\[
                  \frac{1}{24}\left(
             \exp\left(\frac{(\log 2)\log t}{\log(2(p-3))}\right)-1\right)
                                                                    \tag{4}
\]
disjoint arms except at v, to different targets. A simultaneous choice of one physical expansion on each used link makes these genuine arms in X. The centers need not belong to the target list. In particular the required fan sizes tend to infinity **uniformly** for \(t\ge u^\epsilon\) at any fixed \(\epsilon>0\). There can be no polynomial-size partition or tree satisfying the bounded-parameter tests of §5 inside this one node.

No estimate of the arm lengths from below, no simultaneous disjointness for different lists and no proper avoidance of another exterior label is implied by (4). A common center for many lists is possible. In particular, allowing each child only a bounded number of exterior labels does not bound the number of different interior sites that can reach its parent's remainder. These fan conclusions alone do not exclude the high-degree case or yield an order bound.

[Controls](shared_fan_core_check.py) and [receipt](shared_fan_core_check.txt) test the last-edge count, terminal retention, blockers and finite degree bounds.

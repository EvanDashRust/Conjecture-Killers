# A trace bound after edge deletions

**Written estimate.** Let \(G\) be finite, nonempty and simple with
minimum degree at least three. Write \(n=|V(G)|\), \(m=|E(G)|\) and
\(L=\log_2(2n-2)\). Fix a power of two \(k>L\). If \(G\) has no
simple dyadic cycle of length at most \(2k\), then every edge set
meeting all the following subgraphs has size at least
\[
             m\,\frac{k-L}{5k-L}.                                    \tag{1}
\]
The subgraphs are supports of cyclically nonbacktracking closed walks
of **exactly** \(2k\) steps, each containing at least two distinct
simple cycles. A support consists just of the edges and vertices used.
A cyclically nonbacktracking walk has no instantaneous reversal,
including across the seam.

In particular a maximal edge-disjoint packing of such supports covers
at least the fraction in (1) of all edges. There are at least
\(m(k-L)/(2k(5k-L))\) members. Each contains a cycle of length at most
\(k\). In a cubic graph the supports are vertex-disjoint too, since
each has minimum degree two on its own vertices. Thus for \(k\ge 2L\)
the hypothesis forces at least \(m/(18k)\) disjoint supports
in a cubic graph. No restriction is placed on the lengths above \(2k\).

The [earlier stochastic trace estimate](../shore_push/NonbacktrackingTraceAndPhysicalCore.md)
bounds nonreal eigenvalues by \(1/\sqrt{2}\) at minimum degree three.
Below we attenuate the transition at low degrees and count the nonreal
eigenvalues using the positive index of a Hermitian form. This handles
the bivalent vertices created by deletions without requiring expansion.
It also gives an explicit girth test at the first dyadic above the girth.

## A weighted trace test

Let \(H\) be finite, nonempty and simple with minimum degree at least
two, \(N\) vertices and \(M\) undirected edges. Connectivity is unnecessary. For \(s\ge1\) put
\[
 w_v=\min(1,(d_v-1)/s),\qquad
 Q=s\prod_v w_v^{d_v/M},\qquad
 b=\begin{cases}2& H\text{ is bipartite},\\1&\text{otherwise}.\end{cases}
\]
For any integer \(k\ge1\), absence of a cyclically nonbacktracking
closed walk of length \(2k\) implies
\[
                   b Q^k\le 2(N-b).                                  \tag{2}
\]

Use the space of complex functions on oriented edges, with the
usual inner product. Let \(J\) reverse orientation. At each tail \(v\)
let \(T\) average the other \(d_v-1\) entries and multiply by \(w_v\).
Thus \(P=JT\) is a weighted nonbacktracking transition matrix with
positive weights on all legal transitions. The block of \(T\) has
eigenvalues \(w_v\) once and \(-w_v/(d_v-1)\) with multiplicity
\(d_v-1\). Its positive index, summed over all vertices, is \(N\).

Write \(\rho\) for the spectral radius of \(P\). Under the unweighted
walk started uniformly on oriented edges each step is uniform on
oriented edges, by double stochasticity. Consequently for an integer
\(j\ge1\) the mean row sum of \(P^j\) is the expectation of the
product of the \(j\) weights encountered. Jensen's inequality bounds
this from below by
\(\big(\prod_v w_v^{d_v/(2M)}\big)^j\).
The maximum row sum dominates the mean. Taking \(j\)th roots and
using the spectral radius formula gives \(s\rho^2\ge Q\).

Since \(P^*T=TP\), each nonreal eigenvalue \(\lambda\) has an
eigenvector \(f\) with \(\langle f,Tf\rangle=0\). On the spectrum of
\(T\), which lies in \([-1/s,1]\), we have
\(t^2\le(1-1/s)t+1/s\). Thus
\[
 |\lambda|^2\|f\|^2=\|Tf\|^2\le\|f\|^2/s.
\]

There are at most \(2(N-b)\) nonreal eigenvalues **with algebraic
multiplicity**. Indeed generalized eigenspaces for eigenvalues
\(\lambda,\mu\) are orthogonal for the form
\([x,y]=\langle x,Ty\rangle\) whenever \(\bar\lambda\ne\mu\).
To see this, move a sufficiently large power of \(P-\lambda I\)
from the first argument to the second, where the corresponding
power of \(P-\bar\lambda I\) is invertible on the second space.
Thus the sum of generalized eigenspaces in the open upper half-plane
is totally isotropic. It is also orthogonal to a positive subspace
of dimension \(b\) coming from real eigenvectors. For the latter,
take a nonnegative Perron vector \(u\) for \(\rho\).

For completeness, one may always choose a Perron vector with
**strictly positive form value**. In any connected component of
minimum degree two the oriented-edge transition support is either
two opposed directed cycles or is strongly connected. In the cycle
case take the sum of the two positive Perron vectors, as their
spectral radii are equal by the product of weights around the cycle.
In the other case, from each arc \((x,y)\) one can reach \((y,x)\).
After removing \(xy\), the component of \(y\) contains a cycle.
For a bridge, all its vertices except possibly \(y\) still have
degree at least two, ruling out a tree. For a nonbridge, the original
component had more edges than vertices. Follow a shortest path from
\(y\) to a cycle in the deletion, go around, and return along the
path. This permits reversal and hence full reachability by
connectivity. Choose a component attaining \(\rho\). Positivity on
all its arcs gives \([u,u]>0\) by the block formula. In a bipartite
graph, changing the sign according to the tail color gives another
positive-form vector with eigenvalue \(-\rho\). The two are
orthogonal for the form. The direct sum of this positive space and
the upper-half-plane space is nonnegative, hence has dimension
at most \(N\) by projection onto the positive spectral space of
\(T\). Conjugation supplies the lower-half-plane count.

All real eigenvalues contribute nonnegatively to the even trace.
The \(b\) distinguished ones and the preceding bounds give
\[
 s^k\operatorname{tr}(P^{2k})\ge b Q^k-2(N-b).
\]
The trace vanishes under the stated walk exclusion, proving (2).

## The deletion calculation

Delete \(t\) edges of \(G\). For (1) we need only consider \(t<m/5\).
Peel all vertices of degree at most one. Write \(r\) for the number
peeled, \(H\) for the remaining graph, and \(a\) for its number of
bivalent vertices. The peeled set is a forest with each tree attached
to \(H\) by at most one surviving edge. Hence at most \(r\) surviving
edges touch it and \(M\ge m-t-r\). More precisely,
\[
                         r+a\le 2t .
\]
Indeed the peeled vertices needed at least \(3r\) incidences before
deletion. Along with the \(a\) bivalent sites, they can account for
at most twice the number of surviving edges touching the peeled set,
plus \(2a\) incidences of edges internal to \(H\), plus the \(2t\)
deleted incidences. In particular \(M\ge m-3t>0\), and
\[
       \frac aM\le\frac{2t-r}{m-t-r}\le\frac{2t}{m-t}.
\]
For \(s=2\), the weighted test uses \(Q=2^{1-2a/M}\).
If no cyclically nonbacktracking closed walk of length \(2k\)
survives, (2) implies
\[
                 k\left(1-\frac{4t}{m-t}\right)\le L.
\]
This rearranges to (1).

To apply this to the indicated supports, any such walk in \(G\)
has connected support with minimum degree at least two. If it has
only one simple cycle, the support equals that cycle and the walk
goes around it an integer number of times. The cycle length divides
\(2k\) and is therefore a forbidden dyadic.
A walk with a repeated vertex splits at two occurrences into two
positive nonbacktracking closed segments, each containing a simple
cycle, so one contains a cycle of length at most \(k\).

## Two cycles inside each support

Each support in (1) contains one of the following physical subgraphs.

* Two simple cycles of lengths \(a,b\) with a joining path of length
  \(d\) and \(a+b+2d\le 2k\). For \(d>0\) the cycles are disjoint
  and the path meets them only at its ends. For \(d=0\) they share
  exactly one vertex.
* Three internally disjoint paths with the same two distinct ends,
  of lengths \(a,b,c\) with \(a+b+c+\min(a,b,c)\le 2k\).

In particular **two distinct simple cycles have length sum at most
\(2k\)** in each support. In the second case take the two through
a shortest arm. The same edge hitting bound (1) holds for this
list of subgraphs, since any edge set hitting them all hits every
support. Thus a maximal edge-disjoint packing from the list covers
at least the fraction in (1), too.

For the proof give each support edge multiplicity equal to its
traversal count, of total \(2k\). This connected multigraph has even
degrees. Repeatedly remove the edges of a simple cycle of length at
least three until the underlying simple graph of the remainder is a
forest. The remaining multiplicities are even by leaf stripping.
At least one cycle was removed.

If two distinct removed cycles meet in one vertex, use them directly.
Suppose two distinct removed cycles \(C,C'\) have at least two
common vertices. Among arcs of \(C'\) between consecutive common
vertices which use an edge outside \(C\), take a shortest one \(P\).
There is at least one, and the interior of \(P\) avoids \(C\). The
two arcs of \(C\) between its ends, together with \(P\), give three
arms. If there were two or more eligible arcs, \(|C'|-|P|\ge |P|\).
If there was only one, the complementary arc of \(C'\) is one of
the two arms in \(C\). In either case \(|C'|-|P|\) is at least the
length of a shortest arm, proving the required inequality from
\(|C|+|C'|\le 2k\).

If there are two or more distinct removed cycles and all distinct
ones are vertex-disjoint, take a shortest path connecting two of
them. Its interior is off all the removed cycles, so each path
edge has remaining multiplicity at least two. This proves the
first bound. In the last case there is only one distinct removed
cycle \(C\), possibly removed several times. As the support contains
a different simple cycle, it has either a second cycle disjoint
from \(C\), a cycle meeting \(C\) once, or an ear with two distinct
ends on \(C\) using edges outside \(C\). The first two cases would
leave a cycle in the residual forest. In the ear case each of its
edges has multiplicity at least two, so the two arcs of \(C\) and
the ear give the second bound. No exact dyadic length for either
of the two extracted cycles follows.

## Qualification on the exact length

If only the length \(2k\) itself is absent, include also the supports
consisting of a single cycle of length a proper divisor of \(2k\).
With those supports included, the same numerical packing bounds
hold. A proper divisor cycle traversed repeatedly gives positive
trace and needs no second cycle in its support.

## Additional missing moments

Suppose \(H\) has girth \(g>k\) and has no simple \(2k\)-cycle.
Then the trace at \(2k\) vanishes, because both segments at any
repeated vertex would have lengths at least \(g\). The traces of
all powers \(1,\ldots,g-1\) vanish too. Let
\[
 S=\{0,2k\}\cup\{i\in 2\mathbb Z:0<i<2k,\ 2k-g<i<g\},\qquad
 R_{ij}=Q^{|i-j|/2}\quad(i,j\in S).
\]
One obtains the strengthened estimate
\[
                 2(N-b)\ge b\big(\lambda_{\max}(R)-1\big).           \tag{3}
\]
Indeed take a nonnegative unit Perron vector \((c_i)_{i\in S}\) of
\(R\) and let \(F(z)=2\sum_{i<j}c_i c_j z^{j-i}\). On the unit circle,
\(1+\Re F(z)=|\sum_i c_i z^i|^2\), so \(\Re F\ge-1\) throughout the
closed disk by the harmonic minimum principle. On the real line
\(F\ge0\) since all exponents are even. Every exponent is either
\(2k\) or smaller than \(g\), giving
\(\operatorname{tr}F(\sqrt s P)=0\). The \(b\) distinguished real
roots contribute at least \(b F(\sqrt Q)=b(\lambda_{\max}(R)-1)\),
whereas the nonreal roots cost at most \(2(N-b)\), as claimed.

For example if \(g\ge k+1\) and \(k\) is even, the three indices
\(0,k,2k\) give the lower bound
\[
 \lambda_{\max}(R)-1\ge
        \frac{Q^k+\sqrt{Q^{2k}+8Q^k}}2 .
\]
In a graph with a single bivalent vertex and all other degrees at
least three one may use \(Q=2^{1-2/M}\) directly. These tests are
finite necessary conditions. At larger orders and for short girth
they do not resolve the dyadic cycle problem.

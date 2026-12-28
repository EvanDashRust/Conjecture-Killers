# Seam cancellation without a path-length factor

**Status.** Written proof, conditional only on the stated graph and
weight hypotheses. Uses [the two-difference criterion](two_differences.md).
No terminal-test source is asserted here.

Let \(J\) be simple and 3-connected, \(f=xy\) its marker. Write \([P]\)
for the undirected incidence of a simple \(x,y\) path in \(J-f\).
Call a pair \(e,g\) exchangeable here if they both meet \(x\), both meet
\(y\), or \(\{e,g,f\}\) is a proper three-edge cut.

**Exact identity.** For each such pair of distinct unmarked edges there
exist four true terminal paths with
\[
            [U]+[V]-[W]-[Z]=2({\bf1}_e-{\bf1}_g).
\]

For a proper cut let its shores be \(A\) containing \(x\) and \(B\)
containing \(y\). Every nonempty proper vertex subset of \(J\) has at
least three edges leaving it by connectivity. Each shore has at least
three vertices, since two would have at least four edges leaving.
The three crossing edges have distinct ends in each shore, as deleting
at most two such ends cannot disconnect \(J\). Write \(e=ab,\ g=cd\)
with \(a,c\in A\).

Each shore induces a 2-connected graph. A disconnected shore would
require at least six crossing edges. If a vertex of one shore disconnects
it, then each remaining component needs at least two crossing edges,
since deleting that vertex and at most one external neighbor cannot
separate the component from the opposite shore. Two components would
already require four crossings.

Apply the four-prefix identity of
[two differences](two_differences.md) inside \(A\) at \(x,a,c\), and
inside \(B\) at \(y,b,d\). Thus two \(x,a\) paths sum to the same
incidence as two \(x,c\) paths, and two \(y,b\) paths sum to the same
incidence as two \(y,d\) paths. Join the first pairs by \(e\) to form
\(U,V\), and the others by \(g\) to form \(W,Z\). Each assembled path
crosses exactly once and is simple by disjointness of the shores.
The two equalities cancel every edge other than \(e,g\).

If \(e,g\) meet \(x\), use the trivial prefix on \(\{x\}\) throughout
and only the second identity inside the 2-connected graph \(J-x\).
The three sites there are distinct since \(J\) is simple. The same
construction works for \(y\).

## Uniform closure

Give nonnegative weights \(d_e\) to the edges of \(J-f\). Assume the
modular distance between the weights of any two simple terminal paths
is at most \(E\). If one such path has weight at most \(C\), then
\[
                         \|2d_e\|_D\le 2C+2E
                       \quad\text{on every edge}.
\]
For a link disjoint from the marker in no proper three-edge cut with
the marker, the two-difference criterion even gives \(2E\). For all
others, the reference path uses one link \(g\) of the same terminal
star or of the same unmarked crossing pair. Thus \(0\le d_g\le C\).
If \(g=e\) this is enough, and otherwise use the displayed identity
and the triangle inequality. No bound on order, path length or
number of seams enters. The same argument works with ordinary absolute
distance. The identity itself is valid for arbitrary additive weights
in any abelian group.

## Control

Run `python -B check_seam_cancellation.py` with
`check_two_differences.py` alongside. It uses the same exhaustive
unlabeled graph and oriented-marker generator, then searches incidences
of *global* paths for the identity independently of shore decomposition.
It checks every pair in each terminal star and each proper cut.

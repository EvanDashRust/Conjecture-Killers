# A single active region is impossible

Work in the disjoint-mark case of the
[smallest critical graph](smallest_critical.md) with terminal
distance \(d\ge8\) and maximum \(b=2d+1\). Use a maximal
chain as in the [ordered steps](core_budget.md#the-steps-and-the-numbers).

**Theorem.** If there is exactly one region, it cannot be
an active overlap. Here the count of regions includes ends
with more than two marks, disjoint intervals and active
overlaps. The proof does not exclude an active overlap in a
chain with another region.

## A deletion at a rung

At a unit rung \(xy\), take clean lengths \(f_i,F_i\) from
the left terminal, avoiding the other site. Suppose on the
right of the rung, excluding it, \(x\) has at least one
neighbor and \(y\) at least two. Then
\[
                         F_x<2f_x .                        \tag{1}
\]
Indeed retain the rung and the part to its right, with \(x\)
as new left terminal. Each retained component reaches one
of the two sites, so the graph is connected. It has smaller
order, the new terminal has degree at least two, \(y\) at
least three, and all other required degrees are retained.
Any new terminal path, even one starting with \(xy\), can
be preceded by either clean path to \(x\). Thus
\(d'\ge d-f_x\) and \(b'\le b-F_x\). If (1) fails then
\(b'\le2d'+1\), contrary to the choice of the critical
subgraph. This uses a physical deletion in that subgraph.

## Prefix lemma

From a two-mark end, take the prefix up to the first region,
including all pair resources on its side. Suppose the incoming
estimate \(I\) is at most one. Use
\[
                 H_0=F_1+F_2-2(f_1+f_2).
\]
Then \(H_0\ge-2\), and equality requires \(f_1,f_2\le2\).
If there is no physical path of length one or two between
the two sites in this prefix, then also

* \(H_0=-2\) requires \((f_i,F_i)=(2,3)\) at both sites.
* If \(f_1,f_2\ge3\), then \(F_i\ge2f_i\) at both sites.

For the proof use the [budget estimates](core_budget.md#the-cost-of-one-step)
and [rail estimates](paid_rails.md). The estimates from this
end before the region are all at most one by propagation,
including \(O\) after any rung and \(I\) after any gap.
Thus \(H_0\le0\) after every gap. A rung at the initial
marks is unit since \(H_0\ge-2\) initially and a longer
rung costs at least eleven. The four data used below for
each moving rail or arm are its minimum \(m\), maximum
\(2m-1+\sigma\), nonnegative surplus \(\sigma\), and
spread at least nine if nonbare. A nonbare piece has
\(\sigma\ge1\). The total surplus of the two arms and
all subsequent moving rails in this prefix is at most two.
Indeed the initial \(I\) is at least the arm surplus sum
minus one, and each gap adds its total surplus. In particular
every nonbare piece here has \(m\ge10-\sigma\ge8\).

Without any moving rail the assertion follows from the two
arms. If both are bare there is a two-edge path through
the terminal. Otherwise at least one surplus is positive.
When there is movement, the prefix starts with a rung
by the [extreme pair property](core_budget.md#the-steps-and-the-numbers).
Mixed bare and nonbare initial arms are impossible by the
[balance test](critical_rungs.md#balance-at-either-end).
That test needs just \(H_0\le2\) after the next gap.

First consider a unit rung at which \(F_i\ge2f_i\)
at both sites and the surplus allowance is used up.
This includes the initial rung with two nonbare arms.
There can be at most one further gap before the region.
Indeed any gap has only bare moves. It gives \(H'_0\ge-1\)
by the [clean sum bounds](critical_center.md#clean-sums-at-a-gap)
since \(H_0\ge0\) and \(\Psi\ge H_0+2\) after the rung,
using the two opposite clean paths extended by the rung.
A following long rung is impossible. A following unit
rung gives a square for two moves. For one move the
stationary site has two exterior incidences beyond the
original rung, namely the following rung and a further
edge towards the far terminal. The latter exists since
deleting the other site of the new pair leaves a terminal
path traversing the stationary site. Applying (1) at the
moving input gives a contradiction.

With no further gap or a single bare move, the prefix
contains a one- or two-edge path across its final pair.
For two moves, unequal original clean minima would give
\[
   \Psi\ge 4\max(f_1,f_2)+1-2(f_1+f_2)\ge3
\]
by extending from a site of larger minimum via the rung.
Then \(H'_0\ge\Psi-2\ge1\), impossible. For equal
minima \(f\) each new site has a clean minimum at most
\(f+1\) and a clean maximum at least \(2f+2\) by using
the rung and then its own moving edge. This proves all
the required assertions in this case.

It remains to start with two bare arms and the unit rung.
After the first nonempty gap, \(H_0\ge-2+\sum\sigma\),
where the sum is over that gap. With one rail moving by
minimum \(m\) and maximum \(B\), use clean minima at most
\(1+m,1\) and clean maxima at least \(1+B,2\).
With both moving, use \(1+m_i,2+B_i\) at each site
since both are fresh. In particular a following rung could
only be unit.

If all moves are bare, such a following rung gives a
square, via the source for one move or the two moving
edges for two moves. One move leaves a two-edge path
across the final pair, and two moves have data
\((2,3)\) at both sites. If exactly one rail is nonbare,
one clean minimum is at most two, and no gap can follow
a further rung by the same balance test, taking \(x=1+m\)
for the nonbare rail and \(y=1\) or \(2\) for the other.
Finally if both are nonbare then \(F_i\ge2f_i\) at both
sites, and all surplus is used up. If there is a following
rung, the preceding unit-rung argument applies. This
proves the prefix lemma.

## Two short switches force a triangle

Use the [active interval geometry](overlap_run.md#geometry-of-an-overlap)
with moving block \(G\), ends \(a,z\), stationary site \(w\),
and no pair resources included in the interval. Let \(D\)
be the distance from \(a\) to \(z\) in \(G\) and \(M,N\)
the unrestricted maximum lengths in the interval from
\(a,z\), respectively, to \(w\).

**Local claim.** If \(M+N\le2D+5\), then \(G\) is a
triangle \(a,z,v\) and the only link from its interior
to \(w\) is the edge \(vw\).

Indeed \(M,N\ge D+2\) by a two-fan through the opposite
moving end to an internal link site. Say \(M=D+2\) and
\(N\le D+3\). For any such site \(v\) take an \(a,v\)
path through \(z\), and append the link. Equality forces
the segment after \(z\) to be a single edge and the link
to be direct. A nonedge link piece would have a longer
choice. Thus every link site sees \(z,w\), so there is
only one by square exclusion. On a \(z,v\) path through
\(a\) the segment after \(a\) costs at most two by the
bound on \(N\). Hence \(D\le3\) via \(v\).

In the connected graph \(G-v\) all simple \(a,z\) paths
have length \(D\), since they can be extended by \(zv,vw\).
Let \(T\) be their union. Any component outside \(T\) in
\(G-v\) attaches to \(T\) at a single site \(u\) by the
block chain between \(a,z\). It also touches \(v\) by
2-connectivity of \(G\). This is a two-contact piece
with full internal degrees, since only \(v\) links to
\(w\). It has 2-connected completion by \(uv\) by the
one-deletion test in \(G\). Taking just the component and
its incidences to \(u,v\) gives a route of at least eleven
edges, impossible after an \(a,u\) path in \(T\) and
before \(vw\) since \(M\le5\).

Now every vertex of \(G-v\) lies on a shortest \(a,z\)
path. For \(D=3\), two distinct such paths cannot share
an interior vertex, since the position is fixed by distance
from \(a\) and sharing one position would create a square.
There are no extra edges between interiors of different
paths, since such an edge would give a longer simple
\(a,z\) path using the two paths on its two sides.
Consequently the first interior vertex of each path must
see \(v\) by degree, giving a square with the rest of
the path and \(zv\). For \(D=2\) the path is unique
by square exclusion, and \(a\) sees \(v\) by 2-connectivity,
again giving a square. Thus \(D=1\) and the local claim
follows.

## The two incoming estimates

Suppose the sole region is active. Each approach is from
a two-mark end. After crossing this first region from
either end the estimate \(O\) is at least one by
[first-region positivity](critical_chain.md#obtaining-a-positive-estimate).
Its only possible exception is disjoint. Thus each incoming
\(I\) is at most one by joining against the opposite \(O\),
and the prefix lemma applies.

Write \(Z_L,Z_R\) for the two sums of clean minima and
\(H_L,H_R\) for the corresponding clean sums \(H_0\).
Joining at \(w\) and separately along a shortest moving
path gives \(2d\le Z_L+Z_R+D\). Using the two unrestricted
switches \(M,N\) separately with the corresponding clean
maxima gives
\[
   4d+2\ge 2(Z_L+Z_R)+H_L+H_R+M+N .
\]
For the switch from \(a\) to \(w\) the opposite approach
at \(w\) avoids \(z\), and likewise in reverse. These
are physical simple paths even when the switch uses
the third port.

It follows that \(H_L+H_R\le-2\). Equality to minus
two on both individual sides would give \(d\le4\) via
\(w\). Thus \(H_L+H_R\ge-3\), forcing
\(M+N\le2D+5\). The local claim gives the triangle
and \(M=N=3\). In either prefix a path of length one
or two across its pair is now impossible. It would
give a square using respectively the three-edge or the
two-edge passage to \(w\) in the interval.

If both sides have a clean minimum at most two, then
\(d\le6\), since any two opposite sites can be joined
in the interval at cost at most two, including staying at
\(w\). Otherwise, say both right minima are at least
three. The prefix lemma gives \(F_i\ge2f_i\) on the
right, so \(H_R\ge0\). Thus \(H_L=-2\) and both left
sites have data \((2,3)\). Write \(g\) for the right
minimum at \(w\). Joining there gives \(d\le2+g\).
But the switch from \(a\) to \(w\) gives
\[
                   b\ge3+3+2g>2d+1 ,
\]
the final contradiction.

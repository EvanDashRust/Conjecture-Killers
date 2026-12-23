# Exact power matching down a binary family of ordinary poles

Here is a finite obstruction to recursive parallel extensions of a
long two-terminal graph. It uses true powers, and unit changes only
on the small pieces joining the children. No interpolation is
required in the large children. In particular the error above twice
the distance need not be bounded.

A full pole here is connected simple and dyadic-free, with two
specified bivalent terminals and all other degrees at least three.
Take its order below the [one-defect minimum](terminal_comparison.md)
N. As usual this is a comparison hypothesis. One can instead require
the particular order tests used for terminal fusion, pruning
one-defect pieces and [the unit theorem](spare_unit.md).

A split of a full pole with terminals s,t is a partition of its
vertices into four nonempty connected sets. There is a left piece
at s, a right piece at t, and two child full poles. The only edges
between parts are four actual edges. Each child has one edge
from its first terminal into the left piece, and one from the other
terminal into the right. No distinctness of the two contact sites
in a side piece is required. Its terminal may itself be a contact
site. Each child has its two indicated terminals.
Use all edges inside each part. The width of a split is the
maximum total added length to traverse a child from s to t,
counting one left connector, the two edges and one right connector.
The connectors are arbitrary simple paths from the side terminal
to the corresponding contact site, of length zero at a coincidence.

**Theorem.** Fix an integer \(H\ge2\). Suppose a rooted binary
tree of these splits has all widths at most H. Include all its
nodes, with the root and leaves. Suppose every node has a terminal
path of power price, all such prices across the tree belonging
to a common set of at most two dyadics. Then its full depth is
bounded solely in terms of H. Full depth r means every node less
than r steps below the root splits. The following crude explicit
bound works. Put \(R_0=0\) and for i=1,2 set
\[
 k_i=H(R_{i-1}+2)+5,\qquad n_i=3Hk_i+3H,\qquad
 R_i=(H+1)n_i+R_{i-1}+4 .
\]
Then full depth is less than \(R_2\).

**Application.** This excludes arbitrarily deep bounded-width
binary families in any sequence of full poles with distances
\(d\to\infty\) and terminal maxima \(b\le 2d+o(d)\).
Take only the fixed depth in the theorem. Every node then has
terminal distance at least d minus H times its depth and maximum
at most b, by lifting, so all prices lie in a common range of
ratio less than four. Each node supplies a power price by
identifying its terminals. There is no terminal edge or common
neighbor at these distances. The merger is simple, with degree
four at the merger, and a forced dyadic opens at it to a path
of that same length.

## What the small pieces allow

Every actual s,t path traverses one child exactly once and uses
only its two connectors in the rest. This follows from the
two edges at each child and the lack of direct edges between
side pieces. Any choice of a child path and its two connectors
works. Two child passages, one in each, can be closed into a
simple cycle with all four edges and one path between the two
contact sites inside each side piece. Indeed these latter paths
are disjoint and allowed to be trivial for shared hosts. Fix such
a closure price \(c\le 2H\) by taking shortest connectors
between contacts and bounding them via the two respective
terminal routes. This bound includes all four edges.

A split is either the one with singleton side pieces, or some
child has two consecutive added lengths. Here are the degree
details. In a nonsingleton side R let its terminal be s and
the two contacts be x,y.

* If s does not coincide with a contact, it has degree two
  within R. For \(x\ne y\) both contact degrees are at least
  two and all other nonterminals have degree at least three,
  so [the one-spare unit change](spare_unit.md) applies between
  s and x. If \(x=y\) and its degree in R is at least two
  the same applies. If this common contact is a leaf, strip it.
  Its neighbor cannot be s, since then s becomes a leaf and
  stripping it too leaves a nonempty one-defect graph. The
  new endpoint has degree at least two. Apply the unit change
  and restore the last edge.
* If \(s=x\), the other contact y differs from s since R is
  connected and nonsingleton. Now s is a leaf. On deleting s
  its neighbor and y have degree at least two if distinct.
  They cannot coincide. In that case the remaining graph is
  nonempty with only that vertex possibly low, and contains
  more than one vertex since y needed at least two neighbors
  within R. Prune a possible leaf to contradict the one-defect
  comparison. Thus apply the unit change to the two distinct
  sites and restore the edge.

Fixing the other side gives the claimed two consecutive lengths.
Call a move to such a child variable. At a singleton split the
added length on both moves is 2, and the cycle closure costs 4.

## The constant case costs at most two levels

At a singleton split sufficiently far from the leaves in the
application, each individual branch must itself offer a power
between s and t by fusion. In the abstract statement this
still holds. In the branch consisting of one child and its
two edges, identifying s,t adds one bivalent adjacent to
the two distinct terminals of the child. Its order is below N
and all other degrees are at least three. Thus the forced
cycle supplies the power price on that branch, counting the
two edges. The two branches cannot offer the same power, since
the sum would be dyadic. Consequently both possible powers
must occur in the terminal menu at every singleton split,
and such splits are impossible with only one power.

There cannot be three successive full levels all of singleton
splits. In such a configuration take a power P in the menu
at the top. Its path through one child has residual price
\(P-2\) there. In a grandchild its residual price is \(P-4\).
The other grandchild of that same child has a singleton split
and hence offers P. Close these two passages by the four
edges at their parent, obtaining the forbidden \(2P\).
Thus from any node with three full levels remaining, a downward
path of at most three steps can include a variable move.
No claim is made that a prescribed ray sees variable moves.

## Exact matching on the other side

Induct on \(i=1,2\) possible powers. Depth zero with zero
powers is impossible. Assume full depth \(R_i\), and put
\(r=R_{i-1}, k=k_i, n=n_i\). Choose a power P at the root
and one particular terminal path of that length. At every
node with at least r levels remaining, some node within r
steps below it, possibly that node itself, offers P. Otherwise
we have a subtree of full depth r on at most \(i-1\) powers.

Follow the actual path down for n levels, accumulating added
length L, so \(2n\le L\le Hn\). At this node the prescribed
path enters one child and its price in that child is
\(P-L-a\), for some \(2\le a\le H\). Choose a closure cost
\(c\le 2H\) at this node. It is enough to find a terminal
path in the **other** child of price \(P+T\), with
\[
                  T=L+a-c,\qquad 2n+2-2H\le T\le H(n+1).
\]
Then closing the two actual paths gives \(2P\).

Starting from that other child, move down to collect k variable
moves using at most \(3k\) steps. On them retain the two
consecutive options. Elsewhere fix one option. The smaller
total price of this descent is at most \(3kH\), hence
below \(T-k\) by the choice of n.

Continue down with arbitrary fixed choices until this lower
total first reaches \(T-k\). Its overshoot is at most H and
the total number of steps since entering the other child
is at most \(Hn\), by the lower cost two per step and
\(T\le H(n+1)\). The chosen depth leaves at least r further
levels, so descend at most r more steps to a node offering P.
With these choices the total lies between \(T-k\) and
\(T-k+H(1+r)\le T\). Choose just enough of the k unit changes
to reach T. Distinct levels involve disjoint connectors,
and all the choices compose with the final P path. This yields
the desired cycle and proves the theorem.

The result does not force a split at an arbitrary ordinary pole,
bound the intervening connectors of a split, or rule out a
hierarchy in which a route crosses several large children in
series. Those transitions require additional arguments.

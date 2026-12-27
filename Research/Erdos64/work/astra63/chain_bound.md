# A clock bound for connected layers with two signed comparisons

## Statement independent of cubicity

Let \(W_1,\ldots,W_h\) be disjoint connected finite graphs of orders at
most \(B\), with \(B\ge2\) an integer. Each has two distinct left
contacts and two distinct right contacts. Contacts on opposite sides
of a single layer may coincide. Match the right contacts of each layer
to the left contacts of the next by two edges in either order.

Assume each layer has at least one pair of vertex-disjoint simple
left-to-right paths using all four contacts, with trivial paths allowed.
Let \(A_i\) be the set of total lengths over either matching.
A layer is **active** when
\[
                 2\in(A_i-A_i)+(A_i-A_i).
\]
In particular an actual step of one or two suffices. Pick any
reference linkage in each inactive layer. Write its cost as total
length plus two, and let \(G\) bound the sum of these costs on any
consecutive run of inactive layers. Take \(G=0\) if all layers are active.

**Claim.** If the chain has no simple dyadic cycle, put
\[
 R=12B+2,\qquad K=\lceil\log_{4/3}(2(B+G))\rceil.
\]
Then
\[
      \#\{\text{active layers}\}\le R(4K+2),\qquad
      h\le4R(B+G).
\]
Thus an all-active chain has length \(O(B\log B)\). The proof uses no
bound on the sizes of possible pieces outside the chain and no fixed
matching of the two passages.

## Choosing the references before the clock

Give each active layer an ordered pair of signed comparisons with
changes \(\delta\) and \(2-\delta\). Two paths in a linkage occupy
their total length plus two vertices, including when one path is
trivial. Thus there are at most \(2B+1\) possible first changes.
For each value of \(\delta\), in layer order pair consecutive occurrences
(first and second, third and fourth, and so on). At the first layer
of a pair use the first comparison, at the second use the second
comparison. The first option is the reference, and the second is its
alternative. Use arbitrary references on any unpaired layers.

In any contiguous interval with \(a\) active layers at most two
occurrences per value are unmatched within the interval. Each complete
pair switches simultaneously by exactly two. Thus every even adjustment
from zero up to \(a-2(2B+1)\) is available when the latter expression
is nonnegative. The possibly negative individual changes have already
been incorporated in the choice of references. Nothing is changed
outside that interval.

## Caps, phases and the dyadic target

Write \(t_i\) for the reference total and \(c_i=t_i+2\), so
\(2\le c_i\le B\). Extend the disjoint paths in each connected layer
to a spanning tree. Let \(\ell_i,r_i\) be the respective tree distances
between the left pair and the right pair. Tree coloring gives
\(\ell_i+r_i\equiv t_i\pmod2\), simply by summing the four endpoint
colors with their multiplicities. This covers coincident opposite
contacts as well.

Set \(F_1=0,\ F_{i+1}=F_i+c_i\). At \(i<j\), use just the right cap
in layer \(i\), the left cap in layer \(j\), and through paths in every
interior layer. This is one simple physical cycle of reference length
\[
        H_{ij}=F_j-F_i+r_i-t_i+\ell_j.
\]
Indeed two disjoint tracks continue through every intervening matching
in either order. The caps join the two tracks at their two ends. No
cap must avoid any path of the same layer because it is used in place
of that layer's through paths. In particular \(H_{ij}\) is even if
\(F_i+\ell_i\) and \(F_j+\ell_j\) have the same parity. The displayed
correction to the clock difference lies in \([-B,2B]\).

Suppose there are three increasing indices such that both successive
clock gaps lie in \([D-3B,D-2B]\) for a power of two \(D\), and each
such gap spans at least \(R\) active increments, counting the starting
layer and excluding the ending one. Two of the three indices have equal
phase. For adjacent choices the deficit to \(D\) lies in \([0,4B]\).
For the outer choices the deficit to \(2D\) lies in \([2B,7B]\).
There are at least \(R-1\) active layers **strictly inside** the chosen
interval. Their available even adjustment reaches at least
\(R-1-2(2B+1)=8B-1\ge7B\). This forces a simple dyadic cycle.

## The logarithmic bound

Partition the increments \(c_1,\ldots,c_{h-1}\) into successive groups,
ending each immediately at its \(R\)-th active increment. Keep a final
incomplete remainder. Write \(w_1,\ldots,w_N\) for the weights of the
complete groups and \(S_j=w_1+\cdots+w_j\), with \(S_0=0\).
Every complete group has
\[
                 2R\le w_j\le W:=R(B+G),
\]
since it contains at most R inactive stretches. The final remainder
also weighs at most W, including its possible last inactive stretch.

Consider the index at the boundary of groups \(j,j+1\) and put
\(w=\max(w_j,w_{j+1})\). If
\[
                \min(S_j,S_N-S_j)\ge 3w,
\]
let \(D\) be the least dyadic at least \(w+3B\). Starting at the
boundary, go in each direction to the first index whose clock gap is
at least \(D-3B\). This threshold is at least \(w\) and less than
\(2w+3B\le3w\), so both indices exist and each gap includes a whole
adjacent group. Each individual advance costs at most \(B\), giving
exactly the three-index test above.

Thus at every internal group boundary
\(\min(S_j,S_N-S_j)<3\max(w_j,w_{j+1})\). On the left of the weighted
median, including equality, we have
\[
                   S_j<3W,\qquad S_{j+1}>\tfrac43 S_{j-1}.
\]
Indeed either \(w_j>S_j/3\) or \(w_{j+1}>S_j/3\). If there are \(t\)
such consecutive left boundaries and \(t\ge1\), then
\(2R(4/3)^{\lfloor(t-1)/2\rfloor}\le S_t<3W\). Hence \(t\le2K\).
The same count from the right gives \(N-1\le4K\) when \(N\ge1\).
Including the remainder and possible active layer \(h\) gives at most
\(R(N+1)\le R(4K+2)\) active layers.

For the total length, choose a complete group covering the weighted
midpoint when \(N\ge1\). The sums strictly before and after that group
are each below \(3W\), by the two boundary bounds or by emptiness.
Thus \(S_N<7W\). With the remainder, \(2(h-1)\le F_h<8W\) and
\(h\le4W\). This is immediate also when \(N=0\), proving the claim
for integer \(G\), as one may always take by rounding a real bound down.

## Application to four-pole chains

The proof in [signed_two.md](signed_two.md) upgrades the paired-shore
gcd conclusion to the two-comparison hypothesis on every individual
piece, with either matching permitted. Consequently every chain of the
pieces considered in the chain section of bounded_four_assembly.md has
order \(O(B\log B)\) **in pieces** in a dyadic-free ambient graph.
This uses no marker edge in the resulting cycle. If a direct two-mark
step theorem is available it suffices to invoke that theorem, since
an actual step is a special case of the comparison hypothesis.

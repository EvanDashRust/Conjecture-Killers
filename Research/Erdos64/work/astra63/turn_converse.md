# When fixed turn prices force incidence prices

30 December 2026 UTC. A converse to [the local turn calculation](turn_models.md).
Here each pair of contacts has **one fixed price** for every cycle
using that turn. The conclusion need not apply to systems choosing
different prices for the same turn on different cycles.

Let \(Q\) be a finite simple 3-connected graph. Give each edge e
an integer seam length \(s_e\ge1\). At each vertex v give every
unordered pair of distinct incidences i,j an integer turn price
\(p_v(i,j)\). Suppose every simple circuit C has total price
\(D|C|\), summing its seams and its prescribed turns, for a fixed
integer D. Then there are **unique signed half-integers**
\(t_{v,i}\) satisfying
\[
 p_v(i,j)=t_{v,i}+t_{v,j},\qquad
 s_e+t_{v,e}+t_{w,e}=D\quad(e=vw).
\]
All incidences have the same fractional part. Conversely these
equations suffice, by summation. For an actual lift the chosen
turns must still be paths of the indicated prices in private cells
with the required physical seam separation. An individual incidence
need not itself represent a length.

## Four contacts

Subtract D from every seam. All cycle costs are now zero. Fix v
and four different neighbors \(a,b,c,d\). Suppose that disjoint
paths in \(Q-v\) realize the pairing \(ab\mid cd\). Join these
paths by one shortest link meeting them just at its ends. In this
tree each path from the first pair to the second uses the entire
link. Close each of the four paths through v. Its cost away from
the turn at v is the sum of a term depending only on the first
endpoint and one depending only on the second. Indeed the turns at
the two ends of the link depend only on the arm on that side,
since the link has positive length. This includes the case when
a link end is one of the four specified sites. Therefore
\[
                    p_v(a,c)+p_v(b,d)=p_v(a,d)+p_v(b,c).
\]
At least two different pairings are available. In the 2-connected
graph \(Q-v\) apply vertex Menger between any two disjoint pairs of
sites. Then apply it between the two endpoint pairs of the paths
obtained. This gives a different pairing. Consequently all three
pair sums agree.

For an incidence i choose any other two j,k and put
\[
            t_{v,i}=\tfrac12\big(p_v(i,j)+p_v(i,k)-p_v(j,k)\big).
\]
The four-contact identities give independence of the choices by
changing one of j,k at a time. At a cubic site the other pair is
unique. This proves additivity and uniqueness. Now put
\(w_e=s_e+t_{v,e}+t_{w,e}-D\). Its sum along every cycle is
zero. At each edge e there is a theta with e as one branch by
3-connectivity. Add the zero sums on the two cycles using e and
subtract the third to get \(2w_e=0\). Integrality forces the
fractional parts to agree at a vertex and across each seam.

## Triangles

For a **triangle cell** with one incidence at each of its three
sites, each pair price can independently equal one or two. Up
to permutation the complete list of incidence triples is
\[
  (1/2,1/2,1/2),\quad(0,1,1),\quad(1/2,1/2,3/2),\quad(1,1,1),
\]
according as zero, one, two or three turns have price two. In a
connected quotient carrying the incidence equations at integer
seam prices one can use only the integral types together, or only
the half-odd types together. This parity conclusion uses the
equations, even without 3-connectivity.

If the **quotient itself** is a triangle, only the total price
equation is imposed. This is the bivalent cycle case. Orient any
such cycle, set \(x_i\) to its outgoing incidence at i and
\(p_i-x_i\) to its incoming one. The seam equations require
\(x_{i+1}-x_i=s_{i,i+1}+p_{i+1}-D\). They close exactly when the
total cycle price is correct. One may choose the first value
freely, so the 3-connected uniqueness conclusion does not apply.

## General quotient once additivity is known

Suppose Q is only connected but all its tables admit additive
representations, automatic for subcubic graphs. One may initially
split a bivalent turn arbitrarily. For each nonbridge edge e let
\(S_e\) consist of e and all other **nonbridges** f for which
deleting e and f disconnects Q. These are the classes of nonbridge
edges lying on exactly the same cycles. Then the exact condition
for all cycle prices is
\[
                         \sum_{f\in S_e} w_f=0
\]
for every nonbridge e. Original bridges have no restriction.

Indeed after deleting e the bridges separating its ends are exactly
\(S_e-\{e\}\), since a cycle containing e must also traverse every
other edge in its two-edge cuts. Along the bridge-tree chain take
two edge-disjoint paths between the required contacts inside every
intervening bridgeless component, using two empty paths at a
coincidence. This gives two paths between the ends of e sharing
only those bridges. Closing both by e gives two cycles with
intersection exactly \(S_e\). Their symmetric difference is a
disjoint union in edges of simple cycles. Subtract its zero weight
from the sum for the two cycles to obtain the formula. Conversely
a cycle uses each class in full or misses it.

## Two limitations

Three-edge-connectivity alone does not ensure vertex additivity.
Take two copies of \(K_4\) sharing just an edge uv and its ends.
Use seams of length eight and turn prices eight everywhere except
as follows. A turn between the two sides at u, using no shared
edge, costs nine. Its counterpart at v costs seven. Every simple
cycle using nonshared edges on both sides has both these turns,
so every cycle has price \(16|C|\). At u the pair sum within the
two sides is 16 and both crossed sums are 18. Each nontrivial cut
splits at least one complete graph, so Q is 3-edge-connected.
Actual cells can be made by subdividing a complete graph on
each cell's contacts with each link given its prescribed turn
length. The host has no cycles of length four, eight or sixteen.
A cycle inside a cell has length at least 21 and one leaving a
cell needs at least three seams. There are many bivalents, so this
is a control for the fixed-price assertion only.

Nonnegativity need not hold in the unique solution. Three
consecutive contacts on a hexagon allow turn prices one, one and
four, using the long arc between the outer contacts. Their values
are \((2,-1,2)\) in path order. This can occur on a \(K_4\)
quotient by placing singleton cells elsewhere and using seam
lengths \(D-t_{v,i}\) at these contacts and D on the other edges
for any \(D\ge3\).

With enough slack one can move every negative contact outward
into its seam. Add \(\lceil -t_{v,e}\rceil\) successive seam
edges to its cell and move that incidence to the new end. This
preserves the pricing identities and physical separation whenever
each seam retains at least one edge. A sufficient condition at
integer \(D\ge2\) is that every incidence opposite a negative
incidence have value at most \(D-1\). If both are negative,
rounding the two extensions loses at most one extra unit in total.

## Independent finite checks

The [integer elimination check](check_turn_converse.py) and
[receipt](check_turn_converse.txt) test all 1,795 labelled simple
3-connected quotients on four through six vertices. For m seams
and r unordered turns the full cycle matrix has rank \(r-m\),
as predicted by the \(2m\) independent incidence parameters among
\(m+r\) prices. The edge-only rank equals the number of distinct
nonzero edge columns on these examples and on all connected simple
graphs of orders two through five. The checker also tests the
four triangle types and all 30 cycles in the shared-edge example.
These checks are separate from the proof above.

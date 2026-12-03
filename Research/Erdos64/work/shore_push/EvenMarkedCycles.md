# A parity consequence for an exact short/long decoder

Every finite connected bridgeless loopless cubic multigraph has a
simple even cycle through any two distinct prescribed edges, allowing
a two-cycle of parallel edges in the multigraph statement.

First take a three-edge-connected graph. The case with parallel
edges is a two-site dipole (otherwise their ends determine a cut of
size at most two). In the remaining simple cubic case the graph is
three-vertex-connected. Sign every edge negative. Theorem 1.1 of
DeVos and Nurse says that either cycles through the two marks f,g
have both parities, or one of three exceptions occurs. There is no
mixed parallel class. The remaining exceptions imply C−{f,g} is
bipartite: in the shared-vertex exception that vertex is a leaf
after deletion. Fix a bipartition of the deletion, and write i,j
for the numbers of restored edges within the two sides X,Y. Cubicity
gives 3(|X|−|Y|)=2(i−j). Since i+j≤2, i=j. It follows that either
neither or both of the marks stay within color classes, so a cycle
through both is even. Such a cycle exists by 2-connectivity.
[Signed two-edge theorem](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972)
and [earlier parity work of McCuaig and Rosenfeld](https://doi.org/10.1016/S0304-0208(08)73033-0).

For a two-edge cut cap each side by joining its two inside ends.
The ends are distinct (otherwise the third edge is a bridge), the
caps are smaller loopless cubic graphs and are bridgeless: a bridge
of a cap would lift to a bridge of the original by allocating the
other side, or the cap edge is covered using connectedness of the
side itself. If the two marks are in the same side, take its even
cycle by induction. If it uses the cap edge, replace that edge by
the two joins and the odd path obtained from an even cycle through
the cap edge in the other capped side. If the marks are on different
sides take both such odd paths through their respective prescribed
marks. A marked joining edge just requires the crossing construction,
which includes both joins. Each replacement is vertex-simple and
preserves parity. This finishes the induction.

Apply to the actual cubic case of `TwoMarkedDecoder.md` with
distinct nonparallel marks and its private physical subdivision.
The short edge represents one physical edge, the long edge three,
and every ordinary edge two. When the decoder is connected and bridgeless there
is a physical two-mate cycle of length divisible by FOUR, since
the corrections cancel on an even cycle that visits both. Its
exponent or odd factor is unrestricted. The analogous parity
claim for a simple 3-connected smoothed decoder with one spare
degree-two site follows by signing the smoothed two-edge route
positive and unit routes negative, provided the two marks survive
as distinct edges. In that case all cycles through the marks cannot
have negative sign: the signed theorem would force their deletion
to be balanced, so the corresponding physical unit-scale graph
with the marks deleted would be bipartite. Its total cubic
deficiency is five; a cyclic uniformly doubled part of such small
deficiency is excluded by the incidence descent. For this variant
one must check that the deletion retains a cycle and that the
smoothed marked lengths describe the claimed elementary routes.

If the exact cubic decoder K has a bridge, every bridge separates
the two marks. An unmarked bridge side is a normal uniformly
embedded singly deficient graph, which can be doubled below the
least host order. In particular neither mark is a bridge. The
bridge-block tree is a chain; each bridge is an ordinary routed
row w and the short-side selected-column syndrome is e_w. Hence

    p_w = r_X1+r_X2 = p_Y1+p_Y2.

A zero right hand side precludes a bridge by the nonzero row labels.
At the two ends, singly deficient doubling forces separate normalized
dyadics using their own marks. Their disjoint physical cycles have
lengths 2D_1−1 and 2D_2+1, where D_1,D_2 themselves are powers of
two. The two exponents need not agree. Between consecutive bridges
is a real ordinary uniform pole with at least 30 sites, by the
previous two-pole census. The entire argument supposes that the
short/long decoder exists with its stated syndrome and geometry.

A disconnected decoder needs its own case. No component may lack
both marks (that gives a smaller uniformly represented cubic graph).
The only possible split has one cubic component per mark, and their
existence forces p_Y1=p_Y2: the long side uses only regular columns
with syndrome e_Y1+e_Y2. In this zero-residue case let V be that
unique regular support and W the unique regular support canceling
the two X-mate columns. A disconnected decoder requires these masks
disjoint, by uniqueness and the two separate component supports.
Conversely, disjoint masks split it: a normal row used in both pools
would require four incidences, and the named rows cannot be used by
the short pool in addition to the long pool's odd hit (degree two).
Thus zero residue and overlapping masks imply connectedness and
absence of bridges. A nonzero common residue forces connectedness
but may permit a bridge chain.

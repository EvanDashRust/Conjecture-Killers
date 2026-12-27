# Exact doubling with adjacent triangles and retained direct links

This is a strict descent in a class complementary to [independent triangles](independent_repeats.md). Here arbitrarily many of the triangles can be adjacent, including entire connected graphs of triangles with many cycles. Direct links between pentagons can also occur. The reduction is a comparison at the [one-defect minimum](terminal_comparison.md#exact-reduction). There is no order threshold.

Let G be simple cubic with a spanning factor of pentagons and triangles. Use all edges outside the polygons as seams. Denote polygon types by P and T. Assume there is at least one T. We can suppose G has no square or octagon. Thus seams have no loops on contracting the polygons for indexing, no two P sites or two T sites have parallel seams, and two seams between the same P and T have diagonal ends at P. These are direct four- and eight-cycle tests as in the mixed proof.

## Constructing a smaller graph

Retain all seams touching T. Choose which P–P seams to retain, deleting the others. Contract each T to one site. At each P split its sockets around the pentagon into a singleton and two disjoint consecutive pairs. The two pairs are the end edges of the four-site path left on omitting the singleton. Contract each pair to one corner, leaving a triangle. Each original seam uses its own socket, now represented by the corresponding group. Call the resulting graph K.

Require that every P group receive at least one retained incidence, with at most one empty group in total. There are no loops or parallel edges. The one point needing care is a pair between P and T, whose sockets at P are diagonal, hence in different groups. All T sites have degree three, and all P groups have degree at least three except the possible bivalent empty group. Thus K has strictly smaller order, with the required degrees even for a one-defect comparison. If no group is empty, this works at the minimum order among all graphs with minimum degree at least three as well. These are not comparisons restricted to cubic graphs.

Suppose G is connected. This also reduces [cycle rank](rank_split.md#the-measure) strictly. Before seam deletions, contracting the two disjoint P edges leaves rank unchanged, while collapsing each T reduces connected rank by one. Edge deletions cannot increase the sum of component ranks. Thus every component of K has strictly smaller rank.

## The allowance test

Give each retained socket i on a P a nonnegative real number \(a_i\). Require the following four conditions.

1. A retained P–P seam has allowance zero at both ends.
2. For retained sockets i,j at a P in **different** groups, \(a_i+a_j\) is at least their distance in the original pentagon, either one or two.
3. For any four retained sockets in a P using all three groups, two lie in one group. Let i,j be the other two. The sum of all four allowances is at least \(3-\operatorname{dist}_P(i,j)\).
4. For sockets i,j attaching to T sites x,y in the same component of the graph of T–T seams, require
\[
                         a_i+a_j\le 1+d_T(x,y).
\]
Here \(d_T\) is distance in that graph, counting seams. For **distinct** sockets attached to the same T require also that both allowances be strictly less than one. Only distinct sockets are tested.

Under these conditions **every simple dyadic cycle in K lifts to a simple physical cycle of exactly twice its length in G**.

### A single passage

On a given K cycle, an internal path of w edges through a surrogate P triangle between two attached sockets has target length \(2w+1\) in the old pentagon. The additional one pays for doubling an outgoing seam. Call the target minus actual length the deficit. When there is just one passage we can use these options.

| Sockets | w | Internal choices used in P | Deficits |
|---|---:|---|---|
| Same group | 0 | 1 | 0 |
| Consecutive, different groups | 1 | 1 or 4 | 2 or \(-1\) |
| Consecutive, different groups | 2 | 4 | 1 |
| Diagonal | 1 | 3 | 0 |
| Diagonal | 2 | 3 | 2 |

The least deficit is at most the allowance sum by condition 2. A nonnegative deficit is always available. The negative value in the second row is important to the test.

### Two passages

A simple K cycle using four seams at a P uses either two singleton visits to its two pair groups or a singleton visit to one pair group and a one-edge transit through the other two groups. This is forced by the three distinct surrogate sites. A singleton visit uses the unit arc in the old pair. In the first case the two unit arcs are disjoint and give total deficit zero. In the second case they leave a path on three sites for the remaining transit. Its length is the old distance of i,j, so the combined deficit is \(3-\operatorname{dist}_P(i,j)\). This establishes condition 3's use, including the case of a diagonal whose longer arc is blocked. The same pairing is always preserved.

### Paying across the circuit

Let a K cycle visit t old T sites. If it contains only T sites, use a unit turn in each old triangle and the doubling is exact. A cycle inside a single surrogate P is a triangle. Otherwise the number of interpolygon seams on the cycle is the number of P passages plus t. The T sites can independently supply zero or one extra edge beyond the unit turn. Thus to realize twice the K length it suffices that the **sum** of the P deficits lie in \([0,t]\).

Each nonempty run of T sites between P sites pays the two endpoint allowances by condition 4, since the run uses at least \(1+d_T(x,y)\) vertices. Direct joins pay zero. The sum of the least deficits is consequently at most t. If it is negative, change choices upward until the sum is nonnegative, possible by the table. Each change is three units, so on first reaching nonnegativity the sum is at most two. This proves the required inequality for \(t\ge2\).

If \(t=0\) all used P sockets have allowance zero. Only same-group turns are possible. For \(t=1\) there are two sockets with possibly nonzero allowance, both attaching to the same T and each strictly below one. They cannot belong to one pentagon, since their required diagonal would cost two in condition 2 and they cannot share a group. At every P there is therefore at most one positive allowance, strictly below one. Again only same-group turns are possible. This covers both small cases at deficit zero. The physical replacement respects all simultaneous visits and keeps the cyclic connection pattern. This proves the exact lift.

## A test by propagation if all direct seams are deleted

Suppose each P has at least three seams to T, except that one P may have two. Delete all P–P seams. We can choose the groups so the empty-group budget holds. With at least three retained sockets there are at most two omitted ones. If two are omitted, choose a retained singleton putting them in different pair groups. For adjacent omissions take the opposite singleton, and for nonadjacent omissions they are already separated. With only two retained sockets choose one of them as the singleton.

Call a P socket short if its T neighbor has two or more P incidences, counted with multiplicity. Use two relations on the retained P sockets.

* Relation D means two diagonal sockets of one P.
* Relation B means the two sockets attach to distinct T sites joined by a single seam.

If there is **no alternating walk from a short socket to a short socket**, starting and ending with D and alternating D and B, the preceding descent works. This includes a walk of just one D step, and the initial and final sockets may agree on longer walks.

To prove this assertion, mark every short socket minus. Propagate a minus across each D to a plus, and a plus across each B to a minus, until stable. If both signs occur at one socket, concatenate the two generating walks there, reversing one. This gives the prohibited walk, since a generating walk for a plus ends in D and one for a minus is empty or ends in B. Conversely such a walk propagates both signs. Without a conflict assign \(1/2,3/2,1\) at a minus, plus, or unmarked site respectively. A diagonal then receives at least two and any pair at least one. Four sites receive at least two. At a T with two or more attachments all have \(1/2\). Adjacent T sites cost at most two in total at their attached sockets because any plus forces a minus across B. All longer T runs can supply three units. This proves all the requirements. In particular such a walk is **necessary** in a least graph of this class. It need not itself have disjoint physical support.

## Keeping some direct seams

Here is a separate consequence. Suppose every T has at most one P incidence. Allow P sites with just two T incidences if their two sockets are diagonal, and every other P has at least three T incidences. For each P with two, use the socket *between* its two contacts on the short arc. Suppose the seams at these intermediate sockets pair up these P sites, going from intermediate socket to intermediate socket. Keep these direct links and no others between P sites.

At a P with two T contacts use its intermediate socket as the singleton. Then each pair group has exactly one T contact. At any other P take the preceding full grouping. Put allowance one at every T contact and zero on every retained direct edge. At the two-contact sites the singleton is consecutive to both other retained sockets, and the remaining pair has enough allowance even at distance two. The T test follows since distinct attached T sites need at least two T visits. No degree defect is needed here. A whole set of neighboring triangles is allowed between visits, without any upper bound on its size.

## Direct physical controls

[The checker](check_triangle_allowance.py) constructs three explicit cubic hosts with no square or octagon. The first uses six pentagons and a ring of twelve triangles. It retains three direct seams between pentagons. The second uses five pentagons and a path of thirteen triangles. Its four short labels propagate to ten minus and five plus sockets. The third has two pentagons, each using all its contacts, and a ring of ten triangles.

For every dyadic cycle of the three actual smaller graphs, enumerate the possible physical arcs on each polygon, checking disjointness for the complete system of visits to that polygon before adding its length. Pick a simultaneous solution at the doubled length. Verify each actual edge of the resulting cyclic order and the distinctness of all vertices. The [receipt](check_triangle_allowance.txt) records 920 lifts, including 14 with repeated visits to a pentagon.

~~~sh
python -B check_triangle_allowance.py
~~~

This gives usable sufficient conditions for descent at a finite graph. A failed allowance assignment does not preclude all forms of doubling. The alternating walk is an obstruction to the particular sign test, not a certificate of the absence of a different reduction.

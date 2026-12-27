# Exterior returns at four ports

Assume the cubic case of the one-defect minimum with the bivalent preference from finite_rotations.md. Every return between two ports of a piece includes both joining edges and otherwise stays outside the piece. Internal prices count just the edges inside the piece. Dyadics D are powers of two at least four and may differ between tests.

## A port shift and the reason to keep the pairing

Suppose a subgraph A has four ports, each with one exterior edge, and no other joining edges. Let i be one port with outside neighbor I. Move iI to xI for an interior cubic vertex x. This is simple since x already has three neighbors in A. It keeps order and size, makes x quartic and makes i the only bivalent. A dyadic is forced and it uses the moved incidence. The same argument works whenever the proposed new edge is absent and the degree budget is as stated.

For a single exterior return, record all internal prices between its old endpoints. For an exterior pairing on four ports, record all totals from the two *other* pairings of the four internal ends, requiring two vertex-disjoint paths. Those are exactly the totals that close the same exterior returns into **one** simple cycle. If a forced dyadic uses four joining edges, its exterior returns are vertex-disjoint including their outside endpoints. Using the old total from either alternate internal pairing is legitimate. The conclusion also holds if exterior neighbors are shared in the graph since the actual pair of exterior paths would have to be disjoint.

Consequently at least one internal price or paired total after the move must be absent from the corresponding old table. The outside label i stays fixed when reading the table, and only the physical internal end changes from i to x. This is a one-edge avoidance test with an exact lift for a second visit.

## An excluded ten-site graph and two forced exterior prices

Start with a triangle X,Y,Z and join U to its vertices by three disjoint arms

                U B A X,       U C Y,       U D Z.

The eight-site graph has ports A,B,C,D. Also consider adding a three-edge path C,P,Q,D with new interior sites, giving a ten-site graph with ports A,B,P,Q. Both configurations are induced whenever they occur in a dyadic-free cubic graph. In each configuration every possible extra edge is between ports already joined by a path of length three or seven.

For eight sites the old tables and all new costs are as follows. Intervals are inclusive integers. The last two columns list only the added values.

| Exterior endpoint set or pairing | Old costs | Move B to X | Move A to U |
|---|---|---|---|
| AB | 1,5,6 | — | — |
| AC or AD | [3,7] | — | 1 |
| BC or BD | 2,[4,7] | 3 | — |
| CD | [2,4],6,7 | — | — |
| AB with CD | 5,6 | — | — |
| AC with BD or AD with BC | [3,6] | — | — |

Thus a B to C or D exterior return has length D₁−3. An A to C or D exterior return has length D₂−1. Both powers are at least eight since a length one or three respectively would close to eight using seven or five. There is no claim that they use different ends, equal dyadics or disjoint paths.

The first return is rigid. Its exterior length admits **no change of +1, −1, −2, −3 or −4** between the same two ports while staying outside. Any such price would meet the old menu to give D₁. Hence the return misses every cubic triangle entirely outside this piece. A simple path between ends off a cubic triangle that visits it enters and exits just once, using one or two of its edges, and those transits are interchangeable. The same length obstruction forbids chords spanning two through five steps of this return. Closing the original return inside gives actual cycles of lengths D₁−1 and D₁+1 through D₁+4 with the very same exterior.

For ten sites moving the B incidence to X preserves **the complete table**, including all simultaneous totals.

| Exterior endpoint set or pairing | Costs both before and after |
|---|---|
| AB | 1,5,6,8,9 |
| AP or AQ | [4,9] |
| BP or BQ | [3,9] |
| PQ | 1,[4,6],8,9 |
| AB with PQ | 7,8 |
| AP with BQ or AQ with BP | 2,[5,8] |

This contradicts the port shift test. In particular **the eight-site graph cannot have a three-edge exterior return from C to D**. The eight-site old CD menu itself does not rule that price out. The numerical tables are checked by direct internal path and disjoint-pair enumeration below.

## Two triangles joined by a single edge

Write the triangles as u,a,b and v,c,d, with bridge uv of the piece. Their four ports are a,b,c,d. There is no further joining edge by square exclusion. The two same-side pairs have prices 1 and 2, and every cross pair has prices 3 through 5. Only the internal pairing ab,cd can be disjoint since two cross routes would both require uv. For each cross pairing of the exterior the old internal totals are 2,3,4. A same-side exterior pairing has no closing total.

Each same-side return has length at least four and cannot have length six or seven. Each cross return has length at least six. Indeed lengths one and three through five close to four or eight, while length two gives a pentagon carrying both triangles on disjoint edges, excluded by closed_poles.md. In particular all four outside neighbors are different.

There are **two matching requirements** on the two by two set of cross pairs.

1. Returns of lengths D−2 meet every row and column. For instance let I be the exterior neighbor of a. Use a D+1 cycle through I,a,u. This turn has nonadjacent ends. A same-side transit through u could be shortened by one. A double passage would have to pair a with b, where the route through u could again be shortened by one. Thus this is one cross transit, necessarily of minimum price three. This gives the return D−2.
2. Returns with length D or D−1 also meet every row and column. By the even merger test of petersen_incidence.md take a path from I to v of length D avoiding Ia. These vertices are nonadjacent with no common neighbor, by the lower bounds on exterior returns. It crosses once or three times. With one crossing at b it continues via b,u,v or b,a,u,v, forcing an ab return of length D−1 or D−2. Both close to dyadics. With one crossing at c or d it continues by one or two edges to v, giving the stated cross return. With three crossings the first interior traversal must be c,d or its reverse since the final arm ends at v. The two returns are then cross-paired. The interior cost is three or four, from the edge cd and the last b to v arm. Adding the missing edge Ia at the start of the exterior count gives a total exterior price D−2 or D−3, both forbidden by the matching table.

A two by two relation meeting every row and column contains a perfect matching. No particular matchings or powers are synchronized. The price classes are disjoint in the permitted range, so there are at least four different physical cross returns. In addition a D+1 cycle through I,a,b requires either an ab return of length D or two disjoint cross returns with total D−1. The cross passage through b would be nonminimal, and the minimum double passage costs two. This also holds on the other side.

Two returns on complementary cross pairs of lengths D−h and D−k with the **same** D and h,k in {0,1,2} must intersect if h+k≥2. If disjoint, the same-side arms supply h+k to close at 2D. This is a genuine disjointness restriction.

**When a matched pair uses six edges each.** Let the two paths go from a to c and b to d. They meet by the preceding restriction. At every common vertex the two depths counted from the left coincide, since otherwise swapping tails gives a walk of length less than six between opposite ports and hence a shorter simple cross return. Their first and last common depths p,q have p<q, as a single intersection would require degree at least four. Their initial arms give an ab return of length 2p, terminal arms a cd return of length 2(6−q). Both lengths are at least four and neither equals six. Thus p=2 and q=4. The middle two-edge segments coincide by square exclusion. Both same-side returns have length four and switching along the common middle yields length six on both remaining cross pairs as well.

## A physical limit to this argument

The joined triangles can replace P in the growing tree construction of petersen_ball.md. All ports are restored. Arbitrarily deep cubic neighborhoods can pass all the pair and turn tests there simultaneously in a 2-connected dyadic-free subcubic graph with independent bivalents farther out.

For the old internal pairs, request returns D on each same-side pair and D−1 and D−2 on each cross pair, with separate sufficiently large powers. They all fit inequality (1) there since the missing costs 0 on the same side and 1,2 across are below the corresponding distances. Here are representative witnesses up to symmetry.

* On uv, prefix and suffix a cross return D−2 with one edge each for the even alternatives. For ua avoid b using u,v,c and a return c to a of length D−2. For ab avoid u with the exterior return D.
* On u,c use u,v,d,c and u,a followed by a return of length D−2 as the two odd choices. Replace that return by D−1 for the even path avoiding v.
* On a,c use the direct length-three path and the D−1 exterior return. For the even choices, insert b or d separately into the direct route to give length four.

These also give the two cycles through every old turn with nonadjacent ends by avoiding its center. For internal-to-tree pairs use the same condition (2) there, taking only prices strictly below the smallest internal return value. At r=1,h=1 with x adjacent to the root port i, only one first direction works this way. The other uses the old three-edge path from x through the third triangle corner and i to the first child. Its last incidence differs from that of a new downward request. The downward option avoids i for the turn test. All other eligible cases have both outward options. This is a check through r=7, since 5+1−7 is already negative. The rest of the construction, including both exterior-site choices, applies unchanged. These controls leave many bivalents outside the tested ball.

## Checks

Use python -B check_joined_triangles.py for check_joined_triangles.txt. The labels in the tables of the first part are A,B,U,C,D,X,Y,Z,P,Q in order from zero through nine. The joined triangles use u,a,b,v,c,d in order from zero through five. The checks enumerate all finite internal costs including disjoint pairing totals, the three-crossing cases, the depth arithmetic and the coverage options. They neither search the exterior graph nor treat the returned lengths as independent where disjointness is required.

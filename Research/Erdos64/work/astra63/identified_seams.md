# Strict descent by identifying direct pentagon seams

29 December 2026 UTC. This is a reduction at an actual minimum, distinct from the order-free [nonisolated chains result](nonisolated_chains.md). It removes restrictions on the adjacency pattern of triangle contacts, including adjacent contacts on a pentagon. It uses an identification at a retained direct seam to increase the available local allowance in [triangle allowance](triangle_allowance.md).

**Theorem.** Let a nonempty finite simple cubic graph have a spanning triangle and pentagon factor. Assume every triangle sends **at most one** seam to pentagons. Suppose every pentagon sends at least two seams to triangles. Then either the graph has a simple dyadic cycle, or a strictly smaller simple graph of minimum degree at least three without any dyadic cycle exists. The same statement holds in the [one-defect comparison](terminal_comparison.md#exact-reduction), with a smaller graph of that class.

The assertion also holds when some pentagons have just one triangle seam, provided these exceptional pentagons are pairwise nonadjacent by direct seams and each has a direct neighbor sending four seams to triangles. A more general selection criterion is below. There is no assumption on the number, shape, internal cycles, or branch lengths of the components joined by triangle-to-triangle seams. In particular a triangle with a lone pentagon seam can have two neighbors with no pentagon contact.

Use P for a designated pentagon and T for a designated triangle. The all-T case is immediate by contracting each T to one site and doubling a donor cycle with unit triangle transits. A parallel pair would already give a square and the donor is smaller. We now assume some P is present and the original graph is dyadic-free.

## 1. A direct projection and a matching

The graph D on the pentagons using just their direct seams is simple by the direct square and octagon tests of [the pentagon theorem](pentagon_factor.md). There is no dyadic cycle in D. Indeed on h sites of a simple cycle with q diagonal pentagon turns the prices include
\[
                2h+q+[0,q]+3[0,h-q].
\]
When h is a power of two take \(2h\) for \(q=0\), and \(4h\) for \(q\ge2\) by the full interval. For \(q=1\) the required increment \(2h-1\) is zero or one modulo three and the available choices again give \(4h\).

If D has any nonempty subgraph of minimum degree two with at most one bivalent, it supplies the smaller one-defect obstruction. For the unrestricted comparison identify the bivalent vertices of two disjoint copies if necessary. A cycle cannot cross the cutvertex. Even doubling the number of pentagons costs fewer vertices than the original graph.

Otherwise **every subcubic subgraph** F of D has a matching covering its vertices of degree three. Here is a direct application of [Tutte's perfect matching theorem](https://people.math.harvard.edu/~lurie/155notes/lecture34.pdf#page=1). Add a clique of \(|V(F)|\) new sites, each adjacent to all original vertices of degree below three. For a deleted set S including the entire clique there are at most \(|S|\) remaining components. Otherwise all surviving low sites lie with the remaining clique. Each odd component outside that one has only cubic vertices of F and has an odd number of edges to the deleted original sites. A single edge would give a forbidden one-defect subgraph. Therefore there are at most \(|S|\) such odd components since each requires at least three of these edges. Including the clique component gives at most \(|S|+1\), and parity improves this to \(|S|\) since the enlarged graph has even order. A perfect matching restricts as required.

## 2. A local selection criterion

Keep a subset R of the direct seams and every seam touching a T. A P retaining no incidences may be omitted. At least one P or T must remain. At each other P divide the retained sockets into three nonempty groups. A group is a singleton or two adjacent sockets, and every retained direct socket must be a singleton. Use three new vertices for the groups, joined as a triangle or as a path of length two. Require the following.

1. A group with triangle seams has at least three incidences in total counting those seams and its local edges.
2. If two direct groups at the same P are joined by a local edge, their original sockets are adjacent.
3. Across each retained direct seam the local degrees of its two groups sum to at least three.
4. The retained graph R is a forest, or each of its simple cycles has at least two pentagons where the two used direct sockets are diagonal.

Build the donor K by replacing each T by a single vertex, keeping every original seam touching a T, and **identifying** the two group vertices at each retained direct seam. Do not put an edge at that identification.

Each identification class uses only two vertices. Distinct P pieces share at most one vertex since D was simple. Each T has at most one seam to a P, and two T sites cannot have two seams between them by a square. Thus K is simple. All degrees are at least three by the local requirements, and the donor is strictly smaller.

## 3. Every dyadic cycle doubles

Take a simple dyadic cycle in K. A cycle wholly among T sites doubles as before. A cycle inside one local P piece has length three at most. For all other cycles count t used T sites. In a P piece break the cycle into its passages between contacts. Count an isolated use of a paired group with two triangle seams as a zero-edge passage. At a shared vertex change P pieces only when the cycle uses one edge on each of its two sides. Exactly these changes use the corresponding original direct seams.

For a P passage of w donor edges let d be the number of its ends changing P pieces, and let l denote the chosen original internal length on that pentagon. Its deficit is
\[
                           2w+1-d-l .
\]
If the cycle uses p passages and m changes of P piece, then \(\sum d=2m\). The donor uses \(t+p-m\) seams incident to T, and the physical cycle has \(t+p\) seams. Using one unit at every T, the total deficit from twice the donor length is exactly the sum of the displayed numbers. Thus it suffices that this sum lie in \([0,t]\), since each T has one additional unit independently available.

For a single nonzero passage the following are the options. The column lists deficits **before** subtracting d.

| w | Original socket pair | Available deficits before d |
|---|---|---|
| 1 | adjacent | \(-1,2\) |
| 1 | diagonal | \(0,1\) |
| 2 | adjacent | \(1,4\) |
| 2 | diagonal | \(2,3\) |

The second row has \(d\le1\) by requirement 2. In every case a deficit at most \(2-d\) is available, and so is a nonnegative choice. If the lower choice is negative, increasing it to the upper choice changes the sum by at most three.

A zero-edge passage has its own unit arc in a paired group and contributes zero. Two passages in one P must both be zero, or one must be zero and the other have one edge. In the latter case remove the two adjacent sockets of the zero passage. The remaining path on three vertices joins the other contacts at their true short distance \(\ell=1,2\), with combined deficit \(3-d-\ell\). This is nonnegative by requirement 2 and at most the number \(4-d\) of triangle contacts used there. Thus all choices are genuinely compatible at a repeated P. The physical passages taken at different P's are disjoint and the prescribed changes at shared vertices retain the original cyclic traversal.

When \(t>0\) we have \(t\ge2\), since a single T has at most one P incidence. The total number of used triangle contacts on P's is at most t for the same reason. Taking all lower choices and the indicated two-passage solutions gives a sum at most t. If negative, raise choices one at a time until first reaching a nonnegative value. The result is at most two. This proves the desired doubling.

When \(t=0\), a cycle visiting more than one P must follow a simple cycle of R. It cannot visit a P twice, since that would require four distinct direct singleton groups there. At least two turns use diagonal socket pairs, necessarily with \(w=2\). Each has deficit zero or one. A direct adjacent pair at \(w=1\) can use deficit zero. If b adjacent pairs use \(w=2\), their deficits are \(-1\) or 2. Raise exactly \(\lfloor b/3\rfloor\) of them to 2 and use the two diagonal turns to supply the remainder of b modulo three. This gives zero total deficit and proves the criterion.

## 4. Supplying the selection

If every P has at least two triangle contacts then D is subcubic. Take R to be a matching covering its degree-three sites by Section 1. A P with two triangle contacts thus retains one direct socket. A P with three or four triangle contacts retains at most one direct socket. At a matched P keep the direct socket as a singleton and divide the triangle contacts into two nonempty singletons or adjacent pairs. With three triangle sockets an adjacent pair exists, and with four use the matching of the remaining four-site path. At unmatched sites make three groups from the three, four or five triangle sockets, again using one or two disjoint adjacent pairs as needed.
 Use triangle pieces throughout. No order or angular choice at the two triangle contacts of a cubic site of D is necessary.

Now allow the stated exceptional sites of direct degree four. At each choose one direct seam to a neighbor of direct degree one. The chosen seams are disjoint. Delete these seams temporarily. In the residual subcubic graph use Section 1 to get a matching covering all residual cubic sites. Put the chosen seams back **into R** along with this matching. Every exceptional P now has two retained direct seams. The other sites have at most one because the chosen leaf neighbors were isolated in the residual graph. In particular R is a forest.

At an exceptional P keep its three remaining sockets as singleton groups. Use a triangle for adjacent direct sockets and a path with the triangle contact as middle vertex for diagonal direct sockets. Every retained direct seam at an exceptional P has a nonexceptional opposite end, with local degree two. Thus requirement 3 holds even at each path end. The other local requirements are immediate. This proves both assertions.

[Local checks](check_identified_seams.py) and the [receipt](check_identified_seams.txt) cover the socket selections, deficits and small ring calculations. They supplement a written strict reduction, with no proof-assistant certification. These conclusions use minimum-order comparison. They do not assert that a donor cycle exists at every order, and they still require a condition on triangle incidences.

# Growing a compulsory tree when the full graph has small diameter

29 December 2026 UTC. Written proof in the [flexible-site setting](flexible_cost.md). This gives one half of a diameter dichotomy. It does not require a simultaneous spanning tree packing or expansion. In particular an alternative route used to price one increment need not survive any later increment.

Let H be a connected even multigraph on n flexible sites, loopless, maximum degree four, with the palette and global parity of that setting. Each intersite edge has fixed cost at most W, \(W\ge b\ge1\), where b bounds the individual state costs. Assume all permitted simple realizations are dyadic-free. Write D for the ordinary graph diameter, counting edges, including the case \(D=1\). Then
\[
                     \boxed{\quad n=O(W^4 b^2 (D+1)).\quad}             \tag{1}
\]
The regularity of the sites is needed for the realization, and evenness for the bridge rule below. No assertion about large original gaps is made in (1).

## Distance in the complement of a shallow tree

Take a rooted breadth-first spanning tree, with edges ordered so every parent edge precedes its child edges. Let S be any nonempty prefix. Its diameter within S is at most \(2D\). Denote by F the graph after deleting the edges, **not** the vertices, of S. Every geodesic Q in a component of F has at most
\[
                            O(W^2 b (D+1))                           \tag{2}
\]
edges.

Here is the exit argument. Orient Q, indexing its vertices \(0,\ldots,r\). From each site j take a shortest path in H to the vertex set of S. It has at most D steps and up to and including the first hit uses only F edges. Truncate its beginning at the **last** visit to Q, at index \(j'\). Since Q is geodesic in F, \(|j'-j|\le D\). The remaining exit is edge-disjoint from Q and from S, with length at most D, and may be trivial.

The exits from \(i',j'\) together with the S path between their endpoints give a walk of at most \(4D\) edges missing **all edges** of Q. Erase loops to obtain a simple path between the two sites. Its possible extra visits to vertices of Q do not matter. At distinct \(i',j'\) its union with the intervening Q arc has one closed trail visiting all its edges. At an interior intersection keep the two traversals in the order of that trail. This is exactly the simultaneous use of the four-port condition. No junction of degree four is being treated as a single repeated physical vertex.

Set \(x_0=0\) and accumulate along Q the fixed edge costs together with the [minimum-based reference charge](flexible_cost.md#references-decreasing-under-restriction) of each degree-two through visit at the head of a step, omitting the last charge at the final site. These positive increments are at most \(3W\). For \(j>2D\), the closure from \(0'\) to \(j'\) has reference differing from \(x_j\) by at most \(50W(D+1)\). Indeed the two truncations change positions by at most D steps each, the closing path adds at most \(4D\) edges, and at most \(4D+2\) through or endpoint states need correction.

Suppose \(r\ge 10^7 W^2 b(D+1)\). Choose the largest power P at most \(x_r\); thus \(P\ge r/2\). Stop at the first \(x_j\ge P\), giving overshoot at most \(3W\) and \(j\ge P/(3W)\). In particular \(j>2D\). The tour just constructed has at least \(j-2D\ge P/(4W)\) distinct sites and reference within \(53W(D+1)\) of P. The site count is above \(1000 b^2\) and its quotient by \(32b\) exceeds that error. The even progression of the reference calculation therefore includes P, impossible. This proves (2).

## Every bridge is already compulsory

Let T be the preceding prefix and e the last edge in S, so \(S=T+e\). A connected even support containing T always exists since H itself is one. If the ends of e are disconnected in F, then e is a bridge of \(H-T\). Every even support containing T **already contains e**. Its complement in H is even and avoids T, and could not contain a bridge of that remaining graph. Hence \(f(S)=f(T)\) for the minimum in [the compulsory calculation](flexible_cost.md#a-compulsory-support-calculation).

Otherwise a geodesic in F between the ends of e, plus e, is a circuit in \(H-T\). By (2) its p-price, with \(p=w+10b\), is \(O(W^3 b(D+1))\). Use it for the single-edge increment at this step. From zero to the full tree the minimum therefore grows monotonically with increments at most that bound. It ends at least \(n-1\). Applying the power-crossing argument of the compulsory calculation gives (1).

## Selecting an even rectangle

For two spanning path orders on N sites one can first require common endpoints at a loss of just a constant factor in N. Any five sites contain a monotone triple. Counting gives at least \(\binom N3/10\) such triples, so some pair encloses at least \((N-2)/30\) other sites in **both** orders. Retain those sites and the pair. Use the subpaths between the two bounding sites as the rails, passing unselected sites straight at their old chosen rail prices. Their compression gives degree two at the two shared ends, degree four at every other site. Restrict to a common parity class **before** this selection. The same argument works when the second order is reversed. Gaps can become longer in this operation. W in (1) must bound the prices **after** it.

In particular, for a family with \(W\ge b\) and \((\log(2W))^2=o(\log n)\), (1) forces an ordinary diameter at least \(n/W^{O(1)}\), with an absolute implicit constant. There is no bound on larger, concentrated gap prices in this statement.
## Finite checks

Run python -B check_shallow_tree.py. The [small replay](check_shallow_tree.py) uses common-endpoint orders through eight sites. It checks the bridge cuts and exit locations on the breadth-first prefixes, using one breadth-first tie-break per root. The [receipt](check_shallow_tree.txt) covers 38,148 alternate paths and 8,084 bridge steps. It does not certify the analytical packing or local price hypotheses.

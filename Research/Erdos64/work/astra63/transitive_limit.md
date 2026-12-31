# Bounded order of connected vertex-transitive counterexamples

31 December 2026 UTC. This result uses no comparison at an Erdős–Gyárfás minimum. The two main ingredients are the [small-set extraction with bounded degrees](minimum_star_piece.md) and the short-cycle and infinite-strip arguments cited in §5.

There is also a [short proof and review](transitive_limit_audit.md). The stronger [bounded-degree 3-connected theorem](bounded_degree_three_connected.md) written in this project on 23 December already implies this conclusion with the elementary separator argument and the mean degree bound. The following proof uses a different chain of earlier results.

## 1. Result

There is an absolute finite \(n_0\) such that **every finite connected simple vertex-transitive graph of order at least \(n_0\) and degree at least three contains a simple cycle of length a power of two**. Consequently there are at most finitely many connected vertex-transitive counterexamples up to isomorphism, including connected Cayley graphs without any assumption of solubility. This is a written asymptotic argument. It gives no evaluated \(n_0\), and does not settle the remaining finite instances.

The proof first forces an amenable infinite local limit if there are unbounded counterexamples. In that limit transitivity forbids finite pieces attached at two sites. Even a two-site separation of the ends would force a square. This leaves the order-independent one-ended and three-track arguments. The finite graphs used for passage to a limit are otherwise completely arbitrary in girth and diameter.

## 2. A limit with small boundaries

Suppose \(G_j\) are such counterexamples of unbounded order tending to infinity. Their common degrees within each graph are bounded uniformly by [Liu and Montgomery's high-average-degree result](https://arxiv.org/abs/2010.15802). Pass to a subsequence with constant degree \(d\ge3\). Each \(G_j\) is 2-connected since a finite connected graph has a non-cut vertex (for instance a leaf of a spanning tree), and all vertices are equivalent.

Pass to a further subsequence on which every fixed-radius rooted ball eventually stabilizes up to isomorphism. There are only finitely many possibilities at each radius. This gives a connected locally finite infinite simple graph X, with degree d. It must be infinite by bounded degree and connectedness of the growing graphs. Every vertex of X has the same balls as the given root since each approximating graph is transitive. The usual diagonal selection among rooted ball isomorphisms gives actual transitivity of X. No dyadic cycle occurs in X, as it would be contained in one finite ball.

Use the root law concentrated on this rooted isomorphism class. It is unimodular. Indeed for transports determined by a bounded doubly rooted ball with bounded root distance the identity holds by interchanging the two sums in each finite graph with a uniform root and taking the stabilized counts. On each bounded distance set the two measures counting second roots are finite. Equality extends from the cylinder events there to all measurable events, then to arbitrary distances and nonnegative transports.

For any fixed \(0<a\le1/4\) apply [minimum star pieces](minimum_star_piece.md) to \(G_j\) with
\[
                           f(x)=a/(1+\log x)^2 .
\]
It is the **arbitrary order, 2-connected** case. In particular the local terminal variation uses [the order-free two-end proof](even_expander.md#2-local-variation-without-any-forbidden-cycles), and the cycle supply can use the bounded-degree counting argument of that note. A set is eligible if at most \(|S| f(|S|)\) of its vertices have a neighbor outside it. The whole graph is eligible. In a least eligible set V of size m, the concentrated-neighborhood alternative requires
\[
                         d m^{0.083}\ge m^{0.981}.
\]
Thus m is bounded in terms of a,d. The set is connected, since otherwise some component has at most the same exposed fraction and f is nonincreasing. In sufficiently large \(G_j\) it is proper. All incidences of V are visible in a ball of bounded radius about a vertex in V, hence about any root after translation. Transfer to X gives a finite connected set with exposed fraction at most a. We have such sets for a tending to zero. This is the only use of expansion extraction.

## 3. Ends and finite pieces

The ends of a connected locally finite graph are the directions of its rays, where two rays have the same end if their tails stay in the same component after every finite vertex deletion.

X has at most two ends. Otherwise some finite ball of radius r separates three infinite components, and the ball at every center of that radius does the same. In a connected set V as above put Z equal to the exposed sites. The number of centers whose closed r-balls are inside \(V-Z\) is at least \(|V|-O_{r,d}(|Z|)\), by the bound on the size of the r-neighborhood of Z. Select a maximal disjoint family of those balls. Its size is at least this lower bound divided by the maximum size of a ball of radius \(2r\). Contract each selected ball to one vertex in \(X[V]\). Every such vertex separates at least three components containing members of Z. Indeed from the deleted ball there was a path out along each of the three infinite components. Its portion up to the first exposed site stays in V. The other contractions do not merge those components because their sets are connected and disjoint from the deleted ball. A minimal tree spanning Z in the contracted graph must therefore have degree at least three at every such vertex, and all leaves in Z. This gives at most \(|Z|\) selected balls, impossible as the exposed fraction goes to zero.

No nonempty finite set has only one outside neighbor. Otherwise take a smallest one U. Different translates of U are disjoint, since an intersection and a union of meeting translates are nonempty finite sets, both having at least one outside neighbor, and the exterior vertex boundary is submodular. This follows by writing its size as closed-neighborhood size minus set size. Minimality then forces equality of the translates. They partition X, and the setwise stabilizer of U acts transitively on U. So every site of U sees its sole neighboring site outside. Hence \(|U|\ge d\) by the internal degrees, but that exterior neighbor also has a neighbor outside U since X is infinite and connected. This contradicts its degree.

There is no nonempty finite set with two outside neighbors either. By the same minimality and submodularity argument a smallest such set U has disjoint translates partitioning X. Every site of U has the same number k of edges leaving U. If \(k=1\), each exterior site is in a different part from U and itself has only one edge leaving its own part. Thus at most two edges can leave U, whereas its internal degree \(d-1\) forces \(|U|\ge d\). If \(k=2\), both exterior neighbors see every site in U and \(|U|\ge d-1\ge2\), giving a square. These arguments use square exclusion only in the second case.

X has no cut vertex. Otherwise a cut vertex separates infinite components by the one-neighbor result, so X has exactly two ends and every vertex separates them by transitivity. Take a double ray joining the two ends, obtained by joining tails of two rays in different ends. Every vertex would have to lie on it and there could be no edge jumping over a vertex, for that vertex would fail to separate the ends. This contradicts degree at least three.

## 4. A two-site separator would give a square

Suppose deleting a pair disconnects X. By §3 all resulting components are infinite, so there are exactly two ends. Each vertex belongs to a pair separating them by transitivity.

There are two vertex-disjoint longitudinal double rays \(P,Q\), each with one tail in each end. For completeness take pairs of finite connected separating sets receding to opposite ends, as in [the guard proof](two_ended_marks.md#ends-and-guards). Such sets can be formed in each infinite component off an increasing connected finite hull by joining its finitely many sites adjacent to the hull. Between each pair of separators take two disjoint finite paths by 2-connectivity. Give the paths separate colors and orient from left to right. Take a subsequential limit on every finite set of directed edges. Each nonempty color consists of disjoint double rays, with no finite cycle since the approximating paths are simple and with no endpoint since the separators recede. The net flow of each color across a fixed finite cut separating the ends is one, since this holds on all sufficiently late paths. Only finitely many double rays touch that cut, and a double ray with both tails on one side contributes zero. Thus each color provides a longitudinal double ray.

Every separating pair must hit both P and Q, so every site of X lies on one of them. There is no chord of either double ray, since a skipped site would not separate the ends together with any site on the other ray. Number the two rails in the same direction by the integers. Every remaining edge is a rung \(P_i Q_j\). For rungs \(P_i Q_j,P_h Q_k\) with \(i<h,\ j>k\), one must have \(h=i+1\). Otherwise take a separating pair containing a P site strictly between i and h. If its Q site has index below j, the first rung bypasses the cut. If its index is at least j, the second rung bypasses it. By interchanging the rails also \(j=k+1\). These two rungs with their two rail edges give a square. Thus there are no inversions.

Take any i, let j be the largest Q index adjacent to \(P_i\), and k the smallest adjacent to \(P_{i+1}\). They exist since every vertex has \(d-2\ge1\) rung neighbors. We have \(j\le k\le j+1\), since no rung could reach an intermediate Q position if \(k>j+1\). Equality \(k=j+1\) gives a square. If \(k=j\), the vertex \(Q_j\) has at least two rung neighbors, so \(P_i\) has another rung to \(Q_l\) with \(l<j\). There cannot be an intermediate position between l and j if l is chosen second largest. Such a Q site would need a rung and could use only \(P_i\) by monotonicity. Hence \(l=j-1\) and the rungs \(P_i Q_{j-1},P_{i+1}Q_j\) again give a square. This proves that X is 3-connected.

## 5. Closing in the infinite limit

If X has one end, use [the one-ended switching theorem](remote_switch.md). Its 3-connectivity and local finiteness hypotheses now hold, as does unimodularity. The short-cycle overlap condition holds at a fixed finite scale. At one site, every pair of incident edges lies together on a simple cycle by connectivity after deleting that site. Take L equal to the maximum of finitely many witnessing lengths. By transitivity the same bound works at every vertex. Chaining adjacent edges shows that all edges belong to one class under overlap along cycles of length at most L. Thus [the iteration and closure](remote_switch.md#iteration-and-closure) gives every sufficiently large even cycle length in X.

If X has two ends, 3-connectivity gives three disjoint longitudinal double rays by the same guard and net-flow argument with three colors. Apply [the three-track theorem](three_tracks_unit.md). Its only additional local hypothesis concerns a finite region with two poles and full interior incidences. There is no such region with nonempty interior, by §3. Equivalently the strip construction there applies directly to X with every link a physical unit. Its finite input is [calibration in the presence of three tracks](../shore_push/GuardedSeparatingRimCalibration.md#integer-flow-consequence). The [repetition proof](three_tracks_unit.md#repetition-and-a-fixed-edge) gives all sufficiently large even lengths. Neither of the two infinite arguments here needs a bound on the order of a finite obstruction.

Both outcomes contradict dyadic avoidance. This proves the finite-order assertion by contradiction. No transfer of a cycle from a quotient cover is used. The contradiction only needs one fixed finite dyadic cycle in the limit, which would recur within an actual rooted ball of the finite examples.

## Status

The [finite controls](check_transitive_limit.py) and [receipt](check_transitive_limit.txt) exercise the boundary submodularity, disjoint-translate count and local rail argument. The limit argument and the cited cycle constructions are written proofs with no claim of formal verification. No numerical cutoff has been extracted. The result does not rule out an isolated finite vertex-transitive counterexample or one without transitivity.

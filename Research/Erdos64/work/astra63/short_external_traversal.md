# Shortest circuit through specified edges in an expanding graph

31 December 2026 UTC. Written finite geometric lemma for the [rung problem](almost_linear_rungs.md). The local comparisons use the two-link reversal and the four-link reconnection \(16,25,38,47\). All the specified edges must stay on a **single** circuit. In particular using a minimum even set with many components would be insufficient.

## 1. Statement

Let X be a finite graph on u vertices with vertex expansion \(\alpha\in(0,1]\): every nonempty set of size at most \(u/2\) has at least \(\alpha\) times its size in distinct outside neighbors. Allow k specified distinct edges, \(k\ge1\), on the same vertex set, some possibly absent from X. These are real edges of the problem or separate formal edges. Let C be a shortest simple circuit containing all the specified edges, taken in X with the formal edges added. Suppose such a circuit exists. Then
\[
                    |C|\le C_0 k^2\alpha^{-2}\log_2(2u)        \tag{1}
\]
for an absolute \(C_0\). Here and below \(|C|\) counts either vertices or edges on a simple circuit.

There is no degree hypothesis. A pair of distinct parallel edges, for instance a formal edge and a real one, is allowed as a circuit in this auxiliary minimization. The bound is also useful when X is replaced by a graph having only the following short-path property at the indicated scale: outside any set Z, any two surviving vertex sets of size at least \(2|Z|/\alpha+1\) can be connected in at most D edges. Under this property the bound is \(O(k^2 D/\alpha)\), with \(D\ge1\).

For the expansion formulation take
\[
                 D=2\lceil4\log_2(2u)/\alpha\rceil+2.
\]
In X minus Z the ball from each set grows by a factor at least \(1+\alpha/2\) up to half of u. The two larger balls intersect within the claimed distance. We will apply this only when the two prescribed sets are large enough.

## 2. Short links on the circuit

Orient C, and call the k pieces between specified edges passages, including a single vertex when two specified edges are consecutive. They partition the vertices. A short link is a path of at most D edges in X between different C vertices, with open interior off C, using no edge of C. We call its two contact sites its ends.

If the two ends belong to one passage, their distance along that passage is at most D. Otherwise replace the longer interval of that passage by the link. This preserves all specified edges. Two links with ends far apart on the same passage cannot meet internally. Indeed first meeting gives a route off C of length at most \(2D\) between those ends, and the same shortening applies at that actual length. This last observation generalizes to a chain of at most three such links intersecting internally: their internal portions yield a path of at most \(3D\) with no other visits to C. In this use take the prescribed ends on the first and the last link, trim paths at the internal intersections, and erase repetitions. The links may share a different end on C, which need never be used.

For links between two given different passages, two with their ends separated by more than \(4D\) on both passages must occur in **opposite** orders. If they occurred in the same order, they could not meet internally by the preceding test. Remove the two passage intervals between their ends, and join the remaining arcs by the two links. In circular order \(1,2,3,4\) the new links are \(13,24\) and the retained arcs are \(23,41\). This shortens C and preserves all specified edges.

### Trimming the end ranges of each pair

Consider each ordered pair of different passages A,B and its links, in the order on A. Select greedily the first link and then the next ones whose ends are at distance greater than \(4D\) from all those already selected on each respective passage, stopping at five or exhaustion. Mark the vertices within distance \(4D\) on both passages of the respective ends of these selected links. Do the same in reverse A order. In these scans always use the original link list. All scans together mark \(O(k^2D)\) vertices of C, say the set Z.

Use now only short links with neither end marked. Any such A,B link has five original links of the pair **strictly earlier** on A, with ends mutually more than \(4D\) apart in both passages, and a corresponding five strictly later. Indeed had the scan continued to this link before stopping, it would either select the link, or one of its ends would be marked. This gives the assertions with both directions. These comparison links can use marked vertices; no deletion has been made in the original circuit problem.

## 3. Crossings after trimming

Among the remaining short links no two alternate around C with their four ends at pairwise circular distances greater than \(4D\). A same-passage link cannot occur by §2. Two links between the same two passages have already been treated. There are two other cases.

With four different passages in interlaced order, choose two separated comparison links from the first pair, and two from the second avoiding them internally. Indeed within each list of five the links are internally disjoint. Any one link of the first pair can meet internally at most one in the second list, since meeting two would allow a path of at most \(3D\) between two separated ends on a passage of the second list. All ends across the two lists are distinct automatically.

With three different passages, let A be shared and B,C' be the other two in circular order after A. Alternation means the A end going to B is earlier than the A end going to C'. Take two of the five earlier links for A,B and two of the five later ones for A,C'. These two groups are separated on A by more than \(4D\), as are the ends within each group. Hence they cannot intersect internally and all required ends are distinct.

In either case within each pair of comparison links the ends are oppositely ordered. Reading the four pairs of nearby-in-order ends around C as \(12,34,56,78\), the links are precisely
\[
                                16,\ 25,\ 38,\ 47.
\]
Delete the four intervals \(12,34,56,78\), each in one passage and longer than \(4D\). With the retained arcs \(23,45,67,81\) this gives the single cyclic order \(1,6,7,4,5,2,3,8,1\). No specified edge was deleted. The price drops by using four links of length at most D, impossible.

## 4. A separator on C

Write \(m=|C|\) and assume \(m\) is much greater than D. Take the auxiliary graph of all remaining short links on \(C-Z\) and include surviving consecutive edges of C. Give each link its shorter circular span in C.

If a link has span at least \(m/8\), mark the radius-\(4D\) circular neighborhoods of its two ends. No auxiliary edge with both ends still unmarked goes from one open arc to the other. Such an edge would cross the indicated link with all four ends far enough apart, contrary to §3.

Otherwise every shorter span is below \(m/8\). Choose two positions of C as close to opposite as possible. At either position x take a longest shorter link arc containing x, if one exists, and put a cut at either end of that arc. With no such arc put a cut at x. The cuts are at least \(m/4-2\) apart in either direction. Mark the radius-\(4D\) neighborhoods of both cuts and of **both ends of each chosen arc**.

No remaining short link can have its shorter arc straddle one of those cuts. Indeed if there was no chosen arc there, this is immediate by definition. Otherwise its shorter arc would extend outside the chosen arc on one side of the cut. If it contains the entire chosen arc then it contains x and is strictly longer, impossible. When the chosen arc itself has length at most \(4D\), straddling the cut outside the marked neighborhoods already contains the entire chosen arc. Every other partial overlap gives a crossing with four distant ends, prohibited by §3. This also handles the case of x being an endpoint. Consecutive edges cannot cross either cut. This proves separation, since a link joining the two resulting open arcs would straddle a cut on its shorter span.

The whole separator \(Z^*\) including Z thus has \(O(k^2D)\) sites. In either case, if \(m>C_1 k^2D/\alpha\) for a sufficiently large absolute constant, both open arcs have more than \(2|Z^*|/\alpha+1\) surviving sites. The short-path property in X supplies a path of length at most D between them avoiding \(Z^*\). Split that path at all its visits to C. Each consecutive section is a surviving C edge or one of the surviving short links. This contradicts the separation. We obtain (1), with the small values of m absorbed by its constant.

The use of an outside graph on the very same vertex set matters. Formal edges can enforce a visitation requirement, but are not needed for the short-path property.

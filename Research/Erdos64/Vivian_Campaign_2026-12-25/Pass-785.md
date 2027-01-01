# Pass 785 — Jump-five three-parent mergers, dyadic-depth bottlenecks, and the terminal-layer quotient

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 784](Pass-784.md) showed that a merger's mandatory jump must be three or at least five, and that short three-jump intervals are tightly constrained. Here we settle the next profile relevant to the radius-six search: the complete inward geodesic geometry of a three-parent jump-five merger with a nonroot mandatory ancestor in a subcubic graph. The classification is analytic, with an independently executed bounded interval adjacency check. It also yields a terminal-layer quotient reduction: in a true minimum cubic bipartite counterexample of radius six, the farthest sphere must contain a root-mandatory jump-six merger. This is a new necessary condition for that restricted radius-six case, not a new unrestricted numerical radius floor.

## 1. A general dyadic-distance bottleneck law

Retain the canonical mandatory ancestor (dominator) tree of Pass 782. If two actual vertices a,v have distance \(p\ge2\) which is a power of two, there cannot be two internally vertex-disjoint actual shortest paths between them. Otherwise their union is a simple cycle of length 2p. Directed vertex Menger in the inward shortest-path DAG rooted at a therefore forces an intermediate actual site through which **every** geodesic between those two vertices must pass.

In particular every record in a power-of-two radius sphere about any root has a proper nonroot mandatory ancestor. In the root-group terminology of Pass 782, no new root-free mergers can be born at those layers. This is independent of degree and graph order. More generally for any merger interval from a to v of measured jump h, choose the greatest power of two p<h, \(t=h-p>0\). A site at depth t along any shortest a-to-v route has remaining shortest distance p to v, so its continuation geodesics to v have an actual intermediate mandatory bottleneck. Similarly a site at depth p from a has an intermediate mandatory bottleneck on the prefix toward a. These are real forced internal nodes, not selected BFS parents.

There is also a useful generic projection at such scales. For a bank of collision sites at sphere r with jumps greater than the chosen power p, select two disjoint geodesic arms from each site to its own closest mandatory ancestor using Pass 784 §1. Cut the arms at depth r−p. The two endpoints are distinct, and the retained tails form a genuine length-2p path through the collision site, wholly inside the closed annulus from r−p to r, with open interior at depths greater than r−p. For any subfamily of these tails with disjoint open interiors, take their endpoint pairs as edges on the sphere r−p. The projection is simple (parallel tails would make C_{4p}) and dyadic-free (a dyadic quotient cycle lifts to a real simple dyadic cycle by the private interiors and the power-of-two price 2p). In a true minimum graph, if that earlier sphere is smaller than the relevant comparison minimum, the number of projected edges is at most twice its order, since every simple graph on b vertices with more than 2b edges has a nonempty minimum-degree-three subgraph. In a subcubic graph the bound is at most its order because each earlier nonroot vertex has at least one inward edge and at most two available outward incidences. This is a genuine common-price projection for **all** merger jumps above a fixed scale, without assuming that the long tails can always be packed disjointly. Overlap is its remaining volume obstruction. We use a different, forward-facing projection for terminal sinks below.

## 2. The jump-five pure-three interval

Let G be simple subcubic with no C4/C8. Fix a root o and a vertex v with exactly three actual inward neighbors (thus no other incidence in the full subcubic graph), whose closest strict mandatory ancestor a is nonroot and has measured jump five. Consider the union of all actual directed geodesics from a to v. Looking outward from a, write the levels as
\[
                       a,\ U,\ X,\ Y,\ W,\ v .
\]
Every X, Y and W participates in a full five-edge path. Every inward predecessor of an interval site is also in the appropriate interval level until a: concatenate that edge with a fixed onward route to v and a shortest prefix to o; the resulting root-to-v geodesic must pass a. In particular the uniqueness statements below concern all actual inward neighbors, not just a chosen path.

By the mandatory Menger property (Pass 784), a has at least two outgoing first arms in this interval. Since it is nonroot, subcubic and has an inward edge, it has precisely two U neighbors, denoted A and B. V has precisely three W neighbors.

Every X has exactly one inward U, since two would make the square \(a-U-X-U'-a\). Symmetrically every Y has exactly one outward W within the interval; two would make \(Y-W-v-W'-Y\). Every X can therefore send at most two edges to Y, and each Y can receive at most two X edges. Both U sites have unique inward parent a globally. These conclusions do not forbid additional horizontal contacts outside the directed interval; they are not needed for the classification.

Define support of a U branch to be the set of W sites reachable by the real middle directed paths through that U. All three W sites are covered by the two supports.

**First-side rigidity.** If one U branch reaches two distinct W sites, it has exactly one X site. Otherwise choose paths through distinct X under the same U leading to distinct W. Their Y sites differ, by uniqueness of the outgoing W at each Y. The two four-edge U-to-v paths then have disjoint interiors, giving C8. To justify the choice: if no such pair exists, every pair of distinct X sites has all their reachable W labels equal, hence the whole branch reaches just one W. Consequently a U branch supports at most two W sites: if it supports more than one, all middle routes use its single X, which has at most two outgoing Y slots each with a unique W.

**Last-side rigidity.** If one W is reachable from both U branches, there is exactly one Y feeding it. Otherwise choose paths through distinct U and distinct Y ending at that W. Their X sites necessarily differ (unique inward U). They make two disjoint a-to-W paths of length four, forbidden C8. The same coverage argument justifies the choice when one Y has both U labels and another only one.

**No support overlap.** If the supports overlap, to cover all three W with both support sizes at most two, each must have two W and their common W must be unique. Write \(W_1,W_*\) for the first support and \(W_*,W_2\) for the other. By first-side rigidity each branch has a unique X, call them \(x,x'\); by last-side rigidity the common W has a unique Y site \(y_*\), adjacent to both X sites. Let \(y_1,y_2\) be the Y sites for the exclusive W sites. These Y sites are all distinct because their W labels differ. Now
\[
                         x-y_1-W_1-v-W_2-y_2-x'-y_*-x
\]
is a physical simple 8-cycle, contradiction. Thus the supports partition the three W sites into a two-W branch and a one-W branch.

## 3. Exact classification of the two branches

Call the two-W branch the double branch. It has a unique X site x, with two distinct Y sites \(y_1,y_2\) and distinct W sites \(w_1,w_2\). Each of these Y has exactly one actual inward neighbor x because the other U cannot reach its W, and the double branch has only x. Each of these W therefore also has exactly one actual inward neighbor Y: any other feeding Y would require an additional outgoing position of x, which is already full. So the distinguished double branch is exactly
\[
           a\longrightarrow A\longrightarrow x
             \begin{cases}
              \longrightarrow y_1\longrightarrow w_1\\
              \longrightarrow y_2\longrightarrow w_2
             \end{cases}
                    \longrightarrow v .
\]
In particular x is at depth \(\rho(v)-3\), and the two length-three x-to-v arms form a real C6. This C6 is **not** itself forbidden. It is distinguished by the two actual uniquely inward Y/W paths and the third parent of v outside this double branch.

The other U branch B reaches just one W, call it w_3. Its middle paths \(B-X-Y-w_3\) of length three must form disjoint arms except at B and w_3: two distinct X touching one Y would make a square through B, and one X touching two Y would make a square through w_3. Thus the X-Y edges there are a perfect matching; both B and w_3 have at most two available incidences for it. The other branch is exactly one or two internally disjoint length-three paths from B to w_3, followed by the edge \(w_3v\). We call the two alternatives **single third branch** and **double third branch** respectively. The full interval contains respectively 12 or 14 distinct sites (including a and v). In the second case there is another actual C6 between B and w_3, and the nearest mandatory ancestor of w_3 is precisely B (jump three), because both actual B-to-w_3 arms are available and every shortest route via w_3 to v must use the B branch. In the first case w_3 has unique inward parent.

This completes the classification of all directed a-to-v interval edges. Any additional horizontal edges in G or paths outside this interval are not claimed absent. The two distinguished W sites w_1,w_2 have unique actual inward parent, so in a cubic bipartite graph each has precisely one additional outward neighbor besides v. These two other outward neighbors are distinct: otherwise they and the two W sites together with v form a square. In particular a three-parent jump-five merger has two true outward continuations at its own layer through separate preceding-layer split sites.

For a fixed actual split site x, at most two such distinguished pure-three jump-five C6 cells can occur at depth \(\rho(x)+3\). Indeed x has one inward edge and the same two actual outward Ys in every such cell. Each cell specifies a W pair adjacent to those two Y sites. Distinct endpoint v cells cannot use the same W pair (C4) or disjoint W pairs (C8, two disjoint length-four Y-to-Y connectors). Thus their pair set has one constant coordinate, and each coordinate has at most two choices from cubicity. If two such cells occur they share exactly one W. Cells belonging to different x at a fixed depth are physically vertex-disjoint: their Y and W sites have unique inward predecessors that trace back to their designated x, and their terminal v sites have unique distinguished x by the classification. Roles within different depth layers cannot coincide. Consequently if \(F_5(r)\) is the number of these pure-three nonroot-ancestor jump-five mergers at a fixed layer r, then
\[
               F_5(r)\le2|S_{r-3}(o)| ,
       \qquad\text{and at least }\lceil F_5(r)/2\rceil
       \text{ disjoint actual C6 cells occur}.               \tag{1}
\]
Each C6 lies entirely in the four-layer band from r−3 to r. This is a concrete bank of actual short cycles and side incidences forced by the merger geometry, not a search for those cycles.

## 4. The true terminal-layer quotient

Let G now be a connected cubic bipartite dyadic-free graph rooted at o of eccentricity r≥2. Every site of the terminal sphere \(S_r\) is a pure-three inward merger: no outward site exists, and bipartiteness rules out all same-layer edges. A previous-layer site with a unique inward neighbor has exactly two outward neighbors, both in \(S_r\). Form the actual quotient K on all terminal-sphere vertices, putting one edge between these two outward neighbors for every such split site in \(S_{r-1}\).

The quotient is simple (parallel edges would make a square in G) and every edge has its own actual private physical length-two path through its defining previous-layer site. Thus any cycle in K of power-of-two length would lift to a physical dyadic cycle in G. In particular K is itself dyadic-free. Its degree at a terminal vertex is exactly the number of that vertex's unique-inward parents in the previous layer. This is a projection of existing actual edges, not an assumption that a terminal vertex's three parents all permit projection.

For r≥6, every terminal merger of jump five has a nonroot ancestor a, hence §3 applies. For each such v its two distinguished W parents are split sites and supply two edges of K; its third parent supplies one exactly when the third branch is single. Other terminal mergers (including jump six and longer admissible jumps) may have arbitrary K degree at most three.

Write \(f\) for the count of terminal jump-five mergers, \(g\) for the number of other terminal vertices, \(d\) for the number of two-cell split-x groups among the f cells, and \(s=f-2d\) for their singleton groups. Let \(b\) count the f vertices whose third branch is double. The preceding classification implies exactly \(2f\) directed tickets: from each jump-five terminal vertex v along each of its two distinguished W-defined quotient edges, directed toward the other actual terminal endpoint.

A ticket can be mutual only if the same W is distinguished also at its other endpoint. The Y and W unique inward chains then identify the same split x at both endpoints. Hence the mutual tickets are exactly the \(2d\) directed tickets from the one shared W in each two-cell group. There are \(2f-2d=f+s\) nonmutual tickets. If one terminates at another jump-five vertex, that ticket must arrive via its third parent, which must be unique-inward in order to be a K edge. Thus at most \(f-b\) nonmutual tickets end at jump-five vertices: at most one per vertex with a single third branch. Each other terminal vertex can accept at most three tickets (one per actual inward parent). It follows that
\[
                  \boxed{3g\ge s+b.}                       \tag{2}
\]
This is an actual degree/shape charge: single-cell groups and double third branches cost other terminal merger sites. It did not assume the tickets lead to distinct other sites, since each recipient's exact three available physical parent slots were charged.

If \(g=0\), equation (2) forces \(s=b=0\). Every terminal vertex then has all three parents unique-inward (the two distinguished ones and its single third parent), so K is cubic. It is a nonempty smaller dyadic-free cubic graph. Therefore in a graph chosen globally minimum among min-degree-three counterexamples, the terminal layer cannot consist solely of jump-five mergers. Note that K need not be bipartite; this reduction uses the **global** minimum comparison, not a minimum restricted to bipartite graphs.

In particular for a globally least cubic bipartite counterexample rooted at any center of eccentricity six, the last sphere can only have jump-five or jump-six sites: a jump-three three-parent site there would have nonroot idom, impossible by Pass 784, and jumps two/four are forbidden. Hence
\[
 \boxed{\text{A radius-six globally least cubic bipartite counterexample
 must have a root-free jump-six merger in its last sphere.}}
\]
Moreover on that last sphere \(f\le2|S_3|\le24\), from (1) and cubic branching, and \(3g\ge s+b\) as above. For any larger terminal radius r≥6 the same argument forces some terminal jump at least six and the same quantitative ticket constraint. It is not a proof that radius six is impossible; it identifies the exceptional terminal geometry that remains, and makes the apparently local two-arm and three-arm profiles into an order-reducing quotient.

## 5. Next target and controls

The remaining pure-three jump-six interval has a root at radius six. It can include central split/merge sites not present in the five-jump classification; one must not assume a simple matching as in the h3 or h5 cases. Its interactions with the paired jump-five cells and their actual terminal quotient are now a narrower radius-six question. The general radial-expansion direction can use (1) as a guaranteed local short-cycle bank and §1's equal-power-tail projections at arbitrary jump scale, provided actual open-interior disjointness is demonstrated. Long-merger overlap and the deep split term remain open.

[Controls](check_pass_785.js), [receipt](check_pass_785.txt) independently enumerate every possible labelled middle adjacency of the bounded jump-five interval with two U branches and three W parents, unique X predecessors and unique Y successors, degrees at most three, and no C4/C8. Of 54,162 complete candidates, exactly 18 survive (six with one single-branch arm and twelve with two), agreeing with the analytic classification. This is enumeration of a fixed local geodesic interval only, not graph-order census, and the proof itself does not depend on enumerating an unknown-order graph. The controls also check 155,673 terminal-ticket arithmetic instances. No end-to-end Lean proof, unrestricted radius-floor advance, finite ceiling or solution is claimed. Native Dot compute only.

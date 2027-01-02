# Two short sections with a connected exterior

2 January 2027 UTC. A finite path calculation. It allows intersections of different approaches, arbitrary degrees and actual vertices as labels. No pricing theorem or minimality premise enters the proof.

## 1. Price test and metric input

Work in a finite simple connected unweighted graph X. Fix a simple path \(P=(p_0,\ldots,p_b)\) of price b. Assume \(0<g\le b\), with **no** admissible path of price strictly between \(b-g\) and b. Use one of these tests.

* The endpoints of P are fixed.
* The endpoints are fixed, a specified edge e joining them is forbidden, and P avoids e. X still contains e. This is the test for cycles through e, with prices measured **without** e.
* U is a connected set. Its true exterior vertices \(L=N_X(U)\setminus U\) lie in one connected component H of \(X-U\). Partition L into two nonempty classes. P and its competitors run from the first class to the second, with a nonempty interior entirely in U. In particular the endpoints are allowed to change within their own classes.

Suppose X has the following property at the integer \(T\ge1\). On **every** geodesic between any two vertices, every vertex has distance at most T in X from every simple path with those same ends. Only individual distances to the other path are required.

A real ear has distinct P ends and no P site internally. It avoids e in the second test and has its open part in U in the third, where we exclude a direct edge joining the two poles. A single P step is also permitted in price comparisons. A *real jump* at cap q is such an ear costing at most q and strictly less than its P span. Its span is at least g plus its price by substitution. In the third test an exit from a strictly internal \(p_i\) to a label other than the poles, internally in \(U-P\), can replace either the prefix or the suffix as dictated by the label class. When it costs at most q and strictly less than the replaced length, record a *virtual jump* with ends \(0,i\) or \(i,b\), respectively. Again its span is at least g plus its price. The indicated segment can actually be replaced. The virtual end represents an endpoint choice only.

An interval of coordinates is a rail. Use one or two disjoint closed integer rails of total length less than \(g/2\). With two rails read the earlier one forward and the later one backward, using increasing coordinates x and y in those directions. A rung is a real ear between them. These two rules hold without a price cap.

1. A real ear within a rail pays at least the displacement of its ends. Otherwise it would save strictly between zero and g.
2. If two rungs \((x,y),(x',y')\) of prices c and d have \(x<x',\ y>y'\), then
   \[
                     (x'-x)+(y-y')\le c+d.                       \tag{1}
   \]
   For private interiors reverse the portion between the two middle tips, using the two rungs and deleting the indicated two spacings. In P order the tips are \(x,x',y,y'\). A positive saving is below g. If the interiors meet, join the two x tips via a common open site, and the two y tips via the same site. These two walks have total price \(c+d\). Erase loops separately and use rule 1. No simultaneous use of the resulting paths is needed.

In particular, two real ears with one end each on the same rail separated there by more than their total price cannot meet on open sites. This last assertion also works for exits from internal positions on that rail.

## 2. The connected exterior bound

**Lemma.** Let D be a connected subgraph of X containing every P vertex off the open rails, in particular their endpoints. In the second test include the ends of e, and in the third include L. D may contain additional vertices. Each vertex of either rail has X-distance at most \(20T\) from D.

Suppose z on one rail A has larger distance. Choose a shortest path from z to D, with last vertex d. At distances \(5T,15T\) from z take the vertices \(w_1,w_2\). Each has distance greater than T from D, and the balls of radius T about them have mutual distance at least \(8T\). For each of the two directions along A go from z to the first site in D and then within D to d. Comparing these paths with the chosen geodesic shows that each ball meets A on **both sides** of z. At \(w_i\) these hits have rail distance from z at least \(d_X(z,w_i)-T\ge4T\).

For each i join its two hits through \(w_i\) in its ball. Erasing loops gives a path \(R_i\) of length at most \(2T\), missing D and meeting P only on the open rails. Consecutive P visits on one rail pay their displacement. Thus the path must switch to the other rail, and its first departure from A in the direction from the earlier hit to the later one is still strictly before z in A coordinates. This already settles one rail.

Take the two first departures in A order, renaming the paths if necessary. Write \((x_*,y_*)\) for the departure rung of the **second** one, in coordinates on A and its partner (swap rail names in (1) if needed). All visits of the first path are at coordinate distance at least \(8T\) from the corresponding one of these two sites. The first path begins on the earlier side of \(x_*\). A same-rail step between visits cannot change sides, by rule 1. Neither can a switch, since (1) would charge at least \(16T\) to at most \(4T\). So it cannot reach the other side of z. This contradiction proves the bound.

The balls avoid all prohibited exterior vertices. In the label test this keeps their paths in U. The argument uses the geodesic in X, regardless of how distances change in a graph obtained by deletion.

## 3. A populated interval of the path

Use integers \(q\ge 400T,\ g\ge 1000q\), and take \(b\ge g\). In the first test suppose a strictly shorter path exists. In that test we also impose \(g>100bT/q\) for the following selection.

There is a real jump in the first test. Otherwise every walk of length at most q between two P sites pays their displacement, by erasing loops and summing between consecutive P visits. Every section of length at most q is geodesic. Divide P into \(\lceil 3b/q\rceil\) pieces of lengths as equal as possible, between \(q/5\) and \(q/2\). Each internal division point is within T of a shortest path Q between the ends of P. Indeed use the two neighboring pieces as a geodesic and the outside flanks together with Q as the competing walk, erasing loops. The division point cannot be within T of the flanks. Project each division point to such a site of Q, retaining the true endpoints. For points one or two pieces apart their distances on Q differ from their P separations by at most \(2T\). The images must run monotonically along Q. A reversal on a triple would lose twice the shorter of the two image spacings, more than \(6T\). Thus \(b-|E(Q)|\le 2T\lceil3b/q\rceil<g\), impossible.

Call a real jump crossed at this resolution if **some** real or virtual jump strictly interlaces it and each of the two crossing tips is farther than \(10q\) from both of its tips. In the first test take one connected component of the union of the closed real jump spans. In the other tests start with \([0,b]\). If a real jump in this initial interval has no such crossing, replace the initial interval by the span of a shortest-span such jump. Otherwise keep the initial interval. Write \([u,v]\) for the result. It has length at least g. Enlarge it by \(10q\) on both sides, clipping to \([0,b]\), to obtain J. Mark the parts of J at or outside \(u+10q\) and \(v-10q\) on their respective sides.

* A jump with a tip in the unmarked part has both tips in J. A tip strictly outside J would give the excluded crossing, or violate the initial component choice.
* Every real jump with both tips unmarked has a crossing at the indicated resolution, by strict inclusion or the initial choice.
* Every unmarked integer site z has a jump tip within \(5q\). In the first test choose a jump whose span contains z. If a tip is close enough we are done. Otherwise use as D the two flanks off the open rail \([z-2q,z+2q]\), joined by that ear. In the other tests simply use e or H to join the flanks. Apply §2. On a shortest route to D, all P hits before D remain within \(20T\) of z by rule 1. If D is reached on P, the final approach from the last such hit gives a jump. If reached inside the joining ear, continue to its nearer end for a total cost at most \(20T+q/2\), and erase loops. This too gives a jump. In the label case a first hit in H is on L, giving a real jump at a pole or an allowed virtual exit otherwise. All required savings are positive by the margins. A forbidden edge is never used before hitting D.

In the last assertion any tip thereby supplied belongs to J, and if unmarked so does its partner. The short-route argument in the first test used a surrounding jump only for that test.

## 4. What an isolated ordered family can contain

Here is the form used for the [gap estimate](LogMesh.md). Take two disjoint rails A,B of total length below \(g/2\) in the unmarked part of J. They are joined at their two corresponding corners by real jumps at cap q, with coordinates increasing on both, the first rail read forward and the second backward. Call these the two boundary rungs. Suppose the following hold.

* Every jump at this cap with a tip on A or B is real and goes to the opposite one of two fixed, possibly larger, rails, of total length less than \(g/2\), containing A and B in the same orientations.
* There is a real jump between A and B having a crossing as in §3.

Then **all** real jumps between A and B have an end in a union of at most \(11q+5\) coordinate neighborhoods of radius \(40q\).

Take the indicated crossing E. Neither tip of E belongs to A or B. Otherwise the first assumption and (1) on the larger rails would forbid the interlacing with both spacings above \(10q\). Thus E joins the open middle between A and B to an outer flank. If virtual, its true exit and H give that connection. Let D consist of P outside the two open rails A and B, the two boundary rungs and E. Include e or H in the respective tests. The first boundary rung joins the two outer parts, the other has both ends on the middle part, and E joins these parts. So D is connected. Its only P sites on A and B are their ends.

Every vertex of A has a route of price at most \(5q\) to one of the four corners, meeting P only on A and B and using only permitted ordinary sites between visits. This is immediate at a corner. Otherwise go a distance at most \(20T\) to first hit D by §2. Let w be the last rail visit before hitting D. If w is within \(2q\) of a corner on its own rail, finish along that rail. Otherwise consider where D was hit.

1. A hit on P is more than \(2q\) away in P order. The final approach is a jump. A hit inside E likewise gives a jump by continuing to its nearer true end, with loop erasure. For a virtual E the nearer end might be a label. A hit on H can also give a label. Any exit to a new label would be a virtual jump and is excluded. These observations use the distance of both rails from the original poles and the fact that the true ends of E on P are outside both rails.
2. For every such real jump, the other tip must be on the larger opposite rail. Comparison with the two boundary rungs by (1) puts it **on the closed opposite trim**. Even a strict overshoot by one would invert against a spacing greater than \(2q\) on the w rail. Thus the only possible P destination in case 1 is a corner. Use the route to it.
3. A hit inside a boundary rung permits continuation to its end on the same rail as w, for total cost at most \(20T+q\). Rule 1 contradicts the distance of w from that end. A hit shared between several added pieces needs just one of the applicable arguments.

Assign each A site the first or the last corner pair by such a route. At the two endpoints take the trivial assignments. Joining the routes of two consecutive differently assigned sites across their edge gives a walk W between the two corner pairs, of price at most \(11q\), meeting P only on the two rails. A walk suffices here. If both ends of a rung were farther than \(40q\) in their own coordinates from all P hits of W and from the corners, W would have to pass from before that rung to after it. Between consecutive P hits erase loops when necessary. Rule 1 precludes a same-rail change of sides and (1) precludes a switch changing sides, since the two prices sum to at most \(12q\). This proves the covering claim.

The short walk is used only to locate a small set of sites. No segment of that walk is substituted into the final price witness. This distinction avoids a requirement to traverse both rails longitudinally with small loss.

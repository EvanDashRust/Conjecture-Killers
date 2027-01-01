# A long simple path forced by a binary filling of a square

1 January 2027 UTC. This is a geometric lemma on finite graphs. It concerns the cost of filling a square by short cycles when one must also pay for **one simple path**. The cycles may visit the same edges, be very unequal in length, or have unrelated positions. No plane embedding and no orientation of the binary sum are required. The application to the lower expansion problem is in [physical squares](physical_squares.md).

## 1. A square on a physical cycle

In a graph G take a simple cycle C split into four consecutive closed arcs, sharing the successive ends. Assume the two pairs of opposite arcs each have graph distance at least m, measured among **all** G paths. Map G into the square \([0,m]^2\), using as the two coordinates distance to the first and second arcs respectively, truncated at m. Extend linearly on edges. Each coordinate is 1-Lipschitz in physical path length. The four arcs stay on their respective sides and their common corners map to the four corners. Backtracking on each side is allowed.

The following slightly more general hypothesis works. It suffices to have any map of vertices into this square with coordinate changes at most one across each edge, extended linearly, and C on the four sides in this order with the corners respected. Let \({\cal B}\) be a family of actual simple cycles with
\[
                        C=D+\sum_{F\in{\cal B}} F              \tag{1}
\]
as edge sets over \(\mathbb F_2\). Here D is an arbitrary residual edge set of at most \(m/4\) edges. Write \(\ell_F\) for actual length. Set \(L=\lceil\log_2(2m)\rceil,\ t\ge1\). The following asymptotic form suffices. On any sequence with \(m\to\infty\), suppose
\[
      t L^2=o(m), \qquad
             L^5 \sum_{\ell_F> t} \ell_F^2=o(m^2).                \tag{2}
\]
Then G has a simple path in the union of the cycles in \({\cal B}\) of order
\[
                        \Omega\left(\frac{m^2}{t^2 L^4}\right).    \tag{3}
\]
The path can be required to lie in the block of C if all the F lie there. Only (1) uses a binary sum. No even subgraph or repeated walk is counted as that path.

First collapse all horizontal coordinate intervals of the edges of D, and separately all their vertical intervals. More precisely, compose each coordinate with the nondecreasing function sending x to the length of the part of \([0,x]\) outside its deleted union. Redefine edges by linear interpolation after the operation. Each full range is still at least \(3m/4\) and at most m. Rescale the larger one down to the smaller. We again have a square, side \(m'\in[3m/4,m]\), both coordinates still change by at most one, and every edge of D maps to a point. The boundary condition on C is preserved.

## 2. How to trace a curve by real edges

Use a simple polygonal arc \(\Gamma\) crossing the square from the left to the right, extended outside the square at both ends, otherwise in its open interior. Choose it to avoid all vertex images, with all edge intersections transverse and away from corners of the arc. We use translations in an open range, so these generic requirements cost nothing. In particular it misses the collapsed D edges. A crossing event remembers one **edge** and one parameter on \(\Gamma\), even if several edges project to the same segment. There are an odd number of events on C at the left boundary and an odd number at the right. Indeed along the corresponding side arc of C the varying coordinate starts on one side of that crossing and ends on the other.

On each F the total number of events is even. The mapped polygon is a closed walk with linear sides, and the ends of \(\Gamma\) are outside the square. For example sum the parity statements for the triangles obtained by joining an auxiliary interior point to consecutive polygon vertices. Use a generic point so that the added segments are transverse and avoid the corners, and cancel paired segments. Degenerate sides collapsed to a point do not contribute. Pair the events of each F arbitrarily. Use a multigraph with the events as vertices and those pairs as edges. By (1) its odd vertices are exactly the events of C. Some component connects a left boundary event to a right boundary event, by the handshake lemma.

In that component take a path of events. At each event choose one endpoint of its physical edge. Join two consecutive chosen endpoints by a path on the corresponding F, allowing a trivial path. This is a walk on **actual edges** from within distance one in the image of the left boundary to within distance one of the right. Erase loops chronologically, retaining a simple path between the same two sites. For \(m'>2\) these are different.

Each retained edge came from a cycle F containing a crossing event. Assign to it the parameter of one such event. Both ends project within \(\ell_F\) in the maximum norm of that point of \(\Gamma\). Use also the first and last boundary parameters with radii one for the two ends of the simple path. Consecutive entries of this list have a common physical vertex, hence their points on \(\Gamma\) are within the sum of their indicated radii. In particular **the parameter list need not increase**. Our test below prevents a jump over a protected part of the curve, even when loop erasure removed a long portion of the first walk.

## 3. A separated recursive arc

Take a square Q of side \(s_0=m'/2\) in the interior, with margins exceeding \(m'/8\). We can translate it slightly. Put
\[
                  \mu=1/(100L^2),\qquad
                  \beta=(1-\mu)/2,\qquad  s_j=s_0\beta^j.
\]
Use the largest depth d such that \(s_d\ge 100t/\mu\). Thus \(s_d=O(t L^2)\), \(d\le L\) and \(2^d s_d\asymp m\), since \((1-\mu)^d\) is bounded below. At depth j put four corner squares of side \(s_{j+1}\) inside each current square of side \(s=s_j\), leaving a cross of gap \(g=\mu s\). Stop with all \(4^d\) squares of side \(s_d\).

At a square whose entrance and exit are the bottom left and bottom right corners use the following order of its children and their own entrances and exits. Use the rotated or reflected rule for any other ordered pair of adjacent corners.

| child | entrance | exit |
|---|---|---|
| bottom left | bottom left | top left |
| top left | bottom left | bottom right |
| top right | bottom left | bottom right |
| bottom right | top right | bottom right |

Join successive exits and entrances by the straight length-g connectors. Inside each final square take its single straight entrance-to-exit segment. Complete the two ends of Q by straight horizontal segments out to the left and right of the large square. This is the arc \(\Gamma\) of §2. The connectors in each parent have disjoint interiors, meet child squares just at the prescribed ends, and never touch any nonincident child. Translation of Q translates all internal lines, with the two horizontal extensions simply continued outside. There are only finitely many lines or points of degeneracy in the space of translations.

Here are two useful elementary properties.

* In any square of side s, a point of the arc within distance r of its entrance has the **whole preceding subarc within this square** at distance at most \(4r\) of the entrance. The corresponding suffix property holds at the exit. If \(r\ge s/4\) this is immediate. Otherwise that point is in the first child and before its outgoing connector, since all later pieces are at distance at least \(\beta s\) from the corner. Iterate, using the straight segment at a leaf. This proof applies after any orientation change.
* Two points of the arc in different child squares of one parent are at distance at least g. Distinct connectors likewise have separation at least g, and a connector has at least this separation from a nonincident child. For one point on a connector and the other in an incident child at mutual distance at most \(g/10\), both points are within \(g/10\) of the common end. This follows from the axis-aligned join. By the first property the whole subarc between them is within \(g/2\) of that end. For the two external extensions use the same argument with Q itself and \(g=\mu s_0\).

## 4. Which final squares must be visited

On the segment inside each final square designate its midpoint as a checkpoint. Remove a checkpoint from consideration if at any ancestral join in §3 it is within the parent's g of a connector end, including either external join. The number removed is \(o(4^d)\). Indeed each midpoint is at least \(s_d/2\) from any such corner, since it is the midpoint of a full side at the last scale and all the corner coordinates are subdivision endpoints. The last-scale coordinate intervals in either direction are disjoint except possibly at endpoints. If \(g\ge s_d/2\), the number of final squares with midpoint in a given g-neighborhood is \(O(g^2/s_d^2)\) by disjoint areas. Sum over the \(O(4^j)\) connectors at each depth j and use \(4^j s_j^2\le s_0^2\). The removed fraction is \(O((d+1)\mu^2)\).

For each square S at depth j, including final squares, also disqualify it and its descendants if **the image of some F with \(\ell_F>\mu s_j/100\) meets S**. At the root include the two extensions within the large square in this test. No F disqualifies the root for large m by (2), since \(t=o(m/L^2)\) and \(\max_{\ell_F>t}\ell_F=o(m/L^{5/2})\) when this list is nonempty. At a fixed level a given F disqualifies at most \(O((1+\ell_F/s_j)^2)\) squares. Indeed the entire image has diameter at most \(\ell_F\) in the maximum norm and the squares have disjoint interiors. Each disqualifying F has \(\ell_F>t\). The number of lost checkpoints over all levels is at most
\[
  \sum_{j=0}^d O\left(\sum_{\ell_F>\mu s_j/100}
        (1+\ell_F/s_j)^2 s_j^2/s_d^2\right)
      \ll (d+1)\mu^{-2}s_d^{-2}\sum_{\ell_F>t}\ell_F^2
                                      =o(4^d).
\]
Only the large members of the filling enter this comparison. Many short cycles can use one edge without affecting this estimate.

Consider a retained checkpoint. Its parameter lies between the first and last parameters of §2, so some consecutive pair of entries brackets it in order of parameter. If an entry equals the checkpoint parameter, use that entry itself. Otherwise first work at Q including its external joins. The two indicated radii are at most \(\mu s_0/100\), since the cycles providing those entries meet the tested region and the boundary radii one also fit. The two parameter points are therefore at most \(g/50\) apart. The external joining rule and the exclusion of corner neighborhoods imply both points lie in Q. At each subsequent parent containing this subarc, the radii are again at most \(g/100\). Points in different children are impossible, as are two different connectors, or one connector and a nonincident child. If they lie on one connector, they cannot bracket a checkpoint. If one is on a connector and the other in its incident child, their intervening subarc lies in the excluded neighborhood. Thus they lie together in the child containing the checkpoint. A point at an endpoint may be assigned to the incident child. Inducting puts both points on the checkpoint's own final segment.

In particular each such final square has an entry there, different from the boundary entries. The squares are disjoint so these entries correspond to **different retained physical edges**. The number of edges on the simple path is at least \((1-o(1))4^d=\Omega(m^2/(t^2L^4))\). This proves (3).

One may even multiply the last bound by a constant times \(s_d\). For each retained midpoint one of the bracketing entries lies within \(g/50\) of the midpoint at the final scale \(g=\mu s_d\). A vertex of the corresponding edge projects within \(3g/100\) of it. The midpoints of distinct final squares can be close if their sides face each other. Select a fixed positive fraction at pairwise distances at least \(3s_d\) by greedy packing, since an enlarged neighborhood meets only a bounded number of disjoint squares of that side. Their indicated physical vertices occur on one simple path. Consecutive ones in path order require at least \(2s_d\) actual steps. Thus the stronger conclusion is
\[
                     |P|\gtrsim m^2/(t L^2).                    \tag{4}
\]
The squared cost in (2) concerns cycles actually used to fill the square. A single strong edge-distance statement alone imposes no such cost in a general graph.

See [the order application](physical_squares.md) and the [finite lattice and loop-erasure checks](square_trace_check.txt). The argument above applies also when G itself has short forbidden cycles. The path-length exclusion on a dyadic-free graph enters only in that application.

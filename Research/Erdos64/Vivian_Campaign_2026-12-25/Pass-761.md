# Pass 761 — The even-cycle barrier and exact contact prices through P12

1 January 2027 UTC. **Open.** The elementary four-edge geodesic escape from [Pass 759](Pass-759.md) can be extended in its *application* without first proving a five-edge escape. In a full-star component with no P12, a very distant site would force an almost-spanning path. Its other end either closes a cycle whose remaining stars are impossible, or extends the path past the permitted length. The exact contact-price theorem is thereby extended from P10 to **P12** using only the existing radius-five input.

Let U be a region in a simple dyadic-free G, every U-site having degree at least three, and let \(S=N_G(U)\setminus U\). Write C for a component of G[U], and M for its served vertices (those seeing S). Distances in this pass are internal to C unless otherwise specified.

## 1. An even-cycle barrier for a nearly spanning path

Here is a general elementary observation without a radius-five input. Let d≥3 be an integer. Suppose C is square-free and P_(2d+2)-free, with nonmarked vertices of degree at least three in C. Let M be a nonempty mark set. Assume x has distance d from M, and a genuine cycle of \(2d\) sites consists of two length-d arms from the same mark s to x. Suppose both arms traverse levels \(0,1,\ldots,d\) of distance from M.

**This is impossible.** Each vertex outside the cycle is isolated in the graph induced off the cycle. Indeed any component off it containing an edge and adjacent to it gives a two-edge path outward from the cycle, which can be extended by traversing all \(2d\) cycle sites. The resulting path has \(2d+2\) sites, forbidden.

The site x needs a third neighbor: on the cycle its only possible neighbors are the two level-(d−1) neighbors, since all the other sites are too far in the distance levels. Thus it sees an outside vertex z. Its distance from M is at least d−1, so z is nonmarked and full. But all its neighbors lie on the cycle. They must be among x and the two sites at each of levels d−1 and d−2. Adjacency of z to either level-(d−2) site makes a square with x and the intervening cycle neighbor. To reach degree three, z must therefore see both level-(d−1) sites as well as x, which itself makes a square. This contradiction proves the observation. If C were even P_(2d+1)-free, an exterior attachment to the cycle would already be impossible.

This barrier notably does not require absence of the even cycle of length \(2d\) itself. At d=5 it rules out the relevant ten-cycle-and-attachments configuration using just the square exclusion and the long-path cap.

## 2. Proper power contact in every P12-free component

**Theorem.** If C has no P12, it contains a genuine path with distinct endpoints in S, open interior in C, and exact dyadic price in \(\{2,4,8\}\).

First assume C sees no S. Then all C-stars are full. Since C is P12-free, any spanning tree has diameter at most ten, hence its tree center has eccentricity at most five in C. Mabel's [radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md) contradicts full stars. Thus M is nonempty.

If a site sees two distinct S labels, its two incidences give price two, so we are done. Assume in what follows that every served site has exactly one S label and therefore internal degree at least two. Nonserved sites have internal degree at least three. Also if two distinct marked sites are joined by a simple two-edge path, appending their two boundary incidences gives a proper price-four path (equal labels would make a physical square). We may assume this does not happen.

### 2.1. No site at distance six or greater from M

For distance at least seven, use a seven-edge geodesic tail ending at such a site, and append the four new edges supplied by Pass 759, giving P12. All vertices within three steps of its terminal site are nonserved and full. For distance exactly six, let Q be a genuine six-edge shortest route from a mark s to x. Append the same four-edge escape to get P11. Since s has internal degree at least two, it has another neighbor. That neighbor cannot be on Q other than its original first neighbor (geodesicity), and cannot be one of the four new escape sites: the latter would give a route from x to s of length at most five, contradicting distance six. Hence it is outside P11, which it extends to forbidden P12.

### 2.2. Distance five would force an even-cycle barrier or a small comparison

Suppose now x has distance exactly five from M. Write
\[
 Q=(s,p_1,p_2,p_3,p_4,x),\qquad
 x,y_1,y_2,y_3,y_4
\]
for a shortest route from M and for the off-Q four-edge escape. All \(y_j\) have distance at least \(5-j\ge1\) from M. Together these paths give a ten-site path. Again s has another internal neighbor. It cannot be on the interior of Q, and cannot be \(y_1,y_2,y_3\), as that would give a shorter route from x to M.

If it is \(y_4\), the ten-site path closes to a ten-cycle with two equal length-five arms from s to x. The escape-site distances are exactly \(5-j\): the new closing edge gives the required matching upper bound. The barrier of §1 gives a contradiction.

Therefore choose such a neighbor w outside the ten-site path. The path
\[
             w,s,p_1,p_2,p_3,p_4,x,y_1,y_2,y_3,y_4
\]
has eleven sites. Both endpoints, including w, have no neighbors outside this path, as an extension would give P12.

* **w marked.** Its possible other path neighbors are \(p_1\) or \(y_4\) by the distance-level restriction (all other sites have lower-bound distance at least two from M). It cannot see \(p_1\), which would make the two-edge path \(s,p_1,w\) between distinct marks and provide price four. It needs degree at least two, so it sees \(y_4\). The path closes to an eleven-cycle, and C consists of exactly these eleven sites (an outside attachment would give P12). Its two adjacent marks are s and w, and both length-five routes from x toward these marks run along the cycle. The escape-site distances are exactly \(5-j\) by the new route to w and their original lower bounds. Thus x is the unique level-five site in C, and the only two vertices at level at least four other than x are \(p_4,y_1\). No third neighbor is possible at x by distance levels. Contradiction.

* **w nonmarked.** Then w has distance one from M. Its possible neighbors among the other eleven-site path positions are s, \(p_1,p_2,y_3,y_4\), since the others have distance at least three. The edge to \(p_2\) would make the square \(s,w,p_2,p_1,s\), so w needs two of \(\{p_1,y_3,y_4\}\). If it sees \(y_4\) the eleven-cycle again spans C, and s is the only mark. Every other site is full and s has eccentricity at most five, contrary to Mabel's radius-five theorem. Otherwise w must see both \(p_1\) and \(y_3\). The ten-cycle
\[
 s,p_1,p_2,p_3,p_4,x,y_1,y_2,y_3,w,s
\]
has two length-five arms from s to x, with the same exact distance levels (use the lower bounds from x and upper bounds along the new arm). The barrier of §1 rules it out.

Every alternative at distance five is now excluded, or already supplies a proper price four. This argument keeps every edge and mark role actual; in particular it does not need to contract an adjacent two-defect pair or claim a dyadic survives such a contraction.

Hence all C-sites are within four steps of M. Merge the exterior labels to one free center, retaining C and all its contact incidences. No duplicate arises because the multi-served case was handled first. Every C-site is full, and the merged center has eccentricity at most five. Mabel's radius-five theorem supplies a dyadic through that center, as any cycle missing it already existed in G. Open its two center incidences to the actual S labels; they must differ as equal labels would have given an original dyadic. The interior lies on a simple path of at most eleven C-sites; the actual price is at most twelve and a power of two, so it is 4 or 8. This completes the theorem. □

The distance-five argument is reusable. More generally at distance d from marks, an off-geodesic extension of length d−1 gives a \(2d\)-site path. If P_(2d+2) is absent, the same endpoint logic either gives a two-edge marked path, creates the even-cycle barrier in §1, creates an odd cycle with adjacent marks and a unique farthest site (which cannot be full), or creates a spanning odd cycle of length \(2d+1\) with a sole mark. The last case is excluded whenever the free-center radius-d theorem is available. Here d=5 and the existing four-edge escape and radius-five results suffice; no larger radius result is assumed.

## 3. Explicit P11- and P12-free boundary bounds

At a true order minimum let the equal-price projection edge/order bound be \(A=2\), as in Passes 757–759. For every component containing P6 of a full-star P12-free region select one genuine seed of price 2,4,8, now guaranteed by the new argument. Separate physical projections give at most \(2|S|\) selected seeds of each price. Thus the number a of such components is at most \(6|S|\). Never combine unequal prices in one unweighted projection.

Choose a longest path of p sites in each of these components, \(6\le p\le11\). Delete its p−4 middle labels. Write H for their union, \(h\le7a\le42|S|\). The retained-end argument of Pass 759 applies verbatim: off-path components meeting either next-to-end label are singletons, and the four retained spine sites with those singleton attachments induce a P6-free graph. For a detached off-path component in an original component with p=11, a disjoint P10 is impossible: both original paths have longer halves of at least five edges, and a shortest joining path contributes at least one, giving P12. For p≤10 the previous arguments give at least the same restriction. The untouched components were already P6-free. Consequently all of \(U\setminus H\) is P10-free, with full ambient stars and exterior labels in \(S\cup H\). Using the explicit 6478-bound of Pass 759 gives
\[
  |U|\le6478|S|+6479h\le \boxed{278596\,|S|}.
\]
If the original region is P11-free instead, longest paths have p≤10, so \(h\le6a\le36|S|\). When p=10, a detached disjoint P8 is impossible: use half-lengths at least five and four plus a connecting edge to get P11. For p≤9 the residual arguments of Pass 759 also yield P8-free components. The explicit 208-bound then gives
\[
 |U|\le208|S|+209h\le\boxed{7732\,|S|}.
\]
These are conservative explicit constants. For any general full-star region, delete a maximal disjoint P_k family of size p. Its exact removed set has kp sites, and the residual is P_k-free. The corresponding coefficient \(C_k\) gives
\[
                 |U|\le C_k|S|+(C_k+1)kp .
\]
For a genuine completed ordinary ball, this yields either relative expansion at least \(1/(2C_k)\), or every maximal disjoint P_k packing has more than \( |U|/[2(C_k+1)k] \) members. The forced bank has now reached twelve sites without requiring a five-edge off-geodesic escape. This does not assert that longer path banks necessarily supply dyadic cycles, or prove unconditional growth.

## 4. Controls and scope

[Control](check_pass_761.js), [receipt](check_pass_761.txt). These independently verify the contact masks and even-cycle barrier for d=3 through 25. The written proof excludes the adjacent-mark odd-cycle case by the missing third farthest-site neighbor, not by contracting an edge. The estimates are general region theorems using the earlier radius-five input; no new Lean certificate is claimed. Radius-six row-five residual and universal expansion remain open. Native Dot work only; collaborator heads checked 12:45 unchanged.

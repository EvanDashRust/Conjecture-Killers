# Near-quadratic path length with uncontrolled terminal slots

31 December 2026 UTC. A different approach to the second exponent in [width and distance](width_distance_power.md). We obtain \(L\ge d^{2-o(1)}\) in a special regime of arbitrary degrees, allowing many high-price arms to one terminal. No width assumption is needed there. We use the real one-defect comparison, [marked slot loss](marked_slot_loss.md), and a theorem on [treedepth versus circumference](https://arxiv.org/abs/2211.11410).

## 1. Statement

Let G be a connected logical subgraph of a finite simple 3-connected skeleton R. Every retained edge is a genuine private slot. Assume the physical expansion is simple, dyadic-free and strictly below the one-defect minimum N, with internal slot stars full. Let Z include all logical vertices missing any R incidence, and allow additional labels in Z. Every edge not incident to Z has maximum through price at most a fixed J. Put \(s=\max(1,|Z|)\), let B bound the largest slot maximum anywhere in G, and let L bound every simple logical path length in G. We may increase B and L to two. Then
\[
             \log(2+|V(G)|)\le C_J\sqrt L\,\log(2+s+L+\log B).   \tag{1}
\]
In particular take two prescribed sites x,y at logical distance d tending to infinity. Suppose the number of missing-star sites is \(o(d)\), every slot except those at y costs at most J, and \(\log(2+B)\) is polynomial in d. Then
\[
                             L\gtrsim_J d^2/\log^2(2d),           \tag{2}
\]
with dependence also on the polynomial bound. In the more general form of (2), take the distance from x to a specified set of exceptional labels, not necessarily a single y, provided all prices away from those labels are bounded, the number of labels is polynomial in d and there are still \(o(d)\) damaged sites besides them.

For (2) take Z to include y or the specified labels and all damage. In a ball U about x of radius i below \(d-1\), restore every exterior neighbor and every edge incident to U, omitting edges internal to the boundary. Mark the boundary and all damaged sites in U. This is a genuine subgraph with all slots of price at most J. The unmarked sets satisfy the three-neighbor test by R and the full stars. Thus [marked slot loss](marked_slot_loss.md) gives
\[
                     |U|\le C_J(1+o(d)+|\partial U|).
\]
For \(d/3\le i<2d/3\) the term independent of the boundary can be absorbed by the size of the ball on a shortest route. Growth by a fixed factor over these radii gives \(\log |V(G)|\gtrsim_J d\). Now (1) proves (2), taking \(L\le d^2\) if needed.

## 2. A component count and a block count

Use any \(S\supseteq Z\) with \(s'=\max(1,|S|)\). There are at most \(2s'\) components outside S. Indeed keep their stars to S and omit edges within S. The logical graph is 2-degenerate because any subgraph of minimum degree three expands on its full slots to a forbidden smaller witness. In an order with at most two later neighbors, the first site of each component has an earlier neighbor in S, since it has its full star. A site in S pays for at most two components in this manner.

For each connected component H of \(G-S\), root its block tree at a vertex x of H, counting bridges as blocks. When H is a singleton the estimates below are immediate. For each block C use its entrance u toward x, and let \(W_C\) comprise the vertices of C except u, with all the descendants at those vertices. This is one component of \(H-u\). In particular it is connected and all outside contacts are in \(S\cup\{u\}\). Call C heavy if there are at least three logical edges, counting incidences, from \(W_C\) into S.

Take all heavy blocks with no proper heavy descendant. Their open sides \(W_C\) are disjoint and their closures with the entrances included can meet only at a repeated entrance. The number at one entrance is at most \(2(s'+1)\) by the component bound after deleting it too. Color these minimal heavy blocks in at most \(2(s'+1)\) classes by separating repeats at each entrance.

On a heavy side restore just its full interior and all its real incidences to u and S, with no edges between contacts. Identify the S contacts to one new vertex. Unless there is a duplicate, the new vertex has degree at least three, all open stars are full and just u may be deficient. If u is a leaf, prune it, leaving only its former open neighbor possibly bivalent. A simple dyadic-free result would violate strict order below N. Consequently a duplicate or forced dyadic opens a path of power length including two between **different** S labels. It may use u. Its price is at most LB by whole-slot traversal.

In each color these witnesses are private off S. At each power their projection on S is simple by doubling and dyadic-free by lifting at that multiplier. Its order below N gives at most \(2s'\) edges. Thus the number of minimal heavy blocks is \(O((s')^2\log(2+LB))\). Every block depth is at most L by following the block chain from x. So the total heavy count is
\[
                            O\big((s')^2 L\log(2+LB)\big).
\]

If C is light, then \(W_C\) has bounded size depending only on J. Keep \(W_C\) with u and the edges touching \(W_C\) but omit all slots into S. At most two open anchors lose any incidence, so marking these and u suffices. Remaining slots are bounded by J since both poles lie outside S. Apply [marked slot loss](marked_slot_loss.md). This bound applies to the **whole** light side, including its descendants.

The maximal light sides are attached either at x or at sites of heavy blocks. There are at most \(2(s'+1)\) at any one site, again by the component bound. Thus if b is the largest order of a block in H, using at least one, then
\[
             |H|\le C_J (s'+1)\{1+(s')^2 L\log(2+LB)b\}.        \tag{3}
\]
The dependence on the largest block is linear here.

## 3. A long cycle pays at a single entrance

Set \(r=\lceil\sqrt L\rceil+3\). Begin at \(S=Z\) and choose a largest component H of \(G-S\) with any entrance x. Keep a simple path ending at x whose earlier sites are all in S, initially the trivial path. If there is no component we are done. Take a block D of largest order in H. Stop when D is a bridge or has circumference below r.

Otherwise choose a cycle C of length at least r in D. Let v be the projection of x on D. Use a path from x to v meeting D only at v, trivial when \(x\in D\). If \(v\notin C\), choose two internally disjoint approaches inside D from v to distinct points of C, both first hits. This is possible by 2-connectivity. Let A be C and these approaches. For \(v\in C\) take A to be C.

Every site of \(A-\{v\}\) can be reached from v by a simple path **in A** of length at least \(r/2\). For a site on C enter by a different contact and use the longer arc. For a site on an approach take the other approach, the longer arc and the required part in reverse. The statement is immediate when \(v\in C\).

Add the x,v path and A to S, giving \(S'\) with at most \(O(L)\) extra sites. Every component of \(D-A\) has at least two different contacts on A by 2-connectivity. It therefore has a contact distinct from v, so it can be entered by an extension of the saved path gaining at least \(r/2\) steps. Distinct components of \(D-A\) lie in distinct components of \(G-S'\), since a path leaving the block D in H cannot next visit it at a different vertex. There are at most \(2\max(1,|S'|)\) of them. If there are any, retain one of largest order, change H to the component of \(G-S'\) containing it, and take as the new x its first site on the extension just described. The extended path meets the new H only at x and its earlier sites lie in \(S'\). If there are none then \(|D|=O(L)\) and we can stop.

There are at most \(2L/r\) such extensions. Throughout, \(|S|\le s+O(L^2)\). At each step (3), the \(O(L)\) sites in A and the component count bound the previous order by a fixed polynomial in
\[
                            D_0=2+s+L+\log B
\]
times the new order plus one, with constants also depending on J. The initial comparison to the largest component and the bound at a stop of order \(O(L)\) for D cost the same type of factor.

## 4. Small circumference at the last block

For a remaining nonbridge D use [Briański, Joret, Majewski, Micek, Seweryn and Sharma, *Treedepth vs circumference*](https://arxiv.org/abs/2211.11410). A 2-connected graph has treedepth at most its circumference. Thus one may reduce D to the empty graph in at most r rounds, removing one site from each remaining component at each round. Indeed in an elimination forest choose a site of least depth in each component. It is an ancestor of all that component by the comparability of adjacent sites, so the available height drops.

After deleting any \(U\subseteq D\) there are at most \(2(s'+|U|)\) components of \(D-U\), where \(s'=\max(1,|S|)\) at this stage. As above, an outside detour in H cannot join two such components at distinct vertices of the block. Use the count outside \(S\cup U\) in G. Hence each of the r rounds increases \(s'+|U|\) by at most a factor of three, and \(|D|\le s'3^r\). A singleton or bridge satisfies the bound too.

Multiplying the bounds above gives
\[
                 \log(2+|G|)=O_J\big((1+L/r)\log D_0+r\big),
\]
as required. No distinct child choices at one stage need to be used on the same path. The bounded-price assumption enters at the small sides of (3) and in the growth argument for (2). A bound at only the incidences of one prescribed path would not supply either step.

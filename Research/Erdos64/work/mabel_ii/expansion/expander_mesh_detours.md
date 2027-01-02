# Positive-price detours over one isolated monotone strip

2 January 2027 UTC. We replace the short interior rung test on a part of a strip by an actual path through one exterior component. The new path can have positive price on the limiting scale. Its two ends need not be prescribed in advance. Extra length pays for protection on **both** sides of the portion served.

## 1. Setup and a preliminary proper-price band

Use a simple 2-connected dyadic-free host X of order \(n\le2N\), with z sites below degree three, strict one-defect comparison below N and the [metric estimate](metric_damage.md#4-application-to-damage) at
\[
       T=z+n^c\quad(c>0\text{ fixed}),\qquad
       T=z+\exp(C\ln^{3/4}(3n))
\]
on its respective inputs. Work on a sequence with \(T=o(g)\), \(g\to\infty\). The following preliminary claim uses just the **geodesic bisection** assertion of that estimate.

Suppose C is any connected induced open set with at least two different exterior labels, all in one component of \(X-C\). Divide the labels into two nonempty colors. For any fixed \(d>0\), if a proper passage across the colors has price at least \(dg\), one has price in
\[
                               [dg/3,dg] .                         \tag{1}
\]
This holds eventually, uniformly in C and the coloring. The passage has nonempty open part wholly in C. To prove it, take the least high price \(b>dg\) in case of failure. On its actual path every proper shortening across colors has price at most \(a=dg/3\). Put \(G=b-a\). Then \(b/G\le3/2\). No shortening ear of price \(o(G)\) with interior in C, also allowing a chord except a label-label edge, can have a tip in the central tenth of this path. Its span would have to be at least G. No short exit there to a third label with open part in C is possible either. Depending on the color of the exit, replacing the prefix or the suffix would give a proper price strictly between a and b.

Consequently the [clean-arc test](shared_jump_proper.md#2-full-coverage-without-a-short-closure) applies there. For clarity, paths from the central twentieth of cost at most \(b/100\) pay every coordinate displacement between visits until a first shortening ear or outside exit. A first violation is impossible by the same numerical margins in the central tenth, also at this price. The central \(b/200\) steps are an X geodesic whose middle has X distance \(\Omega(b)\) from both remaining flanks and every exterior site. But the flanks and an exterior path joining the two labels connect the geodesic poles. Bisection gives \(O(T)=o(b)\), a contradiction. This proves (1) without a rank-zero assumption or the desired full mesh.

For a fixed true label u the maximum with u at one end is at least half the maximum M over all choices of different labels. Connect u into a maximizing path at a first **internal** hit through C and take its longer continuation if u was not already used. Thus \(M\ge 2dg\) suffices for (1) with u required.

## 2. A common external set

Use the high path P and the closed isolated paired trims of [the strip partition](../../astra63/strip_partition.md#isolated-trims-in-a-remaining-piece). This includes [the ordinary and fixed-edge setup](metric_jump_core.md) and [the true label cut](metric_jump_cut.md#2-the-two-assignments), using in each only their limiting contact, isolation and collapse arguments with \(T=o(g)\). In a proper problem use its open U and whole connected exterior H. No possible short approach from the interior of a trim, internally outside P and in U, can land on H except by meeting one of the trim rails first after departure. Otherwise it gives a forbidden virtual or real exterior contact. Statements excluding such short approaches are uniform on closed subsets of the interiors, by subsequences.

On one trim use the parameter \(v=x+y\), after resetting both increasing rail coordinates to zero and dividing lengths by g. We write x along A, y along B in the opposite P direction. The compact relation fills its whole parameter interval: a gap of the parameter range would leave an open part of at least one rail with no partner by monotonicity and isolation. Hence \(x(v),y(v)\) are nondecreasing 1-Lipschitz functions. The two corner positions correspond in both coordinates. A parameter is called strict here if it is interior and moving it by any positive distance to either side changes **both** coordinates.

Fix the finite separated trims in use and the finite list of all short connector candidates in the retained exterior, including any changes, links or turns for the fixed formal assignment. Their limiting P tips lie outside the closed trims in use. Build one connected set D consisting of

* P, and H as well in the proper case,
* the above connectors,
* on each trim, a net of true rungs at a countable dense sample of the Lebesgue density points belonging to the strict set, using increasingly many of them.

Include both ends of the prescribed edge when present. An exterior in a proper problem can be arbitrarily large. Each sample point is approached on both sides by other sample points, since the density points form a full-measure subset of that strict set. The additional off-P sites outside H have total size \(o(g)\). Indeed for any finite initial net all rungs exist with errors and costs \(o(g)\) by the contact convention. They have disjoint open parts. On one trim any two have distinct limiting x coordinates at separation strictly below one, so a meeting would give a prohibited single shortening. Across different closed trims or at an exterior candidate a meeting gives an exterior contact from an interior site or a prohibited exit, by first hits and the same isolation. For this last check use the net rungs at strictly interior parameters. Take a diagonal increasing the net size sufficiently slowly. One can insist on the coordinate order being strictly preserved and on total length \(o(g)\) throughout. Only a fixed finite subset will eventually be used for its physical turns. For sequential limits of moving net rungs use the uniform vanishing error.

Each component C of \(X-D\) is open with all its labels in D. If it touches fewer than two different labels set \(M_C=0\), otherwise use the maximum proper price through C between distinct labels. In fact a nonempty such component has at least two labels by 2-connectivity. For each positive rational h pass to a common subsequence taking compact limits on each rail of the sites incident to a C with \(M_C\ge hg\), allowing eventual emptiness. Call a parameter rich when either coordinate belongs to one of these compact limits. This is a measurable set. In particular fixed-threshold component incidences on the two rails near a density point of its complement can be bounded by the **actual number of rail sites** via upper approximation by these compact sets. See [the complementary construction](expander_mesh_cells.md).

## 3. Detour records at a rich point

Fix a strict rich parameter u where both derivatives are positive, writing
\[
         x'(u)=\alpha,\quad y'(u)=1-\alpha,\quad
                            \sigma=\min(\alpha,1-\alpha)>0 .
\]
At almost every such point the strict set has density one. Use a point with this property. On either rail witnessing richness there are true sites tending to its u position which at each order have a component as in §2 with \(M_C\ge hg\) for some fixed h. For arbitrarily small fixed \(0<d<h/2\) use (1) at that site. If the other end is inside a net rung, continue to one P end of that rung, choosing the other end if the first would coincide with the starting site. An end on P needs no extension.

For sufficiently small d these are the only needed cases. An approach to H, an exterior candidate or another trim would on taking \(d\to0\) and then a diagonal subsequence give an excluded contact or exit at u. This includes an arrival at a candidate open site, since its cost to a P end or to a label is negligible. Every detour obtained is a genuine path J with distinct tips on A or B, open part off P, and inside U when applicable. Its open part outside D belongs to **one** C. The only D portion away from P is possibly a terminal piece of **one** net rung.

Take in advance a further common Hausdorff limit of the records of these forms having total cost at most g, recording both endpoint coordinates, their rail names and the price scaled by g. Thus every chosen limit record has realizations along the whole resulting sequence. This works before choosing individual u and d: (1) applied at any u and fixed small d has subsequential limits among the records. Both limiting tips tend to the u position in their respective rails as \(d\to0\), by same-rail displacement or by the unique partner and isolation at u. Let
\[
          p\in[d/3,d],\qquad v_0=u,\quad v_1=w
\]
be a limiting price and two parameters projecting to the tips. If the second tip has several parameter choices use any of them. All these choices tend to u as d decreases.

We have
\[
                              |w-u|\le 2p/\sigma                 \tag{2}
\]
for small d. With both tips on one rail this follows from its displacement test and differentiability at u. With tips on opposite rails compare J by inversion against a net rung whose parameter is within \(o(|w-u|)\) of the midpoint. Such a rung can be fixed for each nonzero displacement by the density-one choice and the sample in §2. The two coordinate differences are strict and sum to at least \((\sigma-o(1))|w-u|\). The inversion bound applies also in the event of open intersection. For zero displacement (2) is immediate.

## 4. Protecting a rectangle

Fix \(0<\xi<1/100\). About the parameter interval with ends \(u,w\) choose a cell I by adding on **each** side a length between
\[
                  (1+\xi)p/(2\sigma),\qquad
                  (1+2\xi)p/(2\sigma).
\]
Choose endpoints from this net accumulated on both sides by its other sample points, possible by the density at u and (2). Use only sufficiently small d. Each true tip of J is thus separated on its own rail from either cell boundary by at least
\[
                          (1+\xi/2)p/2                           \tag{3}
\]
in the limit. Indeed over intervals of size \(O(p/\sigma)\) about u the affine approximation error on either rail is \(o(p)\) for this fixed u. On the rail with derivative \(\sigma\), the two added portions together have length at most \((1+3\xi)p\). The cell's combined rail length equals its parameter length \(|I|\); in particular \(p\le |I|\). These cells are arbitrarily small at every such u.

For later use observe that the limiting point of any net rung carrying the terminal extension of J is localized at the second tip in its projected coordinate. Its other coordinate may have a small uncertainty at a flat. All possible corresponding parameters are within \(o(p)\) of w as d decreases, because either coordinate has a positive derivative at u and the error of its affine approximation on these intervals is \(o(p)\). Thus this extension stays separated from the ends of I as well.

## 5. One passage with J and the option without it

Use the faster rail (larger derivative, with either choice at equality) as the straight option. We claim a second option of normalized cost between
\[
                             (1-10\xi)|I|,\qquad 2|I|             \tag{4}
\]
up to \(o(1)\) errors. It also enters and leaves on the faster rail. We can take the better lower price or keep the straight option when appropriate. Here are details, including a same-parameter landing.

Read J from the tip earlier in parameter to the later one, arbitrarily at equality. Write \(a\le b\) for their parameters and \(R,S\) for their rail names in this orientation. Set \(\rho=\xi p/100\). Just before a, at a parameter in \([a-2\rho,a-\rho]\), switch onto R if necessary and go to the first J tip. Use J. Just after b at a parameter in \([b+\rho,b+2\rho]\) there will be an optional switch back onto the faster rail. The two net offers exist by density, with positive displacements on both axes, after decreasing d depending on u and \(\xi\). All are away from a possible net extension of J by the final observation of §4.

* If \(b-a>4\rho\), from the landing walk **backwards** on S to a net rung at a parameter in \([a+\rho,a+2\rho]\). Cross to the other rail and move forward there to the final switching position. Both coordinate orders needed here are strict, by differentiability at u with errors \(o(p)\) and by decreasing d again. All previous rail visits before J ended at or before its first tip in this order. The reverse portion begins strictly beyond that tip on its rail and ends still beyond the old visits. The new forward motion starts beyond them on the other rail. A final switch back, if used, is strictly beyond both J tips on both rails. Thus the construction works also for \(R=S\).

* If \(b-a\le4\rho\), after J just go forward on S to the final switching position. For \(R=S\) orient J by the actual strict physical tip order, which may be needed when the projections coincide. With unequal rails there is no repeat, even at equality of limiting parameters.

All switches are genuine net rungs, with private open interiors. J misses their interiors since it is off D except for the possible end extension on a different net rung. Each option is one simple path. Between a and b the first construction uses both rails up to a total loss at most \(4\rho+o(1)\) by the turning position and rounding. In the second, even the full combined cost there is at most \(4\rho\). Outside that interval the faster rail is retained up to \(4\rho+o(1)\) more. Thus the total loss relative to the combined rail lengths is at most \((1+3\xi)p+8\rho-p+o(1)\), which proves the lower bound in (4). Simplicity and \(p\le |I|\) give the upper bound.

## 6. Privacy of different detours

Use a finite family of strictly separated cells on a trim, each of the above type or [the complementary type](expander_mesh_cells.md). Keep a strict sample point in every intervening parameter gap. If two J interiors meet, join their **nearest** tips along the respective paths to the meeting and erase loops. This gives a path of price at most \((p+p')/2+o(1)\) in normalized units, internally off P. If the tips are on the same rail the coordinate difference exceeds that bound by (3). If on opposite rails compare by inversion to the net rung in the intervening gap. The two differences on the two rails again exceed the price sum. Both cases are impossible. This explains why the reserve in §4 is only a half price at each end.

The same argument excludes a meeting with any \(o(g)\)-price route whose P visits are confined to another cell on this trim and whose two ends are on those rails. From the meeting use a nearest P visit of that route. A possible open intersection with a short connector elsewhere was already excluded by D, except for the terminal extension, which lies on the reserved net. Between different closed trims take all d sufficiently small compared with a fixed positive separation threshold for paths off P. Such a threshold exists by compactness: a path of vanishing normalized price would give a forbidden contact between different separated closed trims. In the proper case all these comparisons are inside U.

Thus even the positive-price choices from different cells are private. Private installation with the complementary blocks and the final cost selection are checked [in the next step](expander_mesh_cells.md).

[Finite controls](expander_mesh_checks.py) test the direction choices in §5 and the half-price inequalities. [Receipt](expander_mesh_checks.txt).

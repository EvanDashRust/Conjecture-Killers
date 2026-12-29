# A rail cut with repeated ends and a charge for old marks

29 December 2026 UTC. An elementary geometric argument. The bound uses two separately simple switched paths and has no degree or cycle-length assumptions. See [the original width payment](rung_budget.md) for the distinct-end version. The purpose here is to restart a marked cut even when deleting a single site of unbounded degree.

## A repeated-end inequality

Let R and Q be two simple paths with common terminals s,t and disjoint open interiors. Give them positive real edge lengths at least one, total lengths x,y respectively. Use m rungs connecting interior sites on them, internally disjoint from the rails and one another, distinct on R, possibly repeating end sites on Q. Each has length at least \(1/2\). A switch at one rung means traversing the current rail up to that rung, the rung to the other rail, then continuing there in the forward direction. Suppose every path switching at a list of rungs **strictly increasing on both rails** has length at most B, for either starting rail and including the empty list. Then
\[
                          m\le 5(2B-x-y).                     \tag{1}
\]
This assertion uses exactly one switch or none in a repeated Q group on each path.

Write \(S=2B-x-y\). For any such list the two switched path lengths total \(x+y+2\sum t_i\), where \(t_i\) is the length of the i-th used rung. They both lie in \([x+y-B,B]\), an interval of width S. In particular a strictly increasing list has cardinality at most S.

For each rung i write \(a_i,b_i\) for its tip coordinates from s on R,Q. An inversion is a pair with \(a_i<a_j,\ b_i\ge b_j\), of size
\[
                      L_{ij}=a_j-a_i+b_i-b_j\ge1 .
\]
For any family of inversions with their two-tip windows disjoint in the same strict order on both rails,
\[
                             \sum L_{ij}\le S.                 \tag{2}
\]
Choose exactly one switch from each window. For a given starting rail the resulting length equals the total length of the final rail plus a sum of terms \(t_i\pm(a_i-b_i)\) with alternating signs on the coordinate differences. This follows by summing the forward segments. The two choices in each window are independent. Thus the sum of the ranges of these terms is at most S. For the opposite starting rail the signs are all reversed. The two ranges in any one window sum to at least \(2L_{ij}\) by the triangle inequality, proving (2).

Repeatedly take a largest remaining inversion and delete all remaining rungs with R-coordinate in
\[
                         [a_i-L_{ij},a_j+L_{ij}].
\]
At most \(3L_{ij}+1\le4L_{ij}\) rungs are removed, by the R separation. Every surviving rung to the left has Q-coordinate strictly below \(b_j\), or it would have made a larger inversion with j. Every survivor to the right similarly has Q-coordinate strictly above \(b_i\). Thus the chosen windows are disjoint and in the same order on both rails, and they cost at most \(4S\) deleted rungs by (2). The remaining list has both orders strictly increasing, costing at most S. This proves (1).

## Private paths to marks

In a finite graph F with unit edges, mark any set D of vertices. For a simple s,t path P, define h(P) by a maximum family of vertex-disjoint paths from distinct **internal** sites of P to D, each meeting P just at its start. A singleton at a marked start is allowed. In particular targets in D must be distinct. Put
\[
        \theta=1/100,\qquad L(P)=|E(P)|+\theta h(P),
                     \qquad M=\max_P L(P).
\]
We will use extra permissions at selected terminal sites in [the application](narrow_power_service.md). There are no such permissions during the following cut.

Take two simple terminal paths R,Q with disjoint interiors. Write m for the **greatest** number of rungs between their interiors, disjoint except that Q ends may repeat. Then
\[
                         m\le6(2M-L(R)-L(Q)).                  \tag{3}
\]

Fix m such rungs. By vertex Menger there is a separator of size at most m between the two open rails in \(F-\{s,t\}\), allowing sites of the rails. Indeed any fully disjoint linkage trims to rungs, even when its paths have further rail visits. Take separately maximizing families for h(R) and h(Q), and discard the paths hitting this separator. At most m are lost from each family. The two surviving families are disjoint from each other, each avoiding the opposite rail, because none uses s,t.

For each surviving start put extra weight \(\theta/2\) on each of its two incident edges of its own rail. Thus the weighted rail lengths x,y satisfy
\[
                   x+y\ge L(R)+L(Q)-2\theta m.
\]
Use rung costs \(1-\theta\) times their lengths. Every switched path used in (1) has this weighted length at most M. Indeed the extra rail weights count at most \(\theta\) per visited start. At those starts the old access paths are mutually disjoint and still usable unless they meet an open rung. Every additional hit costs one rung vertex, so paying \(\theta\) per rung edge is sufficient. Each such switched route is simple since no two switches in it repeat a Q endpoint. This calculation also applies when a rung consists of one edge.

Now (1) with \(B=M\) gives \(m\le5(2M-L(R)-L(Q)+2\theta m)\), yielding (3).

## The cut

Suppose there are two internally disjoint terminal paths with nonempty interiors. Choose P,Q of maximum combined L subject to internal disjointness, with both interiors nonempty, writing \(x=L(P)\le y=L(Q)\). For this application assume there is no direct terminal edge in F. Delete the open interior of Q and retain the component U of P. In U keep D and **mark every site losing an incidence**. Let \(M'\) be the new maximum score, still using internal starts.

For every terminal path R of U its old score satisfies \(L(R)\le x\), by comparison with Q. The new h of R is at most the old value plus m as in (3) for R,Q. Indeed from the new family take those ending at new marks and append one edge to the deleted open Q. These form the required rungs, allowing coincident Q tips. The new score of R is therefore at most \(L(R)+6\theta(2M-L(R)-y)\), increasing in \(L(R)\). Thus
\[
 \begin{aligned}
 M' &\le x+6\theta(2M-x-y)\\
    &\le M-(1-12\theta)(M-x).
 \end{aligned}
\]
If the open interiors of P and Q are connected by even a single rung, then \(M-x\ge1/12\) by (3) for P,Q. In this case the score falls by at least \(1/20\), even after the new neighbors are charged. This conclusion does not require a bound on the **number** of new marks.

The drop is for a maximum terminal score. It does not control the marked neighborhoods of pieces disconnected from both terminals, and the maximizers before and after the cut need not agree.

The [finite checks](check_weighted_rail_cut.py) and [receipt](check_weighted_rail_cut.txt) cover 19,530 ordered endpoint lists, including 19,205 with repeated ends, with seeded rail and rung lengths. They also test (3) and the cut by exact vertex cuts in labelled graphs through order six with every internal mark pattern, and the two power-collision calculations in the follow-up notes. The controls do not test the whole recursive service proof or the limiting comparison.

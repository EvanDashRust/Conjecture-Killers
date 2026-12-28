# Effective regions with arbitrarily priced weak intervals

An explicit extraction lemma for **logical** graphs. It does not require a bound on slot prices, their ratios, or the order of a physical realization. It uses [the explicit bare extraction](closed_region_cutoff.md#finite-lemma) and the finite routing and arithmetic in [polynomial projections](polynomial_active.md). The proof makes the relevant expander step of [price fragmentation](price_fragmentation.md) quantitative. It avoids a numerical constant for balanced subdivisions by working inside a shallow **clique** and choosing an induced sample of its branch sites.

## Output

Fix integers \(s\ge128,\ \Delta\ge3\), and set
\[
 S=2s,\quad \theta=S^{-3},\quad
 T=\max\{2^{100},(1000S\Delta)^{100}\},\qquad K=2^T .
\]
Let J be nonempty, finite, simple, of maximum degree at most \(\Delta\). Mark at most \(\theta |J|\) sites. Unmarked sites have degree at least three. Every nonempty set avoiding the marks with at least three sites outside has at least three distinct outside neighbors. Give each edge unit price or a selected interval \([l,2l+1]\) of positive integers. Assume independent sums on every simple circuit miss every dyadic at least four.

Then there is a nonempty subgraph on \(m\le K\) sites with at most \(2m/s\) marked. It inherits the degree cap, full unmarked stars, the neighbor test and circuit avoidance with the output marks. Original marks on retained sites are marked, as are all sites missing any original incidence. The edges are original edges with unchanged data. In the bare alternative the subgraph need not be induced in J. Thus genuine real restorations, comparison below N, or any extra original price sets with independent avoidance are inherited when supplied. There is no use of a zero-price edge.

## From a minimal region to a central block

Set \(f(x)=x/(S\log_2(2x))\), \(g(x)=\theta x+f(x)\). Take an inclusion-minimal nonempty set W for which the number of sites in W marked or losing an incidence of J is at most \(g(n)\), with \(n=|W|\). Such sets exist by starting with J. Mark precisely these sites in \(J[W]\). If \(n\le K\), this works. Otherwise let \(L=\lceil\log_2(2n)\rceil\), so \(L\ge T,\ n\ge2^{L-2}\). In estimates below \(S,\Delta\le L^{1/100}\), \(8\log_2 L\le L^{1/8}\), and \(2^{L-5}>L^{5000}\). These inequalities follow at \(L=2^{100}\) and above for the logarithmic and exponential comparisons.

The [minimal region split](closed_region_cutoff.md#expansion-and-the-affected-pieces) at parameter S gives vertex expansion at least \(1/(100S(L+2))^2\), hence edge expansion at least
\(\rho=L^{-6}\). Edge expansion here and below bounds the number of crossing edges divided by the smaller shore size. In particular the graph is connected. Take a centroid of its incidence tree of vertices and blocks, with unit mass at vertices only. It cannot be a vertex. Otherwise every component off it has size at most \(n/2\) and expansion would imply \(\rho(n-1)\le\Delta\). Thus it is a block C. Each exterior component attached at a C site has just that attachment, and has order \(p\le n/2\), hence \(p\le\Delta/\rho\le L^7\). Call these the branches. C itself has edge expansion at least \(\rho\), by extending either shore by all its attached branches.

Put \(H=8\log_2 L\) and \(q=|C|\). If d marks of W lie in one branch then
\[
                     d\ge1,\qquad d+1>g(p).
\]
The first follows by testing its full stars against the original neighbor condition, and the second by adjoining its single attachment and using minimality of W. The function g is nondecreasing on positive integers. Hence
\[
                  d-\theta p\ \ge\ 1/2+p/(S^2H).
\]
For \(p\le S^2\) use \(1-1/S\). Otherwise \(f(p)>6\) by the value at \(S^2\), and \(\log_2(2p)\le H\). Split \(f(p)\) in half to pay the constant and order terms.

Write \(z_0\) for marks of W in C. Adding over branches gives
\[
 z_0+\tfrac12\#\{\text{branches}\}+(n-q)/(S^2H)
                            \le\theta q+f(n).
\]
Since \(f(n)\le 2n/(SL)\), this implies \(q\ge n/(2+2H/S)\ge n/L\), and in fact \(f(n)\le\theta q\) by \(4S^2(1+H/S)\le L\). Thus C is 2-connected, and after marking attachments the new mark count on C is at most \(4\theta q\).

If at most \(\theta q\) edges of C are selected, remove them and mark both ends. The bare graph has at most \(6\theta q\le q/s^3\) marks. All other stars still agree with J, so the neighbor condition persists. Its unit cycles miss dyadics. Apply [bare extraction](closed_region_cutoff.md#finite-lemma) at s, giving the stated output since \(\max(2^{70},s^4,\Delta)\le T\).

It remains to refute more than \(\theta q\) selected edges in C. The rest of the proof uses no mark or physical comparison.

## Short witnesses with controlled intersections

The following details give generous integer powers to specify every size comparison. On forbidding \(u\le q/L^{40}\) sites, there is an induced 2-connected subgraph \(C'\) of C avoiding them, with expansion at least \(\rho/4\) and at most \(L^{17}u\) sites omitted.

Indeed delete the sites, then repeatedly remove a nonempty shore of at most half the current size with edge boundary below \(\rho/4\) times its size. For the union Y of those later deletions its C boundary is at most \(\rho|Y|/4+\Delta u\). Thus \(|Y|\le2\Delta u/\rho\) while \(|Y|\le q/2\). A first crossing would still have \(|Y|\le q/2+2\Delta u/\rho\), contradicting expansion on its complement. The total loss so far is at most \(3L^7u\). In the survivor take a centroid block as above. Each exterior branch has order at most \(4\Delta/\rho\) and must have an edge to some lost site since C was 2-connected. There are at most \(3\Delta L^7u\) such branches. This proves the size claim, including nontriviality of the block. A block contains every edge on its vertices, and the same extension of shores proves expansion. In particular a selected edge remains, since \(\Delta L^{17}u<\theta q\).

In \(C'\) any two distinct edges have a common simple cycle of at most \(L^{22}\) edges. Subdivide just these two edges once each. This keeps 2-connectivity and expansion at least \(\rho/8\). For smaller shores of size at least four each side has at least half the smaller size in old sites, and for smaller cuts use connectivity. After deleting any one vertex, expansion is at least \(\rho/(16\Delta)\) by subtracting at most \(\Delta\) boundary edges on large cuts and using connectivity on small ones. Thus graph distances before or after the deletion are at most \(L^{10}\), by ball growth at factor at least \(1+1/(16L^8)\) up to half the order. Join the two subdivision sites and, for each internal vertex of the path, join them again avoiding it. The union has no separating vertex between the nonadjacent ends. Two internally disjoint paths in that union give the cycle after undoing the subdivisions.

For every selected edge use the edge itself as an allowed witness. For every other edge an allowed witness is a short cycle containing it and a selected edge. Iteratively forbid sites already used by \(L^{65}\) assigned witnesses, take the preceding \(C'\), and assign one witness in it to an edge there with none yet. Stop when no such edge remains there. There are at most \(\Delta q\) assignments, each on at most \(L^{22}\) vertices, so \(u\le q/L^{42}\) throughout by induction. In the final \(C'\) all edges have witnesses in **C**, each meeting at most \(L^{87}\) witnesses counting itself. These witnesses need not lie in the final block.

## A shallow clique with explicit parameters

Here is the separator alternative used in place of an implicit constant in [the usual shallow-minor theorem](https://arxiv.org/pdf/1504.04821#page=2). In the final block on \(b\ge q/2\) sites let
\[
                 h=L^{2000},\quad \epsilon=L^{-10},\quad r=L^{12}.
\]
There is a model of \(K_h\) by disjoint branch trees of radius at most r.

Maintain a discarded set D, a paid boundary F of size at most \(\epsilon|D|\), a family of pairwise adjacent disjoint trees and the unused set U, partitioning the block. No edge joins D to U. Initially everything is unused. Each tree has at most \(1+hr\) sites, so before success the trees together have size at most \(h(1+hr)<\epsilon b\).

* If a tree has no contact with U, discard that tree into D.
* Otherwise if there is a nonempty subset of U of at most half its size with fewer than \(\epsilon\) times its size in distinct neighbors in the rest of U, discard the subset into D and put those neighbors in F.
* Otherwise U is connected and has diameter at most r by vertex growth at factor \(1+\epsilon\) up to half its order. Join one unused contact of each old tree to one root in U by a breadth-first tree, keeping only the needed paths. With no old trees use a singleton. The new tree has radius at most r and the required order bound.

The steps continue with \(|D|< b/3\) unless successful. At a first crossing D would have size between \(b/3\) and \(2b/3\), since a discarded tree is tiny and a discarded shore costs at most half the unused sites. The edge boundary would be at most \(2\Delta\epsilon b<\rho b/12\), impossible. In particular U stays nonempty. At each step D grows or its size is unchanged and the tree count grows. This proves the model assertion.

## Routing the chosen subclique

Use one crossing edge and its already assigned witness for each pair of trees. With \(w=L^{22}\) set
\[
 M=4r+1+w,\quad k_0=161M,\quad b_1=200Mk_0,\quad
 a=100 b_1^2,\quad Q=\binom{a+2}{3},\quad v=Q+3\binom Q2 .
\]
Then \(M\le L^{23},\ k_0\le L^{24},\ b_1\le L^{48},\
a\le L^{97},\ Q\le L^{292},\ v\le L^{585}\).
Sample v of the h trees uniformly. Conditional on keeping a given pair, the chance of keeping any other tree touched by its witness is at most \(w(v-2)/(h-2)\). Likewise the chance of keeping a different pair whose witness intersects this one is at most \(L^{87}(v-2)/(h-2)\), since any different pair uses some additional tree. Summing over the \(\binom v2\) expected kept pairs gives a bound strictly less than one. Fix a sample avoiding both events.

This is exactly the prepared clique needed in [the polynomial projection proof](polynomial_active.md#a-large-balanced-system-with-changes-on-every-branch), with one crossing per pair before grouping. Retain Q trees and use three private intermediate trees for every pair, giving \(p=4\) projected steps per branch. The [witness replacement](activation_minor.md#the-projection-lemma) at an internal crossing supplies at least one selected edge on every branch. The sample ensures disjointness and prevents touching the other used trees. All lifted branches have at most Mp edges. The [costly-pair and crossing argument](polynomial_active.md#four-expensive-pairs-or-many-cheap-turns) now applies with these exact parameters. It uses the seven-interval exclusion on four expensive sites, then Ramsey's bound, sampling short turns, and consecutive lifted cycles crossing a dyadic. This contradicts the independent interval tests on C. No unknown balanced-subdivision coefficient enters K.

This proves the claimed extraction for all weak prices. No constant in the limiting-law theorem is used in this extraction.

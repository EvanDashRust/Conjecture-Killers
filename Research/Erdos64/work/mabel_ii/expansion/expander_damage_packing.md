# Packing the actual failures of geodesic bisection

2 January 2027 UTC. We charge the **number of separated centers** where a geodesic is far from another path. A large obstacle elsewhere can obstruct many bisections in a ball. Instead of charging the ball diameter on each use, choose many center passages simultaneously and close them with a minimum parity subgraph. The price of that subgraph is controlled by varying the common deletion radius.

## 1. Finite assertion

Use a finite simple connected graph X of order n with no dyadic cycle. Use [the one-scale hypothesis](metric_damage.md#1-a-finite-height-statement) at integer r, \(0<\mu\le1/2,\ 0<\epsilon\le\mu/10,\ r\ge100/\mu\), with failed-length allowance F. Namely at each X-geodesic window of r steps a success supplies all integer prices from \(\lceil(1+\epsilon)r\rceil\) through \(\lfloor(2+\mu)r\rfloor\) by simple paths with all open sites in both open X balls of radius r. The domain is the intersection of these balls with both poles restored. In any list with disjoint domains the summed lengths of failed windows are at most F.

Call a site x bad at L if some X geodesic through it has another simple path between its ends of distance at least L from x. An integer L satisfying
\[
                              L\ge C_\mu r^2\ln(2n)
\]
suffices. For **every** list of N bad sites at mutual X distances above \(4L\),
\[
                          \boxed{\qquad N L\ll_\mu F .\qquad}    \tag{1}
\]
Here N is a packing count, unrelated to the one-defect comparison. Neither the geodesics nor the alternate paths have to be disjoint, in the same block, or chosen consistently. In particular balls of radius \(4L\) about \(O_\mu(F/L)\) sites cover **all** bad sites.

## 2. Simultaneous parity requests at a positive fraction of the centers

For each indicated center choose the two arms along its witnessing geodesic up to distance L. Both exist since each geodesic end is on the alternative path. Remove the open X balls of radius L at all the centers. These are disjoint and no edge joins two of them. Let Y be the remaining graph. For ball i denote the two geodesic sites at distance L by \(u_i,v_i\). These are distinct, belong to Y and are not shared across tests.

Make a bipartite graph of the ball names and the components of Y, using adjacency in X. At each ball i distinguish two edge occurrences, the last steps of its two arms, going to the components of \(u_i,v_i\). Allow a parallel pair for this purpose when those components coincide. The two components can be connected without using ball i: go along the geodesic flanks and original alternative path, which avoid its open ball, and project that walk across the other balls.

Here is a sparsification retaining every one of these individual tests. Keep the N ball names and at most \(2N\) component names containing the indicated ends. On these names form a simple graph by retaining adjacencies and joining any two ball names which share a neighbor among omitted components. All individual bypasses still hold, by projection. Use [the two-forest certificate](short_connectivity_certificate.md#1-a-cheap-certificate) to preserve connectivity on the surviving names after any one name is removed, using at most \(6N\) edges. Lift each certificate edge through one representing component if needed. Taking the union and adding every distinguished edge gives at most \(14N\) edges of the original bipartite graph. Distinct lifts may overlap. They have introduced no further ball visit, so the two destinations of each i are still connected after deleting i.

In the resulting multigraph choose a uniform binary even subgraph. At every i the pattern consisting of just its two prescribed incidences is attained: join those two components by a simple path missing i or use the parallel pair. The probability of the pattern is at least \(2^{-d_i}\) with \(d_i\) the current degree, since all attainable incidence vectors at i occur equally often by translation. The sum of the ball degrees is at most \(14N\). Consequently there is one choice attaining this exact pattern at a set of \(l\ge 2^{-14}N\) balls, by convexity.

From now on retain only those l tests, indexed anew. In X outside their open balls there exists an edge set having odd degree exactly at their \(2l\) sites \(u_i,v_i\). To see this, remove the chosen ball names and their selected incidences. Realize the other selected incidences by actual edges. Within each other ball and each component of Y use ordinary walks to pair up the outstanding occurrences there, including the designated \(u_i,v_i\) at the missing incidences. The required local counts are even. Take all these edges modulo two. This proves the parity assertion. In particular **no restriction is imposed at the discarded balls** in the optimization below. This initial subgraph does not need a short or private realization and is not used to price a cycle.

## 3. One radius with little possible saving

Assume \(l\ge1\). Use integer parameters
\[
      b=100r,\qquad A=b\lceil10^6/\mu\rceil,\qquad
                          \delta=\mu/(10^9 A).
\]
Take \(L\ge100 A\ln(2n)/\delta\), sufficient for §1. For \(h\in[L/2,L]\) integral remove just the selected open h-balls and denote the induced remainder by \(Y_h\). Use the geodesic ends \(u_i(h),v_i(h)\) at distance h. Let \(F_h\) be an edge set of minimum cardinality in \(Y_h\) with odd sites precisely these \(2l\) names, a minimum T-join for that terminal set. Set
\[
                           M(h)=2lh+|F_h|.
\]
Here \(|F_h|\) counts edges. Feasibility at L was proved above. To pass to a smaller radius use the old solution with the terminal sites joined to their new positions along the arms, taking symmetric difference. Hence \(M(h)\) is nondecreasing. The minimum has no cycle, by deleting any cycle modulo two. Also \(M(h)\le 2n\) by acyclicity and the disjoint geodesic portions.

At some \(h\in[L/2+A,L]\) we have \(M(h-A)\ge(1-\delta)M(h)\). Otherwise descending from L by full steps of A makes the positive value fall below one by the lower bound on L. Fix this h and write \(J=F_h,\ M=M(h)\). A competing edge set in **\(Y_{h-A}\)** with the same odd set as J can save at most \(\delta M\) edges compared with J: add the \(2l\) stubs of length A by symmetric difference and use \(M(h-A)\). In particular one may make simultaneous replacements by arbitrary paths between the corresponding sites, charging every new length even when parts cancel.

Split the forest J at terminals and sites of degree at least three, ignoring isolated vertices. Its leaves are terminals, so there are at most \(4l\) segments. Each is a path between two break sites with its open sites of degree two. The segments are edge-disjoint. Add the l prescribed geodesic arcs \(P_i\) of length \(2h\), each from \(u_i(h)\) to \(v_i(h)\) through the respective center. Their open sites are in the removed balls, and different arcs are disjoint. The resulting physical graph H has M edges and every degree even. All segment and arc interiors have degree two in H.

## 4. Clearing conflicts between segments

On a segment of J consider a position x at least b steps from each end. Call it exposed to interference if a walk in X of length at most \(5r\) joins it to

* a position on that same segment at segment distance at least b,
* any site of another segment, or
* any site of a prescribed arc.

In the third case the arc point is within \(5r\) along that arc of one of its ends, since x is outside the open h-ball and distance from the center along either geodesic arm is exact. Thus every such x admits a connection of cost at most \(10r\) to a site on a segment of J, on its own segment only if the intervening segment distance is at least b. An endpoint used for this reduction is a terminal in J. Every such connection is inside \(Y_{h-A}\) by its length and starting site.

On each segment take a maximal set of exposed positions with mutual segment distance at least \(2b\), and choose one such connection per position. We bound their total.

**On the same segment.** For each selected connection to its own segment, take the segment interval between the two sites. The union has length at least b times the number a of these choices: the initial b steps from the selected positions toward their respective targets are disjoint in edges. Choose a uniform random subset of the a intervals. Their symmetric difference has expected length half their union, even with arbitrary overlaps. Toggle on J these portions and their corresponding short connections. This preserves the odd set. The added cost is at most \(10r\) per choice, so
\[
                        a(b-10r)/2\le\delta M .
\]

**Different segments.** Color the segments independently red or blue, keeping connections from red source to blue target. Make a multigraph on segments with these edges. For any even subset of its edges pair source positions in order on each red segment and pair target occurrences in order on each blue segment, including repetitions at a common point. Toggle all intervening portions on J together with the corresponding short connections. Pairing positions gives the required endpoint parity even at original shared break sites. The toggled segment portions are disjoint in edges since a segment plays only one role. Each red pair removes at least \(2b\) edges. Hence any such even subset of size a saves at least \((b-10r)a\). A uniform even subset includes each nonbridge edge with probability one half, by toggling a circuit containing that edge, valid also for parallel edges. Thus for this coloring at most \(2\delta M/(b-10r)\) edges are nonbridges and at most \(4l\) are bridges. Each original directed connection survives with probability \(1/4\).

Consequently the total number of selected positions in both counts is at most
\[
                            16l+10\delta M/(b-10r) .
\]
Every exposed position is within \(2b\) steps of these along its own segment. These covers are for physical interference, not estimates on vertex degrees.

## 5. Paying for a whole even subgraph by its individual cycles

Divide each J segment into full blocks of A steps, dropping a shorter remainder. If a block is not an X geodesic, its ends have a strictly shorter path. That path is in \(Y_{h-A}\), so all such replacements can be made together in the parity test. Their old edge sets are disjoint, hence at least one edge is saved per replaced block. At most \(\delta M\) blocks fail.

On the remaining blocks omit \(2b\) steps at each end and take consecutive full r-windows, dropping a shorter remainder. Discard every window meeting an exposed site. On each \(P_i\) take r-windows the same way after omitting \(2b\) steps at both ends. If E is the total uncovered length before price tests, we have
\[
  E\le 4lA+\delta MA+5b M/A+
                    5b(16l+10\delta M/(b-10r))+5bl .
\]
Indeed at most \(5b\) edges of windows can be lost per selected position of §4 by the \(2b\)-neighborhood and the two window overhangs. Our constants and \(M\ge l L\) give \(E\le\mu M/100\).

The windows on any one geodesic block or arc are compatible. An open change can reach both of its poles in fewer than r steps, so meets no other retained position outside its window on that same geodesic. Two open changes there cannot meet by the extreme pole distance. Across distinct blocks or arcs the closed domains are disjoint. For different blocks or a block and an arc, a shared point connects poles in at most \(2r\) steps, forbidden by §4 and the margins of size \(2b\) on each block. Between arcs use the original center separation. For the same reasons each changed window misses all other retained graph sites away from its own portion, including portions dropped from the price tests. In detail a J site outside the block on its own segment is at least \(2b\) steps away along it; an arc window pole is more than r steps inside the appropriate removed ball, separated from the entire J.

Alternating the windows within each geodesic gives two classes with disjoint domains even after restoring endpoints, so failed windows cost at most \(2F\) in total. Decompose H into edge-disjoint **simple cycles**. Each retained window occurs in full on one of these cycles since its internal sites have degree two in H. Apply the successful price intervals on each cycle separately, with the other portions fixed. Each variable window contributes an upper endpoint minus twice lower of at least \(\mu r/2\), including rounding. A nonnegative total on any one cycle would give a true simple dyadic cycle. Adding the individual inequalities gives
\[
                     (\mu/2)(M-E-2F)\ \le\ E+2F .
\]
Thus \(M\ll_\mu F\). Since \(M\ge lL\) and \(l\ge2^{-14}N\), this proves (1).

## 6. Physical scale

In a physical 2-connected dyadic-free graph of order \(n\le2N_0\) with z below degree three and strict numerical comparison below \(N_0\), use [the aggregate inputs](metric_damage.md#4-application-to-damage). For any fixed positive c one may use \(r=\lceil n^{c/4}\rceil\) and \(L=\lceil n^c\rceil\) for large n, with \(F=O_c(1+z)\). On the [quantitative branch](restart_rate.md#6-the-single-test-scale) the corresponding choice is \(L=\lceil\exp(C\ln^{3/4}(3n))\rceil\), increasing C to absorb the square and the logarithm. The resulting packing bound is used in [the damage-sensitive gap](expander_damage_gap.md). It permits many encounters within the same exceptional neighborhood and is not a pointwise bisection bound independent of z.

[Finite controls](expander_damage_check.py) and [receipt](expander_damage_check.txt) test simultaneous feasibility, parity savings and the integer budgets.

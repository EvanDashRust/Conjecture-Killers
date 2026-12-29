# Pass 436 — Exact severe-event test and price charges without raw intervals

29 December 2026 UTC. Mabel's new pinned [V circumference theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/56afde914b62957be67b1075c38fa07d5a24b612/Research/Erdos64/work/astra63/v_circumference.md) and [no-raw price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/56afde914b62957be67b1075c38fa07d5a24b612/Research/Erdos64/work/astra63/no_raw_prices.md) directly address the two barriers in Passes 432–433. The V-prefix now has a written absolute circumference bound, and genuine prices have a separate quasipolynomial bound even without V or W. These are new cited written inputs, not end-to-end independently certified. Below we give the exact first-severe-event grammar and then use the unconditional price input to obtain two new comparison charges **without** a raw interval hypothesis. They do not themselves extend absolute circumference to the unrestricted class.

## 1. Exact first severe event, without stopping at the earlier weak failure

Use the same one-defect order minimum \(N\) and ordinary two-port bodies. Put \(E(A)=\max(u-2l)\) on actual contained integer intervals in a raw menu \(A\). Let \(F_V\) be the minimum order of any genuine ordinary body with \(E(A)\le0\), without restriction to order below \(N\). A nonexistent minimum is infinity. The admitted class of Mabel's V theorem is precisely
\[
                      n<N,\qquad n\le F_V .
\]
The raw W-failures of excess one or two no longer count as departures. This matters because [Pass 432's serial argument](Pass-432-Addendum.md) proves that if every block at an actual bivalent minimum has \(E\ge1\), its independent intervals after the real closing shift have excess at least minus one, forcing a dyadic.

For a fixed logical circumference threshold \(s\ge3\), apply the [unrestricted fixed-data setup of Pass 433](Pass-433.md), using its older bounded-skeleton or [raw saturation](Pass-433-Addendum.md) front end. This supplies a finite bound J on the maxima of all admissible small child menus, regardless of W/V, and regional skeleton bound \(B'\) for the first departure. Real children per slot are at most
\[
                  Q=\left\lfloor (J(J+1)+B'-3)/2\right\rfloor .
\]
The proof of this bound needs only the unit step, full three-edge extrema margin and a reserve of J bounded menus, not raw W. No numerical cutoff is reported here. The no-raw quasipolynomial price theorem also suffices for termination of Pass 433's raw-menu saturation instead of the older bounded-physical-order theorem: if \(N=\infty\), every reconstructed small body is admissible, so at this fixed s only finitely many exact raw menus exist under the no-raw price bound. Each stored order is a positive integer which can only improve finitely often for each such menu. If \(N<\infty\), the independent dovetailed one-defect search eventually finds a witness (or saturation finishes first). Thus neither this price constant nor a bounded-body order cap need be explicitly evaluated to obtain the small-menu alphabet.

Keep a second small catalogue restricted to V-passing roots **all of whose proper descendants also pass V**. The earlier raw grammar permits its exact finite generation: only V-passing child records may be used, but every candidate output is tested before deciding whether to use it further. Use the raw maximum cap and physical order/license of Passes 432–433, or saturate raw menus with the necessary unit and margin tests. In the latter implementation, explicitly cap every small-root output at J using the unconditional small catalogue's completeness on admissible bodies; the selected V-catalogue stores the minimum-order reconstruction among V-passing small trees. A sibling raw failure output in the small generator is also capped at J. There are finitely many menus under that cap, and every improvement of a given represented order is a strict decrease of a positive integer. No unrestricted physical-order test on a newly reconstructed row is needed. A restricted minimum-order representative need not coincide with the unrestricted one. Exact menu replacement preserves V and the small flag. A parallel root cannot occur in this restricted grammar: each nonbare V-child string gives slot excess at least minus one (q raw excess units minus at most q+1 joins), so the two alternatives give a cycle interval of excess at least minus two. If one is bare its excess is minus one also. Simplicity ensures the cycle starts at least at length three.

Let f be the smallest order of a V-failing small root generated from this restricted alphabet (check the output even when it fails V). Let c be the smallest order of a raw first departure of the threshold generated with those child records, with the root V requirement and root price cap both removed. Let k be the smallest genuine simple 3-connected cubic dyadic-free graph through \(B'\). Use infinity for empty lists.

Exactly as in [Pass 432](Pass-432.md#3-exact-decision-at-each-threshold-without-testing-n-or-f-by-census), **an admitted first departure exists if and only if**
\[
                     c<\infty,\qquad c<k,\qquad c\le f .
\tag{1}
\]
All output records are physically real. To see the nontrivial direction, if the minimum raw departure in (1) were not admitted, take the first event of \(N,F_V\), ties to \(N\). If \(F_V<N\) and \(F_V<c\), its least severe failure is admitted: either it contains an earlier first crossing (contradicting minimal c), or it is small throughout (contradicting f). If \(N\le F_V\) and \(N\le c\), every genuine block of a bivalent minimum is smaller and passes V. The serial argument excludes this branch. Otherwise the minimum is 3-connected cubic and the same regional bound gives \(k\le N\). A contradiction in each case. Conversely every admitted first departure is represented with no larger order, while \(N\le k\) and \(F_V\le f\) for actual raw witnesses.

The new V circumference theorem guarantees that the threshold loop eventually has a failing row of (1), unless a witness has already been found. At that stopping round we have the exact identity
\[
                           \min(N,F_V)=\min(k,f).
\tag{2}
\]
Indeed if the left hand side were strictly smaller, the first-event cases just used show that the corresponding cubic minimum or admitted small severe failure is represented on the right. The reverse inequality follows from physical realizability. If both sentinels are infinite there is no one-defect witness. If \(k\le f\) is finite the cubic witness is a minimum. If \(f<k\), the exact first severe failure lies below \(N\), with \(N>f=F_V\). The complete set of its possible menus can be stored at order f: every actual V-failing body of that order has a minimum-order reconstruction from the grammar not exceeding f, hence exactly f. Store more than the first numerical menu; a mild W failure is no longer an obstruction here. Test each physical reconstruction under the direct one-defect closure. If \(A+2\) misses all dyadics, the added bivalent yields \(N=F_V+1\) and the unrestricted minimum is at most \(2F_V+1\). Otherwise the severe-event branch remains a finite, exact obstruction list and is not a counterexample.

The threshold procedure is therefore *terminating to these three outcomes* under the V theorem, but it is not a guaranteed full decision procedure for \(\#64\). No actual round has been evaluated. In especially the \(f<k\) case one still needs either a witness or a new structural theorem eliminating these severe spectra and their actual uses. The unconditional Pass 433 saturation remains a different proof-or-departure procedure.

## 2. A price charge with only true minima on omitted terms

We next dispense with V in one portion of the large-rim machinery. Use any genuine opening below N. A slot menu \(A_e\) has extrema \(d_e,p_e\) and [uniform ordinary margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/56afde914b62957be67b1075c38fa07d5a24b612/Research/Erdos64/work/astra63/route_trim.md#price-sums-charged-to-an-actual-interval-test)
\[
                    p_e-2d_e\ge\gamma p_e-(1+\gamma)
\]
for some fixed \(\gamma>0\), including the actual joining charges and bare terms. No weak interval is assumed here. Use the [explicit endpoint loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/56afde914b62957be67b1075c38fa07d5a24b612/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss)
\[
               E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil)
\]
for complete independent real slot menus of maximum at most H. This loss lemma only needs the actual signed-count bound and unit change, not V (the *next* section of that source does use weak intervals on omitted terms).

On one genuine simple logical circuit \(C\) of \(j\) edges choose any \(I\subseteq\{e:p_e\le H\}\). Use the full interval of the selected sum after endpoint loss. On every omitted slot choose its **actual minimum** \(d_e\). The resulting interval is real, has minimum at least three, and hence must have excess at most minus three. The selected hull yields
\[
             \gamma\sum_{e\in I}p_e
                 \le (1+\gamma)|I|+\sum_{e\notin I}d_e+2E(H)-3 .
\tag{3}
\]
The use of \(2E(H)\) is safe regardless of the distribution between the two endpoint losses. This inequality is weaker than the V trim precisely by the omitted-minimum bill.

Let \(\mathcal P=\max_e p_e\), \(L_* = 1+\lceil\log_2(2\mathcal P+1)\rceil\), and \(D(C)=\sum_C d_e\). As in the original shell summation put \(A_0=(1+\gamma)j+D(C)\); (3) on the shell \((U,2U]\) bounds the count there by \(O_\gamma(A_0/U+L_*)\). Starting with \(J=\max(1,\lfloor A_0/L_*\rfloor)\), sum over the price shells:
\[
 \#\{p_e>J\}=O_\gamma(L_*^2),\qquad
 \sum_{\{p_e\le J\}}p_e=O_\gamma(A_0).
\tag{4}
\]
For \(J=1\) the latter sum is at most j; for \(J>\mathcal P\) use the loss at \(\mathcal P\). Otherwise \(J\ell(J)=O(A_0)\). Removing the largest \(O_\gamma(L_*^2)\) terms suffices. By Mabel's no-raw pricing \(L_*=O(\log_2^4(2M))\), where M is the ambient maximum logical circumference. Thus the new trim has \(O(\log^8(2M))\) exceptions and remaining true maximum bill \(O_\gamma(j+D(C))\), **without V**. In particular a rim of minimum bill \(O(M\log^a(2M))\) (fixed a) still has affordable trimmed rail bill \(O(M\log^a(2M))\). The scale hierarchies in the previous crossing arguments dominate these fixed logarithmic losses. The open issue is forcing such a rim or otherwise paying \(D(C)\); no assertion that arbitrary rims have that minimum bill is made.

A separate unconditional concentration check is obtained by taking \(I=C,H=\mathcal P\):
\[
             \sum_C p_e\le O_\gamma(j+\mathcal P\log(2\mathcal P)).
\tag{5}
\]
So a circuit with true bill much greater than its logical length must have a slot of maximum at least a constant times that bill divided by its logarithm. This is not the stronger trim independent of the low price bill.

## 3. A no-raw expensive-path projection lemma

There is a useful consequence of the same endpoint loss that avoids even the omitted-minimum bill in (3). Take a bank of genuine paths between h distinct labels (or between rail intervals called bins). Assume the path supports are private with respect to all other paths and labels. In a bin version, the two visits to any chosen bin of a projected simple cycle can be joined by a **fixed genuine physical rail segment**; the selected bin segments and the path supports are disjoint in that cycle. Use at most \(B_d\) physical edges for each such fixed turn. In the label version \(B_d=0\). Every path has at most b real logical slots. Its maximum price is the sum of their maxima. Focus on a dyadic class
\[
                  D\le \text{maximum path price}<2D .
\]
For every unordered pair of labels or bins with at least one such path, retain just one, giving a simple projected graph. No requirement on multiplicities in the original family is made.

On a simple projected circuit of r edges use every full path-slot menu in the endpoint-loss calculation, with cap \(H=2D\); each individual slot maximum is bounded by its path maximum. Fixed rail turns have no menu variation and total length at most \(rB_d\), which subtracts at most that in excess. Its actual simple physical interval therefore gives
\[
              \gamma rD \le (1+\gamma)br+rB_d+2E(2D)-3 .
\tag{6}
\]
For \(D\ge 2((1+\gamma)b+B_d)/\gamma\), all projected simple circuit lengths are \(O_\gamma(\log(2D))\). Taking a longest path endpoint in any subgraph (a neighbor farthest along that path closes a circuit of at least its degree plus one, unless degree at most one), the projection has at most \(O_\gamma(h\log(2D))\) edges. Summing over dyadic classes of true path maxima gives \(O_\gamma(h\log^2(2\mathcal P_*))\) distinct pairs, where \(\mathcal P_*\) bounds path maxima. By no-raw price (or by M times a slot cap for simple logical paths), this is \(O_\gamma(h\log^8(2M))\).

This is a substitute for the expensive-light-pair projection in a case where the whole path is expensive compared with the actual bin bill. It does **not** require an available interval on the omitted turns, their weighted sum, or the individual paths. It also does not treat cheap paths, the multiplicity of heavy bin pairs, or the task of obtaining low-bill bin rails in the first place.

## 4. No-raw reflection with shared labels, for genuinely dense large access menus

The new Mabel proof gives a separate quantitative [three-reflection assertion](https://github.com/EvanDashRust/Conjecture-Killers/blob/56afde914b62957be67b1075c38fa07d5a24b612/Research/Erdos64/work/astra63/no_raw_prices.md#4-local-quantitative-three-reflections). We now adapt it to distinct **physical label paths**, rather than treating a dyadic price across two different labels as an actual forbidden cycle.

Let real rail paths of total integer length R be disjoint (or use just one). They miss a set of h actual labels, which are distinct original vertices, with \(h<N\). At distinct rail sites take genuine available arm menus \(A_i\) consisting of actual path lengths from the site to a label, with no other label or rail visit internally. The terminating label may vary with the available price. All open arm supports are private across records off the label set. We only need to realize one arm price per record. For a common dyadic class p take
\[
           p\le b_i=\max A_i<2p,\qquad
           |A_i|\ge b_i/2-\epsilon p,\qquad
           \epsilon=2^{-c\sqrt{\log_2 p}},
\]
with \(c>0\) a fixed constant as in Mabel's reflection estimate. Such density is licensed for genuine complete high-price slot menus in the range of the cited no-raw density theorem, and for its explicitly allowed short translations; it is not asserted for an arbitrary selected subset of a large menu. Assume actual tested opening prices are at most \(4p+R\) (automatic from these menus and rails).

Split each rail into disjoint integer windows of at most p edges, using half-open assignment of tips so separate windows have disjoint site intervals. Write W for their number. Within each window a hit interval has two record tips \(i<j\) with some real arm choices satisfying
\[
                      a_i+a_j+(x_j-x_i)=2^d\ge4 .
\]
If the chosen labels coincide this is already a genuine dyadic cycle. Otherwise it is a real simple path between two distinct labels. A family of vertex-disjoint closed hit intervals, including endpoints, gives mutually private label paths outside the labels. At any fixed power price their projection is simple, since parallel paths give a real dyadic at twice that price. The projected graph at this one price is dyadic-free (every dyadic circuit would multiply to a real dyadic), of order at most \(h<N\). Thus it is 2-degenerate. Over all power prices, the family has at most
\[
               K=2h(1+\lceil\log_2(4p+R)\rceil)
\tag{7}
\]
members. This is a charge on one selected actual path per interval; overlapping intervals are not claimed independent.

For each window take a maximum vertex-disjoint family of closed integer hit intervals, and use the usual interval stabbing points from the earliest-right-end greedy algorithm. Their total number over all windows is at most K by (7). Delete these points as start sites and split all windows at them. Remaining subwindows contain **no hit interval within themselves**, since any such would have missed all stabbing points. Each has coordinate diameter at most p. The cited three-reflection estimate, now with no tested dyadic available, gives \(O(p\epsilon^{1/6})\) surviving sites per subwindow. Summing,
\[
             \#\text{records in the class}
                     =O\!\left((W+K)p\epsilon^{1/6}+K\right).
\tag{8}
\]
For a single rail \(W=O(1+R/p)\); for many rails add the number of rails. No assumption is made that a matching of overlapping interval tips itself projects to private label paths. The interval stabbing is what licenses the count. This can remove expensive private arms in the genuine near-half regime if the bill and label count make the right side small. Its threshold and the \(h p\)-dependent term do not yet give the V signed-arm theorem at all the required scales.

## Scope

(1)–(2) incorporate Mabel's new stronger input into the exact finite grammar and sharpen what an exceptional output would mean. (3)–(8) independently extend a price-charge, a projection exclusion and a reflection payment to appropriate no-raw comparisons. The cheap-low-bill rim, support supply, and actual small-price arm/strand transfers are **not** obtained from these lemmas alone. In particular the V absolute-circumference proof still requires smaller V when supplying its successful folds. No unrestricted finite ceiling is reported. The controls check the shell, margin, pair-projection and interval-stabbing identities; they do not execute the terminal grammar or certify the earlier limiting results.

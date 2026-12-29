# Pass 433 — A circumference departure test without the W hypothesis

2026-12-29 UTC. **Written finite reduction conditional on the previously stated bounded-skeleton and regional theorems.** Pass 432 identifies the first event under the stronger W comparison. Here we remove that comparison entirely from the *finite test at a fixed circumference threshold*. This uses the older [bounded-skeleton physical-order theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/general_pole_bound.md), which allows parallel nodes and arbitrary true terminal spectra, rather than Mabel's new price theorem restricted to the W-prefix class. An empty departure round would settle the unrestricted problem, with no possibility of returning merely a benign W failure. Whether such a round exists under \(N=\infty\) is not established. No round has been evaluated.

## 1. Small logical circumference bounds the logical order without W

Use the actual enlarged minimum \(N\) (one bivalent allowed). An admissible body is a real dyadic-free simple 2-connected graph of order strictly below \(N\), with exactly two bivalent terminals and all others full. Use the [physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/general_pole_geometry.md) into marker-opened rigid atoms and parallel nodes, including series lists, real joins, and private interiors. The logical circumference of a dipole is two. Never count the artificial marker as a real edge.

Fix integer \(s\ge3\); call an occurrence small when its own opened circumference is below \(s\). Suppose all occurrences of a body are small.

Let \(G=R-st\) be a real opened rigid skeleton. It is 2-connected, simple, with degree at least three off its two ports. It is 2-degenerate: restoring the complete real slots of a nonempty logical subgraph of minimum degree at least three would be a smaller actual one-defect witness. This step uses the order bound of the original physical body, not dyadic avoidance in the unweighted skeleton.

For any nonempty set \(S\) containing the two ports, the number of components of \(G-S\) is at most \(2|S|\). To see this, retain all components with their contacts to \(S\), omit edges internal to \(S\), and use 2-degeneracy. Each still-retained outside vertex has full degree. A vertex of degree at most two therefore lies in the current \(S\). Remove it and all components meeting it, at most two. Remaining outside components still have their complete neighborhoods, because any component meeting a removed \(S\)-site was removed with it. Repeat until all \(S\)-sites are removed. No original outside component misses \(S\), by connectivity.

A depth-first forest of \(G-\{s_0,t_0\}\) (the actual ports) has depth at most \(L+1\), where \(L=(s-1)^2\). Indeed the elementary 2-connected path bound used in [exceptional prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/exceptional_price_bound.md#a-low-realization-on-every-slot) gives at most \(L\) edges on any simple logical path. After taking all preceding depth levels into \(S\), there is at most one next-level root per remaining component, as edges in an undirected DFS forest do not join incomparable vertices. Thus each level at most triples \(|S|\). Consequently
\[
                 |V(G)|\le B_0(s):=2\cdot3^{(s-1)^2+1}.
\]
A parallel node already has order two. This is the logical analogue of the earlier DFS price-to-order proof, but no W license was used.

Invoke the earlier bounded-skeleton theorem at this fixed \(B_0(s)\). It returns a computable physical-order bound \(J=J_{B_0(s)}\ge4\) for all admissible bodies of this kind. Its own finite height search, using the exact one-defect comparison through each tested physical order, is conditional on the cited interval/surplus inputs. Should it discover a one-defect graph, return this as a counterexample instead. One can also explicitly test for a witness through \(J\) before using the alphabet. If none occurs, \(J<N\). Every small body then has actual raw terminal maximum \(\le J-1\). This is a consequence of bounding actual physical order, not an interval assumption.

## 2. Fixed regional data for the next opening — arbitrary menus

Use the cited [three-edge extremal margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/full_third.md) and [unit pair](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/unit_passage.md) on each child below \(N\): if \(d_i,b_i\) are its raw extrema, \(b_i-2d_i\ge3\), and its menu contains \(\{a_i,a_i+1\}\).

At a first departure of \(s\), every proper occurrence is small but the root circumference is at least \(s\). Its immediate children are among those just bounded by \(J\). In a slot of \(q\ge J\) children reserve \(J\) unit pairs. The resulting interval has width \(J\), and excess at least \(2J-J^2\) (each pair starts at \(a_i\le b_i-1\), with \(b_i\le J\)). Append each remaining menu at both its extrema. The two translates overlap or abut because its span is \(\le J-1\). This preserves a full interval and contributes its complete extreme margin \(\ge3\). Then add all actual unit joins, at most \(q+1\), counting an identification as zero. The slot contains a true interval with excess at least
\[
                         2q-J(J+1)-1.
\tag{3}
\]
Its maximum \(p\) is at most \(qJ+q+1\le q(J+2)\). If \(q\ge q_0:=J(J+1)+1\), (3) gives excess at least \(q\), and for fewer children \(p\le q_0(J+2)\). Therefore choose the following fixed **rational** regional data, without knowing the departure root:
\[
 J_* = q_0(J+2),\qquad \delta_*=\frac1{J+2},\qquad
 \Lambda=J_*(1+1/\delta_*).
\]
A bare edge costs one. All other actual slots pass the regional hypothesis at these data. In particular no W or V requirement is present on any specimen.

Run the fixed-data [regional certificate search](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/regional_rounds.md) to get \(B'=\max(4,60z^5)\), using the cited partial-graph theorem and forward extraction. This bounds the logical order of every such departure root. It also bounds the actual one-defect minimum in the no-bivalent branch: the usual tie-break makes that minimum 3-connected cubic, and deleting one vertex gives the below-\(N\) all-bare region with three marks. The regional input is unevaluated, not a claim of a small \(B'\).

There is a tighter arity bound than summing the maximum slot prices. On any actual logical circuit of \(j\le B'\) edges, let \(k\) count **all** child bodies on it. If \(k\ge J\), apply the same reserve calculation across this circuit, with at most \(k+j\) fixed unit joins including bare edges. The resulting genuine interval has excess at least
\[
                        2k-J(J+1)-j .
\]
Its lower endpoint is at least three, so excess \(\ge-2\) would give a dyadic. Thus \(2k\le J(J+1)+j-3\). If \(k<J\), use the smaller direct bound. Since each slot lies on a circuit, every slot of a first departure has at most
\[
                   Q=\left\lfloor\frac{J(J+1)+B'-3}{2}\right\rfloor
\tag{4}
\]
children. For \(J,B'\ge4\) this also dominates \(J-1\).

This yields a finite one-layer search without the \([l,2l+3]\) slack on children; neither the weak-width argument nor absolute-price proof for W failures is invoked here.

## 3. Exact small menu catalogue and raw departure sentinel

Obtain the exact alphabet of all **small** admissible bodies through \(J\), with a minimum-order reconstruction at each entire raw path menu. One option is to use the bounded-skeleton height enumeration already done, retaining the circumference flag. Alternatively after its order bound and the comparison through \(J\) are available, perform a menu grammar at ascending raw maximum \(\le J-1\), keeping only reconstructions of order \(\le J\). This is the Pass 432 minimum-menu construction, but:

* include rigid templates up to \(B_0(s)\) with opened circumference \(<s\), and the two real alternatives of a parallel opening; demand proper bivalent outer ports;
* include every genuine terminal menu, even severe failures; no W or V filter;
* use the explicit real joins and child order sum minus number of identifications, and the full independent real circuit sum tests;
* every child raw maximum is strictly smaller than its parent's (a rigid terminal route through the child slot has another positive edge; a parallel nonbare branch has both external unit leads). The child count is bounded by \(J\) on any slot of such a root. Thus the menu loops are finite.

The minimum-order compression and recovery of the rigid skeleton flag are as in [Pass 432](Pass-432.md#2-the-raw-menu-grammar). The parallel case is also preserved: the two separate real alternatives meet only at the two ports, with at most one direct unit edge, and both ends of a nonbare alternative use an ordinary lead. The decomposition into its nonbridge blocks is exact. The parallel root is recognized by a direct terminal edge or disconnected open interior. Replacing a child preserves all true menu sums on external circuits, never increases order, and does not change the small flag of its recorded decomposition. The raw menu, not its hull or a chosen interval, is the record key. Every row is reconstructable and every actual small admissible body has a representative at no greater order.

Enumerate a single further **rigid** layer, with order at most \(B'\) and opened circumference at least \(s\), using the small alphabet and bound (4). No raw root-price cap is imposed. Require exact degree incidences, simplicity, 2-connectivity and actual dyadic avoidance. Let \(C\) be the minimum physical order among its reconstructions, or \(+\infty\) if there is none.

Genuine admissible first departures are all represented, hence any such body's order is \(\ge C\). A raw reconstruction at order C might not be licensed, because the regional theorem was used to bound the original admissible candidate, not to certify the larger reconstructed class. The next step resolves precisely this issue without enumerating every graph through the raw departure order.

## 4. A second sentinel is a true one-defect witness, not an interval failure

Compute \(K=\lceil(J(J+1)-1)/2\rceil\). Enumerate all rings of \(1\le k<K\) bodies drawn independently, with repetitions allowed, from the complete small menu alphabet. Use either all ordinary joins except the two edges through the fresh defect, or exactly one identification at an internal join between blocks (for \(k=1\) only the two edges are allowed). This includes every actual minimal reassembly with its tie-break. The set of cycle lengths through the fresh vertex is exactly \(c+\sum A_i\), \(c=k+1-f\), where \(f=0\) or \(1\) counts the identifications. All other cycles are within the bodies. If that set misses dyadics, the construction is a genuine one-defect witness, order \(1+\sum n_i-f\). Reconstruct and independently verify any positive row. No synthetic menu is allowed.

The cutoff \(K\) is valid because for \(k\ge K\ge J\) the \(J\)-pair reserve and full-extrema argument gives a circuit interval of excess at least \(2k-J(J+1)-1\ge-2\); the lower endpoint is \(\ge3\), contradiction. This is the all-bounded case of the [serial test in Pass 432](Pass-432-Addendum.md), irrespective of W or V.

Also enumerate all simple 3-connected cubic graphs through \(B'\) and check actual dyadic avoidance. Let \(D\) be the minimum order among all these real one-defect witnesses, or \(+\infty\) if there is none. If \(D<\infty\), independently verify the witness and, if necessary, identify the two defect vertices in disjoint copies to obtain an unrestricted counterexample.

**Comparison lemma.** If \(N\le C\) with finite \(N\), then \(D=N\). Indeed no body of order below \(N\) can contain a first departure: such an occurrence would have a represented order at least \(C\), while it lies at order \(<N\le C\). Consequently every block of the actual one-defect minimum after deleting its defect is small throughout its decomposition, and its exact menu has a representative in the small alphabet of no greater order. Substituting those representatives preserves every real circuit prohibition and yields a one-defect graph of order at most \(N\), which must be exactly \(N\). Its number of blocks is \(<K\). In the no-bivalent branch the minimum is 3-connected cubic of order \(\le B'\) by the regional argument. Either way \(D\le N\). Conversely any finite \(D\) is an actual witness so \(N\le D\).

It follows that the fixed round has only the following substantive outcomes.

* \(D<\infty\): an actual counterexample, regardless of \(C\).
* \(C<\infty,D=\infty\): the raw departure is genuinely below \(N\), by the comparison lemma, and is a minimum-order admissible first departure. The round returns that physical body and its exact menu. Increase \(s\) or attack this class; do not report a counterexample.
* \(C=D=\infty\): no admissible departure exists, so every admissible body's opened circumferences are below \(s\); the comparison lemma excludes any finite \(N\). This is a **proof certificate for the unrestricted conjecture**, relative to the cited bounded-skeleton, detour, and regional inputs.

In particular the selection is exact if \(C< D\) and \(C\) is finite (the raw departure is admissible), or \(D\le C\) with \(D\) finite (the counterexample is minimum in the one-defect class).

Unlike Pass 432, the first exceptional W or V menu does not halt the procedure. It is just another raw record in the small alphabet. No stronger interval property is demanded of a body from which the actual counterexample might be built.

## 5. Meaning and limits

Each round terminates conditional on the earlier bounded-skeleton and regional finite procedures, which have not been evaluated. Increasing \(s\) therefore eventually gives a counterexample if \(N<\infty\): at \(s>N\) every body below \(N\) is small, and the ring or cubic sentinel captures the actual minimum. If \(N=\infty\) and all admissible bodies have a uniform opened-circumference cap, some round is empty and certifies the conjecture. If \(N=\infty\) and there are admissible bodies of unbounded opened circumference, every threshold has a genuine departure and this method alone need not stop. That is the remaining structural question, instead of an arbitrary W exception. The new Mabel absolute circumference synthesis supplies the large-rim bound only for its full smaller-body W comparison class, not this larger class. No inference that all rounds terminate at an empty threshold is made.

The same construction works with a threshold on the **number of logical skeleton sites**, using that threshold itself in place of \(B_0(s)\). The circumference form above is aligned with the upper-vise campaign; it isolates the precise task for lifting the new large-rim proof to all actual ordinary bodies.

A future evaluated \(C=\infty\) alone already gives a finite unconditional ceiling \(N\le\max(B',1+(K-1)J)\) if a counterexample exists, with the unrestricted minimum at most twice this minus one by the wedge. Evaluation of \(D\) then distinguishes proof from counterexample. By contrast a W-prefix empty round only bounds the first of the two unrelated events.

## 6. Independent finite controls

The accompanying `Pass433DepartureControl.js` checks the reserve/arity inequalities, exact ring cutoffs, and synthetic minimum-order sentinel decisions, as well as the 2-degenerate component charge and DFS root accounting on finite graph fixtures. These do not evaluate \(J,B',C,D\), or certify the upstream limiting theorems. The regional search and full graph-level formal proof remain outstanding.

# A circuit maximum from its minimum scale up to one logical factor

29 December 2026 UTC. In any [genuine ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition) of order below the one-defect minimum N, put
\[
 M=\max(3,\max_C|C|),\qquad K=\max(3,\max_C\sum_{e\in C}d_e),
          \qquad R=\max_C\sum_{e\in C}p_e .
\]
The sum uses the true minimum or maximum of each whole slot. C runs over logical circuits in all opened atoms, including the two-branch circuit at a dipole. The marker is omitted. There is an absolute C such that
\[
                        R\le C K M\log^C(2K).                 \tag{1}
\]
No V or W test, bound on the number of children in a slot, or bound on skeleton degrees is used.

The issue for this estimate is the possible cost of interruptions between plain steps. On short sections of a maximizing chain we can count the **whole maximum** of every small sibling together, using a single interval loss. We then split the chain only at expensive advances. Using the short-section bound separately after those extra splits would lose a factor of the price cutoff.

## 1. Two cutoffs in the maximizing forest

Use [the charged ordinary margin and the details of the maximizing expansion](unrestricted_reserve.md) with constant \(0<\gamma\le1\). All proper raw gaps are at most K by switching at true minima. Every proper raw occurrence has an actual return of cost at most K, disjoint from its interior and compatible with all its terminal prices. To see this take a logical circuit through the slot in its immediate parent, and use minima on everything else in this circuit, including the two flanks. Any maximizing route in any opening has at most KM actual units by [the route estimate](local_minimum_prices.md#starting-coefficient). This uses true minimum weights on the whole route, even when the number of raw children on a single slot is large.

We may use \(R=O(K^{13})\) by [the earlier polynomial bound](polynomial_minimum_prices.md), and assume \(K\to\infty\) in a contrary sequence. Put \(L=\lceil\log_2(2K)\rceil\). Choose
\[
  F=\lceil C_1 KM L^{C_1}\rceil,\qquad
  H=F L^{10},\qquad G=H L^6,\qquad D=G L^6 ,
\]
with \(C_1\) large enough that the [local density estimate](local_minimum_prices.md#2-half-density-with-loss-of-order-km-up-to-logarithms) gives \(2|A|\ge\max A-F\) on every slot menu A. We show \(R=O(DL)\). Suppose instead that \(R/(DL)\to\infty\).

Take a logical circuit attaining R and unpack it into actual units and raw terms. At most K units are paid initially. Expand recursively every raw term of maximum above D, always using its maximizing logical route and retaining every raw child on that route. Call these expanded nodes heavy. Let U count all actual units now exposed, including the initial ones. Remaining terms have maxima at most D, of sum \(R-U\).

Then \(U=\Omega(R)\). Indeed the [explicit interval loss](route_trim.md#an-explicit-interval-loss) on the remaining terms costs at most \(O(DL)=o(R)\) in excess. Each raw term contributes maximum minus twice minimum at least \(\gamma\) times its maximum. An interval of cycle lengths has negative excess, giving
\[
                  \gamma(R-U)-U\le O(DL).
\]
All these substitutions are independent through the selected route tree.

There are at most \(R/D\) leaves in the heavy forest by their disjoint maximizing contributions. Thus the numbers of roots, branching nodes and children of branching nodes are \(O(R/D)\), where branching counts only heavy children. The leaves and branching nodes contribute \(O(KMR/D)\) units. The other nodes form \(O(R/D)\) chains of steps from a heavy parent to its unique heavy child. With p denoting an actual raw maximum, write
\[
                \Delta=p_{\rm parent}-p_{\rm child}
                     =u+\sum_{\rm siblings} p_i
\]
on a step. The u units and all these sibling raw terms are on the chosen route. Each advance is positive, and the sum of advances on all these chains is at most R by cancellation.

Partition each chain greedily into sections of summed advance at most \(\gamma D/10\), setting any single larger step apart. This makes \(O_\gamma(R/D)\) sections and single larger steps in total, since each consecutive pair of parts on one chain has combined advance above the cutoff. The single larger steps contribute \(O_\gamma(KMR/D)\) units. Work first on the remaining sections, **before** making any other cuts.

## 2. Three tests on one whole section

Every section begins at a proper raw node and ends with a heavy child of maximum above D. If an actual interval of advances of width at least K is offered through this section, keep the return at the top and use the last child's entire menu. All translates overlap or touch by its gap bound. The interval of cycles has excess at least
\[
                       \gamma D-K-\gamma D/10>0,
\]
impossible. Here a chosen advance, even on a changed intermediate route, never costs more than its maximizing difference \(\Delta\), since it is compatible with the maximum of the continuing child. Three consequences follow.

* There are fewer than K sibling terms in all. Otherwise use a unit pair independently in K of them. Likewise there are fewer than K variable unary steps in the sense of [the maximizing classification](unrestricted_reserve.md#2-what-the-maximizing-choices-buy). At each of these one external unit change preserving the child is possible. This second test may use other routes than the first.
* Apart from plain and thin steps the total u is \(O(KM)\). Indeed there are fewer than \(2K\) such steps from the preceding counts. At a step with k siblings at most \(2(k+1)\) actual units are on nonbare slots and there are at most \(k+2\) bare sections. In these bare portions there are fewer than K complete disjoint windows of \(J=\lceil C_2 M\rceil\) edges in all, or use the [bare-window argument](unrestricted_reserve.md#long-bare-sections) as in [the logical-length version](local_minimum_prices.md#starting-coefficient). Each window permits an outside replacement offering consecutive lengths while retaining every selected raw child. Windows are on the original maximizing routes, independently at all the steps involved. A parallel step has no long bare portion.
* All siblings of maxima at most G have their maxima summing to \(O(G L)\). Indeed on this one list the explicit interval loss is \(O(G L)\), all other advance costs being fixed along the section. The summed diameter is at least half the summed maximum by the ordinary margin. A larger sum than claimed would give an advance interval of width at least K.

The last test does not ask at what prices consecutive pairs in the siblings occur. It also does not ask for any change to a bare window while making the summed choices.

## 3. Thin steps and the second cuts

On the sections the thin steps have bounded advance and a bounded connector by [the thin case](polynomial_minimum_prices.md#1-finding-the-chain). For a section of total advance m, [the clock estimate (5)](no_raw_prices.md#the-clock-for-selected-positions) applied only at these steps bounds their count by
\[
                         O(m2^{-c\sqrt{\log(2m)}})
\]
with absolute \(c>0\). To be precise, at every other step we can just fix the maximizing advance. The cycles between two selected thin steps use the respective inner and outer caps, the two-track changes at any intervening thin steps, and the fixed substitutions elsewhere. No connector estimate at the intervening steps is required. Sections with \(m<\sqrt D\) cost \(O(R/\sqrt D)\) steps in total, while in the others \(\log(2m)\gtrsim L\). Thus summed thin advance is \(o(R/L^a)\) for each fixed a.

Now remove every step of advance above G, breaking the sections into at most \(O(R/G)\) nonempty chains. Removed steps number at most \(R/G\), with units at most \(KMR/G\). On the remaining chains call each nonplain step an interruption. Their **total** advances, still at the original maxima, satisfy
\[
               B_{\rm tot}\le O((KM+GL)R/D)+o(R/L^3)
                              =o(R/L^2) .                       \tag{2}
\]
Indeed all siblings there are small enough for the last test in Section 2, which was paid only once per original section. We have removed only \(o(R)\) units in all the earlier cuts and branching steps. As each plain step costs two units, the total number of remaining plain steps is \(\Omega(R)\).

## 4. The remaining opposing branches

On each resulting chain use positions given by successive cumulative maximizing advances. They are distinct integers of total span, summed over the chains, at most R. At the plain steps, the actual opposing menus \(A_i\) satisfy the pair test
\[
                         A_i+A_j+x_j-x_i
                    \quad\hbox{avoids every dyadic}\quad(i<j)
\]
by nested substitution on the physical steps. Their maxima are at most R. The sums of the numbers of integer sites in the position windows are \(O(R)\). Hence by [localized reflections (1)](local_minimum_prices.md#1-a-finite-test-for-arbitrary-sets) the number b of plain sites with opposing maximum above H satisfies
\[
             b=O\left((R/G)(L^2+F L^4)
                           + R\log(2F)/F+R F L^3/H\right)
                  =o(R/L^2).
\]
This count used only a fixed reference. We may now choose other actual movements on the **same** chains.

Mark those b sites unserved. At every remaining plain site its opposing branch supplies either one, or an even power and an odd price of one more than a power, all at most H. At each interruption take a pair of advances of difference one or two by [the physical step comparison](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Both prices are at most its original advance. All intervening advances are independent in every plain pair test. Thus [interrupted alignment](interrupted_alignment.md#1-data-and-conclusion) bounds the total number of plain sites by
\[
                   O(L^2(H R/G+B_{\rm tot}+b))=o(R),
\]
contradicting Section 3. This proves (1).

## What an unbounded ratio K/M would still need

On a sequence with \(K/M\to\infty\) apply [the signed-deficit theorem](signed_gap_descent.md#4-what-a-superlinear-minimum-would-require). There the raw upper bound \(P_*\) may now be taken as R and the number of selected terms on a single circuit is \(O(L^2)\). Some proper raw term on that circuit has
\[
              d\gtrsim K/L^2,\qquad
              p/d=O(ML^{C+2}),\qquad s\le-\gamma d/48000
\]
for the best genuine interval excess s, increasing C in (1) if needed. Indeed the sum of the selected d is \(\Omega(K)\), and \(p\le R\). Thus it would suffice to control losses relative to d at ratios growing only at the indicated rate. This does not establish that control or an upper bound on M.

The proof is written with the dependencies linked above. The [finite checks](check_section_prices.py) and [receipt](check_section_prices.txt) separately test the two partitions, the unit and sibling accounting, and the independent reserve on small arrays. They do not check the graph comparison hypotheses or the limiting argument.

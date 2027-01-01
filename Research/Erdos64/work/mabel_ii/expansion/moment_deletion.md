# Beyond the square-root loss after arbitrary vertex deletions

1 January 2027 UTC. Use the [local path budget at a folded vertex](moment_apex.md). We modify [the near-square signed-distance proof](../../astra63/near_square_signed.md) by two changes. Cuts of bounded path capacity replace averaging of sphere sizes. The actual increments for a route to a deleted label are obtained from the path budgets of its separate rungs. The original vertex count may be too large for the previous argument at both steps.

## 1. The estimate

Take a finite simple dyadic-free graph G with \(n\le2N\), where N is the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), infinity allowed. Delete any set Y of h sites. Use one prescribed pair of distinct vertices in each of m distinct connected components of \(G-Y\), measuring distance \(d_i\) and the largest signed interval excess
\[
             E_i=\max\{b-2a:[a,b]_{\mathbb Z}
                     \text{ consists of true simple path lengths at this pair}\}
\]
there. There is no upper bound on degrees in Y. Let z be the number of sites in these components with degree below three **in G**. Fix \(0<\tau\le1/10,\ t=1+\tau\), and set
\[
      V=\mathcal W(G-Y),\quad r=1+h+m,\qquad
      \epsilon=\tau^2/10^5,\qquad \beta=1/2+\epsilon .
\]
Here \(\mathcal W\) is the largest sum of t-th powers of orders of disjoint paths, including singletons, as in [the local test](moment_apex.md#1-the-budget). We may use any larger V. Then
\[
             \boxed{\displaystyle
              \sum_i(c d_i-E_i)_+\le
                    C_\tau\{z+V^{1-\beta}r^\beta\}.}            \tag{1}
\]
Here c is an absolute positive constant, and \(C_\tau\) is unevaluated. Neither simultaneous traversal through a common deleted site nor distinctness of the labels is assumed.

At either actual minimum of order n one can take \(V=C n\) for a fixed \(\tau>0\). In a 2-connected minimum [all-scale paths](../../astra63/all_scale_paths.md#1-the-result) gives for k nonempty disjoint paths of at least L vertices
\[
                  k L\ll n(k/n)^\delta ,
\]
because there is at most one low site, \(n/N\le2\), and \(k\ge1\). Thus \(k\ll n L^{-1/(1-\delta)}\). Summing at dyadic L gives the stated moment for \(1+\tau<1/(1-\delta)\). At a cutvertex split into the [two true lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex). At most one of the paths visits the common site, and its two portions can each be counted in its lobe at a constant factor by convexity. The same budget holds in any subgraph of the minimum using its **host** order. This step does not use the cycle-space moment, so the support application is acyclic in its dependencies.

## 2. Bins with sparse cuts

It suffices to prove that \(\sum E_i\ge c_1 D\) eventually along any sequence with
\[
                D=\sum d_i,\quad X=V/r,\qquad
                z+V X^{-\beta}=o(D).                            \tag{2}
\]
For if (1) failed with \(0<c<c_1\), restrict to the positive-loss components. Their number and low count do not increase. Use \(E_i\ge-d_i\) to get (2) for these smaller lists, retaining the same V. This would contradict the displayed conclusion. Condition (2) implies \(X\to\infty\), since \(D\le V\).

Put
\[
 \begin{gathered}
     H=\lceil X^{1/2-2\epsilon}\rceil,\qquad
     R=\lceil H^{1-\tau/8}\rceil,\qquad M=\lfloor H^\epsilon\rfloor,\qquad
     L=\log_2(4+H),\\
     \eta=\epsilon/20,\qquad \xi=10\epsilon .
 \end{gathered}
\]
We have \(R=o(H)\) and
\[
             V/R^t=o(D),\qquad V/H^{1+\xi}=o(D),\qquad
                       r M L^{1000}=o(D/H).                     \tag{3}
\]
Indeed \((1/2-2\epsilon)(1-\tau/8)t>\beta\), \((1/2-2\epsilon)(1+\xi)>\beta\) and \((1/2-2\epsilon)(1+\epsilon)<1-\beta\).

Fix a shortest path in each specified component. Divide it into consecutive H-edge bins with a final shorter remainder left fixed. At a full bin keep the central path \(J=[2R,H-2R]\), and let \(I=[3R,H-3R]\). Off the **entire** path take the neighborhood of I reached in \(\lfloor R/2\rfloor\) steps, avoiding the path after the first site. These off-path neighborhoods for different bins are disjoint by geodesicity. Any neighbor on the path of a site in such a neighborhood lies on J. All measurements here are after Y is deleted.

Between I and the outermost off-path layer use a minimum vertex cut allowing deletion of starts and ends, using just the sites of I and the neighborhood with no edges inside I. By Menger the sum of the cut sizes is \(O(V/R^t)=o(D)\). Indeed the associated disjoint paths all have at least \(\lfloor R/2\rfloor\) edges. Allow the empty outer layer. In each bin take the graph K induced by J, the off-path vertices reached from surviving starts after cutting, and their or the surviving starts' off-path cut neighbors. K is connected and has exact terminal distance \(a=H-4R\) at the two ends of J. Every surviving start and every noncut off-path site included retains all its neighbors outside Y. Mark the two path margins, all cut vertices used and all originally low sites retained. This costs \(O(z+DR/H+V/R^t)=o(D)\) marks altogether. Distinct K are disjoint. In particular their \(\mathcal W\) budgets sum to at most V.

Discard bins whose budget exceeds \((H/2)^{2+\xi}\), costing \(o(D/H)\) bins by (3). The same cost permits insisting on \(o(H)\) marks per remaining bin with uniform tolerance tending slowly to zero. Restore all edges from K to Y by using one temporary folded site per bin, and demand order strictly below N even including that site. Only \(O(1)\) bins can fail the order demand, since the unfurled K are vertex-disjoint and \(n\le2N\). Along (2) the order tends to infinity. A failed simplicity or dyadic test after folding gives a real path between **distinct** original Y sites, of power price at most \(H^{2+\xi}+1\), including price two for a duplicate. These paths are private off Y. At each common power they project to a simple dyadic-free graph by doubling and lifting. Its order \(h\le r=o(D/H)<N\) permits at most \(2h\) edges by degeneracy. This costs \(O(h L)=o(D/H)\) failed folds. When Y is empty one may use isolated dummy sites for the local test.

For every surviving bin the terminal maximum b and the budget satisfy
\[
             H/2\le a\le b\le (H/2)^{(2+\xi)/t}<H^2,\qquad
                        \mathcal W(K)\le a^{2+\xi}.
\]
In particular the [moment apex lemma](moment_apex.md#2-spread-gcd-and-actual-cardinality) gives spread \(b-a\ge c_0 b\) and difference gcd \(1\le g<2000\). The actual order of a bin is allowed to be larger than \(H^2\).

## 3. Why the ordered pricing argument still applies

We detail the substitutions into [the ordered aggregate calculation, §§3–5](../../astra63/near_square_signed.md#3-sparse-bins-yield-real-openings). They are numerical once the individual access hypotheses and degree guards are verified. All logarithmic factors stated below are asymptotic with fixed \(\tau\).

Call a surviving bin sparse when \(|3A-A|-1\le b^{1-\eta}\) for the actual menu A in K. This equals the signed count using its savings. By [the end-access transfer](moment_apex.md#4-keeping-the-actual-correction-range), sparse bins satisfy all three requirements of [the original access theorem](../../astra63/apex_end_banks.md#1-data-and-conclusions) with the same \(\eta\). The logarithms of the test orders remain comparable to L, within the factor permitted there. In particular all arm prices at those accesses are at most b. A traversal is physical in K. An arm unrolls to a specific original edge to Y. The extra changes for an end access use no through choice at that end.

If a fixed fraction of all \(D/H\) bins were sparse, keep one orientation, one common dyadic class \(B\le b<2B\), one dyadic span scale S and the common gcd and station residue as in the ordered calculation. There are \(O(L^2)\) joint classes, leaving at least \(D/(HL^3)\) starts. In blocks of M consecutive full bins on each geodesic, at least order \(D/(HM L^3)\) blocks have at least \(M/L^4\) such starts, by (3). Use the maximum traversals in all selected bins and the old geodesic elsewhere. The actual start positions are spaced by at least B, within range \(4BM\), since \(H\le2B\) and gaps in a selected bin outside J cost \(4R=o(B)\). Retain a common residue of position plus left access. The two access costs are at most \(4B\). Since \(H^{\epsilon/2}\le M\le H^3\), [the grid join](../../astra63/apex_grid_join.md#1-ordered-setup) applies with unchanged parameters.

The grid test gives one genuine dyadic opening per such block, using the earlier suffix access, true intervening choices and a later prefix access. These form a simple path between two original labels unless the labels agree, in which case we have a forbidden simple cycle. No interior point is a label, and different blocks have disjoint open supports. All prices are \(O(M H^2)\), since even the **maximum through prices** are at most \(H^2\). The power projection on Y allows \(O(hL)\) such openings, contradicting (3). Therefore only \(o(D/H)\) bins are sparse.

## 4. Nonsparse bins

We use [the nonsparse interpolation and spacing argument](../../astra63/near_square_signed.md#4-the-bins-of-greater-signed-cardinality). Its interpolation depends on \(b\le H^2\), spread at least \(c_0 b\), bounded g and \(|3A-A|-1>b^{1-\eta}\), all verified above. In a common dyadic maximum class B and modulus g the positive sums from the minima cover all multiples of g between errors \(O(BJ_0)\) from their extrema, \(J_0=H^{3\eta}\). Thus \(q_0=\lceil H^{4\eta}\rceil\) terms suffice for a positive fraction of the full diameter.

There is one more volume use in qualifying an arm. At unmarked internal bivalents of the through core keep the actual private decorations to the folded site, as in §2 of [the local lemma](moment_apex.md). This time omit decorations whose **maximum through price** exceeds H, marking their bases. Their number is at most
\[
                O(\mathcal W(K)/H^t)=O(H^{1+\xi-\tau})=o(H).
\]
No order cutoff on a decoration is taken. The [bounded-modulus service](../../astra63/damaged_gcd_service.md#setting) still has just \(o(H)\) exceptions. If a decorated bivalent remains it gives a station with the required recurring residue, since the distance is \(\sim H\). The [same shortening in one residue](../../astra63/residue_prefix.md#a-through-network) keeps the prefix price at most \(4gb\) before its final decoration, which now costs at most H. Thus the access cost is \(O(b)\) as required. Otherwise the bare through core has \(o(H)\) internal bivalents, so \(g=1,\ b-2a\ge\lambda b\) for an absolute \(\lambda>0\) by [unit variation](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and [the damaged margin](../../astra63/damaged_margin.md).

For precision, in the case with stations group positive-density starts at common modulus and residues in their original coordinates, spaced by H. At each dyadic B, groups of \(q_0\) successive such starts on one geodesic either span more than \(\theta q_0 B\) or have a common attainable dyadic by interpolation between their first and last accesses. Here \(\theta>0\) is small and fixed after the bounded list of moduli. A fixed B has at most \(D/(\theta q_0 B)\) long groups and at most \(2h\) of the latter groups by the common-power projection. Including remainders, summing over \(B\ge K_1 H\) costs \(O(r q_0 L+D/(K_1 H))\) starts. If station bins had positive density, a fixed sufficiently large \(K_1\) therefore leaves positive density with \(b\le2K_1 H\). On M-bin blocks with positive density of these starts the cited spacing proof gives a dyadic opening, because \(H J_0=o(MH)\), the fixed endpoint error is \(O_{K_1}(H)\), and the increments have a fixed positive slope across a positive fraction of intermediate bins. Original coordinate spacing is exactly H. As before this contradicts \(O(hL)\) openings. Thus all but \(o(D/H)\) bins are unarmed and nonsparse.

In each component separately sum the menus of the latter bins in common B classes containing at least \(q_0\) terms. Interpolation at \(g=1\) and \(J_0=o(q_0)\) give a signed excess at least \((\lambda/2)\sum b\) in each such class. Smaller classes cost \(O(m q_0 H L)=o(D)\) original geodesic distance. The discarded bins, the final remainders, and the omitted margins cost \(o(D)\) in total. Every substitution between the indicated ends stays in its own K and meets the unchanged route just at the two ends. Adding intervals and fixing all other edges gives \(\sum E_i\ge c_1D\) for an absolute \(c_1>0\), as required.

This deduction relies on the earlier written matching, narrow-decoration, grid and aggregate proofs. Its scope includes the actual graph minimum and every deletion in that graph. It does not require distinct low-incidence labels or a maximum-degree bound. No numerical value for the available ambient \(\tau\) is claimed.

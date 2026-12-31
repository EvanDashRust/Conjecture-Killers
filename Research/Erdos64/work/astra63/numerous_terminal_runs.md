# Almost linearly many locations for each fixed terminal run at polynomial order

31 December 2026 UTC. This combines [the fixed-run theorem](terminal_runs.md), the maximizing descent used for [adjacent prices](adjacent_prices.md), [ordinary two-track counts](ordinary_two_tracks.md), and [the power spacing bound](polynomial_power_spacing.md). The additional observation is that a loss in the relative number of run locations descends to many disjoint opposing caps with only logarithmic deterioration. This argument applies to a specified parity.

## 1. Statement

For \(m\ge1\), \(r=0,1\) and a finite price menu A put
\[
       f_r(A)=|\{x:x\equiv r\bmod2,\ x,x+2,\dots,x+2m\in A\}|.
\]
Use \(f_r\) for this m. Let A be the whole terminal menu of a genuine ordinary raw body (two bivalent poles, every other site full, 2-connected) or a nonbare ordinary chain with its actual unit joins and exterior leads. Work in a simple dyadic-free physical graph strictly below the one-defect order N. Put \(p=\max A\). If m,D are fixed and the physical order of this piece is at most \(p^D\), then for each parity
\[
                            f_r(A)\ \ge p^{1-o(1)}.              \tag{1}
\]
The little-oh statement means a bound \(p^{1-\epsilon}\) at sufficiently large p for every fixed \(\epsilon>0\). We do not assume identical first and last edges across the runs, or that choices at different locations coexist.

Choose a fixed J so a raw of maximum at least J contains a run of either parity, by [terminal runs](terminal_runs.md). This is possible by its physical order lower bound. Take \(J\ge4\). A nonbare chain of maximum at least \(J'=100(m+1)J\) also has both runs. If it has no raw of that maximum threshold J, sufficiently many of its independent small raws provide a run by unit pairs.

For such a chain of maximum p, either \(f_r(A)\ge c_m p\) for both parities or a single raw of maximum at least \(p/2\) supplies a translate of its entire menu, with all other terms of total maximum \(O_m(1)\). Constants may depend on J too. If two raws have maximum at least J, fix a run of either parity on the smaller. The sum of the others has \(\Omega(p)\) distinct values by [linear counting](linear_terminal_unbounded.md), independent sumset addition and the unit pairs at small prices. Here and below the number of unit edges is at most one more than the number of raws, so the price in raws is a fixed fraction of p. Every distinct other sum yields a translated run of requested parity, with multiplicity at most two for any start, since we fixed just two runs. If there are at least \(2m+1\) small raws, instead use just that many to give runs of both parities by their unit pairs. The rest pays \(\Omega(p)\) for p large. These arguments give the assertion after reducing the constant at bounded p.

## 2. The last raw of a large-child descent

On a raw X of maximum \(\ge J\), descend to a raw of maximum \(\ge J\) on a maximizing traversal whenever possible. Stop at the first Y with no such choice. Write B for its terminal menu, \(b=\max B\). For either parity s we claim
\[
                               b\le C_m f_s(B).                   \tag{2}
\]
In particular our stopping rule ensures \(f_s(B)\ge1\). We detail the case of off-route large slots because a maximizing route may contain many bare steps and a few small children.

Any slot of Y with only small raws has maximum \(O_m(f_s(B))\). In fact a large such slot supplies \(\Omega_m(p_{\rm slot})\) runs of each parity by Section 1, and all its choices translate into B by any route through it. Bounded slots are automatic. This proves (2) at a parallel opening since the maximizing alternative uses only small raws. At a rigid opening, if every slot has maximum below \(J'\), [marked slot loss](marked_slot_loss.md) bounds the logical order by a constant at this fixed cutoff and with only the two marker ends damaged. Thus b is bounded too.

Otherwise choose a slot g containing a large raw, if one exists, and if none exists choose any g of maximum at least \(J'\). In either case g supplies both runs. Write e for the incoming marker, V for the two-track movement totals outside g and \(t=\max V\). Every such movement extends by either chosen run of g, so
\[
                           |V|\le 2 f_s(B),\qquad t=O_m(f_s(B)).
\]
For compatible nonbare directions use [ordinary two tracks](ordinary_two_tracks.md#1-statement). For the possible one incompatible nonbare h use the [three-edge decomposition and shore count](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). In detail every movement takes one turn in each nonsingleton shore and a trivial turn at a singleton. A shore has at most three sites losing degree and is a genuine connected expanded graph, so its prescribed maximum is at most a constant times its ordinary cardinality plus an absolute constant. These turns are independent and their maxima sum to t. This reasoning about V does not require g itself to be on the maximizing traversal.

Every incompatible h has maximum \(O_m(f_s(B))\). If g and h both had a large raw, the three-edge cut with e would force every terminal traversal to use exactly one of these slots. This contradicts the stopping rule, since on a maximizing traversal the raw constituents of the used slot are traversed at their true maxima. Thus h has only small raws or is bare.

Remove the whole slot g keeping both poles to form F, with e unavailable as always. Every physical cycle in F has length \(O_m(f_s(B))\). For disjoint e,g the [two-track circumference theorem](two_track_circumference.md) applies to the actual maxima on logical cycles, even if an incompatible h is present. A cycle entirely in one slot is at most twice that slot maximum. Compatible slots cost at most t, and we bounded the incompatible one above. For marks meeting at u, the only remaining incident slot there has maximum \(O_m(f_s(B))\), as it is the other edge at the trivalent marker port. Removing that slot and u leaves the expansion of the 2-connected skeleton minus u, with maximum through length t between the other two mark ends. Its cycles have length at most \(2t\), and the removed slot can only contribute internal cycles.

If a maximizing traversal uses g, g must have only small raws and \(b\le t+p_g\) gives (2). Otherwise F is connected, with at most four possible low sites and maximum b between the original ports. [Linear omission](linear_omission.md#1-statement) gives a full integer interval of excess at least \(cb-O_m(f_s(B))\). Its width is at most \(2f_s(B)+2m+2\), since it is inside B. This proves (2).

## 3. Payment by opposed caps

Return to a raw of large maximum p and write \(f=f_r(A)\). Fix at the last Y one run for either parity. Every different sum of all advance menus gives a different translated run start of the requested parity, up to multiplicity two. Thus the sum of their excess cardinalities is at most \(2f\). The nonplain advances have total maximum \(O(f)\) by [ordinary movements](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). Also b is \(O_m(f)\) by (2) with the parity selected by any fixed choice of advances. With n plain steps this gives
\[
                                p=2n+O_m(f).
\]
A plain step takes one raw with two exterior leads, paying two. Its opposite cap \(B_i\) admits a power \(Q_i\), including the possible direct unit, by [the genuine branch comparison](adjacent_prices.md#1-a-half-density-estimate-paid-by-adjacent-prices). With \(x_i\) the sum of previous maximum advances, we have
\[
  x_i+B_i\subseteq A,\qquad
         Q_i+Q_j+x_j-x_i\ \text{is not dyadic for }i<j .          \tag{3}
\]
On an uninterrupted stretch of plain steps, \(x_j-x_i\) is twice their index distance. Thus any run of consecutive plain steps having only caps of maximum below \(J'\) has bounded length, by [power spacing](polynomial_power_spacing.md) with no holes at a fixed dyadic ceiling. Nonplain steps can separate only \(O(f)\) runs.

If \(f=o(p)\), at least \(c_m p\) indices have cap maxima at least \(J'\). Group these indices by a doubling range \(Q\le\max B_i<2Q\) containing \(\Omega_m(p/\log p)\) of them. Put \(r_i=r-x_i\bmod 2\). Then
\[
                \sum_{i\ {\rm in\ range}} f_{r_i}(B_i)\le(2Q+1) f .
\]
Every contributing start translates into the original list by (3), and at most \(2Q+1\) ranges starting at distinct \(x_i\) can contain a given translated start. Therefore at least a fixed fraction of this class have
\[
                   \frac{f_{r_i}(B_i)}{\max B_i}
                                 \le C_m\,\frac{f\log(2p)}p .    \tag{4}
\]
Each of these cap counts is at least one. If the right side tends to zero, Section 1 supplies one dominant raw per such cap. Its menu translates into the cap, so with the corresponding transported parity its own ratio is bounded by twice the right side. The opposite caps have disjoint physical interiors in the original descent: after a cap is omitted, the continuation travels inside the chosen raw in the opposite parallel branch. Its outside leads even separate its poles from those of the omitted cap. No sum of these cap menus was used.

## 4. The order test

Suppose \(f/p<p^{-\epsilon}\) along a sequence, with fixed \(\epsilon>0\). For a chain first make the reduction in Section 1, which costs at most a factor two in this ratio. Root the branching in Section 3 at the resulting raw. For any fixed depth k, at every level the transported ratio is bounded by
\[
                           (C_m\log(2p))^{k+1}p^{-\epsilon},
\]
with p the original scale. The chosen raw has both runs and hence count at least one. Its maximum is consequently at least \(p^{\epsilon-o(1)}\) and the number of new disjoint children at least \(p^{\epsilon-o(1)}\). A fixed depth above \(2(D+1)/\epsilon\) contradicts the polynomial order of the root by disjointness. This proves (1). The proof uses polynomial order only in this last count. A genuine first-order weight or probability measure on the raw supports is not required.

## 5. Stronger conclusion: a positive fraction for each parity

The preceding doubling-class calculation can be bypassed at polynomial order. This yields
\[
                    \boxed{\, f_r(A)\ge c_{m,D}\,p\,}              \tag{5}
\]
for each fixed m,D and sufficiently large p, with \(c_{m,D}>0\). In fact there is a power-independent absolute threshold argument for each fixed m: if \(f_r(A)=o(p)\), the volume must exceed every polynomial in p. The power of the graph order may still enter the lower density.

To see this, follow exactly the maximizing descent from Section 2. Suppose \(f_r(A)=o(p)\). Use the first part of Section 3 to see that the last body and the total of nonplain advances have maxima \(o(p)\). Now **at any position after \(2m\) nonplain advances**, their movement menus already supply a progression of m steps of size two. Each nonplain advance has a change of one or two by [the nonplain step theorem](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). If u of the \(2m\) changes have size one, group these into \(\lfloor u/2\rfloor\) pairs and keep the individual size-two changes. This supplies at least m steps, each realized independently. Fix any unused options and use the indicated progression. Its starting shift is now fixed. The **entire downstream raw menu** adds to it. By [linear parity counts](linear_raw_parity.md#1-theorem) the downstream body, if of maximum at least \(p/2\), supplies \(\Omega(p)\) different prices of the parity making the total start have parity r. These give different counted runs, a contradiction.

Hence until the maximum first falls below \(p/2\) there were only \(O_m(1)\) nonplain advances, including the possible last crossing step. These steps cost \(o(p)\) in total. We have an uninterrupted run of \(n\gtrsim_m p\) plain steps. At least \(c_m p\) of its opposed caps have maximum at least \(c_m p\), with a fixed positive \(c_m\). Indeed at each position the cap is a direct unit or offers a power at least four obtained from the two real leads. Mark as holes the caps of maximum above \(n/1000\). The rest meet [the mixed aligned counting lemma](mixed_aligned.md#counting-lemma) with a dyadic cap strictly above \(n/1000\) and at most \(2n/1000\) eventually. Its unit-and-even-power case gives at least a positive multiple of n holes. There is no price-two case for a two-lead plain cap.

Every selected high cap inherits its transported parity count at most \(f_r(A)\), by (3). Section 1 therefore gives a dominant raw with maximum \(\gtrsim_m p\), again with transported count \(o(p)\). These are disjoint actual occurrences. At any fixed depth each descendant maximum is at least a fixed positive fraction of the original p, so each still has count little-oh of its own maximum and branches into \(\Omega_m(p)\) children, allowing the constant to depend on the fixed depth. Thus physical order exceeds \(p^D\) by proceeding past D levels. This proves (5). The proof by denial is uniform in the two possible choices of parity and uses no assumption about the density on an initial subinterval of a single cap.

[The arithmetic control](check_linear_power_spacing.py) and [its receipt](check_linear_power_spacing.txt) test translated run counts and multiplicities. The asymptotic descent and physical comparisons are written arguments.

## 6. A uniform order penalty

One can retain the constants in Section 5. For fixed m there exist \(C_m,c_m>0\) such that at all sufficiently large p and physical order V,
\[
                     f_r(A)\ \ge\
             c_m p\exp\big(-C_m\log V/\log p\big).
\]
Indeed on a raw there are fixed \(a,\theta>0\) and a size threshold such that \(f_r(A)<a p\) supplies at least \(\theta p\) disjoint raw children of maximum at least \(\theta p\), each with the transported count at most \(f_r(A)\). All assertions leading to this were absolute once m was fixed. Alternatively their simultaneous denial at every sufficiently small a and \(\theta\) gives the Section 5 contradiction to the claimed branching. Decrease \(\theta\) to at most \(1/4\).

Take \(k=\lceil4\log V/\log p\rceil\). If \(k|\log\theta|\le(\log p)/2\) and \(f_r(A)<a p\theta^k\), the rule iterates k levels. Every reached maximum is at least \(\sqrt p\). Every internal node has at least \(p^{1/3}\) children, so the disjoint leaves outnumber V. Otherwise, when \(k|\log\theta|>(\log p)/2\), the displayed conclusion with sufficiently large \(C_m\) follows from \(f_r(A)\ge1\). The ordinary chain case follows by Section 1, increasing constants. The estimate is useful for orders up to a small exponential in \(\log^2 p\). It does not force linear run density at arbitrary order.

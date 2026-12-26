# Physical prices on a stationary line with bounded detours

The price used to choose the line can be different from physical length. Work under the finite comparison inputs of [the first line proof](line_first.md), or simply suppose \(N=\infty\) for the [one-defect comparison](terminal_comparison.md). This is the setting reached by a contrary unbounded-order sequence with orders at most N. No assertion about the finite range follows by taking limits.

## Statement

Let the root move stationarily along one oriented double ray Q in a connected locally finite one-ended simple dyadic-free graph. Assume no nonempty finite set has fewer than three outside neighbors. In particular the graph is 3-connected, since two or more infinite components after a finite deletion would contradict one end. Assume all components of the complement of Q are finite.

For integers \(i<j\) keep the induced interval \(Q[i,j]\) with **all** outside components having all their Q neighbors in the interval, and every incidence of those components to Q. In the resulting finite graph let \(A(i,j),B(i,j)\) be the minimum and maximum simple lengths from \(Q_i\) to \(Q_j\), in edges. Set both to zero for coincident indices.

**Conclusion.** There is no such stationary law with \(B(i,j)\le H(j-i)\) for a fixed finite H. In particular this excludes a locally maximal line chosen with edge prices in \([1,H]\), if its exterior components are finite. In fact the argument works under the weaker assumption \(\mathbb E B(0,n)\le Hn\) for all n. The proof uses the cited structural and phase arguments. It needs no moments for the numbers of exterior sites or feet at a given Q site.

## 1. Two intrinsic physical rates

Each outside component has at least three different neighbors on Q, called feet. Thus the graphs of two consecutive intervals intersect only at their common endpoint. Any two choices of paths concatenate into a simple path in the larger graph. Consequently A is subadditive on adjacent intervals and B is superadditive. Use Kingman's subadditive ergodic theorem on A and on \(-B\), with stationarity and the stated bounds on expectation. There are invariant rates
\[
       0<\alpha\le 1\le\beta<\infty
\]
with \(A(0,n)/n\to\alpha,\ B(0,n)/n\to\beta\) almost surely. Positivity follows from [positive metric speed](line_root_one_end.md#speed-and-the-problem-with-finite-multiplicity) on Q. For this part one uses only stationarity on this one line, local finiteness, one end, 2-connectivity and the minimum degree and dyadic conditions. The argument [for the changes and speed](line_speed.md) is local to the line. A stationary oriented line also has transport between its sites by summing over all integer shifts.

Uniformly for \(-n\le i\le j\le n\),
\[
      A(i,j)=\alpha(j-i)+o(n),\qquad
      B(i,j)=\beta(j-i)+o(n).                                \tag{1}
\]
Here is a useful way to obtain uniformity even for the maximum. For a fixed accuracy \(\eta>0\), call a start good if both rates to the right are accurate to \(\eta\) for every span at least K. For some K, depending on the realization, good starts have positive two-sided frequency by the ergodic theorem and exhaustion. Every site of the window has good starts within \(o(n)\) on either side, by convergence of the prefix frequencies, first on a finite mesh and then refining it. Start just before i with a good start, farther back by K if needed. Subadditivity bounds A from below after paying for the prefix at its line cost. Superadditivity bounds B from above, even ignoring the prefix. A good start just after i gives the reverse bounds by prepending the line section. If the remaining span there is too short, \(j-i=o(n)\) and the first bounds and the line itself suffice. Let \(\eta\) tend to zero through a countable sequence.

## 2. An exterior crossing and the exact grid

To go around a growing deleted central interval of Q, a path in the unique infinite component between the remaining tails must cross from one tail to the other. A crossing by a chord is eventually impossible by positive metric speed. Thus there are finite components W off Q with extreme feet \(a\le0\le b,\ n=b-a\to\infty\). For these W the number of distinct feet is \(o(n)\). Indeed the frequency of sites touching a component with at least k feet tends to zero as \(k\to\infty\), by stationarity, local finiteness and finiteness of each component. Apply this in the centered windows \([-n,n]\) first for fixed k.

In W together with all the feet and all their incidences to W, no simple path between the extreme feet exceeds \(B(a,b)\), and none is shorter than \(A(a,b)\). The [physical three-neighbor detour bound](marked_detour.md) with all feet charged gives
\[
                            \beta\ge 2\alpha.                 \tag{2}
\]
All W vertices are full and the charged count is sublinear. For a proper passage in W between any feet \(i<j\), let p be its length. Concatenate it with independently optimal paths on \([a,i]\) and \([j,b]\). Neither interval can use W, since W has both extreme feet. Each concatenation is simple. Using the minima and then the maxima and subtracting (1) gives
\[
               \alpha(j-i)-o(n)\le p\le\beta(j-i)+o(n) .      \tag{3}
\]
The errors are uniform, including for a pair of feet very close to each other. A local upper bound on an arbitrary passage through part of an outside component does not follow by applying \(B(i,j)\) alone. The two flanks are important.

For every fixed \(\epsilon>0\), on any \([i,j]\subseteq[a,b]\) all lengths in
\[
            [\,\alpha(j-i)+\epsilon n,\ \beta(j-i)-\epsilon n\,]  \tag{4}
\]
occur with W **avoided**, missing all Q sites outside the interval. In the bipartite case restrict to the parity of \(j-i\). To prove this only consider nonempty intervals in (4), so \(j-i=\Omega(n)\). By [the stationary small changes](line_speed.md#stationary-ingredients) a step h of one in the nonbipartite case, two otherwise, is available on one finite line interval. The two passages can be used in the finite graph of a possibly longer interval. Enlarge the interval to include all feet of every component used, extending the paths by Q at both ends. By stationarity such an interval of bounded size recurs with positive frequency for some bound. Hence any fixed positive fraction of n in the window contains linearly many disjoint such intervals, by subtracting prefix counts and thinning. Their passages are disjoint because the whole outside components have been allocated.

Reserve a short prefix of length \(\lfloor\tau n\rfloor\) for these changes with \(0<\tau\) sufficiently small in terms of \(\beta,\epsilon\). On the prefix they yield a progression with step h of linear width, all prices \(O(\beta\tau n)+o(n)\) by (1). On the rest, starting at u, use a maximum up to a splitting site t and a minimum thereafter. As t increases from u to j, these base lengths are
\[
                 \beta(t-u)+\alpha(j-t)+o(n)
\]
uniformly, hence successive changes have absolute value \(o(n)\). The translated progressions overlap up to one step and have the same residue if \(h=2\). The extremes cover (4) by the choice of \(\tau\). Every subinterval used is proper in \([a,b]\) apart from vacuous zero lengths and thus avoids W. This proves the exact assertion. A proper passage and its chosen return share precisely their ends, including in the bipartite case where the parity condition is automatic for an even target.

## 3. Applying the phase obstruction

Use the limiting argument of [foot phases](foot_phases.md), now dividing physical prices and dyadics by \(\beta n\) and line indices measured from a by n. The limiting lower ratio is \(v=\alpha/\beta\in(0,1/2]\). To make explicit that no extremality in **unit** weights is needed, the input changes are as follows.

* The normalized price inequalities, open dyadic exclusion intervals and 1-Lipschitz continuity of the menus in that proof follow from (3), (4). For continuity approach one passage from a second foot up to the first hit in W. The length of the path to the replaced foot via this hit is at most \(\beta\) times the index displacement plus \(o(n)\) by (3), so the limiting continuity statement is unchanged. Ambient distance between different limiting positions is bounded below by a positive multiple of n by metric speed. This is all that is needed to separate two approaches of cost \(o(n)\).
* In the clopen partition argument there are \(O(n)\) labels and all proper prices are \(O(n)\). Thus the logarithmic errors from [proper crossings](weighted_crossing.md#application-to-proper-crossings) still vanish, including after integer rounding of the weights in the new units. The extremal-equality and gap arguments concern the limiting data. For \(v<1/2\) they supply a mixed pair.
* In [the middle window](mixed_window.md), use physical scale \(\beta(j-i)\) at the mixed feet, a positive multiple of n. The path P there is an **exact physical longest proper path through W**, regardless of how Q was chosen. Its limiting normalized length is one by (3) and continuity. All uses of exact maximality in the window are for this P. The physical comparisons on components off P have the same hypotheses and the deficit argument on the middle subinterval is unchanged. Hence a mixed pair is impossible. For the embedded one-defect tests alone use the last paragraph of [the first line proof](line_first.md) to apply [marked detour](marked_detour.md) to the final middle window with its sublinear set of incidence losses.
* At \(v=1/2\), use the physical foot coordinates \(\alpha(i-a)\). The [half-speed mesh](some_exit.md) applies with uniform error \(o(n)\), since (3) gives the two bounds and the [proper exit inequality](terminal_losses.md#proper-exits) on each direction off a W site supplies the good tail as in [half slots](half_slots.md#A-macroscopic-crossing-consists-of-jumps-over-the-gaps). The three-neighbor condition in the whole graph holds for every nonempty subset of W with the actual feet included as neighbors. Thus all gaps in these coordinates are \(o(n)\). A full limiting interval of feet contradicts the resonance and continuity argument in [foot phases](foot_phases.md#A-dyadic-common-to-the-entire-menu).

These exhaust (2). This is a written deduction under the indicated inputs. Neither a new formal verification nor an effective finite bound is asserted.

# Load costs, exceptional demands and genuine collisions

Use the [demand lists](JointMatching.md). A physical witness is always one simple cycle containing both endpoints and the charged contact. Choices on different demands may overlap. This note needs no graph regularity to derive the numerical thresholds.

## 1. The threshold in several norms

For M assigned demands let \(\ell_s\) count all assignments to s. For \(t>1\),
\[
  \sum_s\ell_s=M,\quad
  |S|\ge \left(\frac{M^t}{\sum_s\ell_s^t}\right)^{1/(t-1)} .
\]
Thus \(\sum_s\ell_s^t\le C M n^{(t-1)\theta}\) gives \(|S|\ge C^{-1/(t-1)}M/n^\theta\). For \(M=\Omega(n^\xi)\) the net exponent is \(\xi-\theta\), with deficit \(1/2-\xi+\theta\). All the load thresholds in [ScaleOptimization](ScaleOptimization.md) apply without changing the exponent.

One can also truncate. For any integer L,
\[
   \sum_s \min(\ell_s,L)
          = M-\sum_s(\ell_s-L)_+ .
\]
A lower bound \(cM\) on this quantity retains at least \(cM\) actual demands at maximum load L, by discarding excess assignments individually. Under the t-moment bound one discards at most \(CM n^{(t-1)\theta}/L^{t-1}\) by removing *all* demands at sites of load greater than L. Take \(L\ge (2C)^{1/(t-1)}n^\theta\) to retain at least half. Consequently forcing some single overloaded contact is insufficient to block the fractional objective.

With \(p_s=\ell_s/M\), Shannon entropy is at most \(\log |S|\) and at least \(-\log\sum p_s^2\), by Jensen on the nonzero probabilities. A lower entropy bound \((1/2+\epsilon)\log n-O(1)\) would suffice. Entropy can hide a concentration on one vertex and is not a maximum-load certificate. All the lower cost thresholds still need physical justification.

## 2. Exact load moments from the Hall obstructions

For a fixed matching D, let \(Z(L)=\min_{T\subseteq S}(L|T|+\#\{e\in D:C(e)\not\subseteq T\})\) and \(Z(0)=0\). There is **one full assignment** simultaneously attaining
\[
             \sum_s \min(\ell_s,L)=Z(L)\qquad(L=0,1,\ldots).
                                                                    \tag{1}
\]
It minimizes the sum of every convex function of the integer loads. To see this choose an assignment minimizing the sum of squares. Direct an arc from the current contact to each alternative contact of each demand. No directed path can lead from load i to load at most \(i-2\). On a simple such path, moving one assigned demand along each arc preserves intermediate loads and strictly decreases the sum of squares. For a fixed L let T be the reachable set from contacts above L. Its sites have load at least L, and every demand assigned in T has its entire list in T. Every other site has load at most L. Thus T gives exactly the left side of (1) in the Hall minimum. No assignment can do better by (1) in JointMatching. Minimization for all convex costs follows from nonnegative second differences, or summing the hinge losses \(M-Z(L)\).

In particular with \(M=|D|\),
\[
       \boxed{\min\sum_s\ell_s^2=M+2\sum_{L=1}^{M-1}(M-Z(L)).}       \tag{2}
\]
This separates large losses at many scales from a single outlier. The used endpoint sets for a **joint** optimum can vary with L, so taking maximum matchings first at different scales and inserting their profile here would be invalid. For one optimum at one capacity, optimize the distribution on just its selected demands.

For any probability assignment \(p_{es}\) supported on eligible contacts, with row sums one, let \(m_s=\sum_e p_{es}\). Independent choices have
\[
        {\mathbb E}\sum_s\ell_s^2 =
          \sum_s m_s^2+M-\sum_{e,s}p_{es}^2 .
\]
Thus an integral realization exists at this cost or less. The minimum fractional square cost is also the maximum, over real site prices \(y_s\), of
\[
                    2\sum_e\min_{s\in C(e)} y_s-\sum_s y_s^2.
\]
The upper bound follows by completing squares. At the minimizing fractional distribution each used site for a demand has minimum load on that demand's list, by moving an infinitesimal amount. Taking \(y_s=m_s\) gives equality. Splitting at a repeated physical label does not reduce its load.

## 3. When two contacts are counted

For each witnessed cycle, take the two first contacts on opposite arcs from a. They are distinct. Charge one unordered pair. Use all realizable pairs as options, rather than the complete graph on the union of individual options. Put \(m_{xy}\) for the loads on unordered pairs. For D distinct demands, possibly sharing endpoints,
\[
             \binom{|S|}{2}\ \ge\ D^2/\sum_{x<y}m_{xy}^2 .
\]
With the complete product of \(D\gtrsim n^{2\xi}\) demands supplied by M/expander_paired_cores.md, a bound \(O(D n^\nu)\) on this moment gives \(|S|\gtrsim n^{\xi-\nu/2}\). The winning condition is \(\nu<2\xi-1\). At the standard scale this includes \(\nu<\delta/8\). At the complete scale it includes \(\nu<1\). There is no transfer with just D of order \(n^\xi\) at the same \(\nu\). The product requires the additional bounded private network test.

There is a useful distinction between single-site and pair overload. From an assignment to pairs define \(d_x=\sum_y m_{xy}\). Choosing the charged end uniformly gives expected loads \(d_x/2\) and the preceding rounding bound. The exact best orientation at maximum load K exists iff \(\sum_{\{x,y\}\subseteq U} m_{xy}\le K|U|\) for every \(U\subseteq S\), by Hall on these fixed pairs. A star with a different other contact for each demand has arbitrarily large center load if oriented poorly but admits load one orienting away from the center. Charging only a most frequent first contact would miss these options.

## 4. Physical collision interpretation

The difference \(\sum_s\ell_s^2-M\) counts ordered pairs of distinct demands charged at the same actual vertex. Their two cycles may share a long path or may meet only there. In the latter case the union has no simple cycle using edges of both. Even two common vertices do not ensure that arbitrary chosen arcs in the two cycles are internally disjoint. The analogue for \(m_{xy}\) counts two excursions with the same ends. The A part between first contacts is private to A, but the complementary part may revisit A. Common ends allow the following safe comparisons.

* Two x,y paths with disjoint interiors and distinct edges close a simple cycle. In particular paths in opposite components of \(H-S\) have this property when their interiors are nonempty.
* A whole list of A choices combines with a whole list of B choices on the same x,y pair if every A path and B path are internally disjoint, for example under this same component test. If the chosen intervals are \([l_A,u_A]\), \([l_B,u_B]\), they force a dyadic as soon as \(u_A+u_B\ge2(l_A+l_B)\). The interval endpoints here require **complete** menus in between.
* If two demands just repeat a support, their paths produce no independent copy of its length change. V847–849 and M/inversion_four.md, inversion_holes.md, inversion_log.md operate on specified rails and private open arms with reversal and coverage hypotheses. A count of collisions alone does not provide those hypotheses.

No estimate in §§1–3 forces a favorable load distribution. For example if all lists are exactly the same two sites, the minimizing loads differ by at most one and the cost is \(\lceil M^2/2\rceil\). It is the concentration of **all available choices** on a small list that needs to be excluded physically.

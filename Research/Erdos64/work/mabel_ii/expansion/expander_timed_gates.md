# Short arms at long gates of one minimum linkage

2 January 2027 UTC. In [timed linkage](timed_linkage.md) an arm to a high terminal can obstruct an update. If that terminal's duration is contained in the interval, two such arms can be used together **on a single trajectory**, allowing a visit to one auxiliary site of another rail. Many trajectories may use the same site and the resulting trajectories need not be disjoint. This eliminates all contained sites as potential high receivers for the concentration bound.

## 1. Result

Use the inputs, time intervals, marginal H, rank j, total order \(M=M_j\), rails, \(r_0,r\) and endpoint hypothesis of [the linkage proof](timed_linkage.md#1-result). Suppose
\[
                  H\ge n^\epsilon,\qquad jH\le M n^{o(1)}
\]
for a fixed \(\epsilon>0\). Let \(c_e=4\) for [the stronger edit](expander_edit_ratio.md#6-stronger-ratio-via-the-short-interruption-lists), or use \(c_e=16\) for the first proof alone. Fix \(0<\tau<\epsilon/c_e\). Then at least \(M n^{-o(1)}\) disjoint short adjustable arms off their receiving sites can be chosen, satisfying all the conclusions of [the final grouping](timed_completion.md#4-what-is-forced-at-large-marginal-cost), with these extra properties:

* Every receiving site has gate duration at least \(n^\tau\), and each receives at least \(n^\tau\) arms.
* The number of different receiving sites is at most \(M n^{-\tau}\). They can all be required to straddle actual interval boundaries of one common time partition.

The same result holds with any growing parameter w polynomially related to n in place of n in the exponents, under the corresponding inequalities measured in w. In particular at \(H>w^\lambda\) in [the physical width calculation](timed_width.md#2-numerical-form-of-the-linkage-alternative) one can take every \(\tau<\lambda/c_e\) in that calculation.
## 2. An enlarged transition graph

Fix \(\theta\) and \(\nu>0\) with
\[
      \tau<\theta,\qquad \nu<\theta,\qquad
                         \theta+3\nu<\epsilon/c_e .
\]
Use
\[
     L=\lceil n^\theta\rceil,\quad q=\lceil n^\nu\rceil,\quad
                 K=\lceil n^{3\nu}\rceil,\quad W=KL .
\]
Work on the full time intervals I of length L as in [the completion proof](timed_completion.md#1-one-update). Retain every old transition with its own eligibility. Add these types of **active** transitions. Prices are through r and all sites, including the auxiliary site, must have duration wholly in I.

1. A swap between two rail names can use two connector options differing by one edge, whose interiors miss all rails except for one auxiliary site y of a **third** rail.
2. A loop on one rail can use two replacement options differing by one edge with interiors off all rails except for one auxiliary site y of a **different** rail. In this case the old replaced portion must be wholly in I and have length at most
\[
                       b=r+\lceil L/(q-1)\rceil .                \tag{1}
\]

Use the same y and the same tips in both versions. This definition costs no time for a separate update at y. We require just one active option per selected pair or loop in an interval. The graph leaves the auxiliary rail free for its own update. Within a single trajectory it will be impossible to visit that same y in any other update or old rail portion, as checked in §4.
## 3. Packing at the straddlers only

Let \(f_I\) be as in [the weighted wave](timed_linkage.md#3-expansion-or-a-supply-of-concentrated-arms), but select initial groups of q **only at receiving sites whose duration straddles an endpoint of I**. All starts are deep and all arms are as there. For a subset J of rail names and a vertex cover C of its active internal transitions and its crossing transitions, the same estimate holds:
\[
             \sum_{i\in J} l_i
              \ll 1+z+r_0\big(f_I+q(jr+L|C|)\big).              \tag{2}
\]

Indeed an arm from a deep site on a rail of \(J-C\) still ends at a straddler or a listed exception in I. Apart from straddlers, these are fully included sites on C and nondeep sites, at most \(O(jr+L|C|)\) altogether. Start with the initial groups and extend one arm at a time from those indicated starts to all listed exceptions and straddlers, with disjoint starts and disjoint open supports. As before at most \(q-1\) extra arms can end at each straddler by maximality of the initial groups.

Suppose q extra arms end at one fully included y. Its rail cannot itself be the starting rail of any of these arms. Otherwise the arm makes an original active loop. Its old span is at most \(r_0\) by minimality of the original linkage and disjointness from other rails of the arm's open support. The old span stays in I by containment of both tip durations. Thus this would be an uncovered active loop.

If two of the starts are on different rails, join their arms through y. Fix one price on the second arm and take the two choices of the first. They cost at most \(2r_0\le r\). Each is simple by open disjointness, and all its sites are wholly inside I. This is a new active swap between two indices of \(J-C\). If all starts are on the same rail, two of them have separation along that rail at most \(L/(q-1)\) by the count \(l_i\le L\). Their two arms give a new active loop by (1). This loop need **not** shorten an original linkage, since its auxiliary site y belongs to another rail. The enlarged old-span bound is used here.

Both cases contradict coverage. The maximal packing therefore has at most \(f_I+O(q(jr+L|C|))\) arms. Their starts and open supports give precisely the hitting estimate needed for [the conversion to a cut for the local wave](timed_linkage.md#4-converting-the-hitting-set-to-a-cut-for-the-local-wave). This conversion only invokes original ordinary or active transitions, which are still covered. In particular its same-rail substitution argument uses a path with no auxiliary visit. The wave gives (2). The initial \(f_I\) does not depend on J, C or the matching for the update.

## 4. A trajectory cannot reuse the auxiliary site

The [probability update](timed_completion.md#1-one-update) only depends on the enlarged graph, and (2) gives the same integrated bound. For an auxiliary swap the trajectory takes the incoming rail prefix, the chosen connector through y and the outgoing rail suffix. For an auxiliary loop it takes the unchanged portions of its own rail before and after the replacement. In either case within I the trajectory uses only these indicated rail portions, so it visits the auxiliary site exactly once. Other trajectories may use it freely, including on its own rail.

No trajectory can use y at two different intervals. It has positive duration wholly in I, so no change in another interval can use it. On an old rail, y is processed with precisely I since the durations tile the rail. The head time \(a_y\) of its incoming edge, when present, lies in the half-open I. The possible outgoing edge whose head time equals the right boundary of I would require leaving I on y's own rail. On the trajectory using y as auxiliary neither its incoming nor its outgoing rail there is that rail. Thus it cannot also meet y in any unchanged portion of the path.

This proves individual simplicity and compatibility of all the retained alternatives as in [the physical assembly](timed_completion.md#2-physical-paths-and-the-lost-lengths). A new loop may omit up to b old edges on its trajectory. The two trajectories of any swap still preserve all old edges of their two rails between them, since the opposite connector has the same price and the same tips. No connector uses an old edge of the auxiliary rail. The total length lower bound is now
\[
                M-j-O(jbH/L)=(1-o(1))M
\]
since \(b/L=O(1/q+r/L)\). The individual cost bound in I remains \(l_i+l_l+r+2\) at incoming and outgoing rails \(i,l\). No positive charge for **length added** uses b. The upper bound on new connector or replacement prices is still r.

Thus [the inactive estimate](timed_completion.md#2-physical-paths-and-the-lost-lengths) holds as written with the new \(f_I\), since \(q/L,\ q/\sqrt K,\ W/H\) vanish by fixed powers. The same single-trajectory and closing comparison yields
\[
                             \sum_I f_I\gtrsim M/r_0 .            \tag{3}
\]
In applying [survival](expander_surviving_units.md#1-a-sparse-set-of-short-active-windows), take fixed exponents
\[
        \theta+3\nu<\delta_1,\qquad
                 c_e\delta_1<\epsilon_2<\epsilon_1<\epsilon .
\]
Discard trajectories below \(n^{\epsilon_1}\), and after taking the interval subcover discard its intervals below \(n^{\epsilon_2}\). These losses are negligible as in [the original comparison](timed_completion.md#3-closing-a-long-trajectory). The intact active windows have length at most \(4W=o(n^{\delta_1})\). Use a cycle exponent strictly between \(c_e\delta_1\) and \(\epsilon_2\). In particular the admissible exponent range in §1 pays both the step count K and the physical group length L.

## 5. Counting also the duration

In the groups supplied by (3) every receiver straddles an interval boundary. Thus the number of **different** receivers is at most
\[
                           2jH/L\le M n^{-\theta+o(1)}.          \tag{4}
\]
This replaces the estimate \(M/q\), which here would be too expensive. The starts are all distinct and their open supports disjoint by the physical time convention, since the arms themselves still have no rail site internally. Remove arms starting at any of the receiving sites. This costs at most the number in (4). We can now ignore the initial grouping into q arms.

If an arm ends at a straddler y of duration below \(n^\tau\), some endpoint of the starting site's duration is within \(n^\tau+r_0+1\) of a boundary of I. Indeed the last interval contains that boundary. The starting interval meets it or is at gap at most \(r_0\) from it by the off-rail unit delays. The start itself is wholly inside I. Since rail intervals have positive integer lengths and tile \([0,H]\), the number of such starts per I is \(O(j(n^\tau+r_0+1))\). Over all intervals this costs at most \(M n^{\tau-\theta+o(1)}=o(M/r_0)\), without any averaging over boundary positions. Drop these arms.

Finally drop **whole receiving sites** with fewer than \(n^\tau\) remaining arms. Their total cost obeys the same upper bound by (4). The remaining arms prove §1. Each of their final incidences is distinct, and all activations are on physical paths with the claimed disjointness off their last sites. Neither the average degree alone nor the large sum of gate durations would imply this.

In [the width application](timed_width.md#1-result), the alternative at any \(\lambda<1/23\) thus allows \(\tau<\lambda/4\), or \(\tau<\lambda/16\) on the first edit alone. Keeping the same other inputs, its degree exponent 276 can accordingly be reduced to 92, or 1104 to 368 respectively, by the same final comparison. This is still compatible with unrestricted high degree and gives no absolute vertex ceiling.
[Finite checks](expander_timed_gates_check.py) and [receipt](expander_timed_gates_check.txt) test individual simplicity with auxiliary sites during simultaneous permutations, exact old-edge losses and the duration arithmetic. The gate potential and weighted matching checks in [the timing argument](timed_linkage_check.py) concern the unchanged parts.

# Individual deficits at the arm's own price

30 December 2026 UTC. This sharpens the [central-bypass bound](central_bypass.md) by allowing a **different deficit threshold on every arm**. Arm prices at a receiver may form an arbitrarily separated sequence. The key fact is a local bound for a short group with no upper price cutoff.

## 1. A short group at different prices

Use the local setting of [the bypass core](bypass_core.md). A simple circuit C maximizes score with every step worth at least one. Each arm is a proper C-ear from a distinct start to a common site y, disjoint from the other arms except there. Write \(w_i\) for its score. Each has an individual witness, a proper C-ear \(Q_i\) replacing an arc \(I_i\) strictly enclosing y, retaining this arm's start outside the strict interior of \(I_i\), with
\[
                  g_i=w(I_i)-w(Q_i)\le w_i .
\]
There is no restriction on any intersections of the witnesses with arms or with one another.

* If \(w_i\ge D\ge1024\), at most ten of these starts lie in any arc J of score at most \(\delta=\sqrt D/16\).
* If \(w_i\ge D\) and \(g_i\le w_i^\eta\) for fixed \(0<\eta<1/6\), at most twelve lie on any arc J of score at most \(\delta=D^{1-3\eta}/128\), for sufficiently large D depending only on \(\eta\).

For the first assertion take eleven starts in J, for the second take thirteen. Select one, i, with at least six others of score at least \(w_i\), and with at least two starts strictly to each side along J in the first case or three in the second. Indeed order the starts by nonincreasing score, discard the first six, then exclude the four or six possible extreme positions on J. Denote the six other arms by the higher arms. Write \(I,Q,g\) for this one witness. Since both C spans of each arm cost at least its score, J misses y.

## 2. Two ways of controlling hits

We will use the following tests on arms starting on J. A hit means an intersection with the open Q. The starts can be **inside or outside** I.

### The central interval

Whenever
\[
                        g/2+(g+1)\delta<D,                       \tag{1}
\]
at most two arms hit. Indeed the argument of [central bypass §1](central_bypass.md#1-a-product-bound) for three hits does not require that the starts lie outside I. The first hits from y all fall in an interval of the open Q of score at most g, and the arm tails from there to y cost at most \(g/2\). Take the union just of that interval and the disjoint portions from the starts to the hits. The starts are leaves. Their pairwise simple connecting paths cost at most \(\delta\) by the one-gap comparison on J. By the return-core argument there, one whole start portion lies in the core, and splitting at every site of the Q interval on it gives at most \(g+1\) pieces each costing at most \(\delta\). This contradicts (1).

### A boundary of I in J

Suppose a boundary u of I lies in J, with other boundary v outside J and i's start in the complement, and there is a start in the strict interior of I on J. Let A be the score along I from u to y. Then
\[
                           A\ge w_i-\delta\ge g-\delta,           \tag{2}
\]
by the span from i's start to y through u. If two arms starting away from u hit Q, take just those two. On each, let z be the first open hit from y, let p be the score from y to z, and let t be the score from u to z on Q. Comparing the new proper path from y to v through z with its old span on I gives
\[
                    p\le g-A+t\le \delta+t,\qquad
                    t\ge A-g .                                  \tag{3}
\]

Form S from Q **including u and omitting v** and the two portions of the arms from their starts up to their respective z's. The three leaves at u and these starts are its only sites on C. Every simple path between two of the leaves costs at most \(\delta\) by the one-gap comparison on J, even when the starts lie on opposite sides of u.

Take the return core K on these three leaves as in [the core proof §§2–3](bypass_core.md#2-the-return-core-of-the-bypass-with-the-arms). Every simple path in K costs at most \(F=(2\delta+4)^2\), by coning over the leaves and applying the weighted vine bound. Here K meets the retained Q in a prefix starting at u, so **at most one** of the two z's is outside K. Indeed the possible final part off K belongs to one component with a single attachment, which both disjoint start portions cannot use. For a z in K the whole Q prefix and the whole arm portion to z lie in K by the same return-core property. Hence \(t\le F\), and this arm costs at most \(F+p\le2F+\delta\). We have proved that if
\[
                      2F+\delta<D\quad\text{or}\quad
                      w_i-\delta-g>F,                            \tag{4}
\]
at most one arm starting away from u can hit. The first test also covers \(A\le g\), when the interval of possible z positions alone gives no useful separation from u.

## 3. A splice across the boundary

In the first assertion of §1, if four higher starts lie outside the strict interior of I, [the four-origin bound](bypass_core.md#1-four-origins) with threshold \(w_i\) gives \(g>w_i\). Moreover \(2F+\delta<D\) at the specified radius.

In the second assertion distinguish two price regimes.

* For \(w_i\ge100\delta^2\), the same four-origin test applies at threshold \(w_i\), and \(w_i-\delta-g>F\) for large D since \(g\le w_i^\eta\).
* For \(w_i<100\delta^2\), \(g\le 100^\eta D^{2\eta}\), so (1) holds. Four higher starts outside the strict interior of I would include two avoiding the open Q. Replacing I by Q and the short gap between those two starts by their arms through y gains at least \(2w_i-\delta-g>0\). The gap belongs to the complementary arc, since it misses y.

Hence in all cases at least three higher starts are strictly inside I. The complementary arc of I has score at least \(w(Q)\), so at least \((w(C)-g)/2\ge w_i/2\). It contains i's start and cannot be contained in J. Open the order at y. Exactly one boundary u of I lies in J, and one whole side of i's start in J belongs to the complement. At least two starts in the first assertion, or three in the second, are in the complement away from u.

Now (4) or (1), respectively, leaves some higher arm starting strictly inside I and some arm starting on the complement away from u both missing the open Q. Denote their starts by s and r. The order on C can be written
\[
                             v,\ y,\ s,\ u,\ r,\ v
\]
with s, u, r together on J. Follow the old complement from r to v, Q from v to u, the old short segment from u to s, and the two arms from s through y to r. This is one simple circuit. Its gain is at least
\[
                     -g-w_C(u,r)+w_C(u,s)+w_i+D
                           \ge D-\delta>0 .
\]
This proves both assertions without a common witness, common price class or common prefix of any two arms.

## 4. Counting at a mixed maximizing rim

Use precisely [individual clearance §1](individual_clearance.md#1-setting-and-conclusion), with \(w_i\) the maximum score over the offered proper routes of an arm and the price changes at its own fixed tips. Give each counted arm a separate witness as there, now with
\[
                     g_i\le w_i^\eta,\qquad \eta=10^{-10}.
\]
Then for \(2\le H\le M\) the number with \(w_i\ge H\) is at most
\[
                            10 |Y|+O(MH^{-5\eta}).                \tag{5}
\]
All local comparisons use only one designated maximizing route per arm.

First set aside the arms with any offered slot of maximum above M. They hit \(O(1)\) labels by [individual clearance §2](individual_clearance.md#2-close-companions-at-arbitrary-logical-length). Each score is at least M, so the second assertion of §1 at \(D=M\) counts \(O(M^{3\eta})\) such arms in total, by partitioning C into short arcs and skipping too-large steps.

From the other counted arms set aside the ten highest per label **once**, breaking ties arbitrarily. In a class \(D\le w_i<2D\) of the rest, every occurring label is spread at threshold D as in [upper-tail spacing](occupied_tail_spacing.md#1-upper-tails-before-dyadic-grouping). Otherwise the survivor and its ten predecessors at that label would lie on an arc of score at most \(200D^{.01}<\sqrt D/16\) for large D, contrary to the first assertion of §1. Consequently the number of these labels is \(O(MD^{-.01})\).

Use joint score and physical bins of diameter \(D^{1-3\eta}/128\) as in [central bypass §2](central_bypass.md#2-uniform-threshold-at-a-mixed-maximizing-rim). The second assertion of §1 gives at most twelve starts per (bin, actual label) pair. The same trimmed heavy lists and light projection on \(O(MD^{-1+3\eta})\) bins give
\[
                     O(MD^{-.01}+M D^{-7\eta})
\]
arms at this class, since the saving in the light projection is \(10^{-9}=10\eta\). Summation over dyadic \(D\ge H/2\), with bounded D covered by the count of distinct starts, proves (5). No projection here treats a repeated occupied receiver as a free exterior label.

The estimate for the mixed rim still uses a small exponent in the deficit. For deficits up to the whole individual arm score, §1 gives spacing on the square-root scale, which by itself does not give the weighted estimate (5).

The accompanying [local controls](check_individual_price_clearance.py) and [receipt](check_individual_price_clearance.txt) explore ordered intersections for two arms and a boundary leaf and check the splice gain identity. They do not verify the projection estimates or the full proof.

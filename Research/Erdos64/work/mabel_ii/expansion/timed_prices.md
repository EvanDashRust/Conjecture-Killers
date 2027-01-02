# Repeated high vertices give prices on one trajectory

2 January 2027 UTC. This strengthens [the long-gate obstruction](expander_timed_gates.md) from every \(\tau<\epsilon/3\) to **every \(\tau<\epsilon\)**. The key case is that a proposed crossing would revisit an actual vertex of the path. Leave the path on its own rail. The approach to the old vertex now gives a short ear. We count prices of the resulting path before joining up the cycle.

## 1. Result and inputs

Use the connected simple dyadic-free X of [the timed linkage](timed_linkage.md#1-result), with its comparison, rank, bisection, growth and private-network hypotheses. Use [the long window test](edit_prices.md) with its separate price and arithmetic inputs. Work in X or a physical subgraph G as in [the interior linkage argument](timed_inside.md#1-a-linkage-in-any-physical-subgraph), with b sites missing an X incidence, including a possible missing edge at a retained neighbor. Choose disjoint terminal sets whose cross distances are \(n^{o(1)}\) in X. Use an optimal j-path linkage in G certified at the marginal price H, with total order M and
\[
                    H\ge n^\epsilon,\qquad jH\le M n^{o(1)},
                       \qquad b=o(M)                             \tag{1}
\]
for fixed \(0<\epsilon\le1\). For every fixed \(0<\tau<\epsilon\) there are at least
\[
                \boxed{ M n^{-o(1)}\ \text{short activated arms in G}}
\]
from distinct rail sites to rail sites of **duration and G-degree at least \(n^\tau\)**, each receiver getting at least \(n^\tau\) such arms. The starts and open supports including alternatives are disjoint, avoid every receiver, and the final incident edges are different. All receivers straddle boundaries of a common time partition of step at least \(n^\tau\). This is a supply of individual choices, without a claim of using many arrivals at one vertex on a single cycle. The powers can also be measured in any polynomially related parameter.

Use the [integer clock](timed_linkage.md#2-time-intervals-rails-and-local-connections). In particular rail vertices are disjoint across rails and in order their durations tile \([0,H]\), every off-rail duration is one, and adjacent vertices have intersecting closed time intervals. Keep the short lengths \(r_0=n^{o(1)}\) and \(r=\lceil 10r_0^2\rceil\), the deep start convention and the arm definition there. All actual updates must be in G.

Take \(0<\sigma\) so small that \(\theta=\epsilon-100\sigma>\max(\tau,6\sigma)\). Use
\[
      L=\lceil n^\sigma\rceil,\qquad q=\lceil n^{\sigma/3}\rceil,
         \qquad K=\lceil n^{2\sigma}\rceil,\qquad
                       W=KL\lfloor n^\theta/(KL)\rfloor .
\]
Use full windows of **time** W, split into blocks of K consecutive intervals of length L. The final tail of time below W is traversed without updates. Reset service at the start of each block. Keep the history of actual auxiliary visits for the **whole** time window containing it.

## 2. Which arms require a separate payment

Fix one length-L interval I inside a time window V. Let \(l_i\) count the vertices with durations wholly in I on rail i. Take the [enlarged transition graph](expander_timed_gates.md#2-an-enlarged-transition-graph) for I, including its ordinary and active transitions, and also allow these extra **active** transitions.

* Two arms from deep starts on distinct rails to the same rail site y, with disjoint starts and disjoint open supports, give a swap between those rail names, using y as auxiliary.
* Two such arms from the same rail with separation at most \(L/(q-1)\) on it give a loop on that rail through y.

Here y must straddle an endpoint of I but be wholly inside V. The two open supports miss every rail. The two routes through y use both arms, varying the first at one bounded private network. They have prices through \(2r_0\), differing by one, with one fixed pair of tips. Retain both choices on **each** individual arm as well for use in §3. The owner of y cannot be either starting rail. Otherwise the arm internally off all rails would shorten the original linkage since the deep start has more than \(2r\) included sites on either side and y is not included. These extra transitions will be used only on the internal active test, never for covering ordinary crossings to another rail.

In I form a maximal collection of disjoint groups of q arms each as in [the time wave](timed_linkage.md#3-expansion-or-a-supply-of-concentrated-arms), restricting their receiving sites to those **straddling an endpoint of V**. Denote the number of arms by \(f_I\). For a set J of rail names and any vertex cover C of the ordinary crossing edges (including original active connections with no auxiliary site) and the active edges and loops internal to J, we have
\[
         \sum_{i\in J} l_i \ \ll\
       1+z+b_I+r_0\big(f_I+q(jr+L|C|)\big) .                    \tag{2}
\]
Here z is the ambient low count and \(b_I\) counts b-sites with duration wholly in I.

To verify this use the identical wave and fan conversion in [the gate packing](expander_timed_gates.md#3-packing-at-the-straddlers-only) and [the extra stops](timed_inside.md#2-one-payment-including-the-active-exits). We give the change. Extend the initial groups to a maximal disjoint packing with starts on the deep portions of \(J-C\) and ends on the exceptional list. The latter includes all straddlers of I, at most \(2j\) sites before counting their incidences. At each straddler of V at most \(q-1\) extra arms are possible. At any straddler of I contained in V, q extra arms give two admissible starts on different rails, or two on one rail within \(L/(q-1)\) by pigeonhole. They supply one of the new uncovered active edges, impossible. At a receiver fully inside I the original same-rail shortening or the old auxiliary transition gives the same bound. Every receiver in question meets the interior of I by the deep margin and the unit delays on the open part. Thus the maximal packing has at most \(f_I+O(q(jr+L|C|))\) arms. Its starts and open supports give the very same hitting list. All ordinary encounters, short fan splices and private changes used in the conversion are original transitions and need no straddling auxiliary. The \(b_I\) correction remains additive. This proves (2).

## 3. The update with a remembered auxiliary site

Carry **one unit of mass at every rail**. This is a finite list of individual trajectory prefixes with nonnegative weights. Splitting any prefix into copies of smaller weights is allowed. The sum of weights ending on each rail is one after every step. All ensuing claims about averages are linear in these weights. There is no need to couple two whole permutations or to concatenate two different prefixes in a single path.

Write \(x_i\) for the mass on rail i still unserved in the current block, initially one. Use these matching weights in I:
\[
    |x_i-x_l|\ \text{on ordinary edges},\qquad
    \min(x_i,x_l)\ \text{on active edges},\qquad x_i\ \text{on loops}.
\]
Retain **both** ordinary and active records if both are required. The minimum suffices because active records are tested internally. Take a greedy matching in decreasing weight order as before, and write E for the sum of the squared chosen weights. Here are the updates on a matched record. Unused mass continues on its own rail.

1. For an ordinary edge split each prefix equally between staying and swapping. For an old active edge or loop take the old active update for the whole mass at its ends, serving them by an actual unit choice. This includes the auxiliary sites fully inside I.
2. For a new active record of weight a through y, consider at each end the unserved mass whose trajectory already used y. If at some end this is at least \(a/2\), keep all the trajectories on their own rails and serve that repeated mass there. Record its current arm to y, with its two prices, as an **ear**. For a loop use one of the two starts, fixed once. No part of the ear is added to the current path.
3. Otherwise at each end at least \(a/2\) of unserved mass is free of y. Choose exactly this much free unserved mass at both ends, or at the one end of a loop. Exchange the two equal masses by the swap, or perform the loop on this mass. Serve it by the lower route with an independent unit increase available. This is an actual visit to y. Keep a record of it for later intervals of V, through any number of block resets.

Zero-weight records may be omitted from the update. No prior use of y **as an ear option alone** is recorded as a visit. In particular step 2 always refers to the real path, not an alternate version. Step 3 does not test a prefix against any other prefix.

The new total weight at every rail remains one. An ordinary update reduces the squared norm of x by half the squared edge weight. The old active update zeros the affected coordinates. Steps 2 and 3 reduce at least one coordinate originally at least a by at least \(a/2\), without increasing any other one. Hence
\[
                  \sum_i x_i^2-\sum_i (x_i^{\rm new})^2\ge E/2,
                \qquad \sum_{\rm block} E\le 2j.                \tag{3}
\]
In the level-set integration of (2) an internal active edge is needed only for \(t\le\min(x_i,x_l)\), and an ordinary crossing record retains the old bound. If a greedy edge f covers one of these records at an endpoint, the total measure of relevant levels for f is at most \(5w_f\), as in [the integral proof](timed_completion.md#1-one-update). Thus
\[
             \sum_i l_i x_i\ll 1+z+b_I+r_0 f_I+
                                r_0 q(jr+L\sqrt{jE}).            \tag{4}
\]

## 4. Individual paths and private ears

An actual auxiliary use of a straddler y in I cannot meet an old visit to y on its own rail. Here are the details, also excluding future visits on that rail. Let \([a_y,b_y]\) be its duration and \([s,t]\) the interval I. They have interior overlap because the arms have deep starts. Neither incoming nor outgoing rail at this use owns y.

* If an earlier interval was used to enter or leave the owner at a rail tip before the visit in I, that tip on the owner was wholly contained in the earlier interval. It lies strictly before y on the owner, since \(b_y>s\) and its duration cannot be that of y. A path that had already traversed y on that rail could not have left through any such tip. If it never left the owner it cannot be the incoming trajectory.
* In any later interval a fully contained tip on the owner lies strictly after y, since \(a_y<t\). Thus a later entry cannot traverse y. A possible boundary edge entering a straddling site on the owner is always taken together with the portion up to the next available tip. It is not a separate way to leave the owner during the duration.

Any other auxiliary use of y would have to be in the same V, because a receiver in a different window must itself be contained there. A straddler of I with positive overlap cannot be fully contained in any other length-L interval. Thus the earlier uses to check are precisely the actual auxiliary visits remembered in §3. With the free-mass rule each path is simple. All ordinary and old active changes have the [usual time disjointness](expander_timed_gates.md#4-a-trajectory-cannot-reuse-the-auxiliary-site). Each actual unit increase through an auxiliary uses the same auxiliary and the same tips as its lower route. These increases are therefore jointly possible on this one trajectory.

When step 2 is used, the tip on the current rail is visited in the unchanged portion. Its arm to y is internally off all rails with both choices wholly inside I except for y. No other change is taken in I on this trajectory. Thus the arm is a genuine ear of the path with its two prices. The left tip is the earlier visit to y and the current tip is the right one. It has an open site by the private change, and its interior misses the entire trajectory. Recorded ears have disjoint interiors, with distinct right tips, because different records for this path use different time intervals. Several may have the same left tip. The proof will not put all ears into a single substitution.

Assign old edges by the start time of their heads as in [physical assembly](timed_completion.md#2-physical-paths-and-the-lost-lengths), and actual new connections to the interval that took them. At each scale these are consecutive edge groups on the trajectory. In particular a previously used auxiliary in a recorded ear and the two edges by which that auxiliary was used belong to the same time window V as the deep right tip. Both tips are on its physical portion. Within V an ear can cross block boundaries. No extension goes outside the portion of V. Open option sites outside the path are strictly private across V, by containment of their positive durations, and any ordinary replacement visiting old sites uses only the portion replaced. Containment here concerns **all** option sites, except for window endpoints shared along the path.

## 5. The price count along the path

The total final length with the indicated weights is at least
\[
                  M-j-O(j(r+L/(q-1)+1)H/L)=(1-o(1))M .
\]
For a swap the equal exchanged masses between them retain all old edges, since they use the same tips, and only a loop can omit old length in this accounting. This estimate is uniform over all subdivisions of the path weights. A block has length at most \(4KL\) on a trajectory, and a time window at most \(4W\).

Mark the entire length of a block unserved on any trajectory still unserved at its end. Charge also the full tail. Within I the weight of the length charge is bounded by an absolute multiple of
\[
                          \sum_i l_i x_i+jr+L\sqrt{jE}.
\]
Indeed one can charge all those still unserved immediately after the update. The incoming counts are weighted by x, the outgoing ones by the new x. Active moves do not increase any coordinate and ordinary averaging costs through \(L|x_i-x_l|\) on a matched pair. This is [the same weighted length estimate](timed_completion.md#2-physical-paths-and-the-lost-lengths) even for partial exchanges. Using (3), (4) and \(\sum b_I\le b\), total unserved length is at most
\[
    O\left(jW+\frac{H}{L}(1+z+jr r_0 q)+
            \frac{jH r_0 q}{\sqrt K}+b+r_0\sum_I f_I\right)
                      =o(M)+O\left(r_0\sum_I f_I\right).         \tag{5}
\]
In particular \(W/H\le n^{-100\sigma}\), \(q/L,\ q/\sqrt K=O(n^{-2\sigma/3})\). The requirement \(b=o(M)\) has no hidden subpower multiplier.

Suppose along a subsequence \(\sum_I f_I=o(M/r_0)\). The total path weight is j and \(j n^{\epsilon-\sigma}=o(M)\). Discarding all shorter paths, one trajectory P of length at least \(n^{\epsilon-\sigma}\) has vanishing unserved fraction by (5). Fix only this single physical path. Discard its tail from consideration for changes and discard every time window on it with more than half its length unserved. Only a vanishing fraction of **length** is uncovered. For a remaining window of positive length l there are at least
\[
                         l/(8KL)\ \ge l n^{-5\sigma}
\]
served blocks. Retain one service per such block. It is either an actual independent unit increase or a recorded ear. In particular a unit option in one block need not be used together with an ear reaching back to that block. Apply [the private ear count](edit_prices.md#3-private-ears-are-enough) to this physical window. All the resulting prices are through \(l n^{o(1)}\le n^{\theta+o(1)}\) and use just the private support verified in §4. The [cheap return test](edit_prices.md#2-one-path-with-a-cheap-return) now contradicts dyadic avoidance in X. This proves
\[
                             \sum_I f_I\gtrsim M/r_0 .            \tag{6}
\]

## 6. The long gates left after repricing

All the starts and open supports in (6) are disjoint across intervals as well as within them, since they are wholly contained in the respective length-L intervals and have positive durations. All their last sites straddle an endpoint of a time window V. There are at most \(2jH/W\) such sites, hence at most \(M n^{-\theta+o(1)}\). Drop any start on these sites.

For a last site of duration below \(n^\tau\), an endpoint of the start's time interval lies within \(n^\tau+r_0+1\) of a boundary of V. This follows from the deep start, the off-rail unit durations and the clock inequalities. The number of such starts per V is \(O(j(n^\tau+r_0+1))\) since each rail tiles time by intervals of positive integer length. Summed over V this is at most \(M n^{\tau-\theta+o(1)}=o(M/r_0)\). Finally drop whole receiving sites with fewer than \(n^\tau\) retained arms, at the same cost. The remaining arms prove §1. This count uses the number of time windows, **not** the larger number of length-L intervals.

[Checks](timed_prices_check.py) and [receipt](timed_prices_check.txt) test the matching rule with memory, the physical windows and the exponent budgets. The local activation wave, price comparison and absence of any dyadic cycle remain mathematical inputs.

# Inherit the exterior interval at every actual pair, with arbitrary arity

2 January 2027 UTC. This extends [Vivian 861](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-861.md) to a state retaining **every actual boundary label**. The descent no longer requires exactly two contacts. It also transfers through the entire [low-path union](leviathan_high_band.md#2-a-site-missed-by-every-low-passage) in a single step. Only the chosen exterior interval is required in an invocation. Intervals at different pairs need not be simultaneously realized.

## 1. State and single removal

Keep a nonempty connected ordinary set U in the original simple 2-connected minimum H with all edges from it to its actual outside neighbors L, \(|L|\ge2\). Assume this test has strict order below the numerical one-defect cutoff N. Keep all original incidences at the ordinary sites, so at most the original defect can be low there. A proper passage has different ends in L and a nonempty open part wholly in U. Let D be the least such length.

For every distinct \(c,d\in L\) require a true interval of exterior paths in H of prices \([l_{cd},u_{cd}]\), with
\[
                    u_{cd}-l_{cd}\ge W,\qquad
                    u_{cd}-2l_{cd}\ge-F ,
\]
where \(W,F\ge0\) are common bounds. The open parts must avoid U, but may visit other L sites. In particular the true receiver with its two labels provides the initial case if its open set is connected. The ordinary set in the first step may also be disconnected provided the indicated proper passage exists and all actual ordinary incidences are retained. Perform that step on the entire test. The bounds below do not use connectedness until selecting an individual child. We retain only edges incident with ordinary sites in every proper test. At a two-terminal root with a large true terminal minimum there is no direct edge. At later tests any edge wholly between current labels is omitted, since it cannot belong to a proper passage. This never changes an ordinary star.

Take a proper path Q of length D between labels x,y. Delete just its open sites from U. Each remaining component V with all its actual contacts M has
\[
            M\subseteq L\cup V(Q),\qquad
                  |M|\ge2,\qquad |V|<|U|.
\]
Indeed all former ordinary stars were intact and no other ordinary component can be adjacent. A sole contact would cut H, since the rest contains another original label. Every child order **including its contacts** is at most the original order including L and therefore still strict. For termination we count open sites, since the order with contacts need not decrease at each step.

For every two different contacts in M we obtain an exterior interval for V, keeping W unchanged and allowing
\[
                                F'\le F+D .                      \tag{1}
\]
Here are all possibilities.

* Two old labels use their old bank.
* An old label z and an internal Q site v use an old bank to either end of Q different from z, then Q to v. If z itself is a Q end use the opposite one, so the terminal tail avoids z. Only the chosen Q end can meet both the bank and this tail, since the tail otherwise uses old ordinary sites. Its length is at most D.
* Two internal Q sites in their order use the two disjoint outer tails of Q and the bank at x,y. The total tail price is D minus their Q separation. The same formula works for one or two Q ends.

Every path described is simple, meets V nowhere and has exactly the indicated terminals. Increasing both interval endpoints by a fixed tail price decreases the signed excess by that price. This proves (1). The signed conclusion on the proper menu at every pair is \(E_{cd}<F\) with the current F, by closing a candidate interval with the exterior interval. The same two sites are used to close every length in this one test.

## 2. A simultaneous low deletion

More generally take \(a\ge D\) and remove the ordinary sites on **all** proper paths of price at most a, regardless of their pairs. Again every remaining component V has only old labels or removed sites as contacts. For a pair on its new boundary use [two distinct approaches](leviathan_high_band.md#3-two-fixed-links-for-every-new-pair), costing at most \(2a\) together. Their interiors lie in the removed sites, their first contacts with old labels are the two different chosen ends, and the old bank at those ends avoids every old ordinary site. Thus W still works and
\[
                                F'\le F+2a .                     \tag{2}
\]
In case the old proper prices miss \((a,b)\) and have a high price at least \(b>6a+4\), a surviving component exists by the midpoint argument there. Every such component has minimum \(D'\ge b-2a\), since otherwise a proper passage through the component would extend to an old path in the removed set or the absent band.

A different situation arises on first entering an owner Z off Q. For labels on Q, the segment between them gives **another** exterior option to Z, a singleton of cost at most the span of its contacts. Such a singleton does not automatically provide the inherited width of (1). If the contacts also include old sites off Q, their own closures must be checked separately. A single step can always use one available exterior system with its own debt and width; a large width from one system and low debt from the other are not freely interchangeable.

## 3. Exposure at the new minimum and termination

Fix \(\eta>0\) sufficiently small. Assume \(F\le\eta D\), with D sufficiently large. On any attaining Q, after deleting its open sites use the actual remaining components with their **whole** contact lists. Put \(\kappa\) equal to the minimum, over nontrivial splits of a component's list, of its maximum proper crossing length. There are absolute \(c,c'>0\) such that a fixed fraction at least c of the internal Q sites are full and touch only components with
\[
                               \kappa> K=\lfloor c'D/\ln(2D)\rfloor .   \tag{3}
\]
Use the [local margin and counting inputs](leviathan_exposure.md#3-local-inputs-and-a-direct-proof), as in the [pure site proof of Vivian 859](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-859.md).

For any old label z off Q and any interior position i, every passage from i to z through a component off the open Q costs at least \(\max(i,D-i)\), by extending toward either end on Q. This also precludes a direct edge there at large D. If the component had \(\kappa\le K\), all proper prices would be at most \(2K\) by the maximum triangle, impossible. Thus a cheap component touching a Q interior sees **no old label off Q**. Keep Q and precisely these cheap components meeting its interior, retaining all their incidences. No star at a site inside them has been lost. The only other potential low sites are the ends, the original defect, and the internal Q positions with no retained owner. Indeed a Q chord is excluded by shortestness, as is any nonconsecutive edge to an original end of Q.

Every path between the original Q ends in this retained graph is proper in the original state. Its minimum is D and its best interval excess is less than F. As each simple path uses at most D ordinary excursions, its maximum is at most \(2KD\). The truncation proof now gives
\[
        F+3+\#\{\text{internal full positions with no cheap component}\}
                                      \ \gtrsim\ D
\]
on choosing \(c'\) small enough, proving (3) for fixed small \(\eta\). The argument uses neither a new minimum-order assumption on V nor an upper bound on the number of inherited labels.

In this setting descend by either of the following rules whenever possible.

* After a shortest Q, take any component with minimum \(D'\ge(1+\eta)D/\eta\).
* After removing a low union at \(a\ge D\), take any component with minimum \(D'\ge(F+2a)/\eta\). The gap version in §2 supplies this whenever \(b-2a\) is at least that large.

In either step \(F'\le\eta D'\) and \(W'\ge W\). The number of ordinary sites strictly decreases and the price minimum grows by at least the fixed factor \((1+\eta)/\eta\) when \(0<\eta<1\). Thus the descent terminates, without charging a complete copy of the old boundary as new ordinary volume. With the first step available for every shortest path and arbitrary arity, the terminal alternative has **no component off any shortest passage with such a high all-pair minimum**, and retains (3) with the same coefficients.

At a terminal state an individual very long return may have price far above the shortest price in its own component. Also an old contact can recur in many different components. The argument does not infer that all surviving labels can be visited on one cycle or that a high *maximum* alone pays for another descent.

## 4. Checks

[The interval inheritance controls](leviathan_high_check.py) include exterior prices that traverse **other old labels** and [the high-band transfer](leviathan_high_band.md). The [receipt](leviathan_high_check.txt) counts 7,750 single-passage boundary pairs, 160 missed midpoints and 301 proper lifts. The synthetic systems are for path geometry and order accounting. They are not asserted to be physical first failures.

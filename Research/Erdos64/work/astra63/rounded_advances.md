# Rounding large advances with independent interval corrections

29 December 2026 UTC. In the scope of [unrestricted true pricing](no_raw_prices.md), the bound improves to
\[
                        \boxed{\log_2(2+p)=O(\log_2^2(2M)).}    \tag{1}
\]
Here M, increased to at least three, bounds the maximum logical circumference in every opened atom, and p denotes the length of **any** simple physical path or cycle in the original ordinary body of order below N. No W or V predicate is needed. Physical costs of joins by identification remain zero.

The proof works directly at the scale M. The key change is to bound **summed advances** through a long range of nonplain steps. At the larger scales the price differences available between sparse checkpoints are wide enough to undo all the rounding errors in a pair test. Hence the metric estimate counts advance at these scales without having to pay the logarithm of the advance in its density term. We will also use [alignment across interruptions](interrupted_alignment.md), which needs the sum of the intervening costs.

## 1. Starting chain

Use base-two logarithms. Let \(B=M^2+4\) as in [the original argument](no_raw_prices.md#statement), so a logical path in any opening uses at most B slots. Let R be the maximum physical price of a logical circuit in any opening. Suppose along a contrary sequence
\[
                \log^2(2B)=o(\log R),\qquad R\to\infty.
\]
Put \(Z=B\log(2R)\). Thus \(\log^2 Z=o(\log R)\). By [the maximizing circuit frontier, through (11)](no_raw_prices.md#6-a-maximizing-circuit-cannot-be-too-expensive), there is a chain of at least \(cR/Z\) consecutive maximizing steps, for an absolute \(c>0\). All its advance maxima \(\Delta_i\) sum to at most R. The frontier proof through that point needs only the charged margin, the explicit sum loss and \(\ell\le B\) on a route.

A step is plain if the opening is parallel with just the continuing raw child and its two leads on the chosen branch. An interruption is any other step. Put
\[
        U=2^{\lceil C_0\log^2 Z\rceil},\qquad T=U^3,\qquad H=U^{10}
\]
for an absolute \(C_0\) taken sufficiently large below. In particular \(\log H=o(\log R)\). We will prove
\[
               \sum_{\substack{i\ \rm interruption\\
                                  \Delta_i\le T}}\Delta_i
                              =O(R/Z^6).                       \tag{2}
\]

Recall [the physical caps and reference tracks](no_raw_prices.md#the-clock-for-selected-positions). For a selected step with \(\Delta_i\le T'\), take any actual movement \(u_i\) through its child. There is an integer \(e_i\in[0,u_i]\) and a cap menu \(A_i\). An upper cap at i costs \(a+e_i\), a lower cap costs \(a+u_i-e_i\), for every \(a\in A_i\). Use the lower one at the first endpoint and the upper one at the second. With the intervening advances chosen independently, **every** such sum closes a physical simple cycle. The endpoint movements serve to define the caps and are not used a second time. The cap can be taken as follows.

* If there is no incompatible nonbare slot take a singleton of cost at most \(BT'\).
* Otherwise take the actual incompatible slot translated by at most \(2BT'\) for the connector approaches. Its unshifted maximum is at most R.

The two endpoint tests at a step are alternative uses. They need no joint disjointness with one another. Intermediate substitutions do not use the caps of those intermediate steps.

## 2. Small interruptions

For interruptions of \(\Delta_i\le 8B\) use the reference at the lower price of a pair differing by one or two. The number of these steps with cap maximum at least U is at most
\[
                   O(R\,2^{-c_1\sqrt{\log U}})=O(R/Z^{12})
\]
by [the high cap count (10)](no_raw_prices.md#5-large-caps-on-an-arbitrary-maximizing-chain), with \(T'=8B\) and a large enough \(C_0\). On all other such steps there is an available connector of cost at most U. The number k of these is \(O(R/Z^{12})\) too. Indeed for \(k\ge4\) the [clock estimate (5)](no_raw_prices.md#the-clock-for-selected-positions) gives
\[
             \log(2R)\le C_1(\log(2+8B+U)+\log^2(2R/k)).
\]
Since \(\log U=o(\log R)\) and \(\log Z=o(\sqrt{\log R})\), this suffices, also covering \(k<4\). Multiplying both counts by \(8B\) pays the small part of (2).

## 3. Checkpoints on a larger advance scale

Group the interruptions of \(8B<\Delta_i\le T\) by their dyadic floor t, so
\[
                  4B<t\le T,\qquad t\le\Delta_i<2t .
\]
For each group we construct a new reference, used only for that group. First consider the options on a step of this group using just its original maximizing route. Let u count actual units on that route and let k count all raw children on it besides the continuing child. Then
\[
            \Delta_i=u+\sum_{j=1}^k p_j,\qquad u\le B+k+1,
                  \qquad \sum_j p_j\ge t/4 .
\]
Indeed each slot has at most one more unit than its child count, and each \(p_j\) is positive. Varying just these k independent raw siblings gives total diameter at least \(t/8\) by the charged margin.

In their chain order take the first and then every \((q+1)\)-st step of the group as checkpoints, where
\[
                 q=\lceil C_2(1+\log(2t))\rceil .
\]
For a sufficiently large absolute \(C_2\) the q group steps strictly between successive checkpoints give a full interval of total advances of width at least \(10t\). Apply [explicit endpoint loss](route_trim.md#an-explicit-interval-loss) once to all their indicated siblings. The diameter is at least \(qt/8\), the loss at most \(2^{38}(2t)(1+\lceil\log(2t+1)\rceil)\). Keep other intermediate steps fixed at their maximizing prices. Choose a central integer value for this whole intervening sum, permitting every integer adjustment in \([-4t,4t]\). Realize this value for the reference between the two checkpoints. There is no shared intermediate step between two consecutive such intervals.

At checkpoints use \(u_i=\Delta_i\) and the caps of Section 1, with \(T'=2t\). Write \(F_i\) for the cumulative reference cost before i and put \(x_i=F_i+e_i\). Then \(0\le x_i\le R\), and for checkpoints i and j at rank difference \(v>0\) the following are all true cycle lengths:
\[
               A_i+A_j+x_j-x_i+[-4tv,4tv]_{\mathbb Z}.           \tag{3}
\]
Each intervening gap supplies its correction independently. Checkpoints strictly between i and j are traversed at reference movement. In particular \(x_j-x_i\ge4tv\), since each of the v corrected portions still has nonnegative advance at its lower choice.

## 4. Exact pair tests after rounding

Define
\[
                    y_i=\lfloor x_i/t\rfloor,\qquad
                 E_i=\{\lceil a/t\rceil:a\in A_i\}.
\]
These are distinct positions in \([0,R/t]\) and positive prices. For every pair of checkpoints and \(a'_i\in E_i,\ a'_j\in E_j\), multiplication by t takes **each** integer within v of
\[
                            a'_i+a'_j+y_j-y_i                    \tag{4}
\]
to an actual cycle length. Indeed choose representatives in the two caps. The two ceiling errors together are less than \(2t\), and the difference of the two position errors has absolute value less than t. Even after the deviation vt we are within the adjustment in (3). As t is a power of two, this excludes powers of two at least four throughout the indicated range. No assertion about an actual contracted graph is used.

Let \(k_t\) count checkpoints with \(\max A_i<H\). Take one of their rounded prices each. On this subsequence the available radius in (4) is at least the new rank difference. Apply [the metric estimate](GeodesicContacts.md#a-metric-estimate) with second coordinate zero, error parameter \(2\lceil H/t\rceil+2\), and N there a dyadic integer strictly above \(R/t\) and at most \(2R/t\). The tested integers here are the rounded ones, and every excluded power would have given a true physical dyadic by (3). Thus for \(k_t\ge2\)
\[
             \log(R/t)\le C_3(\log(2H)+\log^2(4R/(t k_t))).
\]
Uniformly in \(t\le T\), \(\log(R/t)\sim\log R\) and \(\log H=o(\log R)\). Hence \(k_t=O((R/t) Z^{-12})\), including the smaller counts.

For every remaining checkpoint write \(r=\max A_i\ge H\). It uses an incompatible nonbare slot since \(2Bt<H\). Its translation is at most \(4Bt\le\sqrt H/2\) eventually. Consequently [the slot half-density bound (8)](no_raw_prices.md#3-quantitative-ascent-to-near-half-density) gives
\[
                     |A_i|\ge r/2-r\,2^{-c_4\sqrt{\log r}}.
\]
Here H exceeds the threshold \(2^{C_8\log^2(2B)}\) by the choice of \(C_0\), and the translation is absorbed as there. With \(s=\max E_i=\lceil r/t\rceil\), every rounded price has at most t representatives. Thus
\[
                |E_i|\ge |A_i|/t
                         \ge s/2-s\,2^{-c_5\sqrt{\log s}}
\]
for an absolute \(c_5>0\), since \(s\ge H/T=U^7\) and the loss of one in rounding is harmless. The constants are independent of t.

Apply [the local three reflections (9)](no_raw_prices.md#4-local-quantitative-three-reflections) to the rounded positions and menus at each dyadic floor b of s, decreasing \(c_5\) again for that formulation. Its hypothesis at a pair is (4) with zero deviation. Since \(r\le R+4Bt\), we have \(b=O(R/t)\). Cover the position range by \(O(R/(tb))\) windows of b sites. The resulting count on this floor is \(O((R/t)2^{-c_6\sqrt{\log b}})\). Summing over dyadic \(b\ge U^7/2\) gives \(O((R/t) Z^{-12})\) upon fixing \(C_0\) sufficiently large. Indeed the sum over binary exponents at least a has size \(O(2^{-c_7\sqrt a})\) for a smaller absolute \(c_7>0\).

Each checkpoint accounts for at most \(q+1=O(\log(2t))\) group steps, including the possible unfinished block. Multiplying by \(2t\) and summing the two counts over the \(O(\log(2T))\) groups costs
\[
                   O(R Z^{-12}\log^2(2T))=O(R/Z^6).
\]
Together with Section 2 this proves (2).

## 5. Finish by alignment across small interruptions

Return to the original chain. Delete every interruption of advance above T, leaving at most \(1+R/T\) runs in which other interruptions are still present. By (2), the number of plain sites in total is \(\Omega(R/Z)\).

Use the original advance two at every plain step. Its opposing menu is a unit or offers both an even power and a price one more than a power by [the plain comparison](general_pole_geometry.md#a-maximizing-descent). On the **whole** chain count as unserved the plain sites where the opposing maximum is at least U. With any fixed other reference advances, [the high cap bound (10)](no_raw_prices.md#5-large-caps-on-an-arbitrary-maximizing-chain) at \(T'=2\) shows that their count is \(O(R/Z^{12})\). This need not use any of the preceding rounded references.

In each run the actual intervening interruptions admit two prices differing by one or two. Their larger prices sum to at most the amount in (2), over all runs together. The genuine nested cycle test allows every choice of these prices between served plain sites. By [interrupted alignment](interrupted_alignment.md#1-data-and-conclusion), the total number of plain sites is at most
\[
             O\!\left(\log^2(2U)
                   \left(U(1+R/T)+R/Z^6+R/Z^{12}\right)\right)
                                  =o(R/Z),
\]
a contradiction. Thus \(\log(2R)=O(\log^2(2M))\).

Every slot is on an opened logical circuit, and any root passage uses at most B slots. With terminal maximum at most BR, [the physical path estimate](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) proves (1) on paths and then on cycles by deleting one edge. This conclusion also bounds \(K\le\max(3,R)\) in [the minimum-scale argument](section_prices.md). It supplies no absolute bound on M.

This is a written argument conditional on the indicated earlier inputs. Separate [controls](check_rounded_advances.py) and [receipt](check_rounded_advances.txt) test independent corrections, representative choices, the rounding radius, and diameter accounting. They are not a formal certification of the graph or asymptotic steps.

# Counting many small trees together, up to a third power of prices

2 January 2027 UTC. This removes one further factor of k from the charge for fully occupied short components in [the simultaneous threshold proof](shared_cheap_full.md). It compares different trees by a single fixed reversal. No normalization by a difference gcd and no longest-path hypothesis are needed.

## 1. A forest at a cap

Take a simple path P and a family of a disjoint trees, each meeting P only at its leaves. Each designated position of P is a leaf in exactly one tree. We count N such positions. We may keep just the minimal subtree on the designated leaves of each tree, allowing also a single site. Distances between positions are counted in actual P edges. The **ranks** of the N leaves in P order are used only for dividing their number.

For \(s\ge0\) let \(D_s\) contain the possible length changes, relative to P, of all simple paths between the same ends using only P and at most \(2s\) tree turns. Each turn is a path between two different designated leaves of one tree, entirely off P internally. Unchanged P portions can be reversed. Put
\[
           r=\max\{l\ge0:\ |D_s|\ge s+1\ \text{for all}\ 0\le s\le l\}.
\]
Thus \(|D_1|\le r+1\) (use \(|D_{r+1}|\le r+1\)). The finite result is
\[
                         \boxed{N\le C(r+1)(r+a)}                \tag{1}
\]
for example with \(C=10^6\). In particular if all new costs through \(2k\) turns, with k a positive integer, give at most k prices, then \(N\ll k(k+a)\). Only \(2kL\) edges outside P can be needed when the individual tree turns have length at most L.

The [centroid bound](shared_cheap_tree.md#1-a-capped-count-for-a-tree) applies to a single tree here. The rank used in that proof is no larger than r since its allowed choices are a subset of these choices at every s. Thus each tree has at most \(56r^2+2\) designated leaves. This proves (1) for \(r<100\), by summing over a. For the induction on N we may take \(r\ge100\) and suppose
\[
                               N>C(r+1)(r+a).
\]

## 2. A balanced span

Suppose two leaves of one tree T at positions b,c with \(b<c\) enclose, including endpoints, \(wN\) designated positions with \(1/5\le w\le4/5\). Fix the tree turn between b,c. Drop the leaves of T **from this central interval**. Also drop from it every leaf x whose own tree has some designated leaf y outside \([b,c]\).

There are at most \(2(r+1)^2\) additional drops. For \(b<x<c<y\), write A for the fixed change using the T turn alone and B for the change using the x,y turn alone. Using the turn from b to c, P backwards from c to x and the turn from x to y gives change
\[
                             A+B+2(c-x).
\]
This is a simple path, since the two trees are disjoint. Both B and the displayed value are in \(D_1\). Since A is fixed they determine x. The case \(y<b<x<c\) pays similarly with \(x-b\) in the overlap. In particular a single exterior leaf can be used in many of these separate tests.

The remaining \(N_1\) leaves inside the interval have their trees wholly represented there as to designated leaves. For a second list keep the larger of the two exterior sides, including all its designated leaves. Its size \(N_2\) and the first size satisfy
\[
                    N_1\ge (w-0.001)N,\qquad
                    N_2\ge (1-w)N/2 .
\]
Indeed the total charge from T and from the two-element tests is at most \(56r^2+2+2(r+1)^2\), well within the first allowance. Lists use disjoint trees and disjoint path intervals.

## 3. No balanced span

Suppose no span in §2 is available. Keep the first \(\lfloor2N/5\rfloor\) leaves as one list. From the last \(\lfloor2N/5\rfloor\) leaves discard every leaf whose owner is represented on the first list. For each discarded position x there is a leaf y of its tree on the left, so their inclusive span has more than \(N/5\) leaves. Thus it has more than \(4N/5\) leaves. In particular x is within the last \(\lceil N/5\rceil\) leaves of the entire list. The two remaining lists again have disjoint intervals and disjoint owner sets, with
\[
                   N_1\ge 2N/5-1,\qquad N_2\ge N/5-2 .
\]

## 4. Combining the smaller budgets

In both cases
\[
                          \sqrt{N_1}+\sqrt{N_2}
                                            \ge1.05\sqrt N.
\]
For §2 check the endpoints of the concave function \(\sqrt{w-0.001}+\sqrt{(1-w)/2}\). For §3 the rounding is harmless since the putative N exceeds \(10^6\).

Take the two actual intervals with their retained subtrees, writing \(r_i,a_i\) for their parameters. Then \(a_1+a_2\le a\), \(r_1+r_2\le r\). The latter follows by splitting every integer \(0\le s\le r_1+r_2\) as \(s_1+s_2\) within the two budgets. All choices combine physically in the two disjoint intervals at at most \(2s\) turns. Ordinary sumset addition yields at least \(s+1\) distinct total prices. In particular this induction does not assume that a path using a turn spanning the entire central interval can also traverse something in its open interior.

By induction and Cauchy–Schwarz,
\[
 \sqrt{N_1}+\sqrt{N_2}\le
                 \sqrt{C(r_1+r_2+2)(r_1+r_2+a_1+a_2)}
                 \le\sqrt{C(r+2)(r+a)}<1.05\sqrt N
\]
since \(r\ge100\). This proves (1).

## 5. The low components occupying all ordinary stars

Use [the one-threshold test](shared_cheap_full.md#3-no-lower-threshold-for-the-later-rounds), changing \(h\) below, and all its graph, rank and order hypotheses. At one node, fix one outcome of [case 4](cheap_branches.md#low-crossing-component-at-x) for each start of that type. Consider first those with every ordinary star present and full. Their U are **entire components of \(X-V(B)\)**, because every incident edge has been retained and all exterior labels belong to B. Thus identical components can be counted once, and different components here are disjoint. We may count a component using just one of its assigned starts, since all incidences at its open sites are present and each of its chosen contacts is an actual one.

Apart from \(O(1)\) components of excessive order, each different such U yields a powered record through length \(2t\). This is [the all-label opening](cheap_branches.md#low-crossing-component-at-x) at any one of its starts. The records can use old labels but are private off B. Hence the number a of different full components, including the order exceptions, satisfies
\[
                                 a\ll_h k\ln(2r)\ln(2t)
\]
by [the short record bound](shared_cheap_full.md#1-a-bounded-expenditure-on-short-records).

Inside each such U take a breadth-first tree from its selected first neighbor. The U-radius is at most \(2t\) by the case 4 distance calculation, including the order exceptions. For each assigned start in this component include one incident edge to the start, making it a leaf, and prune unnecessary branches. All these starts are on the same u,v path R through the latest ear. Their trees have leaf distances at most \(4t+2\), meet R only at their assigned leaves, and are disjoint. No assumption that the tree between these feet contains a power record is needed. In (1) use R as the reference path and these trees. Costs with \(2k\) turns fit the price cap by \(2k(4t+2)\le12kt\). Thus **the total number of starts** of this full type at one node is
\[
                                  O_h(k^2\ln^2(2r)).              \tag{2}
\]
We did not keep only a separated sublist of the full type and then pay \(k^2\) for every member.

For the remaining case 4 starts keep the original separated sublist. Each selection still costs \(O(k^2)\) starts by the one-tree bound. Every selected U has a missing incidence or a low site. Their rank and z charges are unchanged. The full type counted separately above does not need to be put in the rank graph at all. Even if a different chosen U intersects material used in (2), the price tests and the rank tests are separate.

## 6. A third power with constant-size neighborhoods

Take \(0<\theta<1/3\), \(k=\lfloor r^\theta\rfloor\). Choose a fixed integer \(h\ge5\) large enough that
\[
                    1-\theta+(h-1)(1-3\theta)>q .
\]
Keep \(t=\lfloor r/(10^{20}(h+1)k)\rfloor\). Use the single generator threshold \(D=r\) throughout as in [the earlier improvement](shared_cheap_full.md). Case 1, the incomplete part of case 4 and case 3 are unchanged. Case 2 uses \(O_h(k\ln^2(2r))\) starts by the short record count and a factor two for the tips. By (2), for levels \(1\le j<h\) we therefore have
\[
              b_j t\ll_h k^2\{b_{j+1}+b_j\ln^2(2r)
                                            +1+z+\tau_r\}.
\]
The term \(k^2\ln^2(2r)\) is \(o(t)\). With \(a=k^2/t\) in the recurrence, \(a^{h-1}/t\ll r^{-q}\) by choice of h. Thus the original geodesic step and the final disjoint first \(t-1\) sites give
\[
                            b_0 r\ll_{h}1+z+\tau_r+n r^{-q}.
\]
The ratio \(n r^{-q}\) is absorbed by the earlier right side in the original polynomial test. No part of the proof asks for simultaneous use of all paths in an ear tree.

For the protected windows, increase each of the two buffers to \(20(h+1)r\) and allow new sites within \(10(h+1)r\) of the central r steps. The first geodesic test is still on those central r sites. All uses in the previous neighborhood proof cost at most \(4hr+O_h(t)\) away from that central piece. The entire reference section now has \(C'_h r=(40(h+1)+1)r\) edges. Increase the base allowance in the two counts accordingly. The cap \(10^6(h+1)^2r\) still more than covers \(C'_h r+4hr+\max(1000(h+1)kt,r)\). Each activated replacement avoids the longer geodesic outside its section, and the new supports for different sections are disjoint.

Use [the cheap seed addition](cheap_seed.md#2-three-kinds-of-alternatives-on-the-same-window) with these section lengths and with \(C'_h\) now fixed. In the central D steps there are at least \(D/(2C'_h r)\) complete sections eventually. Require fewer than \(D/(20C'_h r)\) failures in each of the count, unit and rise tests, by increasing the coefficient defining r and reducing the allowed z fraction accordingly. The same rank estimates apply with these fixed coefficients. At least \(D/(4C'_h r)\) sections pass all three tests, giving total width at least \(D/(4\cdot10^4 C'_h)\), and endpoint losses \(O_h(r^{2-\theta})\) as before. Thus an intrinsic seed with a fixed positive gain depending on h and arbitrarily small fixed starting loss holds at the scale
\[
       \boxed{\displaystyle
           T_\theta(n)=n^{(2-\theta)/(q+2-\theta)}
                       \ln^{(2q-1)(2-\theta)/(q+2-\theta)}(2n),
                   \qquad 0<\theta<1/3 .}
\]
Both the [factor-two recursion](expander_sphere_middle.md) and [the strict weighted recursion](shared_weighted_spheres.md) work with this seed at their respective additional hypotheses. In the latter use a smaller fixed \(c_0\) according to h. The rank comparison still holds since \(\theta<1\). At \(q=2\), any fixed distance power **above \(5/11\)** suffices by absorbing logarithms. At general q the infimum of these powers is \(5/(3q+5)\). The threshold and constants for h are fixed before taking an order limit.

## 7. A genuine sparse tree control

A near-linear bound on arbitrary single trees measured just by the number k of different terminal prices is false. Let A consist of all integers with d base-ten digits in \(\{0,1,3\}\), allowing leading zeroes. Then \(|A+A|=6^d,\ |A-A|=7^d\). There is no digit collision since the respective digit ranges have diameter at most six. For each difference choose one representing pair \((a_i,b_i)\) and put a distinct leaf at rail coordinate \(x_i=C+3(a_i-b_i)\), with a fixed translation C making all sites positive. Connect it to a single off-rail center by a private path of length \(3(a_i+b_i+1)\).

A simple rail-end path uses at most one tree turn since every turn uses the center. At \(x_i<x_j\) its change is \(6(a_i+b_j+1)\), giving at most \(6^d+1\) total different prices, despite \(7^d\) leaves. All changes are positive, so even a geodesic reference rail is possible. Every simple cycle has length \(6(a_j+b_i+1)\), hence is not dyadic. The open arms contain unprotected bivalents. This controls a bare argument based solely on the terminal count, without excluding stronger bounds using difference sets, other independent price banks or full-star requirements.

[Finite controls](shared_cheap_check.py) and [receipt](shared_cheap_check.txt) cover 23,338 simple forest paths, 4,092 diagonal paths, 4,470 reversed equal-span pairs and 59,850 comparisons on the sparse tree example. They are separate from the asymptotic branching proof.

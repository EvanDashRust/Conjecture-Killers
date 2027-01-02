# One internal receiver gets nearly a full price of disjoint short activated arms

2 January 2027 UTC. In [the marked bin alternative](shared_rank_arms.md) two cheap routes were retained while a third route was expensive. The gate times of both optimal flows force the landing sites into an ordered list on one of the other two paths. A third path and the cheap flanks then supply a return for the alternating traversal. This removes the square-root loss on a **single actual receiver**.

## 1. Statement

Use all the hypotheses of [the activated arm test](shared_rank_arms.md#1-statement). Thus X is 2-connected, simple and dyadic-free of order \(n\le 2N\), with the strict one-defect comparison, subpower original low count, rank and bisection inputs, the private network test, unit survival and the affordable rigid extraction. In a connected genuine open region U with two exterior labels, all open stars full, strict closed order below N and a true exterior bypass, suppose
\[
         D\ge n^a,\qquad \max\mathcal L(U)\ge D,\qquad
         \mathcal L(U)\cap[1,D]\ \text{has no integer interval
                                           of width }k=n^{o(1)}
                                                                    \tag{1}
\]
for fixed \(a>0\).

For every fixed positive integer h some actual site \(y\in U\) receives
\[
          \boxed{\qquad D^{1-o(1)}\ \text{short activated arms}\qquad}    \tag{2}
\]
from distinct sites of one simple physical path in U. Their supports are disjoint off y. Each has h independent unit changes at the same pair of ends in a bounded full private network, and all supports including those choices have order \(n^{o(1)}\). The arms miss the path internally. They can be taken with the path itself missing y by passing to one side of y if necessary. In particular
\[
                             |N_X(y)\cap U|\ge D^{1-o(1)}.        \tag{3}
\]
No degree bound outside U enters the count. In an edge-minimized minimum all but possibly one of these neighbors are cubic. Different disjoint U require different receivers, even if the exterior labels of the regions agree. Consequently at every fixed degree exponent below one the interval width through D has a positive power lower bound when applied with the corresponding fixed maximum-degree margin **inside U**. Indeed failure of any such power gives the sequence (1).

We use only the elementary marginal-flow certificate and the short-exit inputs of the cited calculation. The [linkage test at unrestricted degree](timed_linkage.md#1-result) still has its separate concentration alternative. The proof here uses the extra two cheap paths in an exposed rigid opening and gives no general exclusion of all high receivers.

## 2. The two bin outcomes

Retain the notation of [the bin proof](shared_rank_arms.md#2-a-dense-pair-of-bins-gives-a-long-geodesic). Take \(0<\eta<1/4\) fixed, \(\theta=1-2\eta\), \(B=\lfloor D^\theta\rfloor\), \(l=12k+1\), \(r_0=n^{o(1)}\) its short support bound at h, and \(t=\lceil10r_0^2\rceil\). Increase k to at least two. In the 3-connected simple skeleton T write e for the marker, P for the exhibited logical terminal route of length \(m\asymp D^{1-\eta}\), and \(R=n^{o(1)}\) for the uniform upper bound on minimum physical prices of links including the actual exterior price. Every simple route between the marker ends in \(T-e\) of at most \(J=\lfloor D/(4R)\rfloor\) edges uses fewer than k marked links. The marks are the nonbare links other than e. Use a maximal packing of marked P ears through t.

Without a pair of disjoint B-site bins joined by \(l^2\) packed ears, the [sparse wave](shared_rank_arms.md#4-actual-lifts-in-the-sparse-case) gives at least \(D^{1-\eta-o(1)}\) arms to at most \(D^{\eta+o(1)}\) actual sites. Therefore one site receives \(D^{1-2\eta-o(1)}\) arms. Their starts lie internally on a lift of P and their supports remain inside the occurrence. If y is on the path, at least half the starts are on one side, which suffices. The intervening path from the first to the last of these starts uses neither pole of the occurrence.

Otherwise we have the following data.

* A genuine 2-connected subgraph F of \(T-e\) using the two bin rails and l marked ears, with at least two sites on P and \(|E(F)|\le2B+lt\).
* Two distinct nonadjacent sites a,b of F. At actual minimum link prices, the minimum total price \(m_j\) of j internally vertex-disjoint paths between a,b in T obeys
\[
       m_2\le R(2B+lt)\le D^{1-2\eta+o(1)},\qquad
       m_3>\left\lfloor J/(1600l^2)\right\rfloor
                                      \ge D^{1-o(1)} .           \tag{4}
\]
  These facts follow by [protecting just the marked-edge ends and their tips](shared_rank_three.md#3-only-the-marked-anchors-need-three-disjoint-repairs), since both P flanks still fit the cost test.

All ordinary links have private realizations with different logical links disjoint off their poles. Use one minimizing realization per link and one least real exterior for e. Distinct paths of one linkage thus lift with disjoint interiors. We do not assume the paths of two different linkages to be disjoint.

## 3. A common clock on both linkages

Take an optimal two-path flow with paths \(B_1,B_2\), and the optimal three-path flow obtained by shortest residual augmentation with paths \(Q_1,Q_2,Q_3\). Use the same letters for physical lifts. Take \(Q_1\) of greatest physical length M among the three. Put \(H=m_3-m_2\), so \(H\le3M\) and \(M\ge D^{1-o(1)}\).

Apply [the marginal proof](shared_rank_three.md#2-a-path-equal-to-its-own-distance) on T with minimum link prices, using nonnegative gate delays \(\lambda_v\), zero at a,b. Recall two properties needed for both flows.

1. A positive delay can occur only at an internal site of one of the two old paths that also lies on one of the three new paths. Indeed its old gate was saturated and its residual reverse arc was not tight, so augmentation cannot release it.
2. **Each of the five paths has augmented duration H** when every logical site visited pays its delay in addition to link prices. The used ordinary arcs have tight potential differences, even for the old flow, since they were used in an optimum just before or just after the augmentation and have unlimited capacity. A gate in either flow has nonnegative potential increase by its residual reverse arc in that flow. Thus the changes telescope exactly. Every a,b path has at least this duration by the same inequalities.

Give all nonskeleton sites delay zero. For each actual vertex v of X let \(a_v\) denote the least duration from a up to arrival at v, excluding v's delay, and put \(b_v=a_v+\lambda_v\). Each ordinary physical edge costs one. These times apply throughout X. In fact every true simple a,b path projects to a logical path at no larger augmented cost by reading successive T visits, exactly as in [the distance comparison](shared_rank_three.md#4-a-full-price-application-to-an-exposed-rigid-opening). The only positive delays are at genuine T visits. The physical distance in duration to b is therefore H, attained by all five paths. Each prefix is shortest. Along any of these paths the closed intervals \([a_v,b_v]\) of positive-duration gates alternate with runs of unit physical edges, the latter having actual time one apiece. Arrival times strictly increase. For any physical edge uv we have
\[
                         a_v\le b_u+1,\qquad a_u\le b_v+1 .
\]

Let S consist of the positive-delay sites off \(Q_1\). In \(X-S\) this path is a geodesic of physical length M by (3) of the marginal proof, since any path avoiding S pays added delay at most the sum on \(Q_1\). Its ends have a true competitor before deletion at cost at most \(m_2\). By [the activated exit test](shared_rank_three.md#1-a-physical-angular-test-allowing-an-arbitrary-short-competitor) there are \(\gtrsim_h M/r_0\) short activated arms from different sites of \(Q_1\) to S, disjoint off S and otherwise off \(Q_1\cup S\). As in [the internal restriction](shared_rank_three.md#4-a-full-price-application-to-an-exposed-rigid-opening), take the starts on one internal portion of \(Q_1\), with all supports strictly within the occurrence. In particular the exterior marker path is never used by an arm.

## 4. At a typical start, both other paths are at old gates

Let E be the union of the closed time intervals of traversal of the unit physical edges on \(B_1,B_2\), endpoints included. Thus E is a union of at most \(m_2\) closed unit intervals, and it contains 0 and H. Discard arm starts x at which the arrival time \(t_x=a_x\) is within \(3r_0+3\) of E. This costs at most
\[
                         O(m_2(r_0+1))=o(M/r_0)
\]
starts, because arrival times on \(Q_1\) are distinct integers and (4) has a fixed power margin.

At any remaining start, the entire time neighborhood of radius \(3r_0+3\) is inside the interiors of two different gate intervals, one on each of \(B_1,B_2\). The start itself has zero delay, since every positive gate on \(Q_1\) is old and its arrival time belongs to E. Neither of the two indicated gates can occur on \(Q_1\), which is at x at the stated time. They occur on different paths of \(Q_2,Q_3\) by the common clock.

Take a chosen arm at such a start. It avoids all positive gates before the last site, since it avoids \(Q_1\cup S\) after the start. The edge inequalities show that the times of every internal arm site lie within \(r_0\) of \(t_x\), and the final site's interval meets this time range. Thus the final site is one of the two indicated gates. Also, no internal site of the arm can lie on **any** of the four paths \(B_1,B_2,Q_2,Q_3\). Throughout the neighborhood these paths have only the two gates present. The argument applies to either chosen price individually.

Every remaining start is a logical site. Otherwise it lies inside a slot of \(Q_1\) and the arm must first hit one of its two poles to get to S, a prohibited visit to \(Q_1\). Every fixed arm realization projects to a path with a marked edge. Indeed its bounded private network lies inside a nonbare expansion by [the mixed-loss argument](shared_rank_arms.md#4-actual-lifts-in-the-sparse-case), and the arm between skeleton sites has to traverse that expansion. These assertions concern the actual terminal pair of the arm.

## 5. An alternating traversal and its third return

Use a time band of width \(W=\lfloor J/20\rfloor\). We prove that at most \(8k\) different gates in S can receive the remaining arms in one such band, where the band is tested on the **starting times**. Otherwise on one of the two paths, say \(Q_2\), choose \(4k\) different receiving gates. Fix one arm to each and write
\[
                             (x_i,v_i),\qquad 1\le i\le 4k
\]
for their starts and final sites in increasing starting-time order. They are in the indicated order on \(Q_1,Q_2\), since the distinct intervals of the \(v_i\) on \(Q_2\) each contain their respective starting times in their interiors. Let \(w_i\) be the other old gate present at that time. These lie on \(Q_3\) in nondecreasing order. In particular \(w_1=w_{4k}\) is allowed.

Take the following closed route at one fixed realization of each arm.

* Begin at \(v_1\), go to \(x_1\), use \(Q_1\) to \(x_2\), then its arm to \(v_2\). Alternate the joins \(v_{2j}\) to \(v_{2j+1}\) on \(Q_2\) and \(x_{2j+1}\) to \(x_{2j+2}\) on \(Q_1\), crossing the corresponding arms. End this portion at \(v_{4k}\).
* Use the old suffixes from \(v_{4k}\) and \(w_{4k}\) to b, joining there. Use \(Q_3\) back from \(w_{4k}\) to \(w_1\), taking the trivial portion at equality. Join \(w_1\) to \(v_1\) by the old prefixes through a.

This is a simple physical cycle. Here is the intersection check. The active arms miss every other rail internally by §4 and have pairwise disjoint supports off their different last sites. The retained portions of the three new paths are internally disjoint, and do not use a or b. The old prefixes use two different old paths and so meet one another just at a. Before their last gates all their sites have intervals ending **strictly before** \(t_{x_1}\). Apart from the final gates, the old suffixes through b have intervals starting **strictly after** \(t_{x_{4k}}\). The three middle routes on the new paths lie between these times except for the indicated boundary gates. Neither old prefix nor suffix can have another meeting there. On each old path the first gate in the construction is weakly before its last gate, even if the two old paths change their roles between ends. At a coincidence it is necessarily \(w_1=w_{4k}\), and just that one site joins the two portions. This verifies the assertion without treating an intermediate swap as a simple cycle.

Each new path contributes at most W ordinary edges, by summing its disjoint portions and using the augmented time between the two extreme selected positions. For \(Q_3\) the count begins after the first gate and ends before the last one. The old portions together use at most \(m_2\) edges and the arms at most \(4kr_0\). Thus the cycle has length at most
\[
                            3W+m_2+4kr_0 .
\]
Its projection to T is a simple cycle with at least \(4k\) marked edges. It has many distinct T sites by the chosen arms. Consecutive visits are linked by real slot or exterior passages, and no projected edge or site can recur.

Both a and b are on this cycle and in the 2-connected F. Hence the cycle gives a forbidden terminal route. If e occurs, open there. With two or more P hits use the extreme hits in P order and the better arc. Otherwise take two disjoint paths within F from a,b to different P sites, possible by 2-connectivity, allowing trivial paths. Stop at the first P hits and start at the last cycle visits before them, using a common hit as a trivial path if needed. When there is a single P hit of the cycle, use just it and a trimmed approach avoiding it. With no P hit use both. In every case the resulting flanks and the arc with more marks give one simple terminal path. It has at least k marks and logical length at most
\[
                    m+|E(F)|+3W+m_2+4kr_0<J
\]
eventually. This contradicts the exposed route condition and proves the band bound.

## 6. Quantifiers and scope

There are at most \(1+\lceil H/W\rceil=O(1+M/J)\) time bands. Thus some actual y in S receives at least
\[
                       \gtrsim_h\frac{M}{r_0 k(1+M/J)}
                                       \ge D^{1-o(1)}
\]
arms from one band. Their starts occupy a single subarc of \(Q_1\) of length at most W, since traversal time dominates actual price. Keep the path from first to last start. This arc is geodesic in the physical deletion of S. The supports are disjoint off y and internally off this path. This proves the dense alternative.

For each fixed \(\eta\) the two alternatives give at least \(D^{1-2\eta-o(1)}\) arms, with a common fixed h. Taking successively smaller fixed \(\eta\) gives (2). No simultaneous application of the threshold at an unspecified varying \(\eta\) is needed. There is no assertion about realizing visits to the common vertex more than once on one cycle.

[Finite checks](shared_rank_clock_check.py) and [receipt](shared_rank_clock_check.txt) test the shared gate times, the alternating joins including repeated third gates and changing old-path assignments, and the counting thresholds. The minimum-flow step also uses the [rank tests](shared_rank_three_check.txt).

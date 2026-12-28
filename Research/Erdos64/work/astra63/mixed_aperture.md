# A mixed three-zone test with a linear aperture

Use the physical setting and four simple-circuit tests of [Pass 381](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-381.md) and [Pass 385](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-385.md). The choice of which contact test to use is now **independent on each contact**. The allowed signed-cost bound is linear in the common power P. The resulting path bound depends only on the maximum logical arm length k, even if some allowed contact lengths grow with P.

Take internally disjoint private logical arms between u and v, each of at most k slots. Each arm A has chosen sum interval \([P+s_A,2P-\delta_A]\) from its weak slots and bare units, where \(P\) is one common power, \(s_A,\delta_A\ge1,\ 2s_A+\delta_A\le k\). A weak slot offers \([l,2l+1]\), a bare one the unit. Assume all simple cycle substitutions avoid dyadics. Write
\[
                   Q=P/2,\qquad \tau=P/2^{20},\qquad k\le\tau .
\]
In particular \(\tau\) is an integer. Assign a contact to the regulated family if **either** of the following holds.

1. A fixed true realization costs at most \(P+\tau\).
2. It offers a genuine independent interval \([c,U]\) of signed cost \(2c-U\le\tau\).

A contact is a simple path between internal sites of two different arms, with open support off the entire family, avoiding u and v. These tests allow variable true prices and true slot choices. A contact with at most \(\tau\) bare logical edges is regulated by its chosen interval, even with arbitrarily many active slots. Hence an unregulated contact uses more than \(\tau\) bare logical edges **and** has every true price greater than \(P+\tau\).

## The short fixed window

We first show that on **any** actual passage between feet of two different arms A,B, avoiding u,v and internally missing A,B and a third reference arm T, no price q satisfies
\[
                          2k\le q\le P-2k .                    \tag{1}
\]
This applies even if other family arms are used internally. Write \(x,X\) and \(y,Y\) for lower and upper chosen prefix prices from u on A and B. Before adding q, the two mixed circuit lows are
\[
       2P+s_B+s_T+x-y,\qquad 2P+s_A+s_T+y-x .
\]
They are at most \(3P+3k/2\). The two corresponding upper ends are \(4P-\delta_B-\delta_T+X-Y\) and \(4P-\delta_A-\delta_T+Y-X\). For \(q\le P-2k\) the two translated lows are below \(4P\). Thus the translated uppers must both be below \(4P\). Summing gives \(2q\le\delta_A+\delta_B+2\delta_T-2<4k\), proving (1).

## Price zones for both tests

A zone is an index \(z\in\{0,1,2\}\) with prefix low near \(zQ\). Put \(E=10(k+\tau+1)\), \(B_0=1000(k+\tau+1)\). We have \(Q>170B_0\). All feet used below are within \(3E\) of their assigned zone. The zones are therefore unique.

* In test 1 with \(q\le P-2k\), (1) gives \(q<2k\). Such a singleton interval has signed cost at most \(2k\). To avoid requiring \(2k\le\tau\), use directly the cheap-price proof of [Pass 385, Section 2](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-385.md). More explicitly, each of its four translated circuit lows differs from its preceding power by at most \((q+3k)/2\). The mixed powers are at least P and sum to \(4P\) up to an error below \(12k\), so both equal \(2P\). This gives \(|x-y|\le 6k\). The other two powers sum to \(2P\) up to less than \(12k\). If both are at least \(P/8\) they must both equal P. Otherwise the larger is \(2P\), the smaller below \(12k\). Therefore both x and y are within \(3E\) of the same zone. Use the actual fixed price as a mass-zero contact.
* In test 1 with \(P-2k<q\le P+\tau\), consider the larger mixed low before q, which is at least \(2P\). Its upper after q is greater than \(4P\). Avoidance requires the translated low above \(4P\), so \(|x-y|>P-\tau-k\). Thus the two zones are opposite extremes. This is fixed mass two, with \(|q-2Q|\le2\tau\).
* In test 2 apply the seven-phase comparison of Pass 381 with \(t=\tau\), licensed by \(P>64E\). It gives a same-zone low \(c\le2E\), an opposite-extreme low within E of P, or a same-extreme low within E of \(2P\), always with feet in the asserted zones. For the same-zone small low use (1) to obtain \(c<2k\), fixed at that low. For the opposite extremes retain just the actual low as fixed mass two. For the last type retain its interval of mass four, with low at most \(4Q+B_0\) and upper at least \(8Q-B_0\).

Now project any bank of regulated contacts with pairwise disjoint open interiors to their arm pairs. On an arm-simple projected path use each actual intermediate arm subpath between the two feet, trivial for a repeated foot. The physical path is simple by the distinct arms and disjoint open supports. Turns between zones \(i,j\) use mass \(d=|i-j|\), with chosen interval low \(\le dQ+B_0\), upper \(\ge2dQ-B_0\). For equal zones retain the lower cost, between zero and \(B_0\). At path endpoints of zones i,j, the four possible closing intervals through A,B and a spare T have the corresponding base masses
\[
                      b=i+j,\quad4-i-j,\quad4+i-j,\quad4-i+j .
\]
Their lows are at most \(bQ+B_0\), uppers at least \(2bQ-B_0\). These errors follow from the prefix bounds and the signed cost at most k in absolute value on every selected arm portion.

## At most four mass units by direct comparison

We claim every arm-simple projected path has length at most \(10k\). This is automatic with at most \(10k+1\) arms. With at least \(10k+2\) arms every path of at most \(10k\) contacts has a spare reference.

First consider consecutive mass-zero contacts with zero-mass intervening turns. A run of \(2k\) contacts is impossible. At its first prefix of actual price at least \(2k\), the price is at most \(4k+B_0\le P-2k\), contradicting (1). The same argument puts the **total price** of each shorter such run below \(2k\), using the bound on the final increment. This replaces the quadratic cost charged by multiplying the maximum length of a run by its maximum single-step cost.

There is no turn between adjacent zones. In its pair of consecutive contacts one touches the middle zone and must be cheap. The other's mass is zero, two, or four. Including the turn, the normalized low and high masses \((r,R)\) are respectively \((1,2),(3,4),(5,10)\). The endpoint base choices always include 1, 3 and 5. Use \(b=5,3,1\) respectively. For each choice \(r+b<8<R+2b\). Actual errors are below Q, so \(8Q\) is attained.

A path entirely at the middle has mass zero. On an extreme-zone path every positive contact or turn contributes two or four units. Stop at the first whole-contact prefix whose total mass r exceeds four. The earlier total is at most four, so there are at most two earlier positive events and three zero runs. The prefix length is at most \(3(2k-1)+2+1=6k\), within the spare-reference allowance. Write R for its normalized upper mass, using turns at doubled mass, fixed flips unchanged, and each mass-four contact doubled. If r is six or ten the endpoints are opposite, and when r is eight they are equal.

* At \(r=6\), take \(b=6\), giving \(12<16< R+12\).
* At \(r=8\), take \(b=4\). Here \(R>8\). Otherwise only fixed flips contribute positively and the first excess over four is six. Thus \(12<16<R+8\).
* At \(r=10\), take \(b=2\). The final step requires a mass-two turn and a mass-four contact, giving \(R\ge16\). Hence \(12<16<R+4\).

To check the rounding in these comparisons there are at most four positive events, at most five zero runs, and at most eight additional zero turns adjacent to positive contacts. Including the closing error, \(18B_0<Q\) pays for all of these. Each positive term has at most \(B_0\) error in the required direction. The zero runs cost below \(2k\) apiece, and zero turns at most \(B_0\). Thus \(16Q\) is an actual power on a simple physical cycle. This is impossible. Without such a prefix the total mass is at most four, proving the length bound as well.

## Unregulated transitions in the return core

Let S include u and v and let F be the residual logical graph after deleting S. Let T be the surviving internal sites of the family. On any simple path in F record visits to T in order. A transition is the subpath between consecutive visits belonging to different arms. Its interior avoids all family sites and both labels. The trace of a consecutive regulated portion is connected, has maximum degree at most \(2(k-1)\) and every arm-simple path has at most \(10k\) edges by the preceding proof. Indeed transitions on a single underlying path have disjoint open supports. A projection path may always use the canonical actual turns on distinct intermediate arms, irrespective of any extra visits on the original path.

Put
\[
            t=(k-1)\left(1+2k\sum_{j=0}^{10k-1}(2k-1)^j\right).
\]
By a breadth-first tree the regulated portion visits at most t members of T. If at most a unregulated transitions occur on every residual path, then every such path visits at most \((a+1)t\) sites of T. More importantly, take b to be the packing number of vertex-disjoint unregulated transitions over **all** residual paths. By [the weighted return cut](weighted_return_cut.md), T is excluded from the return core of q disjoint bases at cost at most
\[
                 qt+(t+1)b+4Ct^2q+16Ct^2(t+2)b,
                      \qquad C=2^{27}.                           \tag{2}
\]
This is linear in the number of independent exceptions at fixed k. Each exception consumes more than \(\tau\) bare slots and every realization costs more than \(P+\tau\). For example \(b\le |V(F)|/\tau\) even if one counts only the sites of these supports. All tests here are applied on the original logical graph with genuine full slots before forgetting the labels for the graph cut.

There is a second estimate when M bounds the logical circumference of the opened graph. On any simple path of F, the sum of the **logical lengths** of all cross-arm transitions is at most \((2k-3)M\). To prove this take the arm A of the first visit and the arm B of the last. Between any two consecutive occurrences of A the subpath, if it includes a cross transition, makes a simple cycle with the segment of A between those endpoints. There are at most \(k-2\) such gaps. If \(A=B\) this suffices. Otherwise go from the last A visit to the first subsequent B visit. This subpath together with the two prefixes from u makes a simple cycle, since there is no other A or B visit inside it. Pay for that one more stretch and then at most \(k-2\) successive B gaps. This proves the estimate. In particular one may take \(a=\lfloor(2k-3)M/\tau\rfloor\), with no hypothesis on the remaining paths outside the bank.

Under [persistent linkage](persistent_linkage.md), if the initial core's high targets are covered by one such family and e other sites, (2) plus \(|S|+e\) must exceed the permitted deletion budget. For several families one may sum the cuts separately or bound the visits on every path by summing the individual visit bounds. This does not imply an arbitrary high-degree target belongs to such a common-phase family. The required common-phase organization and either a small exceptional packing or an independent way to exclude those expensive transitions remain hypotheses.

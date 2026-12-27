# A coefficient of 71/38 using the short deficits

**Written theorem with finite induction certificates, 27 December 2026.** Take an unrestricted counterexample of minimum order $n$, and among those of minimum size $e$. With the cubic cycle rank $\rho$, number $j$ of extra acyclic double deletions and free high indicator $\varepsilon$ of [ProtectedSupply](../parity/ProtectedSupply.md),
$$
 \boxed{3(71n-38e)\ge17\rho+17j+129\varepsilon,\qquad e/n\le71/38=1.86842105\ldots .} \tag{1}
$$
Equivalently the multiplicative estimate is $q\le 5\Gamma$ with $q=2n-e,\ \Gamma=43n-23e$. The new coefficient improves on $327/175$ by $1/6650$. Cubic graphs remain possible.

We keep the improved promotion accounting of ProtectedSupply and apply it to the sum in [SevenGamma](SevenGamma.md). New tests on trees of arbitrary height with at most five units of local cost and a few more choices of sites to protect suffice for this improvement.

## 1. Protect an additional site

Use the assignment and notation of [ProtectedSupply, Sections 1–4](../parity/ProtectedSupply.md#1-common-assignment-and-accounts) and [SevenGamma, Section 1](SevenGamma.md#1-common-inputs) throughout. Thus $w$ is the double indicator, $a$ counts zeros, $X$ unmarked sites, $A=a+X$, $d$ the capped dual count, $r$ the clean remainder, $k=u+L$, $\nu=M-K-u+X$ and
$$
 C=2-K-u+X+f+g-d,\quad
 T=8C+4+d+2w+10\delta-6r+6k-A .
$$
For all exceptional singles use the prices $h'_i$ in ProtectedSupply. In particular the price of a mixed single is $0,2,4$ as $d+C-\nu-g=f-M+2$ equals zero, one, or at least two. A double has $h'_i=0$. Take the blocking counts $p_i$ with [SevenGamma's avoidance rule](SevenGamma.md#3-protecting-outer-sites-on-a-double). The requests in Section 3 of that proof extend as follows.

* Allow requests to any exterior $L_1$ contact outside $\mathcal R$, exactly as in [SupplierShift, Section 4](../projection/SupplierShift.md#4-simultaneous-requests). This includes any X on a five-site path in $L_*$, as needed to count ineligible contacts only inside $\mathcal R$. Each such extra target has a single X and is of positive remainder. As in ProtectedSupply keep the count of supplies $\ell(v)$ restricted to the designated long paths $H,N$.
* In addition to the designations on exceptional clean singles, set $\eta_i=1$ and designate one X in either of the following cases. First, an acyclic mixed single with $k=0,X\ge3$. Second, an acyclic **positive-cost** double meeting the zero layer with $\delta=0,r=1,k=0,X\ge3$. We justify below that one X can be chosen so that a request to avoid using it at a triple end preserves the entire all-high count. If that X is in $L_2$ no request is made, but it still does not count as an ineligible exterior $L_1$ contact.

For the specified double the owner is retained in both all-high deletion counts, since $\delta=0$ and $T>0$. If an X occurs on a positive-remainder piece, one such X can be protected by the usual single-site protection, as no extra center weight $u$ is needed here.

Otherwise consider the mixed component. At the specified double there is exactly one since $r=1$. At $k=0$ every zero has one assigned end of a piece of remainder two. Such a piece is pendant. Otherwise its other end is attached to a different zero by acyclicity, and moving the assignment there would increase $u$. The component has $a+2$ leaves since it is a tree of maximum degree three with $a$ vertices of degree three. Each leaf terminates a pendant piece. Consequently besides the $a$ assigned pieces there are two pendant pieces of remainder zero.

On any piece of remainder zero attached to a zero $z$, all sites except the first from $z$ can be protected. Offer the first site to $z$ and use it in a packet with the assigned end there. The lost triple from the piece is restored by this packet, since the remaining order is two modulo three and admits protection. In particular an internal piece can protect any single site by choosing the appropriate end. Only two first sites of pendant pieces remain, insufficient to account for all $X\ge3$. Thus a valid designation exists whenever there is a mixed component.

The two new types of recipient in $\mathcal R$ are never candidates. The new requests obey exactly the same conflict bound. Each requester uses a distinct exterior contact, and two requests to one group remain possible only on a path in $N$ whose owner is outside the candidates. The additional requests never alter a group scheduled for a double deletion. The choices remain private. In particular changing a packing to use an offer at a zero puts that zero and the two offered sites into a single four-edge path. The adjusted arm packings avoid those sites. An unprotected contact used in the new packing can still cost at most one unit as before.

With $\theta_i=h'_i-\eta_i$ the two estimates of ProtectedSupply therefore give
$$
 \begin{aligned}
 J+Z&\le E_x+E_y+B+\sum_{\mathcal R}\beta,\\
 6S&\le18E_x+60(E_y-j)+30F+\sum_{\mathcal R}(6p_i+3(\theta_i+X_i)).
 \end{aligned}\tag{2}
$$
As in those estimates the comparisons at different lengths and terminal sets are separate.

## 2. Tree certificates

Consider an **acyclic mixed single**. Use the deficit calculation of [NearTree, Section 1](NearTree.md#1-mixed-singles-at-cost-one) and [MixedPromotion, Section 1](MixedPromotion.md#1-extra-tests-at-costs-two-and-three). For $3\le T\le5$ we have $d\ne0$ by the first score, since $3T<18$. The first score attains deficit exactly $3T$: omitting a unit of packing weight would increase the deficit by 24. Thus $W_0=f+g+2-d$, including the bonus at $d=1$.

Write $p$ for the maximum number of disjoint seven-vertex paths with marked ends in this tree. As always this is independent of the count $p_i$ in (2). Adding the owner to the eight-edge terminal set costs two, so $p\le g+2$ with no need to restrict the four-edge packing simultaneously. We obtain the following bounds.
$$
 \begin{array}{c|c|c|c}
 T& d&A&p\text{ at least}\\\hline
 3&1,2&13+d,\ 15+d&5\\
 3&1,2&17+d&4\\
 4&2&18&4\\
 4&2&24,\ 26&6\\
 5&2&25&5
 \end{array} \tag{3}
$$
The second row is already [MixedPromotion (5)](MixedPromotion.md#cost-three) and $k=0$ in that row by the size and tree inequalities below. The other rows use the following modification of the [EqualityTree induction](EqualityTree.md#2-refining-the-finite-induction).

* Start from the first table of PhaseTree. Trace all possible roots at the exact deficit backwards through the recorded transitions as in NearTree. At every true zero require **two children** in the refined table. Indeed this tree is the entire cubic component and has a dual leaf as its final root.
* Retain the independent seven-path exposures, designation of a second dual leaf when $d=2$, and actual owner distances through thirteen. Cut off the total number of blanks above $19,26,25$ at the three costs respectively, and the seven-path count above $4,5,4$ respectively. On a subtree an upper bound on $A-8p$ below $A$ minus eight times this cutoff is sufficient to discard the row. Both counts are nondecreasing as one passes to a larger subtree, so the final test applies whenever the global $p$ is within the cutoff. If the global $p$ is larger all inequalities in the respective row are automatic.
* Use the same covering order and final closure check as in EqualityTree. The [checker](check_equality.cpp) is invoked by [check_acyclic.sh](check_acyclic.sh). Its [output](check_acyclic.txt) has the following refined table sizes.

|$T$|$d$|Rows|Transition checks|
|---|---:|---:|---:|
|3|1|61,229|271,452|
|3|2|139,021|795,868|
|4|2|418,140|5,304,419|
|5|2|486,747|4,582,705|

At $T=4,d=2,A=18$ the upper bound on $A-8p$ is $-14$. At all other entries in the new rows there is no root within the indicated cutoff. This proves (3).

### Eleven blanks

For $T=3,d=2,A=11$ we have $C=1,k=0$ and claim
$$
                                g\ge2-\nu . \tag{4}
$$
First $g=0$ is impossible whatever the value of $\nu$. Use the [SeparatePacking induction](SeparatePacking.md) recording the independent number of direct paths and legs with **zero** budget. A single direct path or two disjoint legs violate this budget. Track also $p\le2$ as in MixedPromotion. Require exactly eleven blanks at the root, reject zero transitions with an absent child by acyclicity, and impose $k=0$ by the original piece tests of MixedPromotion. No difference constraint on $W_0-m_F$ is needed, since the threshold is zero. The [checker](check_separate.cpp) with the eleven-blank option has [4,120 rows and 6,481 transition checks](check_eleven.txt) with no surviving root.

For $\nu=0$ the regular position construction of [EqualityTree, Section 3](EqualityTree.md#3-six-blanks) leaves eleven consecutive positions and two marked sites at each position unused by $M=K-X$ marked triples. Suppose $g=1$. By [SevenGamma, Section 2](SevenGamma.md#eleven-consecutive-positions) the direct intervals have a common hit at position five after possibly reflecting the path. The opposite-type restrictions on either side exclude a dual at all second arm sites except possibly at five, and a dual there forms an octagon with the owner contact at $b_7$ or $s_8$. These facts use only $g=1$ and the indicated arms. First arm sites are not leaves. Thus both dual leaves occur on retained triples, necessarily distinct by square avoidance. Their two legs give an eight-edge route disjoint from a direct route on the reserved vertices. This yields $g\ge2$, proving (4).

### An independent strengthening at nineteen blanks

Although unnecessary for (1), we can also force $f=M-2$ at $T=3,d=2,A=19,\nu=1$. Here $C=2,k=0,\ W_0=f+g=M+1$. By (3) we have $2\le g\le3$. If $g=2$ then $p\le4$ and the maximum free-end triple packing $m_F$ satisfies $W_0-m_F\ge2$ since $m_F\le f$. Apply the same acyclic induction just used at eleven blanks, now with budget and difference threshold two, $p\le4$ and exactly nineteen blanks. The [record](check_nineteen.txt) gives 895,655 rows, 4,991,968 checks and no surviving root. Thus $g=3$, proving the assertion.

## 3. Local and global bounds

Use [SevenGamma, Section 4](SevenGamma.md#4-local-estimate), with its $Y_i$ modified by replacing $8p_i$ with $4p_i$ and using the new prices. For each exceptional group we prove
$$
 \begin{aligned}
 Y_i&=-a+2d+2w+10C+8\delta+6-6r+6k+\delta_x+4\beta+4p_i+2\theta\\
 &=T+d+2+2C+X-2\delta+\delta_x+4\beta+4p_i+2\theta\\
 &\le 6T+24\rho_i+6j_i .
 \end{aligned} \tag{5}
$$
Here $j_i$ indicates one of the $j$ extra deletions. We give the inputs for the [Lean arithmetic](ShortDeficits.lean).

**Zero cost.** The argument and the bounds $Y_i\le24$ and $Y_i\le6$ on the $j$ groups are unchanged from SevenGamma.

**Clean singles, positive cost.** The hypotheses are exactly those in [ProtectedSupply](../parity/ProtectedSupply.lean), theorem `clean`. In particular $T=1$ gives $\theta\le-X$, and $T=r=2$ gives $\theta\le2$. At other costs use $X\le3\nu+2-r$, improved via $\nu\le C-1$ for $d=0$, and $T\ge2(1+C-r)$. When $C+d-\nu\le1$, (2) of ProtectedSupply implies $h'_i\le2$ since $g\ge0$ and otherwise $h'_i\le4$. At $r>0,X>0$ subtract one for the designation. The Lean proof treats $T\le3$ by remainder and $d=0$ versus $d>0$, $T=4$ by remainder alone, and uses the linear bounds at larger $T$.

**Doubles, positive cost.** Take precisely the hypotheses for doubles from [SevenGamma, Section 4](SevenGamma.md#4-local-estimate), including the blocking avoidance from its Section 3. Use also the designation in Section 1 above. This proves (5) by the same integer splits as in SevenGamma, with one extra step when $\delta=0$. In this case $p_i=\delta_x=\beta=0$. In the acyclic $r=1,k=0$ case, either $a=0$, or $X\le2$, or $\eta_i=1$. These alternatives give (5) using $a+X-d+4+2(D+k)\le7T$ from [IntervalCuts (1)](../review/IntervalCuts.md).

**Mixed singles.** Here $T\ge2$ by SeparatePacking. From [SevenGamma (5)](SevenGamma.md#4-local-estimate) we have
$$
 X\le3\nu+2+k,\qquad 32C+34k\le 7T+36+17d,
$$
with $X$ even in case of equality in the first. If $\rho_i>0$, (5) follows from these bounds alone with $h'_i\le4$ and $\nu\le C$. Otherwise use the designation from Section 1, the three listed prices there and the following inputs.

* At $T=2$, [SevenGamma, Section 2](SevenGamma.md#2-all-mixed-singles-at-cost-two-admit-promotion) gives $f=M-2,\ \nu\le1,\ C+k\le2$. Also $10C+8k+6-T\le7T$ by IntervalCuts (1).
* At $T=3$, $C+k\le2$. When $C=2$ use (3) to get $g\ge2$. Moreover $\nu>0$. Otherwise the regular construction leaves $17+d\ge17$ positions unused in a packing of $M$, so three disjoint direct routes from [IntervalCuts (3)](../review/IntervalCuts.md#1-covering-intervals) would give $C\ge3$ by its equation (4). Thus $f=M-2$ or $f=M-1$, and $\theta$ is decreased by one at $X\ge3$ since $k=0$. At $C<2$ use (3) for $A=13+d,15+d$ and (4) at eleven blanks and two duals.
* At $T=4,5$ use (3) and $p\le g+2$ for $d=2$. At $T=4,d\le1$ we have $C+k\le2$. At $T=5,d\le1$ we have $C+k\le3$.
* For $T\ge6$, use $Y_i=T+d+2+2C+X+2\theta\le T+14+5C+k$ and $32C+34k\le7T+70$.

This proves (5).

### Summing

In [SevenGamma, Section 5](SevenGamma.md#5-combining-the-accounts) substitute the two comparisons (2) of the present note in place of those used there. As before the groups in $S,J,Z$ have respective prices $4,2,4$ before transfers. Bound $2J+4Z$ by four times the first inequality and $4S$ by two thirds of the second. Then
$$
 \begin{aligned}
 6\Lambda
 &\le14\rho+25E_x+52E_y-40j+8U+30F+14B+\sum_{\mathcal R}Y_i\\
 &\le38\rho+25E_x+52E_y-34j+8U+30F+14B+6\sum T .
 \end{aligned}
$$
Subtract this from six times the identity for $2\Gamma$ to obtain
$$
 \begin{aligned}
 6(71n-38e)&=12\Gamma-6\Lambda\\
 &\ge34\rho+35E_x+8E_y+34U+18F+34B+34j\\
 &\ge34\rho+258\varepsilon+34j.
 \end{aligned}
$$
This gives (1) for graphs with high vertices. With none, $e=3n/2,\rho\le3n/2,\varepsilon=j=0$ suffice. As in SevenGamma the bound $38e+6\le71n$ always follows.

## 4. Replay and scope

The proof uses the written and computational dependencies of SevenGamma and ProtectedSupply. Run the additional tests here with a C++20 compiler and Lean on the path. The nineteen-blank test is optional for the global bound.

~~~sh
bash check_acyclic.sh | diff -u check_acyclic.txt -
g++ -O3 -std=c++20 -Wall -Wextra -pedantic -DEASTERN_ELEVEN check_separate.cpp -o /tmp/check_eleven
/tmp/check_eleven | diff -u check_eleven.txt -
g++ -O3 -std=c++20 -Wall -Wextra -pedantic -DEASTERN_NINETEEN check_separate.cpp -o /tmp/check_nineteen
/tmp/check_nineteen | diff -u check_nineteen.txt -
cd ../Lean
lean ../incidence/ShortDeficits.lean | diff -u ../incidence/ShortDeficits.log -
~~~

The seven Lean theorems prove the conditional arithmetic. The tree induction is certified separately by C++ and the graph arguments are written proofs.

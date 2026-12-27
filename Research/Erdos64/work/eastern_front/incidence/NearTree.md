# The next three units of tree score

**Written theorem with finite certificates, 27 December 2026.** At a hypothetical unrestricted order and size minimum, use the projection choices and the assignment of [SecondWitness](../review/SecondWitness.md). Then
$$
 \boxed{337e\le630n.} \tag{1}
$$
There are two ingredients beyond SecondWitness. At the suggestion of its author, we use the incidence slack $U$ to put the dual count into the local summand. The new graph step refines [EqualityTree](EqualityTree.md) to **one unit of local cost**. This excludes the large groups which had required an allowance of 27 in place of 15.

## 1. Mixed singles at cost one

Use the notation of [PhaseTree](PhaseTree.md) and [EqualityTree](EqualityTree.md), including the owner-terminal option at length eight. The eight-edge budget $g$ can also include the choices of [SecondWitness, Section 1](../review/SecondWitness.md#1-setup-and-slack), since we use only lower bounds on $g$. Put $k=u+L$. Suppose a single mixed group has $T=1$. Then
$$
 \boxed{(d,A,C,k)\in\{(1,12,1,0),(2,5,0,0),(2,13,1,0)\}.} \tag{2}
$$
No rank hypothesis is needed. We prove this claim.

Write $W_0$ for the weight of the first tree packing of PhaseTree with its bonus when $d=1$. Let $R$ be its score including the subtraction of $10k$. In the notation of PhaseTree equation (2), $\ell=\mathbf1_{d<2}$. On a mixed single we have the exact identity
$$
 3T=60-21d-24\ell-R+24(f+g+\ell-W_0).
$$
The last term is nonnegative. At $d=0$ even $36-R\ge18$, impossible. For $d=1,2$ the constant $60-21d-24\ell$ equals the relevant first-table root bound $15,18$ respectively. Since $3T=3$ and all values are integers, the last term is zero and $R$ is exactly **three below its root bound**.

Take the additional seven-vertex path count $p$ of EqualityTree. As there let $M$ denote the ordinary marked packet maximum. Put $\nu=M-K-u+X$. The inequalities $0\le\nu\le C,\ f\ge M-2,\ g\ge p-2$ imply
$$
 p\le d+C+2-\nu,\qquad
 A=3+d+8C+6k,\qquad
 A-8p\ge -13-7d . \tag{3}
$$

### Refining the certificate

Use the [checker](check_equality.cpp) with `-DEASTERN_NEAR`. In the first table replace every index $i$ by $4i+j$, recording that the subtree attains its first-table bound minus $j$, for $0\le j\le3$. Absence admits only $j=0$. For a transition take the difference between the parent bound and the result of using both child bounds, then add both child deficits. At a true zero this difference includes the exact shortfalls of both children against the maximum for their arm classes. Enumerate all child choices and deficits giving a total deficit at most three. Every summand in the recurrence is nonnegative. At the final root require the deficit to equal three. Therefore all trees under consideration have been retained. The ordinary run of the same checker uses only deficit zero and recovers the original equality transitions.

Apply exactly the second-table induction of EqualityTree, now with the blank count capped at 23. The [output](check_near.txt) gives

|$d$|First states including absence|Transitions|Refined rows|Checks|All nonabsent pairs of capped $A$ and upper bound on $A-8p$|
|---|---:|---:|---:|---:|---|
|1|928|3,767|59,845|2,483,512|$(12,-20),(23,-60)$|
|2|825|2,840|118,790|6,726,589|$(5,-11),(13,-19),(21,-27),(23,-51)$|

By (3) the capped cases are impossible. The other rows already give (2) except possibly $d=2,A=21$, forcing $C=2,k=0$. At $A=21$ the bound gives $p\ge6$. Then $\nu=0$ by (3).

### Three disjoint routes

The structural argument of [EqualityTree, Section 3](EqualityTree.md#3-six-blanks) producing the extended path or cycle uses only $k=0$ and $M=K-X$, both true here. It thus gives 21 positions with fully marked arms. Take the same ordinary packing of $M$ triples, leaving unused the 21 positions and the first two sites $s_i,b_i$ on each arm.

Every seven consecutive positions give a direct eight-edge free-to-free route on unused vertices. Number them locally from one to seven. If no such route exists, each of the pairs in the cyclic list
$$
 b_1,\ b_3,\ b_5,\ b_7,\ s_4,\ b_1
$$
must have exactly one owner contact. Indeed each consecutive pair is at distance six on unused vertices. Two owner contacts give an octagon, and two free contacts give the direct route. This alternating assignment is impossible on an odd cycle. The argument uses only the segment of seven positions, even when the extended graph is a cycle.

Partition the 21 positions into three segments of seven. The three resulting routes have disjoint cubic interiors, also disjoint from the ordinary packing. By [VirtualZeros, equation (3)](VirtualZeros.md#2-a-tree-packing), $d=2$ yields $f+g\ge M+3$. But $f+g=M+C=M+2$, a contradiction. This proves (2).

## 2. Changing the incidence count

Assume $h>0$. Use the assignment of SecondWitness, minimizing the number of double owners and then the number of tight doubles. Put $\Lambda=8q-n,\ q=2n-e,\ \Gamma=3\Lambda-q=43n-23e$. Let $J_i=(b_v-2)_+$ for a double with $b_v$ contacts in $L_2$, zero for a single, so $J_i\le\delta_i$. Put $J=\sum J_i$. The number of tight doubles, meaning doubles with $T_i=\rho_i=0$, is bounded by
$$
 E_y+B+E+J \tag{4}
$$
by [SecondWitness, equation (5)](../review/SecondWitness.md#7-simultaneous-deletions). We use that comparison and its classification of tight doubles.

From $2t=\sum(a+2w)+x-2\rho$ and $U=x+\sum(d-X-2w)$ we get $2t=U+\sum(A-d+4w)-2\rho$. Thus [EndpointExposure, equation (1)](EndpointExposure.md#1-keeping-the-differences-in-the-counts) gives
$$
 \begin{aligned}
 V_i&=A_i-d_i+4w_i+2(D_i+k_i)+4J_i,\\
 2\Lambda&=2\rho+4E+3U+2F+2B+\sum_i V_i-4J .
 \end{aligned} \tag{5}
$$
Here $D=1+C+2\delta-r$ locally. At tight clean singles $D=0$ and $X\le d$ by [Clean](../parity/Clean.md), so $V_i\le0$. Tight mixed singles are excluded by EqualityTree. At tight doubles, [SecondWitness, Section 2](../review/SecondWitness.md#2-tight-doubles) gives $J_i=D_i=k_i=0,\ d_i=2,\ A_i\le2$, so $V_i\le4$.

On every other group we claim
$$
 V_i\le15(T_i+4\rho_i). \tag{6}
$$
Use $T_i\ge0$ by PhaseTree, dropping the indices in the proof.

### All-clean groups

Here $k=0$, $A=X$, and $T\ge2D-2w$ by PhaseTree. Eliminate $X$ using the definition of $T$ to get
$$
 V=10D-4+6w-6\delta+2r-T+4J_i .
$$
This gives $V\le4T$ at a single using $r\le2$. At a double use $J_i\le\delta,\ r\le4,\ r\le1+2\delta$, and $0\le\delta\le2$ to get $2r-2\delta\le4$. Thus $V\le10D+6-T\le4T+16$, sufficient for $T\ge2$ or $\rho_i>0$. If $T=1$, then $D\le1$ and $V\le15$.

### Mixed singles

At $T=1$ use (2) in $V=A-d+2(1+C+k)$ to obtain $V\le15$. For $T\ge2$ use [TwoScores, equations (4)–(5)](../review/TwoScores.md#2-two-tree-packings), where the score permitting all marked ends gives $4A+10k\le3T+52+21d$. Thus
$$
 32C+34k\le7T+70,\qquad V=10C+8k+6-T .
$$
Together these imply $16V\le19T+446$. At $T=2$ this gives $V\le30$ by integrality. For larger $T$ the claim follows immediately.

### Doubles meeting the zero layer

Here $r\le2$ as well as $r\le1+2\delta$. The same all-marked score summed over the two components gives
$$
 \begin{aligned}
 4A+10k&\le3T+62+21d-30\delta+10r,\\
 32C+34k&\le7T+38+17d-70\delta+34r,\\
 V&\le10C+8k+12+18\delta-8r-T .
 \end{aligned}
$$
Consequently $16V\le19T+382+85d-62\delta+42r$, enough for $T\ge3$ or $\rho_i>0$.

Suppose $1\le T\le2$. We show $A\le8$ by [PhaseTree, Sections 2–4](PhaseTree.md#2-packings-and-the-refined-score). The lower bound on $3T$ there is at least $21+30\delta-10r$ minus the sum of the two scores. On each mixed component use the restricted ordinary bound $12$, improving to $-3$ at five or more blanks. Thus if both components are mixed they both have at most four blanks, since $r=0$.

With one clean component its ordinary score is at most $6,8,16$ for $r=0,1,2$, respectively. If the clean component has at least five blanks, then $X_c\le3n_c+2-r$ forces $n_c\ge1$ and even $n_c\ge2$ at positive remainder. The bound $R_c\le6+5r-15n_c$ gives $R_c\le-9$, impossible even at $r=1,\delta=0$. If the mixed component has at least five blanks, its score bound $-3$ suffices unless $\delta=0,r=1$. In this case a positive clean excess $n_c$ gives $R_c\le-4$, sufficient again. Otherwise the clean path is fully marked with both owner contacts at its ends. At $d=1$ start the clean packing at its dual end, giving the improvement $\ell=0$ of PhaseTree Section 4. Thus the lower bound before subtracting both scores at $d=0,1,2$ is now at least $14$, giving $3T\ge14+3-8=9$. This proves $A\le8$.

Finally substitute $1\le A\le8$ into $A=8C+6+d+10\delta-6r+6k-T$. With $J_i\le\delta$ and the two bounds on $r$, the integer upper bounds on $V$ are $13$ at $T=1$ and $20$ at $T=2$. This proves (6).

## 3. Summation

Write $Z=\sum_i(T_i+4\rho_i)$. Then (4)–(6) give
$$
 \begin{aligned}
 2\Lambda
 &\le 2\rho+4E+3U+2F+2B+15Z+4(E_y+B+E)\\
 &\le15(8\rho+10E+7U+8F+8B+Z)=30\Gamma ,
 \end{aligned}
$$
by the exact identity of PhaseTree and $0\le E_y\le E$. Hence $15q\le44\Lambda$, or $337q\ge44n$, which proves (1). When there are no high vertices, (1) follows from cubicity.

Run the following in this directory. The [Lean certificate](NearTree.lean) checks arithmetic only. The finite transition proof, the graph arguments and in particular the second-witness comparison (4) are separate written dependencies.

~~~sh
g++ -O3 -std=c++20 -Wall -Wextra -pedantic -DEASTERN_NEAR check_equality.cpp -o /tmp/check_near
/tmp/check_near | diff -u check_near.txt -
cd ../Lean
lean ../incidence/NearTree.lean
~~~

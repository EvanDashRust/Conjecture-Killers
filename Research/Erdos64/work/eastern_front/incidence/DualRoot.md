# Root the tree at a dual site

**Written theorem with a finite inductive certificate.** At an unrestricted counterexample of minimum order $n$ and then minimum size $e$,
$$
 \boxed{359n-192e\ge43\rho+350\varepsilon+5,\qquad e/n\le359/192 .}
$$
Here $\rho$ is the cycle rank of the cubic subgraph and $\varepsilon$ indicates any free high vertex. The argument uses [VirtualZeros](VirtualZeros.md) and a second run of [its tree certificate](check_virtual.cpp). In a mixed group with exactly one dual site, we choose that site for the root and optimize the option of making it an outer end of a marked packet. This change allows a stronger bound on all mixed components. The cubic case remains possible.

## 1. The new score

Adopt the conventions of VirtualZeros. Use $h>0$, since $h=0$ gives $e=3n/2,\rho\le3n/2$ directly. In particular the blank count in a group is $A=a+X$, and the marked count is $P=3K+2a+2u+r-L-X$. Replace its group charge and packing score by
$$
 \begin{aligned}
 T &=66C+34+8d+(18+84\delta)w-50r+50(u+L)-7a-8X,\\
 R &=66P-108A-3a-198W .
 \end{aligned}
$$
The same calculations as VirtualZeros equations (2) and (4) give
$$
 \begin{aligned}
 2(359n-192e)=2(25\Lambda-8q)
  &=x+98\rho+84E+58U+66F+66B+\sum T, \tag{1}\\
 3T&\ge 498-174d-198\ell+(54+252\delta)w-84r+84(u+L)-R . \tag{2}
 \end{aligned}
$$
Here $f+g\ge W-\ell$ as in VirtualZeros equation (3). Use $\ell=1$ for $d=0,1$ and zero for $d=2$, giving $300,126,150$ for the first three terms on the right of (2).

## 2. The extra choice of a terminal

On mixed components take the same spanning trees, colors and disjoint packings as in VirtualZeros Section 2. In a **single** mixed group with $d=1$, award one extra unit to a packing if it uses the dual mark as an outer end of a three-vertex packet or of a three-arm star. The other ends of that packet see free high vertices and cannot meet the owner, by square avoidance. This packet supplies a leg and can be kept with all ends free. Thus VirtualZeros equation (3), with its one-unit improvement, gives $f+g\ge W-1$ even after this bonus is included in $W$. This bonus is not awarded to a direct seven-vertex path.

The updated tree bounds are
$$
 R_m\le132,\qquad
 R_m\le84\text{ in a single group with }d=1 .
$$
On a mixed component of a double group use instead
$$
 R_m\le90,\qquad R_m\le42\text{ if }A_m\ge5.
$$

For the ordinary bounds use exactly the induction of VirtualZeros, switching the score to the displayed $R$. The penalty of three for a vertex with two children is still valid since the tree is rooted at a leaf. The special case has its root fixed at the unique dual site. This site sees two high vertices and has only one neighbor on the cubic component, so it is always a leaf. Compute the ordinary state on its unique child subtree.

The extra field in each state records the greatest available improvement via a marked packet using an additional dual parent. Write $b$ for the ordinary packing gain at the subtree root and $b_j$ for the gain at its child $j$. Use the maximum of the following options.

* Zero.
* $2-b-b_j$ for each marked child $j$. Use the three-vertex packet from the new dual root to that child. Leaving the two lower vertices unused costs $b+b_j$ as all remaining child subtrees retain their optima.
* $3-b-b_1-b_2$ when there are two marked children. Complete the star at the subtree root, with the same cost calculation as VirtualZeros.

On attaching the dual parent, exclude states that show an exposed owner-only mark at distance one or five below the child root. Such marks would be at distance two or six from the dual. Also allow improvement one if a free mark at distance five is exposed, by taking the direct seven-vertex path. Add $66$ to the score bound for the new vertex and subtract $198$ times the greatest improvement available. This produces an upper bound even if other, unused choices are possible.

Run the [checker](check_virtual.cpp) with the option `--dual`. The table below is [the recorded output](check_dual_root.txt). As before the last pass checks all combinations on the final table, including all leaf transitions.

|Run|States|Accepted transitions|Maxima by capped blank count starting at zero|Extra dual leaf, at least one blank|
|---|---:|---:|---|---:|
|Unrestricted|1176|432968|132, 132|84|
|At most two owner-only marks|2645|856718|132, 24, 48, 69, 90, 42|69|

## 3. Verifying the charge

We prove $T\ge4\delta_x$, allowing losses of $12\rho$ and five per exceptional isolated zero as in VirtualZeros. Recall $\delta_x=(2-b_v)_+$ at a double owner, where $b_v$ counts its contacts in $L_2$. Both charges vanish on singles.

For all-clean groups the endpoint inequality gives
$$
 T=50D-8[2(H_i-1)+(2\delta-4)w+X-d]-14w\ge18D-14w.
$$
If $D\ge1$ this suffices except possibly at $\delta_x=2$. Then $b_v=0$, $\delta=2$, $d=0$, $C\ge1$ and $r\le4$, hence $D=1+C+2\delta-r\ge2$. For $D=0$ and a double, VirtualZeros Section 3 shows $d=2$, $\delta_x=0$, $X\le2$ when $\delta=0$, and $X=0$ when $\delta=1$. These give $T\ge2$.

A single mixed group is immediate from (2) and Section 2. Two mixed components give $R\le180$, while the first four terms of (2) sum to at least $180+252\delta$. With one mixed and one clean component,
$$
 R_c=66r+24X_c-198n_c\le48+42r-126n_c
$$
by the clean piece bound $X_c\le3n_c+2-r$ with $n_c=M_c-K_c+X_c$. Positive remainder and $n_c=0$ force $X_c=0$. Thus the clean upper bounds for $r=0,1,2$ are $48,66,132$ respectively. Equation (2) suffices for $r=0$ or $\delta\ge1$.

In the remaining pair $\delta=0,r=1$. For $n_c>0$, $R_c\le-36$, enough. Otherwise the clean path is fully marked. At $d=0$ equation (2) suffices, and at $d=1$ start the clean packing at its dual end and use $\ell=0$ by the leg improvement, without the special root bonus. For $d=2$ we have
$$
 3T\ge54+84(u+L)-R_m.
$$
Thus $T\ge0$ if $u+L>0$ or $A_m\ge5$, and always $T\ge-12$, enough for positive cycle rank.

At $u=L=\rho=0$, $A=a+X\le4$ we have $T=66C+18-7a-8X$. Hence $C>0$ suffices. At $C=0$ the argument in [VirtualZeros, the remaining pair](VirtualZeros.md#the-remaining-pair) gives either $A\le2$ or $a=1,X=2$ with an isolated zero. The former gives $T\ge2$ and the latter $T=-5$.

## 4. Summation

Let $j$ count these exceptional groups. By [the extra two-edge projection](VirtualZeros.md#4-the-two-edge-compensation-and-the-sum), $j+2\le x$ and $x\le E+\sum\delta_x$. Substitute $\sum T\ge4\sum\delta_x-12\rho-5j$ into (1):
$$
 2(359n-192e)\ge 86\rho+80E+58U+66F+66B+5(x-j)
 \ge 86\rho+700\varepsilon+10 .
$$
This proves the theorem.

## Reproduction

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic check_virtual.cpp -o /tmp/check_virtual
/tmp/check_virtual | diff -u check_virtual.txt -
/tmp/check_virtual --dual | diff -u check_dual_root.txt -
cd ../Lean
lean ../incidence/DualRoot.lean
~~~

The [Lean arithmetic](DualRoot.lean) is conditional on the indicated graph and tree inequalities. The general induction and the interpretation of states are written proofs. The finite induction tables use the C++ checker.


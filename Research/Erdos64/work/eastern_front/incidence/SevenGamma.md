# Seven times the density gap

**Written theorem with finite certificates, 27 December 2026.** Suppose an unrestricted counterexample to Erdős–Gyárfás exists, and take one of minimum order $n$ and then minimum size $e$. With the assignment of [Blend](../parity/Blend.md), the cubic cycle rank $\rho$, the number $j$ of extra acyclic double deletions and the indicator $\varepsilon$ of at least one free high vertex, we have
$$
 \boxed{299n-160e\ge29\rho+27j+199\varepsilon,\qquad e/n\le299/160=1.86875.} \tag{1}
$$
Indeed the inequality bounds $q=2n-e$ by seven times $\Gamma=43n-23e$. It improves $114/61$ by $1/9760$, while leaving the cubic case open. We use [MixedPromotion](MixedPromotion.md) to show that every mixed single with $T=2$ can supply an extra terminal at no net cost. We also remove a potential obstruction in the all-high four-edge projection. This permits a different choice of coefficients in Blend's summation.

## 1. Common inputs

Use [Blend, Sections 1–2](../parity/Blend.md#1-conventions) throughout. In particular we work at the original unrestricted minimum. For $h>0$ high vertices take the assignment minimizing first the number of double owners and then the number of doubles with $T=\rho_i=0$ as in [SecondWitness](../review/SecondWitness.md). Use the binary eight-edge options on clean singles as in [Clean](../parity/Clean.md). The four-terminal option on the last exceptional block of SecondWitness may be used separately in its comparison against $B$. For $h=0$ use $j=\varepsilon=0$, so (1) follows from $e=3n/2$ and $\rho\le3n/2$.

Suppress group indices on local quantities. Recall that $a$ counts the zeros in $L_0$, $X$ the unmarked sites, and $d$ the number of dual leaves capped at two. A mark means a free high contact or a contact to the assigned owner, a dual mark both. Use
$$
 \begin{aligned}
 A&=a+X,\quad k=u+L,\quad \nu=M-K-u+X,\\
 C&=2-K-u+X+f+g-d,\quad D=1+C+2\delta-r,\\
 T&=8C+4+d+2w+10\delta-6r+6k-A.
 \end{aligned}
$$
These counts and the two projections $f,g$ of lengths four and eight are those of Blend. In particular $0\le\nu\le C$, $D,T\ge0$, $f\ge M-2$, and $g\le d+C-\nu$. The triple base count $K$ comes from the pieces of consecutive sites. At the zeros the extra count $u$ is maximized, $L$ counts remainder-one touching pieces plus twice the number of empty zeros, and $r$ sums the clean remainders. On a double $w=1$, the owner has $b_v$ contacts in $L_2$, $\beta=(b_v-2)_+$ and $\delta_x=(2-b_v)_+$. On singles take $w=\beta=\delta_x=\delta=0$.

Use the exceptional set $\mathcal R$, the three remaining counts $S,J,Z$, the numbers $p_i$ of blocking sites, and the local charges $h'_i,\eta_i$ of Blend. Write $\theta=h'_i-\eta_i$. The number $p_i$ is a count in the all-high four-edge argument, independent of the seven-path count used in MixedPromotion. Make two changes to the choices in Blend.

1. Use $\theta=0$ on every mixed single with $f=M-2$, and $\theta=4$ on all other mixed singles. These are exactly the changes of class to $G_0$ in MixedPromotion. Mixed singles have $T\ge2$ by [SeparatePacking](SeparatePacking.md), so this does not change the candidate set. The extra promotions use just the group's own marked packing when its owner becomes a terminal, gaining two units at a charge of two.
2. Use the all-high packings in Section 3 below for certain charged doubles. They preserve the base weight and the charge for deleting the double owner, while avoiding potential blockers for other deletions.

Thus both changes preserve the comparisons [Blend (3)–(4)](../parity/Blend.md#2-counting-the-blocked-contacts-only-once) in the same assignment,
$$
 \begin{aligned}
 J+Z&\le E_x+E_y+B+\sum_{\mathcal R}\beta,\\
 6S&\le18E_x+90(E_y-j)+24F+
        \sum_{\mathcal R}[12p_i+3(\theta+X)] .
 \end{aligned} \tag{2}
$$
The two comparisons use separate projections. Neither needs any compatibility of the physical routes across lengths.

## 2. All mixed singles at cost two admit promotion

We claim that $T=2$ on a mixed single forces $f=M-2$, or equivalently $g=d+C-\nu$. Use the table from [MixedPromotion, Section 1](MixedPromotion.md#cost-two). At $C=0$ its Section 2 already proves the claim. At $C+k=2$ the table gives $g\ge3$. Equality with the upper bound follows unless $d=C=2,\nu=0$. In this last case $k=0,A=20$. The extended path or cycle construction of [EqualityTree, Section 3](EqualityTree.md#3-six-blanks) applies since $M=K-X$. It gives $A$ positions, with a fully marked arm at each. In a packing of $M$ triples the positions and the first two sites of each arm can all be left unused. Every twelve consecutive positions give two disjoint direct routes by [SeparatePacking, Section 1](SeparatePacking.md#twelve-positions). Seven further positions give a third by [NearTree, Section 1](NearTree.md#three-disjoint-routes). At $d=2$ this yields $f+g\ge M+3$ by [VirtualZeros, equation (3)](VirtualZeros.md#2-a-tree-packing), contradicting $f+g=M+2$.

Take $C=1,k=0$. By MixedPromotion we have $g\ge1$, improved to $g\ge2$ at $d=2$. This proves the claim if $\nu=1$. At $d=2,\nu=0$ the same twelve-position construction contradicts $f+g=M+1$. We are reduced to
$$
 d=1,\quad A=11,\quad \nu=0,\quad g=1,\quad f=M-1.
$$

### Eleven consecutive positions

Use the same extended path or cycle, numbering eleven consecutive positions in order. For a cycle disregard the edge closing this sequence. Denote the arm sites at depths one and two by $s_i,b_i$. Consider every pair of these sites at distance six in the indicated tree with a free high contact at both ends. Each gives a direct eight-edge route. Associate to it the interval of positions between its ends, inclusive. Every seven consecutive positions contain such an interval. Since $g=1$, no two intervals are disjoint. Their common intersection contains the largest left endpoint. The first and last sets of seven positions thus force a common hit $h\in\{5,6,7\}$.

On each strict side of $h$, two sites at distance six must be of opposite types. One has a free contact but no owner contact. The other has an owner contact but no free contact. Indeed two owner contacts make an octagon, and two free contacts give an interval missing $h$. The case $h=6$ is impossible. The alternating sequence $b_1,b_3,b_5$ and the opposite pair $b_1,s_4$ force exactly one of $s_4,b_5$ to see the owner. Symmetrically exactly one of $s_8,b_7$ sees the owner. Both owner contacts would be at depth three from position six on opposite sides, giving an octagon. By reflection take $h=5$.

The dual site cannot occur in a retained triple of the ordinary packing. If it did, that triple would be a leg retaining two free ends. Another triple must lack a free contact at an end since $f=M-1$. The resulting two legs give an eight-edge route disjoint from a direct route on the unused sites, impossible at $g=1$. The dual leaf must be some $b_i$ since the $s_i$ are not leaves. Both strict sides have at least four positions. On each side every $b_i$ has a partner two positions away on that same side. These must be of opposite types, so none is dual. Thus $b_5$ is dual.

But on the right the alternating sequence $b_7,b_9,b_{11}$ and the opposite pair $b_{11},s_8$ force an owner contact at one of $b_7,s_8$. Both are at distance six from $b_5$, a final octagon. This proves the promotion claim.

## 3. Protecting outer sites on a double

With $p_i$ as in (2), our extra avoidance rule is
$$
 \beta>0,\qquad
 \left[r=4\quad\text{or}\quad(r=2,\ \delta=1,\ k=0,\ a>0)\right]
 \quad\Longrightarrow\quad p_i=0 . \tag{3}
$$
Here $b_v\ge3$. Consequently no extra spoke at $b_v=2$ is required. At $r=4$ both clean components have remainder two. In the other case exactly one component is clean and has remainder two. On any of these clean paths omit both ends if both meet the owner. If just one end meets it, omit that end and use the remaining path of remainder one to protect the other owner contact from use at a triple end. This preserves the protection required for the charge $\delta_y$ in [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost). A clean cycle has no $L_2$ sites and needs no change.

On the mixed component in the second case $k=0$. Every zero has one assigned end of a piece of remainder two, and there is no remainder-one piece. Use the base packing on each piece of remainder two leaving both ends unused. On every pendant piece of order $3b$, reserve its first site as an extra offer to its zero and leave the outermost site unused. The middle $3b-2$ sites support $b-1$ triples. Internal pieces of remainder zero keep their entire tiling. A zero with one or two extra offers uses the assigned end and these offers in a triple or a three-arm star, recovering one unit per extra offer. No $L_2$ site of the mixed component is used. All sites are available in this projection on the full high set, regardless of their marks in the projection on free vertices.

Thus the original weight and all required protections are preserved. In the mixed component the number of labels incident to the owner is bounded by its number of $L_1$ contacts as before. All potential $L_2$ blockers at this double owner have been avoided. This takes place in a double group, never a target for eligible protection requests in [SupplierShift, Section 4](../projection/SupplierShift.md#4-simultaneous-requests). An exterior $L_1$ contact of a deleted candidate may cost one unit as in that proof, including when it is an end of one of these new stars. Removing one end of a three-terminal label costs at most one unit. The conflict argument applies unchanged.

## 4. Local estimate

For a group of $\mathcal R$ put
$$
 Y_i=-a+2d+2w+10C+8\delta+6-6r+6k
              +\delta_x+4\beta+8p_i+2\theta .
$$
With $j_i$ indicating membership among the $j$ extra deletions we claim
$$
                  Y_i\le8T_i+24\rho_i+6j_i . \tag{4}
$$
The integer implications below are checked in [SevenGamma.lean](SevenGamma.lean). In addition to (3), we use [Blend (5), (7)–(8)](../parity/Blend.md#4-local-costs). In particular
$$
 \begin{aligned}
 X&\le3\nu+2+2w-r+k,\qquad d=0\ \Longrightarrow\ \nu\le C-1,\\
 32C+34k&\le7T+36+17d+2w-70\delta+34r .
 \end{aligned} \tag{5}
$$
At equality in the first inequality for a mixed single, $X$ is even.

**Cost zero.** By Blend Section 4 we have $p_i=k=\beta=\delta_x=0,\ C\le1$. A double has $C=0$. A single has $a=d=0$. Thus $Y_i\le24$. The acyclic groups here have $j_i=1,w=1,\delta=0,r=1$, giving $Y_i\le6$.

**Clean single, positive cost.** Use $a=k=0,\ r\le1+C,\ T\ge2D$ from [PhaseTree, Section 4](PhaseTree.md#4-group-verification). For $T=1$ we have $\theta\le1-X$ as in Blend, and otherwise $\theta\le4$. Substitution gives $Y_i\le8T$, using the $d=0$ improvement of (5) at $T=2$.

**Mixed single.** Eliminating $a$ gives
$$
                      Y_i=T+d+2+2C+X+2\theta.
$$
At $T=2$, Section 2 gives $\theta=0$, and the table there implies $\nu\le1,\ C+k\le2$. Hence $Y_i\le15$ by (5). At $T=3$ use $C+k\le2$ and $\theta\le4$. These suffice unless $C=\nu=2$. In that case [MixedPromotion (5)](MixedPromotion.md#cost-three) gives $2\le g\le d+C-\nu=d$, so $\theta=0$. At $T=4$, $C+k\le3$. For $C=3$ we have $X\le11$, and equality would make $X$ even by (5). Thus $X\le10$. These bounds give $Y_i\le8T$ in each case. At $T\ge5$ use $Y_i\le T+14+5C+k$ with $32C+34k\le7T+70$.

**Double, positive cost.** Here $\theta=0,\ r\le1+2\delta$, and $r\ge3$ implies $a=k=0$. Use [Blend (8)](../parity/Blend.md#4-local-costs) for the choices unchanged in (3):
$$
 \begin{aligned}
 p_i>0&\ \Longrightarrow\ \delta\ge1,\quad p_i\le2+\delta-\delta_x-d,\\
 r\ge2&\ \Longrightarrow\ p_i\le2,\\
 r\ge2,\ \delta=1,\ d\ge1&\ \Longrightarrow\ p_i\le1,\\
 \delta>0,\ T\le2&\ \Longrightarrow\ T=2,\quad\delta=1,\quad r=2,\quad d\ge1.
 \end{aligned}
$$
If $\rho_i=0$ then [IntervalCuts (1)](../review/IntervalCuts.md) gives
$$
                   a+X-d+4+2(D+k)+4\beta\le7T.
$$
One more restriction will be useful:
$$
 \delta\ge1,\qquad [r\le1\ \text{or}\ (r=2,d=0)]\quad\Longrightarrow\quad T\ge5 .
$$
For two clean components this follows from (5) and the formula for $T$. Otherwise apply [PhaseTree (2)](PhaseTree.md#2-packings-and-the-refined-score). The score of each mixed component is at most twelve, since its owner has just two contacts there. A clean component contributes at most $6,8,16$ when $r=0,1,2$ respectively by PhaseTree Section 4. At $r\le1$ this gives $3T\ge15+6+30-10-24=17$. At $r=2,d=0$ it gives $3T\ge36+6+30-20-12-16=24$.

Together these bounds prove (4). The Lean proof splits first at $\delta=0$ and then at $T\le2$. In the remaining cases it splits at $r\ge2$ to apply the corresponding bound on $p_i$, then at $d=0$ for the exposure estimate, and at $\delta=1$ when necessary. Each case uses either the indicated acyclic inequality or $\rho_i\ge1$.

## 5. Combining the accounts

Use the three identities [Blend (2)](../parity/Blend.md#1-conventions). In three times the identity for $2\Lambda$ add $4(C-a-\delta)+5(d-X-2w)$ per group to the local summand. Compensate globally for their sum $-x+4E+U-4F-4B-8\rho$. This gives
$$
 \begin{aligned}
 6\Lambda&=14\rho+8E+8U+10F+10B+x+\sum Q_i,\\
 Q_i&=-a-2X+2d+2w+10C+8\delta+6-6r+6k.
 \end{aligned}
$$
By the [classification at equality](../parity/Transfer.md#2-the-groups-at-equality) the summands outside $\mathcal R$ are four for $S$, two for $J$ and four for $Z$. Substitute $x=E_x+\sum_{\mathcal R}\delta_x$. Bound $2J+4Z$ by four times the first inequality of (2), and $4S$ by two thirds of its second inequality. Thus
$$
 \begin{aligned}
 6\Lambda
 &\le14\rho+25E_x+72E_y-60j+8U+26F+14B+\sum_{\mathcal R}Y_i\\
 &\le38\rho+25E_x+72E_y-54j+8U+26F+14B+8\sum T.
 \end{aligned}
$$
Subtracting this from eight times the identity for $2\Gamma$ gives
$$
 \begin{aligned}
 2(299n-160e)&=16\Gamma-6\Lambda\\
 &\ge58\rho+55E_x+8E_y+48U+38F+50B+54j\\
 &\ge58\rho+398\varepsilon+54j .
 \end{aligned}
$$
This proves (1). For $h>0$ the two-edge projection gives $x\ge2$, so $2t=x+\sum(a+2w)-2\rho$ implies $\rho\ge1$ if $t=0$. For $h=0$ cubicity suffices. In particular
$$
                           160e+29\le299n .
$$

## Replay and scope

Use the [MixedPromotion replay](MixedPromotion.md#3-replay), the cited certificates and the following arithmetic check from this directory with the Lean toolchain on the path.

~~~sh
cd ../Lean
lean ../incidence/SevenGamma.lean | diff -u ../incidence/SevenGamma.log -
~~~

The ten Lean theorems are conditional on the stated graph inequalities and finite induction results. The stronger coefficient here is a written proof, separate from the graph-level Lean proof of $17/9$.

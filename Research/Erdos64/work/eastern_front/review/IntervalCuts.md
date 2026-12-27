# Intervals of direct eight-edge routes

**Written bounds with finite induction certificates, 27 December 2026.** Use the unrestricted minimum and the assignment of [SecondWitness](SecondWitness.md), with the local variables of [NearTree](../incidence/NearTree.md). In particular
$$
 k=u+L,\quad A=a+X,\quad \nu=M-K-u+X,\quad
 V=A-d+4w+2(D+k)+4J_i ,
$$
where $J_i=(b_v-2)_+$ at a double owner with $b_v$ contacts in $L_2$, zero elsewhere. We obtain
$$
 \boxed{\begin{array}{ll}
 V\le 7T & \text{on any acyclic double with }T>0,\\
 V\le 7T & \text{on any acyclic mixed single with }T=2,\\
 V\le 8T & \text{on any mixed single with }T\ge3 .
 \end{array}} \tag{1}
$$
At $T=1$ on an acyclic mixed single, the interval argument alone leaves either $V=5$ or $d=2,A=13,C=\nu=1,k=0$. Counting the latter groups by $N$, we obtain $352e\le658n+7N$. The independent finite check of [SeparatePacking](../incidence/SeparatePacking.md) excludes both possibilities. Thus the unrestricted minimum satisfies
$$
 \boxed{176e\le329n.} \tag{2}
$$
We use all the projection choices of PhaseTree, including the separate option of admitting the owner as a terminal at cost two in each of the four- and eight-edge projections. The binary choices on clean groups in Clean are also compatible. No minimum with defects is assumed.

## 1. Covering intervals

A position is a vertex along a simple path, with a separate arm of at least two sites attached to it. The arms are vertex-disjoint off the path and meet the path only at their designated attachments. Suppose the positions and first two arm sites at each are unused by a packing of marked packets and those first two sites are marked. Only these two sites at each position will be eligible ends of direct routes. One position can be missing this pair of sites when explicitly allowed below.

At depth one or two on each arm color a site O if it is owner-only, F if it has a free contact. Thus a dual site is F. Two O sites at distance six or fourteen in this tree would yield a physical octagon or sixteen-cycle. A pair of F sites at distance six yields a direct eight-edge route adjoining their free high contacts. These contacts are distinct by octagon avoidance. Its interior meets the path in the entire closed interval between the positions, and two disjoint intervals have disjoint interiors. The following are lower bounds.
$$
 \begin{array}{c|c|c}
 \text{positions}&\text{missing pair allowed}&\text{disjoint direct routes}\\\hline
 7 & 0 & 1\\
 12 & 0 & 2\\
 17 & 0 & 3\\
 15 & 1 & 2
 \end{array} \tag{3}
$$
For a longer path restrict to a subinterval of the stated length.

Here is the finite verification. If there are fewer than $s$ disjoint eligible intervals, all eligible intervals can be hit by $s-1$ positions. Indeed choose an interval finishing earliest, record its right endpoint and discard all intervals containing it. This discards every interval meeting the chosen one. Repeat and pad the set of hits as needed. The [checker](check_intervals.py) tests every possible hit set and omitted position in the four rows. At positions $i<j$ and depths $e,e'\in\{1,2\}$ the route between sites has length $j-i+e+e'$. At six or fourteen forbid O,O and at six also forbid F,F if $[i,j]$ avoids all hits. For a forbidden pair of literals add the two implications from one literal to the negation of the other. The transitive closure contains a literal and its negation implying each other in every case. Thus no such coloring exists.

For a marked packet packing of weight $m$ and $s$ such routes, [VirtualZeros, equation (3)](../incidence/VirtualZeros.md#2-a-tree-packing) gives
$$
 f+g\ge m+s-\mathbf1_{d<2}.
$$
For $d=1,2$, substituting the definition of $C$ yields
$$
 C\ge m-K-u+X+s . \tag{4}
$$
When the packet packing is optimal this is $C\ge\nu+s$. The disjointness from packets allows additional routes through the owner at length eight. We never combine different physical lengths in one lift.

## 2. The tree score two units from equality

In a mixed single
$$
 T=8C+4+d+6k-A,\qquad
 V=10C+8k+6-T,\qquad
 32C+34k\le7T+36+17d , \tag{5}
$$
using the all-marked tree bound of NearTree. Let $p$ be the maximum number of disjoint seven-vertex paths on the piece-preserving tree having marked ends. As in NearTree,
$$
 p\le C+d+2-\nu . \tag{6}
$$
In fact $g\ge p-2$ by promotion of the owner at length eight, and $g\le C+d-\nu$ by $f\ge M-2$.

For $T=1$, [NearTree, Section 1](../incidence/NearTree.md#1-mixed-singles-at-cost-one) leaves $(d,A,C,k)=(1,12,1,0),(2,5,0,0),(2,13,1,0)$. Its table gives $p\ge4$ in the first and third cases. Thus $\nu=0$ in the first case, $\nu\le1$ in the third.

For $T=2$ the first score in that proof gives the exact deficit **six** from the relevant root bound, by the same argument that $3T<24$. The case $d=0$ requires $3T\ge18$ and is impossible. We use [the same checker](../incidence/check_equality.cpp) with just the deficit limit and the cap on the blank count changed, to six and 21 respectively. The deficit recurrence and final closure test are those of [NearTree](../incidence/NearTree.md) and [EqualityTree](../incidence/EqualityTree.md). The [replay](check_depth_six.sh) gives the [following table](check_depth_six.txt) with all finite entries displayed as pairs $(A,\text{upper bound on }A-8p)$.
$$
 \begin{array}{c|r|r|l}
 d&\text{rows}&\text{checks}&\text{entries}\\\hline
 1&171383&10511669&(3,-5),(11,-13),(19,-21),(\ge21,-29)\\
 2&341645&29532179&(4,-4),(12,-12),(18,-22),(20,-20),(\ge21,-28)
 \end{array}
$$
From (5) at $T=2$ we have $C+k\le2$ and $A=2+d+8C+6k\le20$. If $C+k\le1$ then $V\le14$ as required. If $C+k=2$, the table and (6) leave only
$$
 \begin{array}{c|ccccc}
 d&A&C&k&p&\nu\\\hline
 1&19&2&0&\ge5&0\\
 2&20&2&0&\ge5&\le1\\
 2&18&1&1&\ge5&0 .
 \end{array}
$$

## 3. Regular positions in acyclic mixed singles

First suppose $\nu=k=0$ in the preceding cases. By [EqualityTree, Section 3](../incidence/EqualityTree.md#3-six-blanks) the actual zeros form a path, each has a fully marked assigned pendant arm of order two modulo three, and at the two extremes there are additional pendant pieces of order zero modulo three. Only the first site of such an additional piece may be unmarked. Include each such unmarked first site as a new position extending the path and use the rest of its piece as its arm. This gives $A$ positions. Leave these and the first two sites of every arm unused, and pack all remaining sites in consecutive triples. This realizes $M=K-X$.

At $T=1,C=1$ and $A=12,13$ there are at least two direct routes by (3), contradicting (4). At $T=2,C=2$ and $A=19,20$ there are at least three. This proves the required exclusions with $\nu=k=0$.

Suppose next $T=2,A=18,d=2,C=1,k=1,\nu=0$. All zeros have at least one assigned positive-remainder piece, since $L$ charges two for an empty zero. There are no internal positive pieces. Indeed, reassigning an end of such a piece would increase $u$ if its assigned zero had just one assignment, and an internal piece of remainder two allows an extra offer at its other zero without reducing the base tiling. This extra offer would increase $\nu$ by one even after paying for all unmarked losses. A remainder-one piece is possible only with $u=0$, so is covered by the reassignment. Similarly an internal piece of remainder zero offers both ends at cost one and increases $\nu$ by one. All pieces connecting two zeros have distinct links by acyclicity.

If $L=1,u=0$, exactly one assigned arm has remainder one, the others remainder two. The usual protection argument still makes all assigned arms fully marked. On each additional piece only the first site may be unmarked, since reserving that site and protecting a later one in the remaining piece of remainder two would increase $\nu$ through a packet with the assigned arm head. Extend at the unmarked first sites as before. There are 18 positions, of which the one with a remainder-one arm is unavailable as an endpoint. Its position itself can still be left unused. The 15-position row in (3) gives two direct routes disjoint from $M$, impossible by (4).

If $u=1,L=0$, a unique zero gets two assigned arms. It has at most one neighbor along the path of actual zeros, so is an extreme. All other zeros have one assigned arm of remainder two. These arms are fully marked by protection. At the exceptional extreme reserve the first sites of its two assigned arms. No later site can be unmarked, since the suffix has order one modulo three and hence admits protection. At most one of the two first sites can be unmarked, since losing both ends of a packet of weight one costs only one. There is one additional piece of order zero modulo three at the opposite extreme, with no hole beyond its first site by the same protection argument. The exceptional zero cannot be the only zero, as this description allows at most two unmarked sites in total. Make the packet at the exceptional zero if both first sites are marked, charging the loss of the packet otherwise. Extend at the opposite extreme as before. Omitting the exceptional zero from the regular path leaves at least $A-2=16$ positions and achieves $M$ outside the omitted heads. The 12-position row contradicts (4).

## 4. One extra packet at twenty blanks

It remains to exclude
$$
 d=2,\quad T=C=2,\quad k=0,\quad A=20,\quad \nu=1 .
$$
The exposure estimate of [ForestChains, Section 2](../projection/ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions) gives $X\le3\nu+2=5$, hence $a\ge15$. Each actual zero has a single assigned pendant arm of remainder two, by maximality of $u$ as above. Other pieces have remainder zero. An internal piece of remainder zero can offer both ends at a cost of one base triple. All such offers together raise the packet weight before unmarked losses by the number of internal pieces. Thus there is at most one internal piece. The graph obtained by replacing any such piece by an edge on its two zeros is a path on the actual zeros, since it is a tree of maximum degree two. There are two additional pendant pieces of remainder zero, at the extremes.

### Without an internal piece

At each position consider the assigned arm and any additional pendant piece at that position. With no internal piece, marked packet optima are additive across these sets with their attached zeros. Indeed a marked packet using a zero has only sites adjacent to that zero as its outer vertices. There is no packet using an edge between two zeros. Each position has nonnegative contribution to $\nu$ by the base packing. Exactly one contributes one, and all others have the regular structure of Section 3 by the same single-position protection argument.

If the exceptional position is an extreme, take an optimal packing there and leave it out of the path. There are at least $a-1\ge14$ consecutive regular positions, enough for two disjoint direct routes. If interior, it has just the assigned arm. We can leave that zero itself unused since it has only one marked neighbor at most. On adjoining both possible extensions of Section 3 the path has at least 15 positions with at most this one position unavailable for endpoints. Again there are two routes, in either case disjoint from packets of weight $M$. This contradicts (4).

### With one internal piece

Write the piece as $v_1,\ldots,v_{3b}$, between zeros $z,z'$. Reserve both ends, using a packet at each of $z,z'$ with the head of its assigned arm. The internal tiling loses one triple, leaving a net gain of one before unmarked losses. Hence *every* unmarked site must cost a unit in this construction whenever the tilings of the remaining parts are optimized. The following consequences use just protection of one position at a time.

* No interior $v_j$ is unmarked, since the order left after reserving both ends is one modulo three. On the arms attached to $z,z'$ only the first site may be unmarked, again by the suffix of remainder one. The two heads of either proposed packet cannot both be unmarked, since losing a packet costs only one.
* At other zeros the assigned arms are fully marked, by protection on their remainders of two. On the two additional pieces only the first site may be unmarked. To see this, reserve that first site too, augmenting the packet through its zero by one unit of weight before unmarked losses. This compensates for the tiling loss on the piece, and a later site can be protected in its remaining suffix. A packet with three marked neighbors has weight two, so this argument also applies when the extreme is $z$ or $z'$.
* At most one of the two assigned arm heads at $z,z'$ is unmarked. Otherwise ignore the internal offers and protect those two sites in independent full tilings, gaining two against $\nu=1$.

Extend at unmarked first sites on the two additional pieces, using the rest of each piece as its arm. Where both reserved heads of a packet are marked, make the packet and omit its zero from the regular positions. Where the internal end is unmarked the packet is lost, but the zero itself is available with its fully marked assigned arm. If instead an assigned arm head is unmarked, orient so this occurs at $z$. The packet there is lost, and we can use $v_1,v_2$ as the two marked arm sites of $z$. In fact reserving $v_1,v_2,v_{3b}$ still allows $b-1$ triples on the internal piece. The opposite side never needs to do this simultaneously. At an unmarked assigned arm head the rest of that arm can still supply all its base triples.

The construction leaves two separate paths of regular positions, allowing an empty path, and realizes $M$. Their combined order is at least $A-2=18$. Indeed each side of the internal piece loses either one actual zero to its packet or one blank in a reserved pair with its zero recovered. The extensions account for all other unmarked sites. If a path has order at least twelve it gives two direct routes. Otherwise both have order at least seven and each gives one. In all cases the disjoint routes on unused vertices contradict (4). This completes the proof at $T=2$.

For any $T\ge3$, (5) gives $32(C+k)\le7T+70$. Thus $C+k\le2$ at three and $C+k\le3$ at four, proving $V\le8T$. For $T\ge5$ the same bound gives $16V\le19T+446\le112T$.

## 5. Doubles at one unit

Here the groups are acyclic doubles with $T=1$. The all-clean case will be handled in Section 6. The necessary cases when at least one component is mixed follow from the first score of [PhaseTree](../incidence/PhaseTree.md). In that notation
$$
 3T\ge c_d+6+30\delta-10r-R_1-R_2,\qquad
 (c_0,c_1,c_2)=(36,15,18). \tag{7}
$$
Each mixed score is at most 12, improving to $-3$ for at least five blanks. At $d=1$ we may use the bonus in the component containing the unique dual site. A clean score is at most $6,8,16$ at $r=0,1,2$ respectively, and at most $6+5r-15n_c$ with $n_c=M_c-K_c+X_c$.

### A common obstruction at four positions

When a mixed component has $k_m=0$, $\nu_m=M_m-K_m+X_m=0$, and four blanks, use its four extended positions as in Section 3. Take its weight $M_m$ packing leaving the two arm sites at each position unused. In the other component take a marked packing of full weight $M_c$ or $M_{m'}$. Suppose $d\ge1$ and $C=\nu$. Then (4) excludes a direct route on the unused sites. At the second arm sites, each of the disjoint endpoint pairs at positions $(1,3)$ and $(2,4)$ is joined by a six-edge path. One site of each pair must therefore be owner-only. The two owner contacts of this mixed component are exhausted. In particular **every retained packet in it has free contacts at all outer sites**. If a required owner-only site belongs to $L_1$, its arm has at least five sites, and the second through fourth sites give an additional leg from the owner to a free high. The fourth site is marked and square avoidance excludes an owner contact there. This leg may overlap retained four-edge packets, but will be used only in the eight-edge projection with a leg in another component or arm.

### One mixed component

If $\delta>0$, then as in [Transfer, Section 5](../parity/Transfer.md#5-local-allowance-for-an-exceptional-group) equation (7) forces $d=1,\delta=1,r=2$, $R_m=12,R_c=16$. The mixed component has at most four blanks. The clean one is fully marked since $n_c=0$. Now $T=1$ forces $C=k=0$ and four mixed blanks. The dual cannot lie in the mixed component by its improved score of nine. A dual clean end on a path of order at least five admits a full packing starting there, giving the bonus and improving the bound by 24. Thus the clean path has just two sites. By the preceding obstruction the marked packets in the mixed component are all free-to-free. There is no clean packet, so $f\ge M$, contradicting $f+g=M-1$ at $d=1,C=\nu=0$.

For $\delta=0,r=0$, (7) forces $d=1,R_m=12,R_c=6$, so $n_c=0,X_c=2$. Then $A\le6$ forces $C=k=0$ and four mixed blanks again. By the obstruction both owner contacts in the mixed component are unused and owner-only. The dual site therefore lies in the clean component. At least one of the unused contacts belongs to $L_1$, since $b_v=2$ and at least one $L_2$ incidence lies on the clean component. Among the retained packets at most one lacks a free contact, on account of the only remaining possible owner-only site. If none does, $f\ge M$. Otherwise this packet is a leg on the clean component, and the unused $L_1$ contact gives another leg on the mixed component. Hence $f\ge M-1,g\ge1$. Both outcomes contradict $f+g=M-1$.

For $\delta=0,r=1$, $d=0$ is impossible by (7). At $n_c=0$ the clean path is fully marked and both owner contacts are its ends. At $d=1$ the convertible leg rules this out. At $d=2$ (7) gives $R_m\ge3$, so $A\le4$, forcing $C=k=0$ and $V=3$. If $n_c>0$, (7) gives $d=1,n_c=1,R_c=-4,R_m=12$. In particular $X_c=4$ and $A\le8$. Since $C\ge\nu\ge n_c=1$, we obtain $C=\nu=1,k=0$ and four mixed blanks. The obstruction applies. Both required unused marks belong to $L_1$, as both owner contacts in $L_2$ are on the clean component. They give two disjoint legs. Also at most one packet lacks free contacts, since only one of the clean owner contacts is not dual. This yields $f+g\ge M$, contradicting $f+g=M-1$.

### Two mixed components

By (7), $d=1,2$, $\delta=0$ and each component has at most four blanks. The formula for $T=1$ forces $C=k=\nu=0$, with $A=5+d$. If $d=2$ the two paths have three and four extended positions. The disjoint endpoint pairs at distance six require at least three owner-only contacts, in addition to the two dual sites, impossible.

At $d=1$ the two path orders are either two and four, or three and three. Each pair of second arm sites at positions two apart requires an owner-only site. Thus two owner-only contacts are unused. The one dual site leaves at most one further owner-only contact. Since $f+g=M-1$, that remaining contact must occur at a packet end, giving a leg, and $g=0$. At least one of the two unused contacts belongs to $L_1$, since one of the two $L_2$ contacts is dual. Such a contact gives the leg starting at the second arm site as before. This leg and the retained leg would give $g\ge1$ if on different arms or components. In particular the orders two and four are impossible, since both owner contacts on the longer path are unused.

For orders three and three there must therefore be a three-position component having both contacts on one arm, one at its second site and one at a retained packet end. Both are in $L_1$, since the other component contains the dual site and its required unused second site must be in $L_2$ to avoid an additional leg disjoint from the retained one. The affected arm is at an extreme position, since the unused contact is required by the pair at positions one and three. We exhibit a direct free-ended route, contradicting $g=0$. It no longer needs to avoid any four-edge packet.

* With three actual zeros, take the second sites of the two additional pendant pieces. The path through the three zeros has six edges.
* With two actual zeros, take the third site of the untouched additional pendant piece and the second site of the regular arm on the opposite actual zero. That second site is at the central extended position, so both sites are free. The path has six edges.
* With one actual zero $z$, write the affected additional piece from $z$ as $v_1,v_2,\ldots$, where $v_1$ is unmarked and the owner contact is $v_3$. Its extended arm has at least five sites because $v_3$ lies in $L_1$. Write $s$ for the first site of the assigned regular arm. The path $s,z,v_1,v_2,v_3,v_4,v_5$ has free contacts at both ends, since $v_5$ cannot meet the owner by square avoidance.

This completes the $T=1$ argument.

## 6. Other double groups

For an all-clean double,
$$
 V=10D+2-6\delta+2r-T+4J_i\le 10D+6-T .
$$
Here $J_i\le\delta$ and $2r-2\delta\le4$. Also $T\ge5D-3+d$ by [Transfer, Section 5](../parity/Transfer.md#5-local-allowance-for-an-exceptional-group). Thus $T=1$ forces $D=0$, while $T\ge2$ gives $V\le T+12\le7T$. The bound $V\le4T$ for all-clean singles is in NearTree.

For doubles meeting the zero layer, use $J_i\le\delta,\ r\le2,\ r\le1+2\delta$ and the estimates in [NearTree, Section 2](../incidence/NearTree.md#doubles-meeting-the-zero-layer). In particular
$$
 \begin{aligned}
 A&=8C+6+d+10\delta-6r+6k-T,\\
 V&\le10C+8k+12+18\delta-8r-T,\\
 16V&\le19T+382+85d-62\delta+42r .
 \end{aligned}\tag{8}
$$
The last line suffices at $T\ge7$. At $T=2$, NearTree gives $A\le8$. By (7), $d\ge1$ and a positive charge requires $\delta=1,r=2$. The first line and the restrictions on $r$ then give $C=k=0$ unless $\delta=0,r=1$, when $C+k\le1$. Consequently $V\le14$ in every case.

Let $3\le T\le6$. The mixed component scores admit an additional simple bound
$$
 R_m\le64-4A_m-10k_m .
$$
Indeed the packing allowing all marked ends on seven-vertex paths has score $S\le16$ in [TwoScores](TwoScores.md). At most two paths of that packing end at owner-only sites since the owner has only two contacts in this component. Discarding them costs at most two units of packing weight and thus at most 48 in score. Changing the blank coefficient from nine to thirteen and charging $10k_m$ gives the claim.

With one clean component,
$$
 R_c\le 16-5X_c
$$
by $R_c\le6+5r-15n_c$ and $X_c\le3n_c+2-r$. From (7),
$$
 4A+10k\le 3T+74-c_d-30\delta+10r.
$$
Together with (8) and $c_d+4d\ge19$ this yields $32C+34k\le7T+31-70\delta+34r$. Substitution for $\delta=0,r=0,1$ or $\delta=1,r=2$ gives $V\le7T$. At $\delta=1,r\le1$ or $\delta=2$ the same bounds suffice, with any negative upper bound meaning the case is impossible.

With both components mixed, $\delta=0,r=0$ by (7), since otherwise $3T\ge21+30-24$. If $A\le8$ then $C+k\le1$ and $V\le7T$. Otherwise at least one component has at least five blanks, scoring at most $-3$. Both cannot, since $3T\ge21+6$ would result. Thus the other has at most four blanks. The score sum is at most nine, so $d\ge1$ and $T\ge4$. Applying the additional bound to the larger component and 12 to the other gives $4A\le 3T+71$. Thus $32C+24k\le7T+43$. At $T=4$ this gives $C+k\le2$, at $T=5$ it gives $C+k\le3$ with $C\le2$, and at $T=6$ it gives $C+k\le3$. Each gives $V\le7T$.

For groups of positive cycle rank use $V\le8(T+4\rho_i)$ throughout. To verify the small cases outside (1), all-clean groups satisfy this by the estimates above. At $T=0$ a double meeting the zero layer has $A\le8,C=k=\delta=0$ by the score argument in [Transfer, Sections 2 and 5](../parity/Transfer.md), independent of acyclicity. At $T=1,2$ the mixed-double bounds $V\le13,20$ of NearTree suffice, respectively. At a mixed single $T\ge1$ by EqualityTree and (5) gives $V\le26$ for $T=1,2$.

## 7. Summation

Use $\Gamma=43n-23e=3\Lambda-q,\ \Lambda=8q-n,\ q=2n-e$. When there are high vertices put $Z=\sum_i(T_i+4\rho_i)$, as in NearTree. Acyclic groups with $T=0$ are called tight here. By SecondWitness and NearTree the tight singles have $V\le0$ and the tight doubles have $V\le4$ with count at most $E_y+B+E+J$, where $J=\sum J_i$. At $T=1$ an acyclic mixed single in the remaining case $N$ has $V=15$. Thus
$$
 \begin{aligned}
 2\Lambda
 &=2\rho+4E+3U+2F+2B+\sum_iV_i-4J\\
 &\le2\rho+4E+3U+2F+2B+8Z+4(E_y+B+E)+7N\\
 &\le 8(8\rho+10E+7U+8F+8B+Z)+7N=16\Gamma+7N .
 \end{aligned}
$$
Substitution gives $352e\le658n+7N$. By SeparatePacking $N=0$, giving (2). Without high vertices the result follows by cubicity.

## Verification

Run from this directory with a C++20 compiler, Python 3 and the Lean toolchain on the path.

~~~sh
python3 -B check_intervals.py | diff -u check_intervals.txt -
bash check_depth_six.sh | diff -u check_depth_six.txt -
bash check_intervals.sh | diff -u check_intervals_lean.txt -
~~~

The Python proof checks all hit sets in (3). The shell script for deficit six builds the NearTree induction with the displayed parameters and checks the terminal score rows. The [Lean script](check_intervals.sh) checks conditional arithmetic for (5), the cost-two reductions, the larger double bounds and the summation. Its last statement leaves $N$ explicit. The structural arguments are written proofs and the separate exclusion of $N$ depends on the finite certificate of SeparatePacking.

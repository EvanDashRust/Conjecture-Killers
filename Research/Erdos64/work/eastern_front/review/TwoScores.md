# Two scores for seven-vertex paths

**Written theorem with finite induction certificates, 27 December 2026.** In the unrestricted class of nonempty finite simple graphs of minimum degree at least three without a simple cycle of power-of-two length, minimize order $n$ first and size $e$ second. If the class is nonempty, its minimum satisfies
$$
 \boxed{43n-23e\ge5\rho+43\varepsilon,\qquad e/n\le43/23.}
$$
Here $\rho$ is the cycle rank of the induced cubic subgraph and $\varepsilon$ indicates a free high vertex. This is a restriction on hypothetical minima. It leaves the cubic case open.

This proof uses [VirtualZeros](../incidence/VirtualZeros.md) and [DualRoot](../incidence/DualRoot.md) for their tree-packing ideas. The projection researcher suggested using a second packing admitting the owner as a terminal and a uniform bound on its score. We use that packing on components with many unmarked vertices. For fewer unmarked vertices, a different packing with an exact count and a parity check suffices. The split avoids a simultaneous optimization. The [C++ certificate](check_two_scores.cpp) checks the induction steps for arbitrary tree heights.

## 1. Interface and local objective

Adopt the notation and elementary comparisons in [WholeComponents](../WholeComponents.md), [StrictGap](../StrictGap.md) and [EndpointExposure](../incidence/EndpointExposure.md). The $h$ high vertices of degree at least four are independent, all other vertices are cubic, and the latter have $0,1,2$ high neighbors, giving layers $L_0,L_1,L_2$. Assume $h>0$ for now. Components of the cubic subgraph are assigned to high witnesses having at most two contacts outside the assigned component. A witness **owns** the group of its one or two assigned components. In a double group the owner has exactly two contacts in each component. The other $t$ high vertices without assignments are free. Put $\varepsilon=\mathbf1_{t>0}$.

Work locally in a group. Write $w$ for the indicator of a double group. A component is mixed if it meets $L_0$ and clean otherwise. Let $a$ count the group's vertices of $L_0$, called zeros. The other cubic vertices are sites. Mark a site if it has a free neighbor or an owner contact. Color it free if it has a free neighbor and owner-only otherwise. A dual site has both sorts of neighbor, so its color is free. Let $d$ be the count of dual sites capped at two. Write $X$ for the number of unmarked sites. Let $P$ be the number of marks, and $A=a+X$ the number of blanks.

The sites induce path and cycle pieces. Write $K$ for the sum of their orders divided by three and rounded down individually, and $r$ for the sum of their remainders on clean components. Use the endpoint assignments of ZeroChains, maximizing the total extra weight $k'$ at zeros. With $u$ the group's share, and $L$ equal to twice the number of zeros receiving no assignments plus the number of mixed pieces of remainder one, the site count gives
$$
 P=3K+2a+2u+r-L-X.
$$
Write $\delta$ for the double-owner charge of WholeComponents, zero on singles. On doubles $r\le1+2\delta$. Use the marked packet weight $M$, the four-edge budget $f$ from StrictGap and the eight-edge budget $g$ of [ZeroLayer](../ZeroLayer.md). This last budget permits the owner to be an extra terminal at cost two, with interiors then all cubic within the group. When terminal sets consist only of free high vertices, the owner may be used internally. Choices combine across groups because the interiors and owners are disjoint.

Define
$$
 H=K+u-X-f-g+d,\qquad C=2-H,\qquad D=1+C+2\delta-r .
$$
As in [ZeroChains](ZeroChains.md) these satisfy $0\le M-K+X-u\le C$ and $D\ge0$. Our target is
$$
 T=8C+4+d+(10\delta+2)w-6r+6(u+L)-A\ge -2\rho \tag{1}
$$
with local $\rho$. In fact $T\ge0$ except possibly on one type of double group with positive cycle rank.

## 2. Two tree packings

Choose a spanning tree in each cubic component under consideration. Every mark has degree at most two in the tree. Two owner-only marks at tree distance two or six give a forbidden physical square or octagon. Use vertex-disjoint objects of the following types.

* A three-vertex path with marked ends has weight one.
* A star consisting of a blank center and three marked neighbors has weight two. Its center necessarily belongs to $L_0$.
* A seven-vertex path has weight one. The first packing requires both ends free. The second allows any two marked ends.

Let $W$ and $W_m$ be the respective maxima. On choosing a dual site, define $W^+$ to be the first maximum with one extra unit if the chosen dual site is used as an outer site of a three-vertex path or star. This bonus is awarded at most once. All these quantities are additive on separate components when only one chosen dual site is allowed the bonus. We use ordinary marked packets on clean pieces when specified.

The first packing supplies
$$
 f+g\ge W-\ell,\qquad
 \ell=\begin{cases}0&d=2,\\1&d=0,1.\end{cases} \tag{2}
$$
At $d=1$ we may use $W^+$ in place of $W$. Indeed, ordinary packets and stars give the marked packing, and the seven-vertex paths give disjoint direct routes of length eight. A packet with an outer owner contact can give a four-edge leg from owner to free terminal. With three disjoint possible legs the eight-edge projection gets an additional two units by joining the legs in pairs through the owner. Use the owner as an extra terminal in the four-edge projection at cost two. With at most two leg packets, each loses at most one unit on removing the owner contact. Two of them together give an eight-edge route. Thus the net loss is at most one. At $d=2$ the free-to-free four-edge route through the two dual sites and their owner removes that loss. The dual sites cannot be middle sites and are available after dropping all outer owner contacts. If the bonus is awarded at $d=1$, its packet can itself be kept with only free terminals for the four-edge count. This proves (2) including the bonus, as in [VirtualZeros, equation (3)](../incidence/VirtualZeros.md#2-a-tree-packing).

The second packing supplies
$$
 f+g\ge W_m-4. \tag{3}
$$
Include the owner as an extra terminal separately in each projection at cost two each. For the seven-vertex paths choose high contacts at both marked ends. Coincident high ends would already form a simple octagon. The four-edge labels work in the same way by square avoidance. In either construction, within each projection every route has a common dyadic length and different labels have disjoint interiors for any pair choices. We never lift a cycle with mixed lengths.

For mixed components introduce scores
$$
 R=8P-13A-24W,\qquad R^+=8P-13A-24W^+,\qquad
 S=8P-9A-24W_m .
$$
The site count gives $3C=6-3d-P+2A-u+r-L+3(f+g)$. Consequently (2) and (3) give the following two bounds, with scores added over components:
$$
\begin{aligned}
 3T&\ge60-21d-24\ell+(30\delta+6)w-10r+10(u+L)-R,\\
 3T&\ge60-21d-96+(30\delta+6)w-10r+10(u+L)+4A-S . \tag{4}
\end{aligned}
$$
For $d=1$ replace $R$ with the bonus score in the first line. Only the second line will be used for large single mixed components.

## 3. Finite certificates independent of tree height

The [program](check_two_scores.cpp) and [output](check_two_scores.txt) give the following bounds on each mixed component.
$$
\begin{array}{l|l}
 \text{condition}&\text{bound}\\ \hline
 \text{all sizes}&S\le16\\
 1\le A\le22,\ A\text{ even}&R\le22\\
 1\le A\le22,\ A\text{ odd}&R\le20\\
 1\le A\le18,\ \text{dual root}&R^+\le15\\
 A=4,\ \text{dual root}&R^+\le4\\
 \le2\text{ owner-only marks},\ A=1,2,3,4& R\le3A\\
 \le2\text{ owner-only marks},\ A=5&R\le7\\
 \le2\text{ owner-only marks},\ A\ge6&R\le2
\end{array} \tag{5}
$$
The sharper bound $R\le3A$ for the four small values follows directly from the respective maxima $3,6,9,12$ in the output. We give the induction details so that the check can be independently reproduced.

Root a nontrivial tree at a leaf. In the bonus case root at the chosen dual site, which is a leaf because it has one cubic neighbor. A marked vertex has at most one child, a blank at most two. Treat an absent subtree as having no marks, gain or score. A state records the following.

1. The root's marked indicator, and the gain of the ordinary optimum over the sum of the child optima.
2. For each of free and owner-only, the set of distances zero through five to exposed marks of that color. A mark is exposed if **some** optimal packing leaves all vertices on the path from the root to that mark unused. Different bits may use different packings.
3. A flag for a star centered here, completed using a marked parent and giving net gain one.
4. The best additional weight, relative to the subtree optimum, for appending a dual leaf to its root and using the new leaf in an ordinary packet with bonus, or zero if larger. This number is needed only as a lower bound when the final dual leaf is added.

Here an ordinary optimum includes the seven-vertex paths but no bonus. To compute $S$, color every mark free, since every marked endpoint is permitted in that packing. For the first packing, reject a detected pair of owner-only marks at distance two or six across two children or between the root and a descendant. Only exposed distances need be checked. This may retain impossible cases but cannot remove any admissible tree.

At a new root, the gain is one precisely when some pair of exposed marks in different children or involving the root itself gives an allowed path through the root, or a child offers a star completed using this root. Path lengths in tree edges are two and six. A pair across children has distance equal to the sum of the child distances plus two, and the new root reaches a descendant at the recorded distance plus one. A star centered on the new root is impossible, since there are at most two children. A path through the root adds at most one and attains that gain exactly when the required child paths can be left unused in child optima. A star completed through a child adds two, but its other two leaves already support a path through that child, so its gain is at most one. The exact net gain for this star is two minus the child's gain and the two gains of the grandchildren involved. This proves the rule and its upper bound of one. The new star flag is set exactly at a blank root with two marked children when the root and child gains sum to one.

If the gain is one, no optimum leaves the root free. Otherwise take the union of the child masks shifted by one, truncate at five, and add the root at distance zero if marked. This is exact by independence of the two child subtrees when the root is unused.

For the bonus value, let the current gain be $g_0$ and the child gains $g_1,g_2$. Appending a dual leaf in a three-vertex packet with marked child $i$ as the other end gives net bonus-inclusive gain $2-g_0-g_i$. With two marked children a star yields $3-g_0-g_1-g_2$. Maximize over the applicable entries and zero. At the actual dual root, reject forbidden distances to exposed owner-only marks one and five steps below its child. Compare this stored value with the ordinary gain of appending a free mark and take the larger. The chosen root has both a free and an owner contact; every other outer mark in its packet has a free contact by square avoidance.

At a transition add the two child scores, then $8$ for a marked root or $-13$ for a blank, and subtract $24$ times the gain. For $S$ use $-9$ for a blank. The bonus run appends its dual leaf only at the end.

The program discovers the finite transition system from the absent state by adjoining either marked color over one child or a blank over an unordered pair of children. Every newly discovered state is itself processed, including combinations with all preceding states. The 1,167 non-absent states produce 423,985 blank transitions including those using absent children.

* For $A\le22$, record an upper bound for each state and exact blank count. Binary transitions have one more blank than the child counts combined, and unary transitions preserve the count. Iterate unary transitions to closure at each count. Finally rerun every transition on the table, including every split of counts at a blank root. All 42,808,604 checks pass.
* For $S$ no count is needed. Use just the free color. The table closes with 72 non-absent states and 2,774 checks.
* For the last three lines of (5), record the owner-only count up to two, rejecting larger counts, and the blank count capped at six. The table closes with 3,705 non-absent entries and 1,612,539 checks.

Each check demands a recorded parent score at least the sum of the child bounds plus the specified increment. In particular, an absent entry cannot be reached from recorded entries in a checked transition. Induction from the absent state gives the claims without any cutoff on height or marked count. The check is finite C++ arithmetic, separate from the Lean calculations.

## 4. Singles

For a single mixed component $w=r=\delta=0$, so
$$
 T=8C+4+d+6(u+L)-A .
$$
First consider the large cases. By the second line of (4), $3T\ge4A-52-21d$. This suffices for $d=0,A\ge13$, for $d=1,A\ge19$, and for $d=2,A\ge24$. At $d=2,A=23$ it gives $3T\ge-2$, so the integer $T$ is nonnegative here as well.

In the remaining cases use the first line of (4).
For $d=0$ the constant before $-R$ is at least $36$. For $d=1$ it is at least $15$ before $-R^+$. Equation (5) gives $T\ge0$ in both cases. For $d=2$, $3T\ge18-R$. At odd $A\le22$, $3T\ge-2$ suffices by integrality. At even $A\le22$, $3T\ge-4$ suffices because $T$ is even. This proves (1) for every mixed single.

## 5. Doubles

For two mixed components, each has at most two owner-only marks. Thus $R\le24$ for the sum. The first line of (4) suffices at $d=0$ or $d=2$. At $d=1$ it gives $3T\ge21-R$. If either component has blank count different from four, (5) gives $R\le21$. Otherwise root the component with the dual site there and use the bonus. The sum is at most $4+12=16$, again enough.

Suppose exactly one component is clean. On it use only a maximum packing of marked three-site paths. Write $M_c$ for the number, $X_c$ for its unmarked count, and $n_c=M_c-K_c+X_c$. By [EndpointExposure, Section 2](../incidence/EndpointExposure.md#2-counting-unused-sites-by-exposing-ends), $X_c\le3n_c+2-r$ and $n_c\ge1$ if $r>0$ and $X_c>0$. Its contribution to $R$ is
$$
 R_c=8r+3X_c-24n_c\le6+5r-15n_c .
$$
This gives respective upper bounds $6,8,16$ at $r=0,1,2$. With $R_m\le12$ on the mixed component, (4) suffices when $r=0$ or $\delta\ge1$.

Now $\delta=0,r=1$. Both ends of the clean path meet the owner and these are its only $L_2$ contacts. If $n_c>0$, $R_c\le-4$ suffices by (4). Otherwise the clean path is fully marked. The case $d=0$ follows at once. If $d=1$, start the clean packing at its dual end to earn the bonus in (2). This subtracts $24$ from $R_c$ and proves the claim. For $d=2$ the two ends are dual. In this case
$$
 3T\ge6+10(u+L)-R_m,\qquad
 T=8C+2+6(u+L)-A_m ,
$$
where $A_m$ counts blanks in the mixed component alone. By (5), $T\ge0$ for $u+L>0$ or $A_m\ge5$, using integrality when $3T\ge-1$. Also $T\ge-2$ always, enough for (1) if $\rho>0$. Hence it remains to check $C=u=L=\rho=0$ and $A_m=3,4$.

### The remaining pair

Use the equality structure of [EndpointDeficit, Section 3](EndpointDeficit.md#3-empty-zeros). The actual zeros form a direct path with one fully marked pendant arm of order two modulo three each, and two other pendant pieces of order zero modulo three, one at each extreme. Each of the latter pieces may have an unmarked first site, but no other unmarked site. This follows from the protected packing since $M-K+X=0$.

Regard each unmarked first site as one additional vertex of the path at the corresponding extreme. It now has $A_m$ vertices. At each added vertex, its arm is the rest of its pendant piece. All arms have order two modulo three and are fully marked. Omit the first two sites of each arm, packing the remaining triples. On untouched additional pendant pieces take all base triples. This gives $K_m-X_m$ marked packets. On the clean path start the full packing at a dual site. It supplies a leg and all its triples can use free contacts.

Denote the second omitted sites at the extended path vertices by $y_i$. Any pair $y_i,y_{i+2}$ has a simple six-edge path on unused cubic vertices. The two cannot both have free contacts, since the direct route would increase $f+g$ above $K-X$ by (2), contradicting $C=0,d=2$. Hence one meets the owner. Such a site is in $L_1$ since the two owner contacts in $L_2$ are on the clean path. Its next two arm sites exist and give a leg starting there by square avoidance. At $A_m=4$ both disjoint pairs require an owner contact. This leaves every retained packet realizable on free ends, and the new leg with the clean leg gives $g\ge1$, a contradiction.

At $A_m=3$, let the owner contact on $y_1$ or $y_3$ be the unused contact. Since its outward leg and the clean leg give $g\ge1$, the second owner contact in the mixed component must occur as an outer site of a retained packet. That packet is a leg, and $g\le1$ since $f\ge K-X-1$. If the retained leg and outward leg were disjoint, those two and the clean leg would give $g\ge2$. Thus both mixed owner contacts are on the same arm.

* With $a=3$, take the second sites on the two additional pendant pieces. They have free contacts and a six-edge path through the three actual zeros disjoint from that arm. This direct route and the outward and clean legs give $g\ge2$.
* With $a=2$, orient from the unmarked first site. The pair consisting of the third site on the untouched additional piece and the second site of the opposite actual zero's regular arm has a six-edge path. In the extended notation that latter site is $y_2$. This route avoids the arm carrying the two owner contacts and again gives $g\ge2$.
* With $a=1$, both additional pieces have unmarked first sites. Use the three-terminal label of [TraversableArms, Section 5](TraversableArms.md#the-smallest-mixed-and-clean-pair). More explicitly, index the piece with the two owner contacts as $v_1,v_2,\ldots$ from the zero $z$. The first contact is $v_3$ and the second is $v_j$ at $j=4$ or $6$, the only two packet ends that could belong to an intersecting leg. Order seven of the clean path is forbidden by its owner contacts. Order at least ten gives a direct route on the first seven fully marked clean sites and a clean leg on the last three, already contradicting $g=1$ with the mixed leg. Therefore the clean path has order four. Write it $c_1,\ldots,c_4$, write $o$ for the owner and $s$ for the first regular arm site. The three paths
  $$
  \begin{gathered}
   s,z,v_1,v_2,v_3,v_4,v_5,\\
   s,z,v_1,v_2,v_3,o,c_1,\\
   v_5,v_j,o,c_4,c_3,c_2,c_1
  \end{gathered}
  $$
  are simple and have six edges each. Adjoin free contacts at $s,v_5,c_1$. These contacts are distinct by octagon avoidance. The three choices constitute one flexible label of weight two, again contradicting $g=1$.

In these arguments a direct eight-edge route may overlap a four-edge packet in the separate projection. The interiors that must be disjoint here are those used for different eight-edge labels.

## 6. Completion

For groups with no mixed component, [EndpointExposure, equation (2)](../incidence/EndpointExposure.md) says
$$
 2(H-1)+(2\delta-4)w+X-d\le4D.
$$
Subtract the left side and $2w$ from $6D$ to obtain $T$. This proves (1) unless $w=1,D=0$. In this case [EndpointDeficit, Section 6](EndpointDeficit.md#6-clean-groups-and-summation) gives $C=0,d=2$ and either $\delta=0,r=1,X\le2$ or $\delta=1,r=3,X=0$. Both give $T\ge0$.

Now use global notation $q=2n-e,\ \Lambda=8q-n,\ x=2h-|L_2|$ and the differences $E,U,F,B$ from [ZeroChains, equation (1)](ZeroChains.md#1-inputs-and-exact-accounting). Eliminating $t$ via $2t=a+x+2w-2\rho$ and $x=U+2w+\sum_i(X_i-d_i)$ gives
$$
\begin{aligned}
 2(43n-23e)&=6\Lambda-2q\\
 &=12\rho+10E+7U+8F+8B+\sum_i T_i\\
 &\ge10\rho+86\varepsilon .
\end{aligned}
$$
Here $E\ge4\varepsilon$ and $U,F,B\ge2\varepsilon$. When $h=0$, cubicity gives $43n-23e=17n/2$ and $\rho\le3n/2$, enough for the same conclusion.

## Reproduction and scope

Run from this directory using a C++20 compiler and the Lean toolchain on the path.

~~~sh
g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_two_scores.cpp -o /tmp/eastern_two_scores
/tmp/eastern_two_scores | diff -u check_two_scores.txt -
bash check_two_scores.sh | diff -u check_two_scores_lean.txt -
~~~

The tree checks are finite induction certificates in C++. The Lean script checks arithmetic implications under graph hypotheses. It does not replace the proof connecting the tree tables to physical paths or the separate clean-group proof.


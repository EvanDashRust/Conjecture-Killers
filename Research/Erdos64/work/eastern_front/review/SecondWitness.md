# A second witness for the two components of a double owner

**Written theorem, 27 December 2026.** At a hypothetical unrestricted order and size minimum with $h>0$ high vertices, choose an assignment of cubic components to witnesses that first minimizes the number $w$ of double owners and then, among such assignments, minimizes the number of tight doubles as defined below. In the notation of [TwoScores](TwoScores.md), put
$$
 \Gamma=43n-23e,\quad q=2n-e,\quad\Lambda=8q-n .
$$
Then
$$
 \boxed{w\le6\Gamma,\qquad \Lambda\le27\Gamma,\qquad 613e\le1146n.} \tag{1}
$$
The edge-density bound also holds in the cubic case. This theorem leaves the existence of counterexamples open.

The proof uses the full collection of $T$ bounds from TwoScores, including the stronger six-blank version of the restricted tree certificate. It also uses [EqualityTree](../incidence/EqualityTree.md) to rule out tight mixed singles, the clean double-group result of [Clean, Sections 2–3](../parity/Clean.md#3-double-groups) and the four-endpoint rule of [Configurations](../parity/Configurations.md). The new step is deletion of the union of two components **and** their common owner, followed by simultaneous changes in the two- and four-edge projections.

## 1. Setup and slack

Use the conventions of [TwoScores, Section 1](TwoScores.md#1-interface-and-local-objective). All groups are those of the assignment fixed above, unless explicitly changed. A group is tight here if $T=0$ and the cubic subgraph of the group is a forest. We keep the choices maximizing $k'$ in the endpoint assignment. For the eight-edge budget use the options in TwoScores and, if desired, the binary configurations of Clean. The proof only needs the original options in TwoScores and one additional specific configuration in Section 6. Any binary choices on free terminals across disjoint groups can be combined with each other and the original choices, with any promotions among their terminal sets, by Configurations. Enlarging the eight-edge budget only increases the local lower bounds on $C,D,T$ for the same graph.

Let $x=2h-|L_2|$, $y=2h-\sum_i(K_i+u_i)$, and let $\delta_x=(2-b_v)_+$ for a double owner with $b_v$ contacts in $L_2$. Take $\delta_x=0$ at singles, $\delta_y=\delta-\delta_x$, and
$$
 E_x=x-\sum_i\delta_{x,i},\quad E_y=y-\sum_i\delta_{y,i},\quad E=E_x+E_y .
$$
The bounds $E_x,E_y\ge0$ are the two separate projection estimates of [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost). Retain $U=x+\sum_i(d_i-X_i-2w_i)$, $F=2t-\sum_i f_i$, $B=2t-\sum_i g_i$, all nonnegative. Use $A_i=a_i+X_i$ for the blank count, $\rho_i$ for the cubic cycle rank of a group, $\rho=\sum_i\rho_i$, and $H_i=2-C_i$. Thus
$$
 \begin{aligned}
 T_i&=8C_i+4+d_i+(10\delta_i+2)w_i-6r_i+6(u_i+L_i)-A_i,\\
 Z&=\sum_i(T_i+4\rho_i),\\
 2\Gamma&=8\rho+10E+7U+8F+8B+Z. \tag{2}
 \end{aligned}
$$
Since $T_i\ge-2\rho_i$ by TwoScores, $Z$ bounds the number of groups that are not tight. Identity (2) and this last observation hold for any witness assignment, including reassignments for which $w$ might increase.

## 2. Tight doubles

We first give the possibilities up to the cost of projection slack. All tight double owners have exactly two contacts in $L_2$.

For two clean components we use [Clean, Sections 2–3](../parity/Clean.md). A tight double has $\delta=0$ or $1$, $C=D=0$ and $b_v=d=2$. Charge-zero groups can be counted against $E_y$ by deleting their owners in the four-edge projection at a cost of at most one incidence instead of two. For charge one we have the following configuration, where the displayed contact positions are the only contacts of this owner.
* A path on $c_0,c_1,c_2,c_3$ with its ends dual and its two interior sites free.
* A path on $d_1,\ldots,d_5$ with owner contacts at $d_2,d_3$ and free contacts at all remaining sites. The ends may have a further high contact.

Call this a clean block. In this proof a block consists of the two assigned components together with their owner $o$.

There is no tight double with two mixed components. Here are details. The bounds in [TwoScores, Sections 3 and 5](TwoScores.md#3-finite-certificates-independent-of-tree-height) give $d=1$ or $2$, $\delta=u=L=0$, and component blank counts $3,4$ at $d=1$, or $4,4$ at $d=2$. Indeed at $d=1$ reaching the score $21$ requires $9+12$; two four-blank components would permit the dual-root bonus and score at most $16$. At $d=2$ the required score is $24$. The formula for $T$ now gives $C=0$.

Recall the zero-layer equality structure proved at the end of [EndpointDeficit, Section 3](EndpointDeficit.md#3-empty-zeros). Each mixed component has a path of zeros with one fully marked arm of order two modulo three at each zero. Its two remaining pendant pieces have order zero modulo three and have at most their first site unmarked. Each unmarked first site can be included as one more vertex of the zero path in this description. The tail of its pendant piece becomes its arm. The extended path now has one vertex per blank. Omit the first two sites of every arm and pack the other marked sites in consecutive triples. This gives $K-X$ packets with all extended path vertices and arm heads unused.

At second arm sites two positions apart there is a simple six-edge path on unused vertices. If both sites have free contacts, this provides an extra direct route at length eight. The packing estimate [ZeroChains, equation (3)](ZeroChains.md#2-the-marked-packing-with-additional-direct-routes) forbids this at $C=0$. Each such pair therefore requires a distinct owner-only mark when the pairs have disjoint endpoints. A three-blank component needs one such mark; a four-blank component needs two. For $d=2$ this exceeds the available four owner contacts together with the two dual sites. For $d=1$ all three owner-only contacts would be on unused sites, so $f\ge K-X$. This contradicts $C=0$ since $d=1$.

For a mixed component together with a clean one the same score bounds in TwoScores force $\delta=0,r=1,d=2$ and the clean path is fully marked with the two owner contacts at its dual ends. To see strictness in the other cases, if $r=0$ the score is at most $12+6=18$ against a required $21$ or more. If $\delta\ge1$ the score is at most $12+16=28$ against a required $31$ or more. For $\delta=0,r=1$, a gain $n_c>0$ gives at most $12-4=8$ against at least $11$. At $n_c=0$ the improvement for a clean dual end at $d=1$ and the ordinary estimate at $d=0$ both give strictness.

In the surviving case the mixed blank count $A_m$ satisfies
$$
 0=T=8C+2+6(u+L)-A_m,\qquad
 0=3T\ge6+10(u+L)-R_m .
$$
Here $R_m\le12$, improving to $2$ at $A_m\ge6$ by the capped tree certificate in TwoScores. Thus $u=L=C=0$ and $A_m=2$. The mixed component has exactly two owner contacts, both in $L_1$.

We can count some of these last groups against $E_y$ as well. Form the path of actual zeros with its regular arms and two additional pieces as above. In the all-highs four-edge projection, delete the owner. If any one owner contact in the mixed component lies on a regular arm, protect it in a full packing there. If such a contact lies beyond position one on an additional piece of order $3j$, reserve position one, protect the contact in the remaining $3(j-1)+2$ sites and use the reserved site with the regular arm head in a triple through the zero. The regular arm has positive remainder so this head can be reserved too. In either case we keep the full base weight before losing at most one incidence to the deletion. Both clean contacts are avoided by choosing the other high at each end. All these choices use the full high contacts including unmarked ones. They apply simultaneously across disjoint groups, together with the clean charge-zero deletion. The number of all groups so counted is at most $E_y$.

We are left with both owner contacts on the first sites of the two additional pieces. The case of one actual zero and one unmarked first site is impossible. Thus there are two adjacent actual zeros and every site is marked.

## 3. A bounded mixed block

Write $z,w'$ for the two zeros. At $z$ the regular pendant arm starts with $a,b$ and the additional pendant piece is $x_1,\ldots,x_s$. At $w'$ write $a',b'$ and $y_1,\ldots,y_{s'}$ in the same way. Here $a,b$ are local site names only. Orient so $s\ge s'$. The owner $o$ meets $x_1,y_1$ and the two dual ends of the clean path. Every other site has a free contact.

Both $s,s'$ are positive multiples of three. Their first triples and a clean triple at an end supply three disjoint legs, so $g\ge2$. Also $f\ge K-2$ from the base packing by dropping at most two packets on the additional pieces. Since $C=0$, $f+g=K$, so $g=2$.

The clean path now has order four. Order seven is forbidden by the octagon through $o$. At order at least ten the first seven sites give a direct eight-edge route disjoint from the leg at the other end and both additional-piece legs, contradicting $g=2$. Again name this path $c_0,c_1,c_2,c_3$. Both regular arms have order two. A third site on one arm would give a six-edge path to the second site of the opposite regular arm, providing an additional direct route disjoint from all three legs.

The only possibilities for $(s,s')$ are $(3,3)$ and $(6,3)$. In the displays below a list of seven vertices is the interior of an eight-edge route, with a free high neighbor adjoined at either end. If $s\ge9$, take the three disjoint interiors
$$
 \begin{gathered}
 c_0,c_1,c_2,c_3,o,x_1,x_2,\\
 b,a,z,w',y_1,y_2,y_3,\\
 x_3,x_4,x_5,x_6,x_7,x_8,x_9 .
 \end{gathered}
$$
If $s=s'=6$ take $a,z,x_1,x_2,x_3,x_4,x_5$ together with the following weight-two label on three free contacts:
$$
 \begin{gathered}
 c_2,c_3,o,y_1,w',a',b',\\
 c_2,c_3,o,y_1,y_2,y_3,y_4,\\
 b',a',w',y_1,y_2,y_3,y_4 .
 \end{gathered}
$$
Both constructions contradict $g=2$. Call the remaining paired configuration with $s=3,6$ and $s'=3$ a mixed block.

## 4. Finding a second witness

For every block delete **both** components together with $o$. Some vertices remain because there are free contacts on the clean four-site path. Every remaining cubic vertex retains its degree, since the owner has no contacts elsewhere. Order minimality yields a high vertex $u\ne o$ with at most two contacts outside the block. Call this a second witness. It meets the block at least twice, so it cannot be another double owner. Choose one second witness per block.

If $u$ is a single owner, it has degree four and exactly two contacts in the block. Neither is on the clean four-site path, where every contact is free or $o$. Thus both are on the other component, necessarily at $L_2$ sites since all its sites are marked. A single owner can do this for only one block. For all such choices simultaneously reassign that other component to its second witness. The previous double owner still owns the four-site path, and $u$ is now a double owner. This is a valid assignment with the same set of owners. None of the new double groups can be tight. In the clean-block case the transferred component has remainder two and both contacts at its ends. In the mixed-block case its two contacts are in $L_2$. Neither is among the tight possibilities of Section 2, including those previously counted against $E_y$. The other, unchanged groups have exactly the same local costs since the owner set and the free set are unchanged and the projection choices are optimized locally. Hence any such reassignment preserves $w$ and decreases the number of tight doubles. The tie-break on assignments rules it out.

All subsequent counts are in the original assignment. If the second witness $u$ is free it meets **both** components. Otherwise reassigning a component to $u$ would decrease $w$. Since each chosen block uses at least $\deg(u)-2$ contacts, a common second witness for two blocks has degree four, two contacts per block, and none outside them.

## 5. Local costs of erasing a free second witness

Use two separate projections on the high vertices.

* At length two first delete **every** double owner. Relative to the saving $\sum\delta_x$, the cost is at most $J=\sum_{v\ {\rm double}}(b_v-2)_+$. By Section 2 only groups that are not tight contribute to $J$.
* At length four start with the all-high packing of [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost), including its double deletions and extra spoke paths giving the $\sum\delta_y$ saving. We may vary the local packing and deleted owners independently in each group. Use the baseline here, without counting the optional $E_y$ gains of Section 2 a second time.

In a block with chosen free second witness $u$, remove $u$ from both terminal sets. First count the local costs assuming all other free terminals available. Let $r_E$ be the lost two-edge labels within the block, beyond the deletion of the double owners already made. Let $r_F$ be the net loss of four-edge weight there relative to the $\delta_y$ baseline, crediting two for any additional deletion of $o$. A new spoke can earn a negative cost. We will obtain
$$
 r_E+r_F\le1 \tag{3}
$$
apart from an exception counted against $B$. If the chosen witness has only two contacts in this block, the construction will not use $u$ internally.

Two sites meeting $u$ cannot be joined in the block by a simple path of two or six edges avoiding $u$. This would give a physical square or octagon. The two-edge labels at both ends of $c_0,\ldots,c_3$ were already lost by deleting $o$.

### Clean block

Only one of $c_0,c_3$ together with $d_5$ can meet $u$. Indeed the possible distances to $o$ from the two ends are $1,4$, and from the two interior sites $2,3$. On the other component the distances from $d_1,d_4$ are $2,3$ and from $d_5$ are $3,4$. All cross-pairs except an end with $d_5$ permit sum six. Both ends together are excluded by the two-edge path through $o$. Thus $r_E=1$. At length four take the clean triple omitting the chosen end and the triple $d_1,d_2,d_3$. This last label is lost to deletion of $o$, as already allowed in the charge-one baseline, so $r_F=0$.

### Mixed block with an interior clean contact

If $u$ meets $c_1$ or $c_2$, its only possible mixed contacts are $x_2,y_2$ and, at $s=6$, $x_5,x_6$. This follows from the paths of lengths two or three to $o$, then lengths three or four from $o$ to every excluded mixed site having a free contact.

When $u$ meets neither clean end, $r_E\le1$. At length four additionally delete $o$, and use the path through $c_0,o,c_3$ joining the other contacts at the two ends. Lose the two initial triples of $x,y$, offset by the two units for deleting $o$. At $s=6$ retain $x_4,x_5,x_6$ by choosing a high neighbor different from $u$ at $x_6$. This gives $r_F\le0$.

When $u$ meets a clean end, orient so it meets $c_0$. It cannot meet $c_2$ or $c_3$ by two-edge paths. From $c_0$ there are six-edge paths to $b,b',x_2,y_2$ and, when present, $x_5$. For instance use
$$
 (c_0,o,y_1,w',z,a,b),\qquad(c_0,o,y_1,w',z,x_1,x_2)
$$
and their reflections on the mixed component. Only $x_6$ remains as a mixed contact in this case, so $r_E=1$. Keep $o$ at length four. Use $c_0,c_1,c_2$ with terminal $o$ at $c_0$, and retain all other base triples by choosing the other high neighbor at $x_6$. Again $r_F=0$.

### Mixed block with only an end contact on the clean path

Orient so $u$ meets $c_0$. As just seen, $u$ can meet only $a,a',x_3,y_3$ and, when present, $x_4,x_6$ in the mixed component. Keep $o$ at length four and omit $c_0$ by using $c_1,c_2,c_3$. Always choose high neighbors other than $u$ at $L_2$ ends.

If $s=3$, $u$ cannot meet both $x_3,y_3$, at distance six through $o$. Thus $r_E\le1$ and the ordinary first triples of $x,y$ give $r_F=0$.

Suppose $s=6$. Keep $y_1,y_2,y_3$ throughout. Here $r_E$ counts precisely the contacts of $u$ at $x_6,y_3$.

* If $u$ meets $x_6$, it cannot meet $x_4$. Use the two triples $x_1,z,a$ and $x_2,x_3,x_4$. At most one label is lost, when $u$ meets $a$. Also add a spoke $o,c_0,u,x_6,h$ with the other high neighbor $h$ at $x_6$. This gives $r_F\le0$. If $u$ meets $y_3$ too, it cannot meet $a$ by the path $a,z,x_1,o,y_1,y_2,y_3$. In this case $r_F\le-1$, as needed. When $u$ has only two contacts in the block, no spoke is needed for (3) and we omit it.
* If $u$ meets $y_3$ but not $x_6$, both $a$ and $x_3$ are excluded by six-edge paths via $o$. Use $x_1,z,a$ and $x_3,x_4,x_5$ for $r_F=0$.
* If $u$ meets neither, $r_E=0$. The ordinary $x$ triples cost at most one unless $u$ meets both $x_3,x_4$. In that event use $x_1,z,a$ and $x_4,x_5,x_6$, losing just one unless $u$ also meets $a$.

## 6. The remaining four contacts

In the last exception $u$ meets $c_0,a,x_3,x_4$. Let $P,C',S$ be free high contacts at $b,c_1,y_3$ respectively. Consider these interior lists.
$$
\begin{array}{c|l}
 uP&c_0,o,y_1,w',z,a,b\\
 C'P&c_1,c_0,o,x_1,z,a,b\\
 uC'&x_3,x_2,x_1,o,c_3,c_2,c_1\\
 C'S&c_1,c_2,c_3,o,y_1,y_2,y_3\\
 uS&a,z,x_1,o,y_1,y_2,y_3\\
 PS&b,a,z,w',y_1,y_2,y_3
\end{array}
$$
All four terminals are distinct by octagon avoidance. Moreover $C'S$ as displayed and $Pu$ via $b,a,z,x_1,x_2,x_3,x_4$ are simultaneous disjoint routes. Thus [Configurations](../parity/Configurations.md#two-strict-gains) gives weight three on this block at length eight. This improvement over $g=2$ applies on all these blocks at once and is compatible with the other groups' eight-edge choices. Their number is at most $B$.

## 7. Simultaneous deletions

Use every remaining free second witness, once each, including both chosen blocks when a witness was used twice. Write $j_1,j_2$ for the number chosen on one, respectively two, blocks. In the latter case there are two contacts in each block and no others. By Section 5 no construction on those two blocks needs this witness internally. Otherwise each removed free witness used internally is used only in its own block. The additional paths through a deleted owner or a deleted free witness have disjoint interiors from all the other labels of their projection, and no such interior remains a terminal.

First apply the cost calculations in (3) within the chosen blocks. It remains to remove from these choices, and from the base choices elsewhere, incidences at the at most $2j_1$ exterior contacts. The total extra cost at lengths two and four together is at most the number of such contacts, even when an exterior contact hits another chosen block.

* An $L_1$ contact does not occur in the two-edge projection and costs at most one at length four.
* At an $L_2$ site with a double owner, the two-edge label is already gone. The four-edge loss is at most one, including when the site serves an extra spoke. Each site is used by at most one label, with at most one terminal chosen at that site.
* At an $L_2$ site with two non-double high neighbors, if one neighbor survives then the four-edge route can use that neighbor, and at most the two-edge label is lost. If both are deleted, the loss is at most two. It is paid by two exterior contacts, or by one exterior contact and the two-edge loss already charged to the local deletion. This includes the case of the spoke through $u$ at $x_6$, which can simply be dropped when its other terminal is removed.

Choosing a surviving contact for an outer site never creates coincident terminals on a length-four path, since that would be a physical square. For a three-terminal label restrict to the surviving terminals and lose at most one unit per deleted incidence. These changes use no new interiors. This proves the asserted total cost bound.

Removing $j_1+j_2$ free terminals from both projections saves four units each. Applying the projection bounds, with no extra constant when a terminal set might be empty, therefore gives
$$
 E\ge4(j_1+j_2)-J-(j_1+2j_2)-2j_1=j_1+2j_2-J . \tag{4}
$$
The number of tight doubles is bounded by
$$
 E_y+B+E+J . \tag{5}
$$
Here the estimates on $E_y$ and $E$ use separate choices, each in the same original assignment. We have $J\le2Z$ and there are at most $Z$ other doubles. By (2),
$$
 w\le3Z+2E+B\le6\Gamma .
$$

## 8. The density estimate

Write $k_i=u_i+L_i$ and set
$$
 W_i=a_i+2(w_i+D_i+k_i)+\delta_{x,i}+4J_i,\qquad
 J_i=\begin{cases}(b_v-2)_+&\text{double},\\0&\text{single}.\end{cases}
$$
Every tight double satisfies $W_i\le4$ by Section 2. A tight clean single has $W_i=0$ by Clean. There are no tight mixed singles by the strictness theorem [EqualityTree](../incidence/EqualityTree.md). We will prove on every other group that
$$
 W_i\le27(T_i+4\rho_i). \tag{6}
$$

For a clean group the estimate $T\ge2D-2w$ of Clean and $\delta_x+4J_i\le8$ give $W_i\le T+12$, enough since $T+4\rho_i\ge1$. On a mixed single, (4) of TwoScores with $S\le16$ gives
$$
 4A+10k\le3T+52+21d,\qquad
 32C+34k\le7T+36+17d\le7T+70 .
$$
Also $W_i\le10C+8k+6+d-T$. At $T=1$ we have $C+k\le2$ and hence $W_i\le27$. At $T\ge2$ the linear bounds give (6) directly.

For a double with a mixed component, $r\le2$, $r\le1+2\delta$ and $\delta_x+4J_i\le4\delta$. The same tree score $S\le16$ applies to each of its two components, including a clean one by the same spanning tree argument. Consequently
$$
 \begin{aligned}
  4A+10k&\le 3T+62+21d-30\delta+10r,\\
  32C+34k&\le 7T+38+17d-70\delta+34r,\\
  W_i&\le 10C+8k+10+d+18\delta-8r-T .
 \end{aligned}
$$
Together these give $16W_i\le19T+350+101d-62\delta+42r$, enough at $T\ge2$ and whenever $\rho_i>0$ since $T\ge-2\rho_i$.

The only remaining case is a double meeting the zero layer with $T=1,\rho_i=0$. We give the short score check. Use the first line of TwoScores (4), taking the bonus at $d=1$ where helpful. For two mixed components, $R\ge18+30\delta+10k$ and $R\le24$. Thus $\delta=k=0$, and each component must have at most five blanks since otherwise $R\le2+12$. For just one mixed component with $r=0$ or $\delta\ge1$, the necessary condition is
$$
 18+30\delta+10k\le10r+R_m+R_c .
$$
Here $R_m\le12$, and $R_c\le6,8,16$ at $r=0,1,2$ respectively. Only $r=0,\delta=0$ and $r=2,\delta=1$ survive, both requiring $k=0,R_m=12$ and the maximum clean score. Thus $A_m=4$ and there are at most two further blanks in the clean component. Finally at $\delta=0,r=1$, the argument of Section 2 needs a minor change. If $n_c>0$ then $R_c\le-4$ and $R_m\le12$, giving $3T\ge3$. Equality here requires $R_m=12,k=0,n_c=1$ and $X_c\le4$. All other surviving cases have $d=2$, both clean ends dual, $X_c=0$, and $3+10k\le R_m$, giving $k=0,A_m\le5$. In all cases $\delta\le1,k=0,A\le10$. The defining expression for $T$ gives $C\le1$ using $r\le1+2\delta$ and $r\le2$. Now $D\le4$ and $W_i\le10+2(1+4)+4=24$, proving (6).

Sum (6) and use (5). By ZeroChains (1), $2t=a+x+2w-2\rho$ and $x=E_x+\sum\delta_x$,
$$
 \begin{aligned}
 2\Lambda
 &= E_x+2\rho+4E+2U+2F+2B+\sum_iW_i-4J\\
 &\le E_x+2\rho+4E+2U+2F+2B+27Z+4(E_y+B+E)\\
 &\le54\Gamma .
 \end{aligned}
$$
As $\Gamma=3\Lambda-q$, this gives $27q\le80\Lambda$ and $613q\ge80n$. The density conclusion follows. When $h=0$, the density bound follows immediately from $e=3n/2$.


## Reproduction and scope

Run from this directory with Python 3 and the Lean toolchain on the path.

~~~sh
python3 -B check_witness.py | diff -u check_witness.txt -
bash check_witness.sh | diff -u check_witness_lean.txt -
~~~

The Python check replays both long-arm contradictions and all contact choices for a free second witness on the remaining three shapes, excluding only pairs at a forbidden distance or the symmetry of reflecting the four-site path. It verifies the local routes and costs with separate names on all other high contacts. The written proof handles common high neighbors by physical cycle avoidance, simultaneous choices across blocks and the parity step. The Lean check is conditional arithmetic. The graph argument itself and the tree certificates it invokes are separate.

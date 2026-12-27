# An eight-edge projection along the zero layer

**Written theorem, 27 December 2026.** In a nonempty finite simple graph of minimum degree at least three with no dyadic simple cycle, minimize the order $n$ first and the edge count $e$ second over this unrestricted class. Then
$$
 \boxed{159n-85e\ \ge\ 20\rho+x+157\varepsilon,\qquad e/n\le159/85.}
$$
Here $\rho$ counts independent cycles in the subgraph on cubic vertices, $x$ is the two-edge projection slack and $\varepsilon$ indicates that a high vertex is free. The result uses [EndpointExposure](incidence/EndpointExposure.md) and hence the small two-hole check there. The new zero-layer estimates are analytic. All comparisons with one exceptional degree are confined to the [uniform projection bound](WholeComponents.md#1-a-uniform-projection-with-choices), where $2h-1<n$. This is a density bound and leaves cubic graphs possible.

## 1. What remains to pay for

Use [WholeComponents](WholeComponents.md) for the layers, groups and $\delta_i$, [StrictGap](StrictGap.md) for marked packets and [EndpointExposure](incidence/EndpointExposure.md) for the slack notation. Take $h>0$, as in the cubic case $x=\varepsilon=0$ and $\rho\le3n/2$. Write $a=|L_0|$, where $L_0$ consists of cubic vertices without high neighbors. Write $w$ for the number of double owners, $t$ for the number of free high vertices, $m=h-t$ for the number of groups. The basic identities are
$$
 q=2n-e=h+(a+x)/2,\quad 2t=a+x+2w-2\rho,\quad
 \Lambda=8q-n,\quad Z=4\Lambda-q=58n-31e .
$$

Within a group use the following notation, suppressing the index $i$ in local arguments.

* $w_i$ indicates a double owner, $r_i$ sums the clean remainders and $d_i$ counts dual sites capped at two. $X_i$ counts unmarked sites. A marked site has a high neighbor that is free, the group owner, or both.
* $K_i$ counts base triples. Write $k_i$ for the extra weight denoted $k'_i$ in the earlier proofs. Put $L_i=2a_i+2k_i-R_i$, where $R_i$ is the sum of remainders touching the zero layer. In particular $L_i=P_1+2C_0$, with $P_1$ the number of touching pieces of remainder one and $C_0$ the number of zero-layer vertices receiving no assigned end. In local formulas $L_i$ is a number, distinct from the vertex layers.
* $M$ is the maximum weight of a packing of marked packets as in [StrictGap, Section 2](StrictGap.md#2-include-the-centers-in-the-marked-packing). Use $f_i$ for the four-edge weight and $g_i$ for the eight-edge weight, enlarged below. Retain
$$
 H_i=K_i+k_i-X_i-f_i-g_i+d_i,\qquad
 D_i=3+2\delta_i-r_i-H_i,\qquad \eta_i=2-H_i .
$$
Both $D_i$ and $\eta_i$ are nonnegative. Use also
$$
 \nu_i=M-K_i+X_i-k_i,\qquad
 0\le\nu_i\le\eta_i,\qquad g_i\le d_i+\eta_i-\nu_i. \tag{1}
$$
Indeed $\nu_i=N-k_i$ with $N$ as in EndpointExposure, whose packet argument gives $N\ge k_i$ and $M-f_i-g_i+d_i\le2$. For the last inequality use $M\le f_i+2$. If $d_i=0$ then $\nu_i\le\eta_i-1$.

At length eight let a group choose any collection of two- and three-terminal labels with disjoint interiors in the group and possibly its owner, with free high vertices as terminals. Alternatively allow the owner **as a terminal** at cost two, requiring interiors to consist only of cubic vertices of the group, including $L_0$. Let $g_i$ be the largest net weight. Choices in different groups can be made simultaneously. The owners used internally are never used as terminals, and the projection is on the free set plus just the extra terminals. In particular $\sum g_i\le2t-2\varepsilon$. Any family of $p$ disjoint paths on seven cubic vertices with marked ends therefore gives $p\le g_i+2$, or $p\le g_i$ when both ends have free contacts. Coincident chosen high ends would yield an octagon. The arguments giving (1) and the previous local bounds survive this enlargement.

Retain the slacks $E,U,F,B$ of EndpointExposure, so
$$
 E=x+y-\sum\delta_i\ge4\varepsilon,\quad
 U=x-2w+\sum(d_i-X_i),\quad F=2t-\sum f_i,\quad B=2t-\sum g_i,
 \qquad U,F,B\ge2\varepsilon .
$$
Define
$$
 \begin{aligned}
 T_i&=2(H_i-1)+(2\delta_i-4)w_i+X_i-d_i,\\
 s_i&=8(D_i+k_i+L_i)-T_i,\qquad
 C_i=a_i+2(w_i+D_i+k_i+L_i).
 \end{aligned}
$$
Equation (1) of [EndpointExposure](incidence/EndpointExposure.md) and the formula for $2t$ give the exact identities
$$
 \begin{aligned}
 2\Lambda&=x+2\rho+4E+2U+2F+2B+\sum C_i,\\
 2Z&=x+14\rho+14E+9U+10F+10B+\sum s_i.
 \end{aligned}\tag{2}
$$
We will show $C_i\le3s_i$. Recall $s_i\ge4D_i+3k_i+6L_i$ from the endpoint argument.

## 2. Exposing both ends of internal pieces

Work within one group. Call a whole cubic component *mixed* if it contains a vertex of $L_0$. Write $\tau$ for their number. A touching piece in $D_0$ has two links to the zero layer (internal) or one (pendant). Let $I_j$ count internal pieces of remainder $j$, with sum $I$. Let $n_0,n_+,n_c$ be the sums from EndpointExposure of the nonnegative local savings $n_P=M_P-\lfloor|P|/3\rfloor+z_P$ over touching pieces of remainder zero, touching pieces of positive remainder and clean pieces, respectively. Here $M_P$ is the maximum ordinary marked triple packing within $P$ and $z_P$ its unmarked count. Thus
$$
 n_0+n_++n_c\le N=\nu+k.
$$
Any positive-remainder piece with an unmarked site contributes at least one by protection.

We improve the exposure estimate of [EndpointExposure, Section 2](incidence/EndpointExposure.md#2-counting-unused-sites-by-exposing-ends). Use its special zero-remainder pieces and write $Z_*$ for the number of their marked ends offered at zero-layer vertices. Its packing exposes these ends without losing any marked triple. Alongside these offers use all originally assigned ends and both ends of each internal piece of remainder two. If a site receives $j\ge1$ offers, use the full flexible weight $j-1$. Discarding unmarked ends on the positive pieces loses at most one unit per such site, including any losses to base triples. No end is offered twice. The total original assignment count is $a-C_0+k$. Consequently
$$
 M\ge K-X+n_0+n_c+k-C_0+I_2+Z_*,
 \qquad I_2+Z_*\le C_0+\nu-n_0-n_c. \tag{3}
$$
In a **different** packing, give up one ordinary triple on every internal piece of remainder zero and offer both ends. On this piece take the remaining triples strictly between those ends. Use the ordinary assignments and the extra $I_2$ offers as before, without any special offers. Each newly opened piece now supplies two offers at a cost of one. All unmarked losses are covered by $X$. This gives
$$
 I_0+I_2\le C_0+\nu,\qquad I\le C_0+\nu+P_1 . \tag{4}
$$
Even two links to the same zero vertex cause no problem. The two offered sites are distinct. A singleton can only make the original single offer.

Write $j_*=1$ if the group is double with one mixed component, $\delta=0$ and $r=1$, and zero otherwise. The unmarked count satisfies
$$
 X\le 5\nu+4k-n_++2L+2(1+w)-r-j_* . \tag{5}
$$
Indeed the special pieces cost at most
$$
 Z_*+C_0+2\tau+I_2+P_1
 \le L+2\tau+\nu-n_0-n_c
$$
by the pendant count of EndpointExposure and (3). Nonspecial touching pieces of remainder zero cost at most $5n_0$, the positive touching pieces at most $3n_++P_1$ and the clean pieces at most $3n_c+2(1+w-\tau)-r$. Adding gives
$$
 X\le \nu+4n_0+3n_++2n_c+2L+2(1+w)-r.
$$
Use $n_0+n_++n_c\le\nu+k$. When $j_*=1$, either $n_c\ge1$, saving two, or the only clean component has no unmarked sites by protection, saving one.

## 3. A forest on the zero layer

Take a spanning forest of the edges directly joining zero-layer vertices of the group. Its number $c$ of components is at most $\tau+I$, since the internal pieces together with the direct edges connect the zero vertices in each mixed component.

Call a vertex good when it has an assigned pendant piece of remainder two whose first two sites, read from this vertex, are marked. Fix one such piece at each good vertex. The pieces are distinct because pendant pieces have just one link to the zero layer. The number $b_0$ of other vertices satisfies
$$
 b_0\le C_0+P_1+I_2+n_+\le L+\nu+n_+ . \tag{6}
$$
Indeed an assigned end is either on a remainder-one piece, an internal remainder-two piece, or a pendant remainder-two piece. A failure of the two marks in the last case contributes to $n_+$. Every assigned vertex has degree at most two in the forest, including the assigned vertices that failed the test.

Let $p$ be the maximum number of vertex-disjoint three-vertex paths in the forest with both ends good. We have
$$
 a\le 2c+2b_0+C_0+3p. \tag{7}
$$
The degree sum of good vertices is at least $2(a-c)-2b_0-C_0$. As in [TreeCover, Section 3](projection/TreeCover.md#3-hitting-all-marked-triples), the paths have a hitting set of size at most $p$. Root the trees, take a path whose vertex nearest the root is as deep as possible, record that vertex and discard all paths through it. Every path intersecting the chosen one is discarded, so iteration gives the hitting set. Outside this set each remaining vertex has at most one remaining good neighbor. In counting good degrees back in the full forest, a deleted good vertex has degree at most two, and any deleted vertex has degree at most three. Thus the good degree sum is at most $a+3p$, which proves (7).

Extending each path by the two sites at either end now gives seven cubic vertices with marked ends. These paths are disjoint. Thus $p\le g+2$. In the case $j_*=1$, the owner has only two contacts on the mixed component. At most two good vertices have a selected second site with no free contact. Redefine good by dropping these at most two vertices, still of forest degree at most two. This adds at most four to the right of (7), but gives $p\le g$ on the new good vertices. Using (4) and (6) in (7) gives in both cases
$$
 a\le 2\tau+4L+4\nu+2n_++3g+6-2j_*. \tag{8}
$$
Here $2C_0+2P_1+2L+C_0\le4L$.

## 4. The local inequality

We prove $C\le3s$. With no mixed component, use $a=k=L=0$ and $s\ge4D$. This suffices unless the group is double with $D=0$. In that case $H=2$, $r=1+2\delta$, $d\ge1$ and $\nu=0$. For $\delta=1$ both components have positive remainder, so $X=0$ and $s=d$. For $\delta=0$ one component has positive remainder and the other zero. Then $X\le2$ by the piece bound in EndpointExposure, so $s=2-X+d\ge1$. No larger charge is possible because $r\le4$.

Suppose the group contains a mixed component. Use $H=2-\eta$ and $D=1+2\delta-r+\eta$. From (5), (8) and $g\le d+\eta-\nu$,
$$
 \begin{aligned}
 3s-C\ &\ge 22D-18-2\tau+3\eta+(4-6\delta)w+3r-16\nu+10k+12L+n_++5j_*\\
 &\ge 4-2\tau+4w+38\delta-19r+9\eta+10k+12L+n_++5j_* .
 \end{aligned}
$$
The last line uses $\nu\le\eta$ and $w\delta=\delta$. Since $r=0$ if $\tau=1+w$ and $r\le2$ otherwise, the right side is nonnegative except possibly at $w=\tau=1,\ \delta=0,\ r=1$, precisely $j_*=1$. Even then the right side is nonnegative unless $\eta=k=L=0$.

### Zero-loss mixed pair

In this last case $H=2,\ D=0,\ \nu=0$ and (5) gives $X\le2$. The clean component is a path of order $3k_0+1$ with $k_0\ge1$. Its owner contacts are precisely both ends, and the two contacts on the mixed component are in the layer with one high neighbor. This follows from $\delta=0$ and the definition of the double-owner charge. There are no unmarked sites in any piece of positive remainder, because $N=\nu+k=0$. There is a dual end since $d\ge1$ by (1). Start the clean path packing there. The first triple can serve as a leg and every one of the $k_0$ triples has free contacts at both ends.

By (4) and (6) there are no internal pieces and all zero vertices are good. They form a connected graph of maximum degree two, so its spanning forest is a path, including the singleton possibility. On every assigned pendant path leave its first two sites unused. This retains the full base count. Pack all other mixed pieces, discarding at most $X$ triples that lack marked endpoints. Let $\ell\le2$ be the number of retained mixed triples without free contacts at both ends. These triples give disjoint legs. Together with the first clean leg they yield weight $\ell$ at length eight, even when $\ell=2$, by the three-terminal choice. Thus
$$
 f\ge K-X-\ell,\qquad g\ge\ell .
$$
Since $H=K-X-f-g+d=2$ we must have $d=2$ and $g=\ell$.

At most $2-g$ of the unused second sites on the chosen pendant paths can lack a free contact. Each such site must meet the owner, and $g$ of the two contacts on the mixed component are already used on the retained legs. In fact if $g=0$ none can lack a free contact. Otherwise the second site would have just one high neighbor and its path would have order at least five. Sites two through four, all marked, would give another leg by square avoidance, yielding weight one with the clean leg.

Consequently at most one of the unused second sites lacks a free contact. Four consecutive zero vertices would contain a consecutive triple with both outer second sites free, using either the first and third or the second and fourth vertices. This yields another direct eight-edge label. It is disjoint from the preceding leg construction, which used no zero vertices or reserved first two sites. That would exceed $g$. Thus $a\le3$ and
$$
 C=a+2\le5,\qquad s=4-X\ge2.
$$
This proves the local claim.

## 5. Summation

Subtract the first line of (2) from three times the second. We obtain
$$
 2(159n-85e)=2(3Z-\Lambda)
 \ge 2x+40\rho+38E+25U+28F+28B
 \ge 2x+40\rho+314\varepsilon .
$$
This proves the stated bound. In particular (7) does not rely on lifting any cycle containing both four- and eight-edge labels. The two lengths have independent terminal sets and independent choices.

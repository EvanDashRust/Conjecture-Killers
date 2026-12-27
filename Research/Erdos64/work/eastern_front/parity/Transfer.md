# Transferring the four-edge count between owners

**Written theorem with finite certificates, 27 December 2026.** If the Erdős–Gyárfás conjecture has a counterexample, minimize its order $n$ and then its number $e$ of edges among all finite simple nonempty counterexamples of that order. With $\rho$ the cycle rank of its cubic subgraph, and $\varepsilon$ the indicator that at least one high vertex is free in the assignment below,
$$
 \boxed{6(501n-268e)\ge379\rho+2622\varepsilon,\qquad
        e/n\le 501/268 = 1.869402985\ldots .}
$$
This estimate is strictly below $43/23$. It leaves cubic graphs possible.

A single owner has at most two contacts outside its assigned component. We show that certain short paths use up both of those contacts in exceptional groups. Otherwise deleting their owners saves capacity in the four-edge projection, even after accounting for other deletions. Separately, some owners can be restored as terminals without any net charge. If one of their contacts is in the right place on another path, its owner can then take a larger packing. Counting the same two contacts in these two tests is what rules out simultaneous saturation.

## 1. Inputs and notation

Use the grouping and uniform path rules of [WholeComponents](../WholeComponents.md), the local estimates of [PhaseTree](../incidence/PhaseTree.md), [the strictness of mixed singles](../incidence/EqualityTree.md), [Clean](Clean.md) and [CutClosure, Section 2](../projection/CutClosure.md#2-tight-doubles-in-a-forest). We need only that section's analysis of tight doubles from the cut argument. The finite checks in these references are part of the proof. The [Lean arithmetic](Transfer.lean) is conditional on the graph estimates.

Let $h$ count vertices of degree at least four, called high. They form an independent set by edge minimality. Each remaining vertex is cubic and in $L_j$ according to its $j=0,1,2$ high neighbors. A cubic vertex with three high neighbors could be deleted. The case $h=0$ follows from $e=3n/2,\rho\le3n/2$, so take $h>0$. For each whole cubic component choose a high owner having at most two contacts outside it. Such an owner exists since deleting the component otherwise leaves a smaller counterexample. Each owner gets one or two components, its group. Each double owner has degree four and exactly two contacts within each of its components. Write $t$ for the number of highs owning no components, called free. Write $\varepsilon=\mathbf 1_{t>0}$.

The local variables are as in [Clean, Section 1](Clean.md#1-statement). Recall $a$ counts vertices of $L_0$, the zeros. A site is a cubic vertex outside $L_0$. It is marked if it has a free contact or an owner contact. The letters A,V,D,X record respectively free only, owner only, both and neither. Write $X$ also for the number of unmarked sites, and $d$ for the number of dual sites capped at two. Write $w=0,1$ for the double indicator, $r$ for the sum of remainders on entire clean components, $K$ for the base triple count, $u$ for extra weight through zeros, $l=u+L$ with $L$ the remainder loss, and $\delta=\delta_x+\delta_y$ for the double charge. Use $f,g$ for the four- and eight-edge weights on free highs, with the enlargement of $g$ on clean singles in Clean. The two local terms used here are
$$
 C=2-K-u+X+f+g-d,\qquad
 T=8C+4+d+2w+10\delta-6r+6l-a-X .
$$
Both are nonnegative. Let $\rho_i$ be each group's contribution to $\rho$. We use a subscript $i$ or a summation sign when needed to distinguish local from global variables.

Write $q=2n-e$, $x=2h-|L_2|,\ y=2h-\sum(K+u)$ and keep the nonnegative differences
$$
 E_x=x-\sum\delta_x,\qquad E_y=y-\sum\delta_y,\qquad E=E_x+E_y,\qquad
 U=x+\sum(d-X-2w),\quad F=2t-\sum f,\quad B=2t-\sum g .
$$
Each of $E_x,E_y,U,F,B$ is at least $2\varepsilon$. Use the identity in PhaseTree
$$
 2(43n-23e)=12\rho+10E+7U+8F+8B+\sum T . \tag{1}
$$
The following identities will be convenient:
$$
\begin{aligned}
 \sum(g-C-2w+\delta)&=U+F-E,\\
 \sum(C-a-\delta)&=x+E-U-F-B-2\rho,\\
 q&=x-\rho+\sum(1+w+a).
\end{aligned}\tag{2}
$$
Indeed sum the definition of $C$ and use the number $h-t$ of groups, $2t=x+\sum(a+2w)-2\rho$ and $2q=2h+\sum a+x$. The second identity counts the groups needed to support a large eight-edge packing.


## 2. The groups at equality

Call groups with $T=0$ tight. Use the following **exceptional** collection $\mathcal R$.

* All groups with $T>0$ or $\rho_i>0$.
* The acyclic tight clean doubles of charge zero, and those acyclic tight mixed doubles admitting the extra deletion of CutClosure Section 2. Write $j$ for the total number in this second item.

These $j$ groups have $d=2$, and their only two $L_2$ contacts to the owner are both dual. Deleting their owners in the four-edge count gains one unit per group simultaneously with the usual double charges. Thus $j\le E_y$. Put $b=|\mathcal R|$. Then
$$
 \sum_{i\in\mathcal R}\max(1,T_i)\le \sum_i T_i+\rho+j . \tag{3}
$$

Here are the remaining groups. All have $T=\rho_i=0$. No mixed single is possible by EqualityTree. The letters in a word may be reversed. Use lower-case $s$ for the number of remaining single groups whose path order is two modulo three.

|Count|Class|$C$|$a$|$d-X-2w$|$g-C-2w+\delta$|
|---|---|---:|---:|---:|---:|
|$P$|DAAD|0|0|2|0|
|$c$|All five-site singles|1|0|0|$-1$|
|$v$|VAAVVAAV|1|0|0|0|
|$H$|The eight- or eleven-site singles with $d=1$|1|0|0|0|
|$N$|The seventeen-site single|1|0|0|1|
|$J$|Clean doubles with $\delta=1$|0|0|0|0|
|$Z$|Mixed doubles retained with $\delta=0$|0|2|0|$\ge0$|

The single and clean-double rows are [the clean classification](Clean.md). For the last row we recall the details of the reduction. In a tight acyclic double with a mixed component, the estimates of PhaseTree force either two mixed components, each with at most four blanks $a_i+X_i$ in that component, or one mixed component with a fully marked clean path of remainder one and two dual ends, $d=2$, $a+X=2$. In both cases $C=u=L=\delta=0$. Indeed in the first case the root bounds on the two components give $d\ge1,\delta=0$, and $a+X=6+d$ by the bound of four on each. In the second case the positive-remainder and small-blank estimates of PhaseTree Section 4 apply. One point in treating a clean companion of remainder zero is that the combined score is at most $12+6=18$, strictly below the required $21$ or more.

Each mixed part has the extended path description of [CutClosure, Section 2](../projection/CutClosure.md#2-tight-doubles-in-a-forest). Each position carries two unused marked sites on an arm. With two mixed components the path orders would be $3,4$ or $4,4$. On a length-four path the two disjoint endpoint pairs of second arm sites at positions $(1,3),(2,4)$ each require an owner-only contact to prevent an extra eight-edge route. On a length-three path one such contact is required. Four owner-only contacts leave no room for two duals. Three and one dual at $d=1$ leave all packed triples free-to-free, contradicting $f+g=K-X-1$.

In the other case the two mixed contacts to the owner are in $L_1$. A contact on an assigned remainder-two arm can be protected from use at a triple end. On either extra remainder-zero pendant piece any contact beyond its first site can also be protected. Pair that first site through its zero with the assigned arm head, replacing the lost triple, and protect the chosen contact in the remaining suffix. Either move gives the extra deletion counted in $j$. Otherwise both contacts are on the first sites of the two extra pieces. Only those positions could have been unmarked. Hence $X=0$, $a=2$, and legs on both pieces together with the clean leg give $g\ge2$. This proves the final row.

For the low-weight singles put $L_*=P+c+v$. We have $s=c+v+H+N=L_*-P+H+N$. The owners in this set of $L_*$ groups are called low in the rest of the proof. All are high vertices of the original graph.


## 3. Low owners need two outside contacts

Fix the original four-edge projection on all high vertices using weight $\sum(K+u)$, with the double deletions giving $\sum\delta_y+j$ as above. We will still be free to change how single clean components are packed. For each exceptional double let $p_i$ count its $L_2$ sites contacting the owner and a second **nonfree** high vertex, when the double owner is to be deleted. Count only sites used by a retained packet or by the extra spoke of a double after the deletion. Other groups have $p_i=0$. These sites account for possible conflicts with deleting the second high vertex. In particular, the unexceptional clean doubles deleted for $\delta_y=1$ and the $j$ extra doubles have no such sites. The packings of exceptional doubles can be chosen as in Section 5 below.

We have $p_i=0$ or
$$
 \delta\ge1,\qquad p_i\le 2+\delta-\delta_x-d . \tag{4}
$$
Indeed a baseline deletion is made only for a positive $\delta_y$. Of the $b_v$ contacts at $L_2$, at least $d$ are dual, and $b_v\le2+\delta_y$ by the charge formula of WholeComponents. For this count an $L_2$ site can never be shared between two different double owners, since a double spends all four contacts on its assigned components.

Let $R$ count low owners that **do not** send both exterior contacts to $L_1$ sites in exceptional groups. This includes an owner with fewer than two exterior contacts. The other low owners use two separate unmarked sites there, so
$$
 2(L_*-R)\le\sum_{\mathcal R} X .
$$
We claim
$$
 \boxed{R\le E_x+\sum_{\mathcal R}p_i+6(E_y-j).} \tag{5}
$$

First discard the low owners in the count $R$ having a path AAVVA and fewer than two total $L_2$ contacts. Their number is at most $E_x$: delete them simultaneously with the usual double deletions in the two-edge graph. Each costs at most one edge and saves two units of capacity. Now discard every low owner adjacent to a site counted by any $p_i$, at cost at most $\sum p_i$.

Each remaining candidate can be deleted at a cost of at most one four-edge unit in a suitable packing. The simultaneous choices will be justified below.

* At AAVVA, both exterior contacts are in $L_2$ since neither internal contact is there. At most one owner incidence occurs at an $L_1$ end of the one triple.
* On every other low path the packing can avoid **all** $L_1$ contacts of its own owner as triple ends. Use either triple on DAAD, the first triple on VAAVV, the first triple on each of AAXVD, AVXAD, DAXVV and DVXAV, and triples starting at 1 and 6 on VAAVVAAV. Orient as printed.
* If two exterior $L_1$ contacts remain, at least one is outside $\mathcal R$ by the definition of $R$. It is unmarked at its own group. The table shows that it lies on a single path of remainder two. Request that its position be protected there. This costs no triple by the positive-remainder packing rule. Only one request is made by a candidate.
* At every $L_2$ site whose use is still needed, choose a high contact outside the deletions. For the baseline double deletions a conflict with a candidate could occur only at a site counted by $p_i$. For the further deletions of candidates we ensure independence in the two-edge graph.

Form a conflict graph on the candidates. Include all their mutual two-edge adjacencies, pairs of a requester and the owner of its target group when both are candidates, and pairs requesting positions in the same group. In any subset of $z$ candidates the first two kinds together give at most $2z$ edges. Indeed, each two-edge adjacency consumes an exterior contact of at least one of its endpoints since the cubic component belongs to just one owner. Each request consumes a distinct exterior $L_1$ contact. There are at most two exterior contacts per candidate. The last kind gives at most $z/2$ edges, since every target has at most two unmarked sites and each requester makes one request. Hence this conflict graph is 5-degenerate and can be colored with six colors.

Delete any one color. No two requests compete and no request modifies a group making its own deletion choice. The endpoint reassignments at $L_2$ are available simultaneously. The losses at $L_1$ cost at most one per deleted candidate, and the original spoke additions for the doubles remain available. Removing $k$ candidates therefore leaves weight at least the baseline weight after the double changes minus $k$, on $k$ fewer terminals. The uniform four-edge bound gives $k\le E_y-j$. Summing the colors proves (5).

## 4. Restoring an owner on a different path

Every group counted by $H$ or $N$ has $f=M-2$ by the clean table. We may retain its owner as a terminal in the projection on free high vertices at zero net cost. In fact we obtain $M$ marked triples on adding one terminal. This applies to any subset of those groups simultaneously.

Each group counted by $H$ has exactly one X, at the third position from its dual end. It is an $L_1$ site. If its foreign high contact becomes a terminal while its own owner stays outside the terminals, its four-edge weight increases by at least one. Use the first triple from the dual end, and at length eleven also the far triple of three free sites. These give $1$ and $2$ respectively where $f$ was $0$ and $1$.

An exceptional single or a low owner counted by $R$ can supply at most two of these contacts. No double can supply any exterior contact, and the other low owners have used both contacts in $\mathcal R$. For the remaining contacts draw an arrow from the supplying group to the target. The ends are distinct. Promote each of the groups counted by $H,N$ independently with probability $1/2$. Each arrow has probability $1/4$ to go from a promoted source to an unpromoted target. Distinct such arrows give gains at distinct targets. Within one realization the chosen triple interiors are disjoint across groups and avoid all terminals. The added two units per promoted vertex are charged to its terminal capacity. Therefore at most $F$ arrows give gains in any realization. Taking expectations gives
$$
 \boxed{H\le 4F+2b+2R .} \tag{6}
$$
The projection here is separate from the one in Section 3. Both have physical length four.


## 5. Local allowance for an exceptional group

We prove the following estimate for every group in $\mathcal R$:
$$
 \mathcal L_i=14+4w-2a-10\delta+10C+X+5d-6g+3\delta_x+24p_i
 \ \le\ 35\max(1,T). \tag{7}
$$
Use the exposure bound of [ForestChains, Section 2](../projection/ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions) and the all-marked seven-path test from [TwoScores, Sections 2–3](../review/TwoScores.md#2-two-tree-packings):
$$
\begin{aligned}
 X&\le3C+2+2w-r+l,\\
 4(a+X)&\le 3T+52+21d+10w-30\delta+10r-10l. \tag{8}
\end{aligned}
$$
For the latter, take one spanning tree per component, also breaking a clean cycle by removing one edge if necessary. The all-marked test gives score $8P'-9(a+X)-24W_m\le16(1+w)$ for $P'$ marked sites, with $W_m$ the weight of disjoint packets and seven-vertex paths with marked ends. Promote the owner independently at length four and at length eight, so $f+g\ge W_m-4$. Substitution gives (8).

With $r\le\min(4,2-w+2\delta)$ and (4), the useful arithmetic consequences are
$$
\begin{aligned}
 32C+34l &\le 7T+36+17d+2w-70\delta+34r,\\
 \mathcal L_i &\le 12+6w+2T+3d-30\delta+9r+3C-9l+3\delta_x+24p_i .
\end{aligned}\tag{9}
$$
For $T\ge3$ these estimates suffice. For example at positive $p_i$ the second right side is at most $66+2T-21d-6\delta+9r+3C-21\delta_x$. At $T=3$ use $C\le3$ for a charged double. Increasing $T$ by one adds at most one to the integer upper bound for $C$ and hence at most five to this estimate. At $p_i=0$ (9) is stronger. The [arithmetic proof](Transfer.lean) checks (7) under (8), (4) and precisely the following small-case restrictions.

### Small cases

* At $T=0$ we have $C\le1$ and $p_i=0$. In a single group in $\mathcal R$ the component must be a clean cycle by EqualityTree and the definition of $\mathcal R$, so $d=0$. In a double $C=0$. For clean doubles the remainder argument in Clean applies even if there is a cycle: it uses the path **or cycle** marked packing bound and the same positive-remainder protection. All charged tight clean doubles have $b_v=d=2$. For doubles with a mixed component the score bounds of PhaseTree apply irrespective of rank. They force $\delta=C=0$ as in Section 2 before the extended path argument.
* With $w=0,T=1,r>0$ the single is clean, so $T\ge2D$ implies $C\le1$.
* With $w=1,T=1,\delta=0,r=1$ we have $C\le1$, improved to $C=0$ at $d=2$.
* With $w=1,T=1,\delta>0$ we have $d=1,r=2,\delta=1,C=0,\delta_x=0$, and can take $p_i\le1$.
* With $w=1,T=2,\delta>0$ we have $d\ge1,r\le2$.

Here are details for the last three bullets. For a clean double use the first bound in (8) in the definition of $T$, obtaining $T\ge5D-3+d$. At $D=0$ the clean classification gives $C=0,d=2$ and either $\delta=0,r=1$ or $\delta=1,r=3$, the latter with $T=0$. For $D\ge1$, $T=1$ is impossible. At $T=2$ we need $D=1,d=0$ and equality in (8). But $d=0$ improves the marked packing bound from $M-K+X\le C$ to $M-K+X\le C-1$, decreasing the upper bound on $X$ by three. This follows from the one-unit leg loss and applies to all clean pieces together.

For a double with a mixed component put $c_d=36,15,18$ for $d=0,1,2$. Two mixed components give $3T\ge c_d+6+30\delta-24$, excluding a positive charge at $T\le2$. They have $r=0$. In the remaining case of one mixed and one clean component use the scores of PhaseTree:
$$
 3T\ge c_d+6+30\delta-10r-R_m-R_c,\quad
 R_m\le12,\quad R_c\le 6,8,16\text{ for }r=0,1,2 .
$$
Here $R_m\le-3$ for at least five mixed blanks. Also $R_c\le6+5r-15n_c$, where $n_c$ is the marked packing number minus the base count plus $X_c$ on the clean component.

For $\delta=0,r=1,T=1$, $d=0$ is impossible. If $n_c=0$ both owner contacts in $L_2$ are on the clean path, which is fully marked. At $d=1$ starting from the dual end improves the estimate by 24 through the convertible leg, impossible. At $d=2$ we need $R_m\ge3$, so $a+X\le4$, forcing $C=0$. If $n_c>0$ the only possible case has $d=1,n_c=1,R_m=12$. Then at most four mixed blanks and $X_c\le3n_c+2-r=4$ give $8C+6l=a+X\le8$.

For $\delta>0,T\le2$ the score forces $\delta=1,r=2,d\ge1$. At $T=1$ it further forces $d=1,R_m=12,R_c=16$. Hence $n_c=0$ and $a+X\le4$, so $C=l=0$. If the unique dual lay in the mixed component the dual bonus would give $R_m\le9$. If it lay on a clean path of order at least five, the fully marked packing starting there would improve the bound by 24. It must therefore be on a clean two-site path. Both of its sites contact the owner. Hence $\delta_x=0$. There are two cases. At $b_v=2$ only the other end of this path can obstruct deletion of a low owner via the spoke. At $b_v=3$ there is no spoke and neither end of the two-site path is used in the base packing, leaving only one possible obstruction on the mixed component. These are the only cases since $b_v\le2+\delta_y$. This proves $p_i\le1$ and completes (7).


## 6. Summation

From the table and (2),
$$
\begin{aligned}
 U&=x+2P+\sum_{\mathcal R}(d-X-2w),\\
 N-c+\sum_{\mathcal R}(g-C-2w+\delta)&\le U+F-E,\\
 s-J-2Z+\sum_{\mathcal R}(C-a-\delta)&=x+E-U-F-B-2\rho,\\
 q&=P+s+2J+4Z+\sum_{\mathcal R}(1+w+a)+x-\rho .
\end{aligned} \tag{10}
$$
Using $s=L_*-P+H+N$ and $c\le L_*-P$ with the first two lines of (10), the two-contact count and (6) gives
$$
 s\le4R+5F+x-E+\sum_{\mathcal R}(2+d+C-\delta-g).
$$
The third line of (10) then gives
$$
 J+2Z\le 4R+6F-2E+U+B+2\rho+
             \sum_{\mathcal R}(2+d+2C-a-2\delta-g).
$$
Eliminating $P$ and $s$ in the last line of (10) yields
$$
 2q=6J+12Z+3x+2E-U-2F-2B-6\rho+
       \sum_{\mathcal R}(2+4w+4a+2\delta-2C+X-d).
$$
Now apply (5), $x=E_x+\sum_{\mathcal R}\delta_x$, and $E=E_x+E_y$:
$$
 2q\le17E_x+134E_y-144j+34F+5U+4B+6\rho+\sum_{\mathcal R}\mathcal L_i .
$$
By (3) and (7) the last sum is at most $35(\sum T+\rho+j)$. Subtract from 35 times (1). This gives
$$
\begin{aligned}
 6(501n-268e)
 &=70(43n-23e)-2q\\
 &\ge379\rho+109j+333E_x+216E_y+240U+246F+276B\\
 &\ge379\rho+109j+2622\varepsilon .
\end{aligned}
$$
This proves the stated bound.

## Verification

The [arithmetic replay](Transfer.lean) checks the local estimates, the per-group inequality from its stated inputs, and the global calculation in ordinary integer arithmetic. The low-owner choices, conflict graph, promotion argument and graph inputs are written proofs. The classification uses the separate word and tree certificates. The full Lean proof of Alice's coefficient remains independent.

~~~sh
cd ../Lean
lean ../parity/Transfer.lean | diff -u ../parity/Transfer.log -
~~~

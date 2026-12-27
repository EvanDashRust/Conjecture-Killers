# Protecting both exterior contacts

**Written theorem with finite certificates, 27 December 2026.** Suppose a nonempty finite simple graph of minimum degree at least three without a dyadic simple cycle exists. Among all such graphs take one minimizing the order $n$ first and then the size $e$. With the assignment below, let $\rho$ be the cycle rank of its cubic subgraph, $j$ the count of additional double deletions and $\varepsilon$ indicate the presence of a free high vertex. Then
$$
 \boxed{2(327n-175e)\ge70\rho+52j+414\varepsilon,\qquad
                 175e+35\le327n .}                                      \tag{1}
$$
This gives $e/n\le327/175=1.86857142\ldots$. The existence question, even for cubic graphs, remains open.

The main change to [Blend](Blend.md) is to count the gain when a deleted owner supplies two missing contacts in the long paths. Sometimes both supplied contacts can be protected. In that case even a crowded class of owners can be deleted at a favorable cost. We also use a separate projection in which paying one unit to restore an owner to the terminal set can recover two units elsewhere.

## 1. Common assignment and accounts

Use [Blend, Section 1](Blend.md#1-conventions) including the assignment of [SecondWitness](../review/SecondWitness.md) and the projection choices in [Clean](Clean.md) and [ZeroLayer](../ZeroLayer.md). We recall the necessary data here. For $h=0$ take $j=\varepsilon=0$. Cubicity gives $e=3n/2,\ \rho\le3n/2$ and $n\ge4$, proving (1). Assume $h>0$.

* The $h$ vertices of degree at least four, called high, are independent. Other vertices are cubic and have zero, one or two high neighbors, defining $L_0,L_1,L_2$. The cubic components are assigned to high owners, each having at most two neighbors outside the assigned component. A group comprises the one or two components assigned to an owner. A double owner has two neighbors in each of its components and none elsewhere. First minimize the number of double owners and then the number of doubles with $T=\rho_i=0$. A high vertex without a component is free. There are $t$ free vertices, and $\varepsilon=\mathbf1_{t>0}$.
* In each group put $w=1$ at a double, zero otherwise. Let $\rho_i$ be the local cubic cycle rank. Write $a$ for the number of zeros in $L_0$. The other cubic vertices, called sites, have letters A, V, D, X according as they meet a free vertex only, the owner only, both or neither, with other owners ignored. Use $X$ also for the count of X sites. The remaining sites are marked, and $d$ is the count of D sites capped at two.
* A clean component consists of sites only and a mixed component contains a zero. The pieces induced by sites are paths or cycles. Put $K=\sum\lfloor s/3\rfloor$ over pieces of order $s$, and let $r$ be the sum of the remainders for the clean components. Use [PhaseTree](../incidence/PhaseTree.md) for the maximum extra weight $u$ through the zeros, with $k=u+L$ where $L$ counts touching pieces of remainder one plus twice the number of zeros receiving no assignment.
* Use the double charge $\delta=\delta_x+\delta_y$ of [WholeComponents](../WholeComponents.md#what-double-owners-cost). At a double with $b_v$ owner contacts in $L_2$, $\delta_x=(2-b_v)_+$ and $\beta=(b_v-2)_+$. At a single set all these charges to zero. Let $M$ be the maximum marked packet weight, $f$ the four-edge budget on free terminals with the owner options and $g$ its eight-edge counterpart. A marked packing attaining $M$ always allows inclusion of the owner as a terminal at cost two, so $f\ge M-2$. For $f>M-2$ an attaining packing uses free terminals only, possibly with the owner internal.

Use local quantities
$$
 \begin{aligned}
 \nu&=M-K-u+X,\quad C=2-K-u+X+f+g-d,\quad D=1+C+2\delta-r,\\
 T&=8C+4+d+2w+10\delta-6r+6k-a-X .
 \end{aligned}
$$
Then $0\le\nu\le C,\ D,T\ge0$ and
$$
                      f-M+2=d+C-\nu-g .                              \tag{2}
$$
Globally use
$$
 \begin{aligned}
 x&=2h-|L_2|,\quad E_x=x-\sum\delta_x,\quad E_y=2h-\sum(K+u+\delta_y),\\
 U&=x+\sum(d-X-2w),\qquad F=2t-\sum f,\qquad B=2t-\sum g .
 \end{aligned}
$$
Each of $E_x,E_y,U,F,B$ is at least $2\varepsilon$. With $E=E_x+E_y,\ \Gamma=43n-23e,\ \Lambda=15n-8e$ we use the accounts from [Blend, Sections 1 and 5](Blend.md#5-summation),
$$
 \begin{aligned}
 2\Gamma&=12\rho+10E+7U+8F+8B+\sum T,\\
 8\Lambda&=20\rho+10E+11U+14F+14B+x+\sum Q,\\
 Q&=-2a-3X+3d+2w+14C+10\delta+8-8r+8k .
 \end{aligned}                                                       \tag{3}
$$

Keep the exceptional set $\mathcal R$ of [Transfer](Transfer.md#2-the-groups-at-equality), comprising all groups with $T>0$ or $\rho_i>0$, together with $j$ further acyclic doubles of cost zero saving one extra unit each on deletion in the four-edge projection. Outside it use the notation of [SupplierShift](../projection/SupplierShift.md#the-exceptional-set-and-the-other-groups).

|Count|Groups|$Q$|
|---|---|---:|
|$L_*$|DAAD, the five-site words and VAAVVAAV|6|
|$H$|The eight- and eleven-site words with $d=1$|6|
|$N$|The seventeen-site word|6|
|$J$|Clean doubles|2|
|$Z$|Mixed doubles|4|

Write $S=L_*+H+N$. We call the groups in $H,N$ targets. A supplier of an X in a target is the other owner adjacent to that site. These X sites are in $L_1$. A target in $H$ has one, and one in $N$ has two with distinct suppliers by [SupplierShift, Section 2](../projection/SupplierShift.md#the-long-path). The double comparison from [SecondWitness, Section 7](../review/SecondWitness.md#7-simultaneous-deletions) gives
$$
                     J+Z\le E+B+\sum_{\mathcal R}\beta .             \tag{4}
$$
The acyclic cost-zero doubles have $\beta=\delta_x=0$. In particular $x=E_x+\sum_{\mathcal R}\delta_x$.

## 2. Exceptional singles

At $T=1$ a single is clean by [SeparatePacking](../incidence/SeparatePacking.md). As in [SupplierShift, Section 2](../projection/SupplierShift.md#clean-singles-with-t1-and-positive-remainder), $C=1,\ r=2,\ X=d-1,\ M=K$ and $f+g=K$. Such a component is a path with $d=1,2$. When $g=0$ there is a full packing on free terminals, when $g=1$ there is one of weight $K-1$ on free terminals, and when $g=2$ we have $f=M-2$.

**Both ends.** Suppose $T=g=1$ and both ends meet the owner. There is an all-high packing of weight $K$ avoiding the owner's own $L_1$ contacts at triple ends. The following finite proof includes a [checker](check_suppliers.py).

There cannot be three disjoint intervals of seven consecutive marked sites. Each supplies a direct route of length eight between free terminals if both outside sites have free contacts. Otherwise a triple from an owner end supplies a leg of length four to a free terminal, since two owner contacts at distance two would give a square. Thus we would have two disjoint direct routes, a direct route and two disjoint legs, or three disjoint legs. Each gives $g\ge2$. In the last case every pair of the three outer terminals has a choice through the owner, giving a single label of weight two. Repeated free contacts along a proposed route would give an octagon.

There are consequently at most $20$ sites for $d=1$ and $27$ for $d=2$, by summing the quotients and remainders on the at most $1+X$ marked runs. For each order $2\bmod3$ in range, enumerate all sets of owner contacts containing both ends and avoiding distances $2,6,14$. Orient a single dual to the left. When $d=2$ try all possible interior X sites. All remaining site letters are forced. Reject words with $K$ disjoint triples having free ends. At $d=2$ reject also those with $K-1$ or more disjoint triples having free ends without owner contacts, by the option through both duals and the owner. Reject the three direct-route and leg obstructions above, allowing a leg on any three sites with the requisite ends. The triple and interval counts use earliest finishing time, optimal by exchanging the first interval. The mixed obstruction checks each direct interval and deletes all intersecting leg choices.

The [full output](check_suppliers.txt) leaves only DAAVVAAV and DAAVVXAD up to reflection. In either word take the triples at $1,2,3$ and $6,7,8$. The outside sites have second high neighbors, so the owner can be removed. These triples could use a foreign owner, which will be accounted for in the simultaneous deletion.

We use the following partition of exceptional singles, in the order displayed. An owner is placed only in the first applicable row. The letters in the first column also denote counts.

|Class|Condition|$h'_i$|
|---|---|---:|
|$A_0$|$T=1,g=0$, or $T=g=1$ and both ends meet the owner, or clean $T=r=2,f\ge K$|$-2$|
|$W$|Remaining $T=g=1$|0|
|$G_0$|$f=M-2$|0|
|$G_1$|$f=M-1$|2|
|$G_2$|$f\ge M$|4|

At clean $T=r=2$ the bounds $X\le3C$, improved by three at $d=0$, and $X=8C-10+d$ force $C=1,d=2,X=0$. Thus $M=K$ and if $f\ge K$ the free-terminal choice suffices. Every $A_0$ group can keep at least $K$ units on deleting its own owner, before other deletions. A $W$ owner can keep at least $K-1$ and has **exactly one** internal $L_2$ contact, since it sees a dual end and does not see the other end.

At every exceptional clean single with $r>0,X>0$, designate one X and put $\eta_i=1$. At all other exceptional groups put $\eta_i=0$. Put $h'_i=0$ on doubles and set $\theta_i=h'_i-\eta_i$ throughout. In particular $\theta_i\le-X$ for $T=1$ singles.

## 3. Deletions with two requests

An exterior $L_1$ contact of a single owner lies at an X site of some other group. Call it eligible if it lies outside $\mathcal R$, or if it is designated in Section 2. In particular this includes a single X of a five-site group in $L_*$ as well as the X sites of the targets. Any such site is on a clean component of positive remainder, so one request there to avoid the site at triple ends preserves the entire base count. By the table in [Transfer](Transfer.md#2-the-groups-at-equality) and its word list, two eligible sites of the same group can occur only on a target in $N$ with distinct suppliers. Designation at an $L_2$ site makes no request possible there, and still removes one X from the count of ineligible $L_1$ contacts.

Use the following candidates.

* Take every $L_*$ or $A_0$ owner with at most one ineligible exterior $L_1$ contact. Denote their number by $R_0$.
* Take every $W$ owner with no ineligible exterior $L_1$ contact. Denote their number by $R_1$.

An owner of $L_*$ or $A_0$ outside the candidates spends both exterior contacts at ineligible sites. Hence
$$
                 2(L_*+A_0-R_0)\le\sum_{\mathcal R}(X-\eta).          \tag{5}
$$
Call $m$ the number of noncandidate $W$ owners supplying targets. They have one contact at a target and another at an ineligible $L_1$ site. Consequently each supplies just one target and has just one $L_2$ contact in the entire graph.

First discard from the candidates those AAVVA owners having fewer than two $L_2$ contacts in total. Denote their number by $e_0$. Delete both these and the $m$ owners just counted in the two-edge projection, together with the usual double deletions. Each of the additional deletions loses at most one edge and saves two units of budget, so
$$
                            e_0+m\le E_x .                          \tag{6}
$$

Let $p_i$ be the number of potential blocking sites at each exceptional double in the all-high four-edge projection with the ordinary and $j$ extra deletions, as in [SupplierShift, Section 3](../projection/SupplierShift.md#3-which-contacts-can-obstruct-a-deletion). These are used $L_2$ sites meeting a deleted double and another nonfree high vertex, including any used by a spoke. Put $p_i=0$ elsewhere. A candidate meeting one of these sites has spent one exterior contact there. Discard all such remaining candidates **except** those in $R_0$ whose other exterior contact supplies a target. Let $b$ count this second discard. Then $b\le\sum p_i$.

For any candidate $v$ write $\ell(v)$ for its number of supplied sites at targets, and $I(v)=1$ for an $R_0$ candidate, zero otherwise. Write $s$ for the sum of $\ell(v)$ over the original candidates. We claim
$$
                       R_0+s\le3e_0+b+10(E_y-j).                    \tag{7}
$$
Each initial discard costs at most three in $I+\ell$. Each second discard costs at most one, by the exception in the rule and the contact already spent.

### Compatible choices for the survivors

Give a surviving candidate a gain of one, increased to two for $I=1,\ell=2$. Then $I+\ell$ is at most twice its gain. We show that the gains sum to at most $5(E_y-j)$.

1. Use the internal packing for $L_*$ from [Transfer, Section 3](Transfer.md#3-low-owners-need-two-outside-contacts), avoiding all the owner's $L_1$ contacts as triple ends except possibly in AAVVA. A surviving AAVVA has no internal $L_2$ contact and both exterior contacts in $L_2$, so it can lose its single internal triple with no exterior $L_1$ loss. It cannot be in the exception to the second discard. Use Section 2 for $A_0,W$ with at most zero and one unit of internal loss respectively.
2. Each surviving $R_0$ candidate with two exterior $L_1$ contacts requests protection on one eligible contact, and if both supply targets it requests protection on **both**. A surviving $R_0$ meeting a blocker requests protection on its one supplying contact. It accepts a loss of one unit at the blocker, including the possible loss of a double's spoke. All other $R_0$ candidates need no request. Every $R_1$ requests protection on every exterior $L_1$ contact.
3. Form a conflict graph on the survivors. Join two candidates sharing a site in $L_2$, a requester and the candidate owning its requested group, and two requesters at the same group. In any subset of $z$ candidates there are at most $2z$ edges. Indeed each two-edge adjacency consumes a distinct exterior $L_2$ contact of at least one endpoint, and each request uses a different exterior $L_1$ contact. A request can cause at most one further edge, since the only group receiving two requests is an $N$ and its owner is never a candidate. Two requests from the same candidate go to distinct groups. Thus the graph is 4-degenerate and admits a proper five-coloring.

Delete one color simultaneously. No request changes the internal choice of an owner being deleted. At any needed $L_2$ site choose a surviving high neighbor if available. Two deleted candidates cannot share such a site. A conflict with a deleted double has already been discarded or paid for at a blocker, since double owners have no exterior contacts. A deleted single can be used internally only in its own group. An unprotected exterior $L_1$ contact costs at most one unit charged to its supplier, including any use by the new internal choices. This assertion also holds for a three-terminal label, which can lose a terminal at cost at most one. Thus the total lost weight is at most one per deleted candidate, zero for $I=1,\ell=2$. In that last case the internal loss vanishes, both exterior contacts are protected and there is no blocker.

All these comparisons use the four-edge projection. They preserve interior disjointness between labels and use a single route per label. With two budget units saved per deleted terminal, the sum of the gains for one color is at most $E_y-j$. This proves (7).

## 4. Two promotion tests

Promotions here are on free terminals with certain owners added back, independently of Section 3. We have
$$
                  H+N\le 5F+s+m+G_1+2G_2 .                         \tag{8}
$$

First count targets with at least one supplier in $H,N,G_0$. By [SupplierShift, Sections 2 and 5](../projection/SupplierShift.md#5-restoring-other-owners), promote all of $N,G_0$ and independently each of $H$ with probability $1/2$. Each promotion is paid for by $M=f+2$. For each counted target fix such a supplier. A target in $H$ gains one unit if the supplier is promoted and the target owner is left out. A target in $N$ gains one when its supplier is promoted, since the remaining hole can be protected, giving five triples. The chosen supplier and target owner are distinct. All gains hold simultaneously in each realization, as the promoted owners are used only as terminals and each modified choice stays within its own group. Every counted target gains with probability at least $1/4$, so this first count is at most $4F$.

In a separate test promote all $G_1$ at cost one each, using $M=f+1$, and all $N$ at no cost. Leave all $H$ owners out. Every target supplied by a $G_1$ now gains one by the same packings, so their count is at most $F+G_1$. The remaining targets can be supplied only by candidates, by the $m$ owners or by $G_2$, with at most two exterior contacts each for the last class. This proves (8).

Combining (5)–(8) and $\sum h'_i=-2A_0+2G_1+4G_2$ gives
$$
       6S\le18E_x+60(E_y-j)+30F+\sum_{\mathcal R}
                         \bigl(6p_i+3(\theta_i+X_i)\bigr).            \tag{9}
$$
For clarity, adding twice (8) to (5) costs $2(R_0+s+m)$ on the right, which is at most $6E_x+2b+20(E_y-j)$ by (6) and (7). Multiply by three. The comparison (4) and both tests here may use distinct choices of routes. No lifting of mixed lengths is being made.

## 5. The local cost

For an exceptional group define
$$
 z_i=-2a+3d+2w+14C+10\delta+8-8r+8k+\delta_x+4\beta+6p_i+3\theta_i .
$$
With $j_i$ indicating membership in the $j$ extra doubles, we prove
$$
                         z_i\le9T_i+18\rho_i+8j_i .                 \tag{10}
$$
The [Lean file](ProtectedSupply.lean) proves the numerical implications in this section, including the integer case splits. Its double theorem uses the argument $j$ for $\beta$ and $t$ for $T$.

Throughout use [Blend, Sections 3 and 4](Blend.md#3-parity-in-the-exposure-estimate), with the version of the exposure estimate before replacing $\nu$ by $C$,
$$
 X\le3\nu+2+2w-r+k,\quad d=0\ \Longrightarrow\ \nu\le C-1,\qquad
 32C+34k\le7T+36+17d+2w-70\delta+34r .                               \tag{11}
$$
On mixed singles equality in the exposure bound implies $X$ is even. Cost-zero groups are handled exactly as in Blend. We have $p_i=k=\beta=\delta_x=0,\ C\le1$, with $C=0$ on doubles and $a=d=0$ on exceptional singles. This gives $z_i\le18$. When $\rho_i=0$ we are in the $j$ cases with $w=1,\delta=0,r=1$, giving $z_i\le8$.

### Clean singles, positive cost

Here $a=k=0,\ T=8C+4+d-6r-X\ge2D,\ r\le1+C$. At $T=1$ the bound $\theta\le-X$ gives $z\le9$. At $T=r=2$ Section 2 gives $\theta\le2$ and $z\le18$. Generally $\theta\le4$, improved to two when $C+d-\nu\le1$ by (2) and the partition, with either bound improved by one for $r>0,X>0$. With (11) these give $z\le9T$. For example, at $T=3,r=2,C=2$ the only possible values are $d=1,X=6,\nu=2$, hence $\theta\le1$. At $T=4,r=2,C=d=2$ the designated X gives $\theta\le3$. The proof named `clean` handles all values.

### Mixed singles

Here $r=0$, and $T\ge2$ by SeparatePacking. Substituting for $a$ gives
$$
                         z=2T+d-2C-4k+2X+3\theta .                   \tag{12}
$$
Use [MixedPromotion, Sections 1–2](../incidence/MixedPromotion.md) with its independent seven-site packing count $p$ on a spanning tree. This $p$ is unrelated to the number $p_i$ of blockers, which is zero on singles. We have
$$
 \begin{aligned}
 p&\le g+2,\qquad g\le d+C-\nu,\\
 g=d+C-\nu&\ \Longrightarrow\ \theta=0,\qquad
 g=d+C-\nu-1\ \Longrightarrow\ \theta=2 .
 \end{aligned}
$$

* At $T=2$ use $d\ge1$, $C+k\le2$ and $A=a+X=8C+2+d+6k$. For $C=0$ we have $k=0,g\ge1$. At $C=1,k=0$ we have $p\ge3$. At $C+k=2$ we have $p\ge5$. Also $g\ne1$ for $d=2,A\le12$, and $\nu\ne0$ at $A=12$. These inputs in (11)–(12) give $z\le18$. In particular the case $d=C=g=1,\nu=k=0$ now has $\theta=2$ instead of the allowance four of MixedPromotion.
* At $T=3$, $C+k\le2$. If $C=2$ then $p\ge4$ by the deficit-nine test of MixedPromotion. If $C=1,k=0$ then $X\ne5$ by the parity conclusion of (11). These give $z\le27$.
* At $T=4$ one has $C+k\le3$. If $C=3,k=0$ then $X\ne11$, again by parity. Thus $z\le36$. At $T\ge5$ the inequalities $z\le2T+18+4C-2k$ and $32C+34k\le7T+70$ suffice.

These comparisons hold for all ranks. They do not require the stronger cost-two promotion conclusion of [SevenGamma](../incidence/SevenGamma.md).

### Doubles, positive cost

Use $\theta=0,\ \delta_x+\beta\le\delta\le2,\ r\le\min(4,1+2\delta)$ and [Blend (8)](Blend.md#4-local-costs):
$$
 \begin{aligned}
 p_i>0&\ \Longrightarrow\ \delta\ge1,\quad p_i\le2+\delta-\delta_x-d,\\
 r\ge2&\ \Longrightarrow\ p_i\le2,\\
 r\ge2,\ \delta=1,\ d\ge1&\ \Longrightarrow\ p_i\le1,\\
 \delta>0,\ T\le2&\ \Longrightarrow\ T=2,\quad\delta=1,\quad r=2,\quad d\ge1 .
 \end{aligned}
$$
At rank zero use also $a+X-d+4+2(D+k)+4\beta\le7T$ from [IntervalCuts (1)](../review/IntervalCuts.md). These and (11) imply (10). The integer proof separates $\delta=0$ and $T\le2$, then $r\ge2$ and $d=0$ to apply the relevant bounds. For $\delta=0,\rho_i=0,T\le2$ it first deduces $C=0$ or $1$ using the rank-zero bound.

## 6. Summation

Substitute (4) and (9) in (3), using $2J+4Z\le4(J+Z)$. The terms $3X$ in (9) cancel those in $Q$. The result is
$$
 \begin{aligned}
 8\Lambda&\le20\rho+33E_x+74E_y-60j+11U+44F+18B+\sum_{\mathcal R}z_i\\
          &\le38\rho+33E_x+74E_y-52j+11U+44F+18B+9\sum T.
 \end{aligned}
$$
Subtract from nine times the first equation of (3). This gives
$$
 \begin{aligned}
 2(327n-175e)=18\Gamma-8\Lambda
   &\ge70\rho+52j+57E_x+16E_y+52U+28F+54B\\
   &\ge70\rho+52j+414\varepsilon .
 \end{aligned}
$$
If $t=0$ and $h>0$ then $x\ge2$ by the two-edge projection. Since $2t=x+\sum(a+2w)-2\rho$ we have $\rho\ge1$. Thus (1) holds in all cases.

## Replay and scope

Use the certificates of Blend and MixedPromotion, then from this directory run

~~~sh
python3 check_suppliers.py | diff -u check_suppliers.txt -
cd ../Lean
lean ../parity/ProtectedSupply.lean | diff -u ../parity/ProtectedSupply.log -
~~~

The twelve Lean theorems check arithmetic conditional on the classification, changes of terminals, and other graph inequalities. The graph-level Lean result of $17/9$ has a separate proof.

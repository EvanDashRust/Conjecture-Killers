# Direct chains in the zero layer

**Written theorem, 27 December 2026.** Assume an unrestricted counterexample exists and minimize its order first and its size second. Write $n,e$ for this order and size. Then
$$
 101n-54e\ \ge\ 11\rho+100\varepsilon+x/2+3k'/2,
 \qquad \frac en\le \frac{101}{54}.
$$
Here $\rho$ is the cycle rank of the graph on cubic vertices. The extra terms are defined below, with $k'$ chosen maximal. This is a necessary condition. It gives no contradiction for the cubic case.

The proof uses [WholeComponents](../WholeComponents.md), [StrictGap](../StrictGap.md) and the two local estimates of [EndpointExposure](../incidence/EndpointExposure.md). That last source supplies the short finite check in the clean single case. The argument below for all groups meeting the zero layer is combinatorial. The key point is to pack direct eight-edge routes on chains of zero-layer vertices while preserving the routes through the owner used to measure the marked packing.

## 1. Inputs and exact accounting

Take $h>0$ high vertices, the independent set of vertices of degree at least four. All others are cubic. Write $L_j$ for those having $j$ high neighbors, $0\le j\le2$. Set
$$
 a=|L_0|,\quad x=2h-|L_2|,\quad q=2n-e,\quad \Lambda=8q-n.
$$
Assign each component of the cubic subgraph to a high vertex with at most two contacts outside that component. Order minimality ensures such a witness. Its assigned components constitute one group. An owner with two components has exactly two contacts in each and none elsewhere. Write $w$ for the number of these double owners, $t$ for the number of high vertices without assignments, called free vertices, and $\varepsilon=\mathbf1_{t>0}$. Counting cubic degrees gives
$$
 2t=a+x+2w-2\rho.
$$
A component avoiding $L_0$ is clean, one meeting it is mixed. The **sites** are the vertices in $L_1\cup L_2$. The components induced on the sites are pieces, paths and cycles. A clean component is itself a piece. A piece in a mixed component has either one or two edges to $L_0$ and is called pendant or internal, respectively. A singleton counts links in the same way. A piece of order $3k+r'$ contributes $k$ to the base count $K$.

In a mixed component, assign one end of every positive-remainder piece to a neighboring vertex of $L_0$, called a zero. Choose these assignments to **maximize**
$$
 k'=\sum_z (j_z-1)_+ ,
$$
where $j_z$ is the number of ends assigned to $z$. This is an auxiliary choice internal to the given graph. We impose no further minimality on the counterexample. Let $C_0$ count zeros with $j_z=0$ and $P_1$ count mixed pieces of remainder one. Put $L=P_1+2C_0$. Thus $L$ is $2a+2k'$ minus the sum of mixed remainders. All quantities local to a group carry subscript $i$ when needed. Write $c_i=1+w_i$ for the number of components in the group, $\tau_i$ for its number of mixed components and $r_i$ for the sum of the remainders on its clean components.

Use $\delta_i$ from [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost). It is zero on singles. On a double,
$$
 0\le\delta_i\le2,\qquad r_i\le1+2\delta_i.
$$
When $\delta_i=0$ and $r_i=1$, both ends of the positive clean path meet the owner and are its only $L_2$ contacts. Indeed zero charge requires two $L_2$ contacts, no $L_1$ contact on any positive clean component, and no spoke bonus. Its other component therefore has both owner contacts in $L_1$.

In one group let $A$ mark the sites adjacent to a free vertex, $V$ those adjacent to its owner. Write $X$ for the number of unmarked sites and $d=\min(2,|A\cap V|)$ for the capped number of dual sites. Use marked packets and the four-edge weight $f$ of StrictGap. A packet is a triple of consecutive sites with marked ends, of weight one, or a zero together with two or three of its marked neighbors, of weight one or two respectively. Write $M$ for the maximum total weight of vertex-disjoint marked packets. A leg uses one outer site at the owner and another at a free vertex to give a route of length four. At most one outer site per packet lies in $V$, by square avoidance.

For $g$ allow the maximum total weight of any disjoint family of flexible labels on free vertices, with routes of length eight having their interiors in that group's cubic vertices and its owner. For a label on two or three terminals provide a simple route for every pair, of weight one or two for the label respectively. Interiors of different labels must be disjoint for every choice. Routes within one label may overlap. The owners and cubic sites are disjoint across groups, so the proof of WholeComponents equation (1) still gives $\sum_i g_i\le2t-2\varepsilon$. This includes every previous eight-edge option. We never combine physical lengths within one projection. In particular, any length-eight route constructed below with coincident external ends would already be a forbidden octagon.

Define
$$
 H_i=K_i+k'_i-X_i-f_i-g_i+d_i,\quad
 C_i=2-H_i,\quad D_i=1+C_i+2\delta_i-r_i,\qquad D=\sum_iD_i.
$$
Thus $C_i,D_i\ge0$ by StrictGap. To avoid confusion, $C_i$ is the local difference $2-H_i$, and the symbol $C_0$ above always counts empty zeros. Use the exact differences
$$
 E=x+2h-K-k'-\sum_i\delta_i,\quad U=x-2w+\sum_i(d_i-X_i),
 \quad F=2t-\sum_i f_i,\quad B=2t-\sum_i g_i .
$$
We have $x\ge0$, $E\ge4\varepsilon$ and $U,F,B\ge2\varepsilon$. Equation (1) of EndpointExposure gives
$$
\begin{aligned}
 \Lambda&=t+2\rho+2E+U+F+B+D+k'+L,\\
 q&=4t+\rho+E-U-F-B+\sum_i\big[H_i-1+(\delta_i-3)w_i\big].
\end{aligned} \tag{1}
$$
The enlargement of $g_i$ changes $D_i$ and $B$ by equal and opposite amounts, so the identities and previous lower bounds on $D_i$ persist.

For the local proof suppress subscripts and use $u=k'_i$. The target is
$$
 a+2X\le18C+10+2d+(6+24\delta)w-14r+11u+14L+4\rho. \tag{2}
$$
Here and through Section 5, $a,L,\rho$ also denote only the local shares.

## 2. The marked packing with additional direct routes

Put $N=M-K+X$. For a marked packing of weight $m$ suppose there are $Z$ pairwise interior-disjoint length-eight routes between free vertices using only cubic interiors, disjoint from **all** the packing's packets. Then
$$
 C\ \ge\ m-K+X-u+Z. \tag{3}
$$
Indeed let $p$ packets be possible legs. If $p\ge3$, join three disjoint legs in pairs through the owner as one three-terminal label. This gives $g\ge2+Z$ and $f\ge m-2$ by promoting the owner to a terminal in the four-edge projection. Thus $f+g\ge m+Z$. For $p\le2$, $g\ge(p-1)_++Z$. Removing owner ends costs at most $p$, so $f\ge m-p$. When $d=2$ improve this to $m-p+1$ by taking a four-edge route between free terminals through two dual sites and the owner. Those sites are then unused because a dual site has only one cubic neighbor. These inequalities give (3) in every case.

If $d=0$, (3) improves by one. For $d=1$ it also improves by one if a leg packet of the packing can be realized with all its ends free. Such a packet can be kept whole when passing to free terminals, so $f\ge m-p+1$ for $p\le2$. In particular this improvement applies when a fully marked clean path of positive remainder has both ends meeting the owner, exactly one dual, and the packing starts at that dual end. Its order is at least four when its remainder is one. The third site cannot meet the owner by square avoidance.

Taking $Z=0$ and a maximum packing gives $N\le C+u$. We use two further facts from [EndpointExposure, Section 2](../incidence/EndpointExposure.md#2-counting-unused-sites-by-exposing-ends):
$$
 X\le5N+L+P_1+2c-r-u\le5C+4u+2P_1+2C_0+2c-r . \tag{4}
$$
Here we keep two differences in that proof. There are at most $a+2\tau$ pendant paths, of which exactly $a+u-C_0-I_+$ have positive remainder, where $I_+$ counts internal positive-remainder pieces. Thus the bound on pendant special paths there improves to $C_0+2\tau+I_+-u$. Also keep $L+P_1$ in place of $2L$. The special paths there cost at most $L+2\tau+2(N-n_0-n_c)-u$, the remaining mixed paths at most $5n_0+3n_++P_1$, and the clean ones at most $3n_c+2(c-\tau)-r$. The three sums $n_0,n_+,n_c$ of internal gains on mixed remainder-zero, mixed positive-remainder and clean pieces satisfy $n_0+n_++n_c\le N$.

For a piece $P$ of order $3k+r'$ with $z$ unmarked sites let $M_P$ be its maximum marked packing inside that piece and $n_P=M_P-k+z\ge0$. A positive-remainder piece with an unmarked site has $n_P\ge1$ by the protected-site packing. Write $n_c$ for the sum of $n_P$ over the clean pieces. If the sole clean component in a double is fully marked with remainder one, the right side of (4) decreases by one. In the proof of (4), that component contributes zero in place of $3n_P+2-r'=1$. All these estimates hold for any larger choice of $g$ as above.

## 3. Constructing simultaneous packets and direct routes

Suppose $\tau>0$. Write $I_j$ for the number of internal pieces of remainder $j$, $I=I_0+I_1+I_2$. We first describe offers to zeros without testing marks.

* Use every original assigned end and the opposite end of every internal piece of remainder two.
* Offer both ends of every internal piece of remainder zero. Such a piece has at least three sites. The two offered ends are distinct even if the links return to the same zero.

Each offer is made along a link, so each zero receives at most three. Call a zero regular if it receives exactly one offer, an original assignment from a pendant piece of remainder two, and **every** site of this piece is marked. A regular zero has at most two direct neighbors in $L_0$. Call its pendant piece its arm. Let $J$ count zeros which satisfy these same conditions except that the arm has at least one unmarked site.

Construct a marked packing. On clean pieces take the maximum internal marked packing. On mixed pieces use the base triples avoiding all offered ends, except that on each internal piece of remainder zero use $k-1$ triples. For a regular arm use the last $3k$ sites, leaving its first two sites next to its zero unused. On the $J$ exceptional arms instead take their maximum marked packings. This is compatible since their sole offer could not have furnished a packet. Use at each zero with $j\ge2$ offers the packet of weight $j-1$ on them. Discard unmarked ends, losing at most one per unmarked site. The $J$ arms gain at least one each relative to the base weight minus their unmarked count. Total offered ends are $a+u-C_0+I_2+2I_0$, so center weights before discarding are at least $u-C_0+I_2+2I_0$. Consequently
$$
 m-K+X-u\ge I_0+I_2+J+n_c-C_0 . \tag{5}
$$

The graph of direct edges between regular zeros is a union of paths and cycles. List each in order, breaking cycles arbitrarily. Split these lists into disjoint blocks of $\ell$ successive zeros, leaving fewer than $\ell$ per list. Take $\ell=7$ for singles and $\ell=5$ for doubles. Write $Z$ for the number of full blocks. Denote the first and second sites of arm $i$ in a block by $s_i$ and $b_i$. For each consecutive interval of zeros, traveling along its direct edges and at its two ends along the indicated arms is a simple cubic path. It need not be a shortest path.

In a seven-zero block consider the cyclic list
$$
 b_1,\ b_3,\ b_5,\ b_7,\ s_4,\ b_1 .
$$
Every listed pair has a simple six-edge cubic path as just described. Both endpoints cannot meet the owner, by octagon avoidance. If no pair has both endpoints in $A$, the indicator of an owner contact must alternate around this odd cycle of pairs, impossible. Thus a direct route of length eight between free vertices exists. In a five-zero block the disjoint endpoint pairs $(b_1,b_3),(b_2,b_4),(s_1,s_5)$ each have such a six-edge cubic path. A double owner has only two contacts in this component, so at least one pair has both endpoints in $A$. Use only one route per block. The routes use unused zeros and unused arm heads in disjoint blocks. They are compatible with the packing in (5). Therefore
$$
 Z+I_0+I_2+J+n_c\le C+C_0 . \tag{6}
$$
If the improvement of (3) applies to the constructed packing, subtract one on the right of (6).

## 4. Counting the zeros

Let $D_z$ be the direct degree of zero $z$ among all zeros. In each mixed component the direct edges and the $I$ internal pieces, viewed as links between zeros, form a connected multigraph on its zeros. Deleting the latter links leaves at most $\tau+I$ components. Deleting each irregular zero increases the component count by at most $D_z-1$, also when it is isolated. The preceding block construction now gives
$$
 a\le \ell Z+(\ell-1)(\tau+I)
        +\sum_{z\ \mathrm{irregular}}\big(1+(\ell-1)(D_z-1)\big). \tag{7}
$$

We bound the last sum. Consider an internal piece of **either** positive remainder whose assigned zero receives exactly one offer. If the link at its other end meets a different zero with at least one original assignment, reassign the piece to that zero. This increases $u$ by one, contradicting maximality. This applies also to a singleton with two links. Hence either both links meet the same zero, or the opposite link meets an originally empty zero.

Let $P_{\rm pend}=P_1-I_1$ count pendant pieces of remainder one. Let $R_j$ count internal pieces of positive remainder $j$ whose assigned zero receives exactly one offer and whose other link meets a distinct zero. If an empty zero receives $r_z$ opposite links of this type, $D_z\le3-r_z$ and $\sum r_z=R_1+R_2$. The following table lists the irregular zeros.

|Class|Bound on count|Contribution per zero to the sum in (7)|
|---|---:|---:|
|Originally empty|$C_0$|$2\ell-1-(\ell-1)r_z$|
|At least two offers, originally occupied|$u+I_2+2I_0$|$1$|
|One offer, pendant remainder one|$P_{\rm pend}$|$\ell$|
|One offer, internal piece with distinct links to different zeros|$R_1+R_2$|$\ell$|
|One offer, both links from that piece at this zero|$I_1-R_1$|$1$|
|One offer, pendant remainder two with an unmarked site|$J$|$\ell$|

The second row uses that each such zero consumes an extra original assignment or an added offer, and has direct degree at most one. The fifth row is possible only for remainder one, since both ends are offered for remainder two. Its direct degree is also at most one. Combining the first and fourth rows leaves $(2\ell-1)C_0+R_1+R_2$. After adding the fifth row this is at most $(2\ell-1)C_0+I_1+I_2$. Hence (7) yields
$$
 a\le\ell Z+(\ell-1)\tau+(\ell+1)(I_0+I_2)+
       \ell P_1+(2\ell-1)C_0+u+\ell J.
$$
Using (6),
$$
 a\le(\ell-1)\tau+(\ell+1)(C-n_c)+\ell P_1+3\ell C_0+u. \tag{8}
$$
If (3) improved by one for the chosen packing, subtract $\ell+1$ from (8). Combining (4) and (8) gives
$$
\begin{aligned}
 a+2X\le{}&(\ell+11)C+(\ell-1)\tau+4c-2r-(\ell+1)n_c\\
 &+(\ell+4)P_1+(3\ell+4)C_0+9u . \tag{9}
\end{aligned}
$$
The two remainder terms in the second line sum to at most $14L$ at either value of $\ell$.

## 5. Checking the local target

For a single with a mixed component, $\ell=7$, $\tau=c=1$, $r=0$. Inequality (9) gives (2) immediately.

For a double with at least one mixed component use $\ell=5$ and $c=2$. With two mixed components $r=0$ and (9) gives (2). With one mixed component (9) gives
$$
 a+2X\le16C+12-2r-6n_c+9P_1+19C_0+9u. \tag{10}
$$
The right side of (2) in this case is $18C+16+2d+24\delta-14r+11u+14L+4\rho$. Thus (10) suffices if $r=0$, or if $\delta\ge1$ since $r\le2$. By $r\le1+2\delta$, the remaining case has $\delta=0,r=1$. Both ends of the clean path meet the owner and only those ends can be dual.

If $n_c\ge1$, (10) suffices as $C+d\ge1$ by (3) and its improvement at $d=0$, using the maximum marked packing. If $n_c=0$ the clean path is fully marked. Use the saving of one in (4), saving two in (10). For $d\le1$ use also the improvement to (3), saving six more in (10). At $d=1$ we choose the maximum clean packing starting at the dual site. For $d=2$ it now suffices that
$$
 2C+5P_1+9C_0+2u+4\rho\ge2 .
$$

### The residual double

We have $C=P_1=C_0=u=\rho=0$, $d=2$, and the clean path is fully marked. The target is $a+2X\le6$. By (8) and the improved (4), $a\le4$ and $X\le2$. If $a+2X>6$, then $a=3$ or $4$ and $X=2$.

Equation (6) gives $I_0=I_2=J=0$. Every zero therefore has one regular arm, and the mixed component has a path of $a$ zeros joined directly. It has two remaining pendant pieces of remainder zero, one at each extreme zero. To see this, no internal pieces remain, and the direct graph is a connected tree of maximum degree two. Each extreme zero has just one spare link.

Both unmarked sites are on those remaining two pendant pieces, since regular arms and the clean path are fully marked. We have $N=0$. On a piece of order $3k$ with even one unmarked site, its first site next to its zero must be unmarked. Indeed, if the first site were marked, reserve that site and use the protected-site packing of the remaining $3(k-1)+2$ sites. Protect one unmarked site. With $z$ unmarked sites we obtain at least $k-z$ marked triples, and we can add a marked packet through the zero and its unused regular arm head. The other pieces retain their base counts minus unmarked sites. This gives $N\ge1$. Also if both unmarked sites were on this one piece, omit the first and protect the other site on the remaining $3(k-1)+2$ sites. This gives $k-1$ marked triples instead of $k-2$, again impossible.

Thus exactly the first site of each remaining piece is unmarked. Omit its first three sites and take the other $k-1$ triples. Denote the omitted third sites at the left and right ends by $x_1,x_a$. They are marked. Keep the previous packets on the regular arms and the clean path, so the weight is $K-X$. At $a=3$ consider the three endpoint pairs
$$
 (b_1,b_3),\qquad (b_2,x_1),\qquad (s_1,x_3).
$$
At $a=4$ use
$$
 (b_1,b_3),\qquad (b_2,b_4),\qquad (s_3,x_1).
$$
Each pair has a simple six-edge path on unused cubic vertices. The endpoints are pairwise distinct across the three pairs. The owner has only two contacts in the mixed component, so at least one pair has two free contacts. This supplies a further direct route, and (3) gives $C\ge1$. This contradiction proves (2) on all groups with mixed components.

### Clean groups

If $\tau=0$ use equation (2) of EndpointExposure:
$$
 2(H-1)+(2\delta-4)w+X-d\le4D.
$$
Here $a=L=u=0$. Twice this bound gives (2) unless $w=1,D=0$. In this last case $C=0$ and $r=1+2\delta$ since $r\le1+2\delta$. Thus $\delta=0$ or $1$, and $d\ge1$ by the improvement of (3) for $d=0$. Also $N=0$, and positive-remainder pieces have no unmarked sites. For $\delta=1$, $r=3$ forces both pieces positive, hence $X=0$. For $\delta=0$, $r=1$ gives a fully marked clean path and one piece of remainder zero. The latter has $X\le2$ by the piece bound of EndpointExposure equation (4), since $n_P=0$. Both cases satisfy (2).

## 6. Summation

Using $D=1+C+2\delta-r$ and $H=2-C$, rewrite (2) locally as
$$
 a+2X-2d+4(H-1)+(4\delta-6)w\le14D+11u+14L+4\rho .
$$
Returning to global notation, $x=U+2w+\sum_i(X_i-d_i)$, so summing this bound and applying (1) and $2t=a+x+2w-2\rho$ gives
$$
\begin{aligned}
 2(101n-54e)&=14\Lambda-4q\\
 &\ge22\rho+24E+16U+18F+18B+x+3k'\\
 &\ge22\rho+200\varepsilon+x+3k'.
\end{aligned}
$$
For $h=0$ take $\varepsilon=k'=x=0$. Cubicity gives $101n-54e=20n$ and $\rho\le3n/2$, proving the stated result in this case too.

## Checks

Run the following commands from this directory with the Lean toolchain on the path.
The arithmetic script verifies conditional linear deductions. The Python script checks the direct routes on finite blocks, independently of the general counting argument. Neither script verifies the entire graph proof.

~~~sh
bash check_chains.sh | diff -u check_chains.txt -
python3 -B check_blocks.py | diff -u check_blocks.txt -
~~~

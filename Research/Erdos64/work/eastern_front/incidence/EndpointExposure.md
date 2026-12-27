# Exposed endpoints in the cubic components

**Written theorem with a finite local check.** In a hypothetical unrestricted counterexample of minimum order $n$ and then minimum size $e$,
$$
 58n-31e\ \ge\ 7\rho+57\varepsilon+x/2,
 \qquad e/n\le58/31 .
$$
Here $\rho$ is the cycle rank of the cubic subgraph and $\varepsilon$ indicates a free high vertex. This uses [WholeComponents](../WholeComponents.md) and [StrictGap](../StrictGap.md), including their uniform projections and the positive-remainder bound from [FifteenEighths](../projection/FifteenEighths.md). The new step is to control unmarked sites in a group even when its owner is assigned a component with arbitrarily many vertices in $L_0$. We also use a direct eight-edge route to handle a tight path. A [replay](check_tight.py) and [its output](check_tight.txt) handle the seven residual words. No change of minimum or assertion for the unrestricted cubic case is needed.

## 1. Keeping the differences in the counts

Use the definitions of StrictGap. In particular $H$ is the set of high vertices of degree at least four, $h=|H|$, and $L_j$ consists of cubic vertices with $j$ high neighbors. Write $a=|L_0|$, $x=2h-|L_2|$, $q=2n-e=h+(a+x)/2$ and $\Lambda=8q-n$. For $h=0$ the claimed inequality follows directly from cubicity and $\rho\le 3n/2$. Otherwise assign each component of $G-H$ a high witness as in WholeComponents. The $m$ owners have $m$ groups of one or two assigned components each. There are $w$ double owners and $t=h-m$ free vertices.

A site is a vertex of $D_0=G[L_1\cup L_2]$. In each group the marked sites are those adjacent to a free vertex or to the owner. Write $X_i$ for the unmarked count and $d_i=d_i^*$ for the count of sites having both types of marks, capped at two. For this proof we use $d_i$ only in this capped sense. We retain the packet packing $M$ in StrictGap, which includes packets through a vertex of $L_0$, and its four-edge budget $f_i$.

Enlarge the eight-edge budget $g_i$ in StrictGap as follows. We may take the maximum of its previous value and the weight of any single two- or three-terminal label on free vertices, or any two disjoint two-terminal labels, with all routes of length eight and interiors in the group's cubic vertices and its owner. Disjoint here requires only disjoint interiors. The choices between different groups are automatically compatible. Thus $\sum g_i\le 2t-2\varepsilon$ still holds. In particular a path on seven consecutive sites whose ends have free neighbors gives one unit. Joining two disjoint legs through the owner gives another when disjoint from that path. The two applications at lengths four and eight always use separate projections.

Use $K_i,k'_i,r_i,\delta_i$ as in StrictGap. The first counts base triples, the second sums the extra weights at $L_0$, the third sums ordinary remainders on clean components, and the fourth is the double-witness charge. A clean component has no vertex in $L_0$. Let $w_i$ indicate a double group. Define
$$
 H_i=K_i+k'_i-X_i-f_i-g_i+d_i,\qquad
 D_i=3+2\delta_i-r_i-H_i .
$$
The bounds $H_i\le2$ and $D_i\ge0$ in StrictGap persist under the enlargement. Write $D=\sum D_i$. Let $L_i^{\rm rem}$ be the share of $L=2a+2k'-R_{\rm touch}$ at group $i$, where $R_{\rm touch}$ sums the remainders of components of $D_0$ touching $L_0$. Specifically it is the number of such paths of remainder one plus twice the number of vertices in $L_0$ receiving no assignments of reserved ends in that group.

Keep the differences
$$
 E=x+y-\sum\delta_i,\quad
 U=x-2w+\sum(d_i-X_i),\quad
 F=2t-\sum f_i,\qquad B=2t-\sum g_i.
$$
The projection bounds give $E\ge4\varepsilon$ and $U,F,B\ge2\varepsilon$. The same counting as in StrictGap, retaining all terms, gives
$$
\begin{aligned}
 \Lambda&=t+2\rho+2E+U+F+B+D+k'+L,\\
 q&=4t+\rho+E-U-F-B+\sum_i\big[H_i-1+(\delta_i-3)w_i\big]. \tag{1}
\end{aligned}
$$
For the second identity start with $2h-y=K+k'=\sum(H_i+X_i+f_i+g_i-d_i)$ and use $q=h+t+\rho-w$.

We will prove the following local inequality. Omit the index on the right when working within a group.
$$
 2(H_i-1)+(2\delta_i-4)w_i+X_i-d_i
 \ \le\ 4D_i+5k'_i+2L_i^{\rm rem}. \tag{2}
$$
Summing (2) gives twice the last sum in (1) plus $x-U$ on the left. Consequently
$$
 58n-31e=4\Lambda-q
 \ge 7\rho+7E+\tfrac92 U+5F+5B+2D+\tfrac32 k'+3L+x/2 .
$$
This proves the theorem once (2) is established.

## 2. Counting unused sites by exposing ends

Within a group put $N=M-K_i+X_i$, with $M=M(A\cup V)$ from StrictGap. The bounds on $M$ imply
$$
 0\le N\le 2-H_i+k'_i . \tag{3}
$$
Indeed $M-f_i-g_i+d_i\le2$. For $g_i\ge2$ this follows from $M\le f_i+2$. Otherwise at most $1+g_i$ leg packets occur in any packing. Remove the owner end from each, losing weight at most one apiece. When $d_i=2$ use the extra route between two dual sites through the owner as in StrictGap. For $d_i=0$ this argument even gives $N\le1-H_i+k'_i$.

Call a component of $D_0$ a piece. For a piece $P$ of order $3k+u$, let $z$ be its unmarked count and $M_P$ the maximum number of disjoint consecutive triples with marked ends. Put $n_P=M_P-k+z\ge0$. We have
$$
 z\le3n_P+2-u. \tag{4}
$$
In fact the order is at most $2z+3M_P+2$. For a path, greedily take the eligible interval of length three with earliest right end. Delete just that right end, which hits every interval intersecting the chosen one. Continue to obtain at most $M_P$ deleted sites. In each remaining interval any four consecutive positions contain at most two marks, since marked positions at distance two would give a triple. Counting also the last at most three positions gives order at most twice the unmarked count plus two on each interval. Adding the deletions proves the bound. On a cycle with no eligible triple the marked set and its translate by two are disjoint. Otherwise discard one entire eligible triple and apply the path bound to what remains. This also proves (4) for cycles. Furthermore, if $u>0$ and $z>0$, the protected-site packing gives $n_P\ge1$.

We claim
$$
 X_i\le 5N+2L_i^{\rm rem}+2(1+w_i)-r_i. \tag{5}
$$
For a group consisting exclusively of clean components, summing (4) gives the stronger bound $X_i\le3N+2(1+w_i)-r_i$.

Here is the argument for (5). A piece touching $L_0$ is a path with one or two links to $L_0$. Call it internal if it has two, pendant if it has one. Links may go to the same vertex. Let $\tau$ count whole components of $G-H$ in the group containing $L_0$. Let $a_i$ count its $L_0$ vertices. Let $C_0$ count those receiving no assignments and $P_1$ count touching pieces of remainder one. Thus $L_i^{\rm rem}=P_1+2C_0$.

Among touching pieces of remainder zero, call a path special when $n_P=0$ and $z>0$. By (4) it has $z\le2$. There is a packing of $M_P=k-z$ marked triples leaving **both** ends free. In fact in the ordinary full tiling by $k$ triples every unmarked site is an endpoint, since otherwise discarding the spoilt triples would leave more than $k-z$. Choose one unmarked site. It is at a position zero or one modulo three, numbering from one. Take $k-1$ consecutive triples starting at site two or at site three, respectively. Both ends are omitted and the chosen site is either omitted or a middle. Discarding at most $z-1$ further triples suffices. If $z=2$ both ends must themselves be marked. Otherwise remove an unmarked end and pack $k-1$ triples in the interior of order $3(k-1)+1$ protecting the other unmarked site if present there. This contradicts $M_P=k-2$.

Let $n_0,n_+,n_c$ sum $n_P$ over touching pieces of remainder zero, touching pieces of positive remainder, and clean pieces. Certainly $N\ge n_0+n_++n_c$. To exploit the free ends, give each vertex of $L_0$ the following offers.

* All the original assigned ends, one from each touching piece of positive remainder.
* The other end of every internal touching path of remainder two.
* All marked ends of special paths that lie at links to $L_0$.

An end is offered only once. A singleton of remainder one has only its original assignment. Let $u_+$ be the number of positive-remainder touching paths, $I_2$ the internal ones of remainder two, and $Z$ the number of offers in the last class. We have
$$
 I_2+Z\le C_0+2(N-n_0-n_c). \tag{6}
$$
Indeed, use maximizing marked packings on clean and remainder-zero pieces, choosing the special packings just proved. On positive-remainder pieces take base triples reserving the offered ends, possible also with both ends reserved at remainder two. At each recipient of at least two offers use one additional triple through it. All these triples are disjoint. Discarding triples spoilt by unmarked endpoints on positive-remainder pieces costs at most the sum of their unmarked counts. The definition of $N$ therefore bounds the number of recipients with at least two offers by $N-n_0-n_c$. At most three offers are made at any vertex, and $u_+\ge a_i-C_0$, proving (6).

Let $I$ be the number of internal touching pieces of all remainders and $I_+$ the positive-remainder ones. There are at least $a_i-\tau-I$ direct edges between $L_0$ vertices, since those edges together with the internal pieces connect the $L_0$ vertices in each whole component. The number of pendant paths is at most $a_i+2\tau$ by counting links: subtract twice the direct edges and twice $I$ from $3a_i$. Exactly $u_+-I_+$ of the pendant paths have positive remainder. Hence at most $C_0+2\tau+I_+$ special paths are pendant. A special path's unmarked count is at most its number of offers plus one if pendant, by the marked-end property. Thus all special paths together cost at most
$$
 Z+C_0+2\tau+I_+
 \le L_i^{\rm rem}+2\tau+2(N-n_0-n_c),
$$
using $I_+\le I_2+P_1$. By (4) the nonspecial touching paths of remainder zero cost at most $5n_0$, the touching paths of positive remainder at most $3n_++P_1$, and the clean pieces at most $3n_c+2(1+w_i-\tau)-r_i$. Adding and using $n_0+n_++n_c\le N$ gives (5).

## 3. Local arithmetic and the tight path

We now prove (2). For a double group or a single group containing $L_0$, (3) and (5) bound its left side by
$$
 10-3H_i+(2\delta_i-2)w_i-r_i-d_i+5k'_i+2L_i^{\rm rem}.
$$
For a single group here $r_i=0$, $D_i\ge1$, and the part before $5k'_i$ is $1+3D_i-d_i$. For a double group it is $-1+2r_i-4\delta_i+3D_i-d_i\le1+3D_i-d_i$, using $r_i\le1+2\delta_i$. If $D_i=0$ in this last case, then $H_i=2$ and $d_i\ge1$ by the stronger version of (3) for $d_i=0$ together with $N\ge k'_i$. In all cases (2) follows.

For a single clean component use $X_i\le3N+2-r_i$ from (4). The left side of (2) is then at most $3+D_i-d_i$, sufficient for $D_i\ge1$. For $D_i=0$, remainder zero is impossible. At remainder one, StrictGap gives $d_i=2$, $H_i=2$, and $X_i=0$ by the protected-site improvement of (3). This proves (2).

It remains to consider a single clean component of order $3k+2$ with $H_i=1$. We must prove $X_i\le d_i$. We have $N\le1$. When $d_i=0$, (3) gives $N=0$, so $X_i=0$ by protection. Otherwise we have a path with a dual end. Two nonadjacent unmarked sites would give $N\ge2$ by simultaneously protecting them. To see this, number positions from one. For nonadjacent $i<j$ split after some position congruent to one modulo three in $[i,j)$, if possible. Both parts have remainder one, and one site can be protected in each. If there is no such split then $i\equiv2\bmod3$ and $j=i+2$. Tile from the first position up to $j-1$, leave out $j$ and take the remaining triples starting at $j+1$. This protects both. Thus $X_i\le2$, and only the case $d_i=1$, $X_i=2$ with two adjacent unmarked sites remains.

Orient from the dual end. Write $D$ for that site, $O$ for an owner-only mark, $R$ for a free-only mark, and $X$ for an unmarked site. A mark describes adjacency to the group owner or free high vertices. There may be a further neighbor of another group at an end. Here $N=1$ by protection, so
$$
 M=k-1=f_i+g_i+1.
$$
This forces $g_i\le1$. In a maximizing packing no leg can have two free ends. Otherwise that triple would need no deletion in passing to free ends, giving $M\le f_i+g_i$ since at most $1+g_i$ legs occur. Site three cannot meet the owner by square avoidance. If free it would make the first triple a leg with free ends, and that first triple belongs to some maximum packing by the earliest-end exchange. Hence the two unmarked sites occupy positions $2,3$ or $3,4$.

Since $M\ge1$, the order is at least eight. Site seven is marked and cannot meet the owner by octagon avoidance, giving a direct free-to-free route on positions one through seven. Therefore $g_i=1$, $f_i=k-3$, and the maximum leg packing has size exactly two. The order is at least eleven. The suffix starting at site eight can contain neither a direct free-to-free eight-edge route nor two disjoint legs, as either construction would be disjoint from the first direct route. A block of seven marked sites either gives such a direct route or has an owner end. In the latter case the site two steps inward must be free and gives a leg. Thus the suffix has fewer than fourteen sites, leaving only orders $11,14,17,20$.

### The finite check

The [replay](check_tight.py) enumerates $O,R$ choices at all remaining positions with no two owner marks at distance $2,6,14$, including the owner mark at site one. Those exclusions use physical simple cycles of lengths $4,8,16$. It checks the leg count two, then that at most $k-3$ disjoint triples can have free ends, then the suffix restrictions. Both packing maxima use earliest right endpoint, which is optimal by the interval exchange argument. The surviving counts are

|Order|Legal words|Two legs|Free packing|Suffix|Eight-edge triangle found|
|---:|---:|---:|---:|---:|---:|
|11|80|47|5|5|5|
|14|324|159|9|2|2|
|17|850|183|8|0|0|
|20|2100|272|5|0|0|

For each of the seven survivors [the certificate](check_tight.txt) lists three sites with free contacts, followed by three paths on seven distinct interior vertices for the three pairs. Here 0 denotes the owner and the positive numbers are site indices. Adjoining the free high contacts gives length eight for each route. Coincident free contacts would immediately give an octagon. Hence all three are distinct and form one three-terminal label of weight two. This contradicts $g_i=1$ and finishes (2), and therefore the theorem.

### Reproduction and verification

From this directory run

```sh
python3 -B check_tight.py | diff -u check_tight.txt -
cd ../Lean
lean ../incidence/EndpointExposure.lean
```

The [Lean file](EndpointExposure.lean) verifies the arithmetic conditional on the displayed graph inequalities. The seven-word check is separate from that certificate. The path constructions and general graph argument here are written proofs.

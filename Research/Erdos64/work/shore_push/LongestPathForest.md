# Forests outside a longest terminal path

Let $H$ be a finite simple square-free graph. Its two distinct nonadjacent terminals have degree at least two, and all other vertices have degree at least three. Assume $F=H+st$ is 3-connected. Write $d,b$ for the shortest and longest lengths of simple $s,t$ paths, and $s_0=b-d$ for their spread. Fix a longest terminal path $P$. Suppose $H-V(P)$ is a forest. The empty forest is allowed.

**Theorem.** There are physically independent shortcuts of $P$, of positive integer savings $c_1,\ldots,c_j$, such that

$$\sum c_i\ \ge (b+1)/6.$$

Every $b-\sum_{i\in I}c_i$ is a simple terminal-path length. If $H$ is also triangle-free, the lower bound is $(b+1)/5$. In particular $b+1\le6s_0$, respectively $b+1\le5s_0$. At arbitrary degrees one also has

$$|H|\le b+1+s_0\binom{b+1}{2}.$$

These conclusions hold without a minimum-order hypothesis.

## One exterior tree

Let the distinct feet of a tree component $T$ have increasing positions $j_1,\ldots,j_k$ on $P$, and set $W=j_k-j_1$. There are at least three distinct feet by 3-connectivity, since $P$ has at least three vertices. Let $A_i$ be the nonempty set of neighbors in $T$ of foot $j_i$. Define

$$M_i=\max_{u\in A_i,v\in A_{i+1}}d_T(u,v),\qquad
m=\min_{x\in A_1,y\in A_k}d_T(x,y),\qquad E=\sum M_i-m.$$

Whenever arbitrary contacts at two distinct feet are joined by their tree path and the two contact edges, they replace the interval of $P$ by a simple terminal-path detour. Thus $j_{i+1}-j_i\ge2+M_i$ by longestness. The extreme feet give an actual shortening of size

$$c=W-m-2\ \ge E+2k-4\ \ge2.$$

Here $E\ge0$ by concatenation of distance bounds over increasing contact indices. Fix $x,y$ achieving $m$ and let $Q=T[x,y]$. Project $A_i$ to $Q$ by taking the closest site of this tree path. Let $\alpha_i,\beta_i$ be the minimum and maximum projected positions, with $x=0,y=m$. Projection is 1-Lipschitz, and $M_i\ge\beta_{i+1}-\alpha_i$. Since $\alpha_1=0,\beta_k=m$, telescoping gives

$$E\ge\sum_{1<i<k}(\beta_i-\alpha_i).$$

If $m>0$, the extreme groups $A_1,A_k$ are disjoint. An interior site of $Q$ cannot belong to either, because it would decrease the minimum $m$. Such a site with a direct path contact therefore lies in an interior $A_i$. If the site has no direct contact, its degree in $T$ is at least three. An off-$Q$ branch there contains a leaf of $T$ that projects precisely to the site. Each leaf has two distinct neighbors on $P$ by the minimum degree at that leaf. They cannot both be the two extreme feet since $A_1,A_k$ are disjoint. Thus the site's position is in the projection of an interior $A_i$ in this case also. Counting all interior positions gives $m-1\le E+k-2$. The resulting bound $m\le E+k-1$ holds trivially for $m=0$ too.

When $k=3$ one has the sharper $m\le E$. For $m>0$ all leaves of $T$ belong to its only interior group $A_2$. If $u,v\in A_2$ with the projection of $u$ no farther from $x$ than that of $v$, then

$$M_1+M_2-m\ge d_T(x,v)+d_T(u,y)-m\ge d_T(u,v).$$

The last expression before the inequality is the difference of their projected positions plus their two distances from $Q$, which covers a walk between them. The diameter of a nonsingleton tree is realized by two leaves. Hence $m\le\operatorname{diam}T\le E$ in this case.

For $k=3$, the interval's number of path sites is $W+1=c+m+3\le2c+1\le5c/2$. For $k\ge4$ it is $W+1\le c+E+k+2\le2c-k+6\le5c/2$, since $c\ge2k-4\ge4$.

There is an additional bound on the whole tree. Any two leaves have contacts at two distinct feet, choosing from their respective sets of at least two. Their distance is at most the sum of the $M_i$ between those feet. Therefore $\operatorname{diam}T\le m+E\le 2E+k-1\le2s_0-1$. This also covers a singleton. From the metric center of a tree with $\ell\ge2$ leaves, the paths to all leaves cover the tree and have lengths at most half the diameter, allowing the center to be an edge midpoint. Thus $|T|\le1+\ell(2s_0-1)/2\le s_0\ell$. Every leaf, or a single site when its entire component is a singleton, can be assigned a pair of its distinct path neighbors. Different sites anywhere in the forest receive different pairs by square-freeness. This proves the asserted order bound.

For a cubic-interior pole with terminals of degree two, every path vertex has one available incidence to a chord or to the exterior. If $T$ has order $r$, its $r+2$ incidences then use different feet. Writing $x,y$ for the first and last neighboring tree sites, the sum of tree distances between consecutive contacts is at least $2(r-1)-d_T(x,y)$: the resulting walk visits every leaf and must traverse each edge outside $T[x,y]$ at least twice. Consequently $W\ge4r-d_T(x,y)$ and $c\ge4r-2d_T(x,y)-2\ge2r$. This bound also applies to a single vertex component.

## Independent intervals

For every tree keep its extreme-foot interval and shortening above. For every chord keep its interval of length $W\ge2$ and its shortening $c=W-1$. A chord interval contains $W+1\le3c$ sites. If the graph has no triangle or square then $W\ge4$, giving $W+1\le5c/3$. Every site of $P$ is covered because its path edges leave room for an edge to a nonconsecutive path site or to an exterior component.

Take an inclusion-minimal interval cover of the integer sites of $P$. At most two members meet at one site: among three such intervals the interval with left endpoint between the others is redundant after first removing any contained member. These intervals split into two sets of pairwise disjoint intervals by greedily coloring them in order of left endpoint. Each set of replacements is physically independent, since the selected path intervals are disjoint and distinct tree detours have disjoint interiors. Summing the site-count bounds on the cover gives the claimed total shortening in at least one of these two sets. If only chords occur the same reasoning applies to a Hamiltonian terminal path.

## Why a longest path need not expose a cycle

For every finite horizon $L$ there exists a simple cubic 3-connected graph $F$ of girth greater than $L$ with a Hamilton cycle and only singleton-separating 3-vertex cuts. Choose $st$ on that Hamilton cycle. The two-pole $H=F-st$ has no cycle of power-of-two length through $L$. Every longest terminal path spans all its vertices. For every nonempty proper vertex set $U$ one has

$$3|U|-2|E(H[U])|=|\delta_F(U)|+2\,{\bf1}_{s,t\in U}\ge3.$$

Here a 3-connected cubic graph has edge connectivity three. Since the graph is subcubic, this excludes every proper physical subgraph of minimum degree at least two and at most two degree-two sites. Deleting an edge while retaining the whole vertex set likewise increases total deficiency from two. Thus the example satisfies hereditary minimality and triviality of 3-cuts at any chosen finite cycle horizon. It does not assert global minimality among all graphs avoiding all power-of-two lengths.

For a self-contained construction start with the prism $C_8\square K_2$, which is cubic and Hamiltonian. On deleting up to three vertices, if one rail is untouched it connects everything. If one rail loses one vertex and the other at most two, the first surviving rail is a connected path. Any component of the other rail failing to reach it consists of the singleton above the deleted position, requiring two deleted neighbors in its own rail. Thus the prism is 3-connected and every three-cut isolates precisely one vertex. It has girth four and order 16.

Induct from such a cubic Hamiltonian $F_0$ of order at least 16 and girth $g\ge4$. For each vertex set $S$ of size at most three take the connected bulk of $F_0-S$, omitting the isolated singleton if there is one. It has a cycle: at least $3|F_0|/2-3|S|\ge |F_0|-|S|$ edges survive, and deleting an isolated singleton does not alter this count. Select one simple cycle in each bulk. Also select a Hamilton cycle and all $g$-cycles of $F_0$. Give each oriented edge a voltage in a prime field, reversed edges receiving negatives. The condition that a selected cycle has zero voltage is one proper hyperplane because the cycle is simple. Taking the prime larger than the number of selected cycles leaves an assignment outside all these hyperplanes.

Form the corresponding cyclic cover. The Hamilton cycle lifts to one spanning cycle, as its nonzero voltage generates the group. Every selected bulk has connected full preimage for the same reason. The girth strictly increases: a lift cycle of length at most $g$ would project to a cyclically nonbacktracking closed walk of that length, hence a simple $g$-cycle, all of which have nonzero voltage.

To handle at most three deleted lift sites, take their set of projections $S$. The full preimage of the bulk survives connected. If $F_0-S$ has no isolated singleton, each site in $S$ has a bulk neighbor since its three neighbors are distinct and at most two others belong to $S$. Otherwise $S$ is the neighborhood of the isolated singleton $v$. The graph is triangle-free, so every site of $S$ has two bulk neighbors. Thus every surviving copy of every $S$-site rejoins the bulk. A copy of $v$ disconnected from it would need all three neighbors deleted. At most one copy can have this property because the lift edges of any single base edge form a matching. The lifted graph retains 3-connectivity and only singleton-separating three-cuts. Repeating raises the girth above any specified $L$.

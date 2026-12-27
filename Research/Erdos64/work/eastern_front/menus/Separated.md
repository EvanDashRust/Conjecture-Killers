# Contracting separated links with no ratio-two menu

**Written theorem.** Suppose $G$ is free of dyadic simple cycles and no graph of smaller positive order with minimum degree three has this property. Take $v<|V(G)|$ actual terminals. An ordinary auxiliary graph $A$ on the terminals has one link per region. Every link joins distinct terminals and independently admits every length in
$$
                          D\cdot\{5,6,7,8\}
$$
for a common dyadic factor $D\ge1$. Independence here means simple paths, disjoint private sets of internal vertices between regions, and no terminals in any of these sets. Then
$$
                 \boxed{|E(A)|\le\tfrac{23}{12}v.}                 \tag{1}
$$
If the 2-core is nonempty one can subtract two from the right. In particular the upper bound on this family of links has a uniform gap from two, even when all the local length intervals fall short of a ratio of two. The same proof works for an abstract graph of order below this minimum if all the indicated cycle sums are known to be forbidden by a valid lifting argument.

Compare the seven-link obstruction for $[5,9]$. These menus alone can give total lengths $35,\ldots,63$, all nondyadic. Thus a direct proof that every cycle closes to a dyadic is unavailable. Instead we block every dyadic cycle **after contraction**, and choose the contracted edges using sparseness before contraction.

## 1. The contraction lemma

Normalize by dividing the lengths by $D$. First allow other links with just the fixed price eight. With price eight on every link, parallel edges and ordinary dyadic cycles are impossible. The graph is simple. A flexible link is one with at least $[5,8]$.

Let $M$ be an induced matching, that is, pairwise disjoint edges with no additional edges on their combined endpoints. Require every edge incident to their endpoints, including the matching itself, to be flexible. Contract every matching edge, deleting only those edges. Then the resulting graph is simple and has no dyadic cycle.

Indeed, expand a cycle of length $k$ in the contracted graph, including a possible parallel pair with $k=2$. A loop is impossible since the original graph was simple. At each contracted vertex used, retain the single vertex common to the two incident edges if there is one. Otherwise insert the matching edge joining their endpoints. The expansion is a simple cycle since the contraction classes are disjoint, each visited once. Write $j$ for the number of inserted edges and $r$ for the number of flexible links among the original $k$ edges. The contracted vertices are independent in the quotient. Each insertion therefore has two different incident flexible edges, counted for no other insertion. In particular $r\ge2j$. The total prices of this expansion contain every integer from
$$
             8k-3r+5j\quad\text{through}\quad 8k+8j .
$$
Since $3r\ge5j$, this includes $8k$. At dyadic $k$ we obtain a forbidden physical cycle of length $8kD$. This also excludes the parallel pair. Order minimality gives 2-degeneracy of the quotient, by taking a subgraph of minimum degree at least three if this fails. For $v>0$,
$$
                       |E(A)|\le2v-2-|M| .                        \tag{2}
$$

More generally the argument works for a forest of contracted links whenever a simple quotient cycle expands within the trees and the sum of the minimum prices on the inserted paths is at most the total downward adjustment available on the original edges. One needs to check loops as well as parallel pairs if a contraction class has more than two vertices. The upper price must still reach $8k$ and the attainable sumset must cover that value. Formula (2) uses the fact that a contracted tree with $s$ vertices removes exactly $s-1$ edges.

## 2. A large matching

Assume now all links are flexible. Every cycle of length two through six is impossible. Indeed the corresponding intervals $[5k,8k]$ contain $16,16,32,32,32$ respectively. Thus the girth is at least seven.

Pass to the 2-core $A_0$, repeatedly deleting vertices of degree at most one. Let its order be $u>0$ and its size be $e_0$. If the core is empty the original graph is a forest. We show that $A_0$ has a matching of size $m\ge u/3$.

For $X\subseteq V(A_0)$ let $i$ count isolated vertices of $A_0-X$. Each has two distinct neighbors in $X$. Choose one such pair per isolate. The graph of pairs is simple by square avoidance. Each pair has a private length-two route in $A_0$ through its isolate. A dyadic cycle in the graph of pairs would double to a dyadic cycle in $A_0$, impossible. Thus $i\le2|X|$ by order minimality. Every other odd component has order at least three. Hence
$$
 \operatorname{odd}(A_0-X)-|X|
        \le i+(u-|X|-i)/3-|X|
        \le u/3 .
$$
The Tutte–Berge matching formula gives the assertion.

## 3. Selecting a separated subset

Take a maximum matching of size $m$ in the core. Form a conflict graph $J$ on its edges, joining two when there is an edge between their endpoints. A triangle here would give a simple cycle of length between three and six in $A_0$, by joining the two required ends within each matching edge, possibly using zero extra edges. Thus $J$ is triangle-free. Its independence number $b$ is the size of a largest induced matching inside the chosen matching. In particular
$$
                         e_0\le2u-2-b                             \tag{3}
$$
by (2) applied to the core. The $u-2m$ unmatched vertices are independent. Each contributes at least two distinct edges outside the graph induced on the matched vertices. The conflict graph therefore has at most
$$
                     e_0-2(u-2m)-m\ \le\ 3m-b
$$
edges. Its average degree is at most $6-2b/m$.

We include the short independence argument to keep track of the constant. For any finite triangle-free graph $J$ of degrees $d_v$, the discrete Shearer estimate is
$$
             \alpha(J)\ \ge\ \sum_v f(d_v),\qquad
 f(0)=1,\quad f(d)=\frac{1+d(d-1)f(d-1)}{d^2+1}\quad(d\ge1).       \tag{4}
$$
Here is a proof. Put $\Delta_d=f(d-1)-f(d)$. The function is decreasing and convex on nonnegative integers. Indeed
$$
 f(d)\ge\frac{3d+2}{2d^2+6d+2}
$$
follows by induction starting with equality at zero. Substituting the preceding lower bound into the recurrence gives a surplus of $d(d-1)/((d^2+d-1)(d^2+3d+1))$. For $d\ge2$,
$$
 d(d-1)\Delta_d=(d+1)f(d)-1,\qquad
 ((d+1)^2+1)(\Delta_d-\Delta_{d+1})=(3d+2)\Delta_d-f(d).
$$
The lower bound makes both $\Delta_d$ and the difference nonnegative. Check $\Delta_1,\Delta_2$ directly.

Use induction on the order of $J$. Include a vertex $v$ and delete its closed neighborhood. In the sum of $f$ this loses the terms there, and gains at least $\Delta_{d_z}$ per removed neighbor at each remaining vertex $z$. Sum the resulting upper bounds on the net losses over all $v$. Triangle-freeness means every walk of two edges with distinct endpoints contributes one such gain. The total net loss is at most
$$
        \sum_v(d_v+1)f(d_v)
        -\sum_z\Delta_{d_z}\sum_{w\sim z}(d_w-1)
        \ \le\ \sum_v\big((d_v+1)f(d_v)-d_v(d_v-1)\Delta_{d_v}\big)
        = |V(J)| .
$$
Terms of degree zero multiplying $\Delta$ are understood to vanish. The inequality follows edge by edge from $(\Delta_{d_z}-\Delta_{d_w})(d_w-d_z)\ge0$. Some deletion loses at most one, and adjoining its vertex to the inductively obtained independent set proves (4).

Use the affine lower bound through $f(5)=593/2210$ and $f(6)=2000/8177$, valid for all nonnegative integer degrees by convexity. Writing $\tau=b/m$ gives
$$
            \tau \ge f(6)+2\tau(f(5)-f(6)),
            \qquad \tau\ge \frac{2000}{8177}\bigg/
                 \left(1-2\left(\frac{593}{2210}-\frac{2000}{8177}\right)\right)>\frac14 .
$$
Consequently $b\ge m/4\ge u/12$. Substitution in (3), and adding back the vertices outside the core at a cost of at most one edge per vertex, proves (1). The proof uses only the Tutte–Berge formula as a matching theorem. It is independent of any asymptotic loss for smaller dyadic-free graphs.

## 4. Concrete short words and fixed-price links

On free terminals use the following table. Select one link from each of any number of different groups. The indicated sites have free contacts. The menus are computed with the physical owner and path alone, with the two edges at the contacts included. No assumption of injectivity of all the free contacts of a path is required.

|Word|Sites|Contained lengths|
|---|---|---|
|VAAVVAAV|3,6|$5,6,7,8$|
|DAXVVAAV|1,6|$5,6,7,8$|
|DAAVVAAV|3,6|$5,6,7,8$|
|DAAVVXAD|1,7|$5,6,7,8$|
|AAVVAXVD|2,5|$5,6,7,8$|
|AAAAAVVAXVD|5,8|$5,6,7,8$|

For sites $i<j$ use $2+j-i$ or $4+|i-a|+|j-b|$ with owner neighbors $a,b$ such that $\max(i,a)<\min(j,b)$. The existence of the eight-edge passage forces distinct terminals even for a single link. With the sites and owner private to each selected group all these links are independent. Thus if $n_*$ is the total of all six rows regardless of cost,
$$
                            12n_*\le23t.
$$

There is another use of (2) alongside fixed eight-edge options. Keep one fixed flexible link in each of the selected regions. Allow arbitrary rigid eight-edge links in other regions, or binary lists of such links with ordinary simultaneous private paths in each state as in [Configurations](../parity/Configurations.md). No rigid region may use the interiors of the flexible ones. Take the terminal set $R$ of this projection to include every promoted owner, with the usual $|R|\le n/2$. Let $M$ be an induced matching among the selected flexible links. Require that no matching endpoint occur in any rigid choice, and that the flexible choices here use no interior terminal of $R$. Then
$$
   n_*+\text{sum of binary orders on other regions}+|M|
                  \le 2|R|-2\qquad (|R|>0).
$$
Indeed, permanently contract the matching. Give each remaining flexible link an independent on/off switch, of order one. In every product state the contraction lemma applies to the matching, the enabled flexible links, and the realized rigid links. The quotient has the degrees specified by the incidence coordinates mapped onto the contraction classes, since only matching edges are removed. The binary proof on these classes gives the bound with $n_*-|M|$ switches on $|R|-|M|$ terminals. This check concerns an abstract state graph of small order. The graph used in its cycle proof has physical terminals before contraction. The argument does not require a simultaneous physical representative for a merged terminal in all cycles.

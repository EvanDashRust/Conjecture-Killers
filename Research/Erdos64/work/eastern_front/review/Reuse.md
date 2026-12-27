# Reusing the two unused ends of a cubic path

**Written result.** Under the order-then-size minimum hypotheses of [AliceAudit.md](AliceAudit.md), the edge density satisfies

$$
 e\le \frac{863}{457}\,n < \frac{17}{9}\,n.
$$

Only elementary projections and the preceding audit's counting are used. No large-core theorem, conjecture for cubic graphs, or change of minimum is needed. This is a written argument without Lean certification.

## Parameters and choices

Retain the notation of the audit. In particular $A=9q-n=17n-9e$ and $q=h+(a+x)/2$. Assign one high witness to **every** component of $D$ avoiding $L_0$, including the $M$ components of remainder zero. The same deletion proof applies. Write $T$ for all assigned highs and $U=H\setminus T$, with sizes $t,u$. Write $w_*$ for the number with two assignments in this extended list. The number $J$ of positive-remainder assignments satisfies $J=t+w_*-M$. Retain $r_1$ for the number with remainder one.

Restriction to the positive-remainder assignments gives at least $u$ unassigned highs in the audit. Its nonnegative identity gives

$$
 A\ge a/2+7x/2+y+2u.                                      \tag{1}
$$

The number $p$ of triples, and hence $y=2h-p$, is unchanged when the packings are varied on components avoiding $L_0$. Keep the same assignments and extra triples at $L_0$. We may therefore use different packings for the two inequalities. Direct substitution in the count of vertices gives

$$
 A=a/2+9x/2+3y+2u+2(M-w_*)+r_1+\zeta.                    \tag{2}
$$

In this proof choose a packing on each path avoiding $L_0$ that leaves **both** ends unused for remainder two and one end unused for remainder one. These ends lie in $L_2$. Cycles have no $L_2$. In a path touching $L_0$ the number of $L_2$ vertices is at most its number of links to $L_0$, by its two units of deficiency from degree two in $D$, including singleton paths. The number $B$ of $L_2$ vertices used anywhere in this packing is consequently bounded by

$$
 B\le 2M+r_1+3a .                                          \tag{3}
$$

## Incidence accounting at all assigned highs

Call a contact of $v\in T$ internal if it belongs to a component assigned to $v$. Each singly assigned high has at most two exterior contacts. Each doubly assigned high has none. Thus at most $2t-2w_*$ exterior contacts are available. The degree of each $v\in T$ in $E$ is at most four. For a single assignment there are at most two internal $L_2$ contacts and at most two exterior contacts of any kind. A double assignment gives degree four already in $G$.

Write $m$ for the number of edges of $E[T]$. Every edge of $E[T]$ takes at least one exterior contact, because one component can be assigned to only one high. Reserve one such contact per edge. In the projection $F$ of the chosen packing, at every used $L_2$ end giving an $E[T]$ edge choose the other high neighbor. This avoids the reserved exterior contact and is always possible. Other terminal choices are arbitrary. Every $F$ edge has at most one internal contact, since the two terminals are different and any triple from a single assigned component has just one witness. Extra triples touch only unassigned components. Hence

$$
 D_T:=\sum_{v\in T}d_F(v)\le p+2t-2w_*-m .                \tag{4}
$$

## Recovering edges at deleted centers

Orient $E$ toward later vertices in a degeneracy order, giving outdegree at most two. Call a member of $T$ good if it has two outgoing edges whose two $L_2$ interiors are unused in the chosen packing. Write $Z$ for the remaining members of $T$. There are at most $x$ vertices throughout $H$ with outdegree below two. Each used $L_2$ invalidates at most one tail, so $|Z|\le x+B$.

A reverse greedy coloring partitions $T\setminus Z$ into three sets independent in $E$. For any color class $S$, retain all $F$ edges whose ends avoid $S$, and add one new edge for each $v\in S$ between its two forward neighbors in $E$. They are distinct and outside $S$. This new physical route has four edges, through a fresh $L_2$, the deleted high $v$, and another fresh $L_2$. These interiors are disjoint across the added routes, since their outgoing edges are distinct. They avoid all retained route interiors and all remaining terminals. Therefore the combined projection is simple and 2-degenerate by the same exact four-edge lift as in the audit. In particular

$$
 p-\sum_{v\in S}d_F(v)+|S|\le 2(h-|S|).
$$

Summing over the three color classes gives $3y\ge 3(t-|Z|)-D_T+\sum_Z d_F(v)$. Deleting $Z$ in $F$ gives $\sum_Z d_F(v)\ge 2|Z|-y$. Substituting (4), $p=2h-y$ and $|Z|\le x+B$ therefore gives

$$
 3y\ge t-x-B-2h+2w_*+m.                                  \tag{5}
$$

## The cost of concentrating $E$ edges at $U$

Set $r=e_E(T,U)$ and let $V\subseteq T$ consist of the vertices having at least one $E$ neighbor in $U$. Every projection in this section is **in $E$ itself**. A length-two or length-four path there has physical length four or eight respectively. A collection of such paths of one common length with private interiors outside $U$ and endpoints in $U$ gives at most $2u$ edges. Indeed, loops and parallel edges are excluded by simplicity of $E$ and dyadic avoidance in $E$, and any dyadic in a simple projection would lift to a dyadic in $E$. Order minimality applies.

At most $2u$ members of $T$ have two or more neighbors in $U$, by taking one length-two path through each. As members of $T$ have degree at most four in $E$,

$$
 r-|V|\le 6u.                                               \tag{6}
$$

In $E[T]$, greedily remove disjoint triples $i,j,k$ joined by edges $ij,jk$ with $i,k\in V$ until none remain. Each triple extends to a length-four route between two members of $U$ using one $U$ neighbor of each end. The terminals cannot coincide, by square avoidance in $E$. Consequently at most $2u$ triples were removed.

For a subset $R\subseteq T$ of remaining vertices let

$$
 P(R)=\sum_{v\in R}\max(0,|N_E(v)\cap V\cap R|-1).
$$

This potential vanishes at termination. Each removal decreases it by at most eleven. The removed ends have degree at most three in $E[T]$, so their own contributions are at most two each. If $j\notin V$ its contribution is at most three, with at most four further incidences lost to the rest from $i,k$. If $j\in V$ its contribution is at most two, with at most $3+3+3-4=5$ further incidences lost from the three vertices. Each such incidence costs at most one in the remaining sum. Thus $P(T)\le 22u$. Counting incidences to $V$ and using the maximum degree four in $E[T]$ yields

$$
 2m-4(t-|V|)\le \sum_{v\in V}d_{E[T]}(v)\le t+22u.
$$

Since $E[U]$ has at most $2u$ edges, $m\ge 2t-x-r$. By (6) the left side is at least $2r-2x-24u$. Consequently $r\le t/2+x+23u$ and

$$
 m\ge 3t/2-2x-23u .                                         \tag{7}
$$

## Combining the counts

Equations (3), (5), (7) and $t=h-u$ imply

$$
 h/2\le 3y+3x+3a+2(M-w_*)+r_1+51u/2.
$$

Using (2) cancels the potentially large zero-remainder count and gives

$$
 q=h+(a+x)/2\le 2A+11a/2-5x/2+47u-2\zeta .
$$

Finally (1) implies $11a/2+47u\le(47/2)A$. Hence $51A\ge2q$, or $51n\le457q$, which proves the asserted bound. All estimates include $H=\varnothing$ and empty projection graphs. The argument does not settle the minimum-degree-three conjecture.

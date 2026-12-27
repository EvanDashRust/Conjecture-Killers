# Counting both components of a witness together

**Written theorem · Eastern Front · 27 December 2026 UTC.** Suppose there is a nonempty finite simple graph with minimum degree at least three and no simple cycle of length a power of two. Among *all* such graphs let $G$ have minimum order $n$ and, at that order, minimum size $e$. Let $H$ consist of its vertices of degree at least four. Write $\rho$ for the cycle rank of the subgraph on the cubic vertices, namely its number of edges minus its order plus its number of connected components. Then
$$
 \boxed{15n-8e\ \ge\ 2\rho,\qquad e/n\le15/8.}
$$
There is a further saving of 15 on the left in the sense $15n-8e\ge 2\rho+15$ if the assignment below leaves at least one high vertex free. No hypothesis about a minimum with one or two defects, a cubic minimum, a rank minimum or a qualifying core is used.

The proof combines [Alice's protected contact](review/AliceAudit.md), [changing the projection at a double witness](incidence/Spokes.md), [flexible projections](projection/FlexibleProjection.md) and the idea of assigning **every** component after removal of the highs. The new count treats all components assigned to one high vertex as one group. This permits an exact cycle-rank correction, a cap on the cost of all dual sites of a group, and one common charge for paired components even when one meets the zero layer. The full proof follows.

## 1. A uniform projection with choices

Call a power of two dyadic. Put $h=|H|$. Edge minimality makes $H$ independent by deletion of an edge with both ends high. No cubic vertex has three high neighbors, since it could be deleted. The graph has at least four vertices, so this deletion leaves a nonempty graph. Consequently $4h\le2(n-h)$ by counting high incidences.

Fix a subset $R\subseteq H$ and **one** length $D\in\{2,4,8\}$. A label consists of two or three distinct terminals in $R$, with a simple path of length $D$ in $G$ between each pair. All internal vertices avoid $R$. The possible interiors of distinct labels must be disjoint, irrespective of the choices made within each label. Interiors for different pairs of the *same* label may overlap. The sum of the label weights, where a label on $j$ terminals has weight $j-1$, satisfies
$$
 \sum (j-1)\le 2|R|-2\mathbf1_{R\ne\varnothing}. \tag{1}
$$

Here is the binary incidence proof, following [Astra's capacity argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/048d3dd/Research/Erdos64/work/astra63/linear_pocket.md). The empty case is immediate. Choose a terminal $p$ and put a separate binary variable on every incidence between a label and a terminal. Require even parity at every label. At each terminal other than $p$ require
$$
 \sum_i x_i+\sum_{i<j}x_ix_j=0
$$
on its incident variables over $\mathbf F_2$. This forbids selected weights one and two. A violation of (1) makes the number of variables greater than the number of labels plus $2(|R|-1)$. The product of one plus each equation's left side is the indicator of solutions. Its degree is strictly below the number of variables. Every monomial omits some variable, so summing over the binary cube gives zero in $\mathbf F_2$. Besides the all-zero solution there is a nonzero solution.

Each active label now selects exactly two terminals. On the active terminals form an edge for each such pair. Parallel edges would give a simple cycle of length $2D$ by disjointness of interiors. A simple dyadic cycle in this simple graph would lift to a simple dyadic cycle of exactly $D$ times the length. Thus we have a nonempty dyadic-free graph, with every active vertex of degree at least three except possibly $p$. If $p$ has degree one, delete it. Its neighbor had degree at least three, so a nonempty graph remains with at most one bivalent and all other degrees at least three. The same conclusion holds if $p$ had degree two, was absent, or had degree at least three. With no bivalent we already contradict order minimality. With one, identify the bivalents of two disjoint copies. Every simple cycle stays in one copy, the graph is simple of minimum degree at least three, and its order is at most $2|R|-1<n$. This proves (1). In what follows, proposed routes of length four or eight with coincident ends and otherwise distinct vertices are already forbidden cycles. This observation checks that the required pairs have distinct terminals. We never lift a cycle of mixed lengths.

## 2. The groups

Write $L_i$ for the cubic vertices with $i$ high neighbors. Put
$$
 a=|L_0|,\quad b=|L_2|,\quad S=|L_1|+|L_2|,\quad x=2h-b,
 \qquad q=2n-e=h+(a+x)/2 .
$$
The last equality counts high degrees as $S+b$ and cubic degrees as $3(S+a)$. Each $L_2$ site gives a private two-edge path between its distinct high neighbors. These paths form the two-edge projection $E$ on $H$ with $b$ labels. In particular $x\ge0$. If $h=0$ then $e=3n/2$ and $2\rho=n+2c\le3n$ for $c$ cubic components. Assume henceforth $h>0$.

Let $\mathcal C$ be the components of $G-H$. The numbers of vertices of internal degree three, two and one there are $a, S-b,b$. Thus
$$
 b-a=2|\mathcal C|-2\rho.
$$
Deleting any $C\in\mathcal C$ leaves all high vertices and preserves every remaining cubic degree. Some high vertex must have at most two neighbors left or we contradict order minimality. Assign $C$ to one such witness. For degree $d\ge4$ this uses at least $d-2$ of its contacts. A high vertex can be assigned at most two components. If two, it has degree four and exactly two contacts in each, with no contacts anywhere else.

Each distinct witness owns **the union of all components assigned to it**, called its group. Let $m$ be the number of owners, $w$ the number of double owners, and $t=h-m$ the number of free high vertices. Write $R$ for the set of free vertices. These identities will be used exactly:
$$
 |\mathcal C|=m+w,\qquad 2t=a+x+2w-2\rho. \tag{2}
$$
A single owner has at most two contacts outside its group. A double owner has none.

## 3. A packing on all high vertices

Let $D_0=G[L_1\cup L_2]$. Its components are paths including singletons, or cycles. A component avoiding $L_0$, meaning it has no edge to $L_0$, is called clean. It is a whole member of $\mathcal C$. A clean path has at least two sites and precisely its two ends in $L_2$. Every cycle is clean and has only $L_1$ sites. Every $D_0$ component lies in one group.

In each $D_0$ component of order $s=3k+r$, $0\le r\le2$, take $k$ disjoint consecutive triples. Let $K$ be the sum of the $k$'s. We use the following freedom when $r>0$.

* A prescribed site can avoid being a triple endpoint. On a cycle leave it out by rotation. On a path of order $3k+1$ with sites indexed from one, leave the prescribed site out if its index is one modulo three. Otherwise leave the last or the first out to put it in the middle. For $3k+2$ first set the last site aside.
* On a path one may instead prescribe either end to be uncovered. With $r=2$ both ends may be left out.

For every component touching $L_0$ with positive remainder reserve one unused end adjacent to $L_0$ and assign it to one such neighbor $z$. This includes a singleton. If $z$ receives $j\ge2$ ends, form one label on a chosen high neighbor of each end. The path between any two of these terminals goes through the two assigned ends and $z$. These are length-four paths, and $j\le3$. Distinct terminals follow from square avoidance. Put $k'=\sum_z(j-1)_+$. The total remainder on components touching $L_0$ is at most $2a+2k'$ since at most $a+k'$ ends are assigned.

Each ordinary triple also gives a length-four label by adjoining a high neighbor at each end. All labels just constructed have disjoint interiors across labels. At every $L_2$ outer site, including an assigned end, choose a high neighbor outside the double owners. This is possible because distinct double owners spend their entire degrees on disjoint groups. The resulting four-edge family $F$ has weight $K+k'$; put $y=2h-K-k'\ge0$ by (1). Write $K_i$ for the base triple count in group $i$ and $r_i$ for the sum of its **clean** remainders. We have
$$
 S\le 3K+2a+2k'+\sum_i r_i. \tag{3}
$$

### What double owners cost

At a double owner $v$ let $b_v$ be the number of its four contacts in $L_2$. Let $\alpha_v$ count its clean positive-remainder components containing an $L_1$ contact to $v$. In each such component protect one of these contacts from being a triple endpoint. Whenever both contacts on a clean remainder-two path are its $L_2$ ends, leave both ends unused. These choices concern different components and are consistent with all choices at $L_0$. Thus the number of labels incident to $v$ in $F$ is at most $4-b_v-\alpha_v$. This counts a three-terminal label just once at each incident terminal.

Let $\sigma_v=1$ if $b_v=2$ and these two contacts are both ends of one clean path of remainder two, zero otherwise. Define
$$
 \delta_v=(2-b_v)_++(b_v+\alpha_v-2)_++\sigma_v.
$$
Set $\delta_v=0$ at single owners. Then with $\epsilon=\mathbf1_{t>0}$,
$$
 \sum_v\delta_v\le x+y-4\epsilon. \tag{4}
$$

In $E$ remove the double owners with $b_v<2$, losing at most the sum of their $b_v$. In $F$ remove all double owners with $b_v+\alpha_v>2$ or $\sigma_v=1$. Restrict each label to the surviving terminals, discarding it below two terminals. Its lost weight is at most the number of removed incidences. For each $\sigma_v=1$ add a path from the surviving other high neighbor of one end, through that end, $v$, the other end, and its surviving other high neighbor. These four-edge paths have distinct terminals by square avoidance. Their interior sites were unused in $F$ and the new centers have been deleted from the terminal set. The new interiors are disjoint across centers. Applying (1) separately gives at least the first summand of (4)'s charge against $x$, and the second and third against $y$. In each projection the free terminals remain, giving the two extra savings of $2\epsilon$. For a selected center with $b_v=2$ the cost of deleting its labels is at most two even if $\alpha_v=0$.

At a double owner, $r_v\le4$ and
$$
 r_v\le 1+2\delta_v. \tag{5}
$$
Here are the cases. A zero charge requires $b_v=2$ and $\alpha_v=\sigma_v=0$. Then a positive clean remainder can only occur on the component with both $L_2$ contacts and must be one. A charge of one suffices unless $r_v=4$. In that case both components are clean with remainder two. For $b_v=0,4$ the first two summands already give at least two. For $b_v=1$ both components contribute to $\alpha_v$, and for $b_v=3$ one does. For $b_v=2$ either both contribute to $\alpha_v$, or one does and $\sigma_v=1$. This proves (5).

## 4. Projections on the free vertices

The following packings can differ from the one in Section 3. Inside group $i$ let $A_i$ be the sites of $D_0$ with a free high neighbor and $V_i$ those adjacent to the owner. Write $X_i$ for the number in neither set. A site in both sets is dual. Let $d_i=|A_i\cap V_i|$ and $d_i^*=\min(2,d_i)$. Dual sites are in $L_2$, so they cannot be middle sites of triples in $D_0$.

The first count is
$$
 \sum_i X_i\le x-2w+\sum_i d_i^*-2\epsilon. \tag{6}
$$
Indeed at most $2(m-w)$ incidences go to owners of other groups. Write $f_2$ for the number of sites with two free neighbors. Counting all $S+b$ incidences gives
$$
 S+b\le S-\sum_i X_i+\sum_i d_i+f_2+2(m-w).
$$
Use a two-edge projection on $R$ **together with** all owners with $d_i>2$. Include all $f_2$ routes and all dual sites of those owners. Formula (1) gives $f_2+\sum_i(d_i-2)_+\le2t-2\epsilon$. This proves (6), including groups with arbitrarily many ends.

For a set of sites $B$ in a group, let $M(B)$ be the maximum number of disjoint consecutive triples in its $D_0$ components with both outer sites in $B$. Middle sites are unrestricted. Suppress the index $i$ locally and write $M=M(A\cup V)$. Then
$$
 M\ge K_i-X_i \tag{7}
$$
by discarding triples with unmarked endpoints from a base packing. A marked triple can be a **leg** when one outer site can be taken in $V$ and the other in $A$. It then supplies a four-edge path from the owner to a free terminal. Two outer sites in $V$ are impossible by square avoidance. Consequently a marked triple that cannot be a leg has both ends in $A\setminus V$. A marked triple using a dual site can be a leg and can also join two free terminals.

Let $f_i$ be the maximum of the applicable entries below.
1. $M(A)$.
2. $M-2$.
3. If $d_i\ge2$, $1+M(A\setminus V)$.
4. If the group is a single clean path of order five with both ends dual and its middle site in $A$, the value two.

Let $p_i$ count the largest number of vertex-disjoint triples that can be legs, and put $g_i=\min(2,(p_i-1)_+)$. We have
$$
 \sum_i f_i\le2t-2\epsilon,\qquad \sum_i g_i\le2t-2\epsilon. \tag{8}
$$

For the first inequality make one maximizing choice per group. Entry 1 uses only free terminals. In entry 2 include the owner as a terminal and take the $M$ labels. This costs two extra units of terminal budget, exactly the subtraction displayed. In entry 3 use a route through any two dual sites and their owner, and the indicated triples. These triples avoid every dual site since none can be a middle. In entry 4 the free contacts at positions 1, 3, 5 support a single three-terminal label. Each consecutive pair can use the triple between them, and the outer pair can use the owner and the two ends. All routes have length four. Between groups, the interiors are disjoint and no owner used internally has been included as a terminal. This is precisely where grouping the two components of a repeated witness matters.

For the second inequality, in each group with $p_i\ge2$ choose $\min(3,p_i)$ disjoint leg triples. Each pair of legs concatenates through the owner into a simple path of length eight with seven interior vertices. Coincident free terminals would give an octagon. This gives a label of weight $g_i$. Different labels have disjoint interiors, including their distinct owners. Apply (1) at length eight on $R$ alone.

## 5. Local cost of a group

Define
$$
 H_i=K_i-X_i-f_i-\tfrac32 g_i+d_i^* .
$$
We claim
$$
 H_i\le 2 \quad\text{always},\qquad
 H_i\le 1 \quad\text{on a single clean component of remainder two}. \tag{9}
$$

First $M\le f_i+2$. If $g_i=0$, then $M\le f_i+1$ since at most one triple in a marked packing can be a leg. When $d_i\ge2$ and $g_i=0$ or $1$, the stronger bound
$$
 M\le f_i+g_i
$$
holds. In fact there are at most $1+g_i$ potential legs in the packing, and all remaining triples have both ends in $A\setminus V$, so use entry 3. Together with (7) these bounds imply $H_i\le2$ in all cases, and $H_i\le1$ whenever $d_i=0$ or $g_i=2$.

For the remaining assertion the component is a path of order $3k+2$ with $k=K_i$ and one or two dual ends. If $X_i>0$, protect an unmarked site from being an endpoint. This improves (7) by one and proves the claim. Assume $X_i=0$. With one dual end and $k>0$, start a packing of $k$ triples at that end. The first triple is both a potential leg and free-to-free. Of the others, at most $g_i$ are potential legs since $g_i\le1$. Thus $f_i\ge k-g_i$, as needed. With one dual end and $k=0$ the bound is immediate.

With two dual ends and $k=0$, entry 3 gives $f_i\ge1$. For $k=1$, site 3 cannot meet the owner by square avoidance, so entry 4 gives $f_i\ge2$. For $k\ge2$ take both end triples and pack $k-2$ further triples between them. Both end triples can be legs and can join free terminals. Therefore $g_i=1$ and no other triple in this packing can be a leg. All $k$ can join free terminals, giving $f_i\ge k$. This proves (9).

At a single owner, $r_i\le2$ and a value of two implies exactly the special case of (9). At a double owner use (5). Hence in every group
$$
 H_i+r_i\le 3+2\delta_i. \tag{10}
$$

## 6. Summing

By (3), (6), (8), (10) and then (4),
$$
\begin{aligned}
 S &\le 2(K+k')+2a+\sum_i(K_i+r_i)\\
   &\le 4h-2y+2a+x-2w+5t+3m+2\sum_i\delta_i-7\epsilon\\
   &\le 7h+2t+2a+3x-2w-15\epsilon\\
   &=7h+3a+4x-2\rho-15\epsilon .
\end{aligned}
$$
In the last line we used (2). Adding $h+a$ yields $n\le8q-2\rho-15\epsilon$, which is the theorem.

This proof leaves a range from $3n/2$ through $15n/8$ before the structural savings. It gives no contradiction for a cubic graph. Its projection choices are simultaneous only within a specified common length and terminal set. The calculations do not use the existence of an unrestricted minimum with any further tie-break.

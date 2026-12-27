# Removing the repeated witnesses together

**Written theorem.** If a nonempty finite simple graph of minimum degree at least three with no simple cycle of power-of-two length exists, choose one minimizing the number $n$ of vertices and then the number $e$ of edges. Then
$$
 \boxed{25e\le47n.}
$$
The proof below is self-contained. No defect minimum, large-order limit or assertion about all cubic graphs is used. This is a density estimate for a hypothetical least graph. It does not solve the conjecture.

The main changes from [Spokes](../incidence/Spokes.md) are to remove all repeated witnesses with a positive-remainder assignment, to keep selected occupied sites available in a directed graph, and to use flexible projections separately at lengths four and eight.

## 1. Projection rules

Call a power of two dyadic. At one fixed dyadic length $D\ge2$, a projection on fewer than $n$ terminals uses paths of length $D$ with distinct ends among the terminals, all interiors disjoint from the terminals and pairwise disjoint. A proposed route of length at least four with identical ends but otherwise distinct vertices already gives a forbidden cycle. Two paths with the same terminal pair give a forbidden cycle of length $2D$. A simple dyadic cycle in the projected graph lifts to a simple dyadic cycle, since the length is multiplied by $D$. The projected graph is therefore simple and 2-degenerate. Indeed any nonempty subgraph of minimum degree at least three would be a smaller counterexample. An order obtained by successively removing vertices of degree at most two gives at most two forward edges per vertex and a proper three-coloring by reverse greedy coloring.

We also need the flexible version of this bound. Take labels of size two or three on a terminal set $R$, with $|R|<n$. For every pair within a label suppose a length-$D$ path between the pair is available, avoiding $R$ internally. Require disjoint interiors between **different** labels for any choices. Paths within a label may overlap. Then
$$
 \sum_{\text{labels }L}(|L|-1)\le 2|R|.                       \tag{1}
$$
Here is the [binary incidence argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/research/erdos64-astra63/Research/Erdos64/work/astra63/linear_pocket.md). Give each incidence a binary variable. Require parity zero at each label. At each terminal require $\sum_i X_i+\sum_{i<j}X_iX_j=0$ over its incident variables, excluding weights one and two. If (1) fails, the number of variables exceeds the number of labels plus $2|R|$. The product of one plus each left-hand polynomial has degree below the number of variables over $\mathbf F_2$. Every monomial omits a variable and sums to zero on the binary cube. Thus the number of solutions is even, so the zero solution has a nonzero companion. Every active label selects just one pair. Each active terminal has at least three incidences, contradicting the preceding projection rule. Each application of (1) uses one common length.

## 2. The three cubic classes and the first packing

Let $H$ be the $h$ vertices of degree at least four. They are independent by edge deletion. No cubic vertex has three high neighbors by vertex deletion. Thus $h<n$. If $h=0$ the conclusion follows immediately from cubicity. Let $L_i$ be the cubic vertices with $i$ high neighbors, and put $a=|L_0|$, $b=|L_2|$. The paths through the members of $L_2$ give a two-edge projection $E$ on $H$. Thus $x=2h-b\ge0$, and degree counting gives
$$
 q=2n-e=h+(a+x)/2.
$$

Each component of $G[L_1\cup L_2]$ is a path, possibly a singleton, or a cycle. Call it clean if it has no link to $L_0$. A clean path has two distinct $L_2$ ends, all its other sites in $L_1$. Every cycle consists of $L_1$ sites. A path touching $L_0$ has at most one $L_2$ site, by counting its two units of deficiency from internal degree two.

In each component of order $s=3k+i$, $0\le i\le2$, pack $k$ disjoint consecutive triples. Each gives a four-edge route between chosen high neighbors of its ends. For positive remainder one can prevent any one site from being a triple endpoint. On a cycle leave it uncovered by rotation. On a path of order $3k+1$, index from zero and leave a specified site of residue zero uncovered, packing on either side. At residues one and two make the site a middle by leaving the last or first site out, respectively. For $3k+2$ leave the last site out and apply the rule to the other sites. Alternatively on a path of positive remainder one may reserve either end unused, and for remainder two reserve both.

Each positive-remainder path touching $L_0$ reserves one unused endpoint with a neighbor in $L_0$ and assigns it to one such neighbor. At a receiver $z$ with $m_z\ge2$ assignments take one additional triple through $z$ and two assigned ends. Keep the assignments and choices of added triples fixed. Put
$$
 \zeta_z=3+3\mathbf1_{m_z\ge2}-\text{sum of remainders assigned at }z,\qquad
 \zeta=\sum_z\zeta_z.
$$
The remainder sum at $z$ is at most $2m_z$, with $0\le m_z\le3$. Thus $\zeta_z\ge0$, and $\zeta_z\ge1$ for $m_z<3$. If $N$ counts the receivers with three assignments, then $a\le \zeta+N$.

Write $p$ for the number of triples including additions, $y=2h-p\ge0$, and $J,j$ for the numbers of clean components of positive remainder and of remainder one. The vertex count is
$$
 n=h+4a+3p+2J-j-\zeta.                                     \tag{2}
$$

## 3. Assignments

Assign each clean component to one high witness having at most two neighbors outside it. Indeed the component is a whole component of $G-H$, so deleting it leaves all highs and preserves all remaining cubic degrees. Order minimality forces the witness. At degree $d$ it has at least $d-2$ contacts in the component. A witness assigned twice has degree four with two contacts on each assignment. No witness receives three assignments.

Let $w_i$ count double witnesses with $i$ positive-remainder assignments. Write $W$ for the double witnesses with at least one such assignment, $w=|W|=w_1+w_2$. An exceptional member of $W$ has both end sites of a clean path of remainder one as contacts and two $L_1$ contacts in its other assignment. Let $c$ count these exceptions. Thus $c\le j$ and $c\le w$.

Give one **designated** component to every witness with a positive-remainder assignment, choosing among those assignments. For the exceptional witnesses choose the defining path. Also designate one clean path for each witness with no positive-remainder assignment but at least one assigned clean path. Let $B$ count the latter witnesses. All remaining highs form $R$, of size $r$. A designated component has one owner, and different designated components have different owners. Each owner has at most two exterior contacts, meaning contacts outside its designated component. From $J=h-r-B+w_2$ and (2),
$$
 \Delta=9q-n=a/2+9x/2+3y-2w_2+2r+2B+j+\zeta.                 \tag{3}
$$
At most $3a$ sites of $L_2$ lie outside the clean paths. Every clean path has a witness, at most $h-r$ distinct witnesses have assigned paths, and an extra assigned path at one of these witnesses counts against $w$ or $B$. Hence $h-(x+3a)/2\le h-r+w+B$, giving
$$
 r\le B+w+(x+3a)/2.                                         \tag{4}
$$

A first bound on repeated witnesses is
$$
 w+w_2+N\le x+y+c.                                         \tag{5}
$$
To prove it, use the full packing of size $p$, with the following choices. In a positive-remainder assignment at a member of $W$, protect one $L_1$ witness contact if present. When both contacts are $L_2$ and the remainder is two, leave both ends unused. At each $L_2$ terminal site choose a high neighbor outside $W$. This is possible since each member spends its four contacts on its own two assignments and each component is assigned only once. Replace the one added triple at each receiver of three assignments by a three-element label on the corresponding high contacts, with any pair joined via that receiver. The three contacts must be different by square avoidance. This adds $N$ to the projected weight. No such label meets $W$.

Write $d_E,d_F$ for the numbers of incidences at a given member of $W$ in the two projections. The contacts $22,21,11$ on a positive-remainder assignment contribute at most $(2,0),(1,0),(0,1)$ respectively. On a zero-remainder assignment the sum is at most two. Deleting the members with $d_E<2$ pays $\sum (2-d_E)_+$ against $x$. Deleting those with $d_F<2$ pays $\sum (2-d_F)_+$ against $y-N$ by (1). In this latter deletion one may additionally remove chosen members of $W$ with $d_F=2$. At any deleted member with two unused $L_2$ contacts on one remainder-two path, add one four-edge route through these two sites and the deleted center. Its opposite neighbors survive, and the added interiors are private. This gives one further unit per such center against $y-N$.

For a witness counted in $w_1$, when the positive assignment is of type $21$ or $11$ the sum $d_E+d_F$ is at most three, saving at least one. For type $22$ the other assignment either has an $L_2$ contact, giving $d_F\le1$, or has two $L_1$ contacts. In the latter case we gain a route at remainder two or the witness is exceptional. For $w_2$ we save at least two when $d_E=0$, when $d_E=1$ (then $d_F\le1$), or when $d_F=0$. Otherwise the only possibilities have types $22,11$ and $d_F=1$. They save one and permit an additional route unless exceptional. This proves (5).

## 4. Removing $W$ and changing the packing

From now on use $H'=H\setminus W$, $h'=h-w$, $A=H'\setminus R$, and $t=|A|=h'-r$. For a member $v\in W$, let $d_v$ be its $E$-degree, and put
$$
 E'=E[H'],\qquad x'=2h'-|E(E')|=x+\sum_{v\in W}(d_v-2).
$$
The identity holds because no two members of $W$ meet the same $L_2$ site.

For $v\in W$, set $P_v=1$ if it belongs to $w_1$ and has two $L_2$ contacts on its positive assignment and two $L_1$ contacts on the other assignment. Otherwise put $P_v=0$. In the former case leave both ends of that positive path unused, packing from its second site. This costs one triple if the remainder is one and none if it is two. In other positive assignments of members of $W$, continue protecting an $L_1$ contact where available. At every $L_2$ site adjacent to $W$ choose the other high neighbor. Let $l_v$ count the four-edge routes lost by deleting $v$ in this packing, **plus** the possible one-triple cost just described. Each lost route has just one terminal in $W$, because its component has just one assigned witness. Add one four-edge route through the two unused sites and $v$ for each $P_v=1$. These are called added pairs below.

On a surviving designated path, an end is affected if it meets its owner and $R$. Orient from such an end if present. For two affected ends and order at least four prefer a direction in which the third site meets $A$, if possible. At remainder two reserve both ends and pack from the second site. At remainder one reserve only the first site and pack from the second. At remainder zero pack the entire path from its first site. All these choices preserve the full packing size on the surviving designated paths. On all other components not covered above use the full count, including the fixed extra triples at $L_0$. The resulting projection after removal and additions is $F'$ with deficit
$$
 y'=2h'-|E(F')|= y+\sum_{v\in W}(l_v-2-P_v).                  \tag{6}
$$
All counts hold for the remaining choices of terminal contacts made below. Site interiors of the added pairs are absent from $E'$.

We will use the following local inequality:
$$
 \sum_{v\in W}\left[1+\tfrac32(d_v-2)+\tfrac52(l_v-2-P_v)-P_v\right]
 \le \tfrac12w_1-w_2.                                        \tag{7}
$$
The table gives upper bounds on $l_v$ from the two contact types.

| Group | $d_v=0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| $w_1$, $P_v=0$ | 3 | 2 | 1 | 1 | 0 |
| $w_2$ | 2 | 1 | 1 | 0 | 0 |

For example, the positive assignment in the first row costs at most one when it has two $L_1$ contacts and zero otherwise. The zero-remainder assignment costs at most its number of $L_1$ contacts. At $d_v=2$, the split with both $L_2$ contacts in the positive assignment is excluded from that row by $P_v=0$. If $P_v=1$, then $d_v=2$ and $l_v\le3$, including any packing loss. Substitution gives (7).

## 5. Directing occupied sites

Call an edge site of $E'$ occupied when its $L_2$ vertex is used in the cubic triples, including triples later lost. From $E'$ delete the following edges, forming $E_*$.

* Delete occupied edges on surviving designated paths. This costs at most $j-c+2B$, by the remainder choices.
* At an ordinary triple on another component with two $L_2$ sites still in $E'$, delete just one of their edges. Such a triple requires a clean path of order three. No path assigned to $W$ can contribute, since at least one end would have to meet its witness and thus be absent from $E'$. Every other undesignated clean path can occur here only as a second path at one of the $B$ owners. This costs at most $B$.
* At each extra triple through $L_0$ with two $L_2$ ends, delete one of their edges. Both ends must be singleton components, since they touch $L_0$ and have only one cubic neighbor. These two remainder-one assignments imply $\zeta_z\ge2$ at the receiver. This costs at most $\zeta/2$.

Thus the number $U_*$ of deletions satisfies
$$
 U_*\le j-c+3B+\zeta/2.                                      \tag{8}
$$

Direct $E_*$ toward later neighbors in a degeneracy order. At each occupied edge that remains, choose its **tail** as the terminal of the relevant triple. This is possible because an $L_2$ site is always an end of its triple. At other used sites in $E'$, prefer a high neighbor in $R$ whenever possible, and otherwise prefer the owner of the designated component if present. The previous rule for $L_2$ sites meeting $W$ remains in force.

For $\delta=\sum_{v\in A}(3-d_{F'}(v))_+$ we have
$$
 \delta\le x'+U_*+3y'.                                      \tag{9}
$$
Indeed, partition the members of $A$ with $F'$-degree below three into three independent sets in $E_*$. On deleting one class from $F'$, every deleted vertex with two outgoing edges in $E_*$ can add a four-edge path through itself and the sites of those edges. Its two forward neighbors survive. Any occupied site on these edges has just been vacated, since its previous route used the deleted tail or had already been lost. Different tails have private sites, and none of those sites was used in an added pair at $W$. The projection bound gives at most $y'$ units of deficit below degree three for this class, plus one for each member with fewer than two outgoing edges. In the whole orientation there are at most $x'+U_*$ such members, proving (9).

## 6. Exterior contacts and a separate four-edge projection

Write $f=|E(F'[A])|$ and $P=\sum_{v\in W}P_v$. We show
$$
 f+P\le x'+2r+y'+j-c.                                       \tag{10}
$$

First let $Q$ be the owners in $A$ of affected designated paths of order two. Then $|Q|\le y'$. Each such owner meets both sites by the witness condition, and all its $F'$ incidences come from exterior contacts since both sites are unused. Delete $Q$ in $F'$ and add the four-edge paths through the two own sites wherever both opposite neighbors survive. Each blocked pair requires an unused exterior contact at an opposite neighbor in $Q$. These contacts are distinct, so the number blocked is at most $\sum_{v\in Q}(2-d_{F'}(v))$. The deletion therefore proves the claim.

Now charge exterior contacts of $A$ to edges. There are at most $2t$ such contacts in total. Let $\alpha$ count affected end sites. Each edge of $E'$ except the at most $2r$ internal to $R$ and the $\alpha$ affected sites has an exterior contact at a member of $A$. Reserve one. Charge every $F'[A]$ edge to one further exterior contact. The following choices ensure that these reservations can be made disjointly.

* At a triple from a surviving designated path or cycle, at most one terminal contact is internal since the terminals differ. On these paths the $L_2$ sites used in triples prefer $R$ and then the owner. If such a site is used on an $F'[A]$ edge, both high neighbors are in $A$. Where one is the owner, the triple uses the owner and the exterior contact pays for $E'$. Otherwise there are two exterior contacts and they suffice for both uses. A needed exterior $L_1$ contact is independent of all $E'$ charges.
* At other ordinary or extra triples with both terminals in $A$, both terminal contacts are exterior. If one site is in $L_1$ or has lost its $E$ edge at the removal of $W$, use that site to pay for $F'[A]$. Otherwise both ends belong to $E'$ and at least one was excluded from $E_*$ by Section 5. At that site, which prefers $R$, both high neighbors must be in $A$. Its two exterior contacts pay for both uses.
* At an added pair through a member of $W$ both sites have lost their $E$ edges and any terminal in $A$ is exterior. Thus in addition to the $F'[A]$ charge when applicable we may charge **one per added pair meeting $A$**. Each remaining added pair joins two members of $R$. Include these pairs as two-element labels in the next count.

Let $g$ count additional exterior contacts obtained as follows. Use four-edge labels on $R$ and the following rules for affected paths.

1. At order two, pay for one affected end by $Q$. If both ends are affected, take a label via the two ends and the owner.
2. At order three there is just one affected end by square avoidance. If the opposite end meets $R$, take the label via the whole path. Otherwise the opposite end has two exterior contacts in $A$. At most one is needed for $E'$ and the triple meets $R$ at the affected end, so add the other contact to $g$.
3. At order four with both ends affected take a label through both ends and the owner. Pay for the other end by one unit of $j-c$, which is available because the owner survives.
4. In the remaining cases, if the third site in the chosen orientation meets $A$, add its contact to $g$. The third site is in $L_1$, its neighbor cannot be the owner by square avoidance, and it cannot meet $W$ because its component has another witness. At positive remainder this site is a middle or unused. At zero remainder it ends the first triple, but that triple starts at an affected site, so its first high terminal belongs to $R$. Hence its third-site contact is again unused by the $F'[A]$ charge. If both ends are affected take a label via the two ends and the owner also.
5. If the third site meets $R$ and just one end is affected, take a label via the first triple. If both ends are affected and the order is at least six, both third sites meet $R$ by the chosen orientation. Take two labels via the disjoint first and last triples.
6. In the remaining order-five case both ends are affected and the center meets $R$. Use one three-element label on the high contacts in $R$ at sites 1, 3 and 5. The two boundary triples and the two ends with the owner give the three pair choices. Equal terminals would give a square.

The labels in this count, including the added pairs internal to $R$, are private across different labels. They belong to distinct components and use distinct owners or removed centers when needed. The two labels allowed on a single long path use disjoint triples. They are a separate projection from $F'$. By (1), if $P_R$ counts added pairs internal to $R$, then
$$
 \alpha+P_R\le 2r+g+|Q|+j-c.
$$
All $g$ charges are new. Thus
$$
 (2h'-x')-2r-\alpha+f+(P-P_R)+g\le2t.
$$
Substitute $t=h'-r$ and $|Q|\le y'$ to prove (10).

## 7. Length eight and summation

For $v\in A$, let $s_v$ count its $F'$ neighbors in $R$. When $s_v\ge2$, choose $\min(3,s_v)$ of these neighbors as one label on $R$. Each pair gives a length-eight path along the two $F'$ routes through $v$. Their interiors outside $R$ are disjoint between labels since each crossing edge has a unique end in $A$, and the routes of $F'$ are private. Thus (1) at length eight gives
$$
 \sum_{v\in A}\min(2,(s_v-1)_+)\le 2r.
$$
Use $\min(3,d_{F'}(v))\le d_{F'[A]}(v)+1+\min(2,(s_v-1)_+)$ and sum to obtain $3t-\delta\le2f+t+2r$. By (9) and (10),
$$
 h'\le 2r+f+\delta/2
 \le 4r+3x'/2+5y'/2+U_*/2+j-c-P.
$$
Substitute $q=h'+w+(a+x)/2$ and (6)–(8), gathering the costs of the removed centers as in (7), to get
$$
 q\le a/2+2x+4r+3B/2+\zeta/4+5y/2+3(j-c)/2+w_1/2-w_2.      \tag{11}
$$
Finally put
$$
 M=\zeta+N-a,\quad T=B+w+(x+3a)/2-r,\quad L=x+y+c-w-w_2-N
$$
and let $D$ be the right side of (11) minus $q$. Each quantity is nonnegative by Sections 2–3 and (11). Direct expansion using (3) gives
$$
 6\Delta-4q=5M+4T+2(w-c)+8L+4D+9x+2B+2w_2+3N\ge0.
$$
As $6\Delta-4q=2(47n-25e)$, this proves the theorem. All length-two, length-four and length-eight counts are separate applications of the projection rule.

## 8. Arithmetic replay

Run `bash check_arithmetic.sh | diff -u check_arithmetic.txt -` here with Lean on
the path. The script checks the local table and final linear deductions
conditionally on the stated graph inequalities. The graph steps in this note
are written mathematics.

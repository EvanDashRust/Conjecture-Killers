# Changing the four-edge projection after deleting hubs

**Written theorem, 27 December 2026.** If a counterexample to Erdős–Gyárfás exists, choose one of least order and then least size among *all* counterexamples. With $n$ vertices and $e$ edges it satisfies
$$
 26e\le 49n.
$$
Sections 1–4 give $61e\le115n$. Section 5 strengthens the coefficient to $49/26\approx1.884615$. The proof controls the simultaneous physical realization of the two auxiliary graphs in [Alice's argument](../review/AliceAudit.md). It does not eliminate cubic counterexamples. The arithmetic test at the end takes the graph inequalities as hypotheses.

## 1. Projections and the initial count

Call a power of two dyadic. A projection on $K\subseteq H$ below uses routes of fixed length two or fixed length four, with distinct terminals in $K$, pairwise disjoint interiors, and all interiors outside $K$. Here $H$ consists of the $h$ vertices of degree at least four. Edge minimality makes $H$ independent. Deleting a cubic vertex with three high neighbors would preserve minimum degree three, so there is no such vertex. In particular $h<n$. For $i=0,1,2$ let $L_i$ consist of the cubic vertices with $i$ high neighbors. Set
$$
 a=|L_0|,\quad b=|L_2|,\quad x=2h-b,\quad q=2n-e=h+(a+x)/2 .
$$
The last equality follows by counting the high degrees as $2b+|L_1|$. If $h=0$ the theorem follows from cubicity, so assume $h>0$.

Each projection is simple. Two routes with the same ends would give a physical square or octagon. A projected simple cycle of length $d$ lifts to a simple cycle of length $2d$ or $4d$ respectively, since the interiors are private and avoid all terminals. By global order minimality every nonempty subgraph of the projection has a vertex of degree at most two. Thus the projection is 2-degenerate, admits a proper 3-coloring, and has at most $2|K|$ edges. We use these facts separately for each projection. We never infer that a cycle with routes of different lengths lifts to a dyadic cycle.

The two-edge graph $E$ on $H$ uses each $L_2$ vertex to join its two high neighbors, so $x\ge0$. The starting four-edge graph $F$ on $H$ uses disjoint triples of consecutive cubic vertices with endpoints outside $L_0$. Adjoin a high neighbor at each end. Coincident terminals are impossible by square avoidance.

We repeatedly make the following change. Delete a set $S$ of terminals, keeping all four-edge routes with both ends outside it. For selected $v\in S$ with distinct neighbors $u,w\notin S$ in the two-edge graph, add the route
$$
 u\; -\; z\; -\; v\; -\; z'\; -\; w
$$
through the two corresponding $L_2$ sites $z,z'$, provided these sites are unused in the retained four-edge routes. Call the new route a spoke pair. Different centers use different crossing edges and hence different sites. The deleted centers were terminals and cannot occur in any retained interior. This is a valid four-edge projection.

### Starting packing

Write $D=G[L_1\cup L_2]$. Its components are cycles and paths, including isolated vertices. Call a component *clean* if it does not touch $L_0$. It is then a whole component of $G-H$. A clean path has order at least two and exactly two $L_2$ vertices, its ends. A clean cycle consists of $L_1$ vertices.

For every component of order $3k+i$, $0\le i\le2$, take $k$ disjoint triples. Each component touching $L_0$ with positive remainder can reserve one unused end incident with $L_0$. Assign it to one such neighbor. At each $L_0$ vertex receiving at least two assignments add one triple through it, using two of the assigned ends. If $k'$ is the number of additions and $R_0$ the sum of remainders on components touching $L_0$, put
$$
 \zeta=3a+3k'-R_0\ge0 .
$$
Indeed, at a recipient with $m=0,1,2,3$ assignments the remainders sum to at most $2m\le3+3\mathbf1_{m\ge2}$. We fix the assignments and additions throughout. When $m<2$ the assigned end need not remain unused once the additions are fixed.

Let $p=\sum k+k'$, $y=2h-p\ge0$. Write $J$ for the number of clean components of positive remainder, and $j$ for the number of these of remainder one. Thus
$$
 n=h+4a+3p+2J-j-\zeta. \tag{1}
$$

**Additional choice on components touching $L_0$.** At most $2\zeta$ of their $L_2$ sites need be used anywhere in this packing. A component with an $L_2$ site has just one and exactly one link to $L_0$, including a singleton. Charge it to the $L_0$ end of that link. If its remainder is two, leave both ends outside the base triples. Such a component has at least two vertices, and its possible use in an added triple takes only the end opposite its $L_2$ site. For remainder one with no addition using the assigned end, keep its $L_2$ site outside all triples. For $m=0$ the possible charge is at most three. For $m=1$ only the other two incident links can contribute, while the local slack is at least one. For $m=2,3$, let $m_1$ count the remainder-one assignments. The charge is at most $3-m+m_1$, bounded by the local slack $6-2m+m_1$. Summation proves the claim.

### Witnesses

Assign each clean component, including those with zero remainder, to one high witness with at most two neighbors outside it. Such a witness exists by deleting the component. The remainder contains $H$, every remaining cubic vertex keeps its neighbors, and otherwise the graph would still have minimum degree three. A witness of degree $d$ has at least $d-2$ contacts in its component. A witness assigned two components has degree four and two contacts in each. No witness receives more than two.

Let $w_i$ count the double witnesses assigned exactly $i$ positive-remainder components, for $i=1,2$. Let $\tau=h+w_2-J$, the number of high vertices with no positive-remainder assignment. Substitution in (1) gives
$$
 \Delta=9q-n=\tfrac12a+\tfrac92x+3y-2w_2+2\tau+j+\zeta . \tag{2}
$$

## 2. Double witnesses

An exceptional double witness has both $L_2$ sites of one clean path of remainder one as contacts, and two $L_1$ contacts in its other component. Let $c_i$ count these among the $w_i$ and $c=c_1+c_2$. We prove
$$
 2w_2\le x+2y,\qquad (w_1-c_1)+(w_2-c_2)\le x+y-w_2 . \tag{3}
$$

For this step use a starting packing of full size $p$. Choose terminal neighbors at $L_2$ outside all double witnesses. Each double witness has all its contacts in its two assigned components, and each component is assigned only once. In particular two double witnesses cannot meet the same $L_2$ site. In a positive-remainder component assigned to a double witness, protect one $L_1$ witness contact from being an endpoint of a triple if there is any. On a cycle leave it uncovered by rotation. On a path of order $3k+1$, counting from one, leave a position congruent to one modulo three uncovered if that is the specified position. Otherwise put the hole first or last so the specified position is a middle. For order $3k+2$ leave the last vertex out and apply the previous rule on the others unless the protected site is already out. When both witness contacts are $L_2$ on a path of remainder two, leave both ends unused instead.

In a positive-remainder assignment the contributions to $(d_E,d_F)$ at the witness are at most $(2,0),(1,0),(0,1)$ for contact types $22,21,11$. In a zero-remainder assignment with $i$ contacts in $L_2$, they are at most $(i,2-i)$. Therefore $d_E+2d_F\le4$ on the $w_2$ vertices. Deleting these in both graphs gives the first part of (3).

Here is the second count. For any group of witnesses we can collect $(2-d_E)_+$ per member against $x$ by deleting just the vertices with $d_E<2$. Against $y$ we can collect $(2-d_F)_+$, and also one per added spoke pair centered at a vertex of $F$-degree at most two. To do this delete the vertices of $F$-degree below two and all selected centers. All deleted vertices in this step are double witnesses, so the two outside neighbors needed for each selected center survive. The only centers selected use two unused $L_2$ contacts on one assigned remainder-two path.

* Among $w_1$, if the positive-remainder assignment uses at most one $L_2$ contact then $d_E+d_F\le3$, giving at least one unit. If it uses two, either the other assignment has an $L_2$ contact and $d_F\le1$, or the other contacts are both $L_1$. In the latter case a remainder-two path gives a spoke pair. The remaining case is exceptional.
* Among $w_2$, if $d_E=0$ we get two units. If $d_E=1$ then $d_F\le1$ and we get two. If $d_F=0$ we also get two. Otherwise $d_E\ge2$ and $d_F\ge1$ force the types $22$ and $11$, with $d_F=1$. This gives one unit and a second from a spoke pair unless exceptional.

Hence $x+y\ge (w_1-c_1)+2(w_2-c_2)+c_2$, proving (3). The two inequalities are separate applications of degeneracy.

## 3. Reserving both ends of assigned paths

Choose one designated clean component for each high vertex having a positive-remainder assignment. Choose among its positive-remainder assignments, giving priority at an exceptional witness to the path defining the exception. Also choose one clean path for each high vertex with no positive-remainder assignment but at least one assigned clean path. Let $B$ count the latter vertices. Let $R$ be the set of remaining high vertices, $r=|R|=\tau-B$. A selected vertex is the *owner* of its one designated component. Each owner has at most two contacts outside that component, called exterior contacts. Components never designated still have their witness assignments.

Change the starting packing. On a designated path of order $s$ use $\lfloor(s-2)/3\rfloor$ consecutive triples from the second site, reserving both ends. We may reverse the path before doing this. If some end has its owner and a member of $R$ as high neighbors, orient from such an end. On designated cycles and all other clean components keep the full count. Reapply the choice costing at most $2\zeta$ used $L_2$ sites on components touching $L_0$. At every $L_2$ endpoint of a triple prefer a high neighbor in $R$ whenever available. We have lost at most $j+B$ triples.

Delete the $c$ exceptional owners from both projections. Each had two $E$ edges and at most two four-edge incidences, because both contacts on its defining path are unused. Add its spoke pair through those two contacts. They have surviving opposite neighbors, and their sites were free. Denote the new terminal set by $H'$ of size $h'=h-c$, the projections by $E',F'$, and put $y'=2h'-|E(F')|$. Then
$$
 |E(E')|=2h'-x,\qquad 0\le y'\le y+j+B-c. \tag{4}
$$
Here and below $E(K)$ denotes the edge set of a graph $K$. The new spoke pairs use sites removed from $E'$. Write $A=H'\setminus R$, $t=|A|=h'-r$. Every member of $A$ has its designated component and at most two exterior contacts.

Let $U$ count sites of $E'$ used by $F'$. None is on a designated path. Each undesignated clean path costs at most two sites. Such paths can be second assignments at the $w_1+w_2$ double witnesses, or extra assignments at the $B$ newly chosen owners. Thus
$$
 U\le 2(w_1+w_2+B)+2\zeta. \tag{5}
$$

### Low degrees in the changed projection

Put $\delta=\sum_{v\in A}(3-d_{F'}(v))_+$. Then
$$
 \delta\le x+U+3y'. \tag{6}
$$
Remove the $U$ edges from $E'$ whose sites are used by $F'$, obtaining $E_0$. Its deficit from twice its order is $x+U$, so at most this many vertices have degree below two, by deleting all such vertices. Properly 3-color the graph induced in $E_0$ by the vertices of $A$ with $F'$-degree at most two. For a color class $S$ delete $S$ in $F'$ and add a spoke pair at every member with at least two neighbors in $E_0$. Independence supplies surviving neighbors. In this application the previous exceptional centers are already outside $H'$ and no new center can be one of them. We get
$$
 y'\ge\sum_{v\in S}(2-d_{F'}(v))+|\{v\in S:d_{E_0}(v)\ge2\}|.
$$
Summing over the three classes proves (6).

Let $S_2$ be the set of owners in $A$ of designated paths of order two. We also have
$$
 |S_2|\le y'. \tag{7}
$$
Such an owner must touch both sites and has no four-edge incidence from its own path. Its $F'$-degree uses distinct exterior contacts, hence is at most two. Delete all $S_2$ and add a spoke pair through the two own sites wherever both opposite high neighbors survive. For any missing pair, an opposite neighbor is in $S_2$, and the contact there is exterior and unused by $F'$. Charge one such contact. Missing pairs charge distinct sites, hence there are at most $\sum_{S_2}(2-d_{F'})$ of them. The saved degree deficits and the added pairs together yield (7).

## 4. Exterior contacts and the third site

Write $f=|E(F'[A])|$. The key estimate is
$$
 f\le x+4r+y'+B. \tag{8}
$$

Each edge of $F'[A]$ can be charged to an exterior contact at one terminal. For an ordinary triple both terminals meet the same component of $G-H$, which has at most one designated owner. For a spoke pair already added at an exceptional vertex, both terminal contacts are exterior. All these charges are distinct.

We now charge the edges of $E'$ to *additional* exterior contacts, subject to two exceptions. An edge with both ends in $R$ is left uncharged. There are at most $2r$ of these. Also leave uncharged an edge with one end in $R$ and the other the owner of the designated path containing its site. Every other edge has an exterior contact in $A$. If its site already paid for an $F'[A]$ edge, both its ends are in $A$ by the choice preferring $R$. Its site is on no designated path, so both contacts are exterior and we can use the other one. This proves disjointness of the charges.

For the second exception let $\alpha$ be the number of sites in question. Count one per affected designated path, then an extra one for paths affected at both ends. There are at most $2r$ extras by the four-edge projection on $R$ using the two sites and the owner of each such path. This is a separate projection with distinct owners.

Orient each affected path as chosen in Section 3. For order at least four, its third site lies in $L_1$ and cannot meet the owner by square avoidance. It cannot meet an exceptional vertex because all contacts at such a vertex belong to its own assigned components. If it meets $R$, the first three sites give a four-edge route between two members of $R$. There are at most $2r$ such paths by a separate four-edge projection on $R$. If it meets $A$, charge the exterior contact at the third site. It is unused in either preceding charge because the third site is a middle or unused in the designated packing, and lies in $L_1$. Let $g$ count these new charges. Paths of order two cost at most $|S_2|$ and those of order three at most $B$, by their remainders. Hence
$$
 \alpha\le4r+g+|S_2|+B.
$$
There are only $2t$ exterior contacts available. Therefore
$$
 f+(2h'-x)-2r-\alpha+g\le2t.
$$
Substitute $t=h'-r$ and (7) to obtain (8).

On the other hand, summing the $F'$-degrees in $A$ gives
$$
 3t-\delta\le |E(F')|+f=2h'-y'+f.
$$
Together with (8) this gives $h'\le x+7r+\delta+B$. By (4)–(6),
$$
\begin{aligned}
 h&\le c+2x+7r+B+2(w_1+w_2+B)+2\zeta+3(y+j+B-c)\\
  &=2x+7r+6B+2\zeta+3y+3j+2(w_1+w_2-c)\\
  &\le4x+7r+6B+2\zeta+5y+3j-2w_2,
\end{aligned}
$$
where (3) gives the last step. Thus
$$
 q\le\tfrac12a+\tfrac92x+7r+6B+2\zeta+5y+3j-2w_2.
$$
Since $\tau=r+B$, equation (2) and the first inequality of (3) yield
$$
 7\Delta-2q\ge\tfrac52a+\tfrac{45}{2}x+11y-10w_2+2B+j+3\zeta
 \ge\tfrac52a+\tfrac{35}{2}x+y+2B+j+3\zeta\ge0.
$$
Finally $7(9q-n)-2q=115n-61e$, proving the theorem.

## 5. Using both ends, giving $26e\le49n$

**Strengthening of the theorem.** The same hypotheses in fact give
$$
 49n-26e\ge a+7x+r+\zeta.
$$
This step improves the count in Section 4 by using both ends of a long path. A second deletion in the four-edge projection pays for short paths where the two boundary triples could overlap.

Keep Sections 1–3, but if a designated path of order at least six is affected at both ends, consider both possible orientations. Prefer one with an $A$ neighbor at the third site if possible. Here *affected* means an end of a surviving designated path meeting both its owner and $R$. This rule only depends on the assignments and the graph. The same arguments give (1)–(7).

Let $T\subseteq A$ be the owners of paths of order four or five affected at both ends. Put $m=|T|$. The improved estimate for the exceptional sites is
$$
 \alpha\le 2r+g+|S_2|+B+m . \tag{9}
$$
To see this, make a single four-edge projection on $R$, with the following choices on the affected paths.

* For a single affected end, use the old third-site rule, charging a new exterior contact if the third site meets $A$ and using one projected route if it meets $R$. Paths of order two and three are paid for as before.
* For two affected ends and order at least six, if both third sites meet $R$, use both boundary triples. They are disjoint. Otherwise charge the chosen third-site exterior contact and take one spoke pair through the two ends and the owner.
* For two affected ends and order at most five, take the spoke pair. Charge the second end to $|S_2|$ or $m$. Order three cannot have both ends meeting the owner, by square avoidance.

The projection is private since all designated components and owners are distinct. The charges at third sites remain disjoint from the charges for $E'$ and $F'[A]$. This proves (9).

At each $v\in T$ at most one $F'$ incidence comes from the designated component, since the interior packing uses at most one triple. Thus $d_{F'}(v)\le3$. Set
$$
 d=\sum_{v\in T}(3-d_{F'}(v)),\qquad
 I=|E(F'[A])|-|E(F'[A\setminus T])|.
$$
For a vertex of $T$ of degree three in $F'$, exactly two incidences are exterior. If at least one of those joins it to $R$, reserve one such exterior contact as an additional charge. Let $k$ count these charges. They belong to routes outside $F'[A]$, and can be kept disjoint from the $E'$ charges as in Section 4. In detail, a charged $L_2$ site still in $E'$ has both neighbors in $A$ since the chosen neighbor is in $A$ despite the preference for $R$. The site lies outside all designated paths, so its other contact pays the $E'$ charge. If the edge was a new spoke pair at an exceptional center, its sites have already left $E'$. No charged contact can be a third-site charge since the latter never uses an $F'$ endpoint.

All other degree-three vertices in $T$ have two exterior incidences on edges counted by $I$. Each edge accounts for at most two, so they number at most $I$. The remaining vertices of $T$ each contribute at least one to $d$. We have proved
$$
 m\le d+k+I,\qquad
 f+k\le x+2r+y'+B+m. \tag{10}
$$
The second inequality is the exterior count of Section 4 with $k$ additional charges, using (7) and (9).

Now delete $T$ in $F'$ and add the $m$ spoke pairs through their own two sites. The sites are unused, and all new edges have both ends in $R$. Denote the result by $F''$, and its deficit from $2(h'-m)$ by $y''$. Since at most $3m-d$ edges were lost, $y''+d\le y'$. In $E_0$ from (6), delete $T$ as well. Each such vertex has two own sites and at most $3-d_{F'}(v)$ further sites in $E_0$. Indeed, of its at most two exterior contacts, at least $d_{F'}(v)-1$ already occur on four-edge routes. Thus the deficit in the remaining two-edge graph is at most $x+U+d$. All its sites are still disjoint from the interiors in $F''$, since new routes only use sites on edges removed from $E_0$.

Apply the color argument of (6) on $A\setminus T$ to get
$$
 \delta''=\sum_{v\in A\setminus T}(3-d_{F''}(v))_+\le x+U+d+3y''.
$$
There are $f-I$ edges inside $A\setminus T$ and at least $m$ inside $R$. The degree sum on $A\setminus T$ now gives
$$
 3(t-m)-\delta''\le 2(h'-m)-y''+f-I-m .
$$
The three copies of $m$ cancel. Since $\delta''-y''\le x+U+2y'-d$, (10) implies
$$
 h'\le 2x+5r+U+3y'+B .
$$
Applying (3)–(5) as in Section 4 gives
$$
 q\le\tfrac12a+\tfrac92x+5r+6B+2\zeta+5y+3j-2w_2 .
$$
Therefore
$$
 49n-26e=3\Delta-q\ge a+9x+4y-4w_2+r+\zeta\ge a+7x+r+\zeta.
$$

### Verification scope

[Spokes.lean](Spokes.lean) checks the arithmetic from the displayed graph inequalities using Lean's standard library. The graph arguments in this file are written proofs. To reproduce the arithmetic check from this directory, run

```sh
cd ../Lean
lean ../incidence/Spokes.lean
```

[check_spokes.py](check_spokes.py) independently tests local loads, double-witness types, designated paths through order ten with arbitrary labels subject to the owner's square restriction, interactions of up to five order-two path owners, and exterior choices at used sites. The tests cover larger local classes than required and do not test existence of a global counterexample. From this directory run

```sh
python3 -B check_spokes.py | diff -u check_spokes.txt -
```

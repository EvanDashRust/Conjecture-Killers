# Every cubic component and the transfer to free hubs

**Written theorem.** In an unrestricted counterexample of minimum order $n$ and then minimum size $e$,
$$
 17e\le 32n.
$$
This combines [the witness argument](../review/AliceAudit.md), [the two-ended charge](Spokes.md), and [the length-eight projection](../projection/MarkedTriples.md). The setting and derivation below are independent of any result at a defect minimum. The estimate leaves cubic graphs possible.

## 1. Setting and remainder accounts

Let $H$ count as the set of high vertices of degree at least four, $h=|H|$, and let $L_i$ be the cubic vertices with $i$ neighbors in $H$. Deleting a high-high edge would preserve minimum degree, so $H$ is independent. Deleting a member of $L_3$ would likewise preserve minimum degree, so $L_3$ is empty. Put
$$
 a=|L_0|,\quad b=|L_2|,\quad x=2h-b,\quad
 q=2n-e=h+(a+x)/2 ,
$$
where the last identity counts the sum of high degrees as $2b+|L_1|$. Assume $h>0$, the cubic case being immediate.

Each projected graph below uses terminals in $H$ and routes of **one fixed length** $2,4$ or $8$. Route interiors avoid the terminal set and are disjoint. The two ends are distinct for length two by construction. For longer routes coincident ends would give a forbidden simple cycle. Parallel routes give a forbidden cycle of twice their length. Every projected simple dyadic cycle lifts to a simple dyadic cycle by multiplying its length by the fixed route length. Each projection is therefore simple, dyadic-free and 2-degenerate by unrestricted order minimality, since $h<n$. We use at most twice the number of terminals as the edge budget for each projection.

The two-edge graph $E$ on $H$ uses the $b$ sites of $L_2$, so $x\ge0$. To build the initial four-edge graph, pack disjoint triples of consecutive cubic vertices, the outer two outside $L_0$, and adjoin one high neighbor at each end. Write $D=G[L_1\cup L_2]$. Its components are paths, possibly singletons, and cycles. A component is called clean if it has no edge to $L_0$, in which case it is a whole component of $G-H$. A clean path has order at least two with the two $L_2$ sites at its ends. A clean cycle consists of $L_1$ vertices.

On each component of $D$ of order $3k+i$, $0\le i\le2$, pack $k$ disjoint triples. If the component touches $L_0$ and $i>0$, leave one endpoint adjacent to $L_0$ unused and assign it to one such neighbor. At each $z\in L_0$ with at least two assignments, add a triple through $z$ using two of those ends. Fix the assignments and additions. With $m_z$ assignments and assigned remainders summing to $R_z$, set
$$
 \zeta_z=3+3\mathbf1_{m_z\ge2}-R_z,\qquad \zeta=\sum_z \zeta_z .
$$
For $m_z=0,1,2,3$ we have $R_z\le2m_z$, so $2\zeta_z\ge 3-m_z\ge0$. Let $p$ be the number of triples including the additions, $y=2h-p\ge0$, and $J,j$ the numbers of clean components of positive remainder and of remainder one, respectively. The orders sum to
$$
 n=h+4a+3p+2J-j-\zeta. \tag{1}
$$

## 2. Assignments on the whole of $G-H$

Give *each* component of $G-H$ a single high witness. Deleting it leaves all high vertices and preserves all degrees of remaining cubic vertices. By order minimality some high vertex has at most two contacts left outside the removed component. Choose such a witness. A witness of degree $d$ has at least $d-2$ contacts in its component. Hence no high vertex is assigned more than two components. At a double witness the degree is four with exactly two contacts in each of its assigned components.

For $i=0,1,2$ let $w_i$ count double witnesses with exactly $i$ of the $J$ positive-remainder clean components. Call each high vertex with an assignment an owner, and designate just one of its assigned components, giving priority to the $J$ components. There are $t$ owners. The remaining $r=h-t$ free high vertices form $R$. Let $B$ count owners without any of the $J$ assignments. Thus $w_0\le B$ and $J+w_0$ need not be the total number of assignments. The relation we use is $J=t-B+w_2$. Equation (1) gives
$$
 \Delta=9q-n=\tfrac12a+\tfrac92x+3y-2w_2+2r+2B+j+\zeta . \tag{2}
$$

We need the following two constraints:
$$
 2w_2\le x+2y,\qquad w_1+w_2\le x+y+j . \tag{3}
$$
For these use a full packing of size $p$. In four-edge routes choose neighbors at $L_2$ sites outside all double witnesses. This is possible since a double witness spends all four contacts in its own components, and every component is assigned only once. On each positive-remainder clean component assigned to a double witness, prevent one $L_1$ contact of that witness, if present, from being a triple endpoint. On a cycle, rotate to leave the contact out. On a path of order $3k+1$, positions numbered from one, leave the contact itself out when its position is one modulo three. Otherwise leave the first or last position out so the contact is a middle. On a path of order $3k+2$, leave out the last vertex and apply the previous rule on the rest if needed. If the two contacts are $L_2$ on a path of remainder two, instead leave both ends out.

At such a positive-remainder component, the contributions to $(d_E,d_F)$ are bounded by $(2,0),(1,0),(0,1)$ for contact types $22,21,11$. Any other assigned component, including one containing $L_0$, contributes at most two in total since $L_2$ contacts do not enter $d_F$. In particular $d_E+2d_F\le4$ on the $w_2$ vertices. Delete them from both projections to get $b+2p\le6(h-w_2)+4w_2$, the first inequality.

For the second, at each vertex counted by $w_1+w_2$ use its designated component. If the contacts there are not both $L_2$, we have $d_E+d_F\le3$. Such vertices cost one each against $x+y$, since deleting vertices of degree below two in either projection gives the corresponding sum of degree deficits. For two $L_2$ contacts, pay one against $j$ when the designated component has remainder one. For remainder two both its ends are unused and $d_F\le2$. Delete these latter centers as well as the low-degree double witnesses in $F$, retaining routes with both ends outside. Add for each such center a route through its two unused sites and the center, between the two opposite high neighbors. These neighbors survive since no two double witnesses share a site. All new interiors are disjoint from one another and from retained interiors. Thus this is a four-edge projection on the surviving terminals. It pays one additional unit against $y$ per center, proving (3).

For each component $C$ of $G-H$, write $a_C,b_C$ for its populations in $L_0,L_2$. Counting internal degrees $3,2,1$ and using connectedness gives $b_C\le a_C+2$. There are $t+w_0+w_1+w_2$ components. Summing and applying (3) yields
$$
 r\le\tfrac12(a+x)+w_0+w_1+w_2
   \le \tfrac12a+\tfrac32x+B+y+j . \tag{4}
$$

## 3. A second packing and the ledger of exterior contacts

Use the same number of triples as before except on designated clean paths of order $s$. On each such path leave both ends free by taking $\lfloor(s-2)/3\rfloor$ triples consecutively from the second site in a direction to be specified below. Let $P$ count designated clean paths of remainder zero, and $K$ count designated components containing $L_0$. They belong to the $B$ owners, so $P+K\le B$. For the new number $p'$ of triples,
$$
 p'\ge p-j-P. \tag{5}
$$
Call a contact of an owner exterior if it occurs outside its one designated component. There are at most $2t$ exterior contacts. At each $L_2$ site used as a triple endpoint, choose the high neighbor in $R$ if possible, and otherwise the owner of that component if possible. Let $X$ be the number of exterior contacts used by the resulting four-edge routes. Let $M$ count routes using no exterior contact. Then $p'\le X+M$.

Charge as many $E$ edges as possible to exterior contacts distinct from the $X$. At most $2r$ have both ends in $R$. Call a site *affected* if its two neighbors are the owner of its designated component and a member of $R$. Let $\alpha$ count these. Every other site has an exterior contact. If a contact there already contributes to $X$, the choice rule implies both are exterior and we have the other one available.

Let $S$ be the number of designated paths of order two or three. Let $T$ count the designated clean paths of order four or five affected at both ends. For designated components containing $L_0$ put
$$
 \beta=\sum_C (a_C+1)
$$
where the sum is over the $K$ such components. We prove
$$
 X\le x+2r+S+T+\beta . \tag{6}
$$

To see this, form a separate projection of length four on $R$ using the following choices.

* A designated clean path with one affected end and order at least four is oriented from that end. The third site lies in $L_1$ and its high neighbor cannot be its owner by square avoidance. If the neighbor belongs to $R$, use the first three sites for a four-edge route between free vertices. Otherwise charge the exterior contact at this third site. It is unused since the site is a middle or uncovered in the new packing and does not belong to $L_2$.
* If both ends are affected and the order is at least six, inspect both third sites. If both meet $R$, take both boundary triples. They are disjoint. Otherwise orient from the end giving an exterior contact at the third site, charge it, and take one route through the two end sites and the owner.
* For two affected ends on shorter clean paths take the route through the two sites and the owner, and allow one more unit against $S+T$. For a single affected end on a path of order two or three simply use $S$.
* In a designated component containing $L_0$, if at least two sites are affected, take one route through two such sites and the owner. The remaining count is at most $a_C+1$ since $b_C\le a_C+2$. This allowance also covers the case of at most one affected site.

These routes have private interiors because the components and owners are distinct. If $g$ counts the additional third-site charges, then $\alpha\le2r+g+S+T+\beta$. The exterior ledger gives $X+b-2r-\alpha+g\le 2t$. Substituting $b=2h-x$ and $t=h-r$ proves (6).

## 4. The routes without exterior contacts

A route counted by $M$ has either two free ends or the owner of its designated component and one free end. Both terminals cannot be the owner by square avoidance. Write $f$ for the first count, $k_v$ for the number joining owner $v$ to a free vertex, and $U=\{v:k_v\ge2\}$. Join two of these four-edge routes at each $v\in U$ to obtain a projection of length eight on $R$. The two legs had disjoint interiors and distinct opposite ends. Different owners use disjoint sets of legs, and the owners are fresh interior vertices. Hence $|U|\le2r$.

Now use a projection of length four on $R\cup U$. Include the $f$ routes, the $k_v$ routes for $v\in U$, and one route for each path counted by $T$ through both its affected ends and its owner. These $T$ owners are outside $U$, since the interior packing on such a path has at most one triple. Both end sites are unused, so the new routes are private even if an interior triple has two free ends. Thus
$$
 f+\sum_{v\in U}k_v+T\le2(r+|U|).
$$
The $S$ owners have no interior triple. The other owners outside $U$ contribute at most one each. Therefore
$$
 M=f+\sum_v k_v\le t-S-T+2r+|U|\le t-S-T+4r. \tag{7}
$$
Combining (5)–(7) gives
$$
 h\le x+y+j+P+5r+\beta . \tag{8}
$$

## 5. Paying for the components with $L_0$

For any component $C$ containing $L_0$ we have
$$
 a_C-1\le \sum_{z\in C\cap L_0}(3-m_z)\le 2\sum_{z\in C\cap L_0}\zeta_z.
$$
Indeed, connect its $L_0$ vertices by the actual edges between them and the paths with interiors in $D$ joining two of them. This yields a connected auxiliary multigraph by following paths in $C$. Each edge of a spanning tree costs at least one unassigned incidence at an $L_0$ vertex. A direct edge uses two unassigned incidences, and any path with interiors in $D$ uses at most one assigned incidence since its $D$ component makes at most one assignment. Distinct tree edges cost distinct incidences. Summing over designated components gives $\beta\le2K+2\zeta$, so $P+\beta\le2B+2\zeta$.

From (8),
$$
 q\le\tfrac12a+\tfrac32x+y+j+5r+2B+2\zeta .
$$
Subtract this from twice (2) and apply (4) and (3):
$$
\begin{aligned}
 32n-17e=2\Delta-q
 &\ge\tfrac12a+\tfrac{15}2x+5y-4w_2+j-r+2B\\
 &\ge6x+4y-4w_2+B\ge4x+B\ge0.
\end{aligned}
$$

The statements are conditional on a counterexample existing. The only use of counterexamples smaller than $G$ is the deletion argument and the uniform-length projection bound.

### Verification scope

[AllOwners.lean](AllOwners.lean) checks the final accounting from the displayed graph inequalities. The private-route arguments and the assignment of exterior charges are written mathematics. The Lean standard library suffices for the accounting.

```sh
cd ../Lean
lean ../incidence/AllOwners.lean
```

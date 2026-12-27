# Independent review of the two projections

**Status.** Written argument. The elementary proof for the coefficient $17/9$ survives the checks below. The finite tests in [check_packing.py](check_packing.py) are supplementary. They do not certify the general theorem. The review uses neither a positive density gap for a four-valent graph nor a claim about the unrestricted cubic case.

## Minimality and lifts

Fix a finite, simple, nonempty dyadic-free graph of minimum degree at least three. Assume its order is minimal among **all** such graphs and its size is minimal at that order. Dyadic-free means that no simple cycle has length a power of two. Let $H$ consist of the vertices of degree at least four. Edge minimality makes $H$ independent by deletion of an internal edge. Vertex minimality excludes any cubic vertex seeing three members of $H$, by deletion of that vertex. The deletion leaves a nonempty graph since $n\ge4$. In particular $h=|H|<n$.

Let $L_i$ be the cubic vertices with $i$ high neighbors. Write $a=|L_0|$, $b=|L_2|$ and $c=|L_1|$. Direct counts give
$$
 n=h+a+b+c,\qquad 2e=3(a+b+c)+2b+c=4n-4h-a+b .
$$
Thus $x=2h-b$ and $q=2n-e$ satisfy $2q=2h+a+x$.

A private two-edge route through each member of $L_2$ gives $E$ on $H$, of size $b$. Its ends differ by simplicity. A private path on three consecutive cubic vertices with outer vertices in $L_1\cup L_2$, together with a choice of high neighbor at each end, gives a length-four route in $G$. Any disjoint packing of such triples gives $F$ on $H$, of size $p$. Even when the middle is adjacent to one of the chosen high vertices, the four route edges make a simple path unless the terminals coincide. Coincident terminals make a forbidden square. Two routes in the same projection sharing their terminal pair make a simple square or octagon because their interiors are disjoint and avoid $H$. A simple cycle of length $d$ lifts to one of length $2d$ in the first projection or $4d$ in the second. This uses no condition on chords. There is no assertion for mixed cycles or for the union of the two projections. Each subgraph of either projection has order less than $n$ and is dyadic-free. Each nonempty one must have a vertex of degree at most two by global order minimality. Consequently each projection is 2-degenerate. In particular $x,y\ge0$, where $y=2h-p$.

## Choices of triples

Each component of $D=G[L_1\cup L_2]$ is a path, possibly a singleton, or a cycle. Give a component of order $s=3k+r$, $0\le r\le2$, a base packing of $k$ triples. The following choices are independent across components.

* A component adjacent to $L_0$ is a path. Its vertices that touch $L_0$ have degree at most one in $D$. If $r>0$, choose one such endpoint, reserve it, and pack from the other end. This works also for a singleton. Assign it to just one of its neighbors in $L_0$. For each recipient $z$ of at least two assignments, take the two assigned endpoints from two different components as the ends of one extra triple through $z$. No assigned endpoint is reused. For $d=0,1,2,3$ assignments at $z$, the total remainder assigned there is at most $2d\le3+3\,\mathbf 1_{d\ge2}$. If $R$ is the sum of remainders on touching components and $k'$ counts extra triples, put $\zeta=3a+3k'-R\ge0$.
* A component avoiding $L_0$ is a whole component of $G-H$. To keep a specified position from being an **end** of any base triple when $r>0$, index a path from zero. When $r=1$ and the position is $i=3t$, leave it uncovered. Both remaining segments have lengths divisible by three. In all other cases let $d\in\{0,1,2\}$ be congruent to $i-1\pmod3$. Here $d\le r$. Pack $k$ consecutive triples starting at $d$, so $i$ is either a middle or uncovered. On a cycle start just after the specified position and stop after $k$ triples, leaving it uncovered.

The qualification about one end matters. In the five-vertex path no single triple can protect both positions 1 and 2 (indices starting at zero). In a six-vertex path a full packing necessarily uses vertex 0 as an end. Neither stronger assertion is needed.

Let $J$ count components avoiding $L_0$ with positive remainder and $r_1$ count those with remainder one. Since $p=\sum k+k'$,
$$
 n=h+4a+3p+2J-r_1-\zeta.
$$

## Order of witness choices

Each of the $J$ components has a high neighbor, so removing it leaves a nonempty graph. No remaining cubic vertex loses a neighbor. Order minimality supplies a high vertex $v$ with at least $d_G(v)-2$ neighbors in the removed component. Assign one such witness per component **before** choosing its base packing. If $v$ is assigned $m$ components then $m(d_G(v)-2)\le d_G(v)$, so $m\le2$, with two possible only at degree four and with exactly two contacts in each. Write $W$ for the double witnesses and $w=|W|$. Then $\tau=h+w-J\ge0$ counts the unassigned highs. In the case $h=0$ there are no components to assign.

Each member of $W$ spends its four contacts on its own two assigned components. An assigned component can touch no other member of $W$. Therefore every member of $L_2$ has at least one high neighbor outside $W$. Always select such a neighbor for $F$. In a component assigned to a member of $W$, protect one of its witness contacts in $L_1$ as above if there is one. A pair of contacts of types $22,21,11$ now contributes at most $(2,0),(1,0),(0,1)$, respectively, to the witness degrees in $(E,F)$. No extra triple can touch a member of $W$. Summing over the two assigned components gives $d_E(v)+2d_F(v)\le4$.

Delete $W$ in both projections. Charging all incident edges to their witness endpoints, even if this counts an edge twice, gives
$$
 b+2p\le6(h-w)+4w,\qquad \lambda=x+2y-2w\ge0.
$$
Combining the equalities yields an exact identity
$$
 \boxed{17n-9e=9q-n
 =a/2+7x/2+y+\lambda+2\tau+r_1+\zeta.}
$$
Every term on the right is nonnegative.

## A finite improvement

If $h\ge2$, then $h-w\ge2$. Otherwise consider a component assigned to a double witness. At most one further high vertex can meet the component. If it is a path, its two ends must both be in $L_2$, and it cannot be a singleton since each member of $D$ has a cubic neighbor. Its ends would give parallel edges in $E$. If it is a cycle, it consists entirely of $L_1$. At each position the high neighbor must differ from the one two steps farther around, by square avoidance. Thus the permutation shifting by two interchanges two colors. They occur equally often, and the double witness occurs exactly twice. The cycle would have length four.

A simple 2-degenerate graph on $m\ge2$ vertices has at most $2m-3$ edges, by counting forward degrees at most two and saving three on the last two vertices. Applying this at $h$ and $h-w$ gives $x,y\ge3$ and $\lambda\ge9$, so $17n-9e\ge23$ by integrality when $h\ge2$. Stronger finite savings are possible by bounding the edges in a small terminal segment of a degeneracy order using square avoidance.

## Check of the earlier coefficient

The predecessor [least_density.md](../../reviewer/least_density.md) uses just the base packings. For $P$ path components the degree deficiency equation is $2P=b+e_G(D,L_0)\le b+3a$. The cycle excess over $7k/2$ is $r-k/2$. Positive cases among allowed cycles are precisely 5 and 11, with excesses $3/2,1/2$. The 11-cycle orbit calculation was rerun by the accompanying test. A 5-cycle witness has two consecutive contacts and an 11-cycle witness has at most four, contained in a dihedral image of $\{0,1,4,8\}$ with indices modulo 11. A rotated or reflected packing starting at $0,3,7$ in these coordinates uses just one of these four sites as an end. A 5-cycle has a triple disjoint from the witness contacts.

Use $p_c$ for the cycle part of $p$ and $c_j$ for the number of length-$j$ cycles of $D$. On a 5-cycle witness the original degree equals four. For $E/2+F$, using an outside high neighbor at a path end when available, each charged edge consumes at most the available number of high incidences. In particular with both high contacts marked at an $L_2$ site the combined charge is at most $1/2+1\le2$. This saves at least $c_5$ against $3h$. Counting $E+F_{\rm cycles}$ at both types of witness instead uses disjoint incidence sets. Relative to four per witness, a single assignment saves two for a 5-cycle and one for an 11-cycle. A double assignment saves at least the sum because it has no exterior contacts. Hence
$$
  p+b/2\le3h-c_5,\qquad p_c+b\le4h-2c_5-c_{11}.
$$
The counts give
$$
\begin{aligned}
 n&\le h+4a+b+3p+p_c/2+3c_5/2+c_{11}/2\\
  &\le3h+4a+b/2+3p+c_5/2\\
  &\le9h/2+4a+b/4+5p/2\le10h+4a\le10q.
\end{aligned}
$$
These checks establish the earlier coefficient independently.

## Removing the two-high restriction

The [kernel-checked extension](../Lean/Eastern/Terminal.lean) gives $9e+23\le17n$ for **all** numbers of high vertices. For any vertex $v$ of degree $d$, each neighbor has at least two neighbors other than $v$. These sets are pairwise disjoint, since a common vertex would give a square. Thus $n\ge2d+1$. With no highs the raw difference $17n-9e=7n/2$ suffices since $n\ge7$. With one high of degree $d\ge4$, $2e=3(n-1)+d$, so $2(17n-9e)=7n+27-9d\ge5d+34$.

For the surviving-terminal lemma the Lean proof uses a local square argument. Suppose there is a component assigned to a double witness $v$ and at most one nondouble high. Every site in this component can only see $v$ and that possible second high. A site meeting both would have just one cubic neighbor. If this neighbor has another cubic neighbor, that further site shares a high with the first one, giving a square. Otherwise the two adjacent sites meet both highs, again a square. So every site has two cubic neighbors in the component. One of these neighbors meets $v$, since otherwise they both meet the same other high. Write $a,b$ for the two contacts of $v$. In particular $a$ meets $b$. Choose a neighbor $u\ne b$ of $a$ in the component, and a neighbor $z\ne a$ of $u$ there. We cannot have $z=b$ by the square through $v$. Then $z$ cannot meet $a$, whose two cubic neighbors are already $u,b$. Thus it meets $b$, completing the square $a,u,z,b$.

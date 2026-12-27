# Keeping occupied sites available for a later deletion

**Written theorem.** At an unrestricted order minimum with fewest edges at that order,
$$
 110e\le207n.
$$
In combination with the [local projection inequality](../projection/FlexibleProjection.md) this becomes
$$
 346e\le651n .
$$
The bounds use graph arguments. They are not claimed as Lean theorems. No restriction on a one-defect or cubic comparison is imported.

## Preliminaries

Use [Spokes](../incidence/Spokes.md) through Section 2, including its starting packing size $p$ and assignments. Choose designated components exactly as in Section 3 there. Write $w=w_1+w_2$ and retain $c=c_1+c_2$ for the exceptional double witnesses. In particular $c\le j$ because their defining paths have remainder one. The relevant identities and inequalities are
$$
\begin{aligned}
 q&=2n-e=h+(a+x)/2,\qquad \Delta=9q-n,\\
 \Delta&=a/2+9x/2+3y-2w_2+2r+2B+j+\zeta,\\
 w+w_2&\le x+y+c,\qquad c\le w_1+c_2 .
\end{aligned}                                                       \tag{1}
$$

There is also a useful path count
$$
 r\le B+w+(x+3a)/2.                                             \tag{2}
$$
At most $3a$ of the $b=2h-x$ sites in $L_2$ lie on components touching $L_0$, since every such path contains at most one such site. The number of clean paths is therefore at least $h-(x+3a)/2$. Every clean path has a witness. At most $h-r$ distinct highs have assigned paths, by the selection of the $B$ additional owners. A second assigned path at a double witness with a positive-remainder assignment costs one of the $w$ units. If neither assignment has positive remainder, the witness with two assigned paths counts in $B$. This gives (2).

## Modified packing

Use $H'=H\setminus C$ where $C$ consists of the exceptional witnesses, and set $h'=h-c$, $A=H'\setminus R$, $t=h'-r$, as in Spokes. A surviving designated path end is **affected** when its high neighbors are its owner and a member of $R$. Orient an affected path from such an end. If both ends are affected and the order is at least four, prefer a direction in which the third site meets $A$ whenever one exists.

* Keep the rule on components touching $L_0$ that uses at most $2\zeta$ sites from $L_2$.
* In each designated path of remainder one whose owner survives, leave only the first site out and pack all subsequent sites in consecutive triples from the second. This preserves the full number of triples. The third site is a middle.
* In every other designated path, reserve both ends and pack consecutive triples starting at the second site. This loses at most $c+B$ triples in all. Only the $c$ defining paths and the $B$ designated zero-remainder paths require a loss.
* Elsewhere keep the full count. For each of the $c_2$ exceptional witnesses whose other assignment also has positive remainder, protect one of its two $L_1$ contacts on that other assignment from being a triple endpoint, as in Section 2 of Spokes. This component has no designated owner, so the choice is free.

Delete the exceptional witnesses in both projections and use the two unused ends of each defining path to add the corresponding spoke pair. No $L_2$ outside that path touches its exceptional witness. The earlier disjointness and simplicity arguments apply. Each such witness costs exactly two edges of $E$. At most $2c-c_2$ four-edge routes are lost on deletion, by protection on the other assignments. Thus for the changed projections $E',F'$,
$$
 |E(E')|=2h'-x,\qquad |E(F')|=2h'-y',\qquad 0\le y'\le y+B-c_2.
                                                                    \tag{3}
$$
These counts hold with the terminal choices specified next.

## A directed choice at the occupied sites

A two-edge route is *occupied* if its $L_2$ site occurs in the chosen cubic triples, including those subsequently lost. From $E'$ delete the following edges to form $E_*$. Let $U_*$ count the deletions.

1. Delete occupied edges from components touching $L_0$.
2. Delete occupied edges from the surviving designated paths of remainder one. This costs at most $j-c$ sites.
3. From each undesignated clean path of order three, delete just one of the two edges at its ends. No deletion is made at other undesignated clean paths.

The number of undesignated clean paths is at most $w+B$ by the extra-assignment count in Spokes. The second component of an exceptional witness, if a path, has two distinct $L_1$ contacts and therefore has order at least four. Thus at most $w-c+B$ of the undesignated clean paths have order three. This proves
$$
 U_*\le 2\zeta+j-c+w-c+B.                                    \tag{4}
$$

Orient $E_*$ toward later vertices in a degeneracy order. Each occupied edge still in $E_*$ belongs to an undesignated clean path. Its site is an end of an ordinary triple, because the site is itself a path end. **Choose the tail of the oriented edge as the high terminal of that triple at this site.** This is possible before defining $F'$ and does not affect (3). On other used $L_2$ sites choose a high neighbor in $R$ whenever available. If none is available and the site has its designated owner as a neighbor, choose that owner. Make the remaining choices arbitrarily.

Put $\delta=\sum_{v\in A}(3-d_{F'}(v))_+$. Then
$$
 \delta\le x+U_*+3y'.                                        \tag{5}
$$
Partition the members of $A$ with $F'$-degree below three into three independent sets of $E_*$. On deleting one such set in $F'$, every member of the set with two outgoing edges of $E_*$ can add a spoke pair using those edges. Indeed both forward neighbors survive, and each occupied site used for this purpose has just been vacated, since its four-edge route used the deleted tail as terminal or had already been lost. Distinct pairs have private interiors, and the spoke pairs previously added at exceptional vertices used only sites absent from $E'$. Applying the four-edge projection bound gives at most $y'$ units of degree deficit below three in this class, plus one unit for each member with fewer than two outgoing edges. Over the whole orientation there are at most $x+U_*$ such members, proving (5).

## Exterior charges

Let $Q$ be the owners in $A$ of affected paths of order two, and let $z=|Q|$. As in Spokes (7), $z\le y'$. In detail, delete these owners in $F'$ and add the spoke pairs via their own two unused sites when possible. Any blocked pair needs an exterior contact at a deleted neighbor, unused by $F'$, and these contacts are distinct. All $F'$ incidences at such owners are exterior, so their degree deficits below two pay for all blocked pairs.

For $f=|E(F'[A])|$ we claim
$$
 f\le x+2r+z+j-c.                                             \tag{6}
$$
Here is the detailed check for the changed terminal choices.

First reserve a distinct exterior contact for each $E'$ edge except edges internal to $R$ and affected end sites. For $F'[A]$ reserve one further exterior contact per edge, without collision. The choices can be made locally as follows.

* A new exceptional spoke pair has only exterior contacts at terminals and its sites are absent from $E'$.
* In a triple from a designated path or cycle, at most one terminal contact is internal. A used $L_2$ site on this path prefers $R$ and then the owner. If the site is used by an edge of $F'[A]$ then both its high neighbors are in $A$. When one is the owner the triple uses that one, leaving the exterior one for $E'$. If neither is the owner, one exterior contact is available for each use. Any needed exterior $L_1$ contact is separate from all $E'$ charges.
* At a triple in an undesignated component or an extra triple through $L_0$, both terminal contacts are exterior. If either site belongs to $L_1$, charge that site for $F'[A]$. If both are in $L_2$, at least one did **not** use the directed rule. For an ordinary clean path this can occur only at order three, where one edge was deleted from $E_*$. Elsewhere the directed rule never applies. At the site preferring $R$, both neighbors must lie in $A$ for this triple to give an $F'[A]$ edge. Its two exterior contacts suffice to charge both uses.

To count the affected sites, use the labels of [Flexible](Flexible.md) with just one change. At order four with both ends affected, take the label through the owner and both ends, and pay for the other end by one unit from $j-c$. This works because the owner survives. At order two use $Q$. At order three use either the whole triple as a separate label on $R$ or the spare exterior contact at the opposite $L_2$ site, which occurs in no initial packing triple. At larger orders and at order four with only one affected end use the same third-site charge or label as in Flexible. The third site remains a middle or unused. In particular, the labels at order five may still choose any one of the three pairs when both ends are affected and the center meets $R$. Thus at most $2r+z+j-c$ affected sites fail to supply a new exterior contact. There are at most $2r$ uncharged edges internal to $R$ and $2t$ exterior contacts in total. This gives
$$
 f+(2h'-x)-2r-(2r+z+j-c)\le2t,
$$
proving (6).

## Length eight and summation

Apply the length-eight labels of [SecondProjection](SecondProjection.md) at each member of $A$ with two or more neighbors in $R$ in $F'$. This part of that proof uses only the private realization of $F'$. It gives
$$
 3t-\delta\le 2f+t+2r.
$$
Using (3)–(6) and $z\le y'$ yields
$$
 h'\le 2r+f+\delta/2
 \le 4r+3x/2+j-c+U_*/2+5y'/2.
$$
Consequently
$$
 q\le a/2+2x+4r+3B+\zeta+5(y-c_2)/2+3(j-c)/2+(w+c)/2.          \tag{7}
$$

For explicit arithmetic, write $D$ for the right side of (7) minus $q$, $P=B+w+(x+3a)/2-r$ and $L=x+y+c-w-w_2$. All three are nonnegative. Expanding (1) gives
$$
\begin{aligned}
 52\Delta-28q
 &=28D+8P+10(j-c)+63L+25(w_1+c_2-c)\\
 &\quad +111x+12B+23y+16w_1+24\zeta+45c_2\ge0 .
\end{aligned}
$$
Since $52\Delta-28q=4(207n-110e)$ this proves the first coefficient.

The [flexible local projection result](../projection/FlexibleProjection.md) supplies $K=2\Delta-q-5a/2-5x\ge0$ in the same minimum, with the same $a,x$. It need not use the same terminal choices. We have
$$
\begin{aligned}
 41\Delta-23q
 &=20D+10P+45L+25(w_1+c_2-c)+3K\\
 &\quad +165x/2+10y+5j+15\zeta+25c_2\ge0 .
\end{aligned}
$$
This is $651n-346e\ge0$.

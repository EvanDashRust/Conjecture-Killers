# Flexible projections on both scales

**Written theorem.** Under unrestricted order minimality followed by edge minimality,
$$
 32n-17e\ \ge\ \tfrac12 a+\tfrac92 x+\zeta+B.
$$
In particular $e\le (32/17)n$. This is independent of the qualifying-core, bounded-degree limit and defect-minimum arguments. The graph arguments here are written proofs. They do not settle the cubic case.

## Inputs

Retain the notation of [Spokes](../incidence/Spokes.md), Sections 1–3. In particular $H'=A\sqcup R$, $h'=h-c$, $t=|A|=h'-r$, and $r=|R|$. The projections $E',F'$ have respectively $2h'-x$ and $2h'-y'$ edges, with physical lengths two and four. Deleting all $U$ edges of $E'$ whose two-edge routes use a site in an $F'$ interior gives $E_0$. We use
$$
\begin{aligned}
 q&=h+(a+x)/2,\qquad \Delta=9q-n,\\
 \Delta&=a/2+9x/2+3y-2w_2+2r+2B+j+\zeta,\\
 2w_2&\le x+2y,\qquad w_1+w_2-c\le x+y-w_2,\\
 U&\le 2(w_1+w_2+B)+2\zeta,\qquad y'\le y+j+B-c .
\end{aligned}                                                   \tag{1}
$$
Make the orientation choices of [Flexible](Flexible.md), which are allowed by Spokes. Write $Q$ for the owners in $A$ of the **affected** designated paths of order two together with those of order four affected at both ends. Thus $Q$ restricts the set called $S_2^+$ there to owners with at least one affected end. Write $z=|Q|$ and $f=|E(F'[A])|$. The same charge of Flexible uses only $Q$ in paying for affected ends. In particular
$$
 f\le x+2r+z.                                               \tag{2}
$$
Each member of $Q$ has two unused own end sites, both adjacent to it. At least one opposite high neighbor is in $R$. Each member has at most two exterior contacts, and every incident $F'$ edge uses a different such contact. These facts follow directly from the packing, since there are no triples on the designated path of such a member.

## Pay simultaneously for $Q$ and for low degrees

Define
$$
 \delta=\sum_{v\in A}(3-d_{F'}(v))_+,\qquad
 z_0=\sum_{v\in Q}(2-d_{F'}(v)).
$$
We prove
$$
 z\le y',\qquad \delta\le x+U+3y'-z.                       \tag{3}
$$

Delete $Q$ from $F'$ and add a spoke pair through the two unused own sites of each member wherever both opposite neighbors survive. Write $F''$ for this graph and $y''=2(h'-z)-|E(F'')|$. The added paths have private interiors, and the deleted centers lie outside the new terminal set. If $b_0$ pairs are blocked by this deletion, then $b_0\le z_0$. Indeed, for each blocked pair choose the site whose opposite neighbor is in $Q$. Each such contact at the opposite neighbor is exterior, unused by $F'$, and the sites are distinct. At most $2z-z_0$ edges were lost and $z-b_0$ gained. Thus
$$
 0\le y''\le y'-z-z_0+b_0,
$$
giving the first assertion of (3).

Delete $Q$ also from $E_0$ to give $E_1$. At a member of $Q$, aside from its two own edges there are at most $2-d_{F'}(v)$ edges in $E_0$, by disjointness of the sites from $F'$. At least $b_0$ edges internal to $Q$ occur in $E_0$, namely the distinct edges at the blocked sites. Thus the deficit of $E_1$ below twice its order is at most $x+U+z_0-b_0$. All $E_1$ sites still avoid the interiors of $F''$, since sites in new routes belonged to edges deleted from $E_0$.

Apply the three-color argument of Spokes (6) on $A\setminus Q$ with $E_1,F''$. For clarity, partition those vertices of $F''$-degree at most two in this set into three independent sets of $E_1$. On deleting any one such class in $F''$, add one spoke pair per class member of $E_1$-degree at least two. Its two surviving neighbors and the two private sites support the new route. Thus that class contributes at most $y''$ to the sum of deficits below degree three, plus the number of class members below degree two in $E_1$. Over all classes the latter number is at most the deficit of $E_1$ by deleting the vertices of degree below two. Consequently
$$
 \sum_{v\in A\setminus Q}(3-d_{F''}(v))_+
 \le x+U+z_0-b_0+3y'' .
$$

Each added pair has at least one terminal in $R$, by the restriction to affected paths. Therefore the sum of positive degree increases on $A\setminus Q$ from $F'$ to $F''$ is at most $z-b_0$. The members of $Q$ contribute $z+z_0$ to $\delta$. It follows that
$$
\begin{aligned}
 \delta&\le x+U+z_0-b_0+3(y'-z-z_0+b_0)+(z-b_0)+(z+z_0)\\
 &\le x+U+3y'-z.
\end{aligned}
$$

## Apply the binary count at length eight

Let $s_v$ be the number of $F'$ neighbors of $v\in A$ in $R$. We have
$$
 \sum_{v\in A}\min(2,(s_v-1)_+)\le 2r.                    \tag{4}
$$
Indeed, for each $v$ with two such neighbors take the corresponding two-element label, and for each $v$ with at least three take any three of them as a three-element label. Every pair in a label can be joined through $v$ using two $F'$ edges. This is a physical length-eight route with interior avoiding $R$. Different labels have disjoint interiors in all choices, since each crossing edge of $F'$ has just one end in $A$ and the routes of $F'$ were private. The argument in [Flexible](Flexible.md) applies unchanged with common length eight. In particular two parallel selections would give a physical cycle of length sixteen.

For each $v\in A$,
$$
 \min(3,d_{F'}(v))\le d_{F'[A]}(v)+1+\min(2,(s_v-1)_+).
$$
Sum and use (4) to get $3t-\delta\le2f+t+2r$. By (2) and (3),
$$
\begin{aligned}
 h'&\le 2r+f+\delta/2\\
   &\le 4r+3x/2+U/2+3y'/2+z/2\\
   &\le 4r+3x/2+U/2+2y'.
\end{aligned}
$$

## Arithmetic

Substituting (1) now gives
$$
\begin{aligned}
 q&\le a/2+2x+4r+3B+\zeta+2y+2j+w_1+w_2-c\\
  &\le a/2+3x+4r+3B+\zeta+3y+2j-w_2.
\end{aligned}
$$
Therefore
$$
 32n-17e=2\Delta-q
 \ge a/2+6x+3(y-w_2)+B+\zeta
 \ge a/2+9x/2+B+\zeta,
$$
as claimed. The length-four labels in (2) and the length-eight labels in (4) are counted separately. The proof requires no mixed-length cycle lift.

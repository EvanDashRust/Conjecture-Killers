# A comparison for 28/15 by reserving all two-edge interiors

**Conditional reduction, 27 December 2026 UTC.** Suppose a nonempty finite simple graph of minimum degree at least three and no simple cycle of power-of-two length exists. Take $G$ minimizing order $n$ first and size $e$ second. Write $h$ for the number of vertices of degree at least four, $a$ for the number of cubic vertices with no high neighbor, $x$ for the unused two-edge projection budget, and $\rho$ for the cycle rank of the cubic subgraph. The following argument gives
$$
                    28n-15e\ge a+x+\rho-2\Delta,                     \tag{1}
$$
plus further nonnegative terms in Section 6. Here $\Delta$ is an explicitly defined loss on **high-arity** centers. Thus (1) does not prove the proposed density bound in general. An earlier attempted proof omitted this loss, incorrectly treating a choice of one pair from a large star as having weight one less than its order. We spell out exactly the additional estimate that would suffice.

The four-edge packing used in the comparison avoids every two-edge interior. An important feature is to offer the head of every pendant piece, even one of remainder zero. No classification of local words is needed.

## 1. The two budgets used together

Call a vertex high if its degree is at least four. Write $H$ for the high set, independent by edge minimality. No cubic vertex has three high neighbors by order minimality. Write $L_j$ for cubic vertices with $j$ high neighbors. Thus $a=|L_0|$, $b=|L_2|$, $x=2h-b$. If $h=0$, the graph is connected and cubic, giving $a+x+\rho=n+n/2+1\le28n-15e$ directly. Assume $h>0$.

Use [WholeComponents, Section 1](../WholeComponents.md#1-a-uniform-projection-with-choices). On terminals in $H$ take labels of **two or three** distinct terminals each. A label has weight one less than its size. Every pair on a label must be joinable by a simple path of one common dyadic length for the entire projection. Internal regions of different labels are disjoint and avoid all terminals, but alternatives on one label may overlap. Total weight is at most twice the terminal count, with a saving of two on nonempty terminal sets. This follows from binary parity on each label and a quadratic incidence test at each terminal except one. It applies since $4h\le2(n-h)$.

Each site in $L_2$ supplies a two-edge path on its two high neighbors. Their graph $E$ is simple, since a repeated pair gives a square. A simple dyadic cycle lifts to one of twice its length on distinct interior sites. Thus $E$ is 2-degenerate by unrestricted order minimality. In particular $x\ge0$, and greedy reverse deletion gives a proper three-coloring.

**Joint comparison.** Suppose on $h'$ high terminals there is a subgraph $E'$ of $E$ with $b'$ edges, and a four-edge family of weight $W'$ whose interiors also avoid every interior of these $b'$ edges. Write $d_2(v)$ for the degree in $E'$, $d_4(v)$ for the number of incident four-edge labels. Put
$$
 \Delta=\sum_v(d_2(v)-3)_+,\quad
 Z=|\{v:d_2(v)=0\}|,\quad
 T=\#\{\text{three-terminal four-edge labels}\}.
$$
Then
$$
                    W'\le 5h'-2b'+\Delta-Z-T.                       \tag{2}
$$
Color $E'$ properly with three colors. For each color class $I$ delete its vertices from the four-edge terminal set, restricting each label and discarding it below size two. At most $\sum_{v\in I}d_4(v)$ is lost. For each $v\in I$ add a label on up to three of its neighbors in $E'$ when it has at least two. All these neighbors survive. A passage between any two uses their private two-edge paths through $v$, giving length four. The centers are no longer terminals. Distinct centers have disjoint interiors by independence of $I$. The old four-edge family avoids the needed sites. Thus
$$
 W'-\sum_{v\in I}d_4(v)+\sum_{v\in I}\min(2,(d_2(v)-1)_+)
                               \le 2(h'-|I|).
$$
Sum this over the three colors. Since $\sum d_4=2W'-T$ and the total truncated contribution is $2b'-h'+Z-\Delta$, we get (2).

The desired strengthening is a replacement of $\Delta$ by a smaller quantity, ideally zero, on the specific two projections below. It does **not** follow just from the binary argument. At four ports an even selection could use all four, and routing two independent pairs through the same center does not preserve simplicity. This is a substantive obstacle since always $\Delta\ge 2b'-3h'$.

## 2. Components, assignments and remainders

Let $p$ count components of $G-H$. Deleting a component preserves all other cubic degrees. By minimality assign it to a high vertex having at most two contacts outside that component. Each owner is assigned one or two components, since a degree-$d$ witness uses at least $d-2$ contacts in each. A double owner has degree four, exactly two contacts in each assigned component and none elsewhere. A group consists of all components assigned to one owner. Write $w$ for the number of doubles, $t$ for the number of unassigned or free high vertices, and
$$
                     z=t-w=h-p,\qquad q=2n-e.
$$
Allow $z$ to have either sign. Degree counting gives
$$
         b=a+2p-2\rho,\qquad 2z=a+x-2\rho,\qquad q=h+z+\rho.         \tag{3}
$$

Call members of $L_0$ zeros, the remaining cubic vertices sites. A cubic component is clean if all its vertices are sites and mixed otherwise. A piece is a path or cycle induced as a connected component on the sites. In a clean component the piece is the entire component. A clean path has two $L_2$ ends and a clean cycle has only $L_1$ sites. In a mixed component each piece is a path, possibly a singleton. A pendant piece has one link to a zero and an $L_2$ end. An internal piece has two links to zeros and no $L_2$ end.

Write each piece order as $3k_s+r_s$ with $0\le r_s\le2$. Let $K$ sum the $k_s$.

* $M$ counts mixed components, $L$ counts clean components of remainder zero, $N$ counts clean components of positive remainder, and $R$ counts clean components of remainder two. Thus $p=M+L+N$ and the sum of clean remainders is $N+R$.
* In mixed components assign one end of every positive-remainder piece to a neighboring zero. Let $u$ count assignments beyond the first, summed over zeros. Let $O$ count zeros getting no assignment and $P_1$ count mixed pieces of remainder one. Put $k=u+P_1+2O$. Let $I_2$ count internal pieces of remainder two.

There are $a-O+u$ mixed positive pieces. Their remainders sum to $2(a-O+u)-P_1$. As in WholeComponents pack $k_s$ disjoint consecutive triples in each piece, reserving the assigned end when applicable. A triple gives a four-edge pair on high neighbors of its two ends. At a zero receiving $j\ge2$ assignments take a label on high neighbors of the $j$ offered sites. Any pair can pass through the two sites and zero between them. Coincident terminals give a square, so all terminals within a label are distinct. Define
$$
                     P=K+u,\qquad y=2h-P.
$$
Thus $y\ge0$ and the site count gives $n=7h+3a+N+R-k-3y$. Using (3),
$$
       28n-15e=15q-2n=4z+3\rho+6x+6y+2k+M+L-N-2R .               \tag{4}
$$

## 3. Four-edge labels using no site of $L_2$

Construct a second family of weight $W$ on all high vertices.

On each clean path use only the interior sites. Relative to its $k_s$ triples the loss is one at remainder zero or one, zero at remainder two. This includes paths of order two. On a clean cycle keep all $k_s$. In any clean component of remainder zero we can keep one prescribed $L_1$ site from being a triple end. On a cycle rotate to put it in the middle. On the interior of a path the order is $3(k_s-1)+1$. Number these sites from one. If the prescribed index is one modulo three, leave that site unused, tiling on both sides. Otherwise leave the first or last site unused to put it in a middle.

For a mixed component make the following offers to zeros.

* On internal pieces take all $k_s$ triples. Keep the original offer when positive. On internal pieces of remainder two also offer the **other** end. Both ends can be reserved.
* On pendant pieces of remainder two take all $k_s$ triples reserving both ends, and offer the end by the zero.
* On pendant pieces of remainder zero, or of remainder one and order at least four, take $k_s-1$ triples strictly between the ends. Offer the end by the zero **even for remainder zero**.
* A singleton pendant piece supplies nothing.

Let $p_0,p_1$ count pendant pieces of remainders zero and one, and $s_1$ singleton pendant pieces. The loss in mixed triples is $p_0+p_1-s_1$. The total offers number $a-O+u+I_2+p_0-s_1$. At zeros their label weight is at least this number minus $a$. Even if two offers come from the same internal piece they have distinct sites. A repeated high neighbor on one label would give a square. The $p_0$ loss cancels, giving
$$
                       W\ge P-(N-R+L)-P_1-O+I_2 .                 \tag{5}
$$
No $L_2$ site occurs in this packing.

### Extra deletions at doubles

For a double owner $v$ write $b_v$ for its number of contacts in $L_2$, and $d_W(v)$ for its label incidence count in this packing. Select the following doubles.

* Select every double with $b_v=0$.
* Also select doubles with $b_v=1$ or $2$ when both components are clean, just one has positive remainder and the other contains an $L_1$ contact of the owner.

Let $J$ be the number selected. For the second row use the protection described above on the remainder-zero component. Thus $d_W(v)\le 3-b_v$ on that row, and $d_W(v)\le4$ on the first. The choices concern distinct components and preserve (5).

Delete all selected owners from both projections. No $L_2$ edge can join two double owners since all their contacts are in their own groups. Thus $b'=b-\sum_{\rm sel} b_v$ and $h'=h-J$. For each selected owner with two former $E$-neighbors add a four-edge pair on them through its deleted center and the two $L_2$ sites. These sites are unused by $W$ and by the surviving two-edge subgraph. All new and surviving four-edge labels have private interiors disjoint from the surviving two-edge interiors. Therefore the resulting weight $W'$ satisfies
$$
       W-\sum_{\rm sel}d_W(v)+\sum_{\rm sel}(b_v-1)_+\le W'.
$$
Use the actual numerical difference $D=W'-5h'+2b'$, which can have either sign. Formula (2) proves $D\le\Delta-Z-T$ for these families. Each selected owner saves at least one since $5-2b_v-d_W(v)+(b_v-1)_+\ge1$. Thus $W\le h+2x-J+D$. With (5) and $p=h-z=M+L+N$ we obtain
$$
           \boxed{ R+M+z+J+I_2\le 2x+y+P_1+O+D. }                 \tag{6}
$$

## 4. Free terminals and the cost of a positive clean remainder

Use the original assignment independently of Section 3. Write subscript $i$ for the contribution of a group to any additive count and omit it locally. A site is marked if it meets a free vertex or its owner. Let $X$ count unmarked sites in a group, and $d$ count sites meeting both its owner and a free vertex, capped at two. Such dual sites belong to $L_2$.

The global inequality
$$
                    U=x+\sum_i(d_i-X_i)-2w\ge0                   \tag{7}
$$
is [WholeComponents (6)](../WholeComponents.md#4-projections-on-the-free-vertices). Indeed at most $2(h-t-w)$ contacts go to owners of other groups. If $S$ counts sites, $d'_i$ counts uncapped duals and $b_F$ counts sites meeting two free vertices, then
$$
       S+b\le S+\sum_i(d'_i-X_i)+b_F+2(h-t-w).
$$
Project the $b_F$ sites and the duals of owners with $d'_i>2$ at length two on the free vertices and just those owners. This gives $b_F+\sum_i(d'_i-2)_+\le2t$, proving (7).

For group $i$ let $f_i,g_i$ be the largest net weights of private-label families on free terminals at lengths four and eight respectively, using only the group's cubic vertices and possibly its own owner internally. Allow promoting the owner to a terminal at cost two in either projection. The two choices are independent. Different groups have disjoint internal regions. Thus
$$
                        F=2t-\sum_i f_i\ge0,\qquad
                        B=2t-\sum_i g_i\ge0 .
$$
Define
$$
                   C_i=2-P_i+X_i+f_i+g_i-d_i .
$$
The following facts will be used.
$$
 C_i\ge0,\qquad d_i=0\Longrightarrow C_i\ge1,\qquad
 d_i=2\Longrightarrow f_i\ge1.                                    \tag{8}
$$
Also, if an order at least three clean positive-remainder component contains a dual, then $C_i+f_i\ge1$.

To check these facts, take a packing realizing the base weight $P_i$ in Section 2 and discard unmarked outer sites from labels, losing at most $X_i$ in weight. Call the surviving weight $m$. An outer site meeting the owner and no free terminal is owner-only. A label has at most one outer site meeting the owner, by square avoidance. If $\ell$ labels use an owner-only site, we have $f_i\ge m-\ell$ by restricting to free terminals, and $f_i\ge m-2$ by promoting the owner. Also $g_i\ge\min(2,\ell-1)$ by taking one four-edge leg from the owner to a free terminal on each of up to three such labels. The legs have disjoint cubic interiors. Any two concatenate through the owner to give a length-eight route and their outer terminals must be distinct by octagon avoidance. Thus $f_i+g_i\ge m-1$.

If a dual occurs on a surviving label, its leg may also be used as one of the up to three in the eight-edge argument, without subtracting anything further at length four. Thus $f_i+g_i\ge m$. With two duals and neither used on a surviving label, add the path through them and their owner at length four to the free-terminal restriction, since dual sites cannot be internal middle sites of the base labels. This gives $f_i\ge m-\ell+1$ independently of $f_i\ge m-2$, and again $f_i+g_i\ge m$. Two duals always give $f_i\ge1$ by this route alone. This proves (8).

For the further assertion it suffices to treat $d_i=1$. In the indicated clean component, any unmarked site can be protected from being a triple end in a full packing. For path order one modulo three use the argument in Section 3 and for order two modulo three set the last site aside first. Thus if there is an unmarked site there, $m\ge P_i-X_i+1$ and $C_i\ge1$. Otherwise start the packing with the triple at the dual end. Its other end cannot meet the owner by square avoidance, so it meets a free vertex, giving $f_i\ge1$.

Summing the definitions gives
$$
                \sum_i(C_i+f_i)=4z+2w+x+y-U-2F-B .               \tag{9}
$$

## 5. Only the elementary double charges are needed

At a double owner $v$ let $\alpha_v$ count clean positive-remainder components having an $L_1$ contact to the owner. Put $\sigma_v=1$ if $b_v=2$ and both of those contacts lie on one clean path of remainder two, zero otherwise. Use
$$
             \delta_{x,v}=(2-b_v)_+,\qquad
             \delta_{y,v}=(b_v+\alpha_v-2)_++\sigma_v .
$$
Take both charges zero at singles. Write $J_i$ for the indicator of Section 3's additional deletion. As in [WholeComponents (4)](../WholeComponents.md#what-double-owners-cost),
$$
          E_x=x-\sum_i\delta_{x,i}\ge0,\qquad
          E_y=y-\sum_i\delta_{y,i}\ge0.                            \tag{10}
$$
For clarity the two-edge bound deletes doubles with $b_v<2$. For the four-edge bound in Section 2 choose high neighbors outside the doubles on $L_2$ outer sites. At each component counted by $\alpha_v$ protect one $L_1$ owner contact from being a triple end, so deleting $v$ loses at most $4-b_v-\alpha_v$. At $\sigma_v=1$ reserve both ends of that path and add their route through the deleted owner. Delete the doubles with positive four-edge charge in this way, giving (10). These are separate tests from the additional deletions used to obtain (6).

We claim that for **each** group
$$
        2w_i+N_i-C_i-f_i
             \le L_i+3M_i+\delta_{x,i}+3\delta_{y,i}+2J_i.      \tag{11}
$$
Here $w_i$ indicates a double and $L_i$ in (11) counts clean components of remainder zero. Check as follows.

* At a single only $N_i=1$ needs attention. If the component has at least three sites, (8) and its further assertion give $C_i+f_i\ge1$, whether or not it contains a dual. At order two $P_i=0$, so either $d_i\le1$ gives $C_i\ge1$ or two duals give $f_i\ge1$.
* A double containing any mixed component satisfies $2+N_i\le3M_i$. At a double with both components clean and $N_i=0$, use $L_i=2$.
* At a clean double with $N_i=1$, $L_i=1$, so two further units suffice. If $b_v=0$ or $\delta_{y,i}>0$ the charges suffice. Otherwise $b_v=1,2$. The remainder-zero component must contain an $L_1$ contact. Indeed if not it would use both $L_2$ contacts, leaving both contacts on the positive component in $L_1$ and making $\delta_{y,i}>0$. Thus $J_i=1$.
* At a clean double with $N_i=2$, four units suffice. If $b_v=0$ use $\delta_{x,i}=2$ and $J_i=1$. At $b_v=1$ both components count toward $\alpha_v$, giving $\delta_{x,i}=1$ and $\delta_{y,i}\ge1$. At $b_v=3,4$ we have $\delta_{y,i}\ge2$. At $b_v=2$ on different components both count toward $\alpha_v$, also giving $\delta_{y,i}\ge2$. If both contacts are on the same component we have $\delta_{y,i}\ge1$, increased to two at remainder two on that component. At remainder one it has order at least four and contains both $L_2$ contacts. If $d_i=0$ use $C_i\ge1$, and otherwise the further assertion of (8) applies there, giving $C_i+f_i\ge1$ as needed.

## 6. Summation and open term

Let $A$ be the sum of the nonnegative right minus left differences in (11). Use (6) to bound $2R$ in (4) and use (9) to replace $N$ by $\sum(C_i+f_i)+\sum(N_i-C_i-f_i)$. After cancellation,
$$
\begin{aligned}
 28n-15e+2D
 &\ge 2z+3\rho+x+3y+2u+2O+2I_2+U+2F+B\\
 &\qquad +3M+L+2J-\sum_i(2w_i+N_i-C_i-f_i)\\
 &= a+x+\rho+E_x+3E_y+2u+2O+2I_2+U+2F+B+A .
\end{aligned}
$$
The last step uses (11), (10) and $2z=a+x-2\rho$. All terms on the right are nonnegative. This proves (1) with $\Delta$ evaluated on the reduced $E'$ from Section 3, since $D\le\Delta-Z-T$.

Thus a bound of zero for $D$ would suffice, and a small positive one would also be useful. The observed obstacle is large two-edge degrees. Reusing all neighbors at a center of degree at least four cannot be justified just by a binary even-parity test. No unconditional improvement over [ShortDeficits](ShortDeficits.md) is claimed here.

# Counting unmarked sites with the zero layer

**Written theorem with a finite inductive certificate, 27 December 2026.** Suppose that a nonempty finite simple graph of minimum degree at least three with no simple cycle of power-of-two length exists. Among all such graphs minimize the order $n$ and then the size $e$. Then
$$
 \boxed{273n-146e\ge33\rho+268\varepsilon+3,\qquad e/n\le273/146.}
$$
Here $\rho$ is the cycle rank of the cubic subgraph and $\varepsilon$ indicates the presence of a free high vertex in the assignment below. This bound leaves cubic graphs possible. The argument includes [the finite local check in EndpointExposure](EndpointExposure.md) and a [new finite certificate](check_virtual.cpp). The latter establishes a packing inequality on trees of **arbitrary** order.

The key change is to put all the unmarked sites in the same count as the cubic vertices having no high neighbors. At both sorts of vertex a packet may have a center, but it cannot have an end. We optimize four-edge and eight-edge routes on the same tree, while keeping their projection budgets separate. The last exceptional configuration uses an additional terminal in the two-edge projection.

## 1. Inputs and accounting

Use [WholeComponents](../WholeComponents.md), [StrictGap](../StrictGap.md), [EndpointExposure](EndpointExposure.md) and the simultaneous packing argument in [ZeroChains, Section 2](../review/ZeroChains.md#2-the-marked-packing-with-additional-direct-routes). We recall the notation. Assume $h>0$ high vertices, those of degree at least four. The cubic case follows directly from $e=3n/2$ and $\rho\le3n/2$. High vertices form an independent set $H$. Each cubic vertex has $j=0,1,2$ neighbors in $H$ and belongs to $L_j$. Write $a=|L_0|$, $b=|L_2|$, $x=2h-b$, $q=2n-e$, $\Lambda=8q-n$.

Each component on the cubic vertices has an owner, a high vertex with at most two neighbors outside it. For each owner the union of its assigned components forms one group. A double owner has two assigned components with exactly two contacts in each and no others. Let $w$ count the doubles, $t$ count free high vertices (those without groups) and $\varepsilon=\mathbf1_{t>0}$. Then
$$
 2t=a+x+2w-2\rho .
$$

In a group suppress subscripts on local quantities. Write $w=1$ for a double and zero otherwise. For a double, let $b_v$ count its owner's contacts in $L_2$, and use the charge $\delta$ of [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost). Put $\delta_x=(2-b_v)_+$. For a single take both charges zero. Always $0\le\delta_x\le\delta\le2$. The proof there gives the separate inequalities
$$
 x\ge\sum\delta_x+2\varepsilon,\qquad
 y\ge\sum(\delta-\delta_x)+2\varepsilon. \tag{1}
$$

A component avoiding $L_0$ is clean, one meeting it is mixed. Sites are vertices of $L_1\cup L_2$. The components induced on the sites are pieces. Let $K$ sum their orders divided by three, each rounded down. Let $r$ sum the remainders on clean components, so $r\le1+2\delta$ for a double. For each positive-remainder piece in a mixed component assign a reserved end to a neighboring zero in $L_0$, maximizing $u=k'$ as in ZeroChains. This counts the extra assigned ends beyond the first at each zero. Put $L=P_1+2C_0$ with $P_1$ the number of remainder-one pieces in mixed components and $C_0$ the number of zeros receiving no assignment. The number of sites is
$$
 S=3K+2a+2u+r-L.
$$
A site is marked if it sees a free high vertex or the owner. Let $X$ count unmarked sites and $d$ count dual sites (seeing both sorts of high vertex), capped at two.

Use $M$ for the maximum weight of marked packets and $f$ for the four-edge budget of StrictGap. The eight-edge budget $g$ allows any family of two- and three-terminal labels on free vertices using the group's cubic vertices and possibly the owner internally, with interiors disjoint across labels as in ZeroChains. Use
$$
 H_i=K+u-X-f-g+d,\qquad C=2-H_i,\qquad D=1+C+2\delta-r.
$$
Both $C,D$ are nonnegative. The symbol $H_i$ is a local number, distinct from the high set $H$. We use $N=M-K+X\le C+u$. With global sums understood, put
$$
 y=2h-\sum(K+u),\quad E=x+y-\sum\delta,\quad
 U=x+\sum(d-X-2w),\quad F=2t-\sum f,\quad B=2t-\sum g.
$$
Then $E\ge4\varepsilon$, $U,F,B\ge2\varepsilon$. Define locally
$$
 T=50C+26+6d+(14+64\delta)w-38r+38(u+L)-5a-6X .
$$
Using the two exact identities of EndpointExposure, equation (1), and eliminating $t$ gives
$$
 2(273n-146e)=2(19\Lambda-6q)
 =x+74\rho+64E+44U+50F+50B+\sum T. \tag{2}
$$
Our local goal is $T\ge 2\delta_x$, allowing a loss of $8\rho$ using the group's own cycle rank, and a loss of three in one case with a single zero. That zero will be isolated in the graph induced by $L_0$.

## 2. A tree packing

On any cubic component in the group, write $P=S-X$ for the count of marked vertices and $A=a+X$ for the others, called blank. Color each marked vertex free if it sees a free high vertex, and owner-only otherwise. Dual vertices are colored free. In any spanning tree all marked vertices have degree at most two. Two owner-only vertices at tree distance two or six would give a physical square or octagon via the owner, so are forbidden.

Pack vertex-disjoint objects on the tree with these weights.

* A three-vertex path with both ends marked has weight one.
* A star with a blank center and three marked neighbors has weight two.
* A seven-vertex path with both ends free has weight one.

Let $W$ be the maximum total weight. A three-vertex path is an ordinary marked packet, including when centered at a zero. A star center has degree three within the cubic component and so is an actual zero. A seven-vertex path yields a direct eight-edge route between free high vertices. Equal free contacts at its two ends would give an octagon. This construction also works with a packing on just part of a component.

In one group use such a packing, with any further marked packets disjoint from it, and write $W$ for its whole weight. Then
$$
 f+g\ge W-\ell,\qquad
 \ell=\begin{cases}0&d=2,\\1&d=0,1.\end{cases} \tag{3}
$$
In fact, if the ordinary packets and stars have weight $m$, and $Z$ direct paths are present, write $p$ for the number of these packets and stars able to supply a leg via the owner. A leg is a four-edge route between that owner and a free high vertex. At most one outer site in a packet sees the owner, by square avoidance. With $p\ge3$ use $f\ge m-2$ and join any three legs through the owner as one three-terminal eight-edge label, giving $g\ge Z+2$. Otherwise $g\ge Z+(p-1)_+$ and removing owner ends gives $f\ge m-p$. With two dual sites this last bound improves by one using their four-edge route through the owner. The dual sites are free for that route because neither can be a middle site. It also improves by one if one leg packet can be retained with all free ends. This proves (3) and allows $\ell=0$ at $d=1$ in this latter case. All disjointness in this argument concerns a single common physical length at a time.

Define the packing score
$$
 R=50P-82A-3a-150W .
$$
The score is additive for separate component packings. The formula for $S$ gives $3C=6-3d-P+2A-u+r-L+3(f+g)$, so
$$
 3T\ \ge\ 378-132d-150\ell+(42+192\delta)w-64r+64(u+L)-R. \tag{4}
$$
The first three terms on the right sum to $228,96,114$ at $d=0,1,2$, respectively, using (3).

**Tree lemma.** For a mixed component there exists a packing with $R\le96$. If at most two vertices are colored owner-only, there exists one with $R\le66$, improved to $R\le28$ when $A\ge5$.

### Finite inductive certificate for the tree lemma

Root a spanning tree at a leaf. It suffices to prove the score bounds with the bonus subtraction $-3a$ replaced by $-3$ times the number of vertices with two children. Each such vertex has degree three in the tree, hence belongs to $L_0$. A marked vertex can have just one child at most. A mixed component always has at least one blank vertex.

The [certificate](check_virtual.cpp) proves the bounds by induction on rooted trees, with a finite state recorded at each root. Here are the state and the complete recurrence. The state of an absent child is empty, with score zero.

1. Record whether the root is marked. Record the gain of the maximum packing weight over the sum of its children's maximum weights. It is zero or one.
2. For each color record a subset of $\{0,1,\ldots,5\}$, the distances to exposed marks of that color. A mark is exposed when some maximum packing of this subtree leaves its entire path from the root unused. Different distances may have different maximizing packings.
3. Record whether a marked parent could complete a star centered at this root for a net gain of one over this subtree's optimum.
4. In the unrestricted run, record the blank count capped at one. In the restricted run, record it capped at five, and record the exact owner-only count, rejecting counts above two.

Combine up to two child states. Reject an owner-only pair at distance two or six detected via exposed marks across the two children, or at the root and in one child. This discards no admissible tree. It is unnecessary to detect every inadmissible tree. For marks across children, distances in the children sum to zero or four for these tests. For a root and a mark below it, the distance in the child is one or five.

The gain is one if and only if at least one of the following tests succeeds.

* There is an exposed pair at distance two, with both marks in different children or one at the root.
* There is an exposed free pair at distance six in the same sense.
* The root is marked and a child offers the star completion in step 3.

The first two tests use exactly the distance calculations just given. A root of the required color is always available for this test before choosing a new packet. A path packet using the root can increase the value only if each child retains its optimum. Distinct children can realize their exposed paths independently. A star using the root has to be centered at a child because the root has at most two children. Its two other ends already give an ordinary three-vertex path there. Thus this star gains at most one over the child optimum. Every packing uses at most one object containing the root, proving the gain rule.

If the gain is positive, nothing is exposed. Otherwise shift the two child distance sets up by one, dropping entries above five, and include distance zero for the root's color when marked. Finally the star completion flag is true exactly when the root is blank with two marked children and the sum of its gain and their two gains is one. Indeed this sum is the cost of leaving the root and both child roots unused, since with those three vertices unused the grandchildren's optimal packings are independent. The cost is at least one by the available three-vertex path.

To bound the modified score at a parent, add the child bounds, add $50$ for a marked vertex or $-82$ for a blank, subtract $150$ times the gain and subtract three for two children. The program starts with the absent child and adds states or raises bounds until stable. It then checks every transition on the final table, including all leaf transitions and both possible marked colors. Missing states and failed bounds are errors. The final check is a finite induction certificate. The algorithm need not assume any height bound for the trees. The [recorded output](check_virtual.txt) gives

|Run|States excluding absence|Accepted transitions|Maximum modified score by capped blank count starting at zero|
|---|---:|---:|---|
|Unrestricted|986|282984|100, 96|
|At most two owner-only marks|2152|534285|100, 18, 36, 51, 66, 28|

This proves the tree lemma. In particular, the bound for a double owner applies separately on each assigned mixed component, where at most two vertices can see that owner.

## 3. Paying for the groups

### All components clean

Here $a=u=L=0$. Apply [EndpointExposure, equation (2)](EndpointExposure.md#1-keeping-the-differences-in-the-counts) in the form
$$
 2(H_i-1)+(2\delta-4)w+X-d\le4D .
$$
Since $T=38D-6[2(H_i-1)+(2\delta-4)w+X-d]-10w$, we have $T\ge14D-10w$. This suffices unless $w=1,D=0$, since $2\delta_x\le4$.

In that last case $C=0$, $r=1+2\delta$, $\delta=0$ or $1$, and $N=0$. Each positive-remainder piece is fully marked by the protected-site improvement. The two contacts on a clean path of remainder one are the owner's only $L_2$ contacts. For $\delta=0$ this is the zero-charge classification in WholeComponents. For $\delta=1,r=3$, both components have positive remainder. In the charge formula, $b_v=0,1,3,4$ all give charge at least two. At $b_v=2$ the contacts must be on one component to avoid two protected contacts on different pieces, and it cannot have remainder two because that incurs the spoke charge. Thus $\delta_x=0$.

Also $d=2$. Indeed $d=0$ gives $H_i\le1$ by StrictGap. At $d=1$ start the ordinary packing of the fully marked remainder-one path at its dual end. Its first triple has both ends free by square avoidance and can also be a leg. The other piece supplies at least its base weight minus its unmarked count. Then (3) with $\ell=0$ would give $H_i\le1$. This proves $d=2$. For $\delta=1$ we have $X=0$, and for $\delta=0$ the other piece has remainder zero and $X\le2$ by EndpointExposure equation (4) and $N=0$. Substitution gives $T\ge2$.

### Mixed groups

A single mixed component has $w=r=0$ and $R\le96$, sufficient by (4). Two mixed components give $R\le132$, while the first four terms of (4) sum to at least $138+192\delta$. This also pays $2\delta_x$ in $T$.

Suppose now there is one mixed and one clean component. On the clean component take a maximum ordinary marked packing $M_c$ and write $n_c=M_c-K_c+X_c$. By EndpointExposure equation (4),
$$
 R_c=50r+18X_c-150n_c\le36+32r-96n_c.
$$
Positive remainder and $n_c=0$ force $X_c=0$. Hence $R_c$ is at most $36,50,100$ for $r=0,1,2$, respectively. Use $R_m\le66$ on the mixed component. Equation (4) gives $T\ge2\delta_x$ if $r=0$ or $\delta\ge1$.

Otherwise $\delta=0$, $r=1$. As above the clean path has the owner's two $L_2$ contacts at its ends. If $n_c>0$, then $R_c\le-28$, enough. So the path is fully marked. At $d=0$ equation (4) suffices. At $d=1$ start its ordinary packing at the dual end, allowing $\ell=0$ by (3), again enough. Therefore assume $d=2$. Now
$$
 3T\ge42+64(u+L)-R_m .
$$
This suffices if $u+L>0$ or $A_m\ge5$. Even in the other cases $T\ge-8$ by $R_m\le66$, enough if the group has positive cycle rank.

We may now take $u=L=\rho=0$, $A=a+X\le4$, locally. Then $T=50C+14-5a-6X$, so $C>0$ suffices. Assume $C=0$. The next argument proves $T\ge0$, with a possible loss of three when $a=1$.

### The remaining pair

The mixed component is a tree. Every actual zero has exactly one assigned remainder-two piece. Such a piece must be pendant. An internal piece between distinct zeros could be reassigned to increase $u$, and a return to the same zero would give a cycle. There is also no internal remainder-zero piece. If present, expose both ends by dropping one ordinary triple on it, and use the two assigned ends already reserved at its incident zeros for two extra packets. Losses from unmarked sites cost at most $X$. This would give $N\ge1$, contrary to $N\le C+u=0$.

The direct zero graph is therefore a path, possibly a singleton. Each zero has a fully marked pendant arm of order two modulo three. The two remaining pendant pieces have order zero modulo three, one at each path extreme, both at the singleton when applicable. In either of these two pieces only the first site next to its zero can be unmarked. To see this, if the first site is marked, expose it and protect any unmarked site farther out in the remaining $3(k-1)+2$ positions. At least $k-X_P$ marked triples remain for that piece, where $X_P$ counts its unmarked sites. Join the exposed mark and the reserved arm end through the zero for an extra packet, contradicting $N=0$. If the first site is unmarked and another is too, omit the first and protect the other in the remaining positions, again gaining one. Consequently $X\le2$.

Temporarily extend the zero path at each end whose additional pendant piece begins with an unmarked site, taking that site as one more path vertex. The resulting path has $A=a+X$ vertices. Each has an arm with at least two marked sites. At an added vertex these are the next two sites of its original pendant piece. On the mixed component omit the first two sites of every arm in this extended description and pack the remaining consecutive triples, also packing any untouched remainder-zero pendant completely. This gives weight $K_m-X$, with all extended path vertices and all reserved arm sites unused. The fully marked clean path supplies $K_c$ triples with both ends free, the first of them also a leg, by starting at a dual end.

Write $y_j$ for the second reserved site at position $j$ on the extended path. The sites $y_j,y_{j+2}$ have a simple six-edge path on unused vertices. They cannot both have free contacts, by (3) with $\ell=0$, since that extra direct route would give $C\ge1$. Thus one must see the owner. It is in $L_1$, since both owner contacts in $L_2$ were in the clean component. Its arm continues for at least three more sites, and the triple outward from $y_j$ (or $y_{j+2}$) is a leg by square avoidance and full marking. For $A=4$ both pairs $(y_1,y_3)$ and $(y_2,y_4)$ need an owner site. This consumes both mixed contacts outside the packed triples. Thus $f\ge K-X$ and joining an outward leg with the clean leg gives $g\ge1$, a contradiction.

For $A=3$ one of $y_1,y_3$ meets the owner. At least one packed mixed triple must use the other owner contact, or we have the same contradiction. That triple is a leg. It must be on the **same** arm as the outward leg, since if disjoint the two legs together with the clean leg give $g\ge2$ while $f\ge K-X-1$. Hence both owner contacts are on that one arm.

If $a=3$, take the second sites of the two remaining pendant pieces. Their physical distance via the three zeros is six. Both have free contacts and the route avoids the arm carrying the two owner contacts. If $a=2$, orient the extended path with the added vertex at position one. There is an untouched extra pendant at position three. When $y_3$ meets the owner, join $y_1$ to the second site on this extra pendant. When $y_1$ meets the owner, join $y_2$ to the third site on that pendant. Each pair again has free contacts and distance six. In each construction this direct eight-edge route avoids the packed mixed leg, so that leg and the clean leg still give another label through the owner. This forces $g\ge2$, again a contradiction. The direct route may intersect ordinary free packets in the four-edge projection, which is independent.

If $A\le2$ then $5a+6X\le12$. The only remaining possibility with negative $T$ is $A=3$, $a=1$, $X=2$, giving $T=-3$. Its unique zero is isolated in $G[L_0]$, as required.

## 4. The two-edge compensation and the sum

For any subset $J\subseteq L_0$, take the terminals $H\cup J$ and use each remaining cubic vertex with two or three terminal neighbors as a separate length-two label. The original weight was $b$. Each edge from $J$ to a remaining cubic vertex adds one unit, except the first such edge into each distinct zero outside $J$. The total weight is
$$
 b+3|J|-2e(J)-|N(J)\cap(L_0\setminus J)|.
$$
The flexible projection theorem gives at most $2(h+|J|-1)$. This application does not require an extra size hypothesis. If the bound fails on a terminal set of size $s$, at least $s$ labels would be needed, since each label has weight at most two. Their private interiors require at least $s$ vertices outside the terminal set, sufficient for the wedge comparison. This argument and the exact count are proved in Lean in [RouteUniform](../Lean/Eastern/RouteUniform.lean) and [LayerZero](../Lean/Eastern/LayerZero.lean).

Choose $J$ to contain the isolated zeros from all the exceptional groups, and write $j=|J|$. Thus $x\ge j+2$. Summing the local results gives
$$
 \sum T\ge 2\sum\delta_x-8\rho-3j .
$$
By (1), $x\le E+\sum\delta_x$. Substitute into (2):
$$
 2(273n-146e)\ge 66\rho+62E+44U+50F+50B+3(x-j)
 \ge 66\rho+536\varepsilon+6 .
$$
This proves the theorem.

## Reproduction

From this directory, with the Lean toolchain on the path, run

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic check_virtual.cpp -o /tmp/check_virtual
/tmp/check_virtual | diff -u check_virtual.txt -
python3 -B check_tight.py | diff -u check_tight.txt -
cd ../Lean
lake build Eastern.LayerZero
lean ../incidence/VirtualZeros.lean
~~~

The C++ check proves the finite transition inequalities used for the tree lemma. Its connection to physical packings is given by the written induction above. The [Lean arithmetic](VirtualZeros.lean) uses the indicated packing bounds as hypotheses. This is not an end-to-end Lean proof of the density theorem.


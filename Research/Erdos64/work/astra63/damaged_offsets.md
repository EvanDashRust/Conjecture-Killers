# Additive offsets with many defects

This is a linear quantitative extension of [the component argument](component_offsets.md). The completion needed here is only a condition on cuts separating the ends of links.

## Hypotheses and conclusion

Let $G$ be a finite simple 2-connected graph with $m\ge1$ links $F$, and write $L=G-F$ retaining the vertices. Each component of $L$ is dyadic-free of order below the one-defect comparison $N$. Use a marked set $Z$ with $z=|Z|$.

* Every bivalent of $G$ is marked.
* If a cut has size at most two, and **each shore contains a link end**, each shore contains a mark.

For example, the cut condition follows when a completion restores three-edge-connectivity between the link ends, with all incidences leaving the present graph at marked vertices. Marking a site once suffices regardless of the number of missing incidences there.

Use the multigraph $Q$ on the components of $L$ and the longest lifts $b(D)$ from [the component proof](component_offsets.md). Assume real offsets $r_e$ satisfy
\[
 \sum_{e\in C\cap F}r_e\le |E(C)\cap E(L)|\quad
                  \text{for all simple circuits }C\text{ of }G,                 \tag{1}
\]
\[
  2\sum_{e\in D}r_e\ge b(D)+|E(D)|+1\quad
                  \text{for all simple circuits }D\text{ of }Q.                 \tag{2}
\]
Loops and parallel pairs count as circuits of $Q$. Then
\[
                                  m\le198z .                                      \tag{3}
\]
For merely **connected** $G$, mark all sites of degree less than three and require (1) strict on circuits with links. The same argument with a block reduction gives $m\le596z$ below. Strictness is automatic in the band application.

## The dual account

Keep $R,\Lambda,B,x_D$ and the decomposition into light blocks of the component proof. All its arguments through (6) are unchanged. In particular $R=\sum_F r_e\le\Lambda$, where $\Lambda$ counts retained dual cuts each crossing exactly one link. Also
\[
                  2R\ge B+m+\sum_D x_D,\qquad B=\sum_D x_D b(D).
\]
Write $p$ for the number of blocks of $Q$, counting each loop as one block and allowing two-site blocks of parallel edges. The graph $Q$ is connected and has no bridges. Each of its edges has load one under the $x_D$, and each circuit lies in one block. Thus $\sum_D x_D\ge p$.

Write $b$ for the number of light bridges and $b_*$ for the number of these that are exceptional, meaning that together with a link they form a cut of size two in $G$. The rounding argument of (8) in the component proof gives
\[
                        2\Lambda\le 2\sum_K\Lambda_K+b+b_* ,
\]
where $K$ ranges over the nonbridge light blocks and $\Lambda_K$ counts retained cuts separating its exits. This bound uses no uniqueness of the partner of an exceptional bridge.

For each light block with just two exits, let $g_K$ count marks in it off those exits. Such off-exit sites belong to no other block and have no links. Consequently $\sum g_K\le z$. By [site deficit](site_deficit.md), its contribution to $B$ is at least $2\Lambda_K+1-\lfloor3g_K/2\rfloor$. Blocks with at least three exits contribute at least $2\Lambda_K$ by (6) of the component proof. If we exhibit $c$ distinct two-exit blocks with no marks in their interiors, we obtain
\[
                  m+p\le 2R-B\le b_*-c+\tfrac32 z.                              \tag{4}
\]

## How many exceptional bridges can remain unpaid?

In a bridgeless graph partition edges by equality of the families of simple circuits containing them. Two distinct edges are in the same class exactly when together they form a cut. Indeed, if the first cannot be closed by a route avoiding the second, removing both disconnects the graph. Conversely a simple circuit meets each cut evenly.

Consider the $h$ classes containing both links and light edges. Every light edge in such a class is a light bridge by the cut test. For class $J$ let $k_J$ count links and $t_J$ count light bridges, so $\sum_J t_J=b_*$. Deleting $J$ leaves $k_J+t_J$ connected parts arranged on a cycle, allowing a parallel pair. To see this, contract the components of $G-J$. No edge of $J$ becomes a loop, since one could then close it avoiding all its partners. The quotient has no bridge and each simple circuit lifts through the connected parts to a simple circuit, hence uses all of $J$. It is itself a cycle.

Let $s_J$ count the parts containing marks. Both parts incident to any link of $J$ have marks, by the cut hypothesis, so $s_J\ge2$. Any unmarked part has no link end, since the ends of a link of $J$ lie in different parts. Its two external edges are light bridges. The attachment sites in this part are distinct, else there is a cutvertex of $G$ or an unmarked bivalent. All its blocks lie on the chain between the attachments, else there is a cutvertex. All sites of the part have degree at least three in $G$, so some nonbridge block occurs. It is a two-exit light block with no marked interior, worth one unit in (4).

For distinct classes $J,J'$, all edges of $J'$ lie in a single part of $G-J$. Indeed each edge outside $J$ has a circuit avoiding $J$, since for a fixed edge of $J$ either such a circuit exists or the two edges form a cut. The circuit then contains all partners of that outside edge. Thus one part of $G-J'$ contains the union of all parts of $G-J$ other than the part holding $J'$, joined using $J$. In particular an unmarked part of $G-J$ lies inside a **marked** part of $G-J'$ since it cannot hold $J'$ and the joining edges include a link of $J$. Unmarked parts from different classes are disjoint. We may therefore use
\[
                            c=\sum_J(k_J+t_J-s_J).
\]

The partitions induced by these classes on the marks are pairwise compatible. For every two, there is one part from each whose union contains all marks, by the preceding localization. In particular
\[
                              \sum_J(s_J-2)\le z.                              \tag{5}
\]
Here is a counting proof when $h>0$, in which case $z\ge2$. Ignore partitions into two parts. For a partition into $s\ge3$ nonempty parts, every other remaining partition splits inside one of these parts and has all the other parts together. The location is unique, since the other partition has at least three parts. In each location with $u$ marks replace its outside by one extra symbol. The restricted family is still compatible and keeps its part counts, on $u+1<z$ symbols. Induction bounds its sum of counts minus two by $u-1$ (zero for an empty family). Adding $s-2$ gives at most $z-2$ in total, proving (5).

Consequently
\[
           b_*-c=\sum_J(s_J-k_J)\le h+z .
\]
In particular, setting $a=m-h\ge0$, (4) implies
\[
                               a+p\le\tfrac52 z.                                  \tag{6}
\]
At most $a$ links lack an exceptional partner. This preliminary bound also controls the total number of blocks of $Q$.

## Removable edges at light components

Put $q=|V(Q)|$. For $q=1$ all links are loops, so $m=p$ and (6) suffices. Suppose $q\ge2$. Each component $H_i$ of $L$ contains a link end, and if its boundary has size at most two it contains a mark. Since $Q$ is bridgeless and connected, this gives
\[
                                    3q\le2m+z .                                  \tag{7}
\]
Let $k_i$ be the number of blocks of $Q$ containing $i$, and let $z_i=|Z\cap V(H_i)|$. The incidence tree of blocks and sites of $Q$, including the loop leaves, gives
\[
 \sum_i(k_i-1)=p-1,\qquad
 \sum_{i:\,k_i\ge2} k_i\le 2(p-1).
\]

Call an edge removable in a block on at least three sites if deleting it leaves that block 2-connected on the same sites. In a two-site block count all edges as removable for multiplicity at least three, and none for multiplicity two. Loops are not counted. Write $u$ for the total number of removable edges. We claim
\[
                                    u\le a+6p+4z.                                \tag{8}
\]

For every removable link $e$ that has an exceptional partner, choose such a light bridge $f$ in some $H_i$. Write $W$ for the block of $Q$ containing $e$. Every simple circuit in $G$ using either of $e,f$ must use both. Necessarily $i$ is an end of $e$, else a simple circuit of $W$ through $e$ avoiding $i$ exists. Indeed one can join the ends of $e$ in $W-e$ avoiding $i$ by removability. A lift of this circuit misses $f$, impossible.

Group the link incidences at $i$ according to their $k_i$ blocks. For any two distinct incidences in a group, there is a simple circuit of that block using them at $i$. This follows by connectivity after deleting $i$, with the obvious loop or parallel circuit where applicable. The split of $H_i$ by $f$ therefore separates the incidence of $e$ from **all other incidences of its own group**, and keeps every other group unsplit. These statements follow by lifting the circuits just described and testing passage through $f$. The group of $e$ has at least three incidences, by removability. The side containing $e$ has either a whole other group or a mark. Otherwise that side in $G$ has boundary exactly $\{e,f\}$ with the two ends of $e$ on different sides, contrary to the cut condition.

Here is a count of the possible links charged this way to a fixed $i$. Root the bridge tree of $H_i$ arbitrarily, contracting the pieces left after deleting all its bridges. The sides containing the isolated incidences for one group are pairwise disjoint. Indeed they are sides of tree edges, each contains its own incidence and omits the others, and any two omit a third incidence together. They can therefore be neither nested nor covering the tree. At most $k_i$ chosen sides contain the root.

The other sides are descending subtrees, and form a laminar family. They are distinct because one splits just its own group. Its inclusion-minimal members are disjoint and contain a mark or a whole other group, so there are at most $z_i+k_i$ of them. Each nonminimal member is an immediate parent of a smaller chosen subtree. That parent contains the **whole** group split by the child. Any two children splitting the same group must have the same parent if both have one. Their parents both contain that entire group, hence are comparable, and a strictly smaller one would intervene between the larger and its child. Thus the number of nonminimal members is at most $k_i$.

In all the charge at $i$ is at most $3k_i+z_i$, and zero when $k_i=1$ and $z_i=0$. Summing over $k_i\ge2$ and those single-block sites with $z_i>0$, then allowing the at most $a$ links without partners, proves (8).

## From removable edges to all links

For each block $W$ of $Q$, let $n_W$ be its order, $d_W$ the number of its sites of degree at most two within the block, and $u_W$ its removable count. We have
\[
                             |E(W)|\le n_W+d_W+3u_W.                             \tag{9}
\]
The loop and parallel cases are immediate. Otherwise take an edge-minimal spanning 2-connected subgraph $W'$. It is simple, loses at most $u_W$ edges, and has at most $d_W+2u_W$ bivalents.

For clarity, the sites of degree at least three in $W'$ induce a forest. No cycle has a chord, since deleting a chord preserves connectivity after any one site deletion, using a surviving arc of the cycle. If a cycle consisted only of sites of degree at least three, every site of that cycle would have a path via an outside component to a different site on it. Choose such an ear with ends $v,w$ minimizing the length of the shorter intervening arc. They cannot be adjacent, since then their edge would be a chord. Let $x$ be the next site after $v$ on the chosen arc. An ear from $x$ must end strictly outside that arc and use a different outside component, by minimality. The two ears now have alternating ends $v,x,w,y$. Together with the arcs from $x$ to $w$ and $y$ to $v$ they form a cycle with chord $vx$, impossible. This proves the forest assertion. Counting forest edges and at most two edges per bivalent bounds $|E(W')|$ by its order plus its bivalent count, giving (9).

We have $\sum_W n_W=q+p-1$ and $\sum_W d_W\le z+2(p-1)$, since a single-block site of degree at most two requires a mark in $H_i$. Thus (8)–(9) give
\[
                     m\le q+21p+3a+13z.
\]
By (7), this implies $m\le63p+9a+40z$, at most $198z$ by (6). This proves (3).

## Connected regions

Suppose now that $G$ is just connected. Mark every site of degree less than three. Keep the same cut and light-component hypotheses, (2), and (1) **strict for circuits using a link**. Then
\[
                                    m\le596z .                                    \tag{10}
\]

First consider any nonbridge block $U$ of $G$. Project the global marks onto $U$ by retaining those in $U$ and projecting each external mark to the unique attachment of its branch. Let $Z_U$ be the distinct resulting sites. The cut condition for links of $U$ transfers to $Z_U$ by putting every external branch on the side of its attachment. The two price inequalities on $U$ also transfer. Different components of the light part of $U$ cannot become connected by passages outside the block, since each omitted branch has only one attachment. The quotient circuits of $U$ are therefore quotient circuits globally. Between two sites of $U$ a simple light path cannot leave the block and return. In particular the longest lengths used in (2) are unchanged.

Every leaf block has a global mark away from its sole attachment. For a bridge leaf this is the degree condition. If a nonbridge leaf has none, all its sites apart from the attachment have degree at least three in the leaf. A leaf without links would violate $N$. For a leaf with links, mark just the attachment. No local cut of size at most two separating link ends is possible, since the shore away from the attachment has no mark. In particular there is no exceptional light bridge. There is also no two-exit deficit in (7) of the component proof since there is only one mark. Thus $2\Lambda\le B$, impossible by the dual account.

Consequently at any nonbridge block $U$, every articulation is in $Z_U$, since each hanging branch contains a leaf. Every bivalent of $U$ thus belongs to $Z_U$. For a block with links, $s_U=|Z_U|$ is at least three. Here is a direct check. For $s_U\le2$ a single link is impossible by strictness and the two-mark estimate at the end of the component proof. For at least two links, in the two-exit estimate (7) of that proof each block has nonnegative slack unless it contains two marks off the exits. In that exceptional case no light bridge can pair with a link in a cut, since this cut would have to separate those marks but would miss every edge of their block. Thus $2\Lambda\le B+2$, contradicting $2R>B+m$ in the local notation. Without such a deficit, (4) holds with the term $3z/2$ omitted. All mixed classes then have exactly two marked parts by $s_U\le2$, so $b_*-c\le h\le m$. This contradicts $m+p\le b_*-c$.

The partitions of $Z$ by the projected sites in different nonbridge blocks are compatible. For two such blocks, all marks except those in the direction of the other block project to its own direction in that other block, by the block tree. By (5) the sum of $s_U-2$ over blocks with links is at most $z$. As each $s_U\ge3$, their total $s_U$ is at most $3z$. Applying (3) in each of these blocks bounds all nonbridge links by $594z$.

Delete just those links that are bridges of $G$ and contract the remaining components. If any such links exist the resulting tree has a mark in each part of degree one or two, by the cut condition. Indeed each such part contains an end of a deleted link and the other shore contains its other end. Hence the tree has at most $2z$ edges, proving (10).

### Why strictness was kept for connected graphs

The single-link case of the component proof really can attain equality with a weak (1). Use a 6-cycle on $0,1,\ldots,5$ with light chord $02$, link $14$ and marks $3,5$. The light $1,4$ paths have extrema $3,4$. Setting $r_{14}=3$ meets the weak (1) and (2) sharply. Adding the marker $35$ gives the triangular prism. A chain of $k$ copies identifying successive opposite marks $5,3$ at articulation sites retains both inequalities with just the two outer marks. Each two-edge cut lies in one block and separates the outer marks, since every two-edge cut of a block separates its two marks. All light cycles are inside the copies and have lengths $3,5,6$. The order test for this example requires $5k+1<N$, so it is a structural control in that range only. The actual interval application supplies strictness.

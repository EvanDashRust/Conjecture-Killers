# Traversable arms on the zero-layer forest

**Written theorem, 27 December 2026.** Under the unrestricted order and size minimum of [ZeroChains](ZeroChains.md), a counterexample would satisfy
$$
 \boxed{230n-123e\ \ge\ 9\rho+229\varepsilon+x/2,\qquad e/n\le230/123 .}
$$
This argument builds on the two independent $144/77$ proofs, [EndpointDeficit](EndpointDeficit.md) and [ForestChains](../projection/ForestChains.md), and on the zero-forest idea of [ZeroLayer](../ZeroLayer.md). The first two sites of an internal arm can be used on a direct route that leaves its assigned zero. Only the second site needs a mark. The estimate below counts failures of that mark by using a different packing in the arm. No change is made to the class being minimized. Cubic graphs are still possible under the theorem.

## 1. Parameters and target

Use the accounting, groups, maximal assignment and marked packets of [ZeroChains, Section 1](ZeroChains.md#1-inputs-and-exact-accounting). Use the enlargement in [ZeroLayer, Section 2](../ZeroLayer.md) permitting a group's owner to be included as an extra terminal of the **eight-edge** projection at cost two, with only cubic interiors in the group for that option. Alternatively the owner can be an interior vertex, as in ZeroChains. These choices are independent across groups. Thus $\sum_i g_i\le 2t-2\varepsilon$ as before. All routes in one projection have the same physical length. The routes below provide all pairs of a label with two or three terminals. Pairs within one label may share interiors. Distinct labels have no possible interior overlap.

Suppress group indices. Write $P=P_1$ for the number of mixed pieces of remainder one, $O=C_0$ for originally empty zeros, $u$ for the group's contribution to $k'$ and $L=P+2O$. Let $I_j$ count internal pieces of remainder $j$. Recall $a$ counts zeros, $X$ unmarked sites, $d$ dual sites capped at two, $w$ indicates a double owner, $c=1+w$, $\tau$ counts mixed components and $r$ sums the clean remainders. Put
$$
 H=K+u-X-f-g+d,\quad C=2-H,\quad D=1+C+2\delta-r,\quad \nu=M-K+X-u.
$$
We have $0\le\nu\le C$ and $g\le d+C-\nu$ by $M\le f+2$. Also $\nu\le C-1$ for $d=0$. The new local target is
$$
 4a+5X\le42C+22+5d+(54\delta+12)w-32r+32L+32u+44\rho . \tag{1}
$$

For $\tau=0$, [EndpointExposure, equation (2)](../incidence/EndpointExposure.md) gives $2(H-1)+2\delta-4w+X-d\le4D$. Five times this suffices unless $w=1,D=0$. In that case [EndpointDeficit, Section 6](EndpointDeficit.md#6-clean-groups-and-summation) gives $C=0,d=2$ and either $\delta=0,r=1,X\le2$ or $\delta=1,r=3,X=0$. Both satisfy (1). Thus take $\tau>0$ below.

## 2. The forest estimate

Use these inputs from [ForestChains, Section 2](../projection/ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions) and [EndpointDeficit, Section 3](EndpointDeficit.md#3-empty-zeros):
$$
\begin{aligned}
 X&\le3\nu+2c-r+u+P+2O,\\
 a&\le(\ell-1)\tau+(\ell+1)(C-n_c)+\ell P+(2\ell+1)O+u. \tag{2}
\end{aligned}
$$
Here $\ell=7$ on singles, $\ell=5$ on doubles, and $n_c$ counts the total gain of the internal maximum marked packings on clean pieces over their base weight minus unmarked sites. In a mixed and clean pair with fully marked clean piece of remainder one, subtract one from the first bound. Subtract $\ell+1$ in the second bound for $d=0$, or for $d=1$ in a mixed and clean pair with $\delta=0$ and a fully marked clean piece of remainder one. These are the improved cases of the packet estimate in ZeroChains equation (3).

In a spanning forest on the direct edges between zeros call a vertex usable if an assigned piece of remainder two has its second site marked, reading inward from that vertex. Choose one such piece. It need not be pendant. The assigned pieces are distinct, so the two-site heads at different usable vertices are disjoint. In particular, when the piece has order two and is internal, its far end can still be used, without traversing its edge to the opposite zero.

Let $J$ count **pendant** pieces of remainder two whose second site is unmarked. We have
$$
 I_0+I_2+J\le O+\nu. \tag{3}
$$
To see this, in the usual marked packing offer all assigned ends and the second ends on internal pieces of remainder two. Also offer both ends of each internal piece of remainder zero, sacrificing one base triple there. At a zero with $j$ offers take weight $(j-1)_+$. The total gain before unmarked losses is at least $u-O+I_0+I_2$. In each piece counted by $J$, keep the offered first site, leaving a path of order $3k+1$. Protect its first site, which is the unmarked second site of the whole piece. This gives one extra unit relative to discarding one per unmarked site. All other discards cost at most one per unmarked site. This proves (3).

Let $b$ count unusable zeros. Empty zeros contribute $O$. A zero with an assignment of remainder one costs at most one per such piece. Among the others account for those with a pendant assignment by $J$. Of the remaining zeros, those with at least two assignments are at most $u$. Each with a single assignment sends the other link of its internal piece to an empty zero or back to itself. At most one such piece targets any empty zero by the double reassignment argument in EndpointDeficit. A return to the same zero gives a simple cycle, with these cycles edge-disjoint and thus counted by $\rho$. Hence
$$
 b\le 2O+P+J+u+\rho. \tag{4}
$$
If $u=\nu=0$ the sharper $b\le O+P$ holds since all mixed pieces of positive remainder are fully marked.

The forest has at most $\tau+I_0+I_2+P$ components. If $p$ is the maximum number of disjoint three-vertex paths with usable ends, the forest hitting bound of [ZeroLayer, Section 3](../ZeroLayer.md#3-a-forest-on-the-zero-layer) gives
$$
 a\le2(\tau+I_0+I_2+P)+2b+O+3p .
$$
For clarity, the usable vertices have degree sum at least twice the number of edges minus $2b+O$, since a vertex with any assignment has degree at most two. A hitting set of $p$ vertices for those paths exists by choosing a deepest path in a rooted tree, as in ZeroLayer. Off that set a vertex has at most one remaining usable neighbor. Each hit adds at most three to the bound $a$ for the degree sum, since a usable hit has degree at most two and all other hits at most three.

Extend each path at both ends by the two selected sites. This gives disjoint simple seven-vertex paths with marked endpoints. Use the owner as an extra terminal at cost two in the eight-edge projection, giving $p\le g+2$. If both high ends coincide, the path already closes a physical octagon. Combining with (3)–(4),
$$
 a\le2\tau+6+2\nu+7O+4P+2u+2\rho+3g. \tag{5}
$$
If $u=\nu=0$, improve this to $2\tau+6+5O+4P+3g$.

## 3. Short chains used in the remaining cases

We spell out several reductions to keep the local checks finite. In each use of a regular arm the first two sites, $s_i,b_i$, are unused. We use [EndpointDeficit, Section 3](EndpointDeficit.md#3-empty-zeros) with the original offers, in a packing separate from that of (3). A regular zero receives a single offer from a fully marked pendant piece of remainder two. In the cases below with $O=u=\rho=0$, there are no internal pieces of positive remainder. In this paragraph and the next, $J_0$ counts the otherwise regular zeros with an unmarked site anywhere on the arm. Then, with $Z$ the number of disjoint additional direct eight-edge routes avoiding this packing,
$$
 Z+I_0+J_0+n_c\le C. \tag{6}
$$
Indeed the packing itself has weight $m\ge K-X+I_0+J_0+n_c$, and $m-K+X+Z\le C$. The chosen routes need not be those of a fixed block decomposition.

When $C=0$, each mixed component is a path of zeros, each with a fully marked positive arm, and two additional pendant pieces of remainder zero at the extremes. The only possible unmarked sites are the first sites on those additional pieces, by EndpointDeficit Section 3. If such a site is unmarked omit its first triple at no loss relative to $K-X$. The unused third site of this piece will be denoted by $x_i$.

Here are useful restrictions when **no** additional route is possible in (6).

* A run of regular zeros has order at most six on singles or four on doubles, by the seven- and five-block arguments of ZeroChains. A zero with no center packet can also occupy position two or six in a seven-block with all other positions regular. Indeed the cyclic list $b_1,b_3,b_5,b_7,s_4,b_1$ giving five pairs at cubic distance along the designated paths of exactly six uses no arm at these two positions.
* If an end of a regular run has such a spare $x_1$, the run has at most five zeros on a single. Otherwise the list $x_1,b_2,b_4,b_6,s_3,x_1$ supplies five pairs each joined on unused cubic vertices by a six-edge path. Exactly one endpoint of each pair must meet the owner, impossible around this odd list. If the run has five zeros with spare third sites at both ends, use $x_1,b_2,b_4,x_5,s_3,x_1$ instead. In either list two owner contacts would give an octagon and no owner contact would give an additional direct route between free terminals.
* On doubles, an extreme with spare $x_1$ forces the run to have order at most three. At four zeros the pairs $(b_1,b_3),(b_2,b_4),(s_3,x_1)$ would require three owner contacts. At three zeros with both extremes spare the pairs $(b_1,b_3),(b_2,x_1),(s_1,x_3)$ likewise give a contradiction. In particular, for a whole regular chain of order $a'$ with $X'$ unmarked sites all of this type, $a'+X'\le4$.

We also need estimates in the case $C=1,\ O=u=P=\rho=0$. All positive pieces are pendant of remainder two. If there is a clean piece in this application we assume it is fully marked. Each mixed component has its zeros in a path connected by direct edges or internal pieces of remainder zero, with one primary arm per zero and one additional pendant piece of remainder zero at either extreme. This follows by contracting the internal pieces and using acyclicity and maximum degree two after allowing for the primary arm. The additional pendant pieces will be called end pieces. Put $h_0$ equal to the number of end pieces with unmarked first site.

1. If $I_0=1$, (6) leaves no additional route. At the connector between two zeros offer both ends, using $k-1$ triples on the $3k-2$ interior sites. Each endpoint zero has one further offer from its primary arm. In the primary arms at these zeros reserve the first site and use the remaining $3k'+1$ sites, writing $k'$ here only for the local base count. Any unmarked site in either kind of remaining interval can be protected and would improve the packing by one, impossible. Also two unmarked offers at one zero would cost only one packet, likewise improving the packing. Therefore at most two unmarked sites occur on the connector and its two primary arms together.
2. If $J_0=1$, again no additional route is possible. That one arm contributes exactly one unit above its base count minus unmarked sites, so it has at most two unmarked sites. Indeed any two nonadjacent positions on a path of order $3k+2$ can be protected simultaneously by the splitting argument of [EndpointExposure, Section 3](../incidence/EndpointExposure.md#3-local-arithmetic-and-the-tight-path). Three unmarked sites would contain such a pair.
3. In either case 1 or 2, if an end piece contains an unmarked site other than its first, and its zero is regular, one can gain another unit. Reserve its first site and protect an unmarked site in the remainder. If its first site is marked use the packet through its zero and the regular arm head. Otherwise omitting that first site already suffices. If its zero is one of the two connector ends, the center had two original offers. Adding a third marked offer gains one unit provided at least one previous offer is marked, as holds by case 1. If its zero has the unique exceptional arm of case 2, that arm may have used its first site in the maximizing packing. We treat this last possibility separately below. In particular in case 1, $X\le2+h_0$, and all end pieces with unmarked first site can omit the first three sites.
4. If $I_0=J_0=0$ and $X>2\tau$, at least one end piece contains an unmarked site other than its first. Improve the packing at that extreme as in case 3. All zeros except that one remain available, so no additional direct route on the remaining regular runs is possible. If $X\le2\tau$ we simply use (6), which allows one full block in total.

## 4. Mixed singles

For $\tau=c=1$, (5), (2), $\nu\le C$ and $g\le d+C-\nu$ give
$$
 4a+5X\le42+23C+12d+38O+21P+13u+8\rho . \tag{7}
$$
If $d=0$, subtract eleven since $\nu\le C-1$. The target follows unless
$$
 19C+26O+11P+19u+36\rho<20+7d .
$$
In particular $\rho=0$ in every case left. At $d=0$ the eleven-unit saving and $C\ge1$ suffice. Hence take $d\ge1$.

If $C=1$, then $O=u=0$, and either $P=0$ or $P=1,d=2$. In the latter case $X\le6$. In the chain count of ZeroChains there is just one zero with a remainder-one arm, and if it receives only one offer it may occupy position two or six in a seven-block. More generally a single zero of this type obstructs at most five starting positions for a seven-block in a path. The other obstructions are exactly the ordinary irregular zeros, which we delete as in ZeroChains. A greedy count therefore gives $a\le6+8C+5=19$ here. Indeed, scan the remaining paths in order, accepting each available seven-block and moving beyond it, or moving one step for an obstructed start. At most six sites remain per path and at most five starts are skipped for this zero. In the bound before ZeroChains equation (8) this replaces the cost seven by five. With more than one offer this zero is already in the row for multiple offers and there is no extra cost for its arm. The resulting $4a+5X\le106$ suffices.

Take $C=1,P=0$. The target is at least $69$ and $X\le5$. Use Section 3.

* With one internal connector ($I_0=1$), delete its two adjacent zeros. The two remaining runs have at most six zeros each, reduced to five at an extreme with spare third site. An empty run also satisfies the reduced bound. Thus $a\le14-h_0$ and $X\le2+h_0$, giving $4a+5X\le68$.
* With one exceptional arm ($J_0=1$), the same greedy count as for the remainder-one arm applies to that zero. It uses no center packet and can be left as an intermediate zero at positions two or six. By (6) no full usable block is possible, so $a\le11$ and $4a+5X\le69$.
* Otherwise $a\le13$, reduced to seven if $X>2$. This suffices.

If $C=0$, we first dispense with the cases of nonzero $O$ or $u$.

* When $O>0$ the exception to (7) requires $O=1,u=P=0$. Use the improved (5) for $u=\nu=0$ to get $a\le13+3d$, and $X\le4$. This suffices for either $d=1$ or $2$.
* When $u>0$ we have $u=1,O=0,P\le1$. By (5) of EndpointDeficit, $I_0=I_2=J_0=0$ and no additional direct route is possible. One zero has two assignments and all others have one. If a positive piece is internal it must be of remainder one and assigned at the zero with two offers, by maximality and acyclicity. With $P=0$ all arms are pendant and deleting the zero with two offers leaves at most one regular run, so $a\le7$. With $P=1$ there are at most two regular runs after removing that zero and the zero with the remainder-one arm if different. This is because the doubly assigned zero has direct degree at most one. If the remainder-one piece is internal, it accounts for the single break in the direct paths and is assigned to the doubly assigned zero. Thus $a\le14$. Since $X\le3+P$, both cases suffice.

Finally $C=u=O=\rho=0$. Every piece of positive remainder is fully marked. We have $X\le2$ by Section 3. At each remainder-one zero the first site of its arm can be kept unused. Such a zero can also be used at position four of a seven-block, where only this first site is needed. Thus each obstructs at most four starts. The greedy count with no available block gives $a\le6+4P$, sufficient for $P\ge1$. At $P=0$ the bound $a\le6$ improves to $a\le5$ when $X=1$, and $a\le4$ when $X=2$, by the two cyclic lists of Section 3. These bounds prove (1) for all mixed singles.

## 5. Doubles

For doubles use the first line of (2) with $\nu\le C$ and two versions of its second line. The first is as stated there with $\ell=5$. The second uses $\ell=3$ with a correction $2b_*$, where $b_*$ counts regular zeros whose selected second site lacks a free contact. Indeed the forest bound on each path of regular zeros with $b'$ such exceptions and $p'$ disjoint three-vertex paths whose outer second sites have free contacts gives order at most $2+2b'+3p'$. This is the same hitting count as in Section 2, now on paths. On a cycle simply break one edge. The resulting direct eight-edge routes use only regular zeros and unused arm heads. Hence the proof of EndpointDeficit equations (5)–(6) applies to these routes, adding the correction $2b_*$ to (6). The conversion of a lone internal arm at an active empty zero into a regular arm in that proof is permitted here as well. This proves
$$
 a\le2\tau+4(C-n_c)+3P+7O+u+2b_*.
$$
Since each exception uses a distinct owner contact other than the dual sites of the group, $b_*\le4-d$.

Subtract the left side in (1) from the right side and call the difference $Q$. The two estimates give
$$
\begin{aligned}
 Q&\ge3C+14-16\tau+5d+54\delta-27r+7P+10O+23u+24n_c+44\rho,\\
 Q&\ge11C+14-8\tau+5d+54\delta-27r+15P+26O+23u+16n_c+44\rho-8b_* .
\end{aligned} \tag{8}
$$
When the only clean component is fully marked of remainder one add five to each line. When the leg improvement in (2) applies add twenty-four to the first line.

### Two mixed components

Here $\tau=2,r=0$. The first bound suffices if $d=0$ or $\delta>0$. Otherwise the two bounds leave just
$$
 \delta=u=O=\rho=0,\qquad d\in\{1,2\},\qquad C+P\le1.
$$
In fact when $C=1$ only $d=1$ needs attention. The target is at least $42C+39+32P+64O$.

If $P=1$, Section 3 gives $X\le4$. There are at most three regular runs of order at most four. Two runs in the same component cannot both have order four, since each requires two owner contacts to block $(b_1,b_3)$ and $(b_2,b_4)$. Thus $a\le12$, enough. If $C=P=O=0$, each mixed component satisfies $a'+X'\le4$ by Section 3, giving $4a+5X\le36$.

If $C=1$, then $X\le7$. Use Section 3 with both components mixed.

* For $I_0=1$ the two connector ends leave at most three regular runs. The two runs on either side are shortened by at least one when their corresponding extreme has an omitted triple. The unaffected run is shortened by one per such extreme. Hence $a\le14-h_0$ and $X\le2+h_0$, which suffice.
* For $J_0=1$, if this arm is at an extreme then two runs remain after deleting its zero, so $a\le9$. Otherwise the same argument gives $a\le13-h_0$ and $X\le3+h_0$.
* With neither obstruction there are at most thirteen zeros by (6). If $X>4$, Section 3 improves this to nine. In either case $4a+5X\le81$.

### One mixed and one clean component

At $\tau=1$, the first line of (8) and its leg improvement for $d=0$ prove $Q\ge0$ if $r=0$ or $\delta\ge1$, using $r\le2$. The remaining case has $\delta=0,r=1$. If $n_c\ge1$ the same line suffices. Otherwise the clean path is fully marked and both ends meet the owner. For $d\le1$ use both improvements to the first line of (8). Thus assume $d=2$. The clean ends are dual and the two owner contacts in the mixed component belong to $L_1$.

We claim $b_*\le1$ when $C\le1$ and $O=0$. In the packing proving EndpointDeficit equation (5) start the clean path at its dual end. Its first triple can be a leg or free-to-free. Let $l$ be the number of mixed packets that lose weight on passage to free contacts, so $l+b_*\le2$. The packing weight $m$ is at least $K+u-X-O$. When $O=0$ it follows that $g\le l+C$ by $f\ge m-l$ and $d=2$. On each exceptional arm, site two lies in $L_1$, so the arm has order at least five. Sites two through four give a leg by square avoidance and full marking. These legs are disjoint, and the clean leg gives $g\ge b_*$. Thus $2b_*\le2+C$ in this case.

The second bound in (8) now gives
$$
 Q\ge 11C-6+15P+26O+23u+44\rho-8b_*.
$$
Using $b_*\le2$ and the sharper bound just proved for $O=0,C\le1$, only $P=O=u=\rho=0,\ C\le1$ remains.

If $C=1$, then $a\le8$ by the three-vertex estimate and $X\le5$ by (2) with its improvement. Violation of $4a+5X\le54$ would require $a=8,X=5$. For $I_0=1$ we have $X\le4$ by Section 3. For $J_0=1$ either its arm is extreme and $a\le5$, or both end zeros are regular and $X\le4$. With no obstruction the end-piece gain of Section 3 limits $a$ to five when $X>2$. These contradictions settle $C=1$.

### The smallest mixed and clean pair

For $C=0$, $a\le4$, $X\le2$. We require $4a+5X\le12$. The marked packing of Section 3 has weight $K-X$. The two owner contacts in the mixed component are in $L_1$. Any of these at an unused $b_i$ or $x_i$ gives a leg going two sites farther out its piece. Those sites exist since the piece has remainder two or zero and the contact is not at its last site. The final site is marked and free by square avoidance.

If $a=4$, consider $(b_1,b_3),(b_2,b_4)$. If $a=3$ with $X\ge1$, orient from the omitted end and consider $(b_1,b_3),(b_2,x_1)$. If $a=2$ with $X=2$ use $(b_1,x_2),(b_2,x_1)$. As in EndpointDeficit Section 5 each of the two pairs requires an owner contact. Thus the marked packing itself can be realized entirely on free terminals, so $f\ge K-X$ and $g=0$. An unused owner contact gives a leg, which with the clean leg contradicts $g=0$.

Two further possibilities remain. For $a=2,X=1$ the pair $(x_1,b_2)$ requires an owner contact. For $a=1,X=2$ take the pair of third sites on the two end pieces, joined through the one zero by a six-edge path. Again one must meet the owner. In each case this unused contact gives a leg $L_*$, and hence $g\ge1$ using the clean leg. The second mixed owner contact can cost at most one weight unit in passing to free contacts, so $f\ge K-X-1$ and $g\le1$. That second contact must therefore be an end of a marked packet, giving another leg. If the packet were disjoint from $L_*$ then the three legs including the clean leg would give $g\ge2$. So the two mixed owner contacts are on the same piece.

At $a=2,X=1$ the pair $(b_1,x_2)$, where $x_2$ denotes the third site on the fully marked end piece, now has two free contacts. Its direct route is disjoint from $L_*$ and the clean leg. The route may use sites of another four-edge packet, which does not affect this independent eight-edge projection. This gives $g\ge2$.

At $a=1,X=2$, write $y_j$ for the site at depth $j$ on the end piece where $y_3$ meets the owner. The other owner contact must be $y_4$ or $y_6$, the ends of the sole packet intersecting the leg on $y_3,y_4,y_5$. The clean path must have order four. Indeed order seven would give an octagon at the owner, and from order ten on the first seven sites give a direct free-to-free route disjoint from a clean leg on the last three sites and $L_*$. Now let $s$ be the first site of the regular arm and $c_1,\ldots,c_4$ the clean path. The free contacts at $s,y_5,c_1$ give a three-terminal label. Here are the six-edge paths before adjoining those contacts, writing $z$ for the zero, $v$ for the owner, and $j=4$ or $6$ as applicable:
$$
\begin{gathered}
 s,z,y_1,y_2,y_3,y_4,y_5,\\
 s,z,y_1,y_2,y_3,v,c_1,\\
 y_5,y_j,v,c_4,c_3,c_2,c_1 .
\end{gathered}
$$
Each path is simple. Their overlaps are internal to one label. Equal free terminals would form an octagon. Hence $g\ge2$ after all. This completes (1).

## 6. Summation

Locally (1) is equivalent to
$$
 4a+5X-5d+10(H-1)+(10\delta-12)w\le32D+32L+32u+44\rho .
$$
Summing as in [EndpointDeficit, Section 6](EndpointDeficit.md#6-clean-groups-and-summation) gives
$$
\begin{aligned}
 2(230n-123e)&=32\Lambda-10q\\
 &\ge18\rho+54E+37U+42F+42B+x\\
 &\ge18\rho+458\varepsilon+x .
\end{aligned}
$$
Here $E\ge4\varepsilon$, $U,F,B\ge2\varepsilon$, with the convention on the larger $g$ from Section 1. For $h=0$ the cubic count $e=3n/2$ and $\rho\le3n/2$ suffice.

## Reproduction

The Python script checks the parameter exceptions remaining after (7) and (8), and checks the terminal triad at the end of Section 5. The Lean script verifies conditional arithmetic, including the two estimates in (8) and the global summation. The general graph proof remains written mathematics.

~~~sh
python3 -B check_traversable.py | diff -u check_traversable.txt -
bash check_traversable.sh | diff -u check_traversable_lean.txt -
~~~

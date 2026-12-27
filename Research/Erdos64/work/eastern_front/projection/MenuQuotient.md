# Contracting a passage forest

**Written theorem, 27 December 2026.** Some short menus can still be used **after contracting all edges** of the forest of [MenuForest](MenuForest.md). The main issue is that a lifted cycle can call on the same region twice in different parts of the cycle. We control this by cutting a polygon along a maximal set of noncrossing chords and comparing neighboring faces. The principal prices here are $\{3,6,7,10\}$ and $[5,8]$. The former has no dyadic price. Neither menu contains two prices $D,2D$ for dyadic $D$.

Use the paired rows, $n_i$, and the long row $N,N_{16}$ of [MenuForest, Section 3](MenuForest.md#3-concrete-rows). When choosing the paired rows, choose a proper left pair if possible. Let $H'$ count groups on either AAVVAXVD or AAAAAVVAXVD, with **no coincidence condition**. On $t>0$ free high terminals of an unrestricted minimum,
$$
   \boxed{10N+2N_{16}+4n_2+2n_1+n_0+H'\le 2t-2.}                   \tag{1}
$$
The inequality applies to any selected subcollection, including groups at different local costs. The separate rule of MenuForest can be stronger on coincident pairs. Neither result assumes that all the contacts on a path are distinct.

## 1. The quotient

Form just the paired and long parts of the first incidence forest of MenuForest. Let
$$
                   b=5N+N_{16}+2n_2+n_1 .
$$
The forest has $t-b$ components including isolated terminals. Its links are of two types.

* A paired region contributes one or two nodes, each on a pair of distinct terminals with the menu $R=\{3,6,7,10\}$. When a region contributes two nodes, each cross pair has either $[6,8]$ or $\{4,7,8,9,10\}$. There is one further property in all four paired rows. For traversing the two pairs at the same time, with disjoint interiors, the attainable **total** prices include $6,9,10$. This is verified by the interval pairs in the [checker](check_menu_quotient.py). In particular one can always use both direct three-edge routes.
* A long region contributes one node. Each passage between two of its chosen ports has a menu of minimum at most six, maximum at least sixteen, and gaps at most four between consecutive entries. Use the full price lists of [MenuForest](check_menu_forest.log), including their entries outside the subsets used there.

The two nodes of each split region lie in distinct components. Otherwise take, over all such connected pairs, a shortest path between their nodes in the forest. The intervening arc uses at least one region, since their terminal pairs are disjoint. It visits each physical region at most once by shortestness. A cross passage closes that arc, contradicting the shortcut rule of MenuForest.

Contract the forest to its components. Use additional regions, each disjoint from all forest interiors and from the interiors of the other additional regions. As everywhere here, no region interior contains a terminal. Each additional region supplies one link between terminal contacts with menu
$$
                          [5,8].
$$
Its ends are necessarily distinct by the price eight, provided a coincidence would close a simple cycle. In our concrete rows this follows directly from the site paths. Put these links on the contracted vertices, allowing loops and parallel edges provisionally.

**Quotient claim.** There is no cycle of order $k$ in the quotient for any power of two $k\ge1$, where a loop counts as order one and a parallel pair as order two.

For (1) take one additional link in each of the $n_0$ groups. By choice of proper left pairs these groups are VAAVVAAV and DAXVVAAV. Use sites 3 and 6 in the first word and 1 and 6 in the second. Take one additional link in each of the $H'$ groups, using sites 2 and 5, or 5 and 8, respectively. All these pairs have $[5,8]$. The claim gives a simple dyadic-free graph on $t-b\ge1$ vertices, fewer than the order of the original minimum. Every nonempty subgraph has a vertex of degree at most two by unrestricted order minimality. Removing such vertices gives at most $2(t-b)-2$ edges, proving (1).

## 2. Expanding a proposed cycle

Take a quotient cycle of order $k$ as in the claim. In each visited component join its two specified terminal contacts along the unique forest path. This may be a path of length zero. Each step through a forest node chooses one pair of ports. We obtain a cyclic sequence of passages on distinct terminal junctions. Indeed each component occurs once, the paths in it are simple, and the two ends of a loop before contraction are distinct. In the cyclic sequence the only possible repeated physical region consists of the two nodes of a split region. Such a repetition is separated in each direction by at least one additional link, since the two nodes lie in different components.

Let $s_*$ count paired passages, including both occurrences of any repetitions. Let $q_*$ count long passages. If
$$
                         s_*+2q_*\le k,                              \tag{2}
$$
we get a contradiction immediately. The $k$ additional passages give $[5k,8k]$. Add the independent long menus, the single $R$ menus, and for each repeated region the simultaneous menu $\{6,9,10\}$. All sums remain full intervals because the initial width is at least three and every gap is at most four. The lower endpoint is at most $5k+3s_*+6q_*\le8k$ and the upper endpoint is at least $8k$. This gives a simple physical cycle of dyadic length $8k$.

If there are no repeated regions, the same interval has upper endpoint at least $8k+10s_*+16q_*$. When (2) fails this exceeds twice the upper bound on the lower endpoint, since
$$
          (8k+10s_*+16q_*)-2(5k+3s_*+6q_*)=4s_*+4q_*-2k>0.
$$
Thus the no-repetition case is complete.

## 3. Cutting the polygon

Suppose some regions repeat. Mark the midpoint of each passage of the cyclic sequence on a circle. For each repeated region draw a chord joining the marks of its two passages. Select an inclusion-maximal noncrossing set of these chords, of size $d\ge1$. They cut the disk into $d+1$ faces. Their adjacency graph across chords is a tree, as each successive cut splits one face into two.

On the boundary of one face, each chord is traversed by a single cross passage between the terminals on that face's side of its two marks. Thus the two half-passages abutting the chord are replaced, not used in addition. All uncut passages on the boundary arcs are retained. The junctions occur in their cyclic order, omitting those outside the face, with one junction when an arc between marks has no entire passage. An unselected repeated region cannot have both marks on arcs of this face. If it did its chord could have been added to the selected set. Therefore all regions used in this boundary are independent. A face with just one chord has an additional link on its boundary, by the separation in Section 2. The closed sequence is a simple physical cycle for any choice of passages, also when there are only two junctions.

Write $c$ for the number of bounding chords, $s$ for the number of uncut paired passages, $q$ for the number of long passages, and $a$ for the number of additional links on a face. Their independent sums contain the full interval
$$
            [L,U]=[6c+3s+6q+5a,\ 8c+10s+16q+8a].                    \tag{3}
$$
If $a\ge1$, its menu fills every gap of at most four. Each shortcut of the second kind contains a price below six and one above eight. If $a=0$ then $c\ge2$. Any two shortcut menus have a sum containing $[12,16]$, and the same gap argument applies from there.

For each face define the integer
$$
                         w=a-s-2q+2c-6 .
$$
There is no dyadic price in (3). Let $P$ be the largest power of two strictly below $L$, and $j=L-P\ge1$. Then $P\ge4$ and $U<2P$. The identities
$$
                  L=12c+8a-18-3w,\qquad U=2L+2s-2w-12
$$
imply
$$
                       j\equiv 2+w\pmod4,\qquad j+s\le5+w .
$$
Consequently at $w\le0$ we must have
$$
              w\in\{-1,0\},\qquad j=2+w,\qquad U=2P+2s-8 .         \tag{4}
$$
Indeed $j$ is positive and lies at most three above $2+w$, and the next smaller admissible value $w-2$ is negative. Also
$$
                P=12c+8a-20-4w\ge16+2w+6s+2a\ge14+6s ,            \tag{5}
$$
by $2c=w-a+s+2q+6$. A negative face has $c\ge2$. Otherwise $w=-1,c=1$ gives $P=8a-4$, which is $4\bmod8$ and at least fourteen, impossible.

## 4. Neighboring faces

Two nonpositive faces cannot be adjacent. To see this join them across their common chord. On the new boundary restore both original passages of this region instead of its two shortcuts. An unselected repeated region can now occur twice, once in each of the two faces. Let $m$ count such regions, so $m\le\min(s_1,s_2)$. Each doubled region independently contributes $\{6,9,10\}$ by the simultaneous rule.

The remaining boundary is again a simple cycle on distinct junctions, as it is obtained from the original cyclic order by the remaining chord shortcuts. With an additional link every gap is filled. If there is no additional link, both original faces have at least two bounding chords, leaving at least two shortcuts. In either case the new interval contains
$$
           [L_1+L_2-6,\ U_1+U_2-6-10m].                            \tag{6}
$$
In the lower endpoint two shortcuts at six each have been replaced by a total of six. In the upper endpoint two shortcuts at eight each have been replaced by ten, and each doubly used unselected region loses at most ten from its two separate maxima.

By (4) the left side of (6) is at most $P_1+P_2-2$. Its right side is at least
$$
         2(P_1+P_2)-22-10m\ge 2\max(P_1,P_2)
$$
by (5). Thus the merged face gives a simple dyadic cycle, a contradiction.

Every negative face now has at least two neighbors, all positive. If there are $r>0$ negative faces, the subforest of edges incident to them has at least $2r$ edges and hence at least $r+1$ distinct positive neighbors in total. By (4) each negative face costs just one. In particular $\sum w\ge0$.

Finally $\sum c=2d$, $\sum a=k$, $\sum q=q_*$, and $\sum s=s_*-2d$. Hence
$$
                    0\le\sum w=k-s_*-2q_*-6 .
$$
This proves (2) and finishes the quotient claim.

## 5. Verification and scope

~~~sh
python3 -B check_menu_quotient.py | diff -u check_menu_quotient.log -
cd ../Lean
lean ../projection/MenuQuotient.lean | diff -u ../projection/MenuQuotient.log -
~~~

The checker replays the local prices and compatible routes, the shortcut sums and the additional-link choices. [Lean](MenuQuotient.lean) verifies the integer implications, including the nonpositive face and adjacent face bounds. The cycle, polygon, and tree arguments are written proofs. Contracting an arbitrary family of flexible links is not justified by this argument. In particular the simultaneous total-price hypothesis is needed at the original cycle and again at the merge in (6).

## 6. Cost-one rows

Let $L_2$ and $L_1$ here denote the numbers of selected groups in the two-unit and one-unit rows of [MenuForest, Section 5](MenuForest.md#5-cost-one-extensions). Both may be included in (1), giving
$$
          10N+2N_{16}+4n_2+2n_1+n_0+H'+4L_2+2L_1\le2t-2.
$$
Indeed the first three rows have the simultaneous totals $6,9,10$ by the [replay](check_menu_quotient.py), in addition to the cross menus. The fourth supplies an ordinary $R$ pair. Use the last row as one unsplit passage counted in $s$. Its menu $Q$ has minimum three, maximum at least ten and gaps at most three, exactly the bounds needed on an unsplit passage in the quotient proof.

## 7. A shared region for an additional link

There is a limited way to let a forest region supply an additional link too. Use a region with just one $R$ pair in the forest. Place one endpoint of the new link at its incidence node and the other at an ordinary terminal outside its two ports. Require $[5,8]$ between that ordinary terminal and **each** port. Make at most one such designation in each region.

In Section 2 join the two specified positions in each component by the unique path as before. If a position is a designated incidence node, use the port immediately next on the path as the endpoint of the additional passage. This next vertex exists since each such node is used as a position at most once. This end of the path uses no forest passage in the designated region. No other path can do so, since the component is visited just once. Thus the expansion uses that region only for the additional link, leaving the rest of the proof unchanged.

For example in DAXVVAAV with $u_1=u_2$ and $u_6\ne u_7$, put an endpoint at the node for 6,7 and the opposite endpoint at $u_1$. The two required menus follow from sites 1 to 6 and 1 to 7. In DAAVVXAD with $u_7=u_8$, use a proper left pair and the opposite terminal $u_8$. Sites 2 and 3 give the required menus to 8 and site 1 gives it to 7. Each instance increases the left side of (1) by one.

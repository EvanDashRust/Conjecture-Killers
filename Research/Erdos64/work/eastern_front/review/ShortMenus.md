# Joint restrictions on the short paths

**Written results with finite certificates, 27 December 2026.** Use the unrestricted order and then size minimum, and the assignment and original prices of [ShortDeficits](../incidence/ShortDeficits.md). The letter $T$ denotes its local cost. We obtain three restrictions.

1. Every acyclic clean single of $T=1$ has one of fourteen words. The class $W$ of [ProtectedSupply](../parity/ProtectedSupply.md) is empty. In particular the five surviving words with $g=2$ all admit extra four-edge weight via formal centers.
2. A new forest inequality combines those five words, some of the tight eight-site paths, the seventeen-site paths and any other regions using the same menu rules. Two formal incidence vertices can come from a **single common interior**, even when its long passages cannot be used simultaneously.
3. For exceptional acyclic clean singles of positive cost, the local price $Y_i$ in ShortDeficits (5) obeys $Y_i\le5T_i+\mathbf 1_{T_i=1,\ g_i=2}$. The last unit can be paid for from the extra four-edge weight. This is a local strengthening, leaving other classes to be addressed in a global density proof.

These proofs use [Passage](../menus/Passage.md) for the terminology and the virtual-center rule. The scripts are finite checks, with no claim of graph-level Lean verification.

## 1. Clean singles at cost one

A clean acyclic single consists of a path of $s=3K+r$ cubic sites assigned to one owner. Its endpoints each have two high contacts, the other sites one each. A, V, D, X mean respectively a free contact only, the owner only, both, or neither, ignoring foreign owners. Fix one free high contact at each A or D. The letters need not specify their actual identities. All other high vertices are distinct from the sites. Use [Clean](../parity/Clean.md) for the projections $f,g$, the ordinary marked triple maximum $M$, and the allowance of binary endpoint configurations through order three in $g$.

By [ProtectedSupply, Section 2](../parity/ProtectedSupply.md#2-exceptional-singles), $T=1$ on such a path forces $r=2,\ C=1,\ X=d-1$ with $d=1,2$ dual ends, $M=K$ and $f+g=K$. Thus $g\le2$ from $f\ge M-2$. The following list up to reflection is exhaustive. The last column is a guaranteed additional weight at scale four, in a separate simultaneous comparison.

|Word|$f$|$g$|Extra|
|---|---:|---:|---:|
|DV|0|0|0|
|AAAVD, AVAAD, DAAAV, DAAVV, DAXVD, DVAAV|1|0|0|
|DAAVVAAV|1|1|0|
|DAAVVXAD|1|1|1|
|AAVVAAVVAAD|1|2|1|
|AVVAAVVAAAD, AVVAAVVAAVD|1|2|2|
|AAAAAVVAAVVAAD|2|2|1|
|DAAAVVAXVVAAVD|2|2|1|

Both surviving words with $g=1$ have owner contacts at both ends, proving the assertion about $W$.

### Finite verification

There are at most three disjoint intervals each consisting of seven consecutive marked sites. Indeed if four existed there would also be four including a full end interval starting from a dual. For $d=1$ all sites are marked. For $d=2$ the one X separates at most two runs, each starting from a dual, and one may pack from the ends. The selected end interval has free contacts at both ends, since a second owner contact six steps from the dual gives an octagon. It is a direct route at length eight. Each remaining marked interval gives either a direct route or a three-site leg between the owner and a free terminal by square exclusion. Two or three disjoint legs give one or two units by the original leg argument, and direct routes remain disjoint from these choices. The sum would be at least three units at length eight, impossible. Counting the residual runs gives $s\le27$ at $d=1$ and $s\le34$ at $d=2$.

[check_short_singles.py](check_short_singles.py) orients the dual at the first end, includes the second when required, and tests all owner masks with at least two contacts excluding distances $2,6,14,30$. At two duals choose any internal X outside this mask. All letters are now determined. The first tests use $f\ge K-2$, the maximum packing of triples with free ends, and at two duals the route joining their two free contacts via the owner in addition to triples avoiding those ends. At order five a free central site and two dual ends give a three-terminal label. Each ordinary interval packing uses the earliest finishing rule. At length eight test the disjoint direct intervals and the disjoint legs, including choosing one direct interval and the remaining compatible legs. Reject any word with these bounds already contradicting $f+g=K$.

For every surviving word test the first binary order at length eight that would contradict equality. The script uses the search routines from Clean. It verifies every needed zero moment and each witness path separately, including disjointness within a state. On the residual words it checks a matching lower bound for $g$ as well. Thus even if there are more choices, equality requires the displayed values. See the [mask and endpoint receipt](check_short_singles.txt).

### Virtual centers at four

The following sets of sites have all pair passages of length eight between their free contacts. A repetition would give a forbidden physical octagon.

|Word|Sites|Additional disjoint triple|
|---|---|---|
|AAVVAAVVAAD|1,5,6,9| |
|AVVAAVVAAAD|1,4,5,8,9| |
|AVVAAVVAAVD|1,4,5,8,9| |
|AAAAAVVAAVVAAD|5,8,9,12|1,2,3|
|DAAAVVAXVVAAVD|2,3,7,11,12| |

Use a private formal center on each set at scale four. Its degree minus two is the net weight. The additional triple in row four avoids every passage because no owner contact or chosen site lies among the first three sites. On DAAVVXAD use a real star centered at the free contact of site 1 and with leaves at 3 and 8. The center-to-leaf passages of length four and the leaf-to-leaf passage of length eight are all within the region. The latter need not use the high contact of site 1 as an internal vertex. These assertions are checked by [check_short_menus.py](check_short_menus.py). For sites $i<j$ the direct length is $j-i+2$ and any owner-neighbor positions $x,y$ with $\max(i,x)<\min(j,y)$ supply length $4+|i-x|+|j-y|$.

These choices use disjoint internal regions between groups, each private formal center replacing at most one omitted owner in the terminal count. They are therefore compatible with each other, the seventeen-site four-edge choice of Passage, and the remaining original four-edge choices elsewhere. Let $L$ count cost-one acyclic clean singles with $g=2$, $L'$ those of these with five sites in the star and original $f=1$, and $R$ the number of DAAVVXAD at cost one. Write $N$ for the tight seventeen-site count. At the original prices we conclude
$$
                      F=2t-\sum f_i\ \ge\ 2\varepsilon+N+L+L'+R .       \tag{1}
$$
This comparison need not be made in the same projection as any separate supplier test. For instance the unsimplified bound of ShortDeficits directly gives
$$
             3(71n-38e)\ge17\rho+17j+129\varepsilon+9(N+L+L'+R).
$$

## 2. Several incidence vertices supported by one region

The two-block shortcut and the menu $\{3,6,7,10\}$ were obtained independently in [MenuForest](../projection/MenuForest.md). That note also treats some further rows and [MenuQuotient](../projection/MenuQuotient.md) proves a contraction theorem. Here the point of the different common palette is to incorporate all five cost-one rows with $g=2$ at the same time.

Consider any finite simple graph without a dyadic simple cycle and a set of distinct terminals. A region consists of a private set of internal vertices disjoint from every terminal. Regions are disjoint from one another. A passage joins two distinct terminals by a simple path with interior in the region. The available lengths form its menu. Any menu containing one of the following sets is called strong in this section.

|Index|Lengths|
|---|---|
|1|3,6,7,10|
|2|4,6,7,10,11|
|3|5,6,7,8,9,12,13|
|4|5,6,9,10|
|5|6,7,8,9,10,11,12,13,16,17|
|6|6,7,8,9,10,11,13,14|
|7|6,7,8,10,11,12,14,15|
|8|7,8,9,11,12,13,15,16|

Associate to the region disjoint subsets of terminals called blocks, each of size at least two. Require a strong menu on every pair within each block. Between two different blocks of the same region require a menu containing $6,7,8$. A region may have just one block. Draw a bipartite graph joining each block to its own terminals.

**Theorem.** This bipartite incidence graph is a forest. In particular if $c$ counts its connected components including isolated terminals and $t$ is the terminal count,
$$
                       \sum_{\rm blocks} (|P|-1)=t-c .                 \tag{2}
$$
The same applies to every selected subfamily on the union of its ports.

**Proof of the length assertions.** Any list of two or more strong menus has an attainable dyadic sum. For lengths two through five, try all multisets of the eight specified templates, respectively $36,120,330,792$ cases. The first part of [check_short_menus.py](check_short_menus.py) verifies the assertion by exact sumsets. Each length-five list moreover supplies a full integer interval $[u,2u]$ with $u\ge15$. Every template has consecutive gaps at most three and maximum at least twice the minimum. Adding the next template therefore preserves a full interval of at least this width whose upper endpoint is at least twice the lower endpoint. This proves the assertion for all longer lists.

With exactly one menu containing $6,7,8$ and at least one strong menu the assertion still holds. Start with $[6,8]$ and add the strong templates, writing $a_i,b_i$ for their respective minima and maxima. The resulting sums include all integers in
$$
                 [l,2l-4+\sigma],\qquad
                 l=6+\sum a_i,\qquad \sigma=\sum(b_i-2a_i).
$$
Indeed the initial interval has three integer points, sufficient to span every gap. If $\sigma\ge2$ the upper endpoint is at least $2l-2$, which suffices. Otherwise all the $a_i$ equal five, by the table. Then $l-1$ is divisible by five and cannot be a power of two. If $l$ itself is not dyadic, the largest smaller power is at most $l-2$, and its double is in the interval. This proves the second assertion.

**Proof of the forest property.** A simple incidence cycle with distinct physical regions would give a prohibited simple physical cycle by the first length assertion. If a region occurs twice, choose a shortest cyclic segment between two occurrences of a common region. The intervening blocks lie in distinct other regions by minimality of this segment. There is at least one intervening block since the two terminal sets in the common region are disjoint. Take the chain of passages on this segment between the exiting terminal of the first occurrence and the entering terminal of the second. Close the chain by one passage in the common region, using the second length assertion. The chain has distinct terminals, including its two distinct ends, and all route interiors lie in different regions. Hence it gives a simple dyadic physical cycle. This proves (2). No simultaneous choice of two intersecting passages within a region is presumed.

### Application to clean singles

Use the free high vertices as terminals, and the sites and owner of each selected group as one region. For each actual partition of the free sites by coincidence of their chosen contacts, merge the menus by taking unions over pairs representing the same pair of terminals. A pair of sites with an available power of two must lie in different parts. The checker enumerates all partitions satisfying these exclusions, even if further constraints could rule some out. It computes the largest clique of strong pairs in the merged graph as a possible block, with weight one less than its order.

There is a second option at VAAVVAAV and DAXVVAAV. Use the disjoint sides $(2,3),(6,7)$ in the first word and $(1,2),(6,7)$ in the second. A side with two distinct contacts has menu 1. Each pair from opposite sides admits $6,7,8$. Thus one can count both noncollapsed sides as separate blocks despite the shared owner. In particular at VAAVVAAV we obtain one unit per noncollapsed side. At DAXVVAAV the pair $1,6$ has $[5,10]$ and always supplies a block if both sides collapse.

The following table gives the counts of partitions by certified weight. Use the larger of the two options when available. All entries were obtained with the same eight templates. See the [receipt](check_short_menus.txt).

|Word|Total partitions|Weight and frequency|
|---|---:|---|
|VAAVVAAV|4|$0(1),1(2),2(1)$|
|DAXVVAAV|4|$1(3),2(1)$|
|AAVVAXVD|4|$0(2),1(2)$|
|AAAAAVVAXVD|61|$0(14),1(39),2(8)$|
|DAAAVVAAVVXXVVAAD|9|$5(6),6(3)$|
|AAVVAAVVAAD|8|$2(8)$|
|AVVAAVVAAAD|4|$2(4)$|
|AVVAAVVAAVD|3|$2(3)$|
|AAAAAVVAAVVAAD|208|$2(56),3(118),4(34)$|
|DAAAVVAXVVAAVD|6|$3(3),4(3)$|

Consequently with $H_D$ counting tight DAXVVAAV, $L_D$ counting the last row at cost one and $v_*$ counting noncollapsed sides in tight VAAVVAAV, we have
$$
                 \boxed{5N+2L+L_D+H_D+v_*\le t-\varepsilon.}        \tag{3}
$$
This joint bound can include all the positive rowwise improvements as well. The separate test of Passage gives $6N\le t-\varepsilon$ on its own. The proof above deliberately uses a different common set of menus. For example length sets $\{3,6,7,10\}$ and $\{3,7,8,11,12,15,16\}$ cannot simply be combined in one unrestricted palette. Their two-term sumset misses every dyadic. The obstruction is already present at two passages.

## 3. The remaining clean prices

Use the exceptional charge $\theta=h'_i-\eta_i$ of [ProtectedSupply](../parity/ProtectedSupply.md). In an acyclic clean single,
$$
   Y=2d+10C+6-6r+2\theta,\quad
   T=8C+4+d-6r-X,\quad
   X\le3\nu+2-r,\quad
   \nu=M-K+X\le C.
$$
Also $d=0$ forces $\nu\le C-1$. Let $\lambda$ indicate a contribution to $L$. For positive cost we have
$$
                         \boxed{Y\le5T+\lambda.}                      \tag{4}
$$
Here are the inputs beyond ShortDeficits.

* At $T=1$ the classification above gives $\theta\le-X$ and improves this to $\theta\le-2-X$ when $\lambda=0$.
* At $T=r=2$ we have $X=8C+d-10\le3\nu$, forcing $C=1,d=2,X=0$. Thus $M=K$ and $f+g=K+1$. If $f\ge K$ the group is in $A_0$. If $f\le K-2$ it is in $G_0$. The remaining chance $f=K-1,\ g=2$ is impossible. Indeed the same four-interval argument gives $s\le27$. Use both dual ends and no X, and apply the previous mask and binary tests with the new thresholds. Thirteen words of order 14 and one of order 17 survive the interval tests. Every one admits binary order three, by the second part of the [short-singles check](check_short_singles.py). Hence $\theta\le0$.
* At $C=2,\ X=6,\ r=2$ we have $d\ge1,\ \nu=2$ and claim $g\ge1$. Then $f-M+2=d+C-\nu-g\le d-1$. Since the positive remainder and X give one designation, this proves $\theta\le2d-3$.

For the claim, equality holds in $X\le3\nu+2-r$. Take $M$ hit sites meeting every triple with marked ends. Such a set exists by taking the last site of the earliest finishing triple, discarding the intervals hit there, and repeating. The selected intervals are disjoint. Outside these hits every vertex has at most one neighboring mark outside the hit set. Count incidences from marks along the path. With $s$ sites there are at least $2(s-X)-2$ such incidences, and at most $s+3M$. Indeed one counts at most one at each nonhit vertex from nonhit marks, at most two at each hit vertex from nonhit marks, and at most two per hit mark. Substitution of $s=3K+2,\ M=K-4$ shows equality.

It follows that both ends are marked, all hits are internal marks with both neighbors nonhit marks, and every nonhit vertex has exactly one nonhit marked neighbor. Thus the X sites occur in adjacent pairs, since none is adjacent to a hit and each has exactly one X neighbor. In each marked run the nonhit marks form adjacent pairs, separated from the next pair by exactly one hit. There are four runs, each of order $2\bmod3$.

Suppose $g=0$. Two disjoint seven-site marked intervals are impossible by the direct or leg argument. Thus the four marked run lengths lie in $\{2,5,8,11\}$, with at most one exceeding five. The last part of the short-singles check orients the first site as dual, and also the last when needed. It enumerates these run lengths, then all assignments of the remaining marks to owner or free contacts subject to the owner-distance exclusions and no direct eight-edge route. Test all further eight-edge routes through the owner. Only DVXXVVXXVVXXVV and DAAVVXXVVXXVVXXVV survive, each with one dual. Even the free-end triple count already gives $C\ge3$ on both. This proves the claim.

For the other inputs use $T\ge2(1+C-r)$ and the price bounds of ShortDeficits. In general $\theta\le4$, improved to two if $C+d-\nu\le1$, with either bound reduced by one for $r>0,X>0$. The [arithmetic check](check_short_bounds.sh) proves (4) with these hypotheses. In particular, in the unsimplified global comparison of ShortDeficits, if $T_{\rm clean}$ sums positive costs over acyclic clean singles, (1) and (4) together yield
$$
 6(71n-38e)\ge34\rho+34j+258\varepsilon+T_{\rm clean}
                              +18(N+L'+R)+17L .
$$
The positive cost of every such clean single is therefore charged in this estimate, even if it was absent from the earlier bound.

## Reproduction

Run from this directory with Python 3 and the Lean toolchain on the path.

~~~sh
python3 -B check_short_singles.py | diff -u check_short_singles.txt -
python3 -B check_short_menus.py | diff -u check_short_menus.txt -
bash check_short_bounds.sh | diff -u check_short_bounds.txt -
~~~

The first script imports the path and binary search procedures of Clean. Its owner-mask search and final witness checks are separate. The menu test uses Python's standard library only. The [Lean receipt](check_short_bounds.txt) covers conditional arithmetic. None of these checks asserts existence of a compatible minimum graph.

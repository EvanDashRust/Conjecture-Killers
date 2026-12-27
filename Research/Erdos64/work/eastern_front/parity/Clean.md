# The clean paths at the $43/23$ threshold

**Written theorem with finite certificates, 27 December 2026.** This sharpens the local equality analysis in [PhaseTree](../incidence/PhaseTree.md). The new tools are a simultaneous charge against unused four-edge capacity, and the [binary endpoint rule](Configurations.md). In particular a clean path of order one modulo three attaining local equality in a single group has exactly four vertices. Four-terminal configurations eliminate the last two words of order thirteen. The results here concern an unrestricted minimum.

## 1. Statement

Use [WholeComponents](../WholeComponents.md) for the owners, the clean group convention, the charge $\delta$ and the projection bounds. Use [StrictGap](../StrictGap.md) for the four-edge weight $f$ and [PhaseTree](../incidence/PhaseTree.md) for the eight-edge weight $g$ and the local terms
$$
 C=2-K-u+X+f+g-d,\quad D=1+C+2\delta-r,\quad
 T=8C+4+d+(2+10\delta)w-6r+6(u+L)-a-X.
$$
Here $X$ counts sites with no contact to a free high vertex or the group's owner, $d$ counts sites with both sorts of neighbor capped at two, and $w$ is the double-owner indicator. A group is tight when $T=0$. Write $x,y$ for the spare capacity below $2h$ of the two- and four-edge projections on all high vertices, with the four-edge base weight $\sum (K+u)$. At a double owner $v$, let $b_v$ count its neighbors in $L_2$, and put $\delta_x=(2-b_v)_+$, $\delta_y=\delta-\delta_x$. At singles the charges are zero. Keep the global nonnegative differences
$$
 E_x=x-\sum\delta_x,\quad E_y=y-\sum\delta_y,\quad E=E_x+E_y,\quad
 F=2t-\sum f,\quad B=2t-\sum g
$$
where $t$ counts free high vertices.

Enlarge $g$ on clean singles by allowing the orders through three proved by the binary endpoint test below on the free terminals of that group. This is a local option. Different groups have disjoint interior regions, including their own distinct owners. Ordinary labels are binary arrays of the same weight, with zero and each available pair as states. Combine the chosen arrays as in [Configurations](Configurations.md), keeping any owners promoted to extra terminals in other groups. The union of the terminals lies in the high set, which has size at most $n/3$. This proves the same eight-edge budget, with two units deducted for each owner promotion as before. If there are no terminals there are no active labels. Increasing $g$ increases $C,D,T$, and preserves the needed lower bounds on these quantities. No cycle of mixed lengths is used.

Consider only **acyclic clean groups**, so the one or two assigned cubic components are whole paths with two $L_2$ endpoints and interior sites in $L_1$. In particular $a=u=L=0$. Mark the sites by A for free, V for the owner, D for both, and X for neither. A or V at an end may also have a second free contact or a contact to another owner, consistent with the indicated type. In a single tight group the following table is exhaustive up to reversal. The values are necessary for equality.

|Word|$f$|$g$|$M$|
|---|---:|---:|---:|
|DAAD|1|0|1|
|AAVVA, VAAVV|0|0|1|
|AAXVD, AVXAD, DAXVV, DVXAV|0|0|1|
|VAAVVAAV|0|1|2|
|AAVVAXVD, DAXVVAAV|0|1|2|
|AAAAAVVAXVD|1|1|3|
|DAAAVVAAVVXXVVAAD|2|2|4|

Here $M$ is the maximum number of disjoint triples with marked outer sites. A double tight group of charge one consists of DAAD and AAVVA, with $f=g=1$. Every other tight double group in this acyclic clean class has charge zero. Their number $j_0$ satisfies
$$
 \boxed{j_0\le E_y-2\varepsilon,\qquad\varepsilon=\mathbf1_{t>0}.} \tag{1}
$$
Thus these latter doubles have a positive cost even though their local term vanishes.

## 2. Remainders

For clean groups the inequality of [EndpointExposure, equation (2)](../incidence/EndpointExposure.md) gives $T\ge2D-2w$. If $D=1$ in a double, then $r=C+2\delta$ and equality would require $X=2C+6+d-2\delta$. But summing the individual path bounds gives $X\le3C+4-r=2C+4-2\delta$. Thus tight groups in the stated class have $D=0$.

In a single, $r=1+C$ is one or two. At remainder one, $C=0$, so every site is marked by the protected-position improvement. Equality forces $d=2$ and $f+g=K$. At remainder two, $C=1$, $X=d$ by equality and $f+g=K-1$.

In a double, $r\le1+2\delta$ gives $C=0$, $r=1+2\delta$ and $\delta=0$ or $1$. As in [VirtualZeros, Section 3](../incidence/VirtualZeros.md#all-components-clean), the owner meets both ends of a whole path $P$ of remainder one. They are the owner's only $L_2$ contacts, both dual. Indeed at charge zero any positive component must contain the two $L_2$ contacts, and the spoke charge excludes remainder two. At charge one and $r=3$ both components are positive. The possibilities $b_v=0,1,3,4$ all cost two in the double charge, as do two $L_2$ contacts on different paths or two on the remainder-two path. A positive component is fully marked. Having no dual would imply $C\ge1$ by the leg bound. With one dual, start the packing at that end of $P$. The first triple can serve as a leg and also has both ends free, which again forces $C\ge1$ by the improved leg bound. Thus $d=2$. The second path $Q$ contains the two $L_1$ contacts of the owner. In the two cases equality requires
$$
 \begin{array}{c|ccc}
 \delta&|Q|\bmod 3& X & f+g\\ \hline
 0 &0&2& K-2\\
 1 &2&0& K
 \end{array}
$$
We have used that $P$ has order at least four, since a whole cubic path has at least two vertices.


## 3. Double groups

A leg uses three consecutive sites of a path to join the owner to a free vertex with four edges. Put $b=K-X$. Path $P$ supplies all its base triples on free contacts, with the first triple also a leg. Whenever $Q$ has a leg, $g\ge1$. If it has two disjoint legs then $g\ge2$, by combining all three at the owner. These are the two- and three-terminal choices at length eight. The extra triple on $P$ used for this argument can be used independently of the four-edge packing.

We will also use the following observation. If $Q$ has a leg and $f\ge b-1$, then $g=1$ and $P$ must be DAAD. Its order cannot be seven, since with the owner it would give an octagon. At order at least ten, a direct route on its first seven sites and the leg on its last three sites paired with the leg on $Q$ give two disjoint eight-edge routes. Here all sites of $P$ have free contacts since its only owner contacts are dual.

### Charge one

Write $s=|Q|\equiv2\bmod3$. Its two interior owner contacts force $s\ge5$. Any such contact gives a leg, since some site two places away exists and has to be free by square avoidance. A full packing of $Q$ can protect one of these two positions from being a triple end, so $f\ge b-1$. The observation applies.

If the two positions were nonadjacent we could protect both and get $f\ge b$, impossible. We use here the two-position argument in [EndpointExposure, Section 3](../incidence/EndpointExposure.md#3-local-arithmetic-and-the-tight-path). For positions $i<j$ split after a position congruent to one modulo three in $[i,j)$ and protect one in each part. If there is no such split, $i\equiv2$ and $j=i+2$. Tile through $j-1$, skip $j$ and tile the remainder.

For two adjacent positions, unless they are 2 and 3 up to reversal, outward triples give two disjoint legs. So take positions 2 and 3. If $s\ge8$, the free sites $Q_1,Q_7,P_1$ give a three-terminal label. The six-edge paths between sites are the interval $Q_1$ through $Q_7$, the route $Q_1,Q_2,v,P_4,P_3,P_2,P_1$ and the route $Q_7,Q_6,Q_5,Q_4,Q_3,v,P_1$, with $v$ the owner. Adding the two free contact edges gives eight in each case. Equal contacts would yield a physical octagon. This contradicts $g=1$, forcing $s=5$ and the claimed pair.

### Charge zero

Write $|Q|=3k$. Exactly two sites are unmarked. Since $C=0$, its maximum marked packing has weight exactly $k-2$. We first show that the two holes are at $3j,3j+1$ for some $1\le j<k$.

Both must be outer sites of distinct triples in the consecutive tiling. Otherwise discarding at most one triple suffices. For holes at $i<j'$ in these distinct triples, leave the first out if $i\equiv1$ and put it in the middle of a triple if $i\equiv0$. Leave the second out if $j'\equiv0$ and put it in the middle if $j'\equiv1$. The prescribed blocks are disjoint except when the holes are the adjacent pair claimed. Filling the remaining intervals with triples gives $k-1$ marked triples. In detail, if both are omitted the intervening interval has remainder one and the others have remainder zero. If both are middles, the three remaining intervals each have remainder one. With one middle they have total remainder two. This proves the assertion.

On either side of the two holes we now have a fully marked interval of order two modulo three. The base triple counts of these intervals sum to $k-2$. We claim that at most one of the two owner contacts in $Q$ is an outer site in the **original consecutive tiling of all $3k$ sites**.

Suppose both were outer sites there. Neither is on an interval of order two. In such an interval the only potential interior contact would be at position 2 from an extreme, a middle site of the original tiling. Thus each of the contacts can give a leg on its interval. Protect one of the contacts on its interval, so $f\ge b-1$, $g=1$ and $P$ is DAAD by the observation. If the contacts are on different intervals protect both independently, or on the same interval at nonadjacent sites use the two-position argument to protect both. Either gives $f\ge b$, impossible.

Reverse $Q$ if necessary so that the two adjacent contacts are in its left interval, which has length $3l+2$. Since both were outer sites in the original tiling, they are at $i,i+1$ with $i$ a positive multiple of three. For $i<3l$ two outward legs are disjoint, a contradiction. At $i=3l$, the holes are $i+3,i+4$. Use the free sites $Q_{i-1},Q_{i+5},P_1$. The first two are joined by a six-edge interval. The other two paths are
$$
 Q_{i-1},Q_i,v,P_4,P_3,P_2,P_1,\qquad
 Q_{i+5},Q_{i+4},Q_{i+3},Q_{i+2},Q_{i+1},v,P_1 .
$$
All three alternatives are simple, and the holes may be internal sites. As above $g\ge2$, the final contradiction.

To obtain (1), use this original tiling on each such $Q$ in the projection on all high vertices. At an $L_2$ endpoint use a neighbor outside the doubles as usual. In addition to the deletions giving $\sum\delta_y$ in [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost), delete these $j_0$ owners. Each now costs at most one incidence and removes two units of budget. Their groups are disjoint, and they have no exterior contacts. The original extra spoke routes cannot lose an end to a different double owner. Keeping all free vertices proves (1).


## 4. Single groups

Let the length of the path in sites be $s=3k+r$. A seven-site interval of marks supplies a direct eight-edge route if both ends have free contacts. Otherwise it supplies a leg by taking three sites from an end meeting the owner. The site two steps from that end is free by square avoidance. Disjoint intervals give disjoint direct routes, and any two or three intervals supplying legs also give one or two additional units, respectively, through the owner. The direct routes avoid the owner.

* At $r=1$, $M=k$ and $f\ge k-2$, so $g\le2$. At $s\ge28$ take four disjoint seven-site intervals, starting at the first site. The first is direct since site 7 cannot meet the owner by octagon avoidance. With at least one direct route, the four intervals guarantee three units. Thus $s\le25$.
* At $r=2$, $X=d$. At $d=0$ and $d=1$ we have $M=k$, using protection on the single hole if needed. Hence $g\le1$ and three disjoint marked seven-site intervals are impossible. This gives $s\le20$ for $d=0$ and $s\le27$ for $d=1$, since two marked runs with at most two complete intervals between them have total order at most $14+12$. At $d=1$ orient from the dual end. The hole must be site 3. Otherwise the first triple is a leg with both ends free. The remaining path also has remainder two and admits a full tiling protecting the hole if it is there. Thus $f+g\ge k$ by the convertible-leg improvement, impossible.
* At $r=2,d=2$, the two holes must be adjacent, since otherwise they can both be protected, giving $M=k$ and $C\ge M-k+X=2$. Also $M\ge k-1$ so $g\le2$. At $s\ge15$ at least one of the seven-site end intervals is wholly marked and direct because the dual ends forbid an owner contact six positions away. The two adjacent holes cannot meet both end intervals. Starting at an intact end gives a direct interval within a maximum collection of disjoint marked seven-site intervals. Four intervals would then give three units as above. Hence the two marked runs and two holes give $s\le21+12+2=35$. This bound already holds for $s<15$.

The [first check](clean_candidates.cpp) lists all owner masks with at least two contacts, excluding gaps of $2,6,14,30$, each a forbidden cycle via the owner. For $r=1$ both ends are dual. At $r=2$ it uses the indicated hole rules for each $d$. It tests the four-edge lower bounds in StrictGap, an eight-edge packing of direct intervals, a label via the maximum number of disjoint legs capped at three, and a direct interval together with disjoint legs avoiding it. All interval packing numbers use the earliest-finishing greedy algorithm. At a fixed length one may exchange the first interval of any optimal packing for the one finishing earliest. This first check leaves 31 words up to reversal.

For each survivor the [second check](check_clean.py) lists all six-edge paths between free sites in the union of the chain and its owner. The corresponding eight-edge routes on free high terminals have one more edge at each end. The coordinates refer to sites, with one fixed free contact chosen for each. The algorithm builds every attainable configuration of endpoint sites by adding paths whose seven-vertex interiors are disjoint from those already used. The receipt gives the states of a binary moment certificate excluding 19 further words. Each line following an exclusion gives **one state**, consisting of one or more paths that are simultaneously realized. Zero in a path denotes the owner. The empty state is implicit. Every certificate is also checked by direct summation over all subsets of fewer coordinates than the stated weight. For example the word DAAAVVAAVVAAD admits the six individual pairs on a quartet and one simultaneous perfect matching. This adds three at length eight, while $f\ge2$ and $f+g=4$ would be required.

The remaining 12 words are precisely the table in Section 1. The second check verifies the stated lower bound on $g$ for each and computes the lower bound on $f$. Their sum exhausts the target so neither can be larger in a tight group. The table is a necessary condition only. It does not assert existence of any counterexample with the listed words.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic clean_candidates.cpp -o /tmp/clean_candidates
/tmp/clean_candidates | python3 -B check_clean.py | diff -u check_clean.log -
~~~

The [receipt](check_clean.log) includes each order's number of masks tested and number retained after the interval checks. The [binary budget](../Lean/Eastern/Parity.lean) is a graph-level Lean theorem. The word generation, certificate verification and tight-group arguments are separate finite checks and written proofs.


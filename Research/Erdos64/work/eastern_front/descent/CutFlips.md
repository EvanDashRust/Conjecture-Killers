# A descent test using sixteen changes of a cut

**Written conditional density result.** Use the unrestricted minimum of [FourteenPoints](../incidence/FourteenPoints.md). In its reduced comparison write $h',b'$ for the order and size of $E'$, $W'$ for the weight of the four-edge labels, $x'=2h'-b'$, and
$$
                    D=W'-5h'+2b'=W'-h'-2x'.
$$
Assume $h'>0$. The next estimate works for **every** bipartition of the $h'$ vertices. It charges nothing for large crossing degrees. It can replace the large-center correction of FourteenPoints when a suitable cut exists.

Write $d_v$ for the number of $E'$-neighbors across the cut. Let $B$ be the sum of the four-edge weights **retained inside the two sides**, restricting each ordinary label to each side separately. Thus a pair across the cut contributes zero and a triple meeting both sides contributes one. Put
$$
 s=\sum_v(2-\phi(d_v)),\qquad L=\sum_{v:\ d_v=2,3}d_v,\qquad
 \phi(d)=\min(2,(d-1)_+),\qquad Q=\sum_v(4-d_v)_+ .
$$
Then
$$
 \boxed{2D\le 15s+L-4x'-32-12B\le10Q-4x'-32-12B.}             \tag{1}
$$
In particular if $10Q\le a+x+\rho+4x'+32+12B$, the density $e\le28n/15$ follows by [FourteenPoints, Section 6](../incidence/FourteenPoints.md#6-summation-and-open-term). If $h'=0$ the correction $D$ is already zero.

Combining (1) with [MergedMarks (2)](../projection/MergedMarks.md) gives a necessary cut condition for a violation. Here $h$ is the original high count. Every such cut must satisfy
$$
              90Q> 2h+4x+41\rho+36x'+376+108B.                  \tag{2}
$$
Indeed a violation gives $9a+5x>2h+32\rho+88$ and $10Q>a+x+\rho+4x'+32+12B$. The argument does not prove that a cut with the required small deficit always exists.

## 1. Projections on each side

The proof requires only the following data. Every edge of $E'$ is a physical two-edge path, the interiors are disjoint and avoid all terminals. The ordinary labels of weight $W'$ have two or three terminals, all their pair choices have length four, and interiors are private to each label, outside the terminal set and avoiding every two-edge interior.

For a side $A$, restrict the four-edge labels to $A$, with weight $(j-1)_+$ on $j$ retained terminals. For every vertex $v$ of the other side select up to three of its $d_v$ neighbors in $A$ and use one additional label of weight $\phi(d_v)$. A passage joins two neighbors by their private two-edge paths through $v$. Even when two such centers are adjacent, their chosen two-edge paths are distinct because only crossing edges are used. All other disjointness follows from the stated data.

This is a uniform projection at length four. To recall its descent, the [binary endpoint argument](../parity/Configurations.md) gives weight at most $2|A|-2$ if $A\ne\varnothing$. A violation selects a nonempty graph on occupied terminals, with each label used for at most one pair, having at most one vertex of degree one or two and all remaining degrees at least three. The graph is simple, since parallel edges lift to a forbidden octagon along two paths with private interiors. Every simple cycle lifts at factor four and therefore none is dyadic. Prune a sole leaf if necessary. In the presence of one bivalent identify just that vertex between two copies. Its degree becomes four, all other degrees are at least three and simplicity is preserved. Every simple cycle stays in one copy. The resulting order is at most $2h'-1<n$ since $h'\le h\le n/3$, contradicting minimality. This is the reason for using only three leaves even if the center has large degree.

Applying the bound to both sides gives, for every cut,
$$
                         B+\sum_v\phi(d_v)\le2h'-2.               \tag{3}
$$
If both sides are nonempty one may subtract four instead of two. The two projections are independent tests.

## 2. A sparse graph for choosing the changes

At each vertex of crossing degree at least four, designate four of its opposite neighbors. On the full set of $h'$ vertices form an auxiliary simple graph by joining all six pairs of each designated quartet. Also join each pair occurring as a crossing **two-terminal** four-edge label. The graph is 16-colorable.

Indeed, intersect any vertex set $U$ first with one side of the original cut. Each quartet contributes at most $\binom j2\le3\phi(j)$ edges there when $j$ members survive in the intersection. The sum of $\phi(j)$ is at most twice the intersection size, by the additional labels in Section 1 on just those terminals. Apply this to each side, yielding at most $6|U|$ quartet edges inside $U$. The two-terminal labels inside $U$ number at most $2|U|-2$ for nonempty $U$, by the same ordinary projection on $U$. Thus every nonempty induced subgraph has fewer than $8|U|$ edges. Remove vertices of degree at most 15 successively and color in reverse order.

## 3. Change each color once

For each of the 16 colors interchange the sides of its vertices, starting from the original cut each time. Empty colors are allowed. Sum (3) over the resulting cuts.

A crossing pair label becomes internal twice, since its endpoint colors differ. An internal pair stays internal at least 14 times. A split triple contributes at least one in each cut. A monochromatic triple contributes two except for a possible loss of one at each of at most three colors. Altogether the sum of the new internal weights is at least
$$
                               2W'+12B.
$$
Each vertex of $d_v\ge4$ contributes two whenever its own color is unchanged, since at least three designated neighbors remain across the cut. For $d_v=2,3$, again ignore its own color. Among the other colors the total drop from $15\phi(d_v)$ is at most $d_v$, as each original crossing neighbor moves only once and losing one neighbor costs at most one. Other vertices give a nonnegative contribution. Thus
$$
                2W'+12B+15(2h'-s)-L\le16(2h'-2).
$$
This proves (1) by the definition of $D$ and $15(2-\phi(d))+d\mathbf1_{d=2,3}\le10(4-d)_+$. There is no assumption that a high-arity center realizes two simultaneous passages.

The [finite check](check_cut_flips.py) tests the local label and center estimates on all relevant color assignments, restricting high degrees to four designated neighbors. It does not verify the graph descent or the existence of a good cut.

~~~sh
python3 -B check_cut_flips.py | diff -u check_cut_flips.log -
~~~

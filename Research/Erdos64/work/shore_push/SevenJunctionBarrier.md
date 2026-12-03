# Every saturated six-tip shell of order at most seven forces a dyadic

Puncture one terminal of each of the two distinct collared donors.
Write their lateral pairs as $a,b$ and $d,e$ and their respective
surviving terminals as $s,t$. Identify any selection of tips, then add
an arbitrary simple shell graph on the resulting junctions and fresh
vertices. Its order $n$ is the number of junctions plus the number of
fresh vertices. Assume $n\le7$, that every singleton junction gains an
edge, and that each fresh vertex has degree at least three. Multiple-tip
junctions can have shell degree zero. For equal-order original donors
of order $m$, the physical order is $2m-8+n$, so this is exactly the
strictly-smaller budget. In the locally cubic collared examples every
tip has physical degree two after puncture, and no two exposed tips
are physically adjacent or share a private neighbor after puncture.
Thus a singleton tip requires an added shell edge to restore degree
three and identifications alone restore degree at a multiple-tip
junction. This argument concerns these boundary-only surgeries on the
modified examples, which still have interior degree-two sites.

Use the theta$(2,3,4)$ terminal collars and the $K+2$ long-arm detours
(dyadic $K\ge64$). The following facts about their private physical paths
suffice. All paths used avoid every unused tip of the same donor.

* Between two laterals of the same donor, lengths $3,4$ are available.
  For a surviving terminal and either lateral the available lengths
  include $S-1$, where $S$ is that donor's original menu. The long
  intervals in $S$ include $[3K,4K+2]$ or $[15K,16K+2]$, respectively.
  The second donor also has $13K-1$.
* A shell connection between a terminal and one of its own laterals
  closes to a dyadic: any simple shell route has length $0$ to $6$, and
  the long interval supplies its complement to $4K$ or $16K$.
  A same-shore lateral connection of length zero or one closes to $4$.
* Suppose two selected disjoint shell links match two tips in one donor
  to two in the other. A link can have length zero when its ends are
  identified. If their total length $j$ is at most two, any prescribed
  pair of port types gives a dyadic. With two lateral pairs, use lengths
  $3$ or $4$ to attain $8$. With one lateral pair and one mixed pair,
  use length $3$ and a complementary interval entry in the mixed donor.
  With two mixed pairs, the rule also works for $j=3$: choose
  $3K+3-j$ and $13K-1$ before subtracting the one edge on each side
  to reach $16K$. Endpoints of distinct selected shell paths must lie on
  distinct junctions; these proofs always select links in distinct
  components. Internal shell vertices may include omitted tip junctions
  since private routes avoid those sites.

Assume the shell itself has no square and no component contains a
surviving terminal and its own lateral. There are at least two components.
Every component contains at least two original tips, counting multiplicity
at junctions. Otherwise it has order at most six and all vertices have
degree at least three except possibly one. Order one is impossible by
saturation. For $2\le q<6$, square-freeness gives

$$3(q-1)\ \le\ \sum_v {d(v)\choose2}\ \le\ {q\choose2},$$

which is impossible. For $q=6$ equality would force a single leaf
and a common neighbor for every pair of vertices. The leaf and its own
neighbor have no common neighbor. Consequently there are either two or
three components.

**Three components.** Each contains two original tips. If every
component pairs opposite donors, total length of the three shortest
links is at most $7-3=4$. The two cheapest have total length at most
two. Otherwise the component type partition is $ab\mid st\mid de$,
since a surviving terminal cannot share a component with its own
lateral. If neither lateral component has a zero- or one-edge cap, both
have order at least three. The budget makes both exactly three, with a
fresh third vertex of degree at most two. This violates saturation.

**Two components.** The only tip partitions are $abt\mid sde$ and
$abde\mid st$. In the first, a shortest path from $t$ to the nearer of
$a,b$ costs at most $n_1-2$, where $n_1$ is the first component order.
Indeed $a,b$ are distinct or give a zero cap, and the shortest path
avoids the other lateral. The second component similarly connects $s$
to the nearer of $d,e$ with length at most $n_2-2$. These links give
two mixed turns and cost at most three.

In $abde\mid st$, with no lateral cap the four-tip component has order
at least three, since $a,b$ are distinct and nonadjacent. If a lateral
of one donor is identified with a lateral of the other, use that
zero-length link and the $s$–$t$ link of length at most $n_2-1\le3$.
Otherwise the four lateral junctions are distinct. A shortest link
between $\{a,b\}$ and $\{d,e\}$ avoids the other two lateral sites and
has length at most $n_1-3$. Together with the $s$–$t$ link its cost is
at most $n_1+n_2-4\le3$. Both donor turns are mixed, finishing the proof.

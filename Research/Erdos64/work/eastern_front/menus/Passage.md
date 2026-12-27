# Variable-length passages and virtual centers

**Written theorem, 27 December 2026.** Let $G$ be finite, simple and free of simple cycles of power-of-two length. Minimality is unnecessary for the forest theorem. For the budget corollaries assume the unrestricted order minimum and then the edge minimum as in [WholeComponents](../WholeComponents.md). Let $t$ be the number of free high vertices. Let $N$ count groups consisting of the seventeen-site word
$$
                    \mathrm{DAAAVVAAVVXXVVAAD}.
$$
In particular this applies to the $N$ row of [Clean](../parity/Clean.md). We obtain, when $N>0$,
$$
              \boxed{6N\le t-1,\qquad F\ge N+2,\qquad B\ge2N+2.}      \tag{1}
$$
Here $F=2t-\sum f_i$, $B=2t-\sum g_i$ use the original weights $f_i=2,\ g_i=2$ on this row. For the last two inequalities take $N$ to count just the groups with those original weights. The strengthened choices work together with all the other groups' choices at the corresponding scale. They are separate tests at scales four and eight.

Alice's two-length observation gives $4N\le t-1$ immediately from her five sites. The stronger forest conclusion uses seven sites, including pairs whose available lengths have no ratio-two dyadic pair. All ten pairs on the proposed five sites pass the test. A concrete local example shows that seven distinct free terminals is best possible from this word alone.

## 1. The independence required

Take a set of distinct physical terminals $R$. A region $i$ consists of a set of internal vertices $U_i$ disjoint from $R$, and a set of ports $P_i\subseteq R$. Different internal sets are disjoint. For distinct $x,y\in P_i$, a passage of length $l$ is a simple $x,y$ path of $l$ edges, all internal vertices in $U_i$. Its menu $M_i(x,y)$ is a set of available lengths. We use lengths at least two. The alternatives for a single region may overlap completely.

Form the bipartite incidence graph between regions and terminals, joining $i$ to each member of $P_i$. A simple cycle of this graph uses $k\ge2$ distinct regions and $k$ distinct terminals. In each region it selects one pair of ports. For *any* one menu choice at each visit the concatenation is a simple physical cycle of exactly the sum of the lengths. Each internal vertex is used at most once, each terminal just at its join and no interior contains a terminal. This also covers $k=2$. The latter case is crucial for ruling out two regions sharing a pair. An ordinary graph of links with private interiors is the special case of two ports per region, including the possibility of parallel links.

Suppose that for every list of $k\ge2$ menus which can occur on such a cycle, the sumset contains a power of two. Then the incidence graph is a forest. If it has $c$ components including isolated vertices, counting edges gives
$$
                       \sum_i (|P_i|-1)=|R|-c.                      \tag{2}
$$
One may restrict to any subfamily and just the union of its ports. In particular these are simultaneous local expansion inequalities. Merely testing the lengths available to a pair in isolation does not justify the physical concatenation. The disjointness above is a sufficient condition. More generally it suffices that on each relevant cycle some dyadic sum has a simultaneous choice with those simplicity properties.

**The two-length case.** For one common dyadic $D$, suppose that $\{D,2D\}$ is contained in every menu. A cycle with $k$ visits has all lengths $D(k+j)$ for $0\le j\le k$. Take the least power of two at least $k$, which is at most $2k$. Thus (2) holds. More generally one can use different intervals of multiples of $D$. If the sum of their lower endpoints in units of $D$ is $L>0$ and the sum of their upper endpoints is at least $2L-1$, the conclusion follows. In particular one rigid $D$ link is allowed with any number of $\{D,2D\}$ links. Even two rigid $D$ links are allowed since for $k\ge2$ the least power of two at least $k$ is at most $2k-2$.

**Sharpness for a common two-element menu.** If *every* $k\ge2$ repetitions of the same two lengths $a<b$ must have a dyadic sum, then $a$ is dyadic and $b=2a$. Indeed $b\ge2a$ is necessary by taking $k=\lfloor 2^m/a\rfloor+1$ for large $m$. If $b-a$ has an odd prime divisor, taking $k$ that prime prevents every dyadic sum. Thus $b-a$ is dyadic. Taking large odd $k$, the dyadic sum must be divisible by $b-a$, so $a$ is divisible by $b-a$. This proves the claim.

## 2. Two arithmetic progressions that mix

Fix any common dyadic $D\ge2$. The following rules may be used in any mixture, with the choice even depending on the pair within a single region.

* A menu of type A contains $2D,3D,4D$.
* A menu of type B contains $3D/2,5D/2,7D/2,9D/2$ and at least one of $D,2D,4D$.

**Lemma.** Every nonempty list of these menus admits a dyadic sum.

Pair up the B menus arbitrarily, leaving at most one. In units of $D$, each A gives every integer from 2 through 4 and each paired B gives every integer from 3 through 9. If there are $a$ of the former and $b$ of the latter, the resulting integer interval is $[2a+3b,4a+9b]$. With no remaining menu the upper endpoint is at least twice the lower endpoint.

If a single B remains, choose its special value $d\in\{1,2,4\}$. Now the lower endpoint is $L=2a+3b+d$ and the upper endpoint is $2L+3b-d$. For $b\ge1$ or $d=1$ the latter is at least $2L-1$. In the other cases $L$ is even. If it is a power of two take $L$. Otherwise the largest smaller power of two is even and at most $L-2$. Its double is at most $2L-4$ and is in the interval. Multiplying the chosen power by $D$ proves the lemma.

Thus (2) applies to regions admitting these two types. In this lemma A and B refer only to length choices, independently of the letters in a site word. A useful further extension permits an arbitrary number of pairs of passages whose sumsets contain an interval of integers $[l,2l+3]$ in units of $D$, since each supplies the same excess of three in the endpoint comparison.

## 3. The seventeen-site certificate

Number consecutive cubic sites $1,\ldots,17$ and use 0 for the owner. Owner contacts are
$$
              1,5,6,9,10,13,14,17 .
$$
The free sites are $1,2,3,4,7,8,15,16,17$. Fix one free high contact per free site. Sites in the word are actual vertices. The free contacts are outside the path and distinct from the owner. A listed route starts and ends at the indicated sites, and uses one extra edge to a free contact at either end. At this point even if the contacts agreed, an otherwise simple listed route of dyadic length would close to a forbidden physical cycle. This proves distinctness whenever such a length is available.

Here is the complete ten-pair certificate on $\{3,4,7,8,15\}$. Write $(a,b)$ for the route from the indicated site $i$ along the interval to $a$, then through $0$ to $b$ and along the interval to $j$. The inclusive intervals from $i$ to $a$ and from $b$ to $j$ are disjoint. Each length is $|i-a|+|b-j|+4$ with the two terminal edges included.

|$i,j$|8 edges, $(a,b)$|16 edges, $(a,b)$|
|---|---|---|
|3,4|1,6|1,14|
|3,7|1,5|1,17|
|3,8|1,6|6,17|
|3,15|1,13|1,5|
|4,7|1,6|6,17|
|4,8|1,9|1,17|
|4,15|1,14|1,6|
|7,8|5,10|1,14|
|7,15|5,13|1,9|
|8,15|6,13|1,10|

Thus the five terminals are distinct. The internal region of each group consists of exactly its sites and its owner. These sets are pairwise disjoint and avoid **all** free high vertices. Equation (2) applies and gives $4N\le t-1$ for $N>0$.

Now select the sites
$$
                         2,\ 3,\ 4,\ 7,\ 8,\ 15,\ 17 .
$$
For these pairs use the two progressions of Section 2 at $D=4$. In the following triangular table B entries include the additional dyadic length in physical edges.

|From / to|3|4|7|8|15|17|
|---|---|---|---|---|---|---|
|2|A|B4|B8|A|A|A|
|3||A|A|A|A|B16|
|4|||A|A|A|A|
|7||||A|A|B8|
|8|||||A|B8|
|15||||||B4|

The [two enumerations](check_seventeen.py) give the same full list of simple internal paths for each pair. One enumerates paths by depth-first search. The other takes the direct interval and all ordered pairs of owner neighbors with disjoint intervals as in the first table. These cases are exhaustive since a simple path uses the owner at most once. The [receipt](check_seventeen.txt) contains all the lengths for the 21 pairs and all vertices of the previous twenty routes.

The seven terminals are pairwise distinct by the available dyadic lengths. The lemma rules out every incidence cycle and (2) gives the first assertion of (1). The estimate applies simultaneously with **any other disjoint regions** having the same two types at $D=4$. In particular truncating these groups to just one unit of free-terminal demand would discard a sixfold expansion requirement.

The numerical improvement from five to seven needs the mixed rule. Among all nine free sites the largest subset having both 8 and 16 at every pair has size five. Also one cannot deduce eight different free terminals just by this local test. Identify the contacts of 1 and 4 and those of 15 and 16, with all others distinct. The path, owner and resulting pendant or shared contacts have simple cycle lengths
$$
                     3,5,6,7,9,10,11,13,14,15,17,18,19.
$$
The other contacts, including those at the X sites, can be left as private leaves. This partial graph has seven distinct free contacts and no forbidden cycle. It makes no claim on extendibility to a minimum.

## 4. Virtual stars inside uniform projections

A second use of the same routes is independent of the sumset argument. Fix a single scale $D=2^j\ge2$ and an auxiliary graph on actual terminals, possibly enlarged by private formal vertices. Ordinary edges have private realizations of length $D$ with interiors avoiding all actual terminals. In place of some edges one may use the following blocks, with disjoint physical internal regions across blocks and ordinary edges.

**Real center.** In a region take distinct actual terminals $c,v_1,\ldots,v_r$. Draw the $r$ formal edges $cv_i$. Require a route of length $D$ from $c$ to each $v_i$, and a route of length $2D$ from $v_i$ to each other $v_j$. All route interiors lie in the region and avoid *all* actual terminals, including $c$ in the latter case. No disjointness among choices inside the block is required.

**Private formal center.** Introduce a new degree-$r$ vertex with no other edges, adjacent to $v_1,\ldots,v_r$. Only the pair routes of length $2D$ between leaves are required. This costs one extra terminal in the auxiliary budget. A formal center need not be a vertex of $G$.

A simple cycle uses one spoke of a real-centered block, two consecutive spokes through its center, or none. It can only use two or none at a private center. Replace one spoke by the length-$D$ passage, or both by a **single** length-$2D$ passage between the leaves, omitting the center. Even when other blocks share that real center as a terminal, a simple cycle using two of its spokes already uses both cycle incidences there. The replacements concatenate to a simple cycle of exactly $D$ times the formal length. Indeed the remaining junctions are distinct actual terminals, and all interiors are private to their blocks. The cycle cannot be contained in one star. Repeated formal edges between two real vertices from different blocks would already give a simple $2D$-cycle. Formal-center edges cannot repeat. Thus the projected graph is simple and dyadic-free. This is a statement about the realization of each **cycle**, with no assertion that all its edges have disjoint simultaneous routes before pairing consecutive spokes.

### Combining blocks with binary endpoint choices

The [binary endpoint argument](../parity/Configurations.md) only needs a simple dyadic-free graph on the active vertices for each state, with its degrees given by the selected endpoint coordinates. It does not require the same edge realizations for different cycles. For a star with $r$ spokes take separate pairs of endpoint coordinates for its $r$ formal edges and allow every subset of them. This list has order $r$, since any fewer than $r$ incidence tests leave at least one independent edge choice untouched. Multiple coordinates may denote the center. For the ordinary binary regions retain their original simultaneous realizations in each state. In every product state the preceding argument works on the chosen subgraph. It remains valid when some spokes are absent.

For completeness, write $m$ for the total number of terminals including any private centers and promotions. If $1\le m\le n/2$, the product of the local lists has order at most $2m-2$. Indeed impose the degree test $\sum x_i+\sum_{i<j}x_ix_j=0$ over the binary field on incident coordinates at every terminal except one. The product of one plus these tests has degree at most $2m-2$. A nonzero state satisfying all tests would give a nonempty graph on the active vertices, of minimum degree at least three except at the untested vertex. If this vertex is a leaf, remove it. At most one bivalent remains, with a nonempty graph since its former neighbor had degree at least three. Identify that bivalent between two copies when necessary, obtaining a smaller simple graph of minimum degree three without dyadic cycles, of order at most $2m-1<n$. This contradicts unrestricted order minimality. The product is consequently one only at the zero state, so the moment cancellation bound follows as in Configurations. An empty terminal set gives zero weight.

On the five sites of the first table at scale **eight**, choose any of their free terminals as the real center. All four other contacts are leaves. This contributes four units at no additional terminal cost. At scale **four**, put a private center on the same five contacts. This contributes five units at a cost of two for the extra vertex, a net three. The original owner is internal to its own region at either scale. The number of free and promoted terminals plus new centers never exceeds the number $h$ of high vertices, as each such center can be indexed by its unused owner. Recall $h\le n/3$. Thus one may substitute these blocks at every one of the indicated groups, keeping each of the other groups' choices at that scale. Relative to the two old weights of two this gives $F\ge N+2,\ B\ge2N+2$ when $N>0$. For example, using [ProtectedSupply, Section 6](../parity/ProtectedSupply.md#6-summation) without changing its definitions gives
$$
          2(327n-175e)\ge70\rho+52j+414\varepsilon+136N .
$$
The two extra terms are $28N+54(2N)$. The incidence and budget results concern simultaneous realizability of groups, even when the former local inequalities individually allow them.

### Why both passage tests matter

Use a hub with three disjoint arms of length two to terminals $c,x,y$. The spokes $cx,cy$ can each be traversed in four edges. Add two independent four-edge paths from $x,y$ to another terminal $z$ away from the hub. The four formal edges make a square. The actual graph has just a cycle of length twelve. The missing requirement is an eight-edge internal passage between $x$ and $y$. This also shows why joining overlapping realizations of two spokes separately would be unsound.

## 5. Exact general criterion and limitations

For any fixed finite palette of finite menus of lengths at least two there is a complete decision procedure for the **arithmetic** condition. Let $M_1,\ldots,M_r$ be the menus and $c_i$ the number of uses of each. The condition for these counts is precisely
$$
 \exists z_{i,l}\in\mathbb N_0:\quad
 \sum_{l\in M_i} z_{i,l}=c_i\quad\text{for each }i,\qquad
 \sum_{i,l}l z_{i,l}\ \text{is a power of two}.                       \tag{3}
$$
This is necessary and sufficient for hitting a dyadic sum from independent menus. For a finite prescribed list one can simply take its sumset. To test **all** lists of order at least two, write all integers as parallel binary strings, low bits first, padding with high zeros. A linear equality with fixed integer coefficients is recognized by a finite carry machine. At each column add the signed sum of the coefficient-weighted bits to the current carry, require evenness and halve. Start and end with carry zero. The sum of absolute coefficients bounds the absolute carry inductively. An extra string for the total is required to have exactly one bit set. Intersect the finitely many tests by product of states.

Project away the existential variables by trying all values for each hidden column. Permit final moves with zero visible columns until a final state can be reached, so arbitrary hidden high digits are allowed. This is finite reachability and gives a nondeterministic automaton on the count strings. Subset determinization and complementation now recognize failure of (3). Intersect with the regular test $\sum c_i\ge2$ and check reachability of a final state. This proves decidability, also with any additional regular restrictions on the count vectors. It gives a finite obstructing multiset if the test fails. It is a criterion for the independent sumset method. A graph may have further paths or constraints on which cyclic lists can occur.

Two simple failure examples are included in the checker.

* To see why a **common scale** matters, take three independent pairs of parallel paths around a triangle with respective length choices $\{2,4\},\{2,4\},\{16,32\}$. The two-path cycles have lengths 6 or 48. The triangle lengths range over $20,22,24,36,38,40$. There is no dyadic cycle.
* To see why **independence** matters, give three terminals their own pairs of internally disjoint paths of lengths two and four to the same hub, with no other intersections. Every two terminals are joined by paths of lengths four and eight avoiding the third. The putative triangle cannot be traversed since all its links revisit the hub. Every simple cycle has length six.

These examples and the controls of Sections 3 and 4 test local inferences only. Their degrees need not satisfy the conjecture.

### Replay

~~~sh
python3 check_seventeen.py | diff -u check_seventeen.txt -
~~~

The script checks the literal entries of both tables, compares depth-first enumeration with the interval-pair formula and enumerates all cycle lengths in the controls. The automaton test is a general decidability argument. The actual seven-site proof uses just the arithmetic of Section 2.

## Lean verification

[Menu](../Lean/Eastern/Menu.lean) proves the common two-length and mixed progression lemmas. [MenuForest](../Lean/Eastern/MenuForest.lean) constructs the bipartite incidence graph from private physical regions. The walk induction realizes every sum by a physical walk with no repeated vertices in the tail of its support. From this it proves acyclicity and the incidence budget.

[Seventeen](../Lean/Eastern/Seventeen.lean) contains explicit witnesses, checked by kernel reduction, for both tables. The hypotheses of its family structure are just the seventeen path sites and owner, the specified edges, the seven chosen contacts and disjointness of private regions from one another and from the terminal set. Contacts may initially coincide. The theorem `Family.different` proves distinctness from the absence of a dyadic cycle. `Family.five` realizes both requested lengths at every pair of the indicated five terminals. `Family.seven` then proves $6N+1\le t$ directly from this graph setup. No minimum-order assumption is needed.

Use [the pinned Lean replay](../Lean/verify.sh). The virtual-star substitutions and automaton criterion are written arguments. The script checking the countermodels is independent of the kernel certificate.

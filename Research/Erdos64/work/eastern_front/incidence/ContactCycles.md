# Cycles in the directed graph of owner contacts

**Written theorem, 27 December 2026.** An exterior contact landing in another owner's cubic group can have several lengths of passage to that owner. When two contacts enter the same group on a cycle, the needed passage is instead *between the contacts*. This note gives a global cycle-space argument for such directed incidence graphs. Some cycles escape the direct dyadic sum test. Their very uneven distribution of turns bounds the entire cycle rank.

In the notation of Section 5, the concrete bound for the selected words is
$$
       \boxed{12V+14W+7D+\sum_{u\in R}(p_u+q_u-7)_+
                  \le 7(m-w-1)}                                   \tag{1}
$$
when there is at least one single owner. Here $V,W$ count VAAVV and VAAVVAAV respectively, $D$ counts four further rows with one arrival from a foreign owner, and $p_u,q_u$ are scores of the two best eligible arrivals from a free vertex. The statement holds for **any** assignment of the cubic components as in [CascadeForest](CascadeForest.md). Every subfamily satisfies the corresponding restriction on its own set of incident owners. No cost-table estimate or computation is needed for the theorem.

## 1. A graph of contacts

In a finite simple graph with no dyadic simple cycle, take a finite set of high vertices as terminals. Give each possible head $v$ a private set $U_v$ of internal vertices avoiding all terminals and all other such sets. The intended choice is the union of cubic components assigned to $v$. Consider a directed graph on the terminals, with no loops and at most two arcs entering a vertex. Require the following passages, with lengths optionally multiplied throughout by a common power of two.

* For each arc $u\to v$ there are simple $u,v$ paths with interior in $U_v$, of lengths $2,6$ and at least one of $3,5,7$.
* When two arcs $u\to v$ and $z\to v$ enter $v$, the two tails are distinct. There are simple $u,z$ paths with interiors in $U_v\cup\{v\}$, having at least one of the following menus. Classify the pair by one available choice.

|Pair type|Lengths required between the two tails|
|---|---|
|C|$4,5,6,7$|
|D|$4,8,10$|
|D, second option|$4,7,8,9,11,12,13,16$|

Oppositely directed arcs between the same two vertices are impossible by their length-two passages, since their internal sets are disjoint. The underlying graph is simple. Different alternatives at one head can overlap. In a simple undirected cycle, a vertex with one arc entering and one leaving needs just **one** of the passages for the entering arc. A sink on the cycle needs one of the pair passages. It uses no separate path ending at the sink. A source on the cycle supplies a terminal join. All choices at different heads are compatible because their interiors are private. A sink used internally can occur nowhere else on that cycle. Thus every sum of the indicated choices is realized by a simple physical cycle. These rules are related to the virtual-center construction of [Passage](../menus/Passage.md#4-virtual-stars-inside-uniform-projections), with additional lengths depending on the turn.

## 2. The surviving cycles have many turns of one kind

In an undirected simple cycle of length $k$ write $r$ for the number of vertices with one incoming and one outgoing cycle edge, and $c,d$ for the numbers of sinks of types C and D. The number of sources equals the number of sinks, so $k=r+2c+2d$.

We claim every such cycle must satisfy
$$
                         2r+2d-c\le-5 .                          \tag{2}
$$
When $c>0$ the menu sums contain the full integer interval
$$
                      [2k,\ 6r+7c+10d].
$$
Indeed the first C menu has width three and the other menus have successive gaps at most four, so additions preserve the interval, possibly extending it. The next power of two at or above $2k$ is at most $4k-4$ for $k\ge2$, by integrality of $k$. If the displayed interval misses that power then $6r+7c+10d\le4k-5$, exactly (2).

Here are details showing that $c=0$ is impossible. In the following calculations a progression consists of all multiples of four between its endpoints. Whenever its lower endpoint is $L\ge8$ and its upper endpoint is at least $2L-8$, it contains a power of two. This holds if $L$ itself is dyadic, and otherwise the preceding power is at most $L-4$.

* If $r$ is even, use $2,6$ at ordinary turns and $4,8$ at sinks. This gives the progression from $2k$ through $4k+2r$.
* If $r$ is odd and some sink has the first D option, fix its length at 10. The same choices elsewhere give the progression from $2k+6$ through $4k+2r+2$, sufficient since $r\ge1$.
* Suppose $r$ is odd, all sinks use the second D option and $r\ge3$. Of three available odd turn lengths at different ordinary turns, two have the same residue modulo four. Fix these two lengths with sum $s\in\{6,10,14\}$. Use $2,6$ at the remaining ordinary turns and $4,8,12,16$ at sinks. This gives the progression
  $$
                  [2k+s-4,\ 4k+2r+s-12+8d].
  $$
  It suffices that $2r+8d+4\ge s$. The only remaining instance has $r=3,d=0,s=14$, with lower endpoint 16 itself.
* Finally take $r=1$ with $d\ge1$ sinks of the second D option. Choose the odd turn length $3,5$ or $7$ and match it to $13,11$ or $9$ at one sink, totaling 16. The progression from $4d+12$ through $16d$ suffices at $d\ge2$. For $d=1$ it is just 16.

In particular the graph has no directed cycle, and there is at most one directed path between any ordered pair of vertices. Two distinct paths in an acyclic digraph with the same ends would have a divergence and a first reconvergence, giving a cycle with just one sink. More generally every simple cycle has at least five C sinks. The stronger lower bound eight follows by checking $5\le c\le7$ in (2). There $r+d\le1$, and the interval in the first paragraph contains 32 in each allowed case.

The obstruction to simply declaring a forest is real at the level of the menu sums. One ordinary turn of type $\{2,3,6\}$ and eight C sinks on an abstract cycle of length 17 give the interval $[34,62]$, which misses both 32 and 64. This does not assert a physical realization.

## 3. An even subgraph pays for splitting into simple cycles

For the rest of the argument cap the **outdegree** at two as well. The in- and outdegree caps refer to the graph being tested, so vertices with many possible arcs may choose a subset.

Give a passage through a vertex score $2$ for one edge in and one out, $2$ for a D sink, $-1$ for a C sink and zero for a source. A simple cycle has score at most $-5$ by (2).

Take any nonempty even edge set, meaning a subset of the undirected edges giving even degree at each vertex. At degree two pair the two selected edges. At degree four pair each incoming edge with an outgoing edge in either way. These pairings form edge-disjoint closed trails covering the edge set, with some number $p\ge1$ of trails. Count the scores of the paired visits. Their sum is at most $-5p$.

Indeed split any trail that repeats a vertex into two shorter closed trails there. Only the two paired visits at that vertex change. Their previous score was at most four and their new score is at least $-1$, since at most two edges enter. Thus a split can lose at most five units of score. After splitting down to $\ell$ simple cycles, the resulting score is at most $-5\ell$ by (2). The starting score is at most $-5\ell+5(\ell-p)=-5p$. This argument permits counting both visits as ordinary turns at a degree-four vertex even when no simple-cycle decomposition with those two turns exists.

## 4. A bound on the cycle rank

Let $a$ be the total number of vertices with two incoming arcs of type C. Let $\lambda$ be the cycle rank of the underlying graph, namely its number of edges minus its order plus its number of connected components, including isolated vertices. Write $b$ for the number of its maximal 2-connected blocks containing a cycle. Then
$$
                      \boxed{7\lambda+3b\le 2a.}                  \tag{3}
$$
In particular if no C pair is present then the graph is a forest, even without the outdegree restriction by (2).

Work in one such block of order $v$ and size $e'$. Use only its edges and count $a'$ pairs entirely inside it. Choose uniformly from its even edge sets, including the empty one. At each vertex of degree $j$ the distribution on incident edges is uniform over all $2^{j-1}$ even subsets. To see surjectivity, pair up the specified neighbors and join each pair by a path in the block with the vertex removed, which is connected. Take the symmetric difference of all the corresponding cycles through the vertex. To see equal counts, symmetric difference by a fixed even edge set is a bijection. The probability of a nonempty choice is at least $1/2$, since the block contains a cycle.

The following table computes the expected score at each vertex under Section 3. The incoming and outgoing counts are in the block. A pair present there keeps its original type.

|In|Out|Type C if applicable|Type D if applicable|
|---:|---:|---:|---:|
|0|2|$0$|$0$|
|1|1|$1$|$1$|
|2|0|$-1/2$|$1$|
|1|2|$1$|$1$|
|2|1|$3/4$|$3/2$|
|2|2|$11/8$|$14/8$|

For example at degree four there are four equally weighted ordinary pairs, one source pair, one sink pair, the empty state and the full state of score four. Each row is at least
$$
            \frac78(j-2)-\frac12\mathbf1_{\text{two C arrivals}}.
$$
Summing and applying Section 3 with nonempty probability at least $1/2$ gives
$$
        \tfrac74(e'-v)-\tfrac12a'\le-\tfrac52,
                \qquad 7(e'-v+1)+3\le 2a'.
$$
Cycle ranks add over the blocks, since every simple cycle belongs to one block and the blocks have disjoint edge sets. Equivalently, deleting bridges and splitting at cut vertices separates the cycle spaces as a direct sum. No pair of incoming arcs can be counted in two blocks. This proves (3).

## 5. Application to entire owner groups

Take the single owners in a minimum as in [CascadeForest](CascadeForest.md). Use a clean cubic path with its sites in order, marked as in [Clean](../parity/Clean.md). A site marked V meets its owner and no free vertex, a site marked D meets its owner and a free vertex. At a path endpoint of either type the second high contact therefore comes from a foreign owner or a free vertex, respectively. A double owner has no exterior contacts. Direct an arc from this second high vertex to the path owner. Its length-two passage uses that endpoint. Its other passages use the same endpoint, the interval of sites to a different owner contact and the final edge into the owner. The length is two plus the absolute difference of the site indices. If both endpoints supply arcs, their tails are distinct by square avoidance using the path owner and the endpoints.

For the following rows every marked endpoint in the arrivals column is used. The two numbers after a pair of arrivals indicate the odd lengths for the left and right radial passages. Each arrival also has lengths two and six. All indices start at one.

|Count|Path|Arrivals|Odd lengths|Pair type|
|---|---|---|---|---|
|$V$|VAAVV|V,V|5,3|C|
|$W$|VAAVVAAV|V,V|5,5|D|
|$D$|DAXVV|D,V|5,3|C|
|$D$|DVXAV|D,V|3,5|C|
|$D$|DAXVVAAV|D,V|5,5|D|
|$D$|DAAVVAAV|D,V|5,5|D|
|additional|DAAVVXAD|D,D|5,5|D|
|additional|AAVVAXVD|right D|3|—|
|additional|AAAAAVVAXVD|right D|3|—|
|additional|DAAAVVAAVVXXVVAAD|D,D|7,5|D, second option|

Here $D$ as a count denotes the sum of the four indicated rows. Reversals count in the same row. All words are read as the displayed patterns, independently of any tightness convention. The two-tail menus can be checked without enumerating paths. For a path of order $s$ the direct interval gives $s+1$, and any pair $i<j$ of owner sites gives
$$
                              4+(i-1)+(s-j).
$$
The two site intervals are disjoint. The path uses its owner once. This proves each required entry in the table by substitution. For example the two rows with both V endpoints have owner positions $\{1,4,5\}$ and $\{1,4,5,8\}$, respectively. Their complete pair menus are $\{4,5,6,7\}$ and $\{4,7,8,9,10\}$. The [checker](check_contact_cycles.py) also verifies all the rows by their literal site positions.

Take all arrivals from foreign owners. There are $2V+2W+D$ such arcs, on the $m-w$ single owners. Outdegrees are at most two by the witness property. The number of C pairs is $V$. Thus (3) bounds seven times the edge count by $7(m-w-1)+2V$, even with isolated owners included provided $m-w>0$.

A free vertex $u$ can now be added as a source with up to two eligible arrivals from D endpoints in the table. Each arrival costs no extra C pair except at DAXVV and DVXAV, where it completes a C pair. Give these latter arrivals value five and all others value seven. Let $p_u,q_u$ be its highest two values, padding by zeros. Add $u$ and those arrivals exactly when $p_u+q_u>7$. An arrival contributes its value to seven times the edge count minus twice the number of C pairs. Adding the source costs seven on the right. Different free sources' choices are independent since every D site has a unique free neighbor. This proves (1).

For example if all single-owner groups were VAAVV or VAAVVAAV, the inequality on the owner graph alone would be impossible. More generally every subcollection of these two rows, of total order $z>0$ as a family of groups, must have at least
$$
                   1+\left\lceil(5V+7W)/7\right\rceil
$$
distinct supplying owners **outside** the subcollection. Indeed apply (3) to the $2z$ incoming arcs on just the $z$ owners and their exterior suppliers. This is an expansion test on arbitrary families. The directed path uniqueness from Section 2 and the cascade restrictions of [CascadeForest](CascadeForest.md) apply simultaneously.

The same method allows other groups with these passages. It does not require a global fixed choice of one path per arc or an assumption that all mixed lengths lift. The estimate leaves groups without the indicated menus unrestricted and is not a density theorem for the full graph on its own.

### Replay

~~~sh
python3 check_contact_cycles.py | diff -u check_contact_cycles.txt -
~~~

The [receipt](check_contact_cycles.txt) includes the even-subset averages and all 438,944 multisets of the six minimal menu types through abstract order 32 (orders at least three). It finds the first missed dyadic sum at order 17. The proof in Section 2 covers unbounded order independently.

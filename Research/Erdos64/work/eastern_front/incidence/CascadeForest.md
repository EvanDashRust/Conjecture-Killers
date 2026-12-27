# Deleting arbitrary collections of cubic components

**Written results, 27 December 2026.** Fix an unrestricted minimum as in [WholeComponents](../WholeComponents.md), first by order $n$ then size $e$. The induced subgraph off the independent high set $H$ consists of connected components of cubic vertices. Assume $h=|H|>0$. Assign each component to a high vertex having at most two contacts outside it, meaning edges from that high vertex to other components. Group components with the same owner. Each owner has one or two components, and a double owner has exactly two contacts to each and none elsewhere. Write $m$ for the number of groups and $R$ for the $t=h-m$ free high vertices.

This note proves four restrictions arising from **arbitrary collections** of the components. They use no local cost tables. In particular, they hold before any optimization of the assignment. Section 4 gives a test for using a cascade to control an edge bound. The results below do not themselves prove that every minimum passes this test.

## 1. Every nontrivial cut has a partially surviving high vertex

For a family $A$ of components let $s(A)$ be their total order, $d_A(v)$ the number of contacts of $v\in H$ in $A$, and $r(A)=\sum_v d_A(v)$. Call $v$ weak on $A$ when
$$
                            1\le d_A(v)\le2 .
$$
A high vertex with **zero** contacts on the retained side does not count.

Every nonempty proper family $A$ has a weak high vertex. Keep the components in $A$ and just the high vertices they meet. Each retained cubic vertex still has degree three. If no high vertex were weak, this smaller induced graph would contradict unrestricted order minimality.

In particular, starting with the deletion of *any* nonempty collection of components, repeatedly choose **any** weak high vertex on the remaining family and delete all components containing one of its remaining contacts. The process reaches the empty family. Each step takes one or two components. A chosen high vertex cannot be chosen again.

There is also a quantitative restriction. Set
$$
                           \mu(A)=3s(A)+r(A).
$$
This additive mass sums to $2e$ over the whole family. If a nonempty proper $A$ has just one weak high vertex, then
$$
 \mu(A)\ge
 \begin{cases}
 (3n+1)/2&\text{if it has two contacts on }A,\\
 (3n+5)/2&\text{if it has one contact on }A .
 \end{cases}                                                     \tag{1}
$$
Indeed the retained graph above has order $v=s(A)+|\{u:d_A(u)>0\}|$. With one bivalent we have $2v-1\ge n$, by identifying it between two disjoint copies. The result is simple with minimum degree at least three and every cycle stays in one copy. With a single leaf, first remove it. Its cubic neighbor becomes the one bivalent, giving $2v-3\ge n$. Counting contact degrees gives $3v\le\mu(A)+1$ and $3v\le\mu(A)+2$ in the respective cases, proving (1).

Thus every nonempty proper family of mass below $(3n+1)/2$ offers at least **two different** pivots in the cascade. At most two pairwise disjoint families can have just one weak high vertex each, since $2e\le15n/4<3(3n+1)/2$ by WholeComponents. These conclusions require no one-defect minimality hypothesis.

## 2. There is a simultaneous forest of owner contacts

Direct one arc from group $i$ to group $j$ for each contact of the owner $o_i$ in another group $j$. Keep multiplicities. Outdegrees are at most two. Say $i$ is heavy if $o_i$ has at least three contacts **in its own group**. In particular a double owner is heavy.

Begin the cascade with a specified nonempty set of seed groups. At a step delete whole groups containing the remaining contacts of the chosen weak high vertex. This is legitimate since each retained family still consists of entire cubic components. The following rules pick a subgraph of the directed contact graph.

* If the chosen high vertex owns an already deleted group $i$, make the newly deleted groups its children. Choose one actual contact $i\to j$ for each distinct child $j$.
* If the high vertex is free, make these one or two new groups roots.
* If it owns a still present group $i$, then only $i$ is now deleted. Indeed the high vertex already sees at least two contacts in $i$. It has exactly two there and none in any other remaining group. It is a single owner of degree four, with both exterior contacts in groups deleted earlier. Make $i$ a root.

Together with the seeds as roots the selected arcs form a rooted forest. A parent always precedes a child, a child gets exactly one parent and a parent can have at most two children. The last rule cannot create a heavy root. A free vertex can be chosen at most once. Consequently for **any** set $I$ of heavy groups and any seed set $S$,
$$
        \#\{\text{selected arcs with head in }I\}
                  \ \ge\ |I\setminus S|-2t .                      \tag{2}
$$
When just one seed is needed one may choose it outside $I$ if possible. Importantly, this is an assertion about *simultaneous* contacts, with an actual landing site specified on each selected arc. It does not follow just from counting single-component witnesses.

The same proof works for general designated pivots. For example, after the mass test (1) applies one can avoid any single specified high vertex in each successive step. In particular, if the initial retained family already has such small mass, any one free vertex may be reserved throughout.

## 3. Two projections on every retained side

Within group $i$ let $b_i$ count cubic vertices with exactly two high contacts. Use an all-high length-four packing of weight $P_i=K_i+u_i$ as in [PhaseTree](PhaseTree.md). Its labels come from disjoint consecutive triples or stars through zero sites. At every outer site one can choose **any** high contact. In particular labels are formed before any double-owner changes. Let
$$
 x=2h-\sum_i b_i,\qquad y=2h-\sum_i P_i,\qquad \xi_i=b_i+P_i-4.
$$
For every set $A$ of groups,
$$
                    \boxed{\sum_{i\in A}(b_i+P_i)
                      \le \sum_{v\in H}\min(4,d_A(v)).}           \tag{3}
$$
More precisely for any nonempty high subset $L$ the left side is at most
$$
                    4|L|-4+\sum_{v\notin L}d_A(v).              \tag{4}
$$
To see this, restrict both projections to terminals in $L$ and groups in $A$. Losing one endpoint of a two-edge path costs the entire label. At each four-edge outer site choose a retained high neighbor whenever possible. Restrict a label to the available terminals, discarding it if fewer than two survive. The lost weight is at most the number of outer sites left without a contact. Two sites of the same label cannot select the same terminal since their four-edge route would be a square. A site with two high contacts pays for loss of its two-edge label when one contact disappears and can pay for a lost four-edge incidence **only when both disappear**. A site with one high contact pays at most once. Thus total loss across both projections is at most the displayed contact sum. Apply [WholeComponents (1)](../WholeComponents.md#1-a-uniform-projection-with-choices) separately to the two surviving families. The length in each invocation is uniform, and $|L|\le h\le n/3$. This proves (4). With $L=\varnothing$ the same argument works without the subtraction of four. Taking $L=\{v:d_A(v)\ge4\}$ proves (3).

For a set $S$ of deleted groups let $O_S$ be its owners, $A$ its complement, and $o(S)$ the number of contact arcs from $S$ to $A$. Rewriting (3) gives
$$
 x+y\ \ge\ -\sum_{i\in S}\xi_i-o(S)
                +\sum_{v\notin O_S}(4-d_A(v))_+ .               \tag{5}
$$
Indeed $d_A(v)\le2$ on $O_S$ and the sum of those counts is $o(S)$. Each pivot outside $O_S$ contributes at least two to the last sum. One can use (4) to add four on the right of (5) whenever some vertex has at least four contacts in $A$.

**Closed blocks.** Call $S$ closed if $o(S)=0$, for instance a sink strongly connected component of the directed contact graph. For every collection of pairwise disjoint nonempty proper closed blocks $S_j$,
$$
                     x+y\ge\sum_j\left(2-\sum_{i\in S_j}\xi_i\right)_+ .
                                                                    \tag{6}
$$
Select just the blocks giving a positive term and use (5) on their union. For each selected block separately choose a weak vertex on its complement by Section 1. Such a vertex has at least $d(v)-2$ contacts in the block and at least one outside it. It cannot be an owner of **any** selected block, by closedness. If used twice it has degree four, with two contacts in each of the two blocks, so its contribution to the final sum in (5) is four. It cannot be used three times. If used only once, that contribution is at least two. This proves (6) even when the union is the entire group set.

The costs in (5)–(6) are the raw $x+y$. In general subtracting double-owner charges there would require a separate check on the contacts used by the modified labels.

## 4. What a cascade gives to free-terminal projections

Use feasible within-group four- and eight-edge packings of net weights $f_i,g_i$ on the free high vertices, such as those in [ProtectedSupply](../parity/ProtectedSupply.md). Deduct two for each promoted owner. Put $F=2t-\sum_i f_i$ and $B=2t-\sum_i g_i$. The packing rule must allow products in disjoint internal regions, with only free terminals shared. Choices in group $i$ may use $o_i$ as a private interior or promote it as a terminal at cost two. This convention also works for the [binary arrays](../parity/Configurations.md).

For a selected forest arc from $i$ to $j$ let $b_{ij}^{(4)},b_{ij}^{(8)}$ be nonnegative integral gains obtained by replacing the choices in these **two groups together**. The replacements must use only their sites and zeros and their two owners internally. The only terminals allowed besides free vertices are their own promoted owners, costed as above. For instance a gain can use exterior contacts from $o_i$ in group $j$, which are typically unavailable in the separate choices. Then
$$
 \sum_{i\to j}b_{ij}^{(4)}\le3(F-2\varepsilon),\qquad
 \sum_{i\to j}b_{ij}^{(8)}\le3(B-2\varepsilon),\qquad
 \varepsilon=\mathbf1_{t>0}.                                     \tag{7}
$$
The forest has maximum degree three and its edges can be colored with three colors, working from the roots and avoiding the parent's color for both children. For each matching all replacements at a common scale hold at once. Each such projection has at most $h\le n/3$ terminals. The free vertices remain, so there are two spare units if $t>0$. Apply the budget to each color separately.

Consequently at least
$$
               |I\setminus S|-2t-3(F+B-4\varepsilon)
$$
members of any heavy set $I$ from (2) receive forest contacts admitting **no positive gain** at either scale when gains were maximized. This is also a quantitative conditional test for the next density threshold. Suppose the choices are those of [ShortDeficits, Section 3](ShortDeficits.md#3-local-and-global-bounds), and put $q=2n-e$. Let $a_4,a_8$ be the respective sums of gains on the selected forest. Then
$$
             2(5\Gamma-q)=6(71n-38e)
               \ge 6a_4+\tfrac{34}{3}a_8,\qquad \Gamma=43n-23e .    \tag{8}
$$
This follows directly from (7) and the unsimplified global inequality of ShortDeficits. In particular $18a_4+34a_8\ge9q$ would suffice for $e\le28n/15$, since $q\le2\Gamma$ is equivalent to that bound. This sufficient condition has not been proved.

**A simultaneous variant.** At length eight suppose a selected subforest has the following stronger certificates, preserving its original choices of $g_i$.

* Each parent $i$ with selected children leaves $o_i$ unused, both as terminal and internally. It has a spare four-edge path from $o_i$ to a free vertex using just its own cubic group internally.
* Each selected arc $i\to j$ has a four-edge path from $o_i$ to a free vertex through its landing contact, with internal vertices in the cubic part of $j$.
* Within a group the spare own path and the possible one arriving path have disjoint interiors avoiding every internal vertex of every retained eight-edge choice.

Then all selected arcs are paid simultaneously by $B-2\varepsilon$, without the factor three. At each sender take its one own and one or two arriving-at-child paths as legs. Any two concatenate through the unused owner into a simple eight-edge route. The free ends are distinct since otherwise there is an octagon. This gives one ordinary label of weight equal to the number of children. Different senders have disjoint interiors by the hypotheses and the forest property, and all other eight-edge choices are preserved. If the own and incoming paths may intersect only at groups acting in both roles, one can instead take alternate parent depths, giving the bound $2(B-2\varepsilon)$.

These certificates, unlike the basic cut tests, depend on which actual contacts the cascade chooses. No assertion that every arc has a certificate is used here.

# A block test for high incidence after deleting its actual payers

31 December 2026 UTC. This is a separate finite obstruction at the [internal high-degree alternative](concentrated_excess.md). It concerns the real graph after deleting the paying sites. The deduction from the block profiles has no order bound. The finite checks of the profiles cover small blocks only. An all-order assertion that the charge always vanishes is **not made**.

## 1. Statement

Let B be a finite simple graph of minimum degree at least two with no cycle of power-of-two length. Let X be an independent set such that every neighbor in B of a site in X has degree two or three. Put
\[
     h=|X|,\qquad t=\sum_{x\in X}d_B(x),\qquad
     b=|\{v\in B:d_B(v)=2\}|.
\]
Write \(\mathcal K\) for the nonbridge blocks of \(B-X\). We specify a nonnegative integer charge \(\xi(K)\) in §2, using only K, with
\[
           \xi(K)\le b(K)+2,\qquad
           t\le 2b+C h+\sum_{K\in\mathcal K}\xi(K).             \tag{1}
\]
Here \(b(K)\) is the number of bivalents using degrees in K itself. One may take \(C=243(57A)+64A(1+57A)+A(1+13\cdot57A)\), where A bounds the edge-to-order ratio of simple dyadic-free projections, for instance by [Liu and Montgomery](hub_links.md#packing-paths-of-a-given-number-of-links). If B has order at most the minimum order of an unrestricted counterexample, one may use \(A=2\) and \(C=45388\). At **one** actual site x there is a sharper conclusion
\[
                      d_B(x)\le 2b+\sum_{K\in\mathcal K}\xi_0(K),
                                                                  \tag{2}
\]
where \(\xi_0\) is only the ordinary rooted test. No additional term is needed there.

In the [private-arm setting](private_payer_arms.md#4-physical-use-at-either-edge-minimized-order), if the second alternative of concentrated excess holds using the sites of degree above L as X, then
\[
       \sum_{K\in\mathcal K}\xi(K)
                   \ \ge\ (L-C)h+(2/49)b+(100/49)F(|B|).       \tag{3}
\]
In particular for \(L>C\) the number of ordinary bivalent sites in the **failing** blocks, plus two per such block, must cover the entire right side. Multiple visits to articulation vertices are allowed in the count. All charged blocks are in the actual graph off X. A failure of the local test alone need not supply the attachments used in the numerical obstruction.

## 2. The profile of one nonbridge block

A mask is a subset of the integer interval \([0,30]\). All sums of lengths in tests of membership are ordinary sums. Put
\[
              \mathcal D=\{2,6,14,30\},\qquad
              \mathcal H=\{1,3,7,15\}.
\]
Here \(\mathcal D\) describes paths between sites bearing marks and \(\mathcal H\) describes paths from one exceptional root to a mark. An interval in the table denotes all integer members. The notation \((w,D)\) means a score w and a mask D.

The possible symbols at a bivalent vertex are the following fourteen choices.

| w | possible masks |
|---|---|
| \(1\) | \(\{0\}\) |
| \(0\) | \(\{1,2\},\ \{1,4,5,6\},\ [2,5],\ [3,6],\ [4,13],\ [5,14]\) |
| \(-1\) | \(\{1\},\ [2,3],\ [3,5],\ [4,7],\ [5,9],\ [6,14]\) |
| \(-2\) | \(\varnothing\) |

In each test choose a nonempty root set R in K. Use one symbol at each site of degree two outside R. All other sites outside R have the neutral symbol \((0,\varnothing)\). The sites in R have no symbol. Denote the sum of the chosen scores by w. For distinct symbol sites i and j and a simple path of length l allowed in the test require
\[
                            (D_i+l+D_j)\cap\mathcal D=\varnothing .
\]
Only sites with nonempty masks need checking. At a single root r compute the mask
\[
                 H_r=\bigcup_{i\ne r}\big(L_K(r,i)+D_i\big)
                                    \cap[0,30],
\]
using all simple r,i paths in K.

For an arbitrary mask H set \(\omega(H)\) equal to the largest w in the following **block** table for which H contains at least one listed mask on that row.

| w | required subset for a block arm |
|---|---|
| \(0\) | \([2,5],\ [4,13]\) |
| \(-1\) | \([1,2],\ [2,4],\ [3,6],\ [4,8],\ [5,14]\) |
| \(-2\) | \(\varnothing\) |

Use the positive part of the maximum of the following quantities over all indicated choices, taking an empty maximum as zero.

* \(\xi_0(K)\). One root r, all simple paths in K allowed in the pair test, quantity \(w-\omega(H_r)\).
* \(\xi_1(K)\). One root r, only paths in \(K-r\) used in the pair test, with the additional condition \(H_r\cap\mathcal H=\varnothing\). The quantity is w.
* \(\xi_*(K)\). Any nonempty R, only paths in \(K-R\) used in the pair test. Let c count the distinct symbol sites of score one adjacent to at least one root in K. The quantity is \(w-16|R|-c\).

Take \(\xi(K)=\max(\xi_0,\xi_1,\xi_*)\). Clearly this costs at most \(b(K)+2\). The last test needs no computation through order 17, since then at most sixteen sites outside the roots can pay positively.

## 3. Ordinary arms in the marked graph

Consider a connected graph F with some vertices marked. Every mark has degree one or two and every leaf is marked. At a nonisolated site give the actual score

* one at a marked bivalent,
* minus one at a marked leaf,
* minus two at an unmarked bivalent,
* zero at degree at least three.

Suppose first no distinct marked sites are joined by any simple path of length in \(\mathcal D\). For any site x and any component of \(F-x\), take the component with x and all its edges to x. Call this a rooted arm, of bridge or block type according to whether its first block is a bridge. Use as its score the sum of the actual scores **away from x**, subtracting \(\xi_0\) once at each nonbridge block of the arm. Its mask consists of all lengths up to 30 of simple paths from x to marks away from x in this arm. An upper score with a **subset** of the actual mask is a valid summary.

The following summaries always exist. For block type use the block table of §2. For bridge type use the following table.

| w | required subset for a bridge arm |
|---|---|
| \(0\) | \([1,2],\ \{1,4,5,6\},\ [3,6],\ [5,14]\) |
| \(-1\) | \(\{1\},\ [2,3],\ [3,5],\ [4,7],\ [5,9],\ [6,14]\) |
| \(-2\) | \(\varnothing\) |

Here is the induction. For a block with base x, each other site v in it of degree above two in the block is full and cannot be marked. Attached child arms there have nonpositive adjusted scores, so omit them in bounding from above. At a bivalent in the block with no further incidences use \(+1,\{0\}\) if marked and \(-2,\varnothing\) otherwise. With attached arms the site is full and has score zero. Retain just one child summary; omission of the others weakly increases score. Each such summary is dominated by a symbol of §2, as is seen by comparing the two tables. For instance the block row of score minus one is covered by the bridge row of score minus one or a higher score with a smaller mask.

All symbol tests on K are necessary: paths to marks in different attached arms are private except at their own bases and can be joined along any simple path in K. All entries contributing to the root mask are genuine available distances. Different entries in a mask do not have to be realized together. The ordinary test and subtraction of \(\xi_0(K)\) give the desired summary at x.

For a bridge xv, if v is a leaf this gives the singleton mask \(\{1\}\) with score minus one. If v has just one further bridge, the incoming child is of bridge type. When v is not marked the output is bounded by \(-2,\varnothing\). When marked, the child mask must miss \(\mathcal D\); add one to the score and include distance one along with that mask shifted up by one. At degree at least three retain just one block child, or two bridge children if there are no block children. Their scores are nonpositive. With a single block child shift the mask up by one. Two retained bridge child masks must have no sum in \(\mathcal D\); shift their union by one and add the scores. All these outputs are dominated by the bridge table. This last small enumeration is in the [independent table check](check_mark_table.py).

It follows that the total score on every such nontrivial F is at most \(\sum_K\xi_0(K)\). Root at any unmarked vertex and use nonpositivity of every adjusted arm score. If all sites are marked, a simple path of length two would violate the condition, leaving just an edge, whose two marked leaves pay negatively.

## 4. Several payers with physical disjointness

Return to \(F=B-X\). Put into an exceptional set Z every site with two or more neighbors in X. There are at most \(Ah\) by the two-step projection. For each \(D=4,8,16,32\) take a maximal collection of D-edge paths between distinct vertices of X, missing X internally and with pairwise disjoint interiors at that D. Add their open interiors to Z. At any fixed power these projections are simple by doubling and dyadic-free by lifting at that power multiplier, so
\[
                                |Z|\le57 A h .
\]
An absolute A follows from the cited linear edge bound. At the unrestricted order license any nonempty projection has strictly smaller order than B since a path uses at least one open site. Thus the projection is 2-degenerate by the minimum-order license and \(A=2\) suffices.

Mark the sites of \(F-Z\) having a neighbor in X, recording their one actual incidence. Off Z every leaf is marked and every marked site has degree one or two in F. An isolated site of F is in Z. No path of length in \(\mathcal D\) between distinct marks avoids Z: append the two edges. Equal ends already close a dyadic and different ends contradict maximality. Let W be the total actual score off Z, using the F degrees. Since every site of Z can have lost at most three incidences to X,
\[
                            W\ge t-3|Z|-2b.                    \tag{4}
\]
At \(h=1\) there is no Z and the ordinary result gives (2).

Consider any family of rooted arms based at sites of Z, mutually disjoint away from the roots, with no other Z sites in these arms. A bridge arm uses only ordinary comparisons, because the root cannot be an interior of a path there. For a nonbridge arm let K be the first block. Every site except its exceptional root is treated with the ordinary induction on children. The induced symbol pair requirements are those on paths avoiding the root. If no mark in the arm can be reached from that root at a length in \(\mathcal H\), the adjusted total away from the root is nonpositive by \(\xi_1\), subtracting \(\xi\) throughout. Otherwise use \(\xi_*\) at this one root to give an adjusted upper bound of sixteen plus its c count, reserved for a separate projection.

For every arm requiring the latter allowance choose one such actual path to a mark and append its incidence to X. The resulting paths of lengths \(2,4,8,16\) have distinct ends in \(Z\cup X\) on each path and interiors disjoint off that whole label set. Different endpoints may be reused by other paths. The power projections give at most \(4A(|Z|+h)\) such arms, so this entire exception costs at most \(64A(|Z|+h)\). Restricting to one arm at each root without checking conflicts would not give this bound.

## 5. Counting the part between exceptional sites

Components with no Z sites use the ordinary test. In a component with just one, all its arms use §4. In any other component put k equal to its number of Z sites. Use the incidence tree of physical vertices and nonbridge block centers with bridges retained as single edges, and keep its minimal subtree T spanning those k sites. Include all the blocks of the retained centers in the physical core. Every remaining arm is attached at a single physical site of that core and contains no Z site beyond its base. In what follows subtract \(\xi\) once on each nonbridge block, keeping the scores off Z. Arms at Z have just the total allowance in §4, counted over the entire graph.

First call the sites of Z and all nodes of degree at least three in T special. There are at most \(2k\) such nodes, and their degree sum in T is at most \(4k\), by suppressing the degree-two nodes outside this list. Add to the special list every retained block center adjacent in T to any site of Z. There are at most \(4k\) additions, each of degree two. Thus at most \(6k\) nodes are special, with total degree at most \(12k\).

At every special center K take as R its retained physical neighbors in T. Its remaining sites, with their attached arms, have no contact with Z except through R. Apply \(\xi_*(K)\) with their symbols, using the ordinary child argument. This charges at most \(16|R|+c\) beyond the subtracted block costs. The contribution of any retained corner itself is omitted at this step. If that corner is not in Z then it has degree at least three in F: the incidence in a nonbridge block supplies at least two neighbors and a second retained direction is necessary because all leaves of T are in Z. Such a corner therefore has score zero and its off-core arms have nonpositive adjusted total. The same holds for special physical sites off Z by their branching degree.

It remains to count the corridors of T between consecutive special nodes. There are at most \(6k\). If a terminal special node is a block center, shorten that end of the corridor to the adjacent physical corner. If the two resulting endpoints coincide there is no additional site to pay. Otherwise take the intervening bridge and block chain, with every nonretained corner of each intervening block and all its attachments, and include the off-core arms at the internal physical sites of the chain. Keep no attachments at its two endpoints. Neither endpoint lies in the interior of any intervening block. The only possible Z sites in this graph are endpoints, and an endpoint in Z meets the corridor itself by just a bridge since all block centers next to Z were declared special.

At either endpoint put an unmarked triangle with that endpoint and two fresh vertices. The endpoint is now full and unmarked. Every other old site retains its F degree. No new path between marks uses a new edge, and passage through an exceptional endpoint between different marks was impossible by its sole bridge. Thus §3 applies. The four new unmarked bivalents have total score minus eight, and an ordinary triangle has \(\xi_0=0\), also verified directly by the table check. Hence the corridor's adjusted contribution is at most eight.

The c counts across §§4 and 5 use only actual marked sites. In the induction the only way to use a symbol of score one is at a directly marked bivalent. Each counted site i therefore gives a length-two path from a chosen incident root to its X label. The internal sites are all distinct and avoid every root, since they are outside the retained corners and Z. This projection costs at most \(A(h+13|Z|)\), allowing the additional \(12|Z|\) retained corners. It is a separate count from the arm projection in §4.

All blocks are accounted for at most once as a first block, a corridor block or a block of one attached arm. The total fixed allowance over T is at most \(16\cdot12k+8\cdot6k=240k\), apart from the c counts and §4. Consequently
\[
             W\le \sum_{K\in\mathcal K}\xi(K)
                         +240|Z|+64A(|Z|+h)+A(h+13|Z|).
\]
Together with (4) this proves (1). The deduction used only the profile definition on unrestricted blocks. In particular a failed block test may be charged numerically without assuming that the artificial symbols giving its maximum can all arise from real attachments.

## 6. Finite certificate

**Computer-assisted result.** Every possible nonbridge block on at most 17 vertices passes, hence has \(\xi(K)=0\). The check used 381,006 unlabeled blocks, 12,677,276 rooted tests and 304,564,023 search nodes. Therefore if the only failures are sought under (3), one may count only blocks on at least eighteen vertices. This is a bound on the order of each block individually, without a bound on the number of blocks.

Use [the C checker](block_mark_transfer.c) with the graph generator geng from nauty 2.9.3. For instance, from a configured nauty directory:

~~~sh
cc -O3 -DWORDSIZE=32 -DPREPRUNE=blockprune -DOUTPROC=blockout -DNAUTY_RUN \
  -o block_mark_transfer geng.c nauty.c nautil.c naugraph.c \
  schreier.c naurng.c gtools.c block_mark_transfer.c
for n in $(seq 3 17)
do
    ./block_mark_transfer -qCfd2 "$n"
done
~~~

The calculation used Zig 0.17.1 as the C driver. The options require biconnectivity, square exclusion, and minimum degree at least two. At each augmentation reject any cycle of length eight or sixteen through the new site, by testing paths of lengths six and fourteen between two of its neighbors off the site. Since no old edges are lost, these filters are hereditary. The flags and this pruning test cover every dyadic through the stated range.

The checker tests every root and both single-root conditions, with the exact fourteen symbols in §2. It enumerates all simple paths from bivalents, recording attainable lengths and, at each attainable length, the intersection of all vertex sets of the realizing paths. A length remains after omitting one site precisely when that site is not in this intersection. This gives the two versions of the compatibility test. For each site precompute the contribution of each symbol to \(H_r\) and remove the prohibited choices at the exceptional root. Every future option set is restricted by each assigned symbol.

For reproducibility, the following are the only score and symbol reductions in the search.

* Upper-bound total score by taking the current largest permitted score independently at each unassigned site. The ordinary table requirement cannot increase in difficulty when enlarging the root mask. Discard if the upper score cannot violate the bound even at that current mask. The exceptional target is simply a strictly positive score.
* At a fixed site one already tried choice can replace a later one if it scores at least as much, permits a superset of the currently possible options at each other site and adds no extra required root-mask bit compared with the later choice and the current mask. In the exceptional case the root-mask exclusions have already been enforced individually, and there is no further mask comparison. Such replacement would preserve a failure.

The multiple-root charge on a graph through 17 sites is zero because at most sixteen symbols can contribute positively. See [the generated counts](block_mark_transfer.txt). The [independent Python check](check_mark_table.py) and [receipt](check_mark_table.txt) verify the table arithmetic and the bridge induction, including 31 compatible ordered pairs, and repeat literal word tests on several small blocks without the C search optimizations. They do not independently repeat the full unlabeled graph enumeration. The [string argument](block_mark_strings.md) uses the same local definitions for blocks with at most three sites above degree two, allowing unbounded order.

A smaller proposed coefficient already fails at one actual hub, even when its neighbors are cubic. Take two pentagons, joining specified sites by a path of three edges, and mark its two internal sites and both sites opposite the specified corner in each pentagon. There are six marks. The distances by all simple paths between marks are \(1,3,4,5,7,8,9\), as checked independently. Join them to one new vertex. The resulting simple graph has no dyadic cycle, with exactly four bivalents and hub degree six. Thus a unit coefficient on b in (2) could not suffice even for these very small blocks. This is only a control for the proposed stronger inequality.

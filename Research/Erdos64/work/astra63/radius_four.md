# Radius four by a finite test of paths between attachment sites

31 December 2026 UTC. Computer-assisted result with an independent check of every rejected extension. The key reduction follows shortest paths toward the marks until **two different destinations** meet. There is no upper bound on degrees in the proof or in the finite search.

## 1. Result

Every finite simple graph on at least two sites with a vertex of eccentricity at most four and degree at least three at every other site contains a simple cycle of length four, eight or sixteen.

There is also an arbitrary-boundary estimate. In a dyadic-free graph G of order n, let d count the sites of degree below three. Choose any set Y and let f count sites at distance greater than four from Y, including unreachable sites. Then
\[
                              n\le C_A(d+f+|Y|) .                    \tag{1}
\]
Here A is a linear edge bound on G and on the fixed power projections in [the cutoff argument](absolute_radius_three.md#1-statement). One can take an absolute A by the cited general density result. This bound has no comparison at a minimum order. The explicit recursion for \(C_A\) is far too large to be an order estimate for the unrestricted problem with no specified boundary.

For the first result, delete the center and mark its old neighbors. We will prove the following marked statement, which also supplies the local input to (1).

> Let F have no square, octagon or sixteen-cycle, with marks M and no simple path of length \(2,6,14\) between **different** marks. There is no site v such that all sites at distance at most 110 from v satisfy these requirements. Each mark has degree at least two, and every unmarked site has degree at least three and is within three edges of a mark.

The application to a single center uses precisely those three path exclusions by restoring the two actual incidences to the center. The remaining graph is nonempty by the order hypothesis.

## 2. The starting path and levels

Suppose such a site v exists. Within fifty F steps of v there must be a site o of distance **exactly three** from M. Otherwise [the local radius-three proof](absolute_radius_three.md#2-the-marked-test-is-local) with distances through two applies at v. All sites within sixty F steps of o have the stated degrees and distance bounds.

Give every site in that range its true level
\[
                         \lambda(u)=3-\operatorname{dist}_F(u,M).
\]
Adjacent levels differ by at most one. A mark is at level three, and every site at a lower level has a neighbor at the next higher level. Take one shortest path from o to M, with levels \(0,1,2,3\), as the starting connected subgraph. It need not be induced. A partial support is a recorded connected subgraph with these true levels, containing o. We test only supports on at most 54 vertices, as verified by the search below. Each of their sites is within 53 F steps of o.

## 3. A forced extension with at most seven edges

Let K be such a partial support and let x be a site deficient **in K**. Its degree there is below two at a mark or below three otherwise. For an extension we require one of the following.

* An unused edge from x to another site of K.
* A simple path from x to a different site of K with new internal sites.
* A simple path from x to a new mark with every site after x new.

No interior site of the path is a mark. In all cases let the initial and final levels be a,b. The length l and the level of the site at position j, starting with j zero, satisfy
\[
    \max(1,|a-b|)\le l\le a+b+1,\qquad
                  \lambda_j=\max(a-j,b-l+j),\quad 0\le j\le l .       \tag{2}
\]

Here is why one such extension is compulsory. If there is an unused edge to the old set, simply take it. Otherwise take a component W of \(F-V(K)\) receiving an edge from x. At each unmarked outside site within the relevant distance choose one parent at level one higher. A parent chain stops at its first old site or first new mark. Old sites and new marks are their own destinations. Consider those sites in W whose parent chains end at x. Their levels increase strictly on the way to x, so they are within a steps of x and are all unmarked. This reasoning is local: no chain of this kind can start beyond those a steps.

There must be an edge from x or one of these sites to a vertex with a different destination. This includes an edge going to an old site y directly, with y as its own destination. It suffices to check edges in W and the edges between W and K. If there is no such edge, the neighbors of x in W and then all of W have destination x by connectivity. Also no other old site meets W. All sites of W are full in \(F[W\cup\{x\}]\) and are within a steps of x by their chosen routes, with \(a\le3\). Delete x and mark just its actual neighbors in W. These marks have degree at least two in W, all other sites of W have degree at least three, and all sites are within two steps of the new marks. The two-, six- and fourteen-step exclusions follow by closing at x, because F has no cycle of length four, eight or sixteen. This contradicts [the radius-three theorem](triangle_radius_three.md#1-statement).

For a crossing edge take the reversed parent path from x, this edge, and the forward parent path to the other destination. The two parent parts cannot meet since the destinations differ and parents were chosen consistently. Even if the destination is new the path costs at most \(a+1+3\le7\), and all choices were within sixty steps of o. More explicitly one may choose parents initially only at sites off K within the prescribed ball. The set flowing to x is defined by chains reaching x there. Any first crossing is within \(a+1\) steps of x and its entire forward chain is still in that ball. If there is no crossing the connected component consists entirely of sites flowing to x, so that case was local too.

On the extension, levels first drop by one per step, then rise by one per step. The crossing edge can be a drop, a rise or an equal-level step. This gives exactly (2). There is no requirement that the extension exhaust the degree shortage at x in one step.

## 4. Finite search and replay

At each reached support choose any deficient vertex x. The implementation selects one with few surviving extensions. For every end y different from x, including one option for a new mark, take every allowed length in (2), skipping only an edge already present when the length is one. Give all intervening vertices fresh names. Other incidences are still unspecified. The following suffice individually to reject an extension.

1. For an old y, an old simple x,y path has length D minus l for \(D\in\{4,8,16\}\). This closes a physical forbidden cycle.
2. For an old y, two vertex-disjoint old paths from x and y to marks have lengths summing with l to \(2,6\) or 14. Each old path may be trivial if starting at a mark.
3. For a new mark there is one old path from x to a mark whose length plus l is \(2,6\) or 14.

In cases 2–3 the concatenation is a simple path between different marks, even if other marks occur internally. Recurse on every extension not rejected. A state without a deficient site, or an unprocessed continuation due to storage or depth limits, would be a failure of the check.

**Computer-assisted result.** The [generator](check_radius_four.c) and [verifier](check_radius_four.py) close the whole finite tree. The [generator receipt](check_radius_four.txt) and [verified counts](check_radius_four_verify.txt) give:

| item | count |
|---|---:|
| reached partial supports | 25,036 |
| largest support order | 54 |
| greatest search depth | 17 |
| recursive children | 25,035 |
| cycle rejections | 1,029,216 |
| marked-path rejections | 497,143 |

The Python code requests a binary stream of proofs. At each node the generator supplies x and the verifier checks its actual degree shortage. It enumerates all possible ends itself and computes the level sequences independently: take every bottom level from zero to \(\min(a,b)\), with the lowest position occurring once or twice. Omit zero-length results and unit edges already present. It requests a proof for every other option in increasing length order. For each rejection it reads literal lists of old sites, testing all edges, endpoints, lengths, distinctness and disjointness. At a recursive choice it constructs the new support and checks the entire subtree. Thus neither the generator's branching heuristic nor the completeness of its path-finding routine is an assumption of the verification. No extra case is accepted at the end of the stream.

~~~sh
cc -O3 check_radius_four.c -o check_radius_four
python -B check_radius_four.py ./check_radius_four
~~~

No degree cap, outer-path restriction or order comparison enters. To see why the check proves the marked statement, begin with the actual four sites. At every reached support embedded with its true levels, §3 forces one further extension. A rejection is impossible in the supposed graph and a recursive child still embeds. All reached supports satisfy the size bound needed in §3, and the verified tree has no surviving branch. This is a calculation with a separate verifier, not a formalization of the entire argument in a proof assistant.

## 5. Boundary transfer

Apply [the finite degree cutoff](absolute_radius_three.md#3-choosing-a-degree-cutoff-before-a-small-set-is-known) with \(K=26A,\ a=1,\ \epsilon=1/4,\ r=114\), taking \(A\ge1\). Start with the union of Y, the sites farther than four from Y and all originally low sites. If its order is at most \(\delta_{114}(1,1/4)n\), take W and H from that cutoff. For prices two, four, eight and sixteen use maximal internally disjoint W-path families, separately for each price, with interiors off all the labels. Their individual projections are simple by doubling and dyadic-free by the common price multiplier. Their combined open interiors Z have order at most \(26A|W|\).

In \(F=H-Z\) mark the sites seeing W in G. Each has just one neighbor in W by the price-two test. The marked path exclusions follow by the same maximality and closure tests as in [the earlier application](absolute_radius_three.md#4-physical-application).

Choose v in H outside the closed radius-114 neighborhood of Z in H, possible since it and W have order at most \(n/4\) each. Within 110 F steps of v all original stars are full counting the one edge to W at a mark. From any such site follow its original route of at most four steps to Y until the first W hit. All positions before that hit are in H within 113 steps of v, so they miss Z. This gives a mark within three steps, contradicting the local assertion. This proves (1) with \(C_A=1/\delta_{114}(1,1/4)\) at \(K=26A\).

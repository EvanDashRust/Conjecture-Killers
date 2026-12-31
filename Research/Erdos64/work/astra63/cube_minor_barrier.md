# A terminal treewidth obstruction even to expanding ordinary minors

31 December 2026 UTC. This strengthens [the topological countermodel](cube_terminal_barrier.md). It uses genuine unweighted finite graphs, with a new center distribution and actual missing-coordinate states on the terminals. The correlation inequality has the elementary proof in the preceding note.

## 1. Result

There is a sequence of simple 3-connected graphs and terminal sets of order M tending to infinity for which

* the treewidth is \(\Omega(M)\), witnessed by the absence of sublinear separators balancing the terminals,
* the longest simple path has length at most \(2M\) in the basic construction, and
* **every ordinary minor with \(O(M)\) vertices has pathwidth \(o(M)\)**.

The last assertion in particular precludes a fixed-rate vertex-expanding minor of order \(\Omega(M)\). A larger such minor would have a path longer than the host bound by DFS and simple lifting through branch sets.

As in the earlier construction one may require 3-connectivity, degeneracy three, all degrees at least three and arbitrarily high fixed girth, with the path bound \(O_g(M)\). An opening at one trivalent edge retains the obstruction with only two bivalents. One may instead require 2-degeneracy and avoidance of every dyadic, with many deficient sites. The variants are separate. No graph here is a counterexample to Erdős–Gyárfás.

In particular even [the unrestricted-density minor exclusion](all_expansion_minors.md), if proved under all its proposed inputs, cannot be combined with a purely formal converse from linear treewidth and a linear bound on simple paths. The simultaneous two-defect logical degree structure and 2-degeneracy, or further physical comparisons, remain meaningful additional hypotheses.

## 2. Terminal words and allowed incidences

Let \(s\to\infty\) through integers, and put
\[
     d=2^{60s},\qquad M=(2s)^d,\qquad L=2^{18s},\qquad
     r=2^{35s},\qquad \theta=81^{-s}.
\]
On an alphabet of \(2s\) symbols give two symbols sign zero and \(s-1\) symbols each of signs plus and minus. The M words of length d are the original terminals. The mask of a word is its zero-coordinate set. Two words are compatible if no coordinate has opposite nonzero signs.

There is a second independent part whose vertices are called h's. Give each h a center word x. Join it to **all** terminals y compatible with x and satisfying
\[
                          |S_x\mathbin{\triangle} S_y|\le r.       \tag{1}
\]
Different symbols of a common sign are allowed. The only edges are these incidences.

Choose \(ML\) independent random centers, each a uniform word conditioned on having at most \(2d/s\) zeros. Also include three deterministic h's centered at every terminal without any mask restriction. The graph B is simple since these are different h vertices. Every h has at least three distinct neighbors. The deterministic additions make B 3-connected. To see this, in the underlying word set allow as a step changing one symbol while retaining compatibility. This is the Cartesian product of d copies of a connected alphabet graph whose nonedges join opposite nonzero signs. After deleting any two terminal words this graph remains connected for \(s\ge3\). Indeed fix the first coordinate. A layer not containing a deletion is connected. All such layers are linked through the full product on the remaining coordinates by changing the first coordinate along a path in the alphabet graph with a common untouched suffix. Such a suffix exists since just two words are deleted. From any surviving word in a damaged layer one step reaches an untouched layer, since its symbol has more than two neighbors. For each step the two words have three deterministic common neighbors by (1). Thus after two deletions in B all surviving terminals are still connected, and every other surviving site still has a neighbor. The original terminals are a vertex cover, proving the path bound.

## 3. Every large two-sided test has many witnesses

For any two disjoint terminal sets A,B' each of size at least \(M/5\), a random h sees **both** sets with probability at least \(\theta/4\) for all sufficiently large s. There is no requirement that its center belong to either set.

Represent an unconditioned uniform word by first sampling a full sign vector \(z\in\{+,-\}^d\) uniformly, independently marking each coordinate zero with probability \(1/s\), then choosing one of the corresponding symbols uniformly even at a zero position. Write \(a(z)\) for the conditional probability of membership in A given the full vector z, and \(b(z)\) for B'. The sets
\[
             A_*=\{z:a(z)\ge 1/10\},\qquad
             B_*=\{z:b(z)\ge 1/10\}
\]
each have measure at least \(1/9\).

Sample a mask S of independent density \(1/s\), sample independent uniform signs on the unmarked coordinates, and fill the marked coordinates independently twice with fresh uniform signs, getting \(z_1,z_2\). The center word x uses zero symbols on S, the common given signs off S and uniform symbols within each sign. Each of \(z_1,z_2\) is marginally uniform and **independent of S**, even though the pair need not be. The joint distribution is precisely the one in the [two-point correlation inequality](cube_terminal_barrier.md#2-two-elementary-cube-facts). Therefore
\[
              \Pr(z_1\in A_*,\,z_2\in B_*)\ge \theta .
\]

For fixed \(z\in A_*\) let \(\mathcal A_z\) be the masks T admitting **some** word of A with exactly that mask and with nonzero signs agreeing with z. Its biased product measure is at least \(1/10\), by \(a(z)\ge1/10\), since allowing the symbols existentially can only help. Hamming distance to this family is 1-Lipschitz on the mask cube. Its variance is at most d by the same successive conditional means argument as in the earlier note, valid for the biased independent bits. Its mean is at most \(\sqrt{10d}\), since it vanishes with probability at least \(1/10\). Thus
\[
             \Pr\big(\operatorname{dist}(S,\mathcal A_z)>r\big)
                            \le 4d/r^2 .
\]
Use the corresponding bound at each \(z\in B_*\). By the **marginal** independence just noted, the probability of \(z_1\in A_*\) with the distance failure at that vector is at most \(4d/r^2\), without conditioning on \(z_2\). Likewise for B'. These unconditional failure probabilities can be subtracted from the joint success event. The probability the mask is too large is \(O(s/d)\) by Chebyshev. Both this and \(8d/r^2\) are \(o(\theta)\). On the remaining event the two nearby masks give words in A and B' that are compatible with x: wherever x is nonzero the filling signs are fixed. Both are neighbors of h by (1). This proves the claimed lower bound after conditioning.

Since \(L\theta=(262144/81)^s\to\infty\), the expected number of random h's covering a fixed pair exceeds \(100M\) eventually. As in the [incidence test](cube_terminal_barrier.md#3-the-incidence-graph-with-many-common-neighborhoods), the probability that this count is at most \(ML\theta/16\) is bounded by \(2^{ML\theta/16}\exp(-\mathbb E X/2)\), where X is the count. Summing over at most \(3^M\) tests proves simultaneous success. Also every word is a random center at most \(4d\log_2(2s)\) times with probability tending to one. Indeed its probability at each sample is at most \(2/M\), since the mask condition has probability tending to one. The expectation of two to the multiplicity is at most \(\exp(2L)\). Apply Markov and a union bound over the M words. Fix such an instance with both properties.

A separator of order less than \(M/10\) leaving components of at most \(2M/3\) terminals would give two different unions of components with at least \(M/5\) terminals each. More than M common-neighborhood witnesses between the two sets cannot all have been deleted. The usual weighted centroid bag now gives the treewidth lower bound.

## 4. Orient every minor branch by one sign

Consider any ordinary minor J of order \(m\in[cM,CM]\) for fixed positive c,C. Take its disjoint connected branch sets in B. For each one containing a terminal designate **one of its terminals** as representative. A set with none is a singleton h and gets its center word as representative. Since branch sets are disjoint, the maximum multiplicity of a word as representative is \(O(d\log(2s))\).

For a uniformly random branch vertex the representative word has binary entropy at least
\[
             d\log_2(2s)-O_{c}(\log(2d)+\log\log(4s)).
\]
The sum of coordinate entropies bounds this entropy from above. Therefore all but \(o(d)\) coordinates split the representative words with at least \(m/4\) of each **nonzero** sign. To see the uniform entropy loss explicitly, if the proportion u of one specified sign is below \(1/4\), its indicator has entropy at most \(H_2(1/4)<1\). Conditional on that indicator the remaining symbol has entropy at most \(\log_2(s+1)\). The gap below \(\log_2(2s)\) is bounded away from zero for large s.

For each coordinate perform the following deletions in J.

1. Delete any branch containing an original terminal whose sign there is zero. Across all coordinates this costs at most \(Md/s\) because there are exactly two zero symbols and all terminal words occur once in B.
2. Delete any singleton h branch whose center sign is zero. This costs at most \(2md/s+3Md/s\), using the mask restriction on the random h's and the exact aggregate on the deterministic additions.
3. At every h in a nonsingleton branch, fix a neighboring terminal **in that same branch**, possible by connectedness. Whenever the center of h has sign zero but that terminal is nonzero, delete the entire branch. By (1) this costs at most r coordinates per h, so at most \(r M(L+3)=o(Md)\) in all.

After the deletions, every surviving branch has no zero at that coordinate anywhere, **including at its h centers**, and all its signs agree. Indeed each h inside a nonsingleton surviving branch has a nonzero terminal neighbor and its own sign is nonzero by test 3. Every incidence with both signs nonzero preserves the sign by compatibility. This also holds for every edge between two branches. Thus there are no interbranch edges between the positive and negative sides. On some balanced coordinate the total deletions are \(o(M)\), giving a separation with both sides still of linear size. No assumption on the number of incidence edges between two branch sets or on their diameters was used.

It follows that all such minors have expansion tending uniformly to zero. Every subgraph of such a minor is again a minor, and for each fixed lower fraction the same argument applies. Peeling and recursing at fixed depth as in [the pathwidth deduction](subdivision_expansion.md#8-sparse-ordinary-minors-and-bounded-orientation-models) proves pathwidth \(o(M)\) for every ordinary minor with order \(O(M)\).

## 5. Full degree and separate dyadic controls

The three-edge subdivision of B is 2-degenerate and has no cycle whose length is a power of two. For full degree use [the additional common site](cube_terminal_barrier.md#6-two-modifications), or [the fixed-girth gadgets](cube_terminal_barrier.md#9-arbitrarily-high-fixed-girth-at-degeneracy-three) instead. The same arguments for 3-connectivity, width, degeneracy three and path-length bounds apply. The marker may also be opened as there. In the high-girth case the fixed gadget size can depend on g.

To check the **ordinary** minor exclusion in those variants, first remove the one extra common site z, sacrificing at most one branch of a proposed fixed-rate expanding minor. After pruning at half rate retain a fixed-rate expander and pass to its central 3-connected skeleton of linear order and fixed expansion as in the preceding note. The result is an ordinary minor. No remaining branch set can be confined to the open interior of a single replaced edge, since its two original endpoints separate it from all sufficiently distant branch sets. Deleting the at most two model vertices meeting those endpoints would contradict 3-connectivity. This reasoning applies also to the two new interior sites of a simple subdivision. Hence every branch set contains at least one old B site. Restricted to those old sites, each branch set is connected after projecting to B: successive distinct old sites along a connecting path inside the branch are adjacent in B. Each interbranch edge likewise gives an old B adjacency. If the edge is internal to a replacement, join its two ends in their respective branches to the first old sites encountered. These are the two different old endpoints of that replacement. This projects an ordinary minor in B, impossible by §4. Deleting an edge for the marker cannot add possible minors.

## 6. Failure of the genuine cut restriction

In the marked logical comparison all sites outside the two low ends have degree at least three, and the marker-free graph is 2-degenerate. Deleting any set Z including the low ends leaves at most \(2|Z|\) components, by [the forward incidence argument](high_target_extensions.md#1-the-logical-cut-count). Indeed orient edges to later sites in a degeneracy ordering. Every remaining component has an earliest site which must have an earlier neighbor, hence one in Z. There are at most two outgoing edges per site of Z.

This restriction fails badly here. Remove all M terminal sites of B. There are \(M(L+3)\) remaining components. In the subdivision or the full-degree variation, remove the terminal sites and z if present. The components at the h's are still separate, with each of the attached replacement portions confined to its one h. Any two additionally deleted marker ends lose at most two such h's. Thus the full-star version fails the cut comparison. The 2-degenerate version needs too many low sites to use that comparison on the indicated cut. This is precisely a missing hypothesis, even if all the separate signed price controls in the earlier note are imposed.

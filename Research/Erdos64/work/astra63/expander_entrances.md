# Flexible routes in a vertex expander without a girth condition

30 December 2026 UTC. This is an application to the unrestricted problem of the [physical packing](physical_chord_packing.md), [terminal unit test](spare_unit.md) and [two-tree construction](signed_chord_chain.md). It takes the short protected joins idea from [Ma, §2](https://arxiv.org/abs/2612.42014). The work here is to find access to the two different ends in the presence of arbitrary short cycles, using a maximum exterior component and small cuts. All degrees and lengths in this note are physical.

## 1. Statement

Let \(t=n^{1/1000}\). Consider a finite simple graph G on \(n\le N\) vertices for the [one-defect minimum](terminal_comparison.md). Suppose

1. every set of at most half the vertices has at least \(1/t\) times its size in external neighbors,
2. at most \(t^{980}\) vertices have degree below three,
3. the maximum degree is at most \(t^{850}\).

For all sufficiently large n these conditions force an actual dyadic cycle. The constants and powers are chosen for slack. Condition 3 is used only to keep the low-site count small after removing a set of at most \(t^{83}\) vertices. It suffices that **every** such deletion leaves at most \(t^{981}\) low sites. No girth hypothesis or bounded-degree regularity is imposed. This is a restriction on a possible large minimum. It leaves sparse separators, excessive loss at high sites and small orders.

Assume dyadic avoidance for a contradiction. All inequalities with sufficiently large t below are uniform. We use the term giant for a connected component containing more than half the vertices of the graph **before** the relevant deletions, always unique. In the applications the giant misses \(o(n)\) vertices of G.

## 2. Two elementary expansion facts

Suppose a graph J of order \((1-o(1))n\) has vertex expansion \(\alpha\), \(1/(8t)\le\alpha\le1\). After deleting a set of f sites with \(f=o(\alpha n)\), there is a giant. Otherwise some union of components of size between \(|J|/4\) and \(|J|/2\) has all its external neighbors deleted, impossible. The union of all small components has at most \(f/\alpha\) sites. Moreover the giant has diameter
\[
                    O((f+\log n)/\alpha).
\]
A ball grows by at least one site until it reaches size \(2f/\alpha\), then by a factor at least \(1+\alpha/2\) until passing half of J. Use intersecting balls. The small component diameters are bounded by their orders.

For \(f\le t^{201}\) we can also delete a further at most \(2f/\alpha\) sites and retain an induced graph of expansion at least \(\alpha/2\). Repeatedly remove a set of size at most half the current order with fewer than \(\alpha/2\) times its size in external neighbors among the remaining sites. If U denotes all such removals, its original exterior has size at most \(f+\alpha |U|/2\). Thus while \(|U|\le |J|/2\) one has \(|U|\le2f/\alpha\). This threshold cannot be crossed to over half. Just before that crossing U has size \(O(f/\alpha)\). For the next removed part V of size at most \(|J|/2\), the expansion of V in J and the charge at the old boundary give
\[
              \alpha |V|\le f+|U|+\alpha |V|/2.
\]
Since \(f\le t^{201}\), we have \(2(f+2f/\alpha)/\alpha=o(n)\), precluding the crossing. Empty deletions require no pruning. All such pruned graphs have diameter \(O(t\log n)\).

## 3. Reserving connected sets before choosing the supports

Put \(Q=\lceil t^{13}\rceil\), let P be the first dyadic at least \(1000Q^2\), and put \(p=6P\). Then \(p\le t^{29}\) for sufficiently large t. We shall use \(p\) disjoint connected sets called buffers, each of size \(b=\lceil t^{50}\rceil\) and internal diameter at most \(t^2\). They have the following property.

> For each selected buffer, removing **all other selected buffers** permits a pruned graph of expansion at least \(1/(2t)\) containing more than half that buffer.

First make \(\lceil t^{150}\rceil\) candidate sets of the stated size and diameter by successive breadth-first growth. Before each take the original graph with earlier candidates removed and prune as in §2. The larger deletion bound needed for this preliminary construction is \(f\le t^{201}\), which still gives \(2(f+2f/\alpha)/\alpha=o(n)\). At each step this is a fresh pruning, without reusing any previous loss except the chosen candidate sets. The first b sites in a breadth-first ordering give the desired connected set since the whole pruned graph has diameter \(O(t\log n)\) and tree distances at most twice that from the breadth-first root.

Take p different candidates in a uniformly random order without replacement. In testing one position, condition on all **other** choices. The removed buffers have at most \(t^{80}\) sites. Choose the pruned graph by a fixed rule depending only on those other choices. It misses at most \(t^{82}\) sites of the original graph. Thus at most \(2t^{82}/b\) candidate sets have lost at least half of their sites. The conditional probability of failure at this position is at most
\[
                \frac{2t^{82}}{b(\lceil t^{150}\rceil-p+1)}.
\]
Even after summing over p this tends to zero. Fix buffers satisfying the property and write \(J_i\) for the pruned graph retaining over half of buffer i.

Two consequences will be used.

* In \(J_i\), even after forbidding any \(t^{43}\) sites disjoint from buffer i, another fresh pruning leaves a connected graph of diameter \(O(t\log n)\) still meeting buffer i and missing \(o(n)\) sites in G. Indeed the new loss is \(O(t^{44})=o(b)\). Thus one can get from any point of buffer i to that large graph using only buffer i. For two specified buffers, the two large graphs intersect. Consequently an arbitrary pair of roots, one in each buffer, admits a path of length at most Q missing every other buffer and any \(t^{43}\) additional forbidden sites off these two buffers. Just concatenate inside the buffers and the large graphs and erase repetitions.
* The same argument reaches a specified buffer i from the giant of another graph missing \(o(n)\) sites, by choosing a common site in the two large sets. We may start anywhere on that giant and pay also its diameter. If only a first contact is wanted, truncate at the first visit to the buffer. Previous forbidden paths and a local support can all be excluded from \(J_i\) in this use.

## 4. Finding a cycle free of damaged small sides

At any one construction step forbid all buffers and the supports built earlier, the latter having total order at most \(t^{42}\). Prune from G with that forbidden set. The resulting induced graph J has expansion at least \(1/(2t)\) and omits at most \(t^{83}\) vertices. Thus the set of low sites of J has size at most \(t^{981}\). With the degree assumptions this follows by adding \(t^{83}t^{850}\) to the initial low count. All orders and expansion in the next two sections are measured in this single J.

For any deletion of at most two vertices of J, each component other than the giant has at most \(4t\) vertices. Mark as dirty all originally low sites of J and the union of all these small components **that contain a low site of J**. For one fixed low site w, this union has size \(O(t^3)\). To see it, choose a connected set of \(s=\lceil4t\rceil+1\) vertices containing w. A cut leaving w in a small component must hit this set. For each possible first removed vertex z in it other than w, either w already lies in a small component after removing z, or in \(J-z\) choose a second connected s-set containing w. In the latter case the second deletion must hit this second set. The initial small component covers all further fragments containing w. Thus at most \(s+s^2\) small components of size less than s cover the union. In particular the entire dirty set has size at most \(t^{985}\).

Here is an elementary shorter version of the [physical packing input](physical_chord_packing.md) sufficient for this step. In J take a maximal disjoint family of cycles of length at most \(128\lceil\log_2 n\rceil+1\), covering a set K. In \(H=J-K\), [clean the boundary at lengths two and four](physical_chord_packing.md#2-actual-high-vertex-cleaning). There is a set T of size at most \(d_J+22|K|\), where \(d_J\) counts low sites of J. Every low site of H outside T has degree two, and those sites have disjoint neighbor sets, so there are at most \(|H|/2\) of them. Consequently
\[
           (5/2)|H|-3|T|\le 2|E(H)|\le2(1+1/32)|H|,
\]
where the upper bound uses [high-girth rank](short_chorded.md#2-short-cycles-and-splitting) since H has no remaining cycle at the cutoff. Thus \(|H|\le48|T|/7\). As \(d_J=o(n)\), this gives \(|K|=\Omega(n)\). No bounded-radius theorem is required in this proof.

We now have \(\Omega(n/\log n)\) disjoint cycles each of length \(O(\log n)\le t\). For such a cycle C, let \(D(C)\) be the complement in J of the giant after deleting C. It includes C and has size at most \(t^3\) by §2. Any one vertex w belongs to at most \(\lceil t^3\rceil+1\) of these sets. Indeed a connected set of that many sites containing w must hit C if \(w\in D(C)\), since otherwise it lies in one small component. The C's are disjoint. Thus at most \(O(t^{988})\) choices are excluded by requiring \(D(C)\) to miss all dirty sites, and we can choose one passing C.

Within this \(D(C)\) choose a cycle A maximizing the order of the giant of \(J-A\). The old giant survives connected, hence \(D=D(A)\subseteq D(C)\). Write R for the giant outside D and call sites of D seeing R visible. Every cycle in \(J[D]\) contains every visible site, for a missed visible site would enlarge R. In particular every contact with R is on A. Each site of D has degree at least three in J. Each small side of a cut of at most two vertices that meets D away from the cut has no low sites of J, by the dirty-site choice.

**Two possible interiors.** If at most two sites are visible, deleting them isolates at least one nonempty small component meeting D. This is handled in §5. Otherwise D is just the chordless cycle A and every vertex of A is visible. Indeed \(J[D]\) is connected, since every component off A other than R attaches to A. A second cycle would give either two cycles meeting in at most one site or a theta, whose three pair cycles have just two common sites. Both contradict three common visible sites. Thus it is unicyclic. A tree hanging off its cycle would have an invisible leaf, impossible by the degree condition. Now every site of A has only its two cycle incidences in D, so each is visible.


## 5. Two entrances or a smaller through piece

The aim is a support S of size at most \(2t^3\) with two designated ends a,b and two simple a,b paths in it differing by one or two. We require this escape property for every deletion of at most one further site z of J. At least one surviving end can reach the giant of \(J-(S\cup\{z\})\) by one edge into it. Here the deletion may remove one of a,b. If z is absent just omit it.

First suppose D is the fully visible cycle of §4. For \(z\in R\) let \(K_z\) be the complement in R of the giant of \(R-z\), including z. That giant is precisely the giant obtained in J by deleting A and z, so \(|K_z|\le t^5\) by §2. Each \(K_z\) is connected, since every small component in \(R-z\) sees z. These sets are nested or disjoint. If \(w\in K_z-\{z\}\), the giant outside \(K_z\) survives deletion of w, so \(K_w\subseteq K_z\). If neither site belongs to the other's set, the connected \(K_z\) lies in the giant after deleting w since it contains z and misses w. Thus the distinct maximal sets are disjoint.

Call a vertex of A blocked by \(K_z\) if all its neighbors in R are there. Its neighbor list is nonempty. Join each vertex of A to the vertices at cyclic distance \(\lfloor(|A|-1)/2\rfloor\). This auxiliary graph has at most two connected components and no isolated sites, since the step and the cycle length have gcd at most two. If some auxiliary pair is not blocked together by a single \(K_z\), it gives the desired ends, the two arcs and the escape property with \(S=V(A)\). Indeed deleting z outside A cannot block both. Deleting an end or another cycle vertex leaves R intact.

Otherwise each auxiliary pair is blocked together, so all sites in each auxiliary component are blocked by the same maximal set. Select one defining z for each distinct such maximal set. After deleting these at most two z's, A cannot reach the exterior of the union of those sets and A. That union has size at most \(2t^5+t^3\), hence A lies in a small component.

**Small side.** Both in this last case and in the first case of §4, let W be a nonempty small component meeting D after deletion of at most two sites. Then \(|W|\le4t\) and all its sites are full in J. It has exactly two exterior neighbors a,b. Indeed no full nonempty set of this small order can have at most one exterior neighbor. Keeping just its incidences and that possible neighbor gives a strict one-defect contradiction, after dropping the neighbor if it is a leaf. All these comparisons have order strictly below \(n\le N\).

Use \(S=W\cup\{a,b\}\), keeping all edges incident with W. All through lengths are real. If an end is a leaf, trim it and keep its neighbor as the corresponding end. Two leaf tips cannot coincide. In that case deleting both leaves leaves only that tip possibly deficient. It has at least one remaining incidence by fullness and can be pruned if necessary, giving the same smaller contradiction. Thus after trimming, the ends are distinct of degree at least two, with all others full. [The unit passage theorem](spare_unit.md) now gives two lengths differing by one after restoring the trimmed leads.

If the escape property fails after deleting z outside W (or no z), W lies in a small component of \(J-z\) or of J itself. Indeed a path from W to the giant outside \(S\cup\{z\}\) would have to leave S at one of its ends for the last time. Such a small component would be full because W meets the clean D, contradicting the one-neighbor test. When z belongs to W, the outside test is unchanged from the one with no z. This proves the property.


## 6. Two simultaneous short attachments

Assign two as yet unused buffers to this step. In the graph off S and earlier supports remove every buffer, representing each of the two assigned buffers just by a separate sink vertex with its real incoming contacts. Add a and b as sources with outgoing edges only to their neighbors in \(J-S\). Use ordinary edges off the sources and sinks in both directions. No other site of S is used. An incoming contact at a sink is always realized by one actual edge to a specified member of its buffer.

After forbidding **any one vertex** of this auxiliary graph, including a source or sink, or forbidding none, there is a source-to-sink path of length at most \(t^5\). In fact use §5 with that vertex when it belongs to J and without it otherwise. Enter the surviving giant in J. Its diameter is \(O(t(t^3+\log n))\) by §2. Choose an available sink. The second consequence in §3 provides a route from this giant into the corresponding buffer, excluding S, all prior supports and the single forbidden site if applicable. The prior supports are disjoint from all buffers. These exclusions cost less than \(t^{43}\). Stop at the first buffer contact. The route lies in the indicated auxiliary graph, after removing repetitions.

To obtain a **jointly valid** pair, retain one such path and for each vertex of it retain one path avoiding that vertex. No one vertex separates the two sources from the two sinks in this union. By the vertex form of Menger's theorem, allowing terminals in the separator, it contains two vertex-disjoint directed paths. They use distinct starts and distinct sinks. Their total number of vertices is at most \((t^5+1)(t^5+2)\). This step uses no estimate on a particular prescribed pairing.

Lift the two last edges to their actual contacts. Use the buffer contacts as outside roots. Adjoin both paths up to but excluding those roots to S, taking the last vertex before each root as the new end. The two resulting through paths have the same difference as before. Their whole support has size at most \(2t^3+(t^5+1)(t^5+2)<Q\). It misses every buffer, and no vertex of any earlier support has been used.

## 7. Closing

Repeat §4–6 exactly \(3P\) times using all \(6P\) buffers. Earlier support orders total at most \(3PQ<t^{42}\), as required. The protected sets are the buffers themselves. With the final set of supports and any \(10P\) additional forbidden sites outside a specified pair of buffers, the first consequence of §3 applies since \(3PQ+10P<t^{43}\). The required root path length is at most Q, and the entire interiors of all supports stay free.

Two prices differing by one or two satisfy [the four-price rule](signed_chord_chain.md#1-pair-the-differences) with repetitions. For a unit change take the larger twice and the smaller twice. For a change by two take the larger and the smaller against two copies of the smaller. Thus [the finite joining test](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement) gives a physical cycle of length P, a contradiction. One could equally use any even target in the stated construction range under the denial assumption.

The argument needs no assumption about the number of simple cycles through a logical edge. It does not bootstrap a large expanding induced subgraph of the specified quality from every minimum. Neither do the asymptotic threshold and the comparison at N settle a possible finite first case.

[Finite controls](check_expander_entrances.py) and [receipt](check_expander_entrances.txt) check nested blocking sets, arc choices, the union of short paths avoiding one vertex and sample pruning losses. The two-tree arithmetic has its own tests. These are finite controls on separate steps. Neither they nor the independent readings constitute formal verification.

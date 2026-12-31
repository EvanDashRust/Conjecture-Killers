# A finite decision procedure at any fixed number of deletions

31 December 2026 UTC. Written application of [the one-site procedure](effective_apex_test.md) and [the arbitrary-order band implication](variable_apex_bands.md). The proof needs neither a numerical threshold in the stationary arguments nor a numerical constant in the absolute linear edge bound. It gives a computable cutoff, not a practical census.

## 1. Problem and scope

For each fixed pair of positive integers \(k,L\) with \(L\ge4\), consider the predicate
\[
 \mathcal A_{k,L}:\quad
 \begin{gathered}
 \text{There exists a finite nonempty simple dyadic-free graph G}\\
 \text{of minimum degree three with a set S of at most k sites}\\
 \text{such that every cycle of }G-S\text{ has length below L.}
 \end{gathered}
\]
Under the indicated inputs this predicate is decidable, with construction of a genuine counterexample in the affirmative case. As in the one-site test, if one omits the margin transfer to circumference comparisons, use the alternative output specification allowing an unrestricted counterexample as a separate stop. The other graph comparisons in the proof keep their own order licenses.

First run the one-site test. A positive answer already suffices. For the rest of this note suppose \(\mathcal A_{1,L}\) is false. We use the following consequences:

1. No nonempty simple dyadic-free graph of circumference below L has minimum degree at least two and at most one bivalent. Identify two copies at the bivalent when needed.
2. In a nonbridge block of circumference below L with all sites full except at two designated sites, the through prices have a unit change and satisfy \(p-2d\ge2\), with p maximum and d minimum. This is the initial small test of [the procedure](effective_apex_test.md#3-constants-and-preliminary-finite-checks), after depth-first pruning inside the block.
3. For any 2-connected dyadic-free graph and vertex set Z including its low sites, if deleting Z leaves circumference below L then its order is \(O_L(|Z|)\) by [the band implication](variable_apex_bands.md). We use only finiteness of this constant, to prove eventual stopping of an auxiliary sequence of explicit computations.

Everywhere a low site means internal degree below three in the graph being discussed. A block incidence tree in this proof has one node per block, including the bridges, and one per articulation site. An isolated vertex is handled separately.

## 2. A qualitative bound on the number of sites seeing the deletion

Use any finite simple dyadic-free H, possibly disconnected, with at most d low sites. Fix \(S\subseteq V(H)\), \(|S|\le k\), with circumference of \(H-S\) below L. Mark a vertex outside S if it has a neighbor in S. The number of marks is \(O_L(1+d+k)\). There is no order condition on H and in this step no bound on the lengths of unmarked chains.

To see this consider the blocks of **H itself**. Every leaf block must contain, off its joint, a low site or a site of S. Otherwise a leaf bridge would have a low end. A leaf nonbridge block missing S has circumference below L and at most its one joint possibly bivalent, impossible by item 1. When the joint itself belongs to S, the block becomes of circumference below L after removing the joint. It gives the prohibited one-site example, duplicating the block at that joint if it is bivalent. The same conclusions on numbers apply to single-block components, using any low site or S site present; without one the component is prohibited. Thus isolated components and all terminal blocks together number at most \(d+k\).

By the tree degree sum, the sum of positive excesses over two of the incidence degrees is at most \(d+k\). Thus the sum of incidences at the cut sites in S is at most \(2k+d+k\), and in total at most \(3k+d\) blocks can meet S, since a noncut site can be charged once in place of its incidence allowance. The total number of cut sites counted with multiplicity over these blocks is at most twice their count plus \(d+k\). A nonbridge among them can have a new low site only at such a cut site. By item 3 its order is bounded by a fixed multiple of its number of cut sites, ordinary low sites off the cuts and S sites. These counts sum to \(O(d+k)\). The selected bridges cost at most two sites each. All marks are among these blocks, proving the claim.

## 3. An explicit bound by marks in a 2-connected host

Now require H to be 2-connected with at most one low site, and let \(n=|H|\). Work on **\(F=H-S\)**. Let m count its marked sites as in Section 2. Put
\[
 P=L^2,\qquad D=(10(P+2)^3)^{P+3},\qquad
                         C=10000(P+2)^4D^2 .
\]
We prove
\[
                          n\le C(m+1+k^2).                       \tag{1}
\]
The constants are chosen generously. It is important that the **coefficient of m** has no hidden host-order dependency.

### Size inside one block

For each nonbridge B of F, let t count its own bivalents. Its order is at most \(D(1+t)\). Its depth-first tree has height at most P by the [vine bound](vine_triples.md). At a site v, each child subtree missing all t low sites has full stars except to v and its ancestors. It has at least one edge to that stack. Merge the stack ends in that branch to one new site. A duplicate gives an actual two-edge path between different stack sites. If simple with one incident edge at the merger, prune it; the remaining nonempty graph would have circumference below L and at most one bivalent. If simple with two or more, the graph with the merger deleted has circumference below L. A dyadic is forced by the absence of \(\mathcal A_{1,L}\), duplicating at the merger first if bivalent. When two copies are used all cycles remain in one copy. Thus the forced cycle opens to a power path between distinct stack vertices. The opened path is simple in B and has at most P edges.

Different child subtrees of v give paths with disjoint interiors. At one common price two with the same unordered endpoint pair would give a physical dyadic, by doubling that price. Thus there are at most \(P\binom{P+1}{2}\) such children at v. Over any one level at most t further children have a low site below them, by disjointness. Iterating through the P levels gives the stated bound. The number of edges in B is at most P times its order by depth-first comparability.

### Counting the unmarked chains

Set \(b_0=m+1\). Every low site in F lies among these \(b_0\) possible sites, namely the marks and the possible old low site. Count these as exceptional even when full in F. Each leaf block of F, single-block component and isolate needs one of them, by item 1 or by the degree test on a leaf. Thus they total at most \(b_0\). Sum of positive incidence-degree excesses over two is at most \(b_0\).

A good block is a nonbridge of incidence degree two with no exceptional site off its two joints. All others among the nonbridges are called bad. There are at most \(3b_0\) bad blocks, since degree at least three is paid by the excess and each additional exceptional nonjoint site can be charged once. Their total number of articulation incidences is at most \(7b_0\); the sum of their own bivalent counts is therefore at most \(8b_0\). Their aggregate order is at most \(11D b_0\).

Write g for the number of good blocks and b for the number of bridges of F. Then
\[
                                  b\le g+30 b_0 .                \tag{2}
\]
Indeed remove from the block incidence forest all block nodes or cut nodes of incidence degree different from two, all bad blocks, and the exceptional cut sites. The sum of removed degrees is at most \(20b_0\), by the preceding counts, and there were at most \(b_0\) initial components with edges. In each remaining chain two bridge nodes cannot occur consecutively in the list of blocks: their intermediate cut site would be exceptional. Thus the remaining bridges are at most the remaining good count plus the number of chains. The removed bridges are paid by the leaf and single-block count. This proves (2).

Compress every good block to a single edge on its joints, keeping the other edges of H. The open interiors are private and have no S incidence. The retained bad-block edges and all edges touching S number at most
\[
                      q=11DP b_0 + m + 2k^2 .
\]
Indeed the total number of edges from S to F is at most \(m+\binom{k}{2}\): each extra edge at a marked vertex is paid by a pair of S neighbors, and no pair can occur twice by square exclusion. Edges inside S cost at most \(\binom{k}{2}\).

Each compressed edge is cyclic by 2-connectivity of H: there is an exterior return between its two joints, since a separation of their exterior sides would make one of the joints a cut site. More explicitly, take an outside neighbor of the first joint and connect it to the second joint in H minus the first. Up to the first hit of the second joint the path is outside the good block. The other good blocks on this return can be projected at their two contacts. The compressed edges together with the F bridges form a forest by the block incidence tree. Thus every simple circuit uses at least one of the q other edges, allowing a parallel pair as a circuit.

On any such circuit with a good traversals and e other edges, the simultaneous interval test gives
\[
                  2a\le e+2P(P+1).
\]
Indeed reserve P good blocks for their unit pairs, width P and total lower endpoint at most \(P^2\). Add the rest by overlapping their extremal translates and use the individual margin two. With fewer blocks the inequality is automatic. Every physical realization is simple as the circuit has disjoint open pieces. Apply this inequality to an edge-disjoint cycle decomposition of a uniformly random even subset. Each cyclic edge occurs with probability one half and the number of cycles used is at most the number of included edges of the q kind. Consequently
\[
                    2g\le b+(1+2P(P+1))q.
\]
Together with (2) this gives \(g\le30b_0+(1+2P(P+1))q\). The total order of H is at most \(k+b_0+11Db_0+2b+3Dg\), using the two joints as the only possible bivalents of each good block. Substitution gives (1).


## 4. Detecting the bound by small graphs

Use the explicit C from (1), and fix
\[
      Q=128C,\qquad D'= k+1+Q(P+1).
\]
For integers \(i\ge128C(P+1)\) put \(B=i^2\). Run a finite census of all simple dyadic-free graphs of order at most \(2B+k+Q(P+1)\) with at most \(D'\) low sites and a deletion of at most k specified vertices leaving circumference below L. Count the sites outside this deletion incident with it. Stop at the first i at which **every** such count is at most i. This terminates by Section 2 at the fixed parameters \(k,D'\); it requires no numerical estimate in that section.

We claim every H of Section 3 satisfies
\[
                        n\le\max\{B,2C(1+k^2)\}.               \tag{3}
\]
Suppose \(n>B\). Construct a tree of bags for F with at most \(|F|+1\) nodes, each bag of size at most \(P+1\), and assign each vertex to one home bag, at most one vertex per bag. This is immediate from its block forest. Start each component at a physical root in its own singleton bag, attaching these to one common empty bag. At each block reached through a site x, take a depth-first tree there rooted at x. Give every other site one new bag consisting of the tree path to it from x and the site itself. Attach the tree of these bags to the existing home of x, and continue at the other sites. Each edge is covered and each vertex occurs in a connected subtree of bags. The depth bound within one block is at most P. The same convention works for bridges and isolates.

Root at the empty bag. From the bottom select a bag when its uncut descendant part including itself exceeds B in node count, then remove its entire current descendant part from further accounting. This marks a set T of at most \(2n/B\) bags. The components after deleting just T have at most B nodes. Write X for the union of the bags of T. Then \(|X|\le 2(P+1)n/B\). A site outside X belongs entirely to one component of the remaining tree. Any F neighbor outside that component must be in one of its neighboring T bags by the connected occurrence condition.

For components with exactly one neighboring T bag, group those with the same neighboring bag into lists of size at most \(2B\) in node count by accumulating to at least B and leaving a possible last smaller list. There are at most \((n+1)/B+|T|\) such groups. For components seeing at least two T bags keep each as its own group. Their total incidences with T are at most \(2|T|\) by contracting each remaining component in the tree and using the forest edge count. Their number is at most \(|T|-1\) when T is nonempty. A sole component with no neighbor, when T is empty, is taken alone. Thus there are at most \(6n/B\) groups, and the ones with more than Q neighboring T bags have at most \(8n/Q\) nodes in total.

For each other group take the induced graph on its sites outside X, **all of S**, and the union of the neighboring T bags. All the original stars at its sites outside X and S are retained. The graph has order at most \(2B+k+Q(P+1)\); at most \(D'\) sites can be low. It passes the test at this i, so at most i sites of this group outside X can have been marked. There is no count of distinct marks inferred by merging labels, and no requirement that the different induced graphs be disjoint on their boundaries. It follows that
\[
                     m\le 6n/i+8n/Q+2(P+1)n/i^2
                           \le n/(2C).
\]
Together with (1) this proves (3).

## 5. Finishing the decision

If a full example exists take a connected component. In the 2-connected case its order already satisfies (3). Otherwise it has two end blocks, both nonbridges by minimum degree, each with at most one low vertex inside it and with its inherited deletion set of size at most k. Thus both satisfy (3). If they meet, retain their union. They meet only at the common joint and all sites are full. If they are disjoint, join their two joints by a single bridge. Again all sites are full, and no cycle uses the bridge. These are simple graphs with no dyadic and the union of the two inherited deletion sets is still of size at most k. Therefore a positive answer has a witness of order at most twice the bound (3). Exhaust that finite range.

This proves the procedure under the cited written inputs. In particular it is a uniform algorithm in the pair \(k,L\), not just a nonevaluated existence bound separately for each pair. Nothing here bounds k or L for an arbitrary first obstruction, and none of the calls to the very large census has been represented as completed.


[Finite controls](check_aperture_census.py) and [receipt](check_aperture_census.txt) test the deepest-site reduction with marked small bases, the blockwise depth-first tree of bags and its partitions, and selected arithmetic budgets. The tests are independent bounded checks of these reductions. They are not a search at \(B_r\) or a proof of the upstream analytic and graph-theoretic inputs.

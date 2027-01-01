# A small binary rank loss confines non-singleton edge signatures

1 January 2027 UTC. This is a finite theorem for any simple 3-edge-connected graph. The weighted consequence is a way of obtaining an **odd** divisor test from short simple cycles on a skeleton, even when those cycles fall short of generating the full binary cycle space. It does not assign an actual route to a binary sum.

## 1. The graph theorem

Let T be a finite simple 3-edge-connected graph and \(S\subseteq\mathcal C(T)\) a binary subspace of codimension h in its binary cycle space. The signature of an edge is its coordinate functional restricted to S. Group together edges of equal nonzero signature. Call an edge isolated in this grouping if its nonzero group has size one. Write F for the union of the **size-two** groups.

* At most \(3h\) edges have zero signature. At most \(24h\) edges belong to groups of size at least three.
* Contract every connected component of \(T-F\) to a site, retaining the F edges even at loops. In this multigraph, apart from \(O(h)\) exceptional edges, the remaining edges are doubled paths and doubled cycles, each doubled step a genuine size-two group. Isolated sites are allowed. If \(h=0\) all edges were isolated in the grouping from the start.
* In particular the exceptional edges and the two types from the first bullet can be removed by deleting \(O(h)\) vertices of T. Inside each contracted part every surviving edge then has nonzero singleton signature. Between parts there are only the displayed doubled steps, or subsets of them.

The conclusion does not say there are just \(O(h)\) repeated edges in total. The two rails of an arbitrarily long prism can occur in pairs of equal nonzero signature for a subspace of codimension one.

## 2. Projection on selected groups

For any chosen edge set D contract every component of \(T-D\), keeping all edges of D, including loops. Write J for this connected multigraph, v for its order and m for its edge count. Every proper nonempty cut in J has at least three edges. The projection of \(\mathcal C(T)\) onto D is exactly \(\mathcal C(J)\). Indeed the necessary parity at a contracted site is sufficient, by joining the odd sites in the corresponding connected piece of \(T-D\), using its spanning tree over the binary field.

For D consisting of the zero-signature edges,
\[
                             h\ge m-v+1 .
\]
At \(v=1\) the conclusion \(m\le3h\) follows directly. Otherwise \(3v\le2m\) implies it as well.

For D consisting of whole nonzero groups, let c be their number, \(s_i\) their sizes, and let B have one column per group, its degree-parity vector in J. Loops contribute zero. Put \(j=\operatorname{rank}B\). Every vector of the projected S is constant on each group and the vector of these c values must be in the kernel of B. Therefore
\[
                           h\ge m-v+1-c+j.                        \tag{1}
\]
Any degree-three site of J occurs in the support of at least one basis column, since its three incidences cannot have even parity in every group. This elementary observation will be used twice.

Take first just groups of size at least three. At \(v=1\) use \(c\le m/3\) in (1). Otherwise
\[
     h\ \ge\ (2m/3-v)+(m/3-c)+1+j .
\]
Both parentheses are nonnegative. There are at most \(3h\) sites of degree above three since \(2m-3v\le3h\). The number of degree-three sites is at most \(6j+2\sum_i(s_i-3)\le12h\), by counting the possible supports of a basis of B chosen from its columns. Consequently \(v\le15h\), \(2m\le3v+3h\le48h\), as claimed.

## 3. Pairs

Take D equal to F. Now \(c=m/2\). Again \(v=1\) is immediate, with at most \(2h\) edges. Otherwise put
\[
     v_3=\#\{x:\deg_J x=3\},\qquad
     E=\sum_{\deg_J x>4}(\deg_J x-4).
\]
Equation (1) gives
\[
                       4(h-1)\ge E+4j-v_3.                       \tag{2}
\]
Choose a basis of j columns of B. Each support has size at most four. For each vertex x let \(b_x\) count the chosen supports containing x. Each cubic vertex has \(b_x\ge1\), so the deficit
\[
     4j-v_3=
       \sum_{\text{basis columns }A}(4-|\operatorname{supp}A|)
           +\sum_{\deg x=3}(b_x-1)+\sum_{\deg x\ne3}b_x           \tag{3}
\]
is nonnegative, and at most \(4h\).

Call a basis column clean if its support consists of four cubic vertices occurring in no other basis support. Every column of B either misses those four or contains exactly those four, since all columns are binary sums of the basis with support size at most four. Any pair with a single incidence at one of the four therefore uses all four as its four ends. Moreover **every** pair with any incidence there has a single incidence at each of the four. To see this, the clean basis pair gives one incidence at each. If another pair using one of these vertices had two incidences there, it would consume both remaining incidences. But then parity at that vertex on S would force the clean basis pair to be zero on S, impossible. No loop is possible at a cubic vertex by the cut condition. Thus the four vertices have no edge to any other vertex. By connectedness this case can occur only when \(v=4\), with bounded edge count. If \(h=0\) there can be no pairs at all, since a pair of identical coordinates on the full cycle space would be a two-edge cut or contain a bridge. For positive h the bounded case is absorbed in \(O(h)\).

Without a clean basis column, the number j is \(O(h)\). Indeed every deficient support, every incidence outside the cubic sites and every incidence at a multiply used cubic site can account for the failure of at most one basis column per such occurrence. At a multiply used cubic site \(b_x\le2(b_x-1)\). Thus \(j\le2(4j-v_3)\le8h\). By (2)–(3) the total degree of all sites of degree different from four, and all sites with \(b_x>0\), is \(O(h)\). In detail \(v_3\le4j\), the sites of degree above four have total degree at most \(5E\), and there are at most \(4j\) other supported sites.

Exclude all pairs touching one of these sites. Among the remaining edges every endpoint has degree four in J and all parity columns vanish at it. No loop at such a site is possible since the cut there must have at least three edges. Thus each remaining pair consists of two parallel edges. Each site is incident to at most two such pairs. On replacing each by a single step one gets paths and cycles, as asserted. The graph after contracting still refers to actual components of \(T-F\), so any surviving edge within a part is an original edge of \(T-F\) except for F loops, which have just been excluded. This proves the theorem.

For the prism with k rungs use S spanned by its k square faces. Their independence follows by looking at one rail. The full cycle rank is \(k+1\); the corresponding rail edges have identical signatures in pairs. Thus \(2k\) repeated edges are possible at deficiency one.

## 4. Short cycles and odd divisibility

Give T genuine private edge options with positive integer costs. Use the binary span S of all simple T cycles with some lift of price at most L. Let \(M=|E(T)|\) and \(d=1+\lceil\log_2(2M)\rceil\). Assume an odd integer g divides every lifted simple cycle price at most \((d+1)L\). On an edge with nonzero signature, any two options of cost at most L have the same residue modulo g. Indeed replace on a witnessing cycle of price at most L, keeping all other choices. The new price is at most \(2L\). Retain minimum costs as representatives.

**Every group of identical nonzero signature has sum of representative prices divisible by g.** Choose rows consisting of a basis of S from the short cycles with minimum prices. For each set of at most d rows their binary sum is an even set of price at most \(dL\). Its price vanishes modulo g by decomposing it into simple circuits. This is an arithmetic identity, without any common-circuit assertion. The identity for the Boolean XOR of k rows in terms of all nonempty intersections has coefficient \((-2)^{k-1}\) on the full intersection. By induction and oddness of g every intersection of up to d rows has price zero modulo g. Inclusion-exclusion allows any mixture of positive and negative row tests of total depth d, provided at least one row is required positive.

Among any remaining set of distinct nonzero signatures choose one by at most \(\lceil\log_2(2M)\rceil\) row tests, using a row splitting the current list and keeping a smaller nonempty side at each step. If necessary add a row positive at the final signature. The selected pattern thus has total price zero modulo g, and distinguishes this signature from every other one **still on the list**. Subtract the already proved zero group totals and remove it. Iterate. In particular every nonzero singleton edge has all its options of price at most L divisible by g.

This argument requires the odd part. For an even divisor, deducing the price of all intersections by dividing out arbitrary powers of two would be invalid. The arithmetic alone also says nothing about enforcing several options on a common cycle with an exterior.

## 5. A working-graph consequence

Use [the physical central construction](expander_finite.md#2-geometry-and-the-integer) of a large working graph K at rate \(1/(4t)\) on \(u-o(u)\) sites, \(u/t^2\to\infty\). Its simple skeleton is T. Suppose the binary short span in §4 has deficiency \(h=o(u/t)\). Then after explicitly deleting \(O(h+1)\) sites and quarter-pruning one can arrange that every remaining anchor cycle uses only links of the original T with nonzero singleton signature. If there are long options above L on some of them, allow also the deletion of the endpoints of those links at their actual count.

Here are the size details. Delete the poles of all exceptional edges of §1, including both edges of any excluded pair. The explicit cost is \(O(h)\). Leave their open parts in place. These are then isolated from the anchors, of size at most \(8t\). Delete also the endpoints of the at most two edges of one doubled step on each remaining contracted cycle to open it to a path. There are only \(O(h+1)\) contracted paths or cycles, since the original contracted graph was connected and only \(O(h)\) edges have been excluded. To disconnect a path between two consecutive parts one may likewise delete at most four more poles.

At the level of the original working graph allocate every surviving anchor, anchor group and open part inside its contracted part whenever it has only contacts in that part. Assign an open part still crossing two consecutive parts to either one. Components off the anchors can also be left separate when they have no contacts. An extra cut through the ordering at one step costs at most four poles. All components not in the giant after the initial cuts have summed order \(O(t(h+1))=o(u)\) by expansion. Thus one contracted path, allowing one isolated part, contains \(u-o(u)\) sites. At a weighted median part of that path cut immediately before and immediately after it. The left and right portions have assigned order at most \(u/2\); after this cut the unique giant still has order \(u-o(u)\) and must lie in the median part. Open parts across those two steps are separated from it by deletion of both poles. The same holds after fresh quarter-pruning or cumulative pruning when its budget covers these additional \(O(h+1)\) explicit sites. Every lifted cycle between the surviving anchors still projects to an actual original T cycle, as in [the ball test](expander_multiscale.md#4-the-stable-trial), and it stays inside this one part. This proves the consequence. Additional long-option deletions need their own small-budget hypothesis.

This is a conditional compression of the sources of an odd divisor. A rank bound on the initial X need not survive arbitrary vertex exclusions. In particular the estimate on [the optimized quotient in the original graph](expander_basis_moment.md) should not be asserted again after deleting a few high vertices, without accounting for the newly low sites.

## 6. Controls

Run `python -B expander_binary_checks.py` with NetworkX. [The script](expander_binary_checks.py) tests all codimension-one subspaces and additional random subspaces in the finite edge-connected atlas range through order six, 96 prism obstructions, and the bounded-depth odd-factor arithmetic, including a failure of even-factor division. [Receipt](expander_binary_checks.txt). These are finite checks of the grouping argument. They do not assert that a binary rank bound survives additional deletions.

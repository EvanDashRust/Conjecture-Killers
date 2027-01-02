# Few direct links and two-edge returns across all uncovered rails

2 January 2027 UTC. A signed interval in [the clock core](clock_core.md) may contain arbitrarily many rails. Two different rails can have different divisors in the two possible orientations. We nevertheless bound the **total** number of short contacts at the price of the number of little bins, with no factor for the number of rails. The dense case uses one small support giving two true terminal choices at a fixed pair.

## 1. Statement

In one interval graph take vertex-disjoint oriented paths \(R_i\) with ends \(a_i,b_i\), permitting a singleton, and lengths at most L, where L grows at least as a fixed positive power of the host order n. Suppose that at any ordered pair \(i,j\), including equal names, all simple \(a_i,b_j\) path lengths through \(L^6\) belong to one residue class modulo some integer greater than a fixed \(g\ge 2000\). Empty and singleton lists are allowed. Assume the graph is simple and has no square. The assertion applies to the uncovered paths from [the full interval test](shared_full_clock.md#1-data-and-conclusion) before the additional deletions of the clock core. The power 6 can be replaced by any cap dominating \(10L+O_g(\ln^6(2n))\).

Choose disjoint intervals of sites on these paths with N total sites and b intervals. Consider any paths of price one or two between different chosen sites, otherwise off **all** the displayed paths \(R_i\). Omit the original rail edges. Require disjoint open interiors between the contacts and use distinct physical edges. The tips can repeat. Then their number is at most
\[
                         \boxed{10^4(N/g+b)} .                   \tag{1}
\]
We may take every direct edge and any packing of the two-edge paths with different internal vertices. In particular all but \(O(N/g+b)\) positions have no direct nonrail edge to the chosen sites. With an extra deletion of \(O(N/g+b)\) sites off the rails, no two-edge contact to another chosen position remains. The second statement uses one internal vertex per member of a maximal packing.

In the [linkage core](clock_core.md#1-setup-and-conclusion), with all its indicated physical inputs, apply this in every full interval separately. A direct connection in J between two retained rail portions is either an old rail edge or one of the tested contacts. The same holds for two-edge connections through J with middle site off all the original rails. Thus at constant g the bound is \(O(M/g)+o(M)\) on the combined lists. Here M is the original linkage order. This does not charge arbitrarily many longer contacts or all occurrences of an unbounded-degree middle vertex as separate private passages.

## 2. Multiplicity at a pair of bins

Subdivide each chosen interval into consecutive bins of at most \(h=\lfloor g/20\rfloor\) sites, allowing a final shorter bin. There are at most \(N/h+b\) bins. A contact within one bin must cost its old span by testing the single replacement on that rail. A price-one path of this span is an old edge and a price-two one would give a square. Therefore these contacts are absent.

Consider first two bins on different rails i,j. Write x and y for the coordinates on the two oriented rails and p for a contact price. Traversing the contact from either side gives the two prices
\[
                     x+p+|R_j|-y,\qquad y+p+|R_i|-x
\]
where the lengths count edges. Comparing two contacts, the differences separately have magnitude less than g. Both must vanish by the respective tests, even with unrelated divisors. Thus prices agree and coordinate changes agree. Equal tips throughout are impossible by simplicity or the square condition. The two pairs of tips therefore increase strictly in the same order with equal advances. Detour along the opposite rail between the contacts, using both to start and end on i. This is a simple path with price increase \(2p\) over the i route, impossible.

For two bins on the same rail separate prices one and two, and write the tips in rail order as x,y. At a fixed price p the changes of the single substitutions agree, so again both coordinates have equal advances. If different, write their positive common advance as d. The two spans interlace strictly since they cross the same bin cut. The two-ear reversal replaces the stretch between the first and last tips, omitting \(2d\) old edges and paying \(2p\). Thus \(d=p\) by the same single-pair test. This allows at most two contacts per price, since among three the largest advance is a sum of two positive ones. All the tested prices here are through \(4L+4\).

## 3. A compact robust graph on bins

Use one actual representative contact per adjacent pair in the simple graph on the bins. Write v for its order. If it has fewer than \(40v\) edges we have (1) by §2. Suppose otherwise. Among induced subgraphs H of order \(r\ge3\) maximize
\[
               |E(H)|/(r-2)^\gamma,\qquad
                           \gamma=1+1/\ln(2n).
\]
The ratio exceeds ten, since at the full graph it is at least \(40/e\), with e here the base of the natural logarithm. In particular \(r>4\). Removing one site in H shows that every degree is at least
\[
    |E(H)|\big(1-(1-1/(r-2))^\gamma\big)
                        \ge |E(H)|/(r-2)>10 .
\]

In a separation into two nonempty sets of sizes \(a\le b'\), with no edges between them, and a cut of size t, one has
\[
                           t\ge 2+a/(8\ln(2n)).                \tag{2}
\]
Both sets with the cut added have at least three sites by the degree bound. Put \(s=t-2\), \(z=r-2=a+b'+s\). Comparing with the two induced sides gives
\[
                 1\le ((a+s)/z)^\gamma+((b'+s)/z)^\gamma.
\]
This precludes \(s\le0\) by strict convexity. If \(s<a/(8\ln(2n))\) then \(x=(a+s)/z\le9/16\), so \(x^\gamma\le x(1-7/(16\ln(2n)))\) by concavity of the power \(1/\ln(2n)\). Using the linear bound on the other term now makes the total less than one. This proves (2).

Thus H is 3-connected and even after deleting two sites or fewer its diameter is \(O(\ln^2(2n))\). Grow a ball to more than half the remaining graph. Until the next ball has reached this size the sites outside it are at least as numerous as the current ball. By (2) the gain is at least its present size divided by \(8\ln(2n)\). Two such large balls meet.

## 4. Splitting back into actual contacts

In each H bin take the smallest rail portion containing all the selected H contact tips. Join these portions by their actual contacts. This is a true physical subgraph. In each portion suppress bivalent sites, retaining the intervening physical paths for every edge. This includes absorbing a bivalent extreme site into the first contact there. Write K for the resulting weighted graph. For a singleton portion keep its one site. A bin has at least one surviving site since the H degree exceeds ten. Its survivors are a path of sites, possibly trivial, of size at most h. Between bins the graph still has just one link per H edge. It is simple. Edge lengths satisfy
\[
                       1\le w_e\le2h+2<g/2 .
\]
Each weighted edge has its own real path with a private interior.

K is 3-connected. Indeed after up to two vertex deletions all the untouched bins lie together by (2) on removing the affected bins. For a nonempty surviving portion of a broken bin, take a component of its remaining path on t' vertices. Every vertex originally had degree at least three. If d sites were removed from this bin, the component had at least \(3t'-2(t'-1)-d=t'+2-d\) links into other bins. At most \(2-d\) of them could go to other affected bins since H was simple. Thus it still reaches an untouched bin. This also gives diameter \(O_g(\ln^2(2n))\) after any two vertex losses, measuring even the weighted prices. Indeed an H path lifts inside each untouched bin at a cost bounded in g per step.

We will need the same bound after any two **mixed** losses of vertices or edges of K. Connectivity follows from 3-connectivity: after one site the graph is 2-connected, and without a site loss it is 3-edge-connected. After the vertex losses take a shortest-path tree. The edge deletions split it into at most three parts of diameter at most twice the old bound. Connecting the parts by surviving links proves the claimed cost for all mixed losses.

## 5. A small signed test with three branching sites

Choose two distinct physical sites x,y of the represented K giving a common terminal comparison for all x,y paths in that representation of cost \(O_g(\ln^6(2n))\).

* If it meets at least two displayed rails, take the first hit x on one and last hit y on another. Use the initial and final flanks on those rails.
* Otherwise take the first and last on the one rail. There are at least two sites since the bins were separate.

These flanks are disjoint and touch the physical K only at the indicated sites. Thus the paths have one fixed translation into the selected ordered terminal list. The entire K could have high price, so we first reduce its support.

Put into a set S of K vertices the two sites x,y when retained there, or both ends of each K edge carrying one of them. Select three other different K vertices, avoiding this initial list. This is possible by the size of H. At each of the three retain three incident K edges. Put their ends into S too. The set S now has bounded size. None of the selected three-edge stars uses a link with x or y strictly inside it.

Keep those star edges and the edges carrying x,y when needed. For each pair of different sites in S choose in K a short path as in §4. For each possible one loss of an internal vertex or edge of that path choose another path avoiding the loss. For each such first loss and each possible second one on the new path choose a further path avoiding both. Use all these paths as a single support. This costs \(O_g(\ln^6(2n))\) weighted edges in total. Any two losses missing the prescribed endpoints still leave those endpoints connected: take the first path if possible, its appropriate backup if one is hit, then the additional backup only when the second loss also interferes. This works for all of S simultaneously.

Subdivide the links carrying x,y at those sites. A deleted subdivision site counts as one edge loss in K. Keep the block containing S. It exists since at least three sites remain inseparable under any one other loss. It contains the two marked positions x,y as well, since any link included between S sites lies in their block, including its subdivision. Paths between S sites after any two losses stay inside it by the single-joint property. Add a formal marker joining x,y, parallel to a real link if necessary. Every simple x,y path omitting this marker in the support is a genuine path with only the stipulated price in the sense of the congruence, by its fixed flanks and the cost bound. No path beyond the short test has been used for that assertion.

Use [the marker-preserving torso reduction](radial_light_blocks.md#2-a-small-block-with-no-specified-pair-of-entrances). At a separating pair retain the side containing every surviving S site and represent a discarded component by a passage across the pair. When the marker is in that component use a passage containing it, so the marker denotes a fixed exterior after this step. Such a passage exists by the 2-connected completion of the discarded component at the pair; the marker edge itself can be kept if it already joins those poles. Keep the marker in preference to a parallel edge for purposes of the simple torso. The common exterior is preserved on subsequent suppressions by composition. The retained S vertices stay inseparable by two losses, and every change lifts by its own private representation. Thus every simple terminal path of the final simple 3-connected torso omitting its marker has a common additive extension to a genuine x,y path in the small support. Any selected star edge lost to a parallel marker has both ends among the **final** marker ends, since those ends belong to S in such a collision and are never removed.

In [the ordered bands](../../astra63/clean_strands.md#decomposition-and-clean-pieces) every edge internal to one band has twice its price in the difference of two terminal differences by [the four-path identity](../../astra63/two_differences.md). That price must therefore exceed \(g/2\) by the common terminal congruence. In particular it cannot be any of our retained light edges. At each nonterminal at most two incidences can remain light: one seam to each neighboring band at an interior band, with a possible edge to an original terminal taking the place of the missing seam at either extreme band. The graph is simple and the seam ends in a band are distinct. At least one of the three selected centers is a nonterminal and retains all three of its light incidences, impossible. This proves (1).

## 6. Counting all incidences into multiply attached vertices

In fact the number of actual edges between the chosen sites and off-rail sites seeing at least two different chosen sites is at most
\[
                            10^6 (N/g+b).                       \tag{3}
\]
The constant can easily be decreased. Use §1 to bound the number of different such outside sites, taking one two-edge path through each. More precisely the bin count in §§2–3 gives at most \(160(N/h+b)\) of them. At any one such outside site at most one incidence comes from a given bin, by the same-bin two-step test. Now form the **bipartite** graph on the bins and these outside sites, using all the incidences. The density argument of §§3–5 applies to this simple graph as well. In the splitting step retain each outside vertex itself as a singleton bin with all its incident real edges. This still gives a simple graph of light edges and, in the dense case, there would be at least two original bins in H since all neighbors of an outside site are original bins. The terminal flanks in §5 remain available. Thus this bipartite graph has at most \(40(161)(N/h+b)\) edges. Since \(h\ge g/21\), (3) follows. No multiplicity need be assigned to different pairwise paths at one outside vertex.

There is a further version for mutually disjoint stars of short paths. Each star has at least three **different** chosen rail tips, a center off all rails and paths to its tips otherwise off all rails and disjoint except at the center. Assume different stars are entirely disjoint, and every leg costs at most \(r\le g/10\). Then the number of tips is
\[
                              O(r(N/g+b)) .                     \tag{4}
\]
For each star take a pair of tips in different rails if available. Otherwise among three tips in order take a pair for which the distance via the center differs from the span. Such a pair exists since chaining via a middle tip would double its positive leg compared to the direct option through the center. These contacts run between different bins, since a nonzero change within one bin is impossible. The two-bin argument still works at prices through \(2r\), grouping now by those prices, with all small numerical comparisons below g. Within one price at most two chosen contacts can occupy a fixed bin pair: all their tips on the rails are distinct. The dense-graph argument applies to the resulting representative links since \(2h+2r<g/2\). There are therefore \(O(r(N/h+b))\) stars. Each star has at most two tips in any bin by the three-tip test. The bipartite graph on stars and bins with one representative per incidence has at most 40 times its number of vertices in edges by the same argument with a singleton center at each star and its true short legs. Restoring a factor of two proves (4).

[Checks](shared_clock_chords_check.py) and [receipt](shared_clock_chords_check.txt) test same-bin-pair comparisons, mixed losses under splitting, and the small-separator numerical inequality. The projection uses a small collection of paths for connectivity before taking a single genuine terminal traversal.

# Two fresh bins, II. Activation even when the third tip can move

31 December 2026 UTC. We prove (5) of [the services argument](paid_bin_services.md#4-two-thresholds-on-an-a-site-block), using the actual H-label arms and the movement representatives there. This supplies the deferred input for its image argument.

## 1. A large family would yield many priced blocks

Assume \(\Omega(m/A)\) busy full blocks have a tag. Discard blocks meeting H, or whose needed access alone costs more than \(A^{11/10}\). The count lost is \(O(|H|+n\Lambda/A^{11/10})=o(m/A)\). We use only the true H and **not** the temporary labels in part I §5. Use a single movement record at each available origin. The first and last \(2Q\) sites per block can be ignored among its movement candidates. There are still at least \(A^{1/2}/2\) in each busy block. No trimming of possible tag sites is needed.

Apply [the partner localization](paid_bin_services.md#3-controlling-the-partner-lists) to these directed representatives. Their degree bound in these lists is \(O(K)\). Thus all but \(o(m/A)\) of the blocks have one partner bin each, and the opposite hulls have multiplicity \(O(K)\). Enlarge each such hull inside that same bin by Q at either side. This includes every tip of a paired variation in the opposite bin. For a tripod with two X contacts, both lie in the current block by the origin trim. The enlarged hulls have multiplicity \(O(KQ)\) and total order \(O(KQ m)\). Discard any block whose enlarged hull hits H or has more than \(A^{11/10}\) sites, at cost
\[
                       O(KQ|H|+ KQ m/A^{11/10})=o(m/A).
\]
No assumption on prices along a path between two *different* bins is used in these costs.


In this invocation list a designated representative on both of its bins, even when the actual movement will always start on its designated side. This only costs a bounded multiplicity factor. In each surviving block greedily keep five records with all their X and Y representative spacings above \(3Q\), and in different resources. At each choice \(O(KQ)\) candidates are excluded, using the tip degree and the bounded number of records in one W. The choice is possible since \(KQ=o(A^{1/2})\). Take three in corresponding orders after a possible reversal on Y. Every indicated tip substitution in their own tripods therefore retains the strict order of the three records on each rail.

## 2. The small gcd and the true label approaches

Use X straight as reference. The three records give choices for any one detour between two of the indicated X sites, using their crossings and the Y portion between their opposite tips. All passages are simple; two different crossings used in a choice come from different resources. The third tip of an individual tripod is never required on the crossing path. Variations between choices at a single record are not required simultaneously.

Write \(x_i,y_i\) for the three pairs of coordinates in their orders, and \(p_i\) for any fixed representative prices. Through changes include zero and
\[
      T_{ij}=p_i+p_j+y_j-y_i-(x_j-x_i),\qquad
                           T_{12}+T_{23}-T_{13}=2p_2>0.
\]
Use the full offered list of such choices, including other indicated prices and endpoint variations. Its difference gcd g therefore divides \(2p_2\). A unit or a two-step crossing in the middle gives \(g\mid4\), and if the middle has a price difference one or two we get \(g\mid2\).

For a middle tripod let a be the leg at the movement origin \(x_2\), of length one or two.


* If the other X tip has leg b, its distance along X to \(x_2\) is \(a+b\) by same-bin exactness. Switch the middle tip in \(T_{12}\), then in \(T_{23}\) as a separate comparison. The two changes are \(b-a\pm(a+b)\). In particular \(g\mid 2a\).
* If the two Y tips have legs b,c, use b as representative. Their Y separation is \(b+c\). The analogous changes are \(c-b\pm(b+c)\). Hence \(g\mid2b\) and \(g\mid2(a+b)\), again giving \(g\mid2a\).

Thus \(1\le g\le4\). In fact \(g\mid4\). If \(g\mid2\), take the site's assigned H access in the block even at an arbitrary cost. Use the two straight portions of the block to its start, in different tests. Their two cap prices sum to the straight reference plus twice the access cost, giving a recurring dyadic residue after subtracting the reference. This is also valid if the access uses one of the movement resources: its own block makes no through detour in an end test.

If \(g=4\), the middle record has a two-step entry to a specified vertex with a power arm from that entry's middle v to H. This covers an entire two-step crossing and the two-step leg in a tripod. For an arm of odd power price (one), use the straight approach to \(x_2\) followed by one edge to v and this arm. Its extension from \(x_2\) has even length. For an even arm use, separately, the two portions of the **detoured passage** through records 1 and 2 up to v, each followed by the arm. This arm meets the chosen passage only at v by the movement condition. If c is the arm price, the sum of these actual cap prices minus the **straight** reference is
\[
                              T_{12}+2c\equiv0\pmod4.
\]
We needed no parity assertion on the direct approach at a different tag. All stated costs are \(O(A^{11/10})\).


## 3. Selection and real openings

Use
\[
                        J=\lceil n^\delta\rceil
\]
for a sufficiently small fixed \(\delta>0\), less than \(\nu/10\) and \(\theta/10^5\). Thus \(J|H|\log n=o(m)\). Use [the independent placement](occupied_repeated_setup.md#5-independent-placement-of-the-stations) with these A and J. Here are the checks on the hypotheses.

* Color the original bins red for source X and blue for Y, retaining at least a quarter. All opposite intervals are contained in enlarged blue hulls, each of order at most \(A^{11/10}\), of multiplicity \(O(KQ)\).
* An ordinary W can support a selected movement in at most four distinct source blocks, since each uses a fresh tip of the W. It can likewise appear at a tag in at most four blocks. Include conflicts whenever one W is shared across candidates. Direct edges have the same property. The additional already assigned H arms can have conflict groups of size \(\Lambda\); charge them too. The total conflict degree among candidates is \(O(KQ A^{11/10}+\Lambda)=o(A^2)\). The shared final H labels themselves do not count as conflicts.
* Divide red bins into J-site intervals and then into \(A^3\)-site subintervals. Drop partial ends, intervals hitting H, and candidates straddling subinterval boundaries. The occupied length lost is \(o(m)\) because \(A=n^{o(1)}\), \(B\gg J\), \(J|H|=o(m)\) and \(A\to\infty\). Among the \(\Omega(m/A)\) remaining candidates, \(\Omega(m/A^3)\) subintervals have \(\Omega(A^2)\) candidates each. An independent random choice of one per such subinterval, discarding conflicts, leaves \(\Omega(m/A^3)\) stations. Extend each to its \(A^3\)-site subinterval by straight X ends without changing the cap residue or variation. Each station and both caps cost \(O(A^3)=J^{o(1)}\).


The [station spacing calculation](monotone_occupied_strips.md#2-consequence-of-a-dense-set-of-adjustable-stations) now applies with fixed bound four. On \(\Omega(m/J)\) different disjoint J intervals we have a positive fraction of \(J/A^3\) stations, with constants independent of n. The spacing calculation supplies a power opening of price at most \(4J\) in each, or already closes a forbidden cycle. Indeed at an end use only the actual cap mentioned in §2, and at intermediate stations use only through choices. All actual paths avoid H except at the two outside ends. The extensions on X are disjoint from the Y test portions, and no other attachments are used. Distinct openings are private off H.

The fixed-power projection bounds their count by \(O(|H|\log n)=o(m/J)\). This contradiction proves (5) and hence (6') in [part I](paid_bin_services.md). In particular one may remove **all** sites within three positions in their own bins of any tag by removing \(o(m/A)\) intervals of total size \(o(m)\): enlarge the marked A-blocks by three at the ends and include final incomplete blocks with their neighbors as needed. No power rate is claimed here.

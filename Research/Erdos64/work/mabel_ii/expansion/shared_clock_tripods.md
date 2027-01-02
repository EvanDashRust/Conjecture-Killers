# Short first legs of tripods meeting several clock rails

2 January 2027 UTC. For the [clock chord problem](shared_clock_chords.md), a three-contact tree need not be short throughout. The other two legs may reach far away along two different rails and may have arbitrary prices up to the support allowance. The key when two tips lie in the same bin is that **one** small signed identity holds whichever of those tips is selected.

## 1. Result

Use the [ordered terminal comparisons](shared_clock_chords.md#1-statement) at cap \(L^6\), with disjoint oriented paths \(R_i\) of length at most L, on the same price inputs and [full-interval clock](shared_full_clock.md#1-data-and-conclusion). Here \(L\ge n^\epsilon\) at some fixed positive exponent relative to ambient order n, and \(g\ge2000\) is fixed. Use the same b disjoint intervals of sites across the \(R_i\), total order N, and the same bins through \(h=\lfloor g/20\rfloor\) sites.

Consider a family of physical tripods, each with three distinct tips on the chosen sites and all its other vertices off **all** \(R_i\). Its unique branching site is called its center. The tripods have pairwise disjoint open parts. Tips of different tripods can coincide, except that a distinguished tip x on each is different across the family. The leg from x to the center has length at most \(g/10\); allow each other leg length through \(L^3\). Assume the entire tested paths and trees occur in the interval graph supplying the signed tests.

Then
\[
  \boxed{\quad
       \#\{\text{tripods meeting at least two different rails}\}
                                   \le 10^6(N/g+b).\quad}       \tag{1}
\]
The same charge includes all tripods meeting three different bins even within a single rail. The divisor in a terminal comparison can differ from that at every other ordered pair. The argument does not assert a bound on all one-rail aligned positions, or on an arbitrary collection of intersecting tripods.

There are at most \(v=21N/g+b\) bins. We allow the symbol v to denote this upper bound. All tree-to-tree counts below use the actual number of vertices of each auxiliary graph, which is at most n before taking the additional tripod centers into account.

## 2. Two bins on different rails

Take all tripods using just two fixed bins on different rails. Suppose they each have one tip in the first bin and two in the second. The distinguished tip need not be the singleton. We claim there are at most 36 such tripods.

First assume the singletons are different. Write them \(x_i\) in increasing order in their bin, using the same symbols for their coordinates. For each i choose either of the other two tips, of coordinate \(p_i\) on the second rail. Let \(a_i\) be the actual price between the chosen tips in the tripod. For every \(i<j\) a genuine replacement on the first rail uses both indicated paths and the portion between the other two tips, possibly trivial. Thus
\[
                a_i+a_j+|p_i-p_j|-(x_j-x_i)
                                      \ \equiv\ 0\pmod d ,
\]
where \(d>g\) is for the original first rail's own ordered terminal pair. This holds for every selection of tips, since their open parts miss both rails and each other. Even the longest tested replacement has price at most \(4L^3+2L<L^6\).

For \(i<j<k<l\) add the expressions for \(i,k\) and \(j,l\), subtracting those for \(i,j\) and \(k,l\). The prices disappear. The remaining expression has absolute value below g since all positions in each group are in a bin of size h. Thus
\[
             2(x_k-x_j)=|p_i-p_k|+|p_j-p_l|
                            -|p_i-p_j|-|p_k-p_l| .                \tag{2}
\]
In particular four equal second tips are impossible.

Take the lower of the two possible \(p_i\) everywhere. At ten singletons there is a nondecreasing or a nonincreasing subsequence of four. In the nondecreasing order the right side in (2) is \(2(p_k-p_j)>0\). Increasing \(p_j\) to its other choice strictly decreases it, since \(|p_j-p_l|-|p_i-p_j|\) decreases up to \(p_l\) and stays constant afterwards. In the nonincreasing order increase \(p_k\) instead, using \(|p_i-p_k|-|p_k-p_l|\). Again the original middle gap was positive, so the decrease is strict. Each contradicts (2). There are at most nine different singleton positions.

At one repeated singleton the distinguished tips are different. Except possibly for one tripod the distinguished tip is in the other bin. If four of those remain, take the distinguished tips in order as the first tips in (2), with the common singleton as the chosen second tip, impossible. Thus at most four tripods use each singleton. This proves the claim. The other orientation of the two bins gives the same bound, for at most 72 per unordered pair.

## 3. Retaining a dense interaction

We give separate proofs by contradiction for the two classes.

* With more than \(72\cdot300 v\) tripods of §2 take one representative per unordered pair. Regard them as edges of a simple graph on the bins.
* With more than \(300 v\) tripods on three different bins, regard them as triples on the bins. Keep all multiplicities. Every individual triple has three distinct vertices.

In either case take a set of r bins, \(r\ge3\), maximizing \(e/(r-2)^\gamma\) for \(\gamma=1+1/\ln(2n)\), where e counts the edges or triples entirely there. The ratio is above 100 from the initial density. Every site in this system has more than 100 incident records by deleting one site as in [the compact density argument](shared_clock_chords.md#3-a-compact-robust-graph-on-bins). At \(r=3\) only the triple case is possible and the same degree statement is immediate.

We will use the following common robustness property. Remove d bins and s records, \(d+s\le2\). Retain adjacency via a triple between **any two** of its surviving bins, even if its third bin was removed. The surviving graph on bins is connected and has diameter \(O(\ln^2(2n))\).

Indeed suppose further separating t surviving bins leaves disjoint sets of sizes \(a\le b'\), both positive, with no adjacency between them. If either side with those \(d+t\) removed bins has fewer than three sites, its induced record count is at most one, since triples have three sites and the edge case is simple. A vertex on that side then has at most \(1+s\) incident records, impossible. Otherwise put \(z=r-2\) and \(u=d+t-2\). All but at most s records are accounted for on one or both sides, so
\[
               1\le ((a+u)/z)^\gamma+((b'+u)/z)^\gamma+s/e .
\]
As \(e>100z\), if \(u<0\) the linear estimate already contradicts this inequality. If \(u=0=s\), strict convexity suffices. If \(u<a/(8\ln(2n))\), use \((a+u)/z\le9/16\) and the same power estimate as for two bin losses. This gives
\[
                    u\ge 7a/(16\ln(2n))-sz/e .
\]
Since \(2-d\ge s\), in all possible cases \(t\ge a/(8\ln(2n))\). Ball growth first to more than half the remaining graph proves the diameter assertion, also valid for just one surviving site.

## 4. Keeping branching sites when a contact has two tips in one bin

Use the actual tripods of the selected records. In the triple case keep all legs. In the two-bin case apply this rule in each bin **before** replacing an edge by its tripod. Choose a foremost contact in the bin and then a last contact among all the other incident records, breaking ties freely. These two records are different. Declare both exceptional, at a total cost of at most \(2r\) records. For each exceptional record take just a single tip in each of its bins, keeping the designated extremal hit in any bin where it was declared. These choices are consistent since at most one tip per record was specified in a given bin. Replace the record by the true path between these tips, with no third leg. Every tip of every nonexceptional record in that bin lies between the two retained extremal hits, inclusively.

In each bin retain the shortest rail portion containing its retained contacts. Suppress bivalents as in [the splitting proof](shared_clock_chords.md#4-splitting-back-into-actual-contacts). There is at least one remaining site per bin. In the two-bin case, for each nonexceptional tripod the two hits in its double bin remain **different** sites after suppression. Indeed the two contacts are at distinct positions, each either an interior junction or at an endpoint also used by an extremal record, thus of degree at least three. Keep the nonexceptional centers, and in the triple case all centers. This defines a simple weighted graph K, in which real prices of links are \(O_g(L^3)\). The physical interiors of links are disjoint. There is at most one link representing a collapsed exceptional record between two bins, and a retained center has three different neighbors. There is no repeated edge between a center and any one surviving position.

We check that K has diameter \(O_g(\ln^2(2n))\) in **number of links** after any two vertex losses. Delete affected bins and records of lost centers when using §3. In the triple case a remaining pair can continue to use its center even when its third bin was affected. In the two-bin case a visit between intact ends is available unless the center itself was lost. Thus all intact bins stay together, with the diameter bound, by traversing at most h sites per bin.

Consider a surviving fragment of a split bin with d vertices lost in that bin. With f sites it has at least \(f+2-d\) incidences outside its bin, by minimum degree three and the path structure inside. At \(d=2\) there is at least one such incidence, free of any further obstruction. At \(d=1\) there are at least two **different records** among them. Indeed at one site its two extra incidences cannot belong to the same record by the distinct-tip check above. At \(f\ge2\) there are at least three incidences and no more than two on any one record. If a further center was lost it blocks at most one record. If another bin was affected in the two-bin case, at most one record from this bin goes to that bin by simplicity. In the triple case even another affected bin leaves at least one intact bin at each retained center incident to the fragment. These arguments give access to an intact bin. Whenever there are no affected bins this step is unnecessary. Each remaining center has some remaining neighbor because it had three different neighbors. Thus K is 3-connected and has the asserted diameter. It also satisfies the same order bound after any total of two mixed edge and vertex losses by the shortest-tree splitting argument of the cited proof.

## 5. Actual light stars

The distinguished sites of the retained tripods are all different. In each bin ignore the first two and last two of these distinguished sites. At every remaining one, there are surviving rail junctions on both sides, since on either side an internal contact was retained. Both rail links at this site have weight at most h and the third link to its own center has weight at most \(g/10\). We have lost at most \(6r\) records to these endpoint exclusions and the earlier exceptional ones. Thus there are more than enough different centers of genuine three-edge light stars in K.

Apply [the small signed support test](shared_clock_chords.md#5-a-small-signed-test-with-three-branching-sites). For clarity, take first and last hits on one original rail when that is the only rail used, and otherwise first and last hits on two different represented rails. The original exterior flanks are disjoint and free of the represented graph. Protect the ends of the links containing those two hits and three light stars with centers off those ends. The stars' own links are never cut at an interior terminal. Use the paths avoiding two mixed losses at **boundedly many** prescribed pairs of junctions. They cost \(O_g(\ln^6(2n))\) links in all, hence \(O_g(L^3\ln^6(2n))\) physical edges. Including the two exterior flanks keeps every terminal comparison below \(L^6\).

After introducing the marker and retaining the signed torso, each internal band edge must cost more than \(g/2\), because twice its price is a signed sum of terminal differences. At a nonterminal there can thus be only two incidences of price through \(g/2\), by the seam and terminal count. At least one of our three stars survives with a nonterminal center. This contradiction proves both density bounds. Their sum is at most \(21900(21N/g+b)\), proving (1).

[Finite checks](shared_clock_tripods_check.py) and [receipt](shared_clock_tripods_check.txt) test the four-tip identity, two-bin separations, robust triple counting, and split connectivity with two losses.

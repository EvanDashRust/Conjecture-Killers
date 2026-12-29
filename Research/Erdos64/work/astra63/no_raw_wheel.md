# A high stationary strip behind the two-lead comparison obstruction

29 December 2026 UTC. This extends [the fan obstruction](no_raw_fan.md) to a strip with a 3-connected completion, an arbitrarily high **internal** vertex on the moving track, and rigid residue on every through layout. The prices are numerical countermodels to a bounded-offset comparison scheme. They are not asserted to arise on actual bodies.

## Strip

Fix \(k\ge4\), an arbitrarily large but fixed degree, and let \(B\ge12\) be a test bound. Start with a wheel having k rim sites and center v. Remove one rim edge \(xy\). Replace each remaining edge by a private bare path of length \(d=10B+1\). Call the resulting graph U, and call each site internal to one of the replacing paths marked. Join all marks to a new site z by one arm each, the arm of mark i having the numerical prices \(2+P_i\) for a raw menu \(P_i\). Add \(xz,yz\) as **virtual** boundary edges.

The completion, counting each intended arm as a logical edge, is simple and 3-connected. Deleting z and one other site leaves a connected graph since U is 2-connected. Indeed the wheel minus \(xy\) is a fan, and subdivision preserves 2-connectivity. With z present every surviving marked site sees z, and each original wheel site other than x and y has at least three marked neighbors, so at least one survives. The two exceptional sites see z directly.

In the four-interface reading use \(\{x,z\}\) at one end and \(\{y,z\}\) at the other. The stationary route at z is compulsory by vertex disjointness. Every layout therefore has its moving route in U. It can visit v by taking the two subdivided spokes of x and y. Every such route has length a multiple of d, so no layout menu has difference gcd one or two. Cycles avoiding z have length a multiple of the odd integer \(d>1\) and are safe. For distinct marks i,j let \(D_{ij}\) be **all** simple path lengths between them in U. The required numerical exclusions at z are all sums
\[
                         P_i+P_j+4+r,\qquad r\in D_{ij}.          \tag{1}
\]
Only the two real arms and U occur in these tests.

**Claim.** One can choose all the \(P_i\) with maximum \(2^{O(k)}(kB)^{O(1)}\), containing unit steps and having cardinality at least \((1/2-o(1))\max P_i\) as B grows. They can have \((\max P_i-2\min P_i)/\max P_i\to1\) while containing no raw interval \([a,2a]\). All tests (1) miss dyadics. Nevertheless every [one-defect template](no_raw_fan.md#what-the-method-can-test) with at most B bare edges in each simple circuit has a dyadic in some circuit menu under the same bare comparison as in that note. In particular a template can use any number of copies of any menu.

The number of sites in the bare strip is \(\Theta(k B)\). Thus the maxima may still be polynomial in the strip order with k growing logarithmically. The exponential price dependence on k is necessary for a full singleton table through B. Indeed k marks at bare distance one from v have arm prices of the form power minus one by the singleton shift three. These k powers must be different by the distance-two tests.

## Menus

We give the full shifted table up to B. For every \(0\le t\le B\), all sums of any positive number of raw terms, shifted by t, hit a dyadic except exactly the two-term sums in (1) with \(4+r=t\). In addition we protect (1) at larger distances where no template hits are demanded.

Put \(M=4+(2k-1)d\), bounding every shift in (1). Write \(n=(2k-1)(d-1)\) for the number of marks. Let
\[
              Z=16(M+n+2),\qquad
              R=\text{least power at least }4096(n+1)Z.
\]
Start each menu with \([R,11R/8]\cup[2R,19R/8]\), as in [the fan construction](no_raw_fan.md#the-menus). This handles the tests of at least three terms and respects every required pair exclusion since \(4+r\le M\). Use one fresh power Q per stage below, beginning at \(32R\) and multiplying by 32 between stages.

**Singletons.** For each mark i let \(r_i\) be its distance to the nearer original endpoint of its replacing path. To cover a shift t at i, give i the number \(Q-t\) in the indicated stage. Two such prices at the same stage can threaten (1) only if \(t_i+t_j=4+r\) for some \(r\in D_{ij}\).

* Give all shifts \(t\ge r_i+3\) in one stage. Their sites are within B of the respective nearer ends. A path between two such sites of length at most \(2B\) must either stay within one replacing path on the same end side, or use just the common nearer end. Hence its length is at most \(r_i+r_j\), while \(t_i+t_j>4+r_i+r_j\).
* Give the shift \(t=r_i+2\) in a separate stage per replacing path. Two sites receiving it in the same stage have every path of length at most \(2B\) equal to their direct separation \(|r_i-r_j|<r_i+r_j\).
* For \(t\le r_i+1\), two sites on different replacing paths have every distance at least \(r_i+r_j\), so the given shifts cannot threaten (1). Use the periodic colors of [the singleton-shift construction](no_raw_fan.md#the-menus) in parallel over all the replacing paths. Namely for shifts through three use one stage per residue of the path coordinate modulo five, and for each dyadic \(4\le K\le B\) cover \(K\le t\le\min(2K-1,B)\) in five stages according to the residue of that coordinate divided by K and rounded down, modulo five. Use a fixed orientation per replacing path. The earlier same-path distance argument applies. Any alternative route has length at least d.

**Repeated label.** In one stage assign the n marks different codes \(cZ\) with \(1\le c\le n\). Give each mark its \(3Q/8+cZ\) and the prices \(5Q/8-cZ-t\), \(0\le t\le B\). This handles all repeated-index pair tests. At different indices the code difference exceeds \(M+B\), preventing a hit at any shift in (1).

**Different marks on one replacing path.** Bisect each ordered list of marks recursively as in [the same proof](no_raw_fan.md#the-menus), with one stage per depth of the simultaneous bisections and different codes \(cZ\) for all current nonsingleton cells, even on different paths. For local coordinate i in the left part of one cell assign
\[
                       3Q/8+cZ+i.
\]
For local coordinate j in its right part assign
\[
                    5Q/8-cZ-j-s,\qquad -d\le s\le B,\ s\ne4.
\]
These two terms hit at shift \(j-i+s\). Thus every shift through B except \(4+j-i\) is available. A shift permitting a hit here is at most \(d-2+B\). An alternative route between the two marks, avoiding their direct subpath, traverses at least two **whole** other replacing paths by simplicity of the original wheel. Thus its shift is too large. Different cells cannot interact because the code difference is larger than the entire applicable shift range with the local offsets.

**Different replacing paths.** Call a mark near if its nearer end is at distance at most B. Distinguish replacing paths by binary codes of length \(O(\log k)\), and likewise the original endpoint sites by a separate set of codes. In each of the following tests take separate stages for each individual bit position, trying both orders zero-one and one-zero. Within a stage use all pairs between the indicated first and second classes.

* If the first mark is not near and the replacing paths have different bits, every distance exceeds B. Give the first class \(3Q/8\) and the second class all \(5Q/8-t,\ 0\le t\le B\).
* On near marks with different nearer-end bits use the same unrestricted assignment. Even on the same replacing path, every such distance is at least \(d-2B\).
* On near marks with different replacing-path bits use the following stage. At first distance a and second distance b, respectively, use
\[
       3Q/8-a,\qquad 5Q/8-b-s,\quad -2B\le s\le B,\ s\ne4 .
\]
The available shift for a hit is \(a+b+s\). If the nearer ends coincide, their direct route is protected by the missing choice four. Every other possibility (including different nearer ends) costs at least \(d-2B>3B\), too much since \(a+b+s\le3B\). Every required other shift through B is available.

The [same separated ranges](no_raw_fan.md#the-menus) protect all cross terms omitted in the discussion. Concretely, adding a price from an earlier stage and a forbidden shift to a near-Q singleton takes it strictly above Q and below \(2Q\). At either fractional band those additions stay within its own dyadic gap, since the earlier price is at most \(19Q/256\) and the fractional errors and shift are less than \(Q/512\). Two prices near the same fraction cannot hit, and two different fractions within one stage can hit only at Q. Finish with a common interval \([S,2S-4Q_*]\), where \(Q_*\) is the last stage power and S is the least power at least \(n^4 Q_*\). This preserves the exclusions and gives the cardinality and margin as before. There are \(O(k+\log(2B))\) stages, proving the claimed bound.

## Every template has a hit

Apply [the block proof](no_raw_fan.md#every-test-template-has-a-hit). To check its metric input, consider a nonbridge block in a proposed avoiding template containing at least two raw edges. Every pair lies on a common circuit. By the table the labels are all distinct, and their sites in U have pairwise distance at most B. In fact each pair supports just one path of length at most B, by the bare girth bound \(3d>4B\).

These sites have a joint distance tree in U. Take the union of their shortest paths from one of them. This is a tree, since all have length at most B and two different shortest paths to a common intermediate site would give a cycle of length at most \(2B\). Its paths between other sites have length at most \(2B\), so they too must be the shortest. Otherwise adding the shorter path gives a cycle of length at most \(3B\).

Hence the bare-length sum in the two sides of this block is fixed for each pair, and the two sides are trees by exactly the same block argument when there is at most one deficient site in the block. With two labels the required sum is at least five. With three or more, write \(\rho\) for their distances in the joint tree. At either of two leaf labels i of the minimal spanning subtree, every other pair j,k satisfies
\[
      2+\tfrac12\big(\rho(i,j)+\rho(i,k)-\rho(j,k)\big)\ge3,
\]
since the two paths from i share at least the first edge. This is the sole use of extremality in [the two-sided pendant calculation](no_raw_fan.md#every-test-template-has-a-hit). Thus again each of the two labels supplies a separate bivalent, impossible. The remaining leaf-block argument is unchanged.

The conclusion is limited to these template comparisons. A proof can still use properties of the physical interiors, a different construction not counted by the table, or estimates at other parameter scales. In particular the numerical completions here are not counterexamples to the conjecture.

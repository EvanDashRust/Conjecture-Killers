# A pair of rails with a small damage bill below a physical price gap

Use the assumptions of [uniform gap ears](uniform_gap_ears.md). In particular there are no further connected deletions inside W. There is a terminal path P of price p over a gap \(g\ge B^{1-o(1)}\). All its edges use minimum prices. Every test of a positive saving smaller than g must be in W. We use the physical coordinates of P but only whole logical vertices as endpoints, and all intervals of P include their edges.

There is a fixed \(b>0\) depending only on the original damage exponent and, for **arbitrarily small** fixed \(\alpha>0\) after b, the following consequence. There are two disjoint intervals I and J of P in this order and a connected logical graph F in W meeting P only on I and J, retaining all their edges and complete slots. The number of logical vertices of F with any loss from the 3-connected host is \(O(B^{1-b/3})\). There are no extra labels. The lengths in physical minimum prices satisfy
\[
    B^{1-\alpha/2}\le |I|+|J|<g/10 .
\]
Either interval may supply the lower bound. Both have distinct ends, but the shorter can have physical length \(O(B^{1-b})\).

With P ordered \(a,b',c,d\) at the four ends, every pair of disjoint paths in F between \(\{a,d\}\) and \(\{b',c\}\) in either matching has total physical price at least \(|I|+|J|\) and at most \(B-p+|I|+|J|\). Indeed use the P prefix, middle and suffix unchanged. Either matching gives an s,t path. A shorter pair would save less than g. For the upper bound close with the original outside return in X. This is a statement about two compatible routes, not arbitrary single transits. One may keep a short cross ear between the two intervals in F. The upper bound B on all projected circuits still holds there.

## Private tests at two resolutions

Use e and \(q=B^{1-e}\) from [uniform gap ears](uniform_gap_ears.md). Set \(b=e/100\) and choose \(\alpha<b/10\) also satisfying that note's restrictions. Decreasing \(\alpha\) is permitted. Set
\[
   u=B^{1-b},\quad R=B^{1-\alpha},\quad T=B^{1-\alpha/2},\quad
   M=B^{1-\alpha/4},\quad H_0=B^{1-\alpha/8}.
\]
Then \(q\ll u\ll R\ll T\ll M\ll H_0\ll g\), with each ratio tending to zero. Use the uniform-ear proof with an enlarged earlier block of at most \(O(B^{6b})\) ears of price at most q, including earlier direct links. Indeed their open interiors comprise that many connected sets off P of total logical size \(O(B^{1-e+6b})\), negligible at both \(B^{1-e/3}\) and \(B^{1-e/4}\). In the large-linkage test the extra omissions of private components are \(O(B^{6b})\), still negligible against the long monotone count. In the small-linkage case the block is avoided only at the end of simultaneous shortening. Thus no larger earlier union is passed to the arbitrary-return theorem.

Partition the logical sites of P in order into consecutive **atoms** of physical width between u and \(3u\) by rounding, possible since all P jumps are \(o(q)\). The edges between atoms have price \(o(q)\). Group the atoms into \(r=O(1+B/g)=B^{o(1)}\) consecutive coarse bins of physical diameter at most \(g/100\). Call an unordered pair of atoms active if every block of at most \(\lfloor B^{3b}\rfloor\) earlier q-ears admits an unblocked ear between them of price at most q and span at least g. Blocking forbids earlier logical interior sites and earlier direct links. Ears and blocks here live in W.

* All inactive pairs can be blocked simultaneously by one block U of \(O(B^{5b})\) ears. Take the union of one witness per pair, allowing overlaps. Thus every physical interval of length \(2R\) contains a whole atom incident to an active pair by the uniform-ear proof.
* Choose one actual witness for each active pair, successively avoiding earlier witnesses, since the number of pairs is \(O(B^{2b})\). They need not avoid U. These chosen witnesses have disjoint physical interiors, including the interiors of nonbare direct links. Repetition on P is allowed. All comparisons below using these witnesses use independent realizations of the true slots. An active pair joins different coarse bins.

## The exceptional atoms

There is a set Y of \(O(r^2)\) atoms, including both end atoms, such that among the remaining atoms in one coarse bin A, the hulls of the atoms having an active neighbor **outside Y** in the different remote bins are pairwise disjoint.

Here are details at atom resolution. Two witnessed edges between A and B with source atoms separated by at least one intervening atom and distinct target atoms have reversed target order. Otherwise two ears and the reversed middle P segment save the two gaps less their prices. This saving is positive since one gap exceeds \(2q\), and is less than g. Two such reversed pairs cannot interlace on four disjoint regions. In P order their endpoints would give \(16,25,38,47\). The trace \(1,6,7,4,5,2,3,8\) pays for four short ears by four skipped gaps totaling more than \(4q\) and less than g.

For each ordered A,B find the first source atom up to which there is such a pair with distinct targets. Put that atom in Y. Before it, if the source atoms span at most three index steps, put all those source atoms in Y. Otherwise all targets agree, by comparing each source to one of the two extremes at least two steps away and comparing the extremes themselves. Put the common target atom in Y. Apply the same rule to all sources if no such first pair exists, and repeat from the other end. Empty sets cost nothing. Every surviving record has a prefix witness pair and a suffix witness pair strictly to either side, in the original family. For bins cyclically ordered A,B,C, if an A-to-B source survives weakly before a surviving A-to-C source, use the prefix pair and suffix pair respectively. They interlace in the forbidden way. This proves the disjoint-hull assertion, including for edges considered in reverse because activity is undirected.


## Candidate rectangles

Call an atom red if it has any active neighbor in Y. A source interval avoiding Y and red atoms sends every active edge to one common remote bin once we restrict it to a zone of the disjoint-hull partition. Consider ordered atoms \(x_i\) in such a zone at separations at least \(2T\), with chosen active destinations \(y_i\) in the common remote bin. The \(y_i\) are weakly decreasing.

Suppose for two consecutive indices the closed target interval between \(y_i,y_{i+1}\) contains no Y atom and its **open** interior contains no red atom. The source interval between \(x_i,x_{i+1}\) and this target interval, both inclusive of the endpoint atoms, give the desired candidate rectangle. Their total physical length is at most \(2g/100\) and at least T. Each has at least one whole atom. Use I,J in P order, regardless of which is the source side.

Except in the two outermost atoms on each end of either interval, every active edge from this rectangle lands back inside it. Indeed on the source side all destinations are in the target bin, and the two chosen extreme edges bound them by reversal. On the target side an interior atom with a neighbor outside Y must send it to the source bin by the disjoint-hull property between the two surviving target atoms. Again use reversal, now on that side. For a short target interval all its atoms may be exceptional. In particular repeated targets cause no problem.

We prove such a candidate exists.

## Enlarging the centers, without paying twice for a stub

Join the Y atoms into primary centers by grouping consecutive ones across gaps of at most \(10M\), taking the convex hull of each group on P. Their total width is \(O(|Y|M)\). There are at least two centers and P starts and ends inside the first and last. Call each side facing the gap between two centers a demand. Its outward coordinate is measured from the end of its center.

At each demand look for a whole red atom in the outward range \([M/4,2M]\). If found, fix one actual source there as a primary stub with an alternative to Y, using the corresponding witness. Otherwise this demand is unresolved. Its window \([M,3M/2]\) has no red atoms and misses Y, ignoring atoms touching the boundaries.

For each unresolved demand, subdivide its window at the \(O(r^2)\) zone and bin boundaries. Some whole-atom subinterval has length \(\gtrsim M/r^2\). In it take \(B^{\alpha/4-o(1)}\) ordered active sources \(x_i\) as above. This is possible by the \(2R\) mesh and \(R=o(T)\), choosing separations between \(2T\) and \(4T\). All their chosen destinations \(y_i\) are outside Y. At most \(|Y|\) of the gaps between consecutive targets contain a Y atom. If no candidate rectangle exists, every other gap has a **strictly interior red atom**. In particular the target sequence is strictly decreasing, since consecutive equality would give a candidate.

For every i with a red atom strictly on either side of \(y_i\) in the two neighboring gaps, choose one such atom on each side. They bracket \(y_i\). The bracket is the closed interval of atoms between them. Retain every third index, choosing a largest class, so the brackets are disjoint even at their ends. These choices cost only \(O(|Y|)\) additional indices and a constant thinning. Discard brackets of physical width more than \(H_0\), at most \(O(B/H_0)=O(B^{\alpha/8})\). At each bracket one has a primary stub at \(x_i\) with its short alternative into \(y_i\). The two bracket ends, when used, provide secondary stubs with short alternatives to Y.

The following details ensure the assignment is physically compatible.

* On each resolved side reserve the interval from the center up to the fixed primary stub. On each unresolved side reserve outward distance \(M/3\) as a collar, and protect the remaining range out to \(2M\) separately. Use all endpoints of these intervals and of the primary centers as boundaries. Discard any bracket meeting the \(10u\) neighborhood of a boundary. This costs \(O(|Y|)\) brackets per family, since brackets in a family are disjoint intervals of whole atoms of width at least u. No remaining bracket lies inside a protected range of an unresolved side, since its two red atoms would contradict the unresolved test there.
* A bracket inside a primary center or a reserved interval can be absorbed. Extend the primary center just far enough to include the whole target atom \(y_i\), leaving the original primary stub fixed. On a resolved side this still leaves its stub at distance more than q from the enlarged center by the boundary buffer. On an unresolved side no enlargement passes \(M/3\), while the chosen stub will be at least M from its original center. Multiple such absorptions on one side require only the farthest extension. The two bracket-end stubs are not used for an absorption.
* Every other bracket lies outside all centers and reserves, on the far side of the primary stubs on both sides of its intercenter gap. For one selected such bracket make the single target atom \(y_i\) a secondary center. Use the two bracket-end sources as its stubs. Each lands in Y by construction. On their own sides the distance to the nearest end of the secondary center can be small, but is nonnegative.
* Select one bracket per unresolved demand with all selected brackets disjoint. Choose a shortest remaining bracket globally, remove its own family and remove intersecting brackets in the others. In each other family at most two intervals of at least that length can meet the chosen one, by disjointness within the family. All families have many more than \(O(|Y|)\) choices, so the procedure succeeds. The primary stub at the selected \(x_i\) lies in a protected unresolved range, disjoint from all brackets. All stub sites are distinct. A stub and any center are disjoint. Selected nondirect alternatives use distinct active pairs and their associated private interiors.

Between consecutive centers retain the entire positive-length interval between their stubs. A stub now has its original connection to its own center and a short alternative to another center. Positivity and distinctness follow from disjoint whole atoms and the \(10u\) buffer. The centers are used as abstract vertices, with original P traversals between chosen contacts. Apply the involution of [rotation](rotation.md). Explicitly, start with the formal directed edge from last center to first. Consider all traces using every center and every retained interval once, ending in one free stub. The two choices at the free stub either close at the last center or rotate the suffix starting at the chosen center. Nonclosing choices pair without fixed points, including a one-interval reversal with named ends. The number of closures is even and the original one is unique without altered stubs.

Any altered primary stub saves a positive amount, at least \(2M/3-q\) on an unresolved side. Each altered secondary stub can cost at most q extra. In a closure the number of altered secondary stubs equals the number of altered primary stubs landing in secondary centers, by counting incidences at all secondary centers. Those primary stubs come only from unresolved sides. Thus the total saving at altered stubs is strictly positive in a nonoriginal closure. Each center traversal costs at most its original width. Omitting the formal edge gives a simple physical path, and the total omitted price is \(O(|Y|(M+H_0))=o(g)\). This contradicts the gap and proves the rectangle assertion.


## Cutting the rectangle without leaving extra labels

Write \(T_0=I\cup J\) for the two intervals. The outermost two atoms at each end contain \(O(u)\) logical sites. All remaining starts are at distance greater than q from \(P-T_0\). A short ear from such a start ending on \(P-T_0\) must span at least g by the physical gap. There is no such unblocked ear by the candidate property and the definition of U.

Clean W protecting the whole P as in [uniform gap ears](uniform_gap_ears.md). There are fewer than \(B^{1-b/2}\) disjoint paths in the cleaned graph from \(T_0\) to \(P-T_0\). Otherwise trim to P ears. Discard up to four boundary edges, the starts in the exceptional atoms, the hits on blocked interiors and the blocked direct links. All together these cost
\[
                     O(1+u+B^{1-e+5b}+B^{5b})=o(B^{1-b/2}).
\]
Restrict to a common starting interval and a common one of the at most three remaining P portions for targets. The argument of the large-linkage case of [uniform gap ears](uniform_gap_ears.md) now applies directly. A monotone list of \(\Omega(B^{(1-b/2)/2})\) long rungs is impossible. At maximum prices, the long-rung bound is \(O((1+B/q)^2+B^{5b})\), including private components meeting blocked sets. The alternative short crossing is between the two target and start ranges and avoids blocked sites. Its source lies strictly inside the retained interval away from the exceptional atoms. This is the excluded ear.

Take a corresponding Menger cut C in the cleaned graph. Keep components off C meeting \(T_0-C\). Restore C except for \(Z=C\cap(P-T_0)\), including all induced edges among restored and retained sites. Keep components meeting \(T_0\). This graph contains I and J, possibly in different components. The restored sites and old marked sites cost \(O(B^{1-b/2})\). Every unmarked remaining site retains all its H incidences counting actual edges to Z. All simple logical paths are polynomial in B by the cleaning bound with P protected.

We claim there are fewer than \(B^{1-b/3}\) approaches from distinct \(T_0\) starts to Z in this graph with repetition allowed at the final labels only. Otherwise apply simultaneous shortening as in the last part of [uniform gap ears](uniform_gap_ears.md), with \(r_0=\lceil B^{1-2e}\rceil\) as the prefix mark distance and \(S=q/(4L)\). Relevant changes are as follows.

1. Use the union \(T_0\) as the source set in logical length minimization, the first foreign rail construction, the prescribed-visit cut and the terminal return core after that cut. These operations require a set of different starts, not an order on one path. In the packing bound after the foreign-rail operation, classify the resulting ears by the rails of their ends and the exterior P portion of the third tip. When both ends are on one rail, disjoint spans admit simultaneous substitutions along that rail alone, which together with the unchanged other rail retain the terminal path and close by the outside return. Thus use at most \(B/r_0\) stabs as before. When an ear goes between the two rails, no stab is needed. For the cross ears use the same monotone-rung test directly between I and J. The third links between the first and last rungs use only one exterior P portion between their targets, trivial when the targets agree. It misses both rails. The packing bound is still \(O((1+B/r_0)^3)\).
2. The resulting transversal costs \(O(B^{6e})\). Hanging parts, one-defect folds, opening projections and the three-socket distances are unchanged. The original logical path bound, loss bill and labels Z are the required inputs. Bin the starts by rail and logical coordinate and the distant targets by exterior P portion and logical coordinate, at the same dyadic scale D of a socket distance. This costs \(O_L(B^{2e})\) classes per scale for \(D\ge S/4\). Each comparison uses one source-rail segment and one exterior P segment, disjoint even when a target pair coincides.
3. Max-price shortening uses even-set averaging after restoring all of P. All nontrivial ears are on circuits in this union, with at most four direct boundary exceptions. The number lost in the simultaneous construction is therefore
\[
          O_L((B^{6e}+B^{1-b/2}+B^{2e})\log(2B))=o(B^{1-b/3}).
\]
Discard the exceptional start atoms and approaches hitting blocked interiors or blocked direct links at the same cost as before. At least one remaining short approach gives the excluded ear.

Now delete the label incidences. Separate \(T_0\) from their neighbors within the retained graph by Menger, allowing common sites in the cut. A larger packing trimmed at last \(T_0\) visits and extended by the actual label edges would contradict the claim. Keep components off this cut meeting surviving \(T_0\), restore the cut with all induced edges, mark its sites and keep components meeting \(T_0\). This restores both intervals. Every unmarked retained site has all its H incidences without any extra labels. Indeed sites of components meeting the surviving \(T_0\) have no neighbors among the label incidences and have no other lost neighbors except the restored cut. Original marks were already charged.

Finally restore a chosen active cross ear for one of the candidate's two defining pairs, whether or not it met a cut. It meets P only in the two intervals and costs at most q extra marks even if its entire interior is marked. This connects the retained graph. All slots used are the actual complete slots. The resulting F satisfies the claimed bound.

## Scope

This is geometry conditional on the uniform-ear inputs and their finite comparison permissions in a growing contradiction. The two terminal routes in a disjoint pair have the displayed total bounds. A short single crossing does not give a shorter disjoint pair, and the original outside return and P tails are not asserted to form a path from an arbitrary outer site to an arbitrary inner site avoiding the two rails. There is no bound here on the order of a slot interior.


## Forcing a genuine return across the paired section

The argument can be strengthened so that there is a short P ear from the **open middle** between I and J to outside the closed P interval spanned by both. Its interior can be kept outside F. Consequently every one of the four possible pairs of opposite ends, one from \(\{a,d\}\) and one from \(\{b',c\}\), admits an outside return in X. This strengthens only the individual single-pair comparisons. These external paths can intersect one another.

Make the following modification before the exceptional-atom construction. Among all contiguous intervals Q of whole atoms, of physical length at least \(g/2\), such that
\[
  \#\{A\subset Q:\ A\text{ an atom with an active neighbor outside }Q\}
                  \le 8 ,
\]
minimize the number of atoms. The whole P is eligible. Use the active graph **induced on Q**, retaining even the at most eight exceptional atoms and their edges inside Q. Every interval of width \(40R\) in Q contains an incident atom of this graph. Indeed it has a subinterval of width \(2R\) disjoint from the eight short exceptional atoms, where the original mesh applies. Add the eight atoms to Y, together with the end atoms of Q, and run the preceding proof on Q. The larger constant in the mesh is harmless. A shortening of Q using the given witnesses extends to P unchanged off Q because their interiors avoid the whole P.

The selected two intervals contain no exceptional atoms, since on both sides their closed intervals of atoms avoid Y. Every active edge leaving them obeys the same conclusion in the original active graph as in the induced graph. Their closed hull on P lies strictly inside Q since both end atoms of Q belong to Y. The hull has length at least g by either selected defining ear. If no active edge goes from the open middle of this hull to outside the hull, only the at most eight boundary atoms of the two rails can have active neighbors outside it. This contradicts minimality. There is therefore such a cross edge of the active graph. Use its already chosen witness E of price at most q, which is internally disjoint from the other chosen witnesses. Its P tips are outside the two intervals.

### Keeping the cross ear outside

Compute the first cut C with P protected as before. Before retaining the components of the rails, additionally remove the open logical interior V of E, of size at most q, as extra exterior labels together with Z. Do not restore V when restoring the remaining cut sites. The original and cut damage bounds still hold, and the stars of unmarked sites count the actual incidences to the new labels. If E is one logical edge this extra set is empty.

In the second separation allow all targets in \(Z\cup V\). The simultaneous shortening argument still applies. The additional third-tip class has its exterior connector along V, disjoint from both rails and the retained graph. For the large-distance test bin its targets along V by the same logical scale. For the final even-set bound restore E and P. Apart from at most two additional direct coincidences with an end edge of E, every approach ending in V lies on a circuit in the union since it meets the connected graph \(P\cup E\) only at its ends. The even-set charge now uses \(B+q\) logical steps for this fixed graph. The label bill \(O(B^{1-b/2}+q)\) is unchanged in order.

After shortening, approaches to Z are excluded as before except for the small discards. Two shortened approaches to V starting on the same rail can be joined through the E subpath between their targets, trivial at equality. The resulting route costs at most \(3q\) and avoids all other P sites. Their separation on that rail is at most \(3q\), since otherwise replacing this span would give a positive saving less than g in W. Thus at most \(O(q)\) different starts on each rail can remain for this extra class. The second cut and restoration therefore still cost \(O(B^{1-b/3})\). Finally restore a chosen active cross ear **between the rails** for connectivity, as before. Its interior misses E by the simultaneous witness choice. No logical edge of E is used in F.

### Consequence for single contacts

Use the original outside return to join the outer tails of P off the rectangle. From either outer corner one can now reach the outside tip of E without visiting any other corner. Follow E to its middle tip and then the open P middle to either inner corner. This gives the claimed four individual returns. Applying [logical arbitrary return](logical_arbitrary_return.md) and [dyadic sweep](dyadic_sweep.md) with exponent \(\gamma=b/3\), every one of the four corner pairs has a simple route in F of total maximum price at most
\[
   B^{1-\chi(\min(\delta,\Xi(\gamma)))} .
\]
These individual routes are not asserted to be disjoint. In particular one does not obtain a cheaper admissible two-flow just by adding any two of these four bounds. One still has to prohibit shared bottlenecks.

# Counting power images when destinations are on other rails

2 January 2027 UTC. The [ordinary gate test](shared_clock_owner.md) gives actual power offers from original starts, but some pass through the same gate, possibly a site on another rail. We do not use that gate to replace a section of the current rail. In particular a shortcut passing through another original linkage path would have no guaranteed length relative to its span. The proof keeps the arms as they are. After a sparse omission, at most four interacting offers at each gate can come from one rail. The two power images of those offers retain a positive surplus by the uniqueness of the sum of two powers.

## 1. Deep positions at a repeated destination

Use the [clock core](clock_core.md) and the retained cross-rail assignments of [the ordinary owner](shared_clock_owner.md#2-at-a-third-incidence-in-the-clock-core). Use L, M, g and the actual old names and full interval endpoints from those statements. All starts lie in the full paths giving the signed tests, and all ordinary core prices are at most \(1+L^{1/5}\). A group here consists of every assigned start on **one such full original path** R with the same destination b. This destination is off R, even when it belongs to some other rail. For each of its starts i with coordinate i on R, choose a true passage of price \(a_i\) in its owner from i to b.

At \(i<j\) in that group the two passages are private apart from b. The same owner could have been assigned at both ends only on different rails. Thus they form a proper R-ear of price \(a_i+a_j\). Its substitution gives
\[
                         a_i+a_j\equiv j-i\pmod{d_R},           \tag{1}
\]
where \(d_R>g\) is the modulus of R at its own two full endpoints. All tests of this section fit well within \(L^6\). For any nonextreme j, two uses of (1) at its neighbors, minus the use across them, give \(2a_j\equiv0\). Hence **any two** nonextreme starts in this group are separated by more than \(g/2\).

Call a start deep if there are at least two others of its group on either side. For two deep sites \(i<j\) on R at distance at most \(g/2\), the previous conclusion places them at different destinations. Take the ear from the predecessor of j to j and the ear from i to its successor. Their endpoints interlace strictly, by the separations from their nonextreme neighbors. Their open parts are disjoint. Different destinations cannot be interiors of each other's owners and the owners are different between these starts. Apply the [two-ear identity](radial_aligned_cover.md#2-crossings-and-a-first-covering-family) to the two single substitutions and the reversal using both ears. It gives \(2(j-i)\equiv0\pmod{d_R}\), impossible.

Thus over all R only \(O(M/g)+o(M)\) deep positions occur. The full paths in all intervals have summed order at most M and their number is \(O(jH/L)=o(M)\), with j here the linkage rank and H its marginal price. Delete the groups of size at least five. Each costs at most five times its number of deep positions. Every other group has at most four members, while across **different** rails the total number of assignments at b is \(O(\ln(2n))\) by [the destination bound](shared_clock_owner.md#5-destination-multiplicity-and-individual-tests).

## 2. Four pairs of images

Take a final path formed by changing disjoint sections of one original R, retaining some of the cross-rail starts at distinct positions. Use **new** coordinates i for all images on this path. Each remaining such start has one actual power arm to Y, via its own assignment and possibly its destination b. Count the arms at the same b together, even when a particular arm avoids b. They can conflict freely within that group. There are still at most four in the group on this final path. Assume each start used only once across final paths. Let
\[
     P=\lceil L^{1/400}\rceil,\qquad
     T=P^3,\qquad U\ \text{dyadic in }[P^4,P^5].
\]
For now retain powers \(w_i\le T\), allowing one, using their true final labels. Their two images are
\[
                            i+w_i,\quad i-w_i+U.                 \tag{2}
\]
Choose U once over all final paths so that equalities between **opposite** signs within these groups cost \(o(M)\) arms. Indeed there are \(O(M)\) pairs in groups, each forbidding at most two choices, and the number of choices tends to infinity. Remove the arms taking part in such equalities for this U. This step applies only to opposite signs in one group. Other opposite-sign equalities will be used.

At each group of r surviving arms keep just one entry for each distinct image. There are at least \(5r/4\) entries left. To see this, form a bipartite graph with the first images as one class and the second as the other, one edge per position. There are no duplicate edges, since the sum of the two images determines i. A four-cycle would give
\[
                         w_1+w_3=w_2+w_4
\]
for the four powers in cyclic order by adding and subtracting the image differences. A sum of two positive powers of two determines the unordered pair, including repetition, by binary expansion. Hence adjacent edges would have equal powers and a common image of the same sign, forcing equal i. Thus at most four edges give a forest. Its vertex count is at least \(r+1\) for \(r>0\), and the two classes have disjoint numerical values by the choice of U. This proves the entry count. If some original offers were dropped for excess price or for the choice of U, the decrease relative to \(5/4\) per original offer is at most two per dropped one.

## 3. Projection over many final paths

Here is the form of the counting step used in [the clock application](shared_clock_service.md). Use pairwise vertex-disjoint simple paths missing Y, of total length l, in number at most \(M L^{-1/4+o(1)}\). At sites of these paths there are actual arms to Y with powers through T, possibly several arms at one position. For every such arm the only hit on its **own** path is its start and the only Y hit is its end. In particular neither a return to a starting position nor a label in the open part is allowed. Retain any set of images (2) with the following properties.

1. At each position the retained numerical images there are distinct. If an image repeats on one path, the two particular arms involved are disjoint off Y. Intersections between other pairs are allowed with the next bounds.
2. Each position has \(O(\ln(2n))\) offers. Each arm meets \(O(\ln^2(2n))\) other arms away from Y, allowing contacts at bases. Its open part meets the union of all the paths in at most \(O(1)\) sites. Each site on a path is in \(O(\ln^2(2n))\) arms off Y. More generally these bounds can all use any fixed logarithmic powers.

Then the combined number of retained entries is at most
\[
                                  l+o(M).                        \tag{3}
\]
Each path of length a uses at most \(a+U+1\) image values as its own buckets. Count **separately** on distinct paths, then pair entries disjointly within each bucket, leaving at most one there. Every such pair gives one positive power-length opening between actual Y labels along the two arms and the segment of that path. Indeed equal first signs give twice the larger power, as do equal second signs. Opposite signs give U since \(U>2T\). The intervening segment has length at most U. Equal labels would give a forbidden simple dyadic cycle.

At one fixed power select a maximal collection of openings disjoint off Y across **all** the paths. Any selected member meets at most \(O(U\ln^{O(1)}(2n))\) openings off Y. Its rail interval can meet only intervals on its own path with an endpoint within U of its interval, and at most logarithmically many openings use a fixed position as an endpoint. Charge every arm meeting that interval by a hit position. Its own two arms meet logarithmically many other arms and only boundedly many path sites besides their bases. At any such site at most \(O(U\ln^{O(1)}(2n))\) intervals can pass. These estimates also handle use of the second image of an arm elsewhere.

The selected openings at that power give a simple dyadic-free projection on Y by doubling or lifting a cycle. Since \(|Y|\le M L^{-1/10+o(1)}=o(N)\), with N the one-defect minimum, the projection has at most \(2|Y|\) edges. Summing over powers and paying twice the pair count for excess above occupied buckets gives error
\[
 O\!\left(UL^{-1/4+o(1)}M+
                   U |Y|\ln^{O(1)}(2n)\right)=o(M).
\]
This proves (3), with no relation assumed between the lengths of the different paths. The count uses actual incidence multiplicity along the returned paths and avoids a factor of the number of paths on the Y-label term.

## 4. Use with the ordinary one-rail assignments

In the [ordinary placement calculation](radial_aligned_cover.md#5-a-positive-surplus-in-entries) additional cross-rail assignments can be treated as **fixed offers** at uncovered positions. Do not insert their owners into the path. A cross-rail job is dropped if its start is covered or is reassigned as an aligned middle. A retained one uses the power from its original start by [the owner fold](shared_clock_owner.md#5-destination-multiplicity-and-individual-tests), permitting a visit to b. That b does not belong to the same original rail. As long as all inserted sections come from components meeting only their own rail, the arm stays off its own final path after departure. Different group arms from the same path can meet off Y only at a shared destination. The ordinary one-rail arms also miss those cross-rail arms off Y, within their own path. Thus §2 suffices to account for all same-path conflicts involving these offers. The entries from them are at least 1.25 per retained start in place of the 1.5 for other single offers. This is still above the charge 1.001 there. They have no extra assignment to cover an unpaid middle or any other debit. Only the original middle job or its replacement by an ordinary middle is used for that purpose.

For clarity, powers exceeding T can be removed before the image test. The lower count uses the prospective credit of each position and subtracts at most two per removed offer, including in the matched or repeated cases. For the other arms, a conflicting pair of distinct positions costs at most one coincidence by the sum of the two images, as in [the single-rail proof](radial_extreme_end.md#5-the-last-prices). At repeated receivers from different placements one first uses [the equal-power test](radial_aligned_cover.md#6-actual-names-at-repeated-receiving-positions) jointly over all disjoint placements to clear duplicates, using actual Y labels. Position multiplicity is logarithmic as in that proof. The precise spatial bounds for §3 in the presence of other rails are checked in the application.

[Checks](shared_clock_images_check.py) and [receipt](shared_clock_images_check.txt) cover the repeated group spacing, crossings, two-column count and common offset. The bound on four arms is used only for arms sharing a possible obstruction at the same destination, within a **single** final path.

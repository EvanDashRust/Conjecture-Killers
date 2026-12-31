# Almost linearly many proper visits through three-tip resources

31 December 2026 UTC. Purely finite, using [almost-linear two-rail traversal](almost_linear_rungs.md#1-statement). The new step is that the long path is required to preserve **both ends of the original rail**, even for arbitrarily nested contacts. A connection at the third tip is an alternative; no resource is used twice.

## 1. Statement

Let P be a simple path. Take m resources, each with three distinct designated sites on P. All \(3m\) designated sites are distinct. Each resource can supply a prescribed passage between **any** two of its three sites, of length at least D, with no other P visit. All open supports and edges of different resources are disjoint. No disjointness of the three alternatives of one resource is required.

For every fixed \(\epsilon>0\) some \(c_\epsilon>0\) gives a simple path between the original P ends containing at least
\[
                              c_\epsilon m^{1-\epsilon}             \tag{1}
\]
whole designated passages of different resources, when \(m\ge1\). We use only those passages and pieces of P. In particular the resulting length is at least that count times D.

We first work on two disjoint rails X,Y, each oriented from a specified initial site at its end. In a list of n resources there are two different X tips and one Y tip per resource. Write A for the task of making one path between the initial sites. Write B for making two vertex-disjoint paths from the initial sites to the final sites with **either pairing**. On short ranges allow an end to coincide with the first or last used contact, and allow a trivial track where relevant. We count the total number of resources traversed. One crossing in A always works, and in B one can simply substitute the two X tips of a single resource on X while leaving Y unchanged.

## 2. A block with two X tips on opposite sides of a cut


Suppose a single cut of X separates the two X contacts in each of t records. We can perform B using at least \(b_\eta t^{1-\eta}\) records for any fixed \(0<\eta<1\).

Call the successive X pieces U,V and write Z for Y. Reserve a record at each extreme of Z. On the rest there are three orders, one on each rail. Each unordered pair of records is concordant in at least one of the three pairs of orders. Consequently, for large t, on some pair of rails there is a record with at least \(c t\) other records earlier in **both** orders, c absolute.

On this pair we can join the first point of one rail to the **last** point of the other in either prescribed orientation, taking at least \(b_\eta t^{1-\eta}\) whole passages. Use the earlier records as rungs between the two strict prefixes. The two-order theorem gives a path between the ends of the first prefix using this many of the rungs. Continue to the indicated record on the first rail, cross to the second, and go forward to its end. The second prefix used by the first calculation stops before the crossing. All contacts on the third rail are avoided.

* On U,V use this for the whole X traversal and leave Z unchanged.
* On U,Z go from the beginning of U to the end of Z. Take the other path from the beginning of Z to the low reserved Z contact and then via its V contact to the end of V. All Z visits of the first path are strictly after the low reservation.
* On V,Z go from the beginning of Z to the end of V. Use the high reserved contact on Z from its U contact for the other path.

The prefix calculation may always have its unused ends trimmed before extending the paths. This proves the assertion for large t; reduce the constant using the single substitution in B for bounded t.

## 3. From B blocks to smaller A problems

For a given list of n records rank all X contacts, so there are \(2n\) ranks. Duplicate each Y rank, with its two copies consecutive. Match the earlier X contact of each record to the later Y rank copy, the later X contact to the earlier copy. This creates a permutation for accounting only. Let d be its maximum absolute rank displacement.


In a nonempty list \(d\ge1\). The gap in X ranks between two contacts of one record is at most \(2d-1\), by the opposite order of the two Y copies. After reversing both axes if necessary choose a pivot from X rank a to Y rank \(a+d\). There are at least d later X ranks matched to earlier Y ranks than the pivot. Each such X rank is at most \(a+2d\) and each corresponding Y rank is at least \(a-d\). Omitting the pivot record itself and taking only one per other record leaves at least \((d-1)/2\) different partners with a genuine X contact after the pivot and genuine Y contact before it. In particular no use of a tied Y endpoint is needed.

A block consists of this pivot and these potential partners. All tips of all these records lie in ranks \(a-4d-1\) through \(a+4d+1\) on their own axes. If \(d\le10\), perform B using just the pivot's two X sites. For larger d distinguish two cases.

* If at least half the partners also have their other X contact after the pivot, use all such partners for an A problem. One track goes from the beginning of X over the pivot to the end of Y. The other track has to go from the beginning of Y to the end of X, using those partners. This is precisely A with X reversed on the open partner ranges and fixed extensions at both ends. The two tracks use disjoint ranges. The spare X tip of the pivot is irrelevant.
* Otherwise a fixed fraction of d partners have their X tips strictly straddling the pivot. Perform B on them by §2, omitting the pivot.

All this is inside the block ranges, and simultaneous reversal of the axes, if used to choose the pivot, simply reverses the two resulting paths. Recurse on the records whose tips all lie strictly below \(a-6d-4\), and separately those all strictly above \(a+6d+4\), using new ranks on each list. Every other record has some tip in those middle rank ranges, because a record's tips are all within \(2d+1\) ranks of one another. Thus at most \(C d\) records are paid at this step for an absolute C.


Consequently the block displacements \(d_j\) sum to at least \(n/C\). The blocks are disjoint on **both** rails and in the same order there. Every B solution in them concatenates by straight extensions on the two rails, with no restriction on the successive pairings. The displacement in a restriction of the original list is at most twice the original displacement. In fact the displacement at a particular permutation point is a signed difference of its two counts of inversions to either side. Every inversion partner was within \(2d\) original X ranks of that point, so each one-sided count in a restriction is at most \(2d\). The duplicate-rank rule is inherited by any restriction to whole records.

## 4. A fixed exponent and a large shrink factor

For \(0<\eta<1\) we prove by induction that A admits at least \(c n^{1-\eta}\) uses. Fix a sufficiently large integer K depending on \(\eta\) only, as specified below. Take c small enough for bounded n, and assume n large in terms of K.

If the maximum displacement satisfies \(d\ge n/K\), use the pivot and its at least \((d-1)/2\) partners. Suppose it is matched from rank a to \(a+d\). Start along X to the pivot and cross to Y. Use [the two-order traversal](almost_linear_rungs.md#1-statement) from this Y position back to the initial Y end on the earlier Y contacts of the partners, using their **later** X contacts as the second rail. The earlier X part is untouched by that traversal. If the pivot has displacement in the other direction, start on Y and use the same proof with the rails exchanged for this single step. Only one specified X contact per partner is needed in that step. This gives the claim with a coefficient depending on K and \(\eta\).


Otherwise take a record with an X tip of rank at least \(7n/4\). All its contacts are later on their respective axes than the contacts of every record with an X tip of rank at most n, since \(d<n/K\). At least \(n/2\) records are earlier in that sense. Use §3 for B on that earlier list. Every \(d_j\) is at most \(2n/K\). The A calls have strictly fewer than n records, so by induction and §2 each block supplies at least \(c\,d_j^{1-\eta}/10\) uses, provided c is sufficiently small depending only on \(\eta\) for the nonrecursive blocks. The total is at least
\[
           \frac c{10}\sum_j d_j^{1-\eta}
                     \ge \frac c{20C}(K/2)^\eta n^{1-\eta}.
\]
Choose \(K\ge100\) so \((K/2)^\eta\ge 20C\), then choose c. Join the two far ends of the concatenated B paths by the reserved later record with straight extensions and one crossing. The whole path is simple and runs between the initial X and Y sites. This proves the induction. The freedom to take K large in this step is essential: constant fractional losses on a recursion with only factor-two shrinkage would not give every exponent.

## 5. Return to P

Recursively halve the ordered list of the \(3m\) P tips, keeping both child lists consecutive with sizes differing by at most one. Assign each record to the first cut splitting its three tips. At one common depth there are at least \(m/O(\log(2m))\) records assigned. Each parent range at that depth has a cut with two tips on one side and one on the other for every assigned record. Keep a majority orientation. The two subranges, oriented from the two outside ends toward the cut, give the A problem of §4 there. Concatenate the resulting local paths along P in order. For \(\eta=\epsilon/2\) (taking \(0<\epsilon<1\)) the sum of the local lower bounds is at least
\[
                   c'_\eta (m/\log(2m))^{1-\eta}.
\]
Adjusting the constant for small m proves (1).


The [rank and guard checks](check_three_tip_path.py) and [receipt](check_three_tip_path.txt) cover 7,617 paired-rank systems and 5,000 central three-rail layouts. They do not prove the traversal exponent.

# A matching on two marked rails must be in the forward order

31 December 2026 UTC. This uses [the long marked linkage](long_marked_linkage.md), [the exposed matching bound](exposed_matching.md) and [marked slot loss](marked_slot_loss.md). In a reversed section the two original marks would cross the local cut. The proof there uses a different nonbare slot as the exterior reserve.

## 1. Setting

Work under the hypotheses of [long marked linkage §1](long_marked_linkage.md#1-results). The simple 3-connected logical skeleton R has incoming marker e omitted from every terminal test. Use a specified real slot g with maximum tending to infinity, disjoint from e. Take two disjoint simple logical rails X,Y from the two ends of e to the two ends of g in either pairing. In particular they can be the maximum-score rails. Both orders point from e toward g. A resource is a direct nonrail edge other than e,g or one component off the two rails with all its contact edges. A proper connection joins distinct rail sites through one resource with no other rail visits.

Take \(m=\Omega(M)\) rungs between the rails through different resources, with all their tips distinct. No assumptions on their prices are needed for this note. At a rail site z write r(z) for the number of rung tips up to and including z on that rail. Thus a rung has ranks \(i,\pi(i)\) for a permutation \(\pi\). We prove, uniformly over every resource and all its contacts u,v,
\[
                          |r(u)-r(v)|=o(m).                         \tag{1}
\]
The use of different resources is important because a new auxiliary passage can then interfere with at most one chosen rung.

Use true *minimum* prices on all slots other than a designated reserve. By [the path estimates](long_marked_linkage.md#2-edge-deletion) every logical path has \(O(M)\) steps and total minimum \(O(M)\). Every terminal test containing a fixed nonbare slot with maximum tending to infinity allows its own independent consecutive run of diverging width, by [linear consecutive prices](linear_consecutive.md). Thus the following is impossible.

* A terminal path using that slot holds a contiguous rail interval with linearly many retained tips of the matching. Their opposite tips lie in one wholly unused rail interval. The corresponding rungs have disjoint interiors, missing the new path, and neither the edited portion nor the rungs use the reserve.

Indeed apply [the exposed matching estimate](exposed_matching.md#1-setting) to these two intervals, using the held one as its base X and the omitted one as the outside path. The held interval has \(\Theta(M)\) physical sites. Every simple test traversal between its ends uses whole slots and extends on the edited path. Its price is \(O(M)\), and a bounded-step progression of linear width would combine with the reserve to violate \(w=o(M)\). One can trim the held interval at the reserve, take one of boundedly many candidate retained pieces and omit the bounded number of interfering rungs. The marker e is not an actual edge of such a test.

## 2. What can be omitted with g held

First, for a same-rail proper connection the two contact ranks differ by \(o(m)\). Otherwise use it to replace its interval while keeping g and the other rail. Interior tips in the omitted interval give precisely the obstruction in §1. This works for every choice of two contacts in one resource.

For two cross connections through different resources whose contacts are ordered oppositely on the two oriented rails, exchange exits at the two joins. The two prefixes and two suffixes are retained and the **open** sections between the corresponding contacts are omitted. This is a linkage in the other pairing and hence closes by g. The sets of matching indices strictly inside these two gaps differ in \(o(m)\) indices. Otherwise on one of the four retained rail portions there are linearly many tips whose other tip was omitted, contradicting §1. End ties and the two used resources cost only a bounded number of records. All these negligible errors are uniform by choosing any violating pair.

Consequently on every strict inversion \(i<j,\ \pi(i)>\pi(j)\),
\[
                  |(i+\pi(i))-(j+\pi(j))|=o(m).                    \tag{2}
\]
More generally, a resource with X and Y contact ranks A,B and a matching record j from another resource strictly inverted against it satisfy
\[
                              A+B=j+\pi(j)+o(m).                   \tag{3}
\]
In each case the rank gaps differ from the counts over their open intervals by at most one.

## 3. A reversed interval and its resources

If \(\max_i|\pi(i)-i|\) is not \(o(m)\), there is an inversion with \(j-i=\Omega(m)\), since the displacement of one record is no larger than the number of its inversion partners. Put \(c=i+\pi(i)\). On **every** \(i\le t\le j\) one has
\[
                               t+\pi(t)=c+o(m).                    \tag{4}
\]
Indeed each intermediate station inverts against i or j or both, and those two sums agree to the indicated error by (2). The same assertion holds for each matching record with Y rank between \(\pi(j)\) and \(\pi(i)\), exchanging the roles. Write the adjusted ranks on the two rails as \(r_X=r\), \(r_Y=c-r\). In the interior of the interval these are aligned coordinates on the two rails, with Y now read **backward**.

For any X contact of a resource with rank A a fixed positive fraction of m from both ends of \([i,j]\), every Y contact of that resource has \(B=c-A+o(m)\). In fact if \(B\ge c-A+\eta m\), take a matching station with X rank just above A and Y rank strictly below B, using (4) and a sufficiently small fixed fractional margin relative to \(\eta\) and the distances to the ends. If \(B\le c-A-\eta m\), take one just below A with Y rank strictly above B. The inequalities are strict in the actual orders, and one can avoid the resource itself. Equation (3) contradicts either case. The same argument works from a Y contact with adjusted rank in the indicated interior. Together with the same-rail test, this proves that all resources touching this interior have adjusted rank span \(o(m)\), uniformly for each fixed positive margin.

## 4. A different reserve rules out reversal

Let \(D=j-i\). Use a central strip of both rails in adjusted ranks. Take its lower boundary in \([i+.35D,i+.40D]\) and its upper boundary in \([i+.60D,i+.65D]\). They can be chosen so that only \(o(M)\) rail sites in total are within a sublinear buffer of either boundary, where the buffer exceeds every relevant resource rank span plus three and the error in (4). Indeed choose it \(o(m)\) above those bounds, and average the boundary positions over the two ranges using the \(O(M)\) total logical rail length.

Keep the two rail portions in this strip and every whole resource with all its contacts in the strip. Mark the rail sites within the buffers. Every unmarked site retains its full logical star, by §3. The original ends of e and g are outside the strip. The number of retained logical sites is \(\Omega(M)\) by (4). There must be a retained edge h whose actual slot maximum tends to infinity. Otherwise on a subsequence with bounded maxima the partial logical graph would satisfy [marked slot loss](marked_slot_loss.md), with that fixed cutoff. The three-neighbor condition there holds because every unmarked incidence is retained in the simple 3-connected skeleton. The genuine slot expansion is a subgraph strictly below N. This would bound the logical order by \(o(M)\), impossible.

If h is not on a rail, it occurs on a proper connection inside its resource. For completeness in a component off the rails attach one auxiliary vertex to its contacts and keep all contact incidences. This augmented graph is 2-connected. The open component is connected, it has at least three contacts, and after deleting an internal vertex every remaining component must still meet a contact by connectivity of the skeleton after one deletion. Every edge is therefore on a cycle through the auxiliary vertex. This gives the required proper connection, without using any auxiliary edge as a price.

Use h as the new reserve and omit g.

* If h is on a cross connection, take the prefixes of both original rails up to its two ends and use this connection between them. It retains all matching X sites with ranks between \(i+.04D\) and \(i+.10D\), while omitting the corresponding Y sites by (4).
* If h is on X or on a connection between two X sites, keep that slot or install the indicated X bypass. Take a matching crossing at rank close to \(i+.80D\) and the two original prefixes with this modification. It retains the same earlier X sites while omitting their Y interval.
* If h is on Y or on a Y bypass, take instead a matching crossing at X rank close to \(i+.20D\). The original Y prefix through this site contains the entire Y strip because of the reversed order. Thus the slot or the Y bypass can be included there. Again the same earlier X sites remain and their Y interval is omitted.

The separated rank ranges ensure disjointness from all edited portions. In particular a resource wholly within the central strip cannot provide one of the separated pivot rungs. In each case the actual terminal passage uses h exactly once while the held and skipped ranges satisfy §1. This is impossible. Notice that the original marks would join opposite sides of some adjusted rank cuts. No application of 3-connectivity to infer a non-marker crossing of those cuts is valid or needed here.

## 5. Forward alignment

We have proved \(\pi(i)=i+o(m)\) uniformly. If a proper connection from X rank A to Y rank B has \(|A-B|\ge\eta m\), choose a matching partner j near the point one quarter of the way from A to B, strictly in between and with \(\pi(j)\) there up to \(o(m)\). It inverts strictly against this connection and can be chosen in a different resource. Equation (3) gives \(A+B=2j+o(m)\), impossible. Together with the first step of §2 this proves (1).

The conclusion is an order statement regardless of prices at the chosen rungs. The [matching exclusion](linkage_matching_exclusion.md) uses the unpriced two-rail bound to finish the local count.

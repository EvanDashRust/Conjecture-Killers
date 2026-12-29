# Interior perturbations on an isolated strip

29 December 2026 UTC. This supplies the missing local input of [the traversal conversion](corridor_conversion.md) on the specific bands of its Section 2. The two comparisons used to obtain it are [sparse rank](distant_strip_rank.md) and [distance control by an ambient path](external_distance.md). No one solution of a formal endpoint problem is presumed to be a simultaneous physical traversal.

## Setting

Use a positive extremal gap as in [collapse](gap_collapse.md). Use the closed isolated trim A,B of [finite strips](finite_strips.md#the-two-real-templates-on-an-isolated-paired-region), with \(p\to\infty,\ g=\Theta(p)\). Retain its actual crossing E and the two one-rail templates. The two rails are disjoint, with combined length less than g. We write A for either one, oriented in the same longitudinal direction as B. Coordinates count unit edges. The physical graph G is 2-connected, dyadic-free, of order at most N, and has \(o(p)\) bivalents.

We first keep a connected region about **both** rails while deleting E and all exterior P sites. Then we work on the component containing A after also removing B. Initially the incidences to B still count toward full degree. In applying the distance theorem later, all such incidences must have been paid for.

## 1. Isolating both rails at once

Let X be the union of the two rails, Y the other P sites and the open interior of E. In \(G-Y\) count disjoint paths from X to sites with a Y neighbor, allowing trivial paths. Append one edge to Y and trim at last X contacts. This counts rank with repeated Y targets allowed.

The rank is \(o(p)\). Here are the details of the extension of [the short-prefix argument](gap_rank.md#3-simultaneously-shortening-the-arms). Suppose a linear family exists and discard starts within a small fixed fraction of p of the four rail ends, retaining a linear family. Any approach from the retained portions to Y internally off \(X\cup Y\) has length at least \(\tau p\) eventually, with fixed \(\tau>0\). Otherwise on passage to the limit we have a contact from a rail interior to the exterior or to a rail boundary. For an end inside E continue to an E tip. This gives the same contradiction.

For any such family the number of distinct targets is bounded. Apply [the bounded rail rank proof](gap_rank.md#2-bounded-rank-when-the-targets-are-distinct) using either central rail and any one of the exterior P intervals or the open E as the other rail. There are only boundedly many components off the tested rails that meet any remaining part of \(P\cup E\). In the other components the linear lower bound holds on every crossing. The two-contact comparison and shared-rung proof there give the claimed bound.

Minimize total cost for the family at its prescribed starts and targets. Omit its last edges to Y. In the marked cut of [Section 3 there](gap_rank.md#3-simultaneously-shortening-the-arms) mark at depth \(\lfloor\theta p\rfloor\) for a sufficiently small fixed \(\theta>0\), treating every site of X as a possible end in the cut. We explain why the resulting transversal has size \(O_\theta(1)\).

* The first-foreign-rail construction and pairing there convert disjoint X paths through marks into a constant fraction as disjoint X-ears of length at least \(\lfloor\theta p\rfloor\) with third paths to Y. The third paths are private off their last Y sites.
* Ears joining different rails form a matching of bounded size. Indeed a monotone subsequence allows using consecutive pairs on one layout, at total price at most \(2p\). Thus each monotone subsequence has bounded size and Erdős–Szekeres suffices here.
* For ears on the same rail, disjoint closed spans install on the original P at summed price at most p. Stab their spans at boundedly many points. At one point use the two tip intervals about the stab as rails, and thin by which exterior interval or open E holds the third ends. A monotone list has bounded size since the first and last rungs are joined on their open interiors through the third paths and that exterior interval. Indeed as in [the ladder argument](gap_isolation.md#2-separating-physically-distant-rails), weaving through the strictly intermediate rungs, omitting at most one for the final side, now gives a simple cycle of length at least the number used times \(\lfloor\theta p\rfloor\). Endpoints at the stab itself can cost one extra ear. Again use Erdős–Szekeres.

The marked-path transversal theorem gives the bounded cut. Beyond it, take components hanging off the **whole X core**, not the core of just the A rail. Hence every such component used for a retained mark has outside neighbors only at its joint, at the bounded cut, and in Y. They do not have a further uncontrolled set of neighbors on B. Discard the \(o(p)\) hitting original bivalents. The bounded distinct-target argument just proved applies also to choosing arbitrary Y neighbors of these components with their original prefixes. Thus after discarding boundedly many components the allowable Y list is bounded by the maximal matching test.

Now fold to a single exterior label as in [the rank proof](gap_rank.md#3-simultaneously-shortening-the-arms). The \(O(\log p)\) failed folds use the original \(O(p^2)\) bound on physical paths and the bounded label list. For a successful fold keep just the prescribed Y incidence. Every such arm through the joint still costs at least \(\tau p\) including its prefix, and at most p, using the insertion on P, with continuation through E when appropriate. The connected estimate gives signed surplus at least \(a\tau p/4\) before paying the prefix when \(\theta\) is sufficiently small. The prefix costs at most \(\theta p\). At one common Y end, two of these arms starting sufficiently close on the same rail would close a dyadic. Since there are only boundedly many ends, this contradicts the linear rank.

Take the resulting \(o(p)\) cut in \(G-Y\), keep components hitting surviving X sites and restore the cut with induced edges. All noncut sites keep their entire G stars, and both rails remain. Take the component of A after removing B and denote it by F. Use all surviving incidences from it to B from before this removal. Every noncut site of F still has all its edges when those specified incidences are counted. This meets the [sparse rank assumptions](distant_strip_rank.md#setup). We need only that F is connected and contains A. The distance to B may be infinite.

## 2. The guide and its length account

Take the short simple longitudinal path from [the two-template calculation](finite_strips.md#a-short-longitudinal-crossing), splitting it at visits to P. Same-rail motions can be recorded at their coordinate distances. Use [the ordering and clamping](corridor_conversion.md#1-ordering-the-switches) to take a subsequence of its rungs. Write their actual A and B positions as \(a_j,b_j\), prices \(c_j\) and adjusted positions as \(\bar a_j,\bar b_j\). These last two lists are nondecreasing, and both adjustments have size at most \(c_j\). Adjoin fictitious switches at the two coordinate corners. For these two use additional real guides with tips and prices within \(o(p)\) of the corners, available by the endpoint approach hypothesis. At a fictitious index use its corner as the adjusted position, the additional guide's actual tips and, for the bounds below, an enlarged \(c_j=o(p)\) covering its price and both displacements. In all cases
\[
                           \sum_j(1+c_j)=o(p).
\]
Use the actual rungs as the list for W. B-tip multiplicity is at most four instead of two because of the additional guides. This changes only fixed factors in [sparse rank](distant_strip_rank.md). In its four-repeat test use six selected sites, and for locating a label by intervening guide ranks use five guides.

Partition A by the adjusted positions, dropping zero-length portions. Write \(L_i=\bar a_{i+1}-\bar a_i\). In a portion paid for on A by the short traversal set
\[
           e_i=1+c_i+c_{i+1}+L_i .
\]
In a portion paid for on B use
\[
           e_i=1+c_i+c_{i+1}+(\bar b_{i+1}-\bar b_i).
\]
The short traversal, including the two negligible endpoint extensions, gives \(\sum e_i=o(p)\). In particular \(\sum L_i\) over the A-paid portions is \(o(p)\). If a B-paid portion is required to have \(e_i=o(L_i)\) uniformly, only \(o(p)\) total length need be omitted, by taking the ratio threshold slowly to zero. This extra filter accommodates the two fictitious ends.

There is also a walk of total length \(o(p)\) in G **in the adjusted switch order**, with a stop on each actual rung. Take the switches alternately, linking successive switches by the indicated paid rail, from its true contact to the next true contact. This costs at most the paid increment plus the two adjustment errors. The elementary removal of two switches preserves the alternation, and the additional guides at the two ends can be oriented as required. Use the B site of each true rung as its stop. This walk need not be simple. In bounding an ambient distance we may erase loops.

## 3. Costs outside the distant set

Choose \(S\to\infty\) so slowly that S times the number of portions is \(o(p)\). In F use the distances, guides and T of [the sparse rank estimate](distant_strip_rank.md#setup) for a fixed \(0<\eta<1/20\). For an A site u in a portion i let r be its coordinate distance to the nearer end of that portion. Then \(W(u)\le r+2e_i\) by the real guides.

For every \(u\notin T\) in that portion there is a walk in **G** from u to one of the two bounding stops, costing
\[
                          O(S+e_i)+O(\eta r).                   \tag{1}
\]
All constants in (1) are absolute. For \(r\le 10(S+e_i)\) just take A to the nearer real guide and use that guide. This includes the A-paid case. Otherwise take a path in F with last edge into B of price below \(S+\eta(r+2e_i)\). At its last A contact it is within this distance of u by the same-rail test. Its final rung therefore starts strictly between the two actual bounding A tips, with each separation exceeding the sum of the respective rung prices. In fact \(S+\eta(r+2e_i)<r/5\) and both bounding errors are below \(r/10\). By inversion its B end is between the two true B tips. Their mutual B separation is \(O(e_i)\) by the B-paid formula, which proves (1).

## 4. A large collection of bad bands gives a large rank

Fix \(0<\delta<1/20\) and \(\tau>0\). Suppose among the B-paid A bands of [Section 2 of the conversion](corridor_conversion.md#2-long-intervals-and-their-interior-rungs), total length \(\Omega(p)\) has no rung of cost below \(\tau L_i\) with A tip between \(2\delta L_i\) and \(3\delta L_i\) before the right edge. We can insist throughout this subfamily that \(e_i+S=o(L_i)\) uniformly at loss \(o(p)\) of total length.

Take the central half of each specified subband, a segment of length at least \(\delta L_i/3\) after rounding. For every site x there, \(d(x)\ge\min(\tau,\delta/8)L_i\). Indeed a cheaper path ending in B would have final A contact within the prohibited subband by the same-rail test, giving the required proper rung. Thus all these central segments belong to T for sufficiently small fixed \(\eta>0\).

Take a cut Z in F of size \(o(p)\) separating T from sites with specified edges into B. This is [the sparse rank theorem](distant_strip_rank.md). Keep every component of \(F-Z\) meeting \(T-Z\), then restore Z with all induced edges. In the resulting graph every noncut site has its full F star and has no specified B incidence. Its components **together** have \(o(p)\) sites of degree below three. Each central segment is wholly in one component, because every T site is restored, including any belonging to Z.

Take just components H containing one or more such full central segments. For each form the closed interval J between the two extreme sites of H on A. There are \(o(p)\) intervals. Extract some with pairwise disjoint closed spans and with summed lengths \(\Omega(p)\). Indeed greedily choose longest first and delete all intersecting intervals, whose union is covered by the tripled interval, while the initial union includes all the central segments. The lower bound on this summed length is independent of every sufficiently small \(\eta\).

Prescribe the two extreme sites as terminals of H. The minimum in H is at least \(|J|\) in edge units by the same-rail test, splitting any path at A visits. The **sum of the maxima** over the selected H is at most p. Their supports are disjoint, all P contacts of each lie within its own J and the J are disjoint. Thus the maxima can replace the intervals on P simultaneously. H need not contain the whole literal J.

The sum of the ambient distances in G between these pairs is
\[
                            O_\delta(\eta p)+o(p).              \tag{2}
\]
For details, at either extreme of H the adjacent A position **outside J**, when it exists, is outside T. Otherwise its A edge would put it in H. Take this one step outward and use (1) there. At the actual ends of A just use the corresponding end guide. Connect the two resulting stops by the short walk of Section 2. The following checks allow summation.

* Each selected J contains a whole chosen central segment of one portion. There is at most one selected J charged to any particular such segment, and each portion contains at most one chosen central segment. For any one portion including its two neighboring unit steps, only boundedly many selected J meet it. There can be at most two crossing its endpoints and at most one inside, up to the two extra unit positions. Hence the bills \(S+e_i\) are paid boundedly often. This also bounds the multiplicity on the short walk between the chosen stops. In detail, the walk section between consecutive indices j and \(j+1\) is charged only if the expanded J reaches their adjusted A portion, possibly of zero length. Consecutive zero lengths cause no problem. At tied coordinates one may take either immediately incident positive-length portion at an exit. The bounds apply also at the two global ends.
* The distance r at either outward step is at most \(|J|+1\) if J reaches a boundary of that portion. If J lies entirely inside, its chosen central segment implies \(L_i\le 3|J|/\delta\). Thus the \(\eta r\) charges sum to \(O_\delta(\eta p)\).

These give (2). Alternatively take \(\eta\) down to zero slowly on a diagonal, retaining the \(o(p)\) cut and the same positive lower bound on the summed lengths. Then (2) is \(o(p)\). The [summed distance comparison](external_distance.md) forces the sum of the minima inside the H's to be \(o(p)\), contradicting their summed interval lengths. No disjointness of the ambient paths in this comparison was assumed.

## 5. Conversion and orientations

The bad-length bound for fixed \(\tau\) gives the desired \(o(L_i)\) price condition by decreasing \(\tau\) sufficiently slowly. Apply it on each rail, with any fixed \(\delta\), on the actual bands of the short crossing. Their reference list is the one from the same clamped calculation. No chosen perturbation was required to be private from its reference. [Section 3 of the conversion](corridor_conversion.md#3-removing-interference-without-a-scale-ratio-condition) supplies a single simple traversal with \(o(p)\) edges off the rails and all but \(o(p)\) rail edges present, taking \(\delta\) down slowly.

Here is the endpoint check without assuming a smooth slope, or the availability of a whole family of smaller isolated closed trims. At each paired end choose one limiting contact strictly inside, with both displacements positive and as small as desired. Use actual approximations as optional extra switches. Omit an initial and final portion of the ordered traversal so that every remaining rung is beyond these extra switches on **both** coordinates by positive normalized margins, and likewise at the other end. The loss of retained rail length tends to zero on the normalized scale as the chosen displacements and margins go to zero. Indeed a rung with either coordinate close to the first boundary must have its other tip close to the corresponding first boundary. Otherwise a subsequential limit gives an interior-to-boundary or opposite-corner contact, forbidden by isolation and monotonicity. The same applies at the last boundary. The rung orders along the traversal are increasing on both rails. Only turns and the rail portions between the discarded rungs need be omitted. If a long straight portion reaches the first retained rung, keep it from just beyond the extra-switch coordinates on its rail. If all rungs were discarded, the intervening straight segment could cover at most one rail away from the two end collars. This contradicts coverage of both rails of positive normalized length, for sufficiently small collars.

Enter the retained portion on either prescribed side by using the first extra switch if necessary. Do the same at the last end. The extra rungs miss one another and the retained switches internally by positive normalized separation on a common rail. Rail movement is forward and the two unused endpoints are missed. For any fixed sufficiently small collars there is a positive normalized omission at the ends, since some initial and final portion of the unused rail is skipped. The total cost off the rails is \(o(p)\). Finally take the collars down slowly. This proves the longitudinal input of [the partition argument](strip_partition.md), with actual traversals. If using a fixed small loss in the later parity argument, the lower bound for that loss must be fixed before paying for the vanishing-price connectors.

The argument is a growing-sequence comparison under the hypotheses indicated. It does not itself exclude all remaining star configurations. Finite checks of the interval selection, coordinate costs and nested cuts are included [here](check_strip_perturbations.py) with [receipt](check_strip_perturbations.txt). They do not verify the comparison theorems or all possible limiting contacts.

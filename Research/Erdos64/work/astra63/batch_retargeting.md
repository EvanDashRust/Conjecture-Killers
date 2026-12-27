# Batch retargeting within one rigid skeleton

This uses [the four-site count](four_site_potential.md), including its physical return argument. The conclusions hold at the actual one-defect minimum N or the unrestricted minimum m. They apply to individual genuine skeletons and do not require growing-order hypotheses, any price interval or bounds on the orders of private slot expansions.

## A stronger priority allowing exterior refinements

For a graph on n vertices define \(J_k\) for \(4\le k\le n\) by counting the k-element sets with the same robustness property as for \(J_4\). Each pair must remain connected after deletion of up to two other vertices, possibly other members of the set. Every counting identity in the four-site argument holds with k in place of four and \(\binom rk\) in place of \(\binom r4\). The adjacent-pair proof of three disjoint paths only needed two further members of the set. No robustness identity is assumed for \(k<4\).

Use the following priorities in order.

1. Minimize order, then edge count, in the chosen class.
2. At N prefer the presence of a defect.
3. Minimize \((J_n,J_{n-1},\ldots,J_4)\) lexicographically.
4. One may then minimize the degree-square sum.

The statements of the four-site argument without exterior refinements work directly with these priorities. At each k a complete rigid skeleton contributes the maximum possible count on its own logical sites. In particular an order- and size-preserving serial reassembly which preserves the component caps and the outside return preserves this entire vector. There is no need or automatic permission to invoke an unrelated degree-square improvement before testing the vector.

Take a simple 3-connected skeleton T of r logical sites physically expanded in H as in that argument, including one actual global exterior slot for a marker when needed. One can also first expose further logical sites inside some **exterior** slots. The requirement is a presentation by slots with private interiors as before, now on \(r+h\) sites, with an actual outside terminal path for every slot before the move. Examples are as follows.

* Expose a junction of a serial string using two consecutive subpieces. This costs just one extra site, regardless of how long the rest of the string is.
* Expose all internal logical sites of a neighboring capped rigid piece through its two joined terminals. Retain those of its own slots not opened further. Count all newly exposed sites, including any additional sites on the joins. Parallel logical edges may occur.
* Expose an entire physical exterior slot by taking all its interior vertices as logical and all its edges as bare.

More generally one can use any refinement satisfying the stated conditions. When a slot with a terminal passage is opened into a series, the complementary serial portions and the old outside path give the required returns to its subpieces. For a rigid refinement, an alternate way round the slot on a logical cycle provides the return. The fully physical refinement is valid in a 2-connected ambient graph. A bare edge has zero cap count in any event. The original r logical sites still contribute at least one robust r-set in the original graph, separately from all the refined cap counts.

## The comparison

Take a nonempty collection of sides with pairwise disjoint nonempty sets \(S_i\) of original logical sites, of sizes \(b_i\). The sides have no edges to one another. All their entry and exit labels \(v_i,y_i,z_i\) are original logical sites outside the entire collection, distinct within a record. Assume:

* In each side keep its logical sites and the interior of **every** incident slot. This physical open set \(U_i\) has exactly the three exterior sites \(v_i,y_i,z_i\), with a single actual incidence at each of \(y_i,z_i\). These two labels have original degree at least four. Use at least one incidence at \(v_i\). All the slots of the sides stay unrefined in this construction.
* Each fold \(F_i\) joining those two exits to one fresh site is simple without suppressed incidences and dyadic-free. Denote the actual \(v_i\)-to-fold price menus for the two exit choices by \(L_{i,y_i},L_{i,z_i}\) and their union by \(L_i\). Labels are allowed to repeat across records.
* The extra h logical sites are all in the exterior and
  \[
                              h<\sum_i b_i .                      \tag{1}
  \]

Choose a target \(x_i\ne v_i\) for each side, among the original or newly exposed exterior logical sites. Send **both** its exit incidences to that site. This merely renames one end of each corresponding slot. At every exterior site u write \(a_u\) for the number of its old label incidences removed and \(t_u\) for the number of assignments \(x_i=u\). Use the true residual degree condition
\[
                         d_H(u)-a_u+2t_u\ge3                       \tag{2}
\]
except that the original bivalent q, if present, is unchanged and not chosen. This includes the possibility \(x_i=y_i\) or \(z_i\). In particular, when each old label has at least three residual incidences the assignment is free, apart from avoiding the record's own entry and q. The interval of permissions does not apply to targets buried in an unexposed slot. Original degree at least four by itself guarantees (2) for a single record, not for arbitrary repetitions.

**Every such assignment forces a new dyadic cycle.** All deletion and insertion operations can be made simultaneously. The two inward neighbors of a side's label edges are distinct by simplicity of the fold. They see no other exterior sites except possibly the entry, which is excluded as a target. Other records are disjoint at these inward sites. Thus there are no new loops or duplicated edges. Interior degrees and all earlier priorities are preserved.

For any k the cap contributions of the refined slots cannot increase. Beforehand each cap contribution occurs in full by the outside-path test. Afterwards any robust k-set meeting the interior of a retained slot must still project to a robust set of its unchanged cap. Renaming an end of a slot does not change that cap. Each remaining robust set consists entirely of logical sites of the refined presentation.

A logical robust set meeting \(S_i\) must be contained in \(S_i\cup\{v_i,x_i\}\), since deleting these two attachments separates the side. This set has at most \(r-1\) sites since the original side had three different outside labels. The remaining exterior has \(r+h-\sum b_i<r\) logical sites. Thus for every \(k\ge r\) the new count is at most the refined cap contributions alone, while at \(k=r\) at least one **additional** set of old logical sites was counted in H. No larger coordinate can increase and a strict decrease occurs at or before the r coordinate. This proves the comparison. Without any extra exposed site, minimizing \(J_4\) alone is sufficient because the set of logical sites is unchanged and a formerly robust quartet is lost.

If q itself is an intended target at N, there is a separate argument **when the transfer heals it to a high site**. If the remaining degree constraints give minimum degree three and q receives at least two new incidences, one may delete any one edge at q, obtaining a strictly earlier one-defect comparison by edge count. This also forces a dyadic, without relying on a favorable defect tie. Even a q buried inside the marker piece can be used by this separate argument, provided the surgery is simple and counts the incidences correctly. No claim about \(J_k\) for this last operation is necessary.

## The exact physical constraints

Let \(R=H-\bigcup_i U_i\) be the **real graph** left outside. Keep its individual physical sites and edges. For each assignment form the multigraph consisting of R and an edge \(i\) from \(v_i\) to \(x_i\). Parallel labels are distinct. Then there is a simple circuit C using at least one of the added edges such that
\[
          \left(|E(C)\cap E(R)|+\sum_{i\in C\ {\rm added}} L_i\right)
                       \cap\mathcal D\ne\varnothing .              \tag{3}
\]
Here a digon is allowed in the multigraph, with the actual terminal passages supplying the physical edges. Indeed a cycle in the comparison is internal to one side, internal to R or traverses each visited side by a single terminal passage. A second entry into the same side would repeat an endpoint. The first two options cannot be dyadic. Conversely every circuit of the indicated kind and independent choice of passages gives one simple cycle since the open interiors are private, with length the tested sum. This includes distinct sides using a common pair of endpoints. The passage of a folded side through its open vertices has at least two edges.

When every assignment uses one of its original labels, any witness in (3) must have some \(L_i\) contribution outside the menu of the chosen label. Otherwise using the same individual prices at these actual labels gives a forbidden cycle in H. This even holds if the other label of a used record occurs along an unchanged exterior segment, since the actual inside path stays off that label. More generally any reassignment of the used prices to their real labels which keeps the selected exterior edges and makes **one** simple circuit forces the same contradiction. Preserving only the sum over disconnected circuits would not suffice.

For **one** record, (3) says that every eligible target x in the physical exterior has a simple \(v,x\) length completing some price in L to a dyadic. In fact
\[
     \exists\, c\in\{y,z\}\qquad
                 ((P_{vx}\setminus P_{vc})+L_c)\cap\mathcal D
                                                  \ne\varnothing .
\]
Indeed an exterior price already present toward c would close with its true arm. Thus no eligible \(P_{vx}\) is contained in \(P_{vy}\cap P_{vz}\). The quantifier includes **each** serial junction in an outside slot when the open side has at least two logical sites. Expose just the desired junction at a time. More generally every site inside an outside slot with fewer than \(b_i\) interior sites can be tested in turn by exposing it completely. The witnesses need not be the same at different targets. For \(x=y\) the stronger conclusion is
\[
            ((P_{vy}\setminus P_{vz})+(L_z\setminus L_y))\cap
                         \mathcal D\ne\varnothing ,               \tag{4}
\]
where \(P_{v*}\) is taken in R. The other label's exterior menu cannot contain this price since that would close with its own original arm. Reflection gives the reverse. Thus both pairs of inner and outer menus must be incomparable, as in [the separate separator test](separator_potential.md#two-forced-private-prices).

For a **common target x** outside all entries, the circuit can use at most two of the added edges. There is an exact dichotomy:
\[
 \begin{aligned}
      &(P^R_{v_i x}+L_i)\cap\mathcal D\ne\varnothing
                                       &&\text{for some i},\\
      &\text{or}\qquad
      &(P^{R-x}_{v_i v_j}+L_i+L_j)\cap\mathcal D\ne\varnothing
                                       &&\text{for some }i\ne j .
 \end{aligned}                                                   \tag{5}
\]
A repeated entry in the second line uses the single zero route. This is a test with all other side interiors deleted. For example if all records have the same two labels y,z and \(x=y\), a second-line hit whose connector avoids z as well requires **opposite exclusive** prices. A common available label among the two used prices would close that physical cycle. Thus neither price can be offered at both labels in this case.

Finally suppose the targets are required to be among the original labels but their degrees were not all large enough for arbitrary simultaneous transfers. If each record in a subfamily has a preferred label whose menu contains the other, any assignment to such preferred labels satisfying (2) would immediately contradict (3). In particular, even allowing lower label degrees in a variant where (2) is checked directly, there can be no directed cycle of dominating transfers on different records. Direct an edge from the other label to a preferred label. On a directed cycle all degree changes cancel. This last version requires the same physical slot and disjointness hypotheses. It cannot use arbitrary price choices without the fold and the exact real supports.

## Scope

The order of a closed skeleton may be arbitrarily large. The argument gives compulsory physical sums including arbitrary collective retargetings allowed by (1) and (2). It does not guarantee that any one of these sums can be turned into the same circuit at the original labels. Nor does it license replacing a lost exterior marker by a virtual edge in a cycle calculation.


## Computational controls

Run `python -B check_batch_retargeting.py`. The [receipt](check_batch_retargeting.txt) includes 148 topological reassemblies with direct robust-set counts from all zero-, one- and two-vertex deletions. Of these, 76 redirect multiple sides, 64 use newly exposed junctions of the actual marker path and 74 have serial substitutions with a nonzero cap count. The check includes 5,700 pairs of deletions touching marker interiors in the test systems. A separate physical cycle check uses two successful folds and compares all actual cycle lengths under 49 target assignments against external skeleton circuits with independently inserted transit prices. Of 1,615 recorded circuits, 166 use both added links. The assignments include coincident targets and a digon joining the same two entries. The final 28 serial-ring layouts check all combinations of unit and zero joins on two through four pieces with nonzero cap count. These are identity tests. The examples used for topology need not be dyadic-free, and the successful folds have extra bivalents.

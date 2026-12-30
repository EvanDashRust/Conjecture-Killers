# One long route can be priced at a different exterior label

30 December 2026 UTC. This removes the equal-receiver constraint in [the exterior power bound](exterior_power_tail.md). The point is that only **one** of up to four returns has to pay for the total score of all omitted gaps. For that one return we can route through an arbitrary number of previously unused supports. The cycle test itself uses none of these extra connections.

## 1. Data and statement

Use the path A with boundedly many protected steps as in [the exterior power bound](exterior_power_tail.md#1-statement), and h actual labels H outside A. There is a bank of records i with distinct starts \(s_i\) on A and the following physical paths.

1. A path to \(u_i\in H\) of price a power \(P_i\ge1\).
2. A path to \(v_i\in H\) of score at least T.
3. If \(u_i\ne v_i\), one path between them.

Each path avoids \(A\cup H\) internally. Paths of one record may overlap. Different records are private, including edges, except at vertices of H. It suffices that both first paths have nonempty open parts in one connected private graph outside \(A\cup H\). Then a third path can use the two last incidences and that graph. This includes the case where they have exactly the same neighbor before different labels. The paths may also be certified separately, with the indicated privacy.

Scores are positive, the path has \(O(n)\) score and physical length off the protected steps, and every power route has score at least its physical price. The latter prices are at most \(n^{O(1)}\). Require maximality for actual paths obtained by rethreading up to four gaps as in the cited note, preserving the protected steps, where **one** of the inserted returns can be a route through several records. The same conventions apply to circuits. In a logical opening use routes of whole slots, with common logical vertices only at the allowed contacts between records. A single use of a slot is priced by just one of its physical choices.

For \(2\le T\le n\) the number of records is at most
\[
                 O\big(h\log(2n)+nT^{-.001}\log^2(2n)\big).       \tag{1}
\]
There is no assumption that \(P_i\) itself is large. No long price at \(u_i\) on record i, nor power price at \(v_i\), is necessary.

## 2. Sparse exceptional links

In any finite loopless multigraph on h sites, at most \(2^{13}h\) edges have the following property. For this edge e there is a set B of at most three other sites (neither end of e) and a set F of at most eight edges including e whose joint deletion separates the ends of e.

Indeed choose one witness for each such edge. Independently retain every vertex and every edge with probability one half, using an edge only when its ends also survive. For the chosen witness, retaining the two ends and e and omitting B and \(F-\{e\}\) has probability at least \(2^{-13}\). On this event e is a bridge. There are at most h bridges in any sampled multigraph. Sum expectations. This proof permits arbitrary other edges between the same two vertices.

Apply this in the multigraph on H with one edge per unequal pair \(u_i,v_i\), **with multiplicity**. Discard the exceptional indices for use as starts. Keep all records as available links. Retain at least one quarter of the remaining indices so that the unequal pairs have u red and v blue, and equal pairs are red. Use independent fair colors on H. No color condition is required along the links preserved as reserves.

## 3. The physical comparison

Take any one, two or four pairs of the retained records, different records throughout. Within each pair the red labels u must agree. Different pairs must have different red labels. There exist simultaneous proper returns joining the two starts of each pair with one prescribed return of score at least T.

For the prescribed pair i,j, use the second path of i and the first of j. If \(v_i=u_i\), simply join at this label. Otherwise apply §2 to the edge \(u_i v_i\), forbidding the at most three red labels of the other pairs and all graph edges corresponding to the at most eight tested records. Its two endpoints avoid those forbidden labels by the color rule. Take a simple route between its ends in the remainder and use path 3 for each edge in order. The intervening labels do not repeat. No such link can revisit A, even when the link's record has an unused start there. The two outer paths meet these links only at their intended endpoints. Close each other pair by its two first paths at the red label. All the returns are now private, and the prescribed one contains the entire long path. We have made this assertion for **one test at a time**.

For a fixed power \(P\le T\), divide A into \(O(n/T)\) bins at score and physical diameter at most \(T/128\), cutting first at the protected steps. A red label cannot be used twice in one bin, since the one-return test would improve A. For two bins the contacts of shared red labels are oppositely ordered, and the pairs of bins with four or more shared red labels are noncrossing. Indeed the two-return and four-return tests pay **at most** \(4T/128\) in omitted gaps, strictly less than the score of the one prescribed return. Thus [the multiplicity calculation](exterior_power_tail.md#2-one-scale-and-arbitrary-multiplicity) applies at size parameter \(O(T)\) to that power class, with labels u. It uses **only the original first paths** for the simple projection. The links have true price \(2P\), still a power. This gives \(O(h+nT^{-.001}\log(2n))\) arms in that class. For \(P>T\) use the first paths unchanged at scale P as in the exterior bound. There are \(O(\log n)\) classes. Together with the initial loss in §2 this proves (1).

## 4. A visit to the other tip

In this extension only the first path can have one more A visit, to an extra tip \(t_i\) of its own. All starts and all such tips are distinct, including across records. For each such record also require an ordinary positive-score path from \(s_i\) to \(u_i\) that avoids the extra tip, on the same private support, for use in §3 in place of its first path in **score comparisons**. The second and third paths remain proper. The power path remains available for projection.

Suppose \(P_i\le W\), \(W\ge T\), and the extra tips have separation from their own starts at least \(W/100\) on the unprotected sections, or are separated by a protected step. Then the entire count on this subfamily is
\[
               O\big(h\log(2n)+ (1+n/T) W^{.999}\log^2(2n)\big). \tag{2}
\]
Here measure separations on A in true lengths and assume the extremality tests of §1. To prove it split the bins further at physical diameter \(W/200\), which costs \(O(1+n/T)\) bins. Require one common power price at a time. Choose independent colors on the bins retaining records with active starts and passive extra tips. This keeps at least a quarter in expectation. The score comparison still works on the full A using the versions avoiding extra tips. All retained power paths miss the active bins internally. The extra tips on passive bins are private. Thus the proof at size parameter \(2W\) gives (2). In particular the saving applies when \(W=O(T)\). The extra tip can also be the far endpoint of a route going over a protected interval.

A useful stronger formulation is obtained by grouping powers P separately, putting \(D=\max(P,T)\) and using the number of bins \(O(1+n/D^{.9996})\) if the extra tips have separation at least \(D^{.9996}/100\) or cross a break. It requires, in the class \(P>T\), a proper **second** path of score at least a fixed positive fraction of P. All pair comparisons then pay using only that second path. When \(D=O(n)\) the projection cost in this class becomes
\[
                 O(h+nD^{-.0006}\log(2n)).                      \tag{3}
\]

## 5. Meaning at a bank of long bare returns

Suppose each record includes its old bare A-return between two different tips of length at least T, with open support in one connected region \(U_i\) off \(A\cup H\). Assume the regions with their used paths are disjoint from one another and the other records' tips. At **both** tips assume a power path to **some exterior label** in H. Each power path has open part in the region except possibly one visit to the opposite tip. It starts into the region and its last edge comes from there. In particular there is no direct edge out to a label from the extra tip in the path. These are conditions on the actual union of choices.

Take the maximum L of the prices of proper paths to exterior labels in this system from **either** tip, in this one region. Use all routes entering the region, missing both tips internally and using only these labels as possible ends. Then \(L\ge T/2\). Indeed approach the old return from a label inside the region, stopping at first hit. Use the longer half to the appropriate tip. The same argument shows that **any** return between these tips through the region has length at most \(2L\).

Call the tip attaining L the start x, and the other t. Take the specified power witness at x of price P. Even if it visits t,
\[
                              P\le3L .
\]
Its part up to t has price at most \(2L\), and the remaining part from t to the label costs at most L. The second path of §1 can thus be chosen at true price at least \(\max(P/3,T/2)\). A positive-score route to the first label avoiding t and a link between the two labels when different are available by the same open-region connectivity. The corresponding score bounds hold in [the stopping application](exterior_power_tail.md#3-application-to-the-stopping-rail), avoiding protected slots in the record materials. The links may be taken in the original logical region, with the actual physical slots.

Assume the summed score on simple paths is \(O(n)\). Take one price class P at a time, using (3) with \(D=\max(P,T)\). On an unprotected arc the separation S of x,t is at least T by maximality. After an error of
\[
                    O(h\log(2n)+n T^{-.0006}\log^2(2n))
\]
the only remaining records in this exterior setting require a visit to t in the chosen power, with x,t on the same unprotected section and \(T\le S<P^{.9996}/100\). This last possibility is a physical projection problem with two nearby contacts. The present proof does not require that powers avoiding the opposite tip exist. It also does not place a label on an occupied rail among the exterior labels.

For the disjoint supports needed in this application one can run the [first two inner tests](first_bare_rung.md) from the two ends **in turn**, with the second round of deletions enlarged by the first. For a retained record keep the original open return and both open prefix regions used at the two ends. Each is connected to the open return and misses all the other original returns. Discard any first region hit by a later cut, at most one record per extra cut site. A second region touching a first one of another index would reach the latter's surviving start avoiding its own two boundary sites, impossible by its defining cut. These are the same privacy checks as in [the two-round application](long_bare_stations.md#4-both-low-ranks). All estimates in this paragraph require those rank-test hypotheses, including the later cut being sparse compared with the desired bank.

The [checks](check_cross_power_receivers.py) and [receipt](check_cross_power_receivers.txt) concern the finite bridge, ordering and path comparisons. The general result is a written proof with the stated projection input.
## 6. Finishing even when the power must use the opposite tip

Assume \(\log(2n)=T^{o(1)}\) as in [long bare stations](long_bare_stations.md). Under §5 the **whole exterior bank** has size at most
\[
                O\big(h\log(2n)+n T^{-10^{-8}}\log^2(2n)\big).   \tag{4}
\]
Here h counts the exterior labels. In particular a bank of \(n T^{-o(1)}\) such long returns with h at most \(nT^{-\sigma}\) for fixed positive \(\sigma\) cannot have the exterior data at both ends.

It remains to treat the extra visit in §5 for \(T\le S<P^{.9996}/100\). Use the color and robust-link selection of §2. Fix the common P and take bins of score and physical diameter at most \(P/128\), splitting at the protected steps. There are \(O(n/P)\) bins since \(P=O(n)\). Discard records for which x,t lie in distinct bins. Their number is \(O((n/P)(1+P^{.9996}))\) by counting distinct starts within the stated distance of a cut in physical order. This also covers long skipped edges, since any crossed edge of the old interval was itself counted in S.

Use the score comparison of §3 with the path to the power label avoiding t, reserving the full power for the physical projection. Here \(P/3\) suffices for each test since \(4P/128<P/3\). Thus each label has at most one start in a bin, and the heavy bin pairs are noncrossing. As before charge \(O(h)\) for small multiplicities and select bins at rate \(1/(2s)\) at multiplicities in \([s,2s)\). Take one successful label per light pair. Its two actual power paths form a link of length \(2P\), with both extra contacts on their own bins. All four contacts are distinct, and are private also across these links. The shortened middle segment has no other bin visit.

Apply [the second-contact projection](extra_tip_projection.md) with \(B=4P\) and lower separation T. Its logarithm restriction holds since the number of bins is \(O(n)\) and \(\log(2n)=T^{o(1)}\). Thus for \(t'\) selected bins there are \(O(t' P T^{-10^{-8}})\) successes. As in §3 the expected \(t'\) is \(O(n/(Ps))\). Multiplying the bound on labels by \(2s\) and summing the \(O(\log^2(2n))\) pairs of classes gives (4).

## 7. Impact on the narrow stopping case

Start with the long matching and cut estimates of [long bare stations §1](long_bare_stations.md#1-statement). Apply it from both ends, carrying the cut and discarding later hits as in §5. A power from each side lies in a prefix on that side with all further parts off A except the possible opposite tip. Its open sites lie on the old open path or in the connected prefix region, and any visit to the opposite tip is through that same region. All incidences to labels used on these paths come from open sites. Use their union with the old open path as one connected region per index. More explicitly, include the **open regions** of the two tests, including each separating site on the old open path when present. Omit the two rail tips themselves. These choices preserve the privacy proved in §5. If a second-round boundary site is a first-round label, use it only as a label, since the new boundaries on retained paths avoid earlier cuts. The initial cuts may hit A, but the A positions remain available in the actual maximizing comparison.

Suppose both powers for some records have exterior labels. For those records apply (4), ignoring all other unused incidences to the label set. All comparisons in the original logical domain are legitimate, including the possible use of a path through many different reserved regions. The resulting order is \(nT^{-\Omega(1)}\). Hence in a putative bank of length at least T and count \(nT^{-o(1)}\), **all but a power-saving number require an occupied rail label at one end**. More strongly, once these supports and the two cut rounds are fixed, records having *any* eligible exterior power choice at both ends have the same bound. The proof does not equate the real labels inside the host.

A retained record with an occupied receiving label h has three genuine A contacts \(x,t,h\). Either of the two other tips can be reached from h through the connected open support without a third A visit, separately, irrespective of whether its power required the extra visit. Since the old x,t link is long, at least one of these two passages has a long choice by first hit. The label h can repeat. Identifying the path between different occurrences of h with an exterior route would bypass the point of the argument, since the maximizing comparison still visits h on its old rail.

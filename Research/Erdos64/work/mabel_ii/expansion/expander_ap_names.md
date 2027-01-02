# Move the terminal approaches to keep only a few receiving names

2 January 2027 UTC. In a narrow occurrence an expensive arm need not carry any nonbare link. A short ordinary part at the very end of a long approach could already have provided a large power. We count actual receiving names for any prescribed price on the arm using a separate reduction at each rail. Geodesicity of the rail is unnecessary.

## 1. Setting and result

Use the second output of [the rigid alternative](radial_ap_rigid.md#1-ordinary-input-and-the-two-possible-outputs) on the stated physical inputs. We use the true terminal rising-sequence denial and [the signed label count](radial_signed_labels.md). Use the working cap D with fixed slack, \(D\ge n^a\) for some fixed \(a>0\), and \(g\ge2000\) as large a fixed constant as required. T is the logical graph with marker e. All paths below are in \(T-e\) with genuine physical realizations in the opening F.

Take at most \(qD^{o(1)}\) disjoint bare rails of lengths at most \(D/8\), avoiding the two marker ends, with \(m=qD^{1+o(1)}\) sites in all. Let Y be off all the rails, of order at most \(qD^{1-\epsilon}\) for fixed \(\epsilon>0\). At different starts on the rails take one actual arm each, ending at a site of Y. The arms are otherwise disjoint, internally off all rails and Y, with their fixed prices through \(D^{1-\nu}\) for fixed \(\nu>0\). No relationship between the prices or the two exponents is required.

Then a list \(Z\subseteq Y\) of order \(q D^{o(1)}\) receives all but
\[
                         3000m/g+o(m)                           \tag{1}
\]
of these arms. The list size is summed over the entire family, with no individual-rail bound on usage of its names. The additional erasures cost \(qD^{o(1)}\) over the family and are included in \(o(m)\). If an initial count of arms with possible overlaps can be split into a **fixed** number of systems of the displayed kind, the lists may be united and the right side multiplied by that number. For example, a matching of interfering pairs costs a factor of two.

The conclusion concerns the particular arms selected. It does not price all choices of new labels on uncovered open sets at once.

## 2. Compact routes in the auxiliary graph

Work throughout in T without e. Let G be the subgraph consisting only of the rails and the individual assigned logical arms. Count sites in the following manner.

* A rail site and a site of Y each cost one.
* All open logical sites of one arm, if any, constitute one more unit. This accounting does not include intervening vertices of any other route in T. We still keep the entire actual logical path.

The counted sets are disjoint. Erasing one costs at most one starting position, unless it is a label, in which case **keep that label on the output list** and omit its incident arms from further work. Standardize all counts of a path by the number of these sets that it meets. A simple path in G of count through
\[
                            J_0=\lceil\ln^{20}(2n)\rceil
\]
costs \(O(J_0(1+D^{1-\nu}))=o(D)\) at the assigned physical realizations. A route starting or ending partway along an arm costs no more than the whole arm on that portion. Each real link on G uses its chosen fixed representation. Physical crossings are only used between logical sites. Logical disjointness of the supports suffices since different link interiors are private.

Erasures apply to future **central choices** in G. They do not delete the original rail edges needed for a fixed exterior, or any chosen terminal route from the physical graph. Removing counted rail sites splits the available bins and forces the loss of at most one original start per site.

## 3. The first-hit move with two potentially intersected approaches

For each original rail P use the gap construction of [the unbroken test](expander_ap_segments.md#2-lift-whole-gaps). Thus a genuine minimum route J of subpower price joins its two ends, and P has at most \(n^{o(1)}\) consecutive gaps between visits to J. Each closed gap with an internal site closes to a simple cycle C by the corresponding J portion. Keep initially two disjoint approaches \(U_1,U_2\) from the marker ends to two different sites of C at total cost through \(D^{1-\eta}\) for some fixed \(\eta>0\), stopped at first hits. These are the same genuine approaches, allowing a trivial one. The marked edge e is never used.

For one C optimize the pair of approaches **together**, as follows. Each has to consist of an initial portion of its own \(U_i\), followed by a simple path in G of count through \(J_0\) to C. A trivial final part is always allowed, even if its one site is outside G. Keep both paths simple, disjoint including their two ends, and stopped at first hits of C. Minimize the sum of the two retained prefix lengths, in logical edges. Among the possibilities are the original approaches. The resulting pair has price \(o(D)\), since the added portions have the price bound of §2 and the old prefixes retain their old choices.

For all the gaps and rails together now pay for the following counted sets of G:

1. those meeting any J of the gap constructions or either marker end,
2. those meeting any **final part** of an optimized approach, including both sites where the two prefix choices stop and the two cycle landings.

Charge singleton rails as well. This costs \(q n^{o(1)}\), irrespective of the cost or the number of contacts of any retained old prefix. Count each erased label in Z. Add the P hits of J and the approach tips on this gap to the rail cut list. This takes \(n^{o(1)}\) cut sites per rail, irrespective of the sites paid for by other rails.

**Avoidance claim.** A simple path in the still available part of G, starting on the open gap and of count through \(J_0\), cannot meet either optimized approach.

Indeed stop on the first such meeting. It must be on one of the old prefixes **strictly before** that prefix's stop, since both final parts were paid. Trim the path further to begin at its last visit to C before this meeting. That visit is on the gap since J was paid. Keep the met prefix only to the indicated contact and continue by this path in reverse to the new landing. This is a genuine first-hit approach. Its new open continuation misses the whole of both old approaches by the choice of first meeting. The new landing is different from the other one since the latter was paid. Thus we have a strictly better pair for the same C, impossible. This argument works if the original prefix had hit many labels or even many of the other rails.

Split the open gap at the two optimized landings if present. Each remaining portion lies contiguously in one fixed physical terminal route costing at most \(D/8+o(D)\), using one of the two C arcs. Off P its unchanged exterior is in J and the two optimized approaches. In particular every available compact central path between sites of that portion has **no off-P hit on this exterior**, by the claim. It may use other original rails. As in the unbroken test, a hit in a represented slot interior would require the same pair of endpoints and is ruled out as well.

## 4. Signed tests at subpower cost in these units

On each portion choose, while possible, intervals \([x,y]\) with \(x<y\) in the source rail order witnessing this failure. Use paths between x,y in the remaining G, each of count through \(J_0\), avoiding the rest of this source rail outside \([x,y]\). Also permit the unchanged rail portion, even across paid sites. Require a nonzero signed sum of two differences of these available prices of absolute value at most g. No bound is imposed on how many times such a path visits other rails or the tested interval, apart from simplicity and the count cap.

Choose a first failure with earliest possible right end, then continue strictly to its right within that portion, as in [the ordered scan](expander_ap_segments.md#3-simultaneous-testing). Retain four or fewer compact witness paths, pay all counted sets that they meet, and add the right end to the cut list. Erasures from earlier portions also apply. Each failure costs \(O(J_0)\), including at labels. On each portion, selected failures are simultaneously legitimate changes of the one fixed true terminal route. Indeed their supports are disjoint, they miss all other positions of their own source rail, and the avoidance claim gives the off-rail exterior guarantee. The unchanged path in an interval need not have bounded count. If used in a signed comparison, it is still present as part of the reference and is not charged for the erasures. The terminal incidence is unchanged.

The first \(k\lceil40\log_2(2+2D)\rceil\) failures on that portion would cost only \(O(kJ_0(1+D^{1-\nu})\ln(2D))=o(D)\) extra for any combined choices. This contradicts [the accumulation test](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route). Therefore the total new cost is \(q n^{o(1)}\) counted sets and the rail cut lists still have \(n^{o(1)}\) sites apiece. Every final interval between cuts has the required signed test on all available central paths of that count, for **any two** sites of the interval, with their intervening old portion available and the remaining old flanks fixed. Indeed any surviving failure missing the selected right ends would have survived all preceding choices and remained eligible by the earliest-end rule. In applying the price comparison for arbitrary central paths, visits to this same rail must still stay inside the two indicated tips.

A cut list splits a reference into intervals. A counted-site payment also removes that site for central paths, possibly on another reference, but never needs to split the list of intervals on that other reference. There can be many paid sites on one rail. This distinction matters for the next sampling.

## 5. Combine intervals on different source rails

Pick one final interval independently on each original rail. Take all the still eligible arms starting there whose labels are **not** in Z. In these selected intervals use all consecutive runs of uncharged sites as active portions, subdividing further into bins of at most \(\lfloor g/20\rfloor\) sites as in [the signed label calculation](radial_signed_labels.md#2-bins-and-the-price-at-one-label). Let N' be the sum of the selected interval orders and \(b'\le q n^{o(1)}\) the number of runs, by the total charge. We claim there are at most
\[
                          3000(N'/g+b'+|Y|)                     \tag{2}
\]
eligible arms. This is a single-rail version of that calculation. We check why **one** of the selected intervals suffices as the price reference for any one comparison.

Four arms from one bin to the same label already contradict §4 by [the four-place subtraction](radial_signed_labels.md#2-bins-and-the-price-at-one-label). For too many distinct bin-label pairs perform exactly the compact induced subgraph and split support construction of [that proof §§2–3](radial_signed_labels.md#3-an-extra-marker-on-two-different-arms). Each represented bin and each represented label has degree above ten before splitting. Choose **one** represented source rail. Use as the two marker sites the first and last hits on this rail of the physical support. Even if the rail has just one represented bin these are different. They are the two extreme contacts in their respective bins and lie on different suppressed arm links, since each extreme was bivalent before suppression, the corresponding arm leads to an outside label, and the bin contains more than ten contacts. Direct arm incidences are allowed. The chosen marker therefore satisfies exactly the two-subdivision test there also in the single-bin case.

Protect an internal rail edge of a bin by [the small support retaining a nonseam edge](radial_signed_labels.md#4-a-small-witness-retaining-one-nonseam-edge). This gives at most four comparison paths between the two hits of the chosen rail. Each uses \(O_g(\ln^{12}(2n))\) selected arm links and bins in total, with at most \(O_g(1)\) **counted sets** charged per link or bin. Thus the paths have count through \(J_0\) at large n. Every such path is in the remaining G and meets its own rail only between the two extreme hits, by the choice of marker. It might use other selected rail portions between its hits. Only one interval was selected per rail, so it uses no other part of its own original rail. The four-path identity violates (1) of [the signed comparison in that proof](radial_signed_labels.md#1-result), now at one reference with the exterior guard of §4 here. This proves (2) with the same constants. Fixed flanks are never counted as compact replacement edges.

Pad the lists of intervals to a common \(K_*=n^{o(1)}\) choices per rail with empty intervals, and sample uniformly. In expectation N' is at most \(m/K_*\). Multiplying (2) through by \(K_*\) after averaging, the additional terms are
\[
                    O\big(K_*(q n^{o(1)}+|Y|)\big)=o(m).
\]
The arms at lost starts or at erased open parts cost only \(q n^{o(1)}\), except for those to the labels already in Z. This proves (1), with \(|Z|\le q n^{o(1)}\). No price bound on a path using all of the uncontracted G is necessary.

[Controls](expander_ap_names_check.py) and [receipt](expander_ap_names_check.txt) exercise disjoint chain openings, the simultaneous first-hit move and changing the direction of an access to test its last name.

# A linear number of sites with no chord and no shared outside neighbor

29 December 2026 UTC. Written consequence of [bounded-power ears with unrestricted multiplicities](unbounded_power_tips.md), on the [near-reserve cycles](cycle_reserve.md) of length m comparable to the ambient circumference.

## Statement

There is an absolute \(\delta>0\) such that on each such cycle C at least \(\delta m\) sites x satisfy both of the following.

* No chord of C ends at x.
* Every neighbor of x outside C has **no other neighbor on C**.

This uses no degree cap, nor a lower bound on the distances between the contacts of one outside vertex. Since only \(o(m)\) sites in the entire host need have degree below three, a linear number of the indicated cycle sites have an exterior neighbor, and the chosen neighbors are all distinct. The conclusion refers to incidence, not just to one selected exterior component.

## The more general family

Allow the [bounded-power matching data](unbounded_power_tips.md#statement), with arbitrary repeated tips as there. In addition take exterior stars as follows. Each has an outside center and paths from it to at least two different sites on C. In any one star all these paths have the **same** power price q. Require all q bounded by a fixed constant. The paths meet only at the center, and meet C only at their tips. The stars are disjoint from one another and from all other chosen ears except at their C tips. Cover a C site when it is used by a chosen ear or by a star. We prove that some fixed positive fraction of sites are uncovered.

The stated incidence result will follow by taking all chords and the outside stars of all actual vertices with at least two neighbors on C, using their direct unit contacts. Extra graph edges can be ignored.

There is one small extension of the [unrestricted-tip theorem](unbounded_power_tips.md#1-a-common-exterior-vertex-in-the-limit) we use. It still applies when there are also arms of bounded power from C to \(o(m)\) fixed additional exterior labels, with interiors private, meeting the other supports only at C tips. The additional labels avoid every other support. Indeed first retain a minimal cover of the sites covered by ordinary C-ears, then one extra arm per additional covered site.
 Add the extra labels to the set folded in that proof. They cost \(o(m)\) more labels, still excluding every fixed power opening on a positive density of disjoint windows. No low links in the proof use them and the new marked positions are not incident to low links. Neither the shift of the second origin nor the final arithmetic uses a coordinate of the folded labels.

## Three contacts cannot occur disjointly in linear number

Take a vertex-disjoint packing of stars restricted to three spokes each, including all three distinct C tips per star. Every two tips of one such triple give a proper ear of price \(2q\). Suppose there are \(\Omega(m)\) triples. For each fixed R, only \(o(m)\) have any two contacts within R on C. Indeed the matching of those particular pairs has bounded price and distinct tips, so a linear family would give disjoint nonconstant subpath changes by [the bounded-span test](power_matching_gap.md#1-adjacent-images-are-tight). Equivalently a same-price return cannot equal its span since that would close a dyadic. Thus on a linear subfamily we can require all mutual C separations in each triple to exceed \(R_m\to\infty\), using a slow diagonal choice.

Designate one tip x per triple and call its other tips y and z. Pair successive x positions along the cycle, discarding a possible last one. A linear number of resulting pairs have their two x sites at bounded separation. In a pair of triples i,j use \(x_j\) to \(y_j\), and at i use \(x_i\) to whichever of \(y_i,z_i\) is farther on C from \(y_j\). This distance is at least \(R_m/2\). Select **only those two paths** in the pair, one from each triple. In the resulting partial matching, a linear number of bounded-gap sites have opposite partners at diverging distances. This contradicts [the adjacent image estimate with fixed displacement](unbounded_power_tips.md#1-a-common-exterior-vertex-in-the-limit), which needs no lower bound on the fraction covered by the matching. Therefore the triple packing has size \(o(m)\).

## Reducing to the unrestricted-tip test

Take a maximal disjoint triple packing. Record its C tips in Z and its outside centers in U. Thus \(|Z|+|U|=o(m)\). From each star with center in U take **all** its arms to that center as potential arms to extra exterior labels, one label per such center. Any star with center not in U has at most two contacts outside Z by maximality. With two such contacts, join them through their center as an ordinary power ear. With one such contact, join it through the center to any one contact in Z as an ordinary power ear, allowing arbitrary repetition there. The case of no such contact may be dropped. In particular no unselected star supplies two paths sharing its open center.

Together with the already listed ordinary ears, these data cover every formerly covered site except possibly Z. All open interiors are private and the only additional labels are the sites of U. Therefore a sequence with \(o(m)\) uncovered sites contradicts the extended unrestricted-tip theorem. This proves the claim.

In the incidence application the uncovered sites have distinct first outside neighbors but may lead to the same next site, so the argument does not give independent unbounded paths off C.

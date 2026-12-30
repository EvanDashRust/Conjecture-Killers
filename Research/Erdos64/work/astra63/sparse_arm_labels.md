# A sparse bin family can pay arbitrary lengths and restore missing contacts down to repeated rim sites

30 December 2026 UTC. A written extension of [Vivian 476 §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/db570a34/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-476.md), with the near-linear prices there. Alternatively use [unrestricted bins](unrestricted_bins.md). No W or V premise. The support restriction for the restoration assignment is explicit. We do not replace one visit to an occupied high site by several copies of that site.

## 1. The setting

Let M be the largest opened logical circumference, attained on a cycle C in an opening G in a genuine ordinary derivation below the one-defect minimum N. Use \(L=\lceil\log_2(2M)\rceil\). A logical path is active here if it uses a nonbare slot. Lengths count logical steps. Use a dyadic \(256\le D\le M\). Partition C in cyclic order into consecutive vertex bins of \(\lfloor D/128\rfloor\) sites, allowing a final shorter one. Write
\[
                             B_D=M D^{-2/9} L^8 .
\]
All ears are proper C-ears, with no C edge and interiors off C. A matching includes disjoint tips. A family is sparse at this partition if different ends of an ear are in different bins and each unordered bin pair has at most three ears.

Here are the conclusions.

* A sparse matching of active ears of length at least \(D/4\) has size \(O(B_D)\), **with no upper cutoff on the individual lengths**. The fixed bin partition still refers to D.
* Take a matching of arbitrary ears of lengths \([D,2D)\). Mark sites in their open middles, at least \(D/4\) logical steps from either end along their own ear. At each marked site a link leads to one specified label, possibly repeated across many links. A link avoids C and all original ears except at its named ends. Links have disjoint interiors, avoiding all starts and all labels. No fixed bound on link length or label degree is assumed. Require the links to be active. The labels are in C or a set Y off C. They are separate from marked sites; Y may include unmarked ear sites. No link edge is an edge of the original ear family or of C.

  For **all** these original ears, after omitting \(O(B_D)\) ears, every marked site with label on C distinct from its own two original tips has that label in one common set of \(O(B_D)\) actual C sites. That conclusion does not need the original pairs sparse.

  For a **sparse** original matching, we may also omit \(O(B_D L^3)\) ears and \(O(|Y|L^2)\) further marked sites so that every remaining link ends at one of those C sites. The cost per omitted ear in sites is at most \(2D+1\).

One may take the chosen arms in the last assertion from among alternatives on larger private supports. Only one link is used from each marked site. We do not require that the price of a specified power route be the price of the active option.

## 2. Changing length scales on sparse pairs

First prove the active-ear bound. Sort by dyadic floor Q of actual logical length. Thus \(Q\ge D/4\) and \(Q\le M\) by maximality of C. Use Q bins of \(\max(1,\lfloor Q/128\rfloor)\) sites, starting at the same origin on C. This expression denotes the bin *size*, with \(O(M/Q)\) bins. Bounded scales can instead use the trivial count M. Each tested ear has tips in different Q bins since its length is at most the shorter cyclic distance between its ends.

On Q pairs of multiplicity at most three, the estimate of Vivian 476 §3 gives \(O(MQ^{-2/9} L^8)\) ears. One can use [unrestricted bins](unrestricted_bins.md#2-positive-intervals-and-the-projection) directly with one representative per pair and parameter \(2Q\). For \(Q\le D\) all pairs are of this type by refinement.

For \(Q>D\) use the [logical heavy-pair geometry](long_ear_windows.md#making-the-repeated-pairs-disjoint). Pairs of multiplicity at least four form a noncrossing graph on the Q bins, and within each pair the matching is monotone after reversing one interval. To recall the geometry, same-order matches in the two bins permit replacing two short gaps by two ears to get one longer cycle. For strictly interlaced bin pairs select two matches in each. Their ordered tips have matching \(16,25,38,47\), after applying the reversal. Removing the four gaps \(12,34,56,78\) gives one cycle with the four new ears and a strict length gain.

Thus there are \(O(M/Q)\) heavy pairs. In one of them divide both intervals at the **original** D-bin boundaries. Monotonicity means that at most \(O(Q/D)\) original bin pairs are represented: in order the current two D bins can change only by moving to a new subinterval on one of the two sides. There were at most three ears per original pair. This pays \(O(M/D)\) in total at every Q. Summing the heavy costs over \(O(L)\) scales and the geometric series of light costs proves the first conclusion.

The same argument applies to endpoints at arbitrary internal contacts when a separate trial uses a much longer active route on those same tips. It requires a genuine matching of the longer routes in that trial, since the current order reversal uses those longer routes themselves.

## 3. Three tips on C

Consider a matching of three-contact systems, each supplied by one original ear together with one link from its middle to a label **on C**. Here all three contacts have to be distinct between systems as well. The paths form a tree per system. Two paths from the original tips to the label are active and each has length at least \(D/4\). The three contacts are in three different D bins by maximality of C.

Associate to each system just those two active bin pairs. Count multiplicities of these pairs over this bank. The simple graph of pairs of multiplicity at least four is noncrossing. Indeed if two such pairs interlace, their four bins are distinct. We can therefore take two records from each with all four different, then use the order argument of Section 2 on the indicated active paths. The same-order two-edge improvement and the four-edge improvement apply with costs at least \(D/4\), far above the \(D/128\) gaps. No simultaneous use of the two paths of a single system is made.

A system having a pair of multiplicity at most three can be assigned to one such pair, and we use its active passage there. Section 2 bounds their number by \(O(B_D)\). It remains to count systems with both pairs heavy.

For a fixed heavy pair count contact order at either end in its bin. All these contacts are distinct for this pair, since no one system uses it twice. Charge a fixed number, say the first five and last five, at both ends. All these charges total \(O(M/D)\). We claim that no system using two heavy pairs is left uncharged at their common label tip. Indeed start at its label bin Z, with the two other bins A,B following it in that cyclic order. There would be at least five earlier Z contacts of type ZA and at least five later Z contacts of type ZB. Choose two of each from four different systems. In these two subsets the partner orders reverse as before. Thus we have again the list \(16,25,38,47\), now with the first four sites in Z. The same four-gap improvement is impossible. This proves the three-contact matching bound \(O(B_D)\).

To handle repeated targets take the bipartite incidence graph between ear identities and their actual C labels. In a matching of records a C label might be the original tip of a different matched ear. A link to its own endpoint is possible in the general data but is **not** a triple. Handle those own-tip incidences separately as specified below. On records with three distinct tips, a conflict from an actual matched label hitting another ear tip has at most one outgoing and two incoming conflicts per record. Greedily keeping one fourth suffices. The link supports are still private. Thus a maximal matching on the triple incidences has size \(O(B_D)\). Omit its ear identities and record its C labels. Every remaining triple incidence uses one of those labels.

### Own-tip qualification

A link ending at its own ear tip need not have three contacts. For a **sparse** original family take one such link per affected ear and follow it from the tip to the middle, then follow the surviving part of the ear to its other end. These active ears are a matching of length at least \(D/4\) on the original sparse pairs. Thus \(O(B_D)\) such ears suffice. For a family that is not sparse the three-contact conclusion applies to links to other C sites only.

## 4. Labels outside C

Assume the original family sparse. First remove ears having a link to their own open interior. Indeed substitute this link for the segment between its ends on the original ear. At least the side of the marked site away from the label survives, of length at least \(D/4\). One choice per such ear gives a matching of active ears counted by Section 2. Thus this costs \(O(B_D)\).

Next consider pairs \((E,y)\) where at least two marked sites of original ear E have links to the same label y in Y. A matching in this relation gives active replacements. On E replace the portion between two such sites by their two paths through y. Both end portions of E survive. There is just one other possible interference: y can be on another ear. Since each y can be on at most one original ear, randomly choosing ears active or passive, keeping only active E with y on no active ear, preserves at least a fourth of the matching in expectation. The resulting paths are disjoint, so again a maximal matching costs \(O(B_D)\). Remove its ears. Each remaining ear with a repeated label can now reach one of a list of \(O(B_D)\) labels.

Every selected source ear can furnish an active approach from one of its C tips to that label with at least \(D/4\) logical steps. Use the portion up to its marked site and its link. If a selected target belongs to a different ear take a constant fraction again by active and passive coloring. Repeated last sites are permitted in the [long adjustable approach estimate of Pass 476 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/db570a34/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-476.md#2-a-full-unrestricted-count-of-long-adjustable-approaches-to-off-rim-labels). Here one detail matters: that estimate requires **no internal visit to the tested label list**. The following separation by label locations supplies it. First choose the retained records and take as tested list only their actual target sites, dropping all other labels. No active ear contains any of these targets, and no link contains any target internally. The estimate bounds the remaining source count by
\[
                      O(B_D L+ M D^{-2/9}L^{10})=O(B_D L^2).
\]
Discard these ears. Now all incidences to Y at a given surviving ear have **different** labels.

Group these ears by dyadic floor d of their count of such incidences. Select each label in Y independently with probability \(1/d\). Each ear in the group has probability at least \(1-\exp(-1)\) to receive a selected label. Choose one such incidence per receiving ear, thin by the same active and passive test, and apply the long approach estimate to just the actual surviving label set. In expectation its size is at most \(|Y|/d\). Thus the number of marked sites in this group using Y is
\[
                          O(|Y|L+d B_D L^2).
\]
Summing the \(O(L)\) classes with d at most \(2D\) gives \(O(|Y|L^2+D B_D L^2)\). For the stronger separation of costs in the statement, discard all ears in a group if the second term dominates, at \(O(B_D L^2)\) ears per group, and otherwise count the remaining sites under \(O(|Y|L^2)\). All these choices can be made after looking at the arm assignments.

In particular for \(D\) growing faster than all fixed powers of L, for \(\Omega(M D^{-a})\) sparse ears with \(a<2/9\), and for \(|Y|L^2=o(MD^{1-a})\), only a vanishing fraction of the combined middle sites can have private active links to Y. Every other active link, outside the stated losses, must hit one of \(O(B_D)\) actual sites of C. The proof permits arbitrarily expensive passages on these links. It does not attach an interval to any unknown whole arm. A literal repeated site on C remains an obstruction, as does a long unadjustable bare link.

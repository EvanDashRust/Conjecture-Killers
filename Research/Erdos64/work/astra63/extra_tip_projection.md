# Power projection when each arm can visit a second rail site

30 December 2026 UTC. Written extension of [signed projection](SignedTripodSaving.md), using its active-parent progression and final graph of end lists. The power price is needed only for the modular correction, where contacts can be chosen to avoid collisions at the extra sites. In particular no power is required of the passage **after** the second site.

## 1. Statement

Take t disjoint physical paths called bins, with at most B sites each. Use a simple graph of links on the bins, at most one per unordered pair. A link between two bins has four named sites in order
\[
                      x_1,\ y_1,\ y_2,\ x_2 .
\]
Here \(x_i,y_i\) are in bin i, with i indicating the local end of this link. The order displayed is on a fixed actual simple path. Its segments have open interiors missing all bins. No other site on it meets any bin. All links have disjoint supports **including all their indicated contacts**. Each whole path has positive integer length p at most B. Its middle portion of length \(\ell\), between the two y sites, has arbitrary positive length.

Suppose every one of the bin separations \(d_i\) between \(x_i,y_i\) satisfies
\[
                         T\le d_i\le B^{.9996},\qquad T\to\infty .
\]
They can all be different. Set \(z=T^{.00001}\). Assume
\[
                \log_2(2Bt)\le z^{.0001}.
\]
In particular it suffices that \(\log(2B),\log(2t)\le T^{o(1)}\). Assume p is a power of two, possibly different for each link. More generally it suffices that p has **no odd prime divisor at most** \(W_0=\lceil z^{.014}\rceil\).

Then in a dyadic-free union the number of links is
\[
                        O(t B z^{-.001})=O(tB T^{-10^{-8}}).       \tag{1}
\]
For two arms of common power Q meeting just at a single private label off the bins, take \(p=2Q\). Each x-to-label path may visit its y internally, with an arbitrary suffix from y to the label. The theorem uses the resulting actual simple link. A label shared across several chosen links would require a separate argument. If all price caps are \(O(B)\), increase B by a fixed factor.

Independently orient each bin, keeping a positive fraction of links with \(x<y\) at both ends. This costs at most a factor four, including when the original orientation depends on the record. Preserve a positive fraction again by bipartition into I and J bins, taking only links between the two colors. Assume after these thinnings at least \(t h z^{.999}\) links, where \(h=B/z\). This is the quantity we exclude. The real h is a denominator for the density argument, **not** a permitted multiplicity per bin pair.

## 2. Parents at the shortened prices

At first use only the y-to-y portion of a link, with price \(\ell\). These paths have no other bin visit. Use the active-parent construction of [signed projection §1](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) with \(n=t\), vertex mass bound z and link mass \(1/h\). The preliminary large-order reduction is unnecessary since the imposed logarithm bound gives \(\log^3(2t)=o(N)\) for \(N=\lceil z^{.004}\rceil\).

Here are the details relevant to the contact restrictions. Until \(t z^{-.001}/100\) bins have been occupied by previous cycles, the remaining link mass exceeds \(t z^{.999}/8\). The least-order test in the cited proof gives minimum weighted degree \(>z^{.999}/16\), simple neighbor expansion \(\gtrsim 1/\log^2(2t)\), and diameter \(O(\log^3(2t))\) after up to \(N+1\) further vertex deletions. Grow a path of N edges in distinct bins, choosing each exit so its turn has at least \(h z^{.999}/100\) intervening y contacts. Close by a short connection missing the interior bins. Each resulting parent is a genuine cycle of length in
\[
                  [D,U]=[\lfloor B z^{.002}\rfloor,
                             \lceil B z^{.005}\rceil].
\]
The parents are disjoint, each using at most \(2N\) bins.

Keep intervening y contacts only at I bins, a positive fraction by alternation. Exclude links having their J bin on the same parent, at cost at most \(2N\) per I bin by simplicity. Activate the parents independently with probability one half, keeping contacts from active parents to J bins not on any active parent. Some choice keeps \(\Omega(t h z^{.998})\) links. No retained link was used to form an active parent, since such a link would have both ends on that parent.

The active labels are these active parents, and a passive label is a remaining J bin. The multiplicity at a label pair is at most
\[
                                   m_0=2N                          \tag{2}
\]
by **actual** simplicity. Use as active sectors the individual oriented bin turns on the parents at the I bins with retained contacts, keeping their own physical coordinates. A passive sector is one whole J bin. Thus each sector has at most B sites, eventually at most \(D/128\), and there are \(O(t)\) sectors. Remove any link for which x and y at the active end are not both on its sector. This costs \(O(t B^{.9996})\), since the distinct y sites must be close to one boundary, and is negligible since \(B^{-.0004}\le z^{-40}\). The two sites are now real sites of the same active cycle.

## 3. Reserving end lists on a specified side

Use the parameters
\[
   \tau=\lfloor h z^{.990}\rfloor,\quad \pi=z^{-1/4},\quad
   t_0=\lfloor h z^{.65}\rfloor,\quad L=\lceil z^{.120}\rceil .
\]
Impose threshold \(\tau\) on each sector. For each integer \(2\le W\le W_0\) split its link ends by the local x coordinate and by the vector
\[
                         (p,\ell,d_I,d_J)\pmod W.                \tag{3}
\]
Here \(d_I,d_J\) are the two **rail** separations, not portions of the link. Thus within each class the y coordinates also agree modulo W. There are \(O(W_0^6)\) classes per sector, including the sum over moduli. Each has threshold \(\tau/(20W_0^6)\). In addition split every sector into consecutive clusters of \(\lfloor T/4\rfloor\) sites, allowing a short last cluster. For the x positions in each cluster, impose threshold \(\lceil z\rceil\) on every nonempty class.

As in [the peeling argument](SignedTripodSaving.md#2-simultaneous-classes-and-end-lists), take the potential equal to the number of links less all remaining thresholds. The total cluster thresholds cost
\[
                     O(t(1+B/T)W_0^6 z)=o(t h z^{.990}).
\]
In particular the potential is at least \(t h z^{.997}\) for large z. Peel any deficient sector or class by removing its links and dropping that threshold. The potential never decreases in a peel.

Mark passive labels independently with probability \(\pi\). In each surviving active class take its **first**
\[
                            F_0=\lceil10t_0/\pi\rceil
\]
contacts in y order. These exist since \(F_0=O(B z^{-.100})\), whereas the class threshold is \(\gtrsim B z^{-.094}\). Ask for \(t_0\) links from this initial set going to marked labels. The mean is at least \(10t_0\). Its variance is at most \(m_0\) times the mean by (2), hence its failure probability is \(O(m_0/t_0)\). Here
\[
                        m_0/t_0=O(z^{.354}/B)\le z^{-10}
\]
eventually. By the two-count Markov argument fix \(O(t z^{-.25})\) marked passive labels with at most \(O(tW_0^6 z^{-10})\) failing active classes. At every successful active class store a list of \(t_0\) such links.

Declare all marked passive labels external. Remove all links incident to them from the interior graph and remove the active sectors that had a failed class. In each retained active class delete from interior use its initial \(F_0\) links and every link whose x is no later than the greatest y of those first \(F_0\). These deletions are simultaneous over class systems. The additional cost per class is at most \(F_0+B^{.9996}+1\), by distinct y positions. Thus the new cost is
\[
                  O(t W_0^6 (F_0+B^{.9996}+1))
                          =O(t B z^{-.016})=o(t h z^{.997}).
\]
The earlier removals cost at most U times their label or sector counts, also negligible. Peel again. In any surviving active class its saved list is still available for an end use. Every y of that list is **strictly before** every x of a surviving interior link in the class. This side condition will ensure that an exit from an x never has to travel through its own y.

## 4. Generating the progression at y, correcting it at x

Use L active labels alternating with ordinary passive labels. As in [the variable progression](SignedTripodSaving.md#3-building-the-variable-progression), start and finish this part at active labels, pass at each visit within the arriving sector, and insist on a fresh link to a new label. This part uses only the shortened y-to-y links, with true bin turns at y. Exclusion of earlier labels and links costs \(O(m_0(L+W_0))=O(z^{.124})\) choices per visit, even allowing later extensions. This is \(o(z)\), so also affordable inside any surviving cluster class.

Here is the numerical use of that argument. In each internal active sector the y coordinate differences Y on one side of the arrival have \(|Y|\ge\tau/3\) and \(\max Y\le D/128\). On a parent of length r the available increment at a chosen exit difference e is \(r-2e\). Use the cited construction with
\[
       C_0=W_0,\quad F=\tau,\quad N_0=\lceil h z^{1.026}\rceil,
       \quad L_0=\lceil(N_0-1)/F\rceil .
\]
Its variation and clipped-sum estimates need only these y differences and the parent lengths. In particular \(C_0 U=o(N_0)\), \(L_0=O(z^{.036})\), and the bound on \(\log(2B)\) suffices in the time count. By \(z^{.100}\) internal active turns its adaptive process achieves a step W progression of span \(W(N_0-1)\), \(2\le W\le W_0\). Group the other internal active turns into packets of at most W with total change divisible by W, dropping fewer than W turns from the variation only. Every packet has increment at most \(WU<W(N_0-1)\), so all these variations extend the progression. The construction selects and uses only one actual exit at a given turn. All x visits on an old parent arc are harmless here, since none of the shortened links uses its own x.

Use an external end list at the initial label in the class of the first interior link for W. Its **shortened** link and its y endpoint are used. The turn in the sector has residue zero and the shortened price has a fixed residue. The other end of the main chain is currently at the y site of the final incoming link.

We make one transition to a new active label via a new passive label, now using two **whole** x-to-x links.

* At the current parent choose a fresh outgoing link. Join the incoming y to the new x by the one of the two parent arcs **missing the new y**. The three sites are distinct. The arc can be long, but has cost at most U and its price is fixed before any modular correction. It need not be a sector turn. This parent did not contribute a switch on the main chain.
* At the new passive label move between x sites in the same cluster and the same class for W. Use a fresh outgoing whole link to a new active label. These exits exist by the cluster threshold. The interval between the two x sites misses both respective y sites, since the x sites are less than \(T/4\) apart while each y is at distance at least T to the right.

At the new active label one can stop with the **shortened** link in any position of the saved list for the arrival class. The turn from x back to that link's y is to the left and therefore avoids the y already used by the arrival. Its residue is \(-d_I\pmod W\), since x and the list's x coordinate agree modulo W. Including the end link, the addition is thus
\[
                              \ell-d_I\pmod W.                    \tag{4}
\]
It is independent of the list entry.

Or, before stopping, continue from this active label to a fresh passive label and a further active label. At each turn use another whole x-to-x link from the same cluster and class as the incoming link. These turns omit both occupied y sites and have price zero modulo W. Every new link retains the vector (3), so (4) stays unchanged. Each two-link continuation therefore adds
\[
                                  2p \pmod W .
\]
This is a unit modulo the odd part u of W by hypothesis. At most \(u-1\) continuations make the initial progression residue 1 modulo u, counting both external links but not the turns on the marked passive labels. All necessary fresh choices lie within the earlier exclusion budget.

This transition uses the actual costs \(\ell\) and p at their stated places. In particular we have never shortened a link and claimed its original power at the new endpoint. All early turns, including the one unrestricted transition, cost \(O(z^{.100}U)=o(LD)\). The other short turns each cost at most \(D/128\), and there are \(O(L+W_0)\) links at price \(B=o(D)\) or less. As in [the common window proof](SignedTripodSaving.md#4-the-adjustment-on-fresh-records), every pair of actual end-list selections supports a progression of the indicated residue starting below \(LD/16\) and ending above \(3LD/4\): at least \(L-2-z^{.100}-W_0\) grouped active turns admit their long price of at least \(127D/128\).

## 5. Simple closure

Remove the used interior labels with all their links. One chain costs \(O(LU)\) in potential. Repeating and peeling whenever needed gives \(\Omega(t z^{-.128})\) chains with disjoint interiors. Their end lists use actual shortened links incident with the marked labels. One marked label occurs at most B times in total, since all its y contacts are different and distinct chains use different active labels. The [simple end graph argument](SignedTripodSaving.md#5-extracting-a-simple-end-graph) applies: independently uniform list entries have loop probability at most \(m_0/t_0\) and expected earlier parallel count at most \(2U m_0/t_0^2=o(1)\). Thus retain a positive fraction with a simple end graph. Thinning to a common W and initial residue a modulo W and assigning one coordinate residue modulo W per marked label leaves
\[
             \Omega(t z^{-.128}/W_0^4)=\Omega(t z^{-.184})
\]
edges on \(O(t z^{-.25})\) labels, with \(a\equiv1\bmod u\). The coordinate residues concern the actual external y sites. Each marked turn costs at most B and is zero modulo W.

Apply the consecutive even length calculation there to a bipartite subgraph retaining at least half the edges. The last W of \(2W\) consecutive even lengths cover all even residues modulo W and their ratio is less than two. At length k the actual sums realize every number of residue \(ak\bmod W\) in
\[
                             [kLD/8,kLD/2] .
\]
The common factor-two interval permits a dyadic P, and one such k is congruent to P modulo W. Then \(ak\equiv P\pmod W\) by the odd-part correction and the high two-adic divisibility of P. This is a true simple cycle. Every label has a single visit, where a whole-link y on that same label has been omitted by the indicated turn. No turn made at a different label can meet that y. No other used link has the same site. The only x-to-y portions used are those of whole links, which are private even from other contacts. The contradiction proves (1).

## 6. Limitation for different powers within one link

Different power prices on different links are allowed. If the two arms on the same link have **different** powers, (1) cannot hold in that generality. Here is an explicit control.

Take \(Q=2^k\), \(B=4Q\), \(S=3\lceil\sqrt{B}/3\rceil\), \(T=\lfloor\sqrt{B}\rfloor\). Make the bins of B sites the two parts of a complete bipartite graph with \(m=\lfloor B/12\rfloor\) bins in each part. Inside every bin allocate a distinct pair \(x,y=x+S\) to every incident link, both coordinates multiples of three. For example use consecutive blocks of \(2S\) positions, taking x at multiples of three in the first half of a full block. This yields at least \(\lfloor B/(2S)\rfloor S/3\ge m\) slots for large k.

Give every pair a private x-to-y prefix of length three, and join the two y sites of the link by private paths to a fresh common vertex. Their lengths are \(Q-3\) on the first side and \(2Q-3\) on the second. Thus the two arms are powers Q and \(2Q\), all prices at most B, but the y-to-y length \(3Q-6\) is a multiple of three. Every simple cycle has length a multiple of three. Indeed it uses whole three-step prefixes, whole y-to-y links and bin turns between multiples of three. A terminal bin tail contains no cycle edge. So the family is dyadic-free with \(\Theta(tB)\) links and satisfies all the geometric and separation hypotheses. It tests this projection lemma only, without any minimum-degree assumption on the auxiliary vertices.

The [finite checks](check_extra_tip_projection.py) and [receipt](check_extra_tip_projection.txt) exercise the transition-arc choice, cluster turns, reserved-list order and the modular correction. They also test distinct contact allocations in the unequal-power construction. These are local computations, with no formal verification of the asymptotic argument.

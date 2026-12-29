# Arithmetic for a one-apex terminal count

29 December 2026 UTC. Written auxiliary results for [the one-apex count](one_apex_count.md). Work with **physical unit edges**. In this file the degree comparison is always below the [one-defect minimum](terminal_comparison.md). Require every ordinary body used in an arm to pass [(W)](bounded_gap_singleton.md). For example it suffices that the whole augmented graph has order below the least order of a failing body below that minimum. All graphs are finite and simple.

## The one-apex setting and two uses of a return core

Let \(U^+\) be dyadic-free, let \(v\) be one vertex, \(U=U^+-v\), and let \(x,y\) be distinct connected vertices of U. Count at most d exceptional sites in U, including x and y. Every unexceptional site has degree at least three **in the augmentation**. The return core on two or more terminals in a connected graph consists of the edges and sites of simple paths between distinct terminals. It includes the designated sites. Any omitted component attaches at just one joint, by the usual block tree description (retain the minimal subtree spanning the terminal sites). With just two terminals the core is 2-connected after adding the pole edge, or a single edge.

At a joint z with a hanging component that has no exceptional site and no further incidences except to v, there is a true arm from z to v, interior in that component. Indeed, all internal stars remain full. The component must see v, since keeping just z as possible damage and stripping z if a leaf violates the one-defect comparison. The two-ended graph supplies an interval
\[
                          [a,2a+1].
\]
Here and below a direct edge instead gives a unit choice. To see the interval, prune each terminal of degree one, losing at most two edges. If both are leaves with the same neighbor, that neighbor alone cannot be full, and any additional part attached just there violates the one-defect comparison. Otherwise every remaining site has degree at least two and at most the two inward terminals can be bivalent. They must both be bivalent. Off-terminal branches are impossible by the one-defect test. Every nonbridge block on the resulting chain has bivalent poles by the same comparison, hence raw excess at least three by (W). With k such blocks at most \(k-1\) intervening bridges occur, and \(3k-(k-1)-2\ge1\). These are simultaneous prices in series. A branch-free chain of only bridges could not have both ends of degree two.

Apply this at every internal bivalent of the x,y core in U, except original exceptions and joints charged to a hanging component containing an exception. At most d sites need be excepted altogether. Every remaining bivalent has the direct edge to v or such a hanging arm, since its star was full in the augmentation. These arms are private outside v. The [paired clean-strand estimate](paired_clean_strands.md) applies. A path of length two between marked sites, together with their arms, gives a power because the sum has signed cost at most four and if both arms are units the length is four. More precisely, with at least one nonunit interval the signed cost is at most two. Adjacent marked sites force two unit arms, by the same comparison with distance one if either arm were nonunit. Thus distinct paired sites cannot be joined by six steps. We obtain the following useful rule.

> **Difference rule.** If the longest x,y path in U has length above \(4000(d+1)\), the gcd of differences of its whole terminal menu in U is one or two.

A second use has a given connected interior E and distinct feet T, \(|T|\ge2\), each incident to E. Keep all E edges and the edges from E to T, with no other edges at T. In the augmentation all E sites have degree at least three, counting their edges to a single further site v which actually sees E. Suppose every proper T passage (no other foot visited) costs at most b. From **each** prescribed foot x there is a path to v, interior in E, with a menu of signed cost \(2l-u\le2b+1\). The menu is an integer interval, possibly a singleton.

In fact there is some site z of the T return core admitting either a direct edge or a hanging arm to v. Take z in E. This is possible because all T incidences lie in the core, E is connected, and the edge toward v has its E end either in the core or on a branch there. Take a proper passage through z. From x reach this passage inside E at a first hit, or use the passage itself when x is an endpoint. The prefix to the hit costs at most b, since it extends to a proper passage to an endpoint different from x. The rest to z costs at most b. The continuation to v leaves the core immediately. The prefix may be taken in the core because the first-hit link just used is part of a proper passage. This proves the assertion.

The same proof works when v represents several labels merged in a successful comparison. An arm to the merged vertex uses exactly one final incidence and opens at a real label, which may depend on price. For a component E off a longest path P with many feet, applying the claim at **all original feet**, before merging any labels, gives \(b=|E(P)|\) by longestness. Here \(|E(P)|\) denotes the number of path edges. Only one start is used, and no other P site is used on that arm.

## Forcing a power between two end arms

Here is a useful finite version independent of any degree condition. Use two disjoint oriented unit paths A,B of length at most D each. There are n disjoint rungs in the following sense. Each has a nonempty contact interval on each path (possibly one vertex), and the intervals on each path are vertex-disjoint and in the same order. Everything else in a rung is private off both paths. From A to B the rung offers an actual menu from the first A contact to the last B contact, with both orders read in the chosen longitudinal orientation. From B to A use the first B and last A instead. Other contact visits within these two intervals are allowed. For each of those two menus R assume
\[
 \max R\in[D/2,6D],\quad
 |3R-R|\ge D/(2F),\qquad \gcd(R-R)\in\{1,2\}.
\]
Here \(F\ge1\). At every rung there is also a choice of an end arm from a designated site in its A interval to a label, with signed cost at most H. Its open support avoids both paths and all other rungs, and the labels are outside the paths and all the open supports. An arm can reuse its own rung. Two different end arms may end at the same label. Each arm offers a full integer interval of positive prices, possibly a singleton. There may be a different label for each price.

There is an absolute constant C such that for \(D\ge 10\)
\[
            n\ \ge\ C\left(F\log^2(2D)+1+H/D\right)                \tag{1}
\]
with \(H\ge1\) forces a true power path between labels or a true dyadic circuit at a repeated label. It uses only the indicated paths, arms and rungs. Price choices within a simple passage are required to be independent.

### An integer packet

First, from \(C_0 F\log^2(2D)\) different such menus one can select some whose sum contains an integer progression of step one or two and width at least \(100D\). In the step-two case all sums in the selected family have the same parity. Here is the calculation, with all constants absolute.

Restrict to a common gcd g, translate each menu to start at zero, divide by g and group the widths into dyadic classes \([W,2W)\). There are \(O(\log(2D))\) classes. They have \(1\le W\le6D\) and \(W\gtrsim D/F\), using \(4(2W)+1\) as the signed cardinality bound and \(W\ge1\). The signed cardinality is unchanged. For a class with sufficiently many terms use the [integer amplification lemma](logarithmic_amplification.md#the-integer-argument) with \(T=\max(1,2WF/D)\), when \(W\) is sufficiently large and \(T\le W/4\). This needs \(O(T+\log\log(4W))\) terms for an interval of width \(2W\). All further terms extend by their whole widths, so \(O(D/W+1)\) more suffice.

When \(T>W/4\) and W is large, we have \(D=O(F)\). Each normalized menu has at least three elements unless it is the two-element menu of width one. For \(W\ge2\), [Lev's interval corollary](https://arxiv.org/pdf/0806.4580#page=4), with upper span \(2W\) and minimum size three, gives width greater than \(2W\) using \(O(W)\) terms. This also suffices for every bounded W above one. At \(W=1\) the normalized menu contains zero and one. In all cases \(O(F+\log\log(4D))\) terms in a single class suffice, absorbed in the displayed packet count by choosing \(C_0\) large. Undo the normalization. These are independent choices of different menus, never signed combinations used as passages.

### A simple weave

Reserve three potential endpoint indices, first, middle and last. Two have the same parity of A coordinate plus the low of their arm. Use these as endpoints and take a consecutive gap between successive reserved indices inside them. It has at least \(n/2-2\) other rungs. On the A segment between the two chosen arm starts we shall use disjoint replacements from this gap.

Pair consecutive interior rungs in order and consider the option of crossing A to B at the first and back at the second, using the intervening B subpath. Each such replacement is simple by the specified first-and-last convention. Replacements belonging to distinct pairs can be made together because their rail intervals are disjoint. The unaltered price between the starts costs at most D in total. To ensure that every individual gain is large, drop the pairs whose replaced A segment costs more than \(D/4\), at most four pairs. At the respective menu maxima the gain per retained pair is at least \(3D/4\), at most \(13D\).

For every two retained pairs use either one with even maximum gain, if available, or both together. Each resulting section, tested at those maxima, gains an even integer in \([3D/4,26D]\). Unused pairs remain on A. There are at least \(n/10-O(1)\) sections. In the first
\[
                         s=\lceil C_0 F\log^2(2D)\rceil
\]
sections take all the indicated crossings, varying just the first A-to-B menu of each section in the packet calculation. Hold all others at maxima. A step-one packet can be restricted to the parity at the maxima at a loss of at most two in width. We have an even-step progression of width at least \(98D\), in the parity of the original A segment and with lower endpoint at most \(D+26Ds\).

Every remaining section offers the unchanged passage and its maximum gain. Adding an even gain at most \(26D\) extends this progression by the gain. Thus for large enough C in (1) its final lower endpoint p and upper endpoint u satisfy \(u\ge2p+2H\). Add both arms. Their low sum has the parity of p and twice that low sum exceeds their high sum by at most \(2H\). Consequently every even price from the lower total through twice that total occurs. In fact if at least one arm varies the whole sum is an interval, and with two fixed arms the parity was chosen to be even. This gives a power of two of size at least four. The support is simple because neither endpoint rung is used internally. A repeated label closes a genuine circuit. This proves (1).

## Supplying the orientations in a refolded component

Let E be a component off a longest unit path P, with two through four fresh feet, the other feet and original apex being merged into one label in a successful fold. Assume the fresh feet lie in two nonempty clusters on opposite sides of a cut, forming intervals on the two oriented rails in the preceding statement. The rails may be ordered oppositely on P. Let the longest proper fresh passage have length in \([D,2D)\), and let each cluster have span at most \(D/8\) along P.

Every proper fresh passage has length at most its P span. Thus a longest proper passage runs between the two clusters. A specified change of its first foot on one side can be made at a loss at most \(D/8\): join the new foot inside E to the first hit on the old passage. The new link and the discarded tail give a proper same-side passage, of cost at most the cluster span. Repeat at the other end. This gives the lower bound \(D/2\) for both required orientations. A longest path between the designated feet allowing all other fresh feet internally costs at most \(6D\), by splitting at the other feet. This larger menu is taken **without** the merged vertex.

The difference rule gives gcd one or two when \(D/2>20000\), since there are at most four exceptional sites, the fresh feet. A bound \(|3R-R|\ge\max R/F\) from an order induction on these same nonapex graphs now gives exactly the packet hypothesis. The end arms cost at most \(4D+1\) in signed cost by the core argument in the folded graph. In a separate test with the **unmerged** original apex the signed cost is at most \(2m+1\), where m is the original length of P. These second arms need not be available at the first prices. They always end at the same original apex and have no other foot internally.

To charge different folded tests to an opening budget on a label set, one must further ensure that the two rail segments used in each test avoid that set internally and are disjoint across tests. A single test using two original-apex arms has no need for that condition. In particular merely having disjoint contact intervals without control of the intervening paths is insufficient.

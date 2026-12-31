# The whole price of a small private component is nearly bare, uniformly on every path

31 December 2026 UTC. These statements use the [private long components](private_stem_cut.md) of the comparable-scale sparse parity problem, with the new [boundary depth bound](boundary_depth.md) and [repeated receivers](dense_receiver_concentration.md). The cut and the original possible insertions are both kept. An arbitrary internal path need not itself extend to a simple terminal traversal at the reserved slot.

## 1. Statement and convention

Use H for the original cutoff in X. The two-track ordinary count is sparse through \(H/2\). Let L be the changed path, P and Q the flanks, S the sparse cut and W the \(\Omega(H)\) different long components off \(L\cup S\) with distinct assigned starts \(x_W\in L-S\). Write C for the actual contact set of W, hence \(C\subseteq L\cup S\). This set has at most ten sites outside S but can be arbitrarily large. Use \(b_W\) for the largest physical price on **all** proper passages between two different sites of C with interior in W. In particular this is not the maximum restricted to surviving rail contacts in [Vivian 629](https://github.com/EvanDashRust/Conjecture-Killers/blob/9deb54d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-629.md).

We have \(b_W=O(H)\) and \(b_W\to\infty\) uniformly. Put \(m_W\) equal to the largest logical length of such a passage. For every fixed allowed loss \(\eta H\), the retained list can be required to satisfy
\[
                           m_W\ge c_\eta b_W .                  \tag{1}
\]
More sharply, whenever \(b_W=o(H)\) uniformly on a sublist, remove \(o(H)\) indices and then, uniformly at each remaining W,

* every proper passage from \(x_W\) to **any** other contact has nonbare bill \(o(\ell)\), where \(\ell\) counts the logical steps of that very passage,
* every proper passage between any two different contacts, and every simple path entirely in W, has nonbare bill \(o(b_W)\),
* \(m_W=(1+o(1))b_W\), and every single slot at or inside W, including the incident slots to S, has maximum \(o(b_W)\).

Here the nonbare bill charges the whole true maximum on each nonbare slot, ignoring bare units. The passage choices in these bounds may be adversarial.

## 2. The uniform anchored test

For any selection of one proper passage per W from \(x_W\) to another contact, suppose the chosen logical lengths are uniformly \(o(H)\). Then off \(o(H)\) records the nonbare bills are \(o(\ell)\) uniformly. This is exactly the last test in [private stems §4](private_stem_cut.md#4-the-long-approaches-are-almost-bare), with one change. The destination can also be a surviving rail site outside S. In this case the path is a proper L-ear, and the [ear count](prefix_ear_transfer.md#4-application-to-logical-returns) allows arbitrary multiplicities of second tips with no restriction on their total number. Its contacts and edges are real, and privacy holds because the different open components W are separate. The exceptional-slot list still has size \(o(H)\), including the nonbare slots of the original, unmodified terminal path. For destinations off L we still have only the sparse labels in S, so the paired-arm test applies. The contradiction uses a fixed positive lower bound on the nonbare fraction on any contrary linear subfamily.

Both bounds on \(b_W\) follow from [the local path comparison](boundary_depth.md#2-a-bound-independent-of-the-number-of-contacts) and the whole-opening bill. Suppose (1) fails. There would be a linear list of W on which \(m_W=o(b_W)\). Choose a proper passage attaining \(b_W\) at each. If x is not already an end, approach the passage through W from \(x=x_W\), stopping at its first internal hit. Either side from this hit can be used to end at a different contact. Taking the more expensive side gives a proper passage from x with maximum at least \(b_W/2\). This holds trivially when x was an end. But all these paths have at most \(m_W=o(H)\) steps. Their bare units alone cost \(o(b_W)\), contradicting the anchored test.

When \(b_W=o(H)\) every passage from x has \(o(H)\) steps. Select a worst nonbare fraction at each W. This proves the first bullet by §2, with the standard diagonal choice.

For another proper passage use the first-hit argument with the nonbare bill in place of the full weight. The maximum nonbare bill on any proper passage is at most twice that out of x, hence \(o(b_W)\). The triangle construction of [boundary depth §2](boundary_depth.md#2-a-bound-independent-of-the-number-of-contacts) applies to **arbitrary nonnegative logical weights**. Use exactly this nonbare weight. Thus every internal simple path has nonbare bill \(o(b_W)\) too. In particular every internal edge has this bound, and every incident slot occurs on a proper passage since W is connected and sees another contact. A bare unit costs \(o(b_W)\) by divergence. Applying the bill to a maximizer proves the remaining assertions.

## 3. A trichotomy at all exterior labels

In the same comparable-scale problem one can force one of the following on a linear sublist along a subsequence.

1. The whole \(b_W\) is \(\Omega(H)\), and the opening contains \(\Omega(H)\) mutually disjoint logical paths of length \(\Omega(H)\), one inside each of the chosen W. In particular its **logical** order is \(\Omega(H^2)\).
2. \(b_W=o(H)\), the conclusions of §1 hold, and the number of distinct contacts of W in the sparse set S tends uniformly to infinity.
3. \(b_W=o(H)\), the conclusions of §1 hold, the number of contacts is bounded, and there is a **single** receiving site y on one flank and a linear family of actual approaches from different starts on the other flank through their respective W's. Each such proper menu has at least \(c b_W\) prices. For all but \(o(H)\) records, uniformly after diagonal selection, only \(o(b_W)\) of its prices have the parity needed to reach the specified parity in X by the two terminal prefixes. This last case requires disjoint e and g.

The alternatives do not compare the sum of the private maxima to any single terminal length. In the first alternative there is a path **packing**, with no conclusion that the paths occur on one circuit.

The first alternative follows from (1) if a linear sublist has maxima bounded below by a fixed positive fraction of H. Trim both ends of each witnessing passage for privacy. Otherwise take a linear sublist of uniformly sublinear maxima. If no linear sublist has bounded contact count, diagonal choice gives the second case.

For bounded contact count, restore each W with every contact slot and no other edges at the contacts. The physical open interior is connected and full since all W incidences were kept. The [prescribed-entrance estimate](proper_terminal_count.md#1-statement) with no open damage supplies a single contact \(y_W\ne x_W\) with \(\Omega(b_W)\) distinct prices from the assigned x. They are proper passages and use whole slots. Keep the same flank of x on a linear subfamily.

A destination on that same flank is excluded on a linear subfamily by [the dense ordinary count](bounded_labels_prefix.md#2-ordinary-dense-systems) while keeping the other flank and the exterior g choices fixed. The same proof handles an off-L label of S by pairing different records meeting there. One singleton per label is negligible. All maxima are uniformly \(o(H)\) and the paired menus have positive relative cardinality by addition. Neither parity is prescribed in this argument.

For destinations on the other flank use [dense receiver concentration](dense_receiver_concentration.md) at linkage cutoff \(H/2\). A trivial flank could only be the receiver, but its sole site is an e pole of logical degree three and cannot receive the linear family through different W's. Otherwise the required cutoff follows from \(b_W=o(H)\). One y has linear multiplicity. [Its parity test](dense_receiver_concentration.md#5-the-surviving-prices-at-one-receiver) gives the last assertion of case 3.

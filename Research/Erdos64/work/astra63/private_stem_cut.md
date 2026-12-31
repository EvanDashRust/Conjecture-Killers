# Private long components with a compulsory short approach to the sparse cut

31 December 2026 UTC. This combines [the order result](sparse_opening_volume.md), [Vivian 628](https://github.com/EvanDashRust/Conjecture-Killers/blob/6409cc61/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-628.md), the [six-foot cut](six_foot_transversal.md) and [affordable components](affordable_components.md). The new conclusions concern **whole components of one cut**, their actual contacts and short entrances. The cut is made after the unit reserve is installed.

## 1. The surviving configurations

Take the comparable-scale sparse parity problem below N of [sparse opening volume §1](sparse_opening_volume.md#1-statement). Use the new terminal path L of price \(\Theta(H)\), the two flanks P,Q either side of its actual reserve slot g and the opening G without its incoming marker e. On P,Q use precisely the physical realizations kept there. The two-rail ordinary cutoff is \(H/2\), and each flank costs at most \(H/128+o(H)\). Every simple logical path of G has total true maximum \(O(H)\) and any \(o(H)\) logical steps forming a simple path cost \(o(H)\) at true minima.

There is a single set S of \(o(H)\) sites, possibly on or off L, with all four ends of e and g included, such that **each** component W of \(G-(L\cup S)\) touching \(L-S\)

* sees at most five different surviving P sites and at most five different surviving Q sites,
* has a neighbor in S.

One may arrange a list of \(\Omega(H)\) **different** such W, each containing a simple logical path of length tending uniformly to infinity, with distinct assigned starts on \(L-S\). Each supplies a proper arm from its assigned start to S through W of \(o(H)\) logical length and true minimum \(o(H)\). Only the S destinations can repeat. After subselection either

1. the selected arms can be required to have uniformly diverging logical lengths **even at the shortest proper access through their components** from those starts to S, or
2. one site of one flank receives \(\Omega(H)\) private bounded bare approaches from the other flank.

In the first alternative one can moreover require that **the sum of the maxima of all nonbare slots of each selected arm is little-oh of its logical length**. The other option is a true linear degree at one vertex. Neither conclusion treats several passages through one such vertex as independently available.

## 2. Sparse additional contacts pay for every untouched component

Use [the six-foot transversal](six_foot_transversal.md#4-meaning-for-two-available-tracks) on the logical flanks, with cutoff \(H/2\), adding the mark endpoints. We may include any fixed choice of a further \(o(H)\) sites at this stage. This gives the first bound in §1. Every further enlargement by rail sites only preserves it and leaves the list of off-rail components unchanged.

Consider just W not yet touching S. These are original components off L, with at most ten contacts in all. We show that adding another \(o(H)\) rail sites suffices to give every one of them a neighbor in S.

First suppose W touches both rails. If any edge inside W or to its contacts is nonbare, some proper P-to-Q path through W uses a nonbare slot. Indeed take a proper L-ear through the edge as in [the activation argument](sparse_opening_volume.md#4-retain-all-bare-incidences-even-at-repeated-receivers). If both tips are on one rail, join a contact on the other rail to the first interior hit on this ear through W. Use the side containing the indicated edge. If instead all edges of W and its contacts are bare then W has bounded size by [embedded loss](embedded_loss.md), applied with its at most ten contacts marked. So it supplies a bounded bare crossing. Pick one indicated path per W. Any matching of these paths is sublinear by [affordable bands §5](affordable_bands.md#5-passing-to-an-arbitrary-order) and its nonbare consequence. Add both ends of a maximal matching to S. Every remaining indicated path meets the new S, since the interiors were in distinct components.

Now take W touching only P, and separately those touching only Q. A sublinear flank can be entirely marked. For a macroscopic flank restore the components with full slots all the way to the logical contacts. Their physical open interiors are connected. In an incident series slot, removing the external contact leaves every open part connected to its internal pole. They have full internal stars. Any proper passage between different contacts uses whole slots and misses the other rail and g.

Assign any distinct start per such component whenever possible. Among those with all proper prices at most \(H/128\), every matching of components to different starts has size \(o(H)\) by [the affordable full-component theorem](affordable_components.md#1-setting) at threshold \(H/2\), keeping the other rail fixed. Use both sides of a maximal matching for the charge, marking its selected foot at every matched component. This gives an S contact even at a component which could have offered other feet.

For every other W on this flank, choose a proper passage costing more than \(H/128\). A matching of these passages has bounded size by [span stabbing and monotone zigzags](affordable_power_matching.md#3-return-to-one-rail), using their actual high prices in the \(O(H)\) arbitrary-path bound. This geometric count there does not require the chosen prices to be powers. Add the endpoints of a maximal such matching. This proves the second assertion in §1 for all components.

## 3. Distinct starts after moving to an affordable entrance

By [long excursions](sparse_opening_volume.md#4-retain-all-bare-incidences-even-at-repeated-receivers) we have \(\Omega(H)\) different starts with long paths off L avoiding the off-L cut. Omit starts in S. At most ten different starts use any one component. Keep one per used component. In particular the whole W can be required to contain a long path even if we later move the start to a different contact of W. This conclusion also follows with the separated paths of Vivian 628.

The maximum logical distance of a site of G to L is \(o(H)\), by [sparse logical detour](sparse_logical_detour.md#statement), since there are only two marker losses and the true maximum on every simple logical path is \(O(H)\). Denote this maximum distance by l. For each of our W, put \(C_W=N_G(W)\setminus W\). Every interior site has an approach to \(C_W\) of length at most l, stopped at its first contact. On \(C_W\) join two distinct contacts whenever a proper passage through W has at most \(2l+1\) logical steps. This contact graph is connected. Assign each interior site to a nearest contact, breaking ties arbitrarily. Adjacent assignments are equal or adjacent in the contact graph by concatenating their short routes and erasing loops. Every unassigned contact has a neighbor in W and so is adjacent to an assigned one by the same argument.

For a W still in the list call a surviving rail site eligible if it is adjacent to a site of S in this contact graph. Match W's to distinct eligible sites. On finding a linear matching we can take these as our assigned starts and use shortest proper accesses to S within each W. Otherwise add the rail endpoints of a maximum matching to S and discard the matched W's and those losing their original start. These losses are \(o(H)\). Each remaining W had at least one eligible contact since its contact graph was connected, it saw S and it had a surviving original start. Every such eligible contact now belongs to S by maximality. Thus each remaining W has lost at least one surviving contact. This is possible for at most ten rounds, since its original start is kept. The successive sublinear tests can be made by taking subsequences, with only a fixed number of rounds.

This gives the claimed arms and their true minima. It is important to reassign the starts. A chain of short proper passages in the contact graph does not automatically give one proper passage avoiding intermediate rail sites.

## 4. The long approaches are almost bare

Use the final matches and choose shortest logical approaches in the respective W. If a fixed bound captures linear size, all but \(o(H)\) must end on L by [off-L short access](sparse_opening_volume.md#3-removing-privacy-in-the-local-tests). Those ending on the same flank as their start and bare have only \(o(H)\) starts by that same local result. Indeed they are exact except at \(o(H)\) positions and hence begin within bounded physical distance of the \(o(H)\) destinations. The nonbare short arms are negligible as well. [Concentration for private short crossings](private_receiver_concentration.md) now gives the second alternative of §1.

Otherwise keep a linear family with shortest access tending uniformly to infinity. Suppose that on a linear subfamily the nonbare maximum bill on each arm is at least a fixed positive fraction of the arm's logical length. It then dominates a fixed fraction of its full price at maxima. The arms have \(o(H)\) logical steps uniformly. We detail why they can be tested on the new L.

The exceptional-slot argument of [sparse volume §2](sparse_opening_volume.md#2-the-new-base-and-the-same-exceptional-slots) applies unchanged to every proper L-ear of \(o(H)\) logical length. Its large raw test and outside minimum estimate used only the little-oh length, independently of boundedness. Discard arms using any of those \(o(H)\) exceptional slots. This charges distinct arms since their interiors are private. For receiving sites on L, the remaining arms have individual maxima below \(H/64\). At sites off L discard singleton arrivals, then every two arrivals at a common site give a genuine proper L-ear with maximum below \(H/64\). The dominance condition adds on the two arms. Thus [prefix transfer](prefix_ear_transfer.md#4-application-to-logical-returns) for the first case and [shared arms](dense_star_arms.md#3-one-path-and-a-lower-price-threshold) for the second, both at budget \(H/2\), contradict a linear family. This proves the asserted little-oh after diagonal selection.

In particular the entire summed maximum on each retained long arm is \(1+o(1)\) times its length. This concerns the chosen paths. They can have other approaches to sparse labels using large resources, and a single W can still have an unbounded number of neighbors in S.

[Checks](check_private_stem_cut.py) and [receipt](check_private_stem_cut.txt) cover nearest-contact connectivity and the bounded reassignment procedure.

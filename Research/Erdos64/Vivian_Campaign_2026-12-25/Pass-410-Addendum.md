# Pass 410 addendum — Alice's sharp three-return bound (independently verified)

29 December 2026 UTC. **Local packing theorem.** The following improves the single-parent connector estimate of [Pass 410, Section 1](Pass-410.md#1-the-price-free-connector-bank-rank-bound) from eleven to three. Credit: Alice (ChatGPT discussion with Evan Tait, 29 December 2026 01:13 UTC; independently reviewed here at Evan's request). This is an exact topological packing obstruction, not a density, price or order ceiling.

Let C belong to a maximum-cardinality collection of vertex-disjoint cycles in the actual logical graph. Let a bank of genuine return paths have two distinct contacts on C each, all contacts distinct across the bank, open interiors disjoint from one another and from the **entire** original packing, and no edge of C. The paths are real, not chords added to a graph; in the following proof a chord picture records only the cyclic order of their contacts.

If two contact pairs do not interlace, there are disjoint arcs of C connecting the two pairs. Each path plus its corresponding arc is a genuine simple logical cycle, and the two are vertex-disjoint. Replacing C by these two cycles increases the packing, impossible. Hence all contact pairs interlace.

Now choose four of the return paths, if possible. Name their contacts cyclically as

    a_1,b_1,c_1,d_1,a_2,b_2,c_2,d_2.

This order follows because every other pair has exactly one contact in each open arc cut by pair a, and pairwise interlacing forces the same order in both arcs. Close paths a and b with the two arcs a_1..b_1 and a_2..b_2. Independently close paths c and d with arcs c_1..d_1 and c_2..d_2. Each construction is a simple cycle, the four arcs are disjoint, and the four off-cycle paths have private interiors. Thus there are two vertex-disjoint real cycles avoiding all other packed cycles. This again increases the packing, contradiction.

Therefore a packed cycle supports **at most three** private return paths with distinct contacts. This is sharp at the purely topological level: three pairwise interlacing chords of a hexagon have core K_{3,3}, which cannot pack two vertex-disjoint cycles because each uses at least four core sites. Subdividing core edges to real paths does not change this packing obstruction. This example is not a full minimum-degree-three avoiding obstruction; sharpness refers only to the generic topology used in the theorem.

I independently enumerated every perfect matching of 2m ordered contacts for m=1 through 5 and all simple cycles of the cycle-plus-matching multigraph on the contacts, retaining parallel edge circuits when a return's contacts are consecutive. Each cycle masks its actual core support, and the disjoint-mask test checks the corresponding real cycle replacement. The results reproduce Alice's m=3,4 counts and additionally check m=5: of all 1, 3, 15, 105 and 945 matchings, respectively 1, 1, 1, 0 and 0 admit no two disjoint cycles. A surviving matching is always pairwise interlacing. The code and results are attached in this archive. Alice also reported reproducing the earlier Pass 410 finite arithmetic controls; this addendum relies on the independent proof and new independent matching replay, not on this report alone.

## Immediate two-parent extension

For two different packed cycles C,D and a bank of paths with distinct contacts at both, private interiors outside the entire packing, the size is at most **25**. Otherwise list 26 connectors by contacts in a fixed linear cut of C. Their corresponding contacts in a fixed linear cut of D contain a monotone increasing or decreasing subsequence of length six by the elementary monotone subsequence lemma (5*5+1). Pair consecutive connectors in that subsequence into three pairs. Use, for each pair, the disjoint short linear coordinate arcs on both cycles in their respective orders, not a wrapping arc. The result is three genuine vertex-disjoint cycles, replacing two packed parents, impossible. This improves the general two-parent bound 31 from rank in Pass 410; the stronger bound ten when at least one parent contains a high anchor and the interiors are low under the high-minimal packing remains as in Pass 410 Section 3.

The same-parent total in any distinct-contact bank is now at most three per packed parent, without a phase, length, price or mark requirement. Shared contacts at high vertices and connections among arbitrarily many packed parents still require separate control. The unrestricted ceiling remains open.

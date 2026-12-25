# Pass 147 addendum — Four weak signature profiles localize mixed direct-cycle obstruction

Under the repeated-contact absorption of Pass 147, the direct-edge subgraph of the smaller comparison graph has vertices corresponding to unmerged weak modules and absorbed weak+old-connector modules. Every edge under consideration is a genuine physical cost-one link (not a virtual edge via a singleton).

For the unmerged family of 17 active signatures, directly scan the full-extrema surplus of an actual residual turn shifted by one. Its maximum successive gap is six. There are exactly three negative-surplus internal turn masks:
```
[7,8,9,10,11]       shifted surplus -4, profiles 9 and 11;
[6,7,8,9,10,11]     shifted surplus -2, profiles 13 and 15;
[6,7,8,9,10,11,12]  shifted surplus -1, profile 13.
```
Profile numbers are zero-based indices in [Weak14ResidualData.json](Weak14ResidualData.json). All other actual unmerged turns have nonnegative shifted extrema surplus. The exact scan [Weak14NegativeTurns.js](Weak14NegativeTurns.js) preserves the port-pair occurrences. Only four of the 17 signature types can furnish one of these negative turns.

For absorbed modules, every actual shifted extrema surplus is nonnegative and max gap <=6. As checked in Pass 147, any two absorbed shifted turn masks have a contained contiguous interval of width at least five (indeed >=14 for the minimal pairs) and surplus >=0. Consequently a simple direct-edge comparison cycle having at least two absorbed vertices and no negative unmerged turn necessarily lifts to a physical dyadic cycle: choose those two absorbed masks as the seed, then add all other actual menus; the gap bound maintains contiguity and none of the remaining terms reduces the margin.

More generally, subtract the actual negative surplus values 4/2/1 from the seed margin and add all nonnegative full-extrema margins. If the resulting lower bound on interval margin is >=-2, the cycle is excluded as well. This uses actual turns, not just the module-class count.

In particular delete the four unmerged signature types 9,11,13,15 from the direct-edge comparison graph. **Each 2-connected block of what remains contains at most one absorbed vertex.** If a block contained two, 2-connectivity gives a simple cycle through both (two internally disjoint paths between them), necessarily of the excluded kind. This block constraint complements the 2-degeneracy of the unmerged-induced direct subgraph and the forest constraint on the absorbed-induced direct subgraph. It may help identify a genuine structural supply or cut argument when old connectors are present; it does not force such a subgraph or rule out all mixed direct cycles. All claims are limited to the 17 unmerged/48 absorbed active repertoire. The unrestricted problem remains open.

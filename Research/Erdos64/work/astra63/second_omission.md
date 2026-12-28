# A flexible three-edge cut provides a second free omission

Continue with the finite minimum, the no-hit assumption, and the price convention of [cut compensation](cut_compensation.md). Write e for the marker. Suppose a **flexible** slot f is in a three-edge cut \(\{e,f,h\}\). Then h is bare by the three-edge proof there. Both shores are nonsingletons by end rigidity and the three contacts on each are distinct.

**Simultaneous avoidance.** For **every other nonbare slot g**, there is a terminal path of power length in B avoiding **both** f and g. The path passes the bare h. In addition, unless there is a cycle of length \(D-1\) in B through f,h and avoiding g, there is also a terminal path of length \(D'-1\) avoiding f and g. The powers can differ.

In particular, among the nonbare slots **compatible with the terminal paths remaining after f is forbidden**, none is mandatory on every such power path. This is stronger than separate avoidances. No ordering, charge, or compatibility hypothesis on g except that it is a different nonbare slot is used.

## Proof

Erase g and use the increments
\[
                 d_e=-1,\qquad d_f=1,\qquad d_h=-1 .
\]
As before this uses a unit marker edge and expands one identification in f. Now contract h. Its endpoints have no common neighbor since each has no other incidence crossing this cut. At this stage e is unit and f has its actual private interior. No loops or duplicates are created after removing the contracted edge. Its merger is full unless the vertex is a marked end of g, and is then at least bivalent. Indeed without a loss the two ends had at least three incidences each. Both g ends are on the **same side** of the cut as each other, so they cannot both be swallowed by this contraction. A root at a preimage of the merger is retained as the corresponding root, with its original side recorded. All other stars have the required degrees by the slot argument. The comparison order is \(n-m<n\), with m the open order of g.

A comparison path between the two g roots lifts to the original physical H minus g. In particular at a merged root its first or last step across the cut, if needed, is restored by the edge h. Every such path, and every crossing cycle, uses an **even** number of the three cut members. The only nonzero increment is minus two, when the pair is e,h. These statements count the contracted edge only when its two preimages are used.

The common interval argument applies with \(t_0=2\), so a comparison dyadic must occur. It uses e,h and no f. Its lift in H has cost \(D+2\), and opening the original two-unit marker gives the required D in B. All steps omitted g.

For the second assertion keep h unchanged instead. The order is \(n+1-m<n\) and the possible nonzero increments are minus one at e,h and plus one at f,h. The same calculation forces a comparison dyadic. These are precisely the two alternatives in the statement.

## The same comparison before deleting g

Use the first change but leave g present. The resulting simple graph J now has **order n**, strictly below N, and minimum degree at least three. Every dyadic uses e and the transition at the contracted h, hence opens to a D-path through h avoiding f. Conversely such a D-path gives a dyadic of J by reinstating the marker and contracting h. The two ends of h were consecutive on this path, so no other site is identified with a visited site.

Consequently every subgraph of J meeting the one-defect degree requirement still carries such a path. In particular one may forbid any single incidence of the merged h site, separately for each prescription. It has degree at least four, so it stays full while the other end can become bivalent. If both original h ends were cubic, each of their other incidences occurs on a D-path avoiding f. The two choices at one end need not use a common power or the same incidence at the opposite end.

The same single deletion is available at **any** vertex of degree at least four in J. Separately, when deleting a nonbare g as in the first proof, one can delete further edges whenever the remaining graph retains at least two incidences at the marked roots and at least three at all other retained sites, with both roots kept. Only passages in the retained graph need be lifted. These statements refer to actual incidences in J, interpreted in B by the contraction and the chosen f layout. No two independent spare budgets have been assumed.

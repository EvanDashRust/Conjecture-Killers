# What must lie outside every large ordinary block of a Leviathan owner

2 January 2027 UTC. We use the projection sites in [the mixed-block calculation](leviathan_mixed_block.md). In particular **all 2-connected open owners of bounded same-pair ratio** are excluded from the pure growing-price exposure in [Vivian 859](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-859.md), irrespective of arity. More generally there is a payment for every passage hitting a selected large block, even when the portions off that block have high price.

## 1. Labels at an ordinary block

Take disjoint open owners Z with their true labels on one connected physical exterior F and the strict individual order and low-site hypotheses of [the incidence theorem](radial_exterior.md#1-statement). In particular each test on Z with its incident labels is simple, dyadic-free, below N, and each has at most a fixed number of open losses. Write s for the number of edges of a connected subgraph of F spanning all labels. Use a fixed \(R\ge1\) and assume at each pair of different labels that \(p_{xy}\le R d_{xy}\), with p and d the actual maximum and minimum on proper paths through Z. Write P for the greatest such price in one owner.

Fix one nonbridge block B of Z and let c be its circumference. A label x can have many projection sites on B. Project each incident ordinary site onto its own position in B if there, or onto the unique joint on B of its component off B. Put in one class all labels whose projection set is the same singleton. Every label with at least two projections gets a class of its own. Call the resulting number of classes m.

For any labels of different classes choose **different** projections u,v. Each has a real arm from its label to the indicated projection, with all earlier vertices off B. Their open parts are disjoint, since different joints own different components off B. Any path inside B from u to v can be used between the two arms. In B the maximum such price is at least \(c/2\) by disjoint links to a longest cycle and the use of its longer arc. A shortest such link between u and v has price at most \(c/2\) since two sites of a 2-connected graph are on a common cycle. Consequently
\[
                   x,y\text{ in different classes}\quad
                    \Longrightarrow\quad d_{xy}\ge c/(2R) .     \tag{1}
\]
This estimate uses actual extrema of a single pair, including in a block with one projection site used by many labels.

## 2. Completely 2-connected open owners

Suppose B is the whole Z. If \(m=1\), every label sees just one common site and P is two. Otherwise keep just one true label from each singleton-projection class, and keep all labels with more than one projection. This restriction creates no low site in Z. A joint losing an incidence still has degree at least two inside B and one of the preserved incidences. Between any surviving pair the proper-path prices are unchanged. The two direct edges and a shortest B path show \(d_{xy}\le c/2+2\) for different classes. For two labels of a common class the only path has length two. Thus
\[
                       P\le R(c/2+2),\qquad
         D_{\mathrm{kept}}:=\min_{\mathrm{kept}\ x\ne y}d_{xy}
                                    \ge c/(2R).
\]
In particular \(P\le4R^2 D_{\mathrm{kept}}\) (use \(c\ge3\)). The hypotheses of [the full incidence charge](radial_exterior.md#1-statement) now hold on the kept system when P exceeds a sufficiently large fixed threshold. Therefore
\[
                         \boxed{\sum_{Z:\ P\ {\rm large}}
                                             m_Z P_Z\ll_R s .}    \tag{2}
\]
The low-site cap and the signed inputs of that theorem are included in the constants. No relation between the m values and the P values is necessary.

For any disjoint family of paths, or one simple cycle, a proper excursion hitting a singleton-projection class must use the individual B site of that class. Thus each such class accounts for at most two endpoint occurrences among the excursions. A class with more than one projection is one actual label and again pays at most two occurrences. So each owner is used at most \(m_Z\) times. This conclusion concerns all original labels, including omitted duplicates. Summing (2) and charging each use of a bounded-price owner at a constant times an actual F-label occurrence, the total price in these owners is \(O_R(s+1)\).

If the exterior used is the genuine shortest spine of length d, every two labels of one singleton-projection class have spine distance at most two by geodesicity. Thus even in the original owner \(k_Z\le3m_Z\) where \(k_Z\) is the number of true labels. In particular at any growing cutoff K the number of distinct sites of the spine incident to such 2-connected owners with \(P_Z>K\) is
\[
                                   O_R(d/K) .                   \tag{3}
\]
The vertex count here may overpay a spine site once in each of several owners. In applying this at \(K=K_*\) of [the exposure theorem](leviathan_exposure.md), a noncheap owner has \(P_Z>K_*\) by definition. Deleting sites with any such 2-connected pair-moderate neighbor therefore costs only \(O_R(\ln(2d))\).

## 3. A large block with arbitrary attached branches

Return to a general Z, and choose one block B per owner. Fix a constant \(\alpha>0\), keep only choices with \(c\ge\alpha P\) and \(m\ge2\), and suppose \(k_Z\le c^A\) at some fixed A. This is automatic at \(P>K_*\) on the shortest spine, for large d, by \(k_Z\le d+1\). In an actual off-spine component of a 2-connected host every such block has \(m\ge2\). If all projection sites coincided at one vertex, its deletion would cut the remaining block off the spine.

The separated-class estimate of [the exterior label argument](radial_label_clusters.md#1-statement), at scale \(c/(2R)\) and maximum at most \(c/\alpha\), applies by (1) to all large choices. Use **every true label** now, without dropping any. It gives
\[
                            \sum m_Z P_Z\ll_{R,\alpha,A} s .      \tag{4}
\]
There is no ratio restriction within a group in the separated-class test. This matters since members of one class can lie together in a large off-block branch.

All actual proper excursions that **meet the chosen B**, even in just a single ordinary site, still cost \(O_{R,\alpha,A}(s+1)\) together. Indeed from either endpoint use the first visit of this excursion to B. For a single-projection class this is its one projection site, so the endpoint count of §2 applies to the indicated excursions. For the remainder each proper passage avoids B altogether, and its open part is in **one component of \(Z-V(B)\)**. That component has the one joint as its only possible additional Z contact. This is a genuine restriction on where the uncharged passages may go.

## 4. A simultaneous price for proximity to a block

For each label x put \(h_x\) equal to its shortest price to a first B site through Z without another label, allowing a direct incidence. Put \(h_Z=\max_x h_x\). On a shortest spine the labels of a common singleton-projection class occupy at most \(2h_Z+1\) different positions. Their individual approaches to the joint need not be disjoint. If they meet first before that site, truncate there and simplify to get the same upper bound of \(2h_Z\) on their spine distance. For any labels x,y the analogous comparison by a shortest center link gives
\[
                             P\le R(c/2+2h_Z).                  \tag{5}
\]
If \(m=1\) one has \(P\le2R h_Z\) even without the first term.

Consequently fix \(0<\nu<1/(4R)\). At \(P>K_*\), any owner with \(h_Z\le\nu P\) has \(c\ge P/R\), by (5). Using (4) with this coefficient, the number of different sites covered by **all** such owners, choosing any qualifying B per owner, is at most
\[
                          O_R\big((\nu+1/K_*)d\big).            \tag{6}
\]
The constant is independent of \(\nu\). In particular on a fixed-density pure list one may discard, at an arbitrarily small fixed fraction of d, every site with even one pair-moderate owner having all labels this near one block. At all remaining pair-moderate owners of price above the growing cutoff, **for each nonbridge block** at least one actual label has shortest access price above \(\nu P\). Even a high-arity owner with all shortest approaches \(o(P)\) cannot pay the exposed density. If no nonbridge block exists, the assertion about blocks is vacuous.

For a more local version on the \(c\ge\alpha P\) list of §3, call x shallow when \(h_x\le\nu P\). The shallow members of each singleton class again number at most \(2\nu P+1\), irrespective of every other approach price. Counting one for each remaining class gives the same bound (6), with constants also depending on \(\alpha\). On discarding that many sites, every surviving occurrence of a pair-moderate label at one of the selected centers must itself have access longer than \(\nu P\). This statement selects one B per owner before counting.

None of (2)–(6) assumes that different through options at one owner are simultaneously available. The exterior input selects and prices its own private supports. The endpoint counts apply to the separate path or cycle being measured.

[Finite checks](shared_leviathan_check.py) and [receipt](shared_leviathan_check.txt) cover 1,157 block splits, 3,918 attachments at true labels, 1,050 matching extensions, 320 weighted-tree sums and 61,746 rounded-cut paths. They test finite geometric interfaces separately from the price inputs.

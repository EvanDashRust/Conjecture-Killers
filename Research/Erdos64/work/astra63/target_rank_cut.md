# A simultaneous rank cut confines source holes to designated tips

30 December 2026 UTC. This complements [source activation](source_activation.md). It requires a drop in the number of jointly linkable targets as the number of entrances per target increases. It gives disjoint **physical** supports, and a free choice of one preferred entrance for each surviving target.

## Data and count

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Let X contain every site of degree below three. Fix a source set A outside X, and a family of candidate simple cycles in \(G-X\) of lengths in \([L,K]\), \(L\ge4\). The candidates need not be mutually disjoint. Write \(k_d\) for the largest number of mutually disjoint candidates each supplying d different starts that are **jointly linkable** by vertex-disjoint paths to A in \(G-X\). Different paths have different ends as well as starts. Trivial paths count. There is no prohibition yet on meeting a candidate during a link.

For \(d\ge1\), put
\[
             h_d=\bigl(K+(d+1)(1+(d+1)!)\bigr) k_{d+1}.
\]
We can delete a further set H of at most \(h_d\) sites to obtain at least
\[
                         \frac{k_d-2h_d}{2K+1}                  \tag{1}
\]
separate target regions in the following sense. Assume X is nonempty or that the right side of (1) exceeds one, ensuring strict order at each region.

Each selected cycle \(T_i\) has d designated tips in \(A-H\). From **any chosen one** it has a simple passage with two options differing by one or two, and a further option of length at least \(|T_i|/2\), to one fixed destination. That destination is either another of its d designated tips or an actual site of \(X\cup H\). The choices of the preferred tips and passage options can be made independently across targets. All open supports avoid **every site of A** and \(X\cup H\), except for possible *other designated tips of this same target* specified below. Different targets have disjoint supports except at actual terminal labels in \(X\cup H\). We do not exclude a visit to another designated contact when \(d\ge2\). We give the precise loss below.

## 1. The simultaneous deletion

Use a maximum family for \(k_{d+1}\), with \(D\) its \((d+1)k_{d+1}\) chosen starts. If a candidate T misses this family and \(D\cup V(T)\) has linkage rank to A above \(|D|+d\), one can augment with \(d+1\) starts in T without losing any of D. Indeed use vertex splitting with capacity one, connecting an extra source to each candidate start by its own arc. Begin with the prescribed integral flow and augment by simple residual paths. The used arcs out of the extra source remain used, since no augmentation returns through the source. Remove flow cycles and decompose into paths. This contradicts maximality.

Use the [simultaneous separator](r2.md#the-return-core-and-a-separator-lemma) with allowance d in \(G-X\). For clarity its count comes from [the enclosure argument](long_ab.md#enclosing-small-separators). For a set U disjoint from A use \(f(U)=|\partial U\cup(D-U)|\). There is an R missing A with \(f(R)\le(d+1)!|D|\) containing every U of cost at most \(|D|+d\) each of whose components meets D. A minimum separator S of \(D\cup V(T)\) from A has at most \(|D|+d\) sites. The set U reached from \(D-S\) after deleting S has
\[
               \partial U\cup(D-U)\subseteq S,\qquad f(U)\ge |D|.
\]
Hence \(U\subseteq R\). After deleting \(D\cup\partial R\), no path to A can enter R and its remaining portion must still hit the at most d sites of \(S-(\partial U\cup(D-U))\) if it starts on T. Use the one common deletion \(D\cup\partial R\) and the sites of the selected \((d+1)\)-family as H. This proves the bound on H and gives rank at most d for every surviving candidate. If \(k_{d+1}=0\), simply use the empty H.

## 2. The target-side regions

From a maximum \(k_d\) family discard every target whose cycle or any of whose assigned paths meets H, losing at most \(2|H|\) by the two disjointness counts. Every remaining target has rank exactly d. Trim each assigned path from A at its first target hit, after trimming from its original target end at the first A visit. The trimmed links have no other A or own-target sites. Every old intersection of this target with A now occurs as a trivial link. Otherwise the unused common vertex could be added as another link to that target considered alone.

If a link of target i touches a different remaining target j, put a directed conflict from i to j. The global link disjointness gives indegree at most K. Thus every induced conflict graph has a vertex of degree at most \(2K\), giving an independent subfamily of the size in (1) by greedy coloring. Now links of each target avoid all the other retained targets.

In \(G-X-H\) take a minimum separator \(R_i\) of \(V(T_i)\) from \(A-H\), allowing terminal vertices in the separator. It has exactly d sites, one on each own link. Thus these separator sets are disjoint across i. Let \(U_i\) be the union of the components after also deleting \(R_i\) that meet \(T_i-R_i\). Then \(U_i\) misses \(A-H\), all other retained links, their separator sites and their cycles. In fact each other link avoids \(R_i\) and reaches A. Every other cycle avoids \(R_i\) and meets its own links. Also \(U_i\) and \(U_j\) are disjoint. Otherwise a path within \(U_j\) from a common site to \(T_j\) would miss \(R_i\), contradicting this exclusion.

Let \(F_i\) be induced by \(U_i\cup R_i\). It contains all of \(T_i\), and is connected. Each \(R_i\) site reaches the cycle along its own inward link portion. Every \(U_i\) site has its full star counting the labels \(X\cup H\). The d outward link portions to A touch \(F_i\) only at their own \(R_i\) sites. They miss all other \(F_j\). This works even if a cycle site itself serves as a separator vertex. The only possible A sites in \(F_i\) lie in \(R_i\) and are among its own d designated tips.

## 3. Physical activation

Enter \(F_i\) on the link of the preferred tip and proceed to the first visit x of the block D containing \(T_i\). The inward link reaches \(T_i\), hence D. As in [preferred exit](preferred_exit.md#1-a-cyclic-component-or-a-repeated-preferred-label), some bivalent y of D different from x gives a unit or two-unit change from x. The same pair has a passage of length at least \(|T_i|/2\) by disjoint approaches to \(T_i\).

If \(y\in R_i\), continue on its own outward link. Otherwise y is full in G. Its missing D incidence either goes directly to \(X\cup H\) or into a component hanging from D in \(F_i\) at y. That component has an \(R_i\) site or an edge to \(X\cup H\). Without either, restoring y and possibly pruning a leaf contradicts the one-defect minimum. Go to the first such site or label, and at an \(R_i\) site continue outward to A. The new continuation cannot reenter the original approach or use its own \(R_i\) site since the joint of entry to D was x. All these choices in different regions are private outside the label set. The block path itself can meet other A tips of this target only where those tips are physically on the block.

Consequently, if one needs the **whole** bank as private returns and arms on an available source, it suffices to reserve at most \(d-1\) additional source holes per selected target, or \(d-2\) when the chosen destination is also in A. Only unused designated tips of this same target are reserved. There is no charge for other sites of its cycle. In particular when \(d=1\) no holes occur, and when \(d=2\) a true return rather than an arm also needs none. Source sites in H are already removed from available turns. A fixed label may remain a high-degree receiver, not a free additional point on an original source.

## 4. Fixed-rank consequence

If \(|X|\) and the number of low-excess source paths are both at most \(m^{1-\epsilon}\), the circumference is polynomially bounded in their combined length m including source cycles, and the target band is the polylogarithmic one of [incidence width](incidence_width.md#4-near-linear-packing-and-access-at-polylogarithmic-lengths), then \(k_1\ge m/\log^{O(1)}m\). Equally one can use the short members and the hypotheses of [the global optimum](short_optimum.md) when they give that first count.

For any fixed integer \(D\ge2\) and any multiplicity threshold b bounded by a fixed power of \(\log(2m)\), either \(k_D\ge m/\log^{O_D(1)}m\), or there is some \(1\le d<D\) at which
\[
                   k_d\ge 100b(2K+1)(h_d+1),
                   \qquad k_d\ge m/\log^{O_D(1)}m .
\]
Indeed otherwise the lower bound propagates at a fixed polynomial-in-log loss at each of finitely many stages. At such a d use (1). Discard arms to labels receiving fewer than b choices after fixing one activation per region, at cost at most \(b(|X|+h_d)\). This leaves near-linear many simultaneous records, all of them returns or arms to sites used at least b times. The exponents also depend on the fixed source and scale parameters.

In the high-rank alternative, thin the \(k_D\) family by \(2K+1\) as above. One may keep at least D different actual access contacts per target with every original source intersection included. If there are more than D old contacts use just all of them as trivial links. Otherwise trim the links as above and replace or add the unused common sites as trivial links. The additional sites cause no conflict after the thinning. In their cyclic order choose alternating adjacent pairs on each target, omitting one contact if needed. Averaging over rotations gives disjoint chosen arcs covering at least a third of the target perimeter. They lift to simultaneous source-to-source passages with no other source sites. This permits a passage that is already an edge of the source. No unit change is asserted on these particular arcs. These statements give a structural alternative, without assuming a rank drop or a supply of extra disjoint exits from an arbitrary cyclic component.

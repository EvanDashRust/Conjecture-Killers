# A linear budget in the actual packing number

This strengthens [Vivian 875](https://github.com/EvanDashRust/Conjecture-Killers/blob/19200f7687430483250fc678bab129c6d2ac3cde/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-875.md). The packing number q can grow arbitrarily, including faster than any power of the minimum passage price. We use q only for packing in this note. There is no uniformity assertion in the fixed ratio threshold R.

## 1. The statement and its limits

Let U be a connected ordinary open region with all actual incidences to at least two true labels L in the 2-connected minimum H. The test including L must be strictly below N. Its open sites are full except possibly the one original defect. Use no edges between labels. All proper paths have different labels as ends and nonempty open part in U. Write D for their least price. For every two distinct old labels require an actual exterior interval with signed excess at least \(-F\). Its open part must miss U and it may meet other labels. There is no need for simultaneous old banks. A single short exterior of price h at each pair suffices with \(F=h\).

Let q be the maximum number of proper paths with vertex-disjoint **ordinary** parts, allowing all endpoint repetitions. There exists a set \(S\subset U\) with \(t=|S|\le2q\) meeting every proper path. In particular each component C of \(U-S\) sees at most one true old label x. Retain its true contacts in S and its old label if present.

Under the signed inputs of §4, for every fixed R there are \(c_R>0,\ D_R,\ B_R<\infty\) such that when \(D\ge D_R,\ F\le c_R D\),
\[
 \boxed{\begin{gathered}
   \text{except at most }B_R q\text{ old labels }x,\text{ every child C seeing x satisfies}\\
       \min_{h\in S\cap N(C)}d^C_{xh}\ge D/2,\qquad
       p^C_{uv}>R d^C_{uv}\quad\text{at some pair of different actual contacts.}
 \end{gathered}}                                                     \tag{1}
\]
Here and below the exterior neighborhood \(N(C)\) is taken in H. Such x have no direct edge to S and have at least one child. Each child has at most \(2q+1\) true contacts and strictly smaller **open** order. No high-degree incidence is lost at an open site. The price ratio may occur between two hubs in S, with a small minimum. A separate conclusion in §6 gives a common-scale statement specifically between x and the hubs.

For \(q=o(|L|)\), (1) forces a disjoint collection of at least \((1-o(1))|L|\) high-ratio children at each fixed R. The alternative to that conclusion is a packing of order \(\Omega_R(|L|)\), without a logarithmic loss. Neither a packing nor one child has been converted to an order ceiling.

## 2. Two finite improvements

**An ordinary transversal.** This is also the construction in [Vivian 876](https://github.com/EvanDashRust/Conjecture-Killers/blob/6301eaffdc451074de7015dac760f024e6e70bd8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-876.md) for the singleton partition. Use [Mader's disjoint S-paths theorem, Schrijver, Theorem 3](https://homepages.cwi.nl/~lex/files/mader_gallai_tutteb.pdf#page=3). Replace each incidence by a separate leaf at its ordinary foot and put the leaves in groups by old label. This is just a packing argument, with no degree test on the transformation. Paths between different groups correspond exactly to the proper paths in question. Ordinary vertices must be distinct across the packing, and disjoint open parts cannot share a leaf. This handles even two incidences of the same foot.

The minimum certificate has a vertex set \(U_0\) and remaining parts with boundary sets \(B_i\), counting the designated leaves and vertices adjacent outside their part off \(U_0\). Its value
\[
                         |U_0|+\sum_i\lfloor |B_i|/2\rfloor=q
\]
has the property that a group path missing \(U_0\) meets two distinct boundary sites in a single part. Take \(U_0\) and all but one member of every nonempty \(B_i\). Its order is at most \(2q\). Replace any selected leaf by its ordinary foot to obtain S. No instructions on the size of a lost neighborhood are implicit here.

**A forest, including both kinds of turns.** From disjoint children choose at most one interval each. Require nonnegative excess at an S,S pair, or excess at least \(F/2\) at an x,S pair. Then **at most t children** can be chosen. Project the S,S intervals to edges on S. For an x,S interval use an edge from one additional formal site to that S site, using the same formal site for every old label. The resulting multigraph is a forest. A circuit avoiding the extra site, including a parallel pair, lifts directly by independent paths to a simple cycle whose price interval reaches at least twice its bottom. A circuit using it uses exactly two x,S offers. With the same old label the two ends already meet. With different labels close by **one** bank at the indicated pair. Its open part is outside U, its fixed or varying choices independent of every used child. There are no other old visits on the circuit. This gives a simple cycle of nonnegative total interval excess, again impossible. In particular no extra old-label identification has been used as a physical price.

For each x put \(l_x\) equal to its least price to S through ordinary sites off S, allowing direct incidences. If \(l_x<D/2\), assign x to the reached site. Two different such labels cannot receive the same assignment. Their approaches have disjoint open parts since no child sees both, contradicting D by concatenation. There are therefore at most t such old labels. Omit them and the at most one child with the original open defect for the rest of the argument.

## 3. A center selected by the number of hub incidences

Fix a remaining child C with old label x. Suppose all its actual pairs have \(p^C_{ij}\le R d^C_{ij}\) for fixed \(R\ge1\). This passes to every restriction at the contacts still used. Every proper x-to-hub price is at least \(D/2\). The first reduction below uses a count of **edges** to S, not distinct names.

If there are at most two such edges the child has at most three labels, including x. Reserve it for the bounded-name test of §4. Otherwise root the ordinary block-site tree of C at any ordinary vertex and mark each ordinary site by its number of incidences to S. Choose a deepest node whose descendant subtree including itself contains at least **three** such incidences.

* At a vertex center v retain its subtree. Its branches are the individual child block subtrees with v restored as the attachment but with no label incidences at v in that branch. Treat every direct v-label edge separately.
* At a block center B retain its subtree and restore its parent vertex as a gate, with no label edges at that gate. The branches are the child vertex subtrees, including their joints on the block. For a bridge use precisely the same convention.

The retained connected region has at most one ordinary site losing any star. It has at least three actual S incidences, and each branch has at most two. A branch by itself has at most one ordinary lost site, its joint. If any branch sees both x and a hub, use that branch in the bounded-name test of §4. Otherwise each branch sees only x (possibly many times), only hubs (at most two incidences), or no label. In particular one can keep any one hub arm **inside a branch** while dropping the other hub incidences there at the cost of at most one ordinary site. No such deletion is required on an x-only arm.

Use all retained incidences in the region centered at v or B. At least two names remain. Indeed with just one, that label has degree at least three. The gate is the only possible low site. Prune it if a leaf to get a forbidden strict comparison. In a one-site retained region the three edges already have three different ends. Put P equal to its greatest proper price. Write c for zero at a vertex, two at a bridge, otherwise the circumference of B.

There are three cases, with a sufficiently large **fixed** A to be chosen in §4.

1. \(P>A(c+1)\). Take a passage attaining P. For ends in distinct branches retain their full arms with just their indicated labels. Between distinct projections retain a shortest center link of length at most c. For coincident projections the link is trivial. For ends inside one branch retain that branch alone. In the latter case both names are hubs, with at most two incidences to keep. A same-branch passage cannot leave and come back through its sole joint. The selected two-terminal graph in all cases has at most \(c+7\) low sites, counting both terminals and the entire link. Every terminal path in it is a proper route of the original child of cost in \([P/R,P]\). The lower bound follows since the pair could attain P, **before** shortening the center link. The chosen arms and link give a connected test.
2. \(P\le A(c+1)\) and c at most a fixed \(c_0\). For sufficiently large D this retained region cannot contain x, since every x-to-hub price is large. Fold **all** its remaining label incidences onto one vertex. If no new power link between different hubs occurs, there is no duplicate and no dyadic cycle, and the new site has degree at least three. As above the one possible gate loss is allowed. This contradicts strict comparison. Thus the region pays a genuine S,S power link of price at most \(A(c_0+1)\), including two for a duplicate. Its open part is inside C.
3. \(P\le A(c+1),\ c>c_0\), with \(c_0>2\). Use the block projection classes of [M/shared_leviathan_blocks §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_blocks.md#1-labels-at-an-ordinary-block). Put together names having the same single projection and give each label with several projections a class of its own. There are at least two classes. A single class of two or more names would put all three S incidences in one child vertex subtree, impossible. For two different classes select different projections. Any passage in B between those projections extends using disjoint external arms. In particular the maximum is at least \(c/2\) by approaching a longest cycle in B. Therefore **all** interclass proper minima are at least \(c/(2R)\). On any bipartition respecting these classes and using both sides all transverse prices lie in
   \[
                              [c/(2R),\,2Ac].
   \]
   This test omitted no further incidence. Its label count can be arbitrarily large compared to c.

## 4. The guarded payments, with an unrestricted number of hubs

Use the connected signed input of [M/label_detour §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) with its guarded comparisons. Also use the single-test and **simultaneous** forms of [M/radial_cut_power §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#2-a-family-induction) with their prescribed-cut inputs. Denote the common smaller positive coefficient by \(\gamma\).

For a bounded-name test above take the minimum tree of proper minima. Its largest edge weight w is at least \(D/2\) because a tree edge meets x. A nontrivial split at threshold w has crossing minimum at least w. The upper bound on **all** proper prices is \(2Rw\) by the proper maximum triangle, since there are at most three names. The single-test estimate with tolerance \(\gamma/(8R)\) gives a crossing interval of excess at least \(\gamma w/2\) at large D.

In case 1 use the connected signed estimate at tolerance \(\gamma/(4R)\). The excess is at least
\[
                         \frac{3\gamma P}{4R}-C_R(c+8).
\]
Fix A large enough for this to be at least \(\gamma P/(2R)\). If the chosen pair uses x then \(P\ge D/2\). Thus these cases pay intervals of §2 provided \(F\le\gamma D/(4R)\), a convenient common restriction.

In case 3 use dyadic bins \(l\le c<2l\) at fixed R and A. Keep only tests failing to yield an interval at **some** crossing pair with excess at least \(\gamma/2\) times its actual proper minimum. If there are b such failures their union of labels has size at most \(t+b\), since each test uses at most one old label. All ordinary open sets are disjoint, with at most one lost site each, and all miss that entire union. Every individual test and their union are inside the original strict-order test. The simultaneous estimate at exponent one gives
\[
                         b\ll_{R,A} t\ln(2l)/l .                    \tag{2}
\]
Indeed otherwise along a sequence of failures with \(l\to\infty\),
\((t+2b)\ln(2l)=o(bl)\), and all transverse scales are between \(l/(2R)\) and \(4Al\). The family assertion forces all but \(o(b)\) of the failing tests to succeed. This proves the existence of uniform coefficients past a sufficiently large fixed \(c_0\), chosen **after** A. Summing (2) over the bins costs \(O_R(t)\). Every success is eligible for §2. At a transverse pair involving x the minimum is at least \(D/2\), even when \(c\ll D\). At a hub pair any positive excess suffices.

Finally case 2 has only \(O_R(1)\) power prices. At each price the true links projected on S are simple by doubling, dyadic-free by lifting and 2-degenerate by strict comparison. Thus they cost only \(O_R(t)\) children in all. Each child is charged at most once. The interval successes together cost at most t by §2. Since every noncheap old label has a child and different old labels belong to different children, these estimates prove (1).

## 5. Where a diverging ratio must occur

The argument actually works with the weaker assumption \(p_{ij}\le R d_{ij}+B\) for any **fixed** B, either by increasing R since \(d_{ij}\ge2\), or absorbing B above a fixed starting scale. In particular one may require the expensive actual pair to have maximum above any separately fixed cutoff by first increasing R. No part of the proof implies \(p_{xh}/d_{xh}>R\) at a prescribed x,h. Many alternative hub-to-hub passages can coexist behind a single old name.

The test is one of true physical components at their own order and their own losses. The projection to one additional formal site in §2 works only for a **single circuit** involving at most two transverse offers. Attempting to realize many circuits with one common choice of bank would be unjustified.

## 6. Transverse entrance control with no arity charge

There is a second assertion. Outside at most \(4q+o(q)+1\) old labels, in every child at that label x, **one actual incidence** has maximum price greater than \(R D_C\) with every opposite-color exit. Here \(D_C\ge D/2\) is the least x-to-hub price in C, and the two colors are x versus all S contacts of that child. The hard incidence may be on either side. The little-o is as D increases with R fixed and \(F\le c_R D\). There is no power condition relating q and D.

Indeed, on the failures after discarding the cheap labels, use [EntranceDetour §§1–4](EntranceDetour.md) at scale \(R D_C\). The resulting subtest has transverse minimum at least \(D_C\), maximum at most \(13R D_C+2\), at most three ordinary losses and at least one partnership. It keeps x and real hubs. Apply the same simultaneous argument as (2) to dyadic \(D_C\) bins above \(D/2\). In all but \(O_R(t\log(2D)/D)\) of these tests together, an interval of excess at least \(\gamma D/4\) occurs between x and a hub. Their number is at most t by the forest. In fact when counting only these transverse offers at most one per hub is possible. This gives the assertion using \(t\le2q\). The extra one allows omission of the possible original defect child.

The shared-hub conclusion applies to [V874's literal hub](https://github.com/EvanDashRust/Conjecture-Killers/blob/92b4ddf45e422e8c25a482faec967d4427262635/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-874.md) with \(t=1\) and no hub-to-hub option. There every noncheap arm is a true two-contact component. In general one cannot combine the individual ratio of (1) and the entrance of this section as though they referred to the same pair.

## 7. A reusable count of branches

The purely hub-labelled version of §§3–4 will be useful on a different tree. Let there be a common set S and a disjoint family of full rooted regions off S with at least three actual incidences to S each. Allow only a single ordinary boundary site losing stars per region and no other low site. Assume strict order, all true proper pairs moderate at fixed R, and order at most \(2N\) for their common host. Then there are \(O_R(|S|)\) such regions.

To see the detail about losses, root each block-site tree **at its one exceptional site**. Descend by the same three-incidence rule with no x. If a selected center is below the root, only its restored gate can inherit that original loss, since the root is absent or is that gate. The one-color fold and the three other cases apply unchanged. Every positive offer is now on S alone, and hence the offers form a forest without any bank. The dyadic projections at bounded prices use the hereditary linear edge bound if their order is not strict. The same argument works if initial exceptional sites are shared between rooted regions after separating into sublists with disjoint ordinary vertices. Without disjointness one needs, in addition, controlled visits at the shared sites.

This argument does not need a geodesic order on S, and it counts the physical supports even when a single name occurs in many of them.

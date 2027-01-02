# A complete charge for a block with arbitrary single-label attachments

2 January 2027 UTC. This uses [the mixed-center reduction](leviathan_mixed_block.md), [the two-arm test](leviathan_pair_detour.md#2-keep-just-two-true-arms-and-a-shortest-center-connection), and [the block projection classes](shared_leviathan_blocks.md). The exterior used is a **true geodesic in the receiver**. There may be arbitrarily many labels and arbitrary, unrelated arm lengths at one center.

## 1. Result

Take the actual shortest s,t path Q of length d in a dyadic-free receiver. Use disjoint open owners Z off Q, each connected, with all its retained incidences to its actual labels on Q, at least two different labels, and with order strictly below N including those labels. Assume each has at most \(z_0\) open sites below degree three counting the incidences, with \(z_0\) fixed. Use all the guarded inputs of [the separated-class estimate](radial_label_clusters.md#1-statement) and [the connected signed bound](label_detour.md#1-statement-and-price-input). The common graph containing the owners and Q is physical and dyadic-free. The price of any proper passage between different labels of one owner is at least their Q separation.

Fix R. Assume each owner's proper extrema obey \(p_{xy}\le R d_{xy}\) for **each** pair of different labels, with no comparison imposed between different pairs. Call P its all-pair maximum and k its number of different labels. Suppose one block B of the ordinary Z, or one vertex as B, has the following property.
\[
                    \text{Every component of }Z-V(B)
                              \text{ sees at most one true label.}          \tag{1}
\]
A bridge is allowed as a block. Include B with all its sites. Its size and degrees can be unbounded.

Then for every disjoint family of genuine simple paths, or one simple cycle, **all** its proper excursions in these owners have total price
\[
                              \boxed{O_{R,z_0}(d).}                         \tag{2}
\]
Furthermore for any growing cutoff K, with no specified relation to d,
\[
                     \boxed{\displaystyle
                               \sum_{Z:\ P\ge K} k=o_{R,z_0}(d).}          \tag{3}
\]
Here d grows and the other fixed hypotheses stay the same. In particular the pure exposed sites of [Vivian 859](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-859.md) can exclude **every** incident owner meeting (1) at bounded same-pair ratio, without an arity cap. This applies even to long-span owners.

## 2. One center with its full arms

Use c for the circumference of B, taking \(c=2\) for a bridge and \(c=0\) for a single vertex. Its diameter is at most c. An arm at a label x is either a direct incidence into B or a whole component off B seeing x, with its edges to x and to its unique joint on B. Its terminal at B is its projection. Denote the minimum and maximum arm prices by a and p, and \(a_x\) the smallest arm minimum among all arms of x.

By (1) different labels have disjoint open arms. Any arm price at x can be followed by a shortest B link and any arm price at a different y, including a trivial link at a common projection. This is a simple proper passage. In particular for different labels
\[
           d_{xy}\le a_x+a_y+c,\qquad
                    p\le p_{xy}\le R(a_x+a_y+c)                         \tag{4}
\]
for **any** arm of x, however it was chosen. The spine positions of these two labels differ by at most \(d_{xy}\).

At a single arm the only possibly low sites are its two ends and original open losses. For a connected test with minimum l, maximum u and z low sites the signed input supplies interval excess at least
\[
                        \gamma l-\nu u-C_\nu(1+z)
\]
at any fixed positive \(\nu\). Our chosen arm tests are physical subgraphs of their original strict tests.

Every proper passage has to reach B. Its initial and final arms are determined by their actual incidences and their projections. A passage cannot leave B into a further hanging part and then return because such a part has only one joint. Thus the counting by singleton-projection classes of [the block comparison](shared_leviathan_blocks.md#2-completely-2-connected-open-owners) applies to any list of disjoint excursions in a given set of arms. Each class is either all labels using only one common projection, or just one label which has several projections. Each class pays at most two endpoints of the disjoint excursions. A fixed arm support is used at most once, since it requires its actual joint. Across all owners there are at most \(2(d+1)\) endpoints.

## 3. Large prices at few or many projection classes

There is a fixed \(\delta_0>0\) such that at any sufficiently large K
\[
              \sum_{P\ge K,\ c\le\delta_0 P} P\ll_R d .        \tag{5}
\]
Constants may depend also on \(z_0\) and the stated inputs. Choose actual labels x,y attaining P in one such owner, hence \(d_{xy}\ge P/R\). Keep any one whole arm at each end and a shortest link in B between their projections. The order is strict and every x,y path in this small test is a proper one of the original owner. Its maximum is at most P, minimum at least \(P/R\), and its low count at most \(z_0+c+4\) since only the link and the two terminals need adding as possible losses. The signed input at \(\nu=\gamma/(4R)\) gives a genuine interval at this pair of excess at least \(\gamma P/(2R)\) by choosing \(\delta_0\) sufficiently small and then K large.

Use one such interval per owner. In a graph on Q add a single edge per interval with weight its signed excess. Give Q edges weight minus one. Any simple circuit of nonnegative value lifts to a forbidden simple cycle using the actual independent choices on the visited edges. The open owners are disjoint and none of their variable paths visits Q except at its designated ends. A repeated pair gives an actual cycle too, since an owner traversal has nonempty open part. Every added edge is cyclic in this multigraph. Taking a uniform binary even set, decomposing it into simple circuits for the charge and noting that each cyclic edge is selected with probability one half gives (5). No simultaneous realization of different circuits is required.

For each fixed \(0<\delta\le\delta_0\) use the projection classes of §2 on the original owner, and let m count those classes. At \(c>\delta P\) and growing P the center is a nonbridge block. When \(m\ge2\), (4) of [the block comparison](shared_leviathan_blocks.md#3-a-large-block-with-arbitrary-attached-branches) gives
\[
                  \sum_{P\ge K,\ c>\delta P,\ m\ge2} mP
                                                  \ll_{R,\delta} d .       \tag{6}
\]
In fact \(k\le P+1\) by geodesicity of Q and so the polynomial label allowance holds uniformly at this scale. Two different classes have a choice of different projections, hence maximum at least \(c/2\) and minimum at least \(c/(2R)\) by the longest-cycle link in B. The bound on all proper prices is P itself.

At \(m=1\), any two labels can be tested with just their two arms at their common projection, without paying a B link. Use x,y attaining P and the proof of (5) to pay P. In particular we have
\[
                   \sum_{P\ge K} P\ll_R d                       \tag{7}
\]
for a fixed sufficiently large K after choosing a fixed \(\delta=\delta_0\). All these estimates apply unchanged on sublists.

## 4. The vanishing number of contacts at growing price

Fix a small positive \(\delta\le\delta_0\). For owners with \(c\le\delta P\) put \(\tau=\sqrt\delta\). The labels with \(a_x\le\tau P\) all lie within a single Q interval of length at most \((2\tau+\delta)P\), by (4). For every other label keep one arm attaining \(a_x\). It has maximum at most P and minimum at least \(\tau P\). By the connected signed estimate at tolerance \(\gamma\tau/4\) it has an interval of excess at least \(\gamma\tau P/2\) for large P, uniformly at fixed \(\tau\). For any two different such labels the arms and a shortest B link thus give an interval of excess at least \((\gamma\tau-\delta)P\), which exceeds \(\gamma\tau P/2\) by decreasing \(\delta\) first. Their Q separation must therefore be greater than \(\gamma\tau P/2\) by actual closure. All the labels are in a Q interval of length P, so there are \(O_R(1/\tau)\) such labels in this owner. By (5) for any growing K,
\[
                 \sum_{P\ge K,\ c\le\delta P} k
                       \ll_R (\sqrt\delta+1/(K\sqrt\delta))d .             \tag{8}
\]
The constant here is independent of \(\delta\).

On \(c>\delta P\), use a separate small parameter \(\xi>0\) and repeat the same count **inside each singleton-projection class** with zero joining cost. There are at most \(2\xi P+1\) labels with \(a_x\le\xi P\) in that class and \(O_R(1/\xi)\) others. A single label with several projections contributes one. Thus
\[
                  k\ll_R m(\xi P+1/\xi).
\]
Apply (6) and its single-class case to get a summed bound \(O_{R,\delta}((\xi+1/(K\xi))d)\) in this part. Given an arbitrary fixed target fraction choose \(\delta\) small in (8), then \(\xi\) sufficiently small for this last bound, then take K large. This proves (3).

## 5. Long arms with different prices

We now prove (2) without restricting the relative sizes of the arm minima. Owners of bounded P are paid by the number of actual excursion endpoints on Q. On the remaining owners, choose \(x_0\) of smallest \(a_x\). Charge every excursion with one end \(x_0\) at cost P, at most twice per owner by (7).

Fix a sufficiently large absolute-in-R constant A, specified below. Call an arm large when \(a\ge A(c+1)\). Select all large arms at labels other than \(x_0\). Also select the large arms at \(x_0\) whenever a second label has a nonlarge arm. Every selected large arm satisfies \(p\le3R a\) by (4), using \(x_0\) as the other end in the first case and the second label in the other case. At \(\nu=\gamma/(12R)\) the signed estimate therefore gives each an actual interval of excess at least \(\gamma a/2\) by choosing A sufficiently large. Require also \(A>8/\gamma\).

The **sum of a over all selected large arms** is \(O_R(d)\). On Q use one new node per owner center and one edge per selected arm to that node from its true label. Give the arm edge value \(\gamma a/4\), and each Q edge value minus one. On a simple circuit a visited center requests just two arms. Join their actual projections by a shortest path inside B of length at most c, including a trivial link if equal. The unused interval excesses pay for that price. All constituent arms have private open parts, even for two arms of one repeated label. A pair of them at that same label uses their genuine two-arm turn and one link. No direct unit is counted among large arms. Thus every simple circuit has negative value by lifting it to genuine price choices and dyadic avoidance. All the edges at an owner with at least two selected arms are cyclic, by connectivity of Q. Uniform even-set averaging bounds their total weight by d, as before. An owner with a single selected arm can pay its a by P in (7). This proves the sum bound.

Of the excursions still under test, charge each using at least one large arm to the endpoint arm of larger minimum. It is selected since neither end is \(x_0\). The whole excursion price is at most \(R(2a+c)\) by the first inequality of (4) and the pair hypothesis. An arm is used at most once. Thus their entire price is \(O_R(d)\).

## 6. Restore the smaller arms without discarding the center

It remains to count excursions using two nonlarge arms, with neither endpoint \(x_0\). Keep just owners with such a use. In each keep the entire B and all nonlarge arms at every label, dropping unused labels. There are at least two surviving labels, and thus **all** omitted large arms were selected by §5, including any at \(x_0\). Let e count the omitted large arms here. Then
\[
                               \sum e(c+1)\ll_R d .              \tag{9}
\]
The open low count of the new test is at most \(2z_0+e\). Indeed an omitted large arm removes incidences only at its joint on B. A component off B with no true label must contain a loss away from that joint, by restoring it and pruning a leaf there if necessary, using strict order. These label-free missing components therefore cost at most \(z_0\) other sites. Neither the retained ordinary interiors nor the retained incidences near their true labels require any extra charges.

Every genuine excursion still being counted remains a proper path of this test. It used just its two arms and a middle path in B by (1). Its price is at most \(R(2A(c+1)+c)\) by (4), and the total number of retained labels is at most \(2A(c+1)+c+1\) by the same comparison and Q geodesicity. When c is bounded the price count follows just from the \(2(d+1)\) endpoint budget. Suppose c large so B is nonbridge.

If \(e\ge\alpha c\) for a sufficiently small **fixed** \(\alpha>0\), even the product of this last label bound and price bound is \(O_{R,\alpha}(e c)\) per owner, paid by (9). Otherwise take the projection classes in the new test. With one class at most one excursion can use its unique common projection, paid by P in (7). With two or more classes, cross-class minima are at least \(c/(2R)\) as before. All maxima are \(O_R(c)\), the number of labels is \(O_R(c)\), and there are at most \(2z_0+\alpha c\) open losses. Thus [the separated-class estimate](radial_label_clusters.md#1-statement) applies on the sublist with sufficiently large c, choosing \(\alpha\) small in terms of its fixed ratio and then c large. It gives \(O_R(d)\) for the sum of c times the number of classes. Each class pays at most two endpoints, proving (2).

The theorem concerns one selected center per owner. At a deepest mixed center all its off-center branches see at most one label, so the result can be applied to disjoint tests produced by [the mixed-node selection](leviathan_mixed_block.md#2-a-deepest-node-seeing-two-classes) with \(z_0\) increased by one. It does not alone bound the number of overlapping selections needed to cover an owner with many such centers.

[Finite checks](shared_leviathan_check.py) and [receipt](shared_leviathan_check.txt) cover 1,157 block splits, 3,918 attachments at true labels, 1,050 matching extensions, 320 weighted-tree sums and 61,746 rounded-cut paths. They test finite geometric interfaces separately from the price inputs.

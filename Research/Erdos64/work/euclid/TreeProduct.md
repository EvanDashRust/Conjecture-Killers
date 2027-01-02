# A Cartesian product at a real cut of a short tree

2 January 2027 UTC. This supplies a way to **choose a common actual pair for two price bands**. Both sides may have many labels. Only one side must avoid intermediate visits to the original labels. The second is allowed to use them on its outside tails. No ambient estimate is needed after deleting the labels.

## 1. Physical model and a small tree

Let X be a finite simple connected graph with the geodesic property at T. Let U,V be two different connected components off a set of labels L, \(|L|=t\ge2\), each having precisely L as its actual exterior. All edges touching U or V are available. Other components off L, and edges entirely between labels, are allowed. Write \(M_U,M_V\) for the maximum proper prices in the respective openings. Use simple paths with two distinct label ends, nonempty ordinary interior and no other label. The exterior of either component connects L by way of the other.

There is a physical tree K using only edges meeting V, spanning L, with
\[
                         s=|E(K)|\le 100T(t-1).
\]
Indeed take a spanning tree in the short-price graph of V from [CutActivation §1](CutActivation.md#1-the-first-transverse-price-needs-only-a-linear-metric-bound). Take the union of one real path for each of its edges. These witnesses need not be disjoint. Take a spanning tree of their union and prune every leaf outside L. The edge count cannot increase. Every K edge now separates L into two nonempty classes. One can instead start with any tree in this physical graph with these properties, for example a smallest one.

## 2. Exact product

Take **any** connected component W of \(V-V(K)\) with at least two contacts. Its true contacts \(L_W\) are all in K. Use any K edge e splitting \(L_W\) into two nonempty parts. Name the two components of \(K-e\) first and second, inducing cuts on both L and \(L_W\). Let \(\mathcal P,\mathcal Q\) be the sets of U and W proper paths, respectively, across the indicated cuts, oriented first to second. For \(P_{xy}\in\mathcal P\) and \(Q_{ab}\in\mathcal Q\) the price
\[
                 |P_{xy}|+|Q_{ab}|+d_K(x,a)+d_K(y,b)           \tag{1}
\]
is a genuine simple cycle price in X. Here path bars denote edge lengths. This holds on the **entire Cartesian product**, including all private options. The two K distances represent disjoint paths of total cost at most \(s-1\).

Indeed the two tails lie in different components of \(K-e\) and meet neither open passage. A zero-length tail just identifies the corresponding endpoints. Both passages have nonempty interiors in different components off K. No vertex occurs twice on the cycle other than the closing occurrence. For any fixed \(P_{xy}\), all the Q choices now give genuine opposite paths between **those same** x and y. Those paths use only V and L. They can visit further members of L. These members are absent from the open part of P. Requiring both paths to have no further L visit would need another argument. The shift in (1) is not usually constant when either pair varies.

In a dyadic-free X, therefore, one may apply the exact exterior marking test at these contacts. For example fix one U choice at x,y and let a W pair \(a,b\) across the split have a genuine interval \([l,u]\). Then the U price is excluded from every
\[
       [2^j-u-d_K(x,a)-d_K(y,b),\
                       2^j-l-d_K(x,a)-d_K(y,b)],\qquad j\ge2.
\]
It is the same x,y in each test of this price. If U and W each have an interval on their chosen pair, use the full Minkowski sum with the one corresponding shift.

## 3. Where to cut

There is a choice with W transverse maximum at least
\[
                                 (M_V-s)/s                      \tag{2}
\]
when \(M_V>s\). Take an actual maximum V passage and split at every K visit. There are at most s intervals between successive visits since no site repeats and both ends are in K. The single steps between K sites, whether in K or chords, cost at most s in total. A largest remaining part is a proper passage in one W, with **different** contacts a,b in K and at least the stated price. Cut at any edge of the K route from a to b. This proves (2). For the same cut the U transverse maximum is at least \(M_U/2\) by the first interior hit trick in [LogMesh §8](LogMesh.md#8-a-common-test-at-many-scales). This procedure only uses the passage of price \(M_V\) to choose W and e. It does not superimpose the remaining fragments on the product.

More precisely one may use the maximum \(M_*\) of a **single actual excursion** in V off K. If it is large the factor s in the sufficient bound (2) is unnecessary. One may also fix a cut in advance if there is already a large excursion crossing it. Every component off K has full incidences at the open sites. In a 2-connected X each such component has at least two contacts.

## 4. Two independent powers of precision

First consider an arbitrary X as in §1. Put \(C=10^{12}\). Choose the W and edge of §3 and targets
\[
      (4C)^5T^2\le D_U\le M_U/2,\qquad
      (4C)^5T^2\le D_W\le M_*,
\]
where e is chosen on the path between the ends of a maximum off-tree excursion. For the specified split, [PowerMesh §7](PowerMesh.md#7-consequences-in-a-real-bank) gives a genuine cycle of price in
\[
 [D_U+D_W-2CT^{2/5}(D_U^{4/5}+D_W^{4/5}),\ D_U+D_W+s-1].
\]
In fact the two separate terms can be chosen throughout those eligible scales with the exact pairing rule (1). This is a metric statement. No dyadic exclusion is required for it.

Now suppose \(D_U,D_W\to\infty\), \(s=o(\min(D_U,D_W))\), \(D_U\le M_U/2,\ D_W\le M_*\), and use the guarded activation inputs of [CutActivation §§2–4](CutActivation.md) for both tests at these scales. The hypotheses include the corresponding subpower T and R and sublinear wave errors. Here \(t,|L_W|\le s+1\), so the label count is absorbed. For every fixed \(k\ge1,\ 0<\epsilon<1/2\) one simple cycle simultaneously contains

* a U passage with k independent unit changes, all choices in \([(1-\epsilon)D_U,D_U]\),
* an opposite x,y passage with k further independent unit changes, all choices in \([(1-\epsilon)D_W,D_W]\).

For the U cut use the band argument of CutActivation §4. For W use the same argument at the prescribed cut, whose own maximum is at least \(D_W\). Use tolerance \(\epsilon/4\) there with target \((1-\epsilon/2)D_W\) to allow for the two K tails, of total length \(o(D_W)\). Apply (1) after selecting the paths. The two open networks are in different components and miss K. The price list contains **all** \(2k+1\) consecutive integers beginning at the sum of the two chosen low prices including the K shift. Other choices of D can give different x,y. Even here a specified integer need not be in this list.

As one example of the order regime, take bounded original damage and the power-rank inputs for every fixed exponent. If \(t\le n^\alpha,\ M_U\ge n^{\alpha+\gamma},\ M_V\ge n^{2\alpha+\gamma}\) for fixed nonnegative \(\alpha\) and fixed positive \(\gamma\), one may take \(D_U=D_W=n^{\alpha+\gamma/2}\) for large n. Indeed \(s\le n^{\alpha+o(1)}\) by §1, and the guaranteed maximum in (2) suffices. This conditional example does not assert either maximum from a count of marked vertices.

## 5. Marker demand and limitations

In the common-boundary configuration of [Archimedes](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/SaturatedPairGeometry.md#2-two-true-shores-and-actual-choices), the theorem can also be used with markers individually. For any fixed K edge, every U marker whose through-site partition separates some pair across the cut has a U passage in the product. In fact every nontrivial such partition has that property, since the complete bipartite cut is connected. Similarly for W when its markers meet the through-site partition hypothesis. These statements do not require their marker passages to be in a prescribed price band. The quantitative two-band assertion of §4 does not preserve a prescribed list of markers.

For each fixed cut e and any chosen nonempty W family, suppose a markers in U have some eligible through passage. Assigning one per marker to its actual U endpoints gives a fixed pair serving at least \(a/(|L_1||L_2|)\) markers. All pair with **the entire** W family as in §2, even if different marker passages in W have different end labels. If just one U label lies on one side this costs only \(t-1\) possible U pairs. This bound may be much weaker for a balanced label cut and there is no guarantee of many W markers for a pendant cut. The argument gives no upper bound on Archimedes' congestion moment.

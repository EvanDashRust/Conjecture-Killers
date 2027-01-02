# Removing the number of contact classes in Leviathan

2 January 2027 UTC. This eliminates the unbounded-class alternative of [Vivian 860 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-860.md#4-no-fixed-number-of-genuinely-cheap-clusters-with-bounded-cross-ratios). We need the [prescribed-cut signed estimate](radial_cut_power.md#1-result) with its guarded inputs. The new reduction to a cut of bounded price ratio is a finite graph argument. The number of contact classes never enters the ratio. The remaining alternatives include one unbounded-ratio pair and a component of long coordinate span.

## 1. A general local claim

Take a connected open graph Z with all its specified incidences to actual exterior labels \(L\), each used. Retain only edges with an end in Z. In this simple dyadic-free graph require strict order below the numerical one-defect cutoff N, and count z sites of Z below degree three including their label incidences. Use proper paths between distinct labels with nonempty open part inside Z, with least and greatest lengths \(d_{xy},p_{xy}\) at each pair.

Partition L into at least two nonempty classes. Assume at fixed \(R\ge1\) that
\[
   p_{xy}\le a\quad\text{within a class},\qquad
                b\le d_{xy}\le p_{xy}\le R d_{xy}
                       \quad\text{between classes},\qquad
                         0\le a<b .                             \tag{1}
\]
There is a connected induced \(U\subseteq Z\), with at most **one** site losing any Z incidence, retaining every edge from U to its original labels, and a bipartition of those labels present at U, with both sides nonempty, such that every proper crossing of the two sides has price in
\[
                           [D,\,6R^2 D],\qquad D\ge b.           \tag{2}
\]

In particular for \(b\to\infty,\ z=o(b),\ |L|\le b^s\) for any fixed s, **some actual pair in different classes** has a full interval of proper prices with upper endpoint minus twice its lower endpoint at least \(\gamma b/2\), where \(\gamma>0\) is the absolute signed coefficient. This follows by the cut estimate on U with exponent \(1/(2+2s)\) and tolerance \(\gamma/(24R^2)\), since its open losses are at most \(z+1\). Its strict order follows by restriction. The pair and every path are genuine in Z. Consequently (1) is impossible if every pair of labels in different classes is connected off Z in the common dyadic-free host at cost at most \(\gamma b/4\). A closing path can visit other labels, since a proper passage has no internal label. This last comparison needs no numerical order guard on the exterior.

## 2. A deepest node seeing two classes

Use the incidence tree of the **ordinary graph Z alone**, with one node per vertex (including nonarticulations), one per block (bridges included), and an edge for membership. The singleton case gives one node. Root this tree arbitrarily. On each ordinary vertex node put all classes of its incident labels, allowing the same label at many nodes. Call a node mixed if the subtree rooted at it sees at least two classes. Choose a deepest mixed node. Let U consist of all ordinary sites in its subtree.

If the node is a vertex v, it is the only possible site of U with Z neighbors outside U. Use v as the center. Each component of \(U-v\) sees labels in at most one class. Indeed each is in a single child subtree. If the node is a block B, include also its parent vertex in U if present. In that case only this vertex can lose any Z incidence. Use B as the center. Every component off B is attached to just one vertex of B and sees labels of at most one class, again by the child-subtree choice. Restoring a parent vertex restores all its true label incidences as well. It does not restore any other ordinary branch there.

Both constructions give a connected induced ordinary set. Use all the original incidences of the remaining vertices to their labels. On the label set \(L'\) still present write \(d',p'\) for the new proper extrema. We retain at least two classes. Hypotheses (1) hold **unchanged** with these new extrema, since restriction can only increase minima and decrease maxima, and any two labels still give a proper path by connectedness.

Every actual incidence of a label in \(L'\) has a projection onto the center. For a neighbor already there use that site, and for a neighbor in a component off the center use its unique joint. A label is allowed many projections. Within the center, every two projection sites are connected. Any approach from a label to its projection, following just its chosen component until the joint, will be called an arm. It can consist of one edge.

## 3. The least threshold connecting the true labels

Let t be the least price threshold for which the graph of pairs with \(p'_{xy}\le t\) connects \(L'\). This is a finite number and \(t\ge b\) by (1). In particular every class present has an edge to another class at this threshold. Within U the proper maximum satisfies the [actual triangle bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-857.md). Indeed reach a proper path between two labels from a third label through U up to first hit, and take each continuation. Thus for **each** label x there is a label y in another class with \(p'_{xy}\le a+t\le2t\), going via the crossing edge of the class if necessary.

Every arm of x costs at most \(2t\). Close it toward the just-chosen y via the center and any one y arm. The open parts up to the center are separate because no component off the center meets two classes. At a common projection just concatenate there. Thus this is a true proper x,y path, regardless of the chosen incidence or multiplicity at x.

If all projections coincide, their diameter is zero. Otherwise there is **some edge of the connected threshold graph** with respective projections u and v different. Indeed if this fails, every edge forces both projection sets to be the same singleton, propagating throughout. Fix such an edge and the two corresponding arms. Even if the labels belong to the same class, different projections guarantee disjoint arm interiors off the center. Every simple u,v path inside the central block extends with those arms to a proper path. Thus every such u,v path has length at most t. For a nonbridge block, each site lies on one of these paths by the two-fan property. Hence every site is at distance at most t from u inside the block, and the block diameter is at most \(2t\). A bridge satisfies that bound directly. The argument bounds a **distance** between arbitrary projections. It does not assume a bound on every simple path in a 2-connected block from its circumference.

It follows for every pair in different classes that
\[
                        d'_{xy}\le 2t+2t+2t=6t ,
\]
by using any two arms and a shortest link in the center. Therefore \(p'_{xy}\le6Rt\) for such a pair. Split \(L'\) into any one connected component of the graph of pairs with \(p'_{xy}<t\) and all the others. This is a nontrivial split. No class has been divided since \(a<b\le t\). Each crossing pair has \(p'_{xy}\ge t\), hence \(d'_{xy}\ge\max(b,t/R)\). With D the least crossing price we have \(P_{\rm cut}\le6Rt\le6R^2D\). This proves (2).

## 4. Return to the short-span owner

Use [the protected contacts of Pass 860 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-860.md). The original high-price denominator R is an arbitrary fixed constant at least two. Keep the original bank, saturation procedure and price thresholds a,b of that pass, so \(Ra<b\).

On a surviving short-span owner Z let the classes be those of maximum at most a there. This is an equivalence relation by the maximum triangle inequality and the common price hole. There are at least two classes by the retained high cutoff. If every pair between different classes had \(p_{xy}\le R d_{xy}\), all its prices would be at least b. Indeed its maximum is at least b, so its minimum is above a and falls beyond the same gap. The hypotheses of (1) hold. The number of actual labels is at most \(L_{\rm span}+1\le b\), the open low count is at most one, and the spine supplies an exterior path of price at most \(L_{\rm span}\le\gamma b/100\) at every actual pair. Strict order holds by the genuine owner comparison. Section 1 now gives a forbidden cycle for sufficiently large b.

Thus at the fixed positive density of sites in that pass **every incident short-span owner** must have an actual pair of different classes with
\[
                         \boxed{p_{xy}>R\,d_{xy},\qquad p_{xy}\ge b.}
\]
There is no exception for arbitrarily many contact classes, or for a large ratio between unrelated maximum and minimum prices alone. R is fixed before the threshold, and the chosen pair can vary. This does not force \(d_{xy}\le a\), since the price ratio could diverge entirely above b. We have not ruled out a long-span owner or an owner with this same-pair defect.

## 5. Finite checks

The [mixed-node controls](leviathan_mixed_check.py) enumerate all proper prices on each original test and the chosen descendant, with the block tree rooted in turn at every node. They include multiple projections of one true label, common classes, and both types of center. [Receipt](leviathan_mixed_check.txt) covering 2,791 roots and 5,172 actual crossing pairs. This checks the finite reduction separately from the signed-price input.

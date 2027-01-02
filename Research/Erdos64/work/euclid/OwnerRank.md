# Independent cycle-space charges for a whole tree of high owners

2 January 2027 UTC. Use a single finite simple physical graph X and its binary cycle space. The construction combines the low-hull passage transfer with a rank count, in the spirit of [Mabel's frontier count](https://github.com/EvanDashRust/Conjecture-Killers/blob/d4afcbc8f3b136955d3666d575ef2952e6b52500/Research/Erdos64/work/mabel_ii/expansion/expander_front_rank.md). The new point is independent counting across nested removals, even when the same omitted ordinary incidence can affect many levels. There is no numerical minimum hypothesis in the rank inequality.

## 1. Setup and statement

An opening has ordinary sites U, two classes of labels, only edges touching U, and the actual proper crossings of [SharpHull](SharpHull.md). Start with a root opening in X. Require a genuine exterior connection for every pair of opposite root labels avoiding the open part. A whole exterior interval is more than enough. Let B be the set of root ordinary sites missing any X incidence in the test. The actual low site count is different. In particular a low vertex with its entire X star need not be in B.

Form a finite tree of openings by the following rule. At a parent select a nonempty family of proper crossings, and take the old labels and the ordinary sites on these crossings as a retained set F. The main application takes **all** low crossings. Use different actual components Z outside F for the children. A child keeps the component and **every current incidence** into F. Categorize the adjacent labels as follows.

* Each fresh ordinary contact of F is its own category.
* Old contacts of one old color together give one category if present, and similarly for the other old color.

Use only children with at least two categories. Color the old contacts by their old colors and give the fresh contacts any colors yielding a nonempty cut on both sides. Do not copy a component into multiple children with different color choices. A proper passage of Z between different categories has an extension to an actual parent crossing using two disjoint outside approaches in F. This is the two-tail argument of SharpHull §3. An arbitrary subfamily of defining witnesses suffices because each fresh site lies on one of them. Every actual child crossing is of this form.

Let \(D_Z\) be any positive lower bound on the price of **all** passages of Z between different categories. For example at a gap a,b one can use \(b-a\), by applying the two tails separately to each if F used all crossings through a and there were none strictly between a and b. For a child of the exact shifted-price window, use [WindowProduct](WindowProduct.md). Put \(z_Z=|B\cap Z|\). This count does not charge incidences to labels that are still present.

At Z make a simple graph on its parent-defined categories. At a leaf join every two that admit a proper passage. At an internal Z join two if there is such a passage using **no open site of its own selected children**. Let \(\rho_Z\) be the maximum number of edges of a forest in this graph. Thus \(\rho_Z\ge1\): at an internal Z one of the retained crossings at that step qualifies, and at a leaf Z with r categories we have exactly \(r-1\) by connectedness. No order of independent choice among the qualifying passages is needed.

Write \(\tau_s(X)\) for the codimension of the span of the simple cycles of length at most s in the entire binary cycle space, for \(s\ge0\). Then for every s,
\[
                \boxed{\sum_{Z:\ D_Z>(1+z_Z)s}\rho_Z
                                       \ \le\ \tau_s(X).}       \tag{1}
\]
The sum uses all nonroot nodes, counting a given occurrence once. For any basis of actual simple cycles \(\mathcal B\), and every real \(q>0\), this implies
\[
                  \sum_Z \rho_Z \left(\frac{D_Z}{1+z_Z}\right)^q
                                  \le \sum_{C\in\mathcal B}|C|^q.           \tag{2}
\]
This does not assert a uniform upper bound on the right side. Any use of an ambient analytic estimate must check its own domain.

## 2. One local parity measurement

At a fixed nonroot Z and category c measure the parity of the edges from Z to the actual members of c in its test. This is one binary linear functional on the edges of X. If \(B\cap Z=\varnothing\) every simple cycle of length below \(D_Z\) has all these coordinates zero. A run inside Z with its boundary edges cannot go from one category to another that cheaply. Runs returning to their initial category contribute zero, including a return to the same site. Here we use the full X stars of the ordinary sites.

For omitted edges the following correction works separately at **each** tested scale s. For \(v\in B\) let \(\epsilon_v\) be parity on the X edges at v omitted in the original root test. At an interior v of the current Z these are exactly its missing X incidences. Form an auxiliary graph on the categories together with the \(z_Z\) damaged sites. Join two of these vertices when there is a retained path of length at most s between them open inside Z. At a category endpoint use any one of its actual sites. Path interiors must not visit a label.

No component can contain two different categories when \(D_Z>(1+z_Z)s\). Otherwise join two distinct categories with no intervening category along a simple auxiliary path. The at most \(1+z_Z\) pieces join at actual ordinary damaged sites. Loop erasure gives a true proper passage between those categories, contradiction. Add to each category measurement the sum of the \(\epsilon_v\) for damaged sites in its auxiliary component.

To check the corrected measurement, split a simple X cycle of length through s into runs of retained edges at Z. Use only edges meeting Z in that test. Break also at each visit to a label, which is an endpoint of the respective runs. A run can end at a damaged site just before an omitted edge or start there just after one. Its two ends have the same category assignment if any, by the auxiliary graph, so their contributions cancel. Visits using two omitted edges at a damaged site already contribute zero. This proves that **all** the corrected measurements vanish on the short-cycle span. Splitting at individual visits is necessary, since a cycle can pass a label with two different edges into Z and later meet another label.

## 3. A triangular family of real cycles

At each qualifying Z select actual paths for the edges of a maximum forest in §1. For each path separately extend to a parent crossing, then to a grandparent crossing, and so on to the root. At every stage the exterior portions are confined to the retained set of that parent. They miss all its outside components. Close the root crossing with one true outside route. The result is an actual simple cycle, with no omitted edge incident at any ordinary site inside the root. These cycles therefore have zero correction term in §2.

In the measurements for the chosen Z, that cycle has exactly the two incidences of the selected category edge. These vectors are independent for edges of a forest, by stripping a leaf in a putative nonempty dependence. In measurements for a strict descendant of Z all coordinates vanish by our rule for choosing the path. They also vanish at any node in an incomparable subtree, because later exterior approaches avoid the interiors of all other children. The ancestor coordinates need not vanish.

Take a putative linear combination in the short-cycle span. Choose a deepest node represented by any nonzero coefficient. Its projections receive no contribution from the other represented nodes and distinguish all its own forest choices. This contradicts §2. Thus the cycles are independent modulo the short-cycle span and (1) follows. This step would fail for two different children using the **same** ordinary component.

The number of basis cycles longer than s is at least the codimension of the short span. Order both lists of prices in decreasing order, repeating each normalized \(D_Z\) according to \(\rho_Z\). Inequality (1) for every threshold shows termwise domination by the ordered basis list. This proves (2), with no summation loss even when a long cycle meets many designated regions.

## 4. Joint physical consequences

At one level, each Z with r categories costs \(r-1\) dimensions if its threshold qualifies. If U is connected and the retained crossings have nonempty interior, every outside component sees at least one fresh site. In a full opening where every outside component has at least two true contacts, all such components can therefore be used. The only grouping loss in this count is the possible repetition of old labels of one color. At the original two distinct poles every category is a singleton, even when those poles have arbitrarily many incidences.

If at that two-pole root \(\tau_s=1\) and the high gap exceeds s with all stars intact, a high passage leaving the hull forces a **single** owner with two actual contacts. Under the additional at-most-one-defect minimum assumption and strict order, if this owner contains no defect and its open sites are full, it has at most two edges at each contact. Indeed if one has degree at least three the other is the sole possible bivalent, or it can be pruned if a leaf. The resulting smaller admissible graph is impossible. This does not assume that the owner is a two-edge cut.

For an original full test, (1) also gives a stopping test along any one branch: the number of strict transfers with price lower bound above s cannot exceed \(\tau_s(X)\). An unlimited number of transfers below the chosen scale has not been excluded.

## 5. All actual labels and a spanning-tree moment

At a **single** removal, suppose each selected Z has a compatible pair, that is, at least one fresh contact and another contact, or old contacts of both colors. Use the real minimum proper price \(d^Z_{ij}\) between any two different physical contacts, including same-color old ones, and take a minimum spanning tree \(M_Z\) on those weights. It is a numerical tree only.

For fixed s, partition the contacts of Z into the connected components of the graph with edges \(d^Z_{ij}\le(1+z_Z)s\). Keep a parity coordinate for each such component. The proof of §2 still works: any two different classes have every proper price strictly larger than \((1+z_Z)s\). Even if some classes now contain many old and new sites together, the projection is onto the full even space of these classes. Indeed the graph of compatible physical pairs is connected, using one fresh contact as a center when available and the complete cross graph otherwise. Its image after partition is still connected. Every compatible passage closes by the retained approaches and the original exterior. This proves the assertion by a spanning tree of this image, without ever requiring old same-color banks.

Consequently, jointly over all disjoint owners of this one level,
\[
 \sum_Z \#\{ij\in M_Z:d^Z_{ij}>(1+z_Z)s\}\le \tau_s(X),
 \qquad
 \boxed{\sum_Z\sum_{ij\in M_Z}
       \left(\frac{d^Z_{ij}}{1+z_Z}\right)^q
                       \le\sum_{C\in\mathcal B}|C|^q.}         \tag{3}
\]
Indeed the number of tree edges above a threshold is exactly the number of threshold components minus one by the cut exchange property of minimum spanning trees. This conclusion permits arbitrary arities, no ratio cap and even arbitrary incidence multiplicities on the true labels. With complete stars the denominator is one. The same proof works at any node used as a root by itself when the exterior conditions hold there. For a sum at several nested levels one must use §3's independence requirement, not simply sum (3) over levels.

In particular at a deletion with connected actual exterior, each true star of contacts contributes its entire power moment of **minimum** prices to this comparison. No lower bound on a minimum is asserted just because a different passage of the same pair has high price.

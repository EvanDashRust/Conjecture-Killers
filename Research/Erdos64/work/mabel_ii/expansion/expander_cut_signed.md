# Signed excess across a prescribed cut of actual labels

2 January 2027 UTC. In [the label signed inequality](label_signed.md), with a bounded number of labels, one can prescribe any bipartition. It suffices to measure the largest proper passage **across the cut**. This proof uses the same actual block chain as [the incidence forest](label_forest.md) and [the label metric](radial_label_metric.md), but pays just one pair and two end blocks. If same-class passages are short, the endpoints can be prescribed even at unbounded label count.

## 1. A fixed transverse pair

Take a connected nonempty open graph Z and a set L of exterior sites with actual incidence edges into Z, every label used. Keep all Z edges and no edges between labels. Require this whole graph G to be simple, dyadic-free and of order strictly below the numerical one-defect cutoff N. Let z count sites **inside Z** with degree below three in G. Write \(L=A\sqcup H\) with both classes nonempty. A transverse path has one end in each class and nonempty interior entirely in Z. Denote the minimum and maximum transverse prices by D and P.

For \(x\in A,y\in H\), write \(d_{xy},p_{xy}\) for the actual proper minimum and maximum. Write \(E_{xy}\) for the best excess \(u-2l\) of an integer interval \([l,u]\) of proper prices at that same pair, allowing singletons. Use \(0<\gamma\le1\) from the [guarded connected signed bound](label_detour.md#1-statement-and-price-input) and [the guarded arbitrary-terminal detour theorem](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance), with their written dependencies.

**Theorem.** For every fixed \(\eta>0\), some pair \(x\in A,y\in H\) satisfies
\[
           \boxed{\displaystyle
           E_{xy}\ge \gamma d_{xy}-\eta |L|P-C_\eta(1+z+|L|).}    \tag{1}
\]
Consequently for \(|L|\le b\) the price loss can be taken to be
\(\eta P+C_{b,\eta}(1+z)\).
The coefficient \(\gamma\) does not deteriorate. One may replace \(|L|P\) by the largest length M of a simple path between different labels allowing intermediate label visits. In that form one may also replace \(z+|L|\) by the actual low count of G.

Any proper passage within one class has length at most \(2P\). Reach it from a label of the opposite class through Z, stopping at the first hit on its interior. Either direction from the hit supplies a proper transverse path with this common approach. Add the bounds for both directions. In particular \(M\le2|L|P\) by splitting at successive labels. This costs no factor for the degrees of individual labels.

## 2. Trimming just the two end blocks

Use the tree with one node per block, including bridges, and one per site, joined by membership. Choose opposite labels minimizing their distance in this tree. The chain between them uses blocks \(B_1,\ldots,B_r\). If \(r>1\), no block anywhere contains opposite labels. No internal block of the chain contains any label since that would give a closer opposite pair. The first and last inner joints are unlabeled, including in the case \(r=2\).

Let u be the low count of G. Each single block and each nonempty whole consecutive chain of blocks has at most \(2u\) internal low sites, measured in the retained graph. A new low joint missing a hanging part charges a low site of G in that part by strict comparison, restoring the joint and pruning it if a leaf. Different joints have disjoint charges.

At the indicated entrance and exit of a block on the chain each path within that block extends by fixed choices on the other blocks to a simple path between the two selected labels. Its price is at most M. At this step visits to further labels are permitted. By the guarded arbitrary-terminal theorem, at every fixed \(\xi>0\) the distance in the block between those two particular sites is at most
\[
                                 \xi M+C_\xi(1+u).                \tag{2}
\]
A bridge costs one. We use no inference on arbitrary pairs inside the block. If \(r=1\), a shortest path there split at label visits gives a transverse passage of price at most (2). Its pair has excess at least the negative of that price by a singleton, proving (1) with \(\xi\) sufficiently small.

For \(r\ge2\), take shortest transits in \(B_1,B_r\), trimming each at its **last label on the way to the inner end**. These labels x,y are still in A,H respectively. Let the total cost of the trimmed approaches be w, at most twice (2). For the middle graph take all of \(B_2,\ldots,B_{r-1}\), or the trivial passage at the common joint for \(r=2\). This graph is label-free. Let d be its minimum between the inner ends and \(P'\) its maximum. Every choice extends with the two fixed approaches to a proper x,y path. In particular \(d_{xy}\le d+w,\ P'\le P\). By the connected signed bound at tolerance \(\xi\),
\[
     E_{xy}\ge\gamma d-\xi P-C'_\xi(1+u)-w
             \ge\gamma d_{xy}-\xi P-C'_\xi(1+u)-(1+\gamma)w .
\]
The trivial passage obeys the same estimate. Take \(\xi<\eta/(8+8\gamma)\) and use \(u\le z+|L|\). This proves (1), including its M version. No fold of labels is needed.

## 3. Fixing one or both labels

Let \(T_A,T_H\) be the largest proper prices between distinct labels of A respectively H, taking zero for a singleton class. The following hold.

* For any prescribed \(x\in A\), some \(y\in H\) satisfies
\[
     E_{xy}\ge \gamma d_{xy}-2(1+\gamma)T_A
                      -\eta |H|P-C_\eta(1+z+|H|).                 \tag{3}
\]
No bound on \(|A|\) or its degree loss is needed.
* For **any** \(x\in A,y\in H\), without a label-count term on either side,
\[
     E_{xy}\ge \gamma d_{xy}-2(1+\gamma)(T_A+T_H)
                      -\eta p_{xy}-C_\eta(1+z).                  \tag{4}
\]

Form \(C_A\) from A and the union of its proper passages between distinct members. For one label use just that site. When \(|A|\ge2\), its interior in Z is connected and contains every neighbor there of an A label. Indeed every path in Z between neighbors of two different A labels can be used. Two neighbors of the same label can each be connected to a fixed neighbor of another one. Each component of Z off the core has at most one neighbor in the core, by the [two-approach argument](label_detour.md#4-the-short-return-components). For one label use the label itself as joint. No H site belongs to this core.

Each core site v in Z can be reached from the **prescribed x** in the core at cost at most \(2T_A\), with open interior in Z. Take a defining proper A passage through v. If x is on it follow the relevant part. Otherwise reach it from x by a path inside the core with open part in Z, stopping at its first internal contact t. This costs at most \(T_A\) by extending towards one A end. Following the original passage from t to v costs at most \(T_A\), and the two portions are disjoint off t.

If any H incidence enters this core, there is a transverse path from x to its H label of cost at most \(2T_A+1\), so a singleton suffices for (3). Otherwise take a component U off the core in Z seeing H and let v be its joint. Apply (1) in U with label classes \(\{v\}\) and its actual H neighbors. Every U star is unchanged. Every transverse option extends by the same fixed x-to-v approach through \(C_A\), so the tested maximum is at most P. Paying the approach once on the actual excess and \(\gamma\) times on the minimum proves (3), adjusting the tolerance in (1).

For (4) form both cores. If they meet, join the two prescribed approaches and erase loops, giving a proper path of cost at most \(2(T_A+T_H)\). An edge between cores gives the same with an extra one, taking its ordinary ends or the appropriate singleton labels. In the edge case a boundary label on a nonsingleton side cannot meet the other core directly unless the cores meet, since its ordinary neighbors are in its own core. Otherwise take a component of Z off both cores joining them, along a shortest route between the cores. There is just one contact on either core by the preceding core assertion, including singleton sides. Use the connected signed bound on this component with those two contacts and all edges involving the component. All open stars are intact. Its options extend along the prescribed approaches; hence its maximum is at most \(p_{xy}\). The total extra cost is at most \(2(T_A+T_H)\). This proves (4).

In particular if all proper passages within one class have length \(o(D)\), the corresponding class can have arbitrarily many labels in (3) while the other class is bounded. The restriction on internal prices matters. An unrestricted assertion for each prescribed pair does not follow.

## 4. The label-count loss cannot disappear altogether

At arbitrary label count even \(D=P\to\infty\) and \(z=0\) are possible. Take the open graph Z to be a complete binary tree of height r with its root attached to one label x and with two different private labels attached to each leaf. Put \(A=\{x\}\) and all leaf labels in H. Every open site has degree three and the graph is a tree. Every transverse path costs \(r+2\), so every transverse excess is exactly \(-r-2\). One may use any legal cutoff exceeding the order. In the purely combinatorial version without a cutoff these examples exist at every r. They do not provide growing first failures at the unknown actual cutoff.

This example shows why a theorem uniform in the number of labels would have to charge additional structure or have a loss at least of logarithmic order in the number of labels. It leaves open how small a charge suffices under the physical comparisons.

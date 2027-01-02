# Iterating the center test through ordinary blocks and articulations

2 January 2027 UTC. The [single-center comparison](shared_leviathan_centers.md) extends to **every fixed depth** of alternating mixed blocks and mixed joints, with no bound on the number of children per split. The proof retains the original true labels at every step, including at different projections of the same name. A deep mixed chain is a remaining obstruction.

## 1. The parameter and result

Use the shortest receiver path Q of length d, the strict order and signed inputs of [the single-center proof](shared_leviathan_centers.md#1-result), and (1) below with fixed R. The open owner Z is connected and includes all specified incidences to its labels on Q. It is off Q. Every label has an incidence and a proper path between different labels has nonempty open part wholly in Z. Write P for the largest proper price and k for the number of **distinct** labels. Use
\[
                  p_{xy}\le R d_{xy}
                    \quad\text{at every different pair}.           \tag{1}
\]
At most a fixed \(z_0\) open sites are low. Owners originally are disjoint. During the proof they may share **marked** ordinary sites, at most a fixed \(z_0\) marks per owner as well. Every shared open site is marked in each owner containing it.

Give depth zero to owners with the single-vertex property that some ordinary v has each component off v seeing at most one actual label. For depth at most h, \(h\ge1\), also allow any of these operations on the ordinary graph alone.

* Choose a block B, possibly a bridge. Make one child at each \(v\in B\), consisting of v and all the off-block components attached there. Keep all true label incidences at those sites. Its gate is v.
* Choose an ordinary vertex v. Make one child per component off v by adjoining v back with its incidences to that component. Give v **no** true label incidences in this child. Instead treat each true edge from v to a label as its own single-edge arm. The gate of each part is v. In this case put \(B=\{v\}\).

Require depth at most \(h-1\) only of the children seeing at least two different labels. Other children are terminal. Count low sites and mark the gate in every child, so inherited allowances increase by at most one per step. Every remaining proper path in a child is one of the original proper paths, so (1) persists by restriction. The children of one level can be used together as a new family, with only marked shared sites. No requirement is made on the number of occurrences of a shared site.

For every fixed \(R,z_0,h\), writing constants with those dependencies understood, we have
\[
 \boxed{\begin{gathered}
            \sum_{Z:\ P_Z\ge K_0} P_Z=O(d),\\
       \sum_{Z:\ P_Z\ge K} k_Z=o(d)
                        \quad (K,d\to\infty),\\
       \text{total price of all proper excursions on one path
                   or cycle in these owners}=O(d).
 \end{gathered}}                                                    \tag{2}
\]
Here \(K_0\) is sufficiently large but fixed. For the last assertion we allow the excursions of a family of vertex-disjoint paths too. Charge a passage to just one owner if the supports under discussion permit several interpretations. The statement measures the chosen, vertex-disjoint open passages, with at most two endpoint occurrences at any site on Q. The same estimates hold for every sublist.

In particular, at the pure growing-price exposure off Q with \(K_*\asymp d/\ln(2d)\), excluding every site having even one such owner with \(P>K_*\) costs \(o(d)\) sites. The remaining fixed-ratio owners must have unbounded mixed depth, independently of how many additional single-label arms or repeated joints there are.

## 2. Freezing the shared gates

We specify the additional marked conventions. Use [the frozen connected estimate](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites) on a physical connected graph of its own strict order. At actual minimum l and maximum u, with b low or marked sites, it gives a route of value at least
\[
                       \gamma l-\nu u-C_\nu(1+b)
\]
for every fixed \(\nu>0\). Freeze also any prescribed shared sites using the block proof there. Value means total interval excess less all fixed lengths. The interiors of variable sections avoid all marked sites and only fixed behavior is used at those sites. Each route otherwise uses an ordinary simple passage.

We will use the following form of [the separated-class estimate](radial_label_clusters.md#1-statement). At each test suppose the price cap is \(O(D)\), the proper minima between different classes are at least D, and the number of distinct labels is \(O(D)\), with at least two classes. All constants are fixed. Suppose D is sufficiently large and the open low and marked count is at most a sufficiently small fixed fraction of D. Then even with the marked sharing above, the sum of D times the number of classes is \(O(d)\).

Here is the modification checking this use. In each useful subtree U of [that proof §3](radial_label_clusters.md#3-a-private-signed-passage-per-useful-subtree) keep the same cut, labeling sites on the ancestor path as before. The ancestor path has length \(O(D)\), so there are still \(O(D)\) labels. Include the old marks in U's open marked list, using [the prescribed-cut test with frozen sites](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites) at the fixed lower ratio of the crossing there. This supplies the same order of positive value at actual ends. At a test with few classes use this marked cut directly. The retained tree paths joining the ends in one piece remain fixed, and the counting of pieces and lost leaf edges is unchanged. In the exterior averaging proof, compress only the private variable sections of each chosen lifted route to interval edges. Keep all fixed edges, even repeated ones. The resulting closed walk gives an even multigraph. Any nonnegative value would give a nonnegative simple circuit by decomposition. It cannot consist solely of repeated fixed edges, which have negative value. A variable edge cannot coincide with a repeated fixed physical unit, because marked contacts and any blocks containing a shared ordinary site in a connected-variable test were frozen. Different choices off fixed visits have disjoint interiors. Thus this one circuit lifts to a genuine simple cycle with an interval reaching twice its bottom. The [usual physical circuit argument](radial_joint_cut.md#5-closing-with-real-fixed-connectors) therefore proves negativity for each projected cycle. Uniform even-set averaging gives the stated form of the bound.

We also use the same averaging for one positive route per owner between different true labels, with the connector graph Q, charging its edges at minus one. Every added edge lies on a cycle. The total positive value is at most d. A similar test uses one formal node per center and actual assigned arms from labels to that node, routing between two corresponding gates inside the center in a circuit. Only two such arms at a time from one center need be combined. When they have distinct ordinary arms off the center they meet only at a possible common gate or through the fixed center path. A center with one incident edge may be pruned. The valued-edge proof just given also permits marked intersections between these tests.

## 3. Exposing one stem of a child

Let j index a child, with gate \(v_j\) and at least one label. For a single-edge arm use the same conventions with that edge as its whole graph. Put \(P_j=0\) for a single-label child and otherwise use the child's proper maximum. Let \(a_{jx}\) be the least price from incident label x to the gate inside this child, using no other label. Put \(A_j=\max_x a_{jx}\). If the child has at least two labels, take U to be the union of the **ordinary portions of all proper passages** between different labels in the child.

The set U is connected. If two witnessing ordinary paths are disjoint, take a shortest connector through the connected ordinary graph between them. Use the portions from two different labels of the respective paths to the two connector ends. This gives one proper passage containing the connector. Also every ordinary neighbor of any label is in U, by continuing to a different label. A component outside U attaches to a single joint in U. Otherwise the two contacts have disjoint links to distinct labels in the union of two witnessing paths, by [the low-witness argument](leviathan_high_band.md#3-two-fixed-links-for-every-new-pair). A passage through that component between the contacts, closed only by the two links, contradicts the definition of U.

Use w for the gate itself if in U, and otherwise the unique joint from the gate's component. The shortest ordinary approach in U from w to **any prescribed** label x has cost at most \(2P_j\). Indeed keep one witnessing passage through w. Reach this passage from x to a first ordinary hit via the ordinary graph, using only x as a label. Following the continuation to a label different from x bounds the approach cost by \(P_j\). The remaining portion from the hit to w also costs at most \(P_j\). When taking the first hit, use a simple x-to-w path with no further label. Its initial part through that hit is in U by the resulting proper passage.

Keep this particular short approach and the **whole** gate-side component with w and all its edges to w if the gate was outside U. This gives a connected arm from x to \(v_j\). All gate-side stars are retained apart from possible loss at w, because no other ordinary vertex there has a label incidence or an edge out of that component. Take the whole arm at a single-label child, including all genuine edges to its one label. Thus in all cases the arm test has low and marked cost \(O(1+z_0+P_j)\), and every one of its paths from x to the gate is an available arm in the child. Further,
\[
                            A_j-2P_j\le a_{jx}\le A_j .           \tag{3}
\]
Indeed all minima use the same gate-side distance followed by a choice of cost at most \(2P_j\). This includes the single-label case with zero difference.

Write c for the center's circumference as in [the single-center note](shared_leviathan_centers.md#2-one-center-with-its-full-arms), including the conventions for a bridge and a vertex. Two arms in **different children** to different labels x and y can be joined by a shortest B link. At the vertex split the link has length zero. Thus
\[
               |x-y|_Q\le d_{xy}\le a_{jx}+a_{iy}+c,
                   \qquad p_{xy}\le R(A_j+A_i+c),                \tag{4}
\]
where \(|x-y|_Q\) is the true Q displacement. The price of **every** one of the arm options is at most \(p_{xy}\). The presence of a second incidence of a label in a different part does not invalidate an arm, since it visits no other label. Two different labels inside one child instead have Q separation at most \(P_j\), and also at most \(a_{jx}+a_{jy}\) by joining at first meeting.

At a nonbridge B group the labels by projection sites. All labels whose only projection is one fixed vertex form one class per such vertex; a label with several projections forms its own class. The lower estimate
\[
                                d_{xy}\ge c/(2R)                 \tag{5}
\]
holds between classes by choosing two distinct projections, then using the longer arc of a longest B cycle between disjoint approaches. If the number of classes is one, **all** proper passages are in the same child since the labels have only one gate. This convention about one class uses that the owner has at least two different labels.

## 4. Paying for all large maxima

Proceed by induction on h. The base of the proof is the single-vertex case of [the center estimate](shared_leviathan_centers.md), with the same freezes as §2. Explicitly at this vertex every proper path is a union of two different arms. Choose the arms used on a passage attaining P. The test comprising the two whole arms together at that vertex has minimum at least \(P/R\) and maximum P, with \(O(1+z_0)\) low sites and marks. It gives value \(\Omega_R(P)\) for large P. Pay that sum by §2. Every occurring excursion uses the central vertex, so at most one is required in a single owner. At large P the shallow and deep label counts of §5 below apply with \(P_j=0,\ c=0\).

At the induction step use all children seeing two or more labels, together, at depth \(h-1\), with the low and marked allowances increased by one. All constants for the smaller depth have therefore already been fixed. Take a sufficiently small fixed \(\delta_0>0\) as below.

* When \(c>\delta_0P\) at large P, use (5) and the marked separated-class estimate of §2. Indeed \(k\le P+1\) since every label pair has Q separation at most P. For at least two classes this pays the sum of P times the class count on this list. With one class use the child carrying all proper passages. Its maximum equals P.
* Suppose \(c\le\delta_0P\). If some \(P_j\ge\delta_0P\), pay P by that one child at the induction threshold, taking the parent cutoff large enough. Otherwise take a passage attaining P. It crosses two different children since no one child reaches P. At their two indicated **true labels** keep the two stem tests of §3, with a shortest center link joining the gates. This connected test is strictly below N. Its proper minimum is at least \(P/R\) and its maximum at most P by (1). Its low and marked cost is at most \(C(1+z_0+2\delta_0P+c)\) by §3. Use the frozen signed estimate at \(\nu=\gamma/(4R)\). Taking \(\delta_0\) small and then P sufficiently large gives value at least \(\gamma P/(2R)\). The two arms need not realize the original highest price to retain the distance bound. Sum using §2.

This proves the first line of (2). The same proof gives
\[
                   \sum_{P\ge K_\delta,\ c>\delta P} mP
                                                   =O_\delta(d)            \tag{6}
\]
for every fixed small \(\delta>0\), with m the projection class count in §3. Indeed use its first bullet at \(\delta\) instead. Only the threshold and constant depend on \(\delta\).

## 5. Paying for all contact names at high price

Consider \(P\ge K\to\infty\). Fix arbitrarily small \(\delta>0\). We later choose \(\zeta>0\) still smaller after \(\delta\). Omit from the **count of labels** every occurrence belonging to a child with \(P_j\ge\zeta P\). The total omission is \(o(d)\) by the induction hypothesis at cutoff \(\zeta K\). A remaining true label can be counted by any child witnessing it. Each such child has at most \(\zeta P+1\) labels, by its proper maximum and Q geodesicity. This threshold bound is used only for children passing the omission.

When \(c>\delta P\), each remaining singleton-projection class is represented by a single child, since this is a block split. Each multi-projection class has just one label. Thus the remaining count is at most \(m(\zeta P+1)\). By (6) the total in this part is \(O_\delta((\zeta+1/K)d)\).

Suppose \(c\le\delta P\), and put \(\tau=\sqrt\delta\). From among the remaining children take those with \(A_j\le\tau P\). Their labels together number at most \(1+(2\tau+\delta)P\) by (4), including within each one child by the direct distance via its gate.

For each remaining child with \(A_j>\tau P\), choose a label x in it and a different label y in another child if possible. This is possible unless just one child has **any** labels before the omissions. In that case the whole proper test is in that child with \(P_j=P\) and has already been omitted. The choice for a particular child is possible because the full set has at least two different labels. The y used as a comparison can be on the omission list.

The test from x to its gate in §3 has minimum at least \((\tau-2\zeta)P\), maximum at most P by (4), and marked and low cost at most \(C(1+z_0+\zeta P)\). The frozen signed input, first at \(\nu=\gamma\tau/16\) and then with sufficiently small \(\zeta\) and large K, gives value at least \(\gamma\tau P/2\). Any two of the chosen arms have private open supports in different children. Join their projections by a shortest center link of cost at most \(\delta P\). If the labels agree this is a forbidden cycle of positive excess. Otherwise the Q separation of those labels must exceed \(\gamma\tau P/2\) by closure along the spine, using \(\delta<\gamma\tau/2\). All these labels lie in one Q interval of length P. Hence at most \(O(1/\tau)\) such children occur, accounting together for \(O((\zeta P+1)/\tau)\) names per owner.

In the base case h zero, regard the single-label components and direct edges as these same terminal children. The payment at \(c=0\) uses no (6) and no omissions. In general the first line of (2) bounds the last two contributions by \(O((2\tau+\delta+\zeta/\tau+1/(K\tau))d)\). Take \(\delta\) sufficiently small for the target fraction of d, then \(\zeta\) sufficiently small including for (6), then K large. This proves the second line.

## 6. The price of the children used as arms

For the final line of (2), assign all passages wholly in a single child to that child and use induction on the combined list. Each remaining passage reaches B and uses two different children, with the single-edge convention. At a vertex center there is at most one such use and the first line of (2) pays it, allowing one constant charge per endpoint on Q at bounded P. Consider block centers only from now on. Then the two gates of each remaining passage are different. At bounded P the same endpoint count suffices, so use owners beyond the fixed price threshold of §4.

Take a large constant H. Call a child long when \(A_j\ge H(c+1)\). Take the following collection of long children to be paid.
* For each remaining passage using any long child, take the endpoint child with greatest \(A_j\).
* At an owner with some remaining passage between two children that are not long, take **every** long child with a label.

Each chosen j has a label x for which there is a different label y in some different child i with \(A_i\le A_j\). For the first rule use the actual two ends. For the second, use one or the other endpoint of the short pair. In particular the x-to-gate maximum for this choice in j is at most \(3R A_j\) by (4).

If \(P_j\ge\beta A_j\) for a sufficiently small fixed \(\beta>0\), take H sufficiently large to charge \(A_j\) at the induction threshold. Otherwise the x-to-gate test of §3 has minimum at least \((1-2\beta)A_j\), maximum at most \(3R A_j\), and low plus mark count \(O(1+z_0+\beta A_j)\). Take \(\nu=\gamma/(12R)\), then \(\beta\) small and H large to get value at least \(\gamma A_j/2\). Use one such choice per indicated child. Charge \(\gamma A_j/4\) on the corresponding edge from x to the center node of §2. Two visits at the center in a simple projected circuit need just one B link of price at most c, paid by the remaining reserve when \(H>8/\gamma\). The physical supports off B are private within the owner and fixed at any shared marks across owners. This pays the sum of these charges, except at centers with a single such edge. There \(A_j\le2P\) by (3),(4) and the first line of (2) suffices.

We have proved \(O(d)\) on the **sum** of all selected \(A_j\). The first rule therefore pays every passage using a long child by (4), since each uses its actual gate and hence no such gate repeats on the disjoint list. The second rule ensures that the remaining deletion cost is paid.

## 7. All remaining spent prices

Keep only owners with a surviving passage between two nonlong children. Retain all of B, all children there with labels and \(A_j<H(c+1)\), and all their true label incidences. Discard all other off-center components. At a long child only its gate can have lost an incidence on B. At a label-free component off B, restoring the sole joint and possibly pruning it as a leaf forces some open loss away from the joint by the strict comparison. Consequently the remaining marked plus low count is \(O(1+z_0+e)\), where e is the number of removed long children. By §6
\[
                                  \sum e(c+1)=O(d).              \tag{7}
\]
Every counted passage survives. Every pair of remaining labels has minimum at most \((2H+1)(c+1)\) by its approaches and the center, even for two labels in one child by joining at first meeting. Thus the largest remaining proper price is at most \(R(2H+1)(c+1)\) by (1). By Q geodesicity the number of retained labels is \(O_R(c+1)\), allowing dependence on H too.

At bounded c we can again pay per actual Q endpoint. Otherwise consider first \(e\ge\alpha c\), for a small fixed \(\alpha>0\). Even the product of the label count and largest price is \(O_{R,H,\alpha}(ec)\), summable by (7). When \(e<\alpha c\) take projection classes in the retained graph. There are at least two, since a remaining passage uses distinct gates. By (5) the marked separated-class test of §2 works at \(D=c/(2R)\). Choose \(\alpha\) sufficiently small using the fixed price and label ratios, then c sufficiently large. The sum of c times the retained class count is \(O(d)\). Since each class contributes at most two ends of passages between different gates, this proves the final line of (2).

## 8. Limits

For example the depth is bounded when every simple path in the ordinary block incidence tree visits a bounded number of block nodes. Root that tree and use its block nodes as the successive block choices, inserting the vertex choice at the articulation before processing several child blocks there. In the block choice each child includes that junction and the new descendants. With the vertex choice its further splitting does not replicate any of its original label incidences. This costs at most twice the number of encountered blocks plus two levels. High degree at a single vertex and arbitrarily many mixed children are permitted.

The constants in (2) are allowed to deteriorate at each of the fixed h steps. The result does not bound the depth of an arbitrary open owner. In particular the surviving fixed-ratio owners must have long chains of repeated mixed structure even when the actual number of labels at one split is unlimited.

[Finite checks](shared_leviathan_check.py) and [receipt](shared_leviathan_check.txt) cover 1,157 block splits, 3,918 attachments at true labels, 1,050 matching extensions, 320 weighted-tree sums and 61,746 rounded-cut paths. They test finite geometric interfaces separately from the price inputs.

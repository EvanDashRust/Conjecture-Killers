# A separator tie-break at a successful three-contact side

**Finite structural descent.** For the actual order minimum, on the physical side and marker hypotheses below, the two exit menus are necessarily **incomparable under inclusion**. The proof covers both cubic and quartic entries and equally large label degrees. It also gives actual complementary exterior prices in both menu differences. No asymptotic assumption is made.

## Which minimum

For a graph H define
\[
               J_2(H)=\sum_{D\in\binom{V(H)}2}\kappa(H-D),
\]
where \(\kappa\) counts connected components. Use either of the following choices among finite nonempty simple dyadic-free graphs.

* At the [one-defect minimum](terminal_comparison.md#exact-reduction) N, minimize order then edge count, then prefer a bivalent, then **maximize** \(J_2\).
* At the unrestricted minimum m, minimize order then edge count within minimum degree three, then **maximize** \(J_2\).

The last tie exists because the order is fixed. Each comparison below preserves the numbers of vertices and edges, and the presence or absence of a bivalent. Any priority after \(J_2\) is permitted. In particular one can minimize degree squares after it. Earlier conclusions proved using only the first criteria continue to hold. A comparison requiring lower degree squares **without checking \(J_2\)** need not remain valid in this representative. At the end we give a limited way of using both.

Call a pair of distinct sites robust if deleting any set of at most two **other** sites leaves them connected in H.

## Local move and the exact compensation

Suppose y,z,p are distinct, both pairs y,z and p,y are robust, and \(\rho z\) is the last incidence of the following slot from p to z.

* Either the slot is the bare edge, with \(\rho=p\) and \(I=\varnothing\).
* Or it has nonempty private interior I containing \(\rho\), disjoint from p,y,z. Every edge at I stays in \(I\cup\{p,z\}\), and the only edge from I to z is \(\rho z\). There is a path from \(\rho\) to p in \(I\cup\{p\}\).

Assume \(\rho y\) is absent, z has degree at least four, and y is not a bivalent. Set \(H_0=H-\rho z\). Suppose there is a site
\[
       v\notin I\cup\{p,y,z\},\qquad
       \rho,z\text{ disconnected in }H_0-\{y,v\}.               \tag{1}
\]
Then \(H'=H_0+\rho y\) has a dyadic. In particular H has a \(\rho,y\) path of length \(D-1\) avoiding \(\rho z\), with D a power of two at least four.

To prove this, for any two-site set D, let \(b_D(a,b)\) be one if a,b both survive in different components of \(H_0-D\), zero otherwise. Adding one edge gives exactly
\[
          \kappa(H'-D)-\kappa(H-D)=b_D(\rho,z)-b_D(\rho,y).
\]
There is no negative term if D misses y,z. A negative term would require \(\rho,z\) already connected but y separated from them in \(H_0-D\). The old edge would then be redundant there, contradicting robustness of y,z in \(H-D\). If \(\rho\) is deleted both indicators vanish. A deletion containing y cannot yield a loss.

Thus a loss is possible only for \(D=\{z,w\}\) with \(w\ne y,\rho\). It requires \(\rho\) separated from y in \(H-\{z,w\}=H_0-\{z,w\}\). In a bare slot this contradicts robustness of p,y immediately. In the other case \(w\in I\cup\{p\}\), since otherwise the private \(\rho,p\) route survives and p,y remain connected by robustness.

In fact at such a loss \(\rho\) is cut off from **all sites outside I** in \(H_0-w\). The only possible exit there is p. If \(w=p\) there is no exit, without any invocation of robustness for a deleted endpoint. If \(w\in I\), p survives and reaches y in \(H-\{z,w\}\) by robustness. Thus no route from \(\rho\) to p through \(I\cup\{p\}\) can remain after deleting w, as that would preclude the loss. This exhausts the exits in \(H_0-w\), even though z need no longer be deleted.

Consequently the pair \(\{y,w\}\) gives exactly one positive term, since z survives outside I and \(\rho\) remains isolated from it. The assignment \(\{z,w\}\mapsto\{y,w\}\) is injective on losses. The additional pair \(\{y,v\}\) has positive term by (1) and is **not** in this image because v lies outside \(I\cup\{p\}\). It follows that \(J_2(H')>J_2(H)\). All earlier criteria agree. Thus H' must contain a dyadic using its only new edge. This also proves the quantitative inequality with one extra unit for **each** v satisfying (1).

## Physical replacement of the marker

Take a simple 3-connected logical skeleton with one virtual edge st. In the host H, replace each other edge by one actual simple transit in its slot. Require all these interiors to be disjoint, avoiding every logical vertex. For st require a **physical outside path** between s and t meeting this body only at s,t. Thus these selected actual paths give a subdivision, with no need to use a virtual edge as a physical length.

For completeness, robustness holds even when **one or both deleted sites are internal to the outside path**, or to any other slot. For a pair of surviving logical sites u,w take three internally vertex-disjoint paths between them in the logical 3-connected skeleton. Such paths exist by the vertex form of Menger's theorem for nonadjacent sites. In the adjacent case take their edge and two disjoint paths after deleting it. Indeed after deleting any other vertex the original graph remains 2-connected and deleting one edge from that leaves connectivity. The three paths use disjoint edge sets and have no common logical internal site. Substitute the selected physical transits, including the actual outside path on the unique route using the marker if any. The resulting physical routes remain internally disjoint, so two deleted sites spoil at most two of them. This argument only needs connectivity. It does not transport the length of a virtual cycle.

Here is a direct check of the external-path condition in the [one-defect pole decomposition](rigid_connector_budget.md#three-possible-operations).

* At \(H-q\) use the actual two edges through q.
* For a nonbridge block in a series, use the other blocks and bridges of the chain with the available exterior path of the parent. Choose one simple passage in each intact block. Block interiors are disjoint and consecutive blocks may share only their joint.
* For either child of a parallel split, use its two attachment edges and a passage in the other alternative.
* At a rigid node, any given slot is on a cycle of the logical graph with the parent marker **deleted**, since this graph is 2-connected. Use the rest of that cycle with actual transits and extend along the two complementary portions of the chosen slot's series to the prescribed child. The shared joins on the two sides are different sites, and the resulting path avoids the child's whole open interior. Equivalently one could use the parent's physical external path whenever a logical return uses its marker.

These constructions justify the subdivision separately at every actual node. In any of them the slot p,z in the move must have **only the single actual incidence at z**. In particular a direct edge hidden alongside an additional route is not silently eligible.

## Two forced private prices

Let U have just three exterior sites v,y,z, with two incidences at v and one each at y,z. Both labels have degree at least four in H. Assume the last z incidence \(\rho z\) is as in the move, with p in U and \(I\subseteq U\). Assume the reflected condition on the y side as well. Use the corresponding robustness hypotheses in H, as just verified for incidences of one real rigid skeleton. The degrees of interior sites of U are not otherwise used in this step.

As in [the successful block](successful_block.md), keep the edges meeting U and replace y,z there by one fresh terminal r. Suppose the resulting F is simple without suppressed duplicate incidences and dyadic-free. For \(i=y,z\) let \(L_i\) be the v,r prices in F ending by the incidence of i. They are precisely the original v,i passages with interiors in U. Let \(P_{vi}\) be all simple v,i path lengths in the real exterior \(H-U\).

Then
\[
  \begin{aligned}
     ((P_{vy}\setminus P_{vz})+(L_z\setminus L_y))\cap\mathcal D&\ne\varnothing,\\
     ((P_{vz}\setminus P_{vy})+(L_y\setminus L_z))\cap\mathcal D&\ne\varnothing .
  \end{aligned}
                                                               \tag{2}
\]
Indeed \(\rho y\) is absent by the exact incidence and simple fold assumptions. Removing y,v in \(H_0\) leaves U with no exit to z, so (1) holds. The incidence move supplies a dyadic. The new side is F with r named y, and meets the old exterior precisely at v,y. Its internal cycles are safe by the fold hypothesis. A crossing cycle consists of one simple v,y path in each piece, since changing sides requires visiting a shared site. An old price in \(L_y\) would close a physical dyadic with the unchanged exterior passage. Thus the inside price lies in \(L_z\setminus L_y\). The possible presence of z on the exterior passage is harmless, since the **old y passage** avoids z. The exterior price cannot occur at z either. If it did, take that other actual exterior route and the original z passage of the chosen price. Their interiors are disjoint, since the latter lies in U. This gives a forbidden dyadic. Reflect to obtain the second assertion. In particular **both pairs of menus**, inner and outer, are incomparable.

In [the nested construction](nested_success.md#iterating-in-actual-interiors) this applies to a later record whenever its entry, the actual labels and the two inward logical ends are original distinct sites as required in the same physical skeleton and the private slots and full contacts of U are unchanged. Use the paths of that original skeleton for robustness. There is no claim that an arbitrary path using a new folded terminal lifts through the corresponding split labels.

## Tie-break scope

Equations (1) and (2) are simultaneous in the specified representative maximizing \(J_2\). A comparison decreasing order or size or improving the one-defect preference never needs a check of \(J_2\). Conversely, if retaining **degree-square minimum first** and maximizing \(J_2\) only after that, the incidence transfer is justified by these criteria precisely for
\[
                              d_H(z)\ge d_H(y)+1,
\]
since its square change is \(2(d_H(y)-d_H(z)+1)\). Equality of the degrees does not meet that condition. In the \(J_2\)-first choice all the conclusions in (2) hold regardless of this change. Additional same-size degree-based moves cannot be used there without checking the separator criterion first. For instance a test replacing \(zu\) by \(uy\) at suitable original logical labels has just such a nondecrease check in the proof above. A move erasing an edge and adding a disjoint edge at q has no such automatic check.

The two hits in (2) need not use the same exponent. The physical price at the other label need not return to the correct endpoint. The [degree-relaxed control](fold_reattachment_control.md) illustrates this failure with both private differences nonempty. The step does not prove the absence of all successful sides.


## Finite replay

Run `python -B check_separator_potential.py`. The [receipt](check_separator_potential.txt) covers 120 hand-parameterized systems with 18,852 pairs of deleted vertices. There are 390 losses, including 105 at \(\{z,p\}\). The test checks the component-count identity, robust pairs, every individual compensation, injectivity, the uncharged strict gain and all 5,162 deletions touching the interior of the designated marker, with 456 deleting two sites in that interior. This uses the **actual edges of the replacement path**, not a surviving virtual marker. The templates have a triangle at one trivalent site of \(K_{3,k}\). The last slot at z and the marker may be subdivided or built from a chain of copies of \(K_4\) minus an edge. These tests may contain dyadics and check just the topology.

Four further examples keep the same skeleton, use three-edge paths outside the triangle and two five-edge routes from v to the two other corners. The two label arms have equal lengths four or six from their respective corners. For each the host, fold and moved graph are all dyadic-free by complete simple-cycle enumeration, the two inner menus coincide and \(J_2\) increases by four. These examples have extra bivalents. They verify an actual safe move under the **local** hypotheses, with no claim of any minimum graph.

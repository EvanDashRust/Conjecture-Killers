# A squared-logarithm price loss near half, via the middle of a route

2 January 2027 UTC. Fix a genuine ordinary rigid opening, strictly below N, with its two marker poles of degree three in the simple 3-connected completion T. Let e be the marker and p the maximum terminal price. Denote the maximum price in a whole real slot f by \(p_f\). Take all cumulative prices in physical edges, counting actual joins only. Use the [root-to-target theorem](root_targets.md#starting-from-an-already-reduced-graph) and its graph and order inputs. No marked slot test at a varying threshold is assumed.

## 1. Result

For an integer \(1\le t\le p\) set
\[
         F=\{ f\ne e:p_f\ge t\},\quad k=|F|,\quad
         d=(p-2t)_+,\qquad H=\ln(3+\ln(2p)).
\]
Then
\[
             \boxed{\quad \ln(2+k)\ll\sqrt{1+d}+H^6 .\quad}    \tag{1}
\]
In particular when \(\ln k/H^6\to\infty\), **\(p-2t\gg\ln^2 k\)**. A fixed positive power of p many slots at the top of a layer requires a deficit of at least a constant times \(\ln^2 p\). For \(d=O(\ln^2(2p))\) the layer is polynomial in p. At \(d=o(\ln^2 p)\) it is subpower in p. At very small d retain also the [other estimate](expander_half_layer.md#4-unequal-costs) independent of the size of p. At \(2t>p\), in fact \(k\le2\).

Here is the physical scope of each rooted invocation. In the ordinary body X every cycle has length through \(2p\) by disjoint approaches from the poles and the longer arc. A shortest path between any sites has length through \(2p\) by 2-connectivity. Thus every simple path in X has length through \(4p^2\) by splitting at the hits of a shortest path with the same ends, including possible common edges. Use \(L=4p^2\) in the rooted result. Whenever we set aside a list S of skeleton vertices containing the marker poles, the surviving graph \(T-S\) on the other anchors is a torso of \(X-S\). The marker is absent and the original slots attach only at their two anchors. Thus one may use **logical** root-path costs. The number of components off S is \(O(|S|)\) by the full-star component comparison, and no original internal deficiency is unpaid.

For \(t\le p/3\) the ordinary logical path cap is \(5p\) by the ten-cycle cover, since all cycles in T use at most \(2p\) links. Use the [torso bound](retained_sites.md#1-setting) at the deletion of the two marker poles to get \(\ln|T|\ll\sqrt p+H^6\), which implies (1) by simplicity and \(d\ge p/3\). Suppose now \(t>p/3,\ k\ge3\). At most one other link is incompatible with a given marked link on a cycle with e, by [the three-edge test](../path_packing.md#the-prescribed-edge-fact) including the common trivalent endpoint case. Thus a terminal route P in \(T-e\) uses two marked edges. They can carry their two maxima together, so \(2t\le p\). No terminal route carries three marked edges. The number of other links on P is at most d.

## 2. One high-degree site

Write \(\Delta_F\) for the maximum number of marked links incident to one vertex. We claim
\[
                    \ln(2+\Delta_F)\ll\sqrt{1+d}+H^6 .          \tag{2}
\]
At a marker pole the count is at most two. At any other v with at least two marked links choose any two, with other ends u,w. In \(T-v\), which is 2-connected, take two disjoint paths from the marker ends to u,w in some pairing, allowing trivial paths. There is no use of e since both marker ends are starts. Joining via v gives a real terminal route as in [the two-gate test](radial_gate_half.md#2-obtain-two-actual-approaches). The two paths together have at most d edges. Put their vertices and v in S. This costs at most \(d+3\).

In a component of \(T-S\) with further marked neighbors of v, choose as root any site adjacent to one of the two held paths. Such a root exists by connectivity of \(T-v\). **Every** simple path from this root to any such neighbor has length through d. Indeed enter along the held path up to the attachment, take the edge to the root, follow the tested path, then take the marked slot back to v. Leave v by the other held marked slot and return along the other held path. All these pieces are disjoint except at successive contacts. The true two large choices leave at most d links for everything else. Equation (2) now follows by the rooted result, including the at most \(d+3\) lost targets. No single-block assumption on the remaining neighbors is made.

## 3. Three portions of one terminal route

Delete the two marked links of P **from P** to get three successive nonempty vertex intervals A,B,C. Their total order is at most \(d+3\), and the outer two contain the two marker poles. Charge all F edges incident to the sites of P by \((d+3)\Delta_F\). For a component U of \(T-V(P)\), a contact means a distinct P vertex seeing U. There are at least three contacts by 3-connectivity. All internal edges of U can be placed on a path through U between two different contacts. For example add a new site adjacent to all contacts and keep U and all edges meeting U. With the new site this is 2-connected. After a deletion in U every remaining component still sees a contact. Deleting a contact leaves at least two others, and deleting the new site leaves a connected graph. Take a cycle through the indicated edge and the new site.

Any passage through U from one interval to that same interval, at different contacts, must have no F edge. Otherwise replace that P portion and retain both original marked links. Any passage from B to either A or C retains one original marked link on the complementary P portions. Therefore each such passage contains at most one F edge. When it contains one, its length in links is at most \(d+1\).

First suppose U has no contact in B. A single contact class cannot support any internal marked edge. With contacts in A and C, there is **at most one** internal marked edge. To prove this take such an edge uv. In the graph of U with its A contacts and the incidences to those contacts there cannot be two disjoint paths from the pair u,v to two different A contacts. Otherwise they would form a prohibited same-class passage through uv. Hence there is one site meeting all these paths from the pair to the A contacts, by Menger with ends deletable. There is likewise one for C. These two sites must be u and v, since otherwise removing them in T would leave at least one of u,v cut off from all surviving P sites. For a first hit of P the path uses just U and the incident contact. At least one P vertex survives.

Say every approach to A passes u and every approach to C passes v. Then uv is a bridge of U. Indeed an alternative u,v path internally in U has some interior component off u,v touching both. It must see P by 3-connectivity. That would give v an approach to A avoiding u, or u an approach to C avoiding v. Also the two sides of the bridge see only A and only C respectively. Two such bridges would have a nonempty region between them, meeting neither class. Delete the outer end of each bridge to isolate that region, impossible. This also covers two bridges sharing their middle site.

A component seeing only B needs no further treatment. In a component seeing B and at least one other class **every internal marked edge lies on a passage from B to the other classes**. Take a contact passage using the edge. If its contacts are in A and C, approach the interior from B inside U until first hit. Keep the continuation containing the edge, which is possible since the hit is a vertex and the indicated edge is internal. This proves the assertion.

## 4. A two-terminal reduction with no unlicensed internal color visit

For each component U in the last case put a vertex x for B and a vertex y for \(A\cup C\). Retain just U and the edges to those two names, simplifying duplicate incidences. Retain the real preimage of each chosen incidence. Add the formal edge xy. This graph J is simple and 2-connected. Deleting a name leaves U connected and reaching the other. After deleting a U site, every remaining component sees a name as above. Every x,y path avoiding the new edge opens to two different true names with the required types. It uses neither label internally. Thus it contains at most one marked internal edge and, when marked, has length through \(d+1\). No auxiliary incidence is counted as a marked edge. Every marked internal edge is still represented. There is no assumption of dyadic avoidance in J.

Root the [reduced two-cut tree](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces) of J at xy, retaining all real edges in the skeletons. The following two facts control the marked subtrees.

1. Every nonroot entering pair contains **exactly one** of x,y. If it contained neither, its nonempty open expansion would lie wholly in U, with no access to any contact except via the two ordinary poles. Indeed x,y occur together at the root, and their occurrences are connected. Such a pair would separate T. If it contained both, deleting x,y would separate U. More explicitly, a nontrivial side opposite the child would have an internal vertex in U unless it consisted of the single real edge xy. The latter cannot happen: the adjacent parent skeleton would need two links on x,y, so would be a bundle with a third link, and J has just one real xy. The child too has a nonempty interior. In particular, below a child retaining x, every further child retains x and never y, and conversely.
2. At any skeleton call a nonentering link active when it is a marked real edge or its child carries a marked edge. No entering-edge circuit can use two active links. Otherwise take a passage through the indicated mark in each child using 2-connectivity after adding its entering link. These choices lift together and the resulting terminal route extends up the ancestors by a common cycle through two links at each stage. This would violate §3. Thus a nonroot occurrence **cannot have both** a marked real edge and an active child. A polygon would use both, a bundle has no marked real edge since its poles include one name, and in a rigid skeleton the entering link and the active child meet at the retained name while the real mark misses it. A cycle through the three would exist by deleting that name.

Consider all occurrences containing a marked real edge. In the root there are at most two such edges, since in a rigid root they miss both ends of xy and a fixed edge is incompatible with at most one other in the independent case. Two meeting each other would give the incident-edge cycle instead. In a nonroot occurrence with poles \(x,u\) or \(y,u\) there are at most \(2+\Delta_F\) marked real edges. In a rigid skeleton, if one meets u all others must meet u too by the incident-edge argument. If none meets u there can be at most two by the same cut calculation as at the root. The polygon and bundle cases are immediate. By fact 2 all the nonroot occurrences containing real marks form an antichain in this component.

## 5. Root access to all of the remaining gates

Write u for the ordinary pole of one of the counted nonroot occurrences, say its other pole is x. Take in its represented side a passage from u to x through a real mark. Every simple y,u path in \(J-x\) can be prepended to this passage, in the direction starting from y. Indeed the open side of the occurrence can be entered only via u in this deletion. The resulting y,x path is simple, contains a mark and costs at most \(d+1\) by §3. Thus **every path in U from a fixed neighbor of y in U to u has length through \(d+1\)**. The opposite type of gate has the identical conclusion starting from a fixed neighbor of x. These are genuine U paths. In each type the same root works for every corresponding gate in that component.

Apply [the rooted count after suppression](root_targets.md#starting-from-an-already-reduced-graph) twice in \(T-V(P)\), using \(S=V(P)\) in X. If q counts the distinct gates over **all** these components,
\[
                 q\le O(d+3)\exp(O(\sqrt{1+d}+H^6)).
\]
To count repeated gates, delete P and all the gates in T. Each counted nonroot occurrence has nonempty interior with no further exit. It contains no other gate, by incomparability and localization to U. Thus each pays for a different component after the deletion. The number is \(O(d+3+q)\). There were also just \(O(d+3)\) original components. Combining §§2–4 shows
\[
                k\ll (d+3+q)(2+\Delta_F),
\]
which gives (1). The two rooted tests never estimate the maximum of an unmarked x,y passage by d. The restriction on marked ones and the forced presence of a name in every separating pair are both necessary for this proof.

[Finite controls](rooted_layer_check.py) and [receipt](rooted_layer_check.txt) verify the three-portion classifications, single-bridge tests, gated approaches and simultaneous weighted route bounds on small 3-connected examples. These do not test the earlier volume proof.

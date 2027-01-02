# Prescribing a graph of possible pairs in the signed joint test

2 January 2027 UTC. The number of marks in [the signed interval with many joints](path_marks.md) can be replaced by the **independence number of the graph of allowed pairs**. The paths obtained here can visit other marks. For example the allowed pairs can be all pairs of a common color. This is useful when the available exterior arms go to different vertices. A passage between two chosen arms at one vertex closes genuinely even if that passage visits other unused joints.

## 1. Statement

Let K be a connected simple dyadic-free graph of strict order below the numerical one-defect cutoff N. Let M be a subset of sites, with a simple graph P on them having at least one edge. Put
\[
 k=\alpha_{\rm ind}(P),\quad
 z=|\{v\notin M:\deg_K(v)<3\}|,\quad
 D=\min_{st\in E(P)}d_K(s,t),\qquad
                       c=\max(3,\operatorname{circ}K).
\]
Here \(\alpha_{\rm ind}\) denotes independence number. For an allowed pair \(st\in E(P)\) write \(E_K(s,t)\) for the greatest excess \(u-2l\) of an interval of integer prices of simple s,t paths. All paths in K are allowed for this definition. Use the actual connected comparison in [the large-link calculation](path_proper.md#2-a-long-link-paid-at-its-own-maximum), in particular its inputs at strict order. There is an absolute \(a>0\) such that for every fixed \(\epsilon>0\)
\[
             \boxed{\quad \max_{st\in E(P)} E_K(s,t)
                     \ \ge\ aD-\epsilon c-C_\epsilon(1+k+z).\quad} \tag{1}
\]
No upper bound on a longest terminal path is required.

We use the following form of [the connected comparison](path_proper.md#2-a-long-link-paid-at-its-own-maximum). At distance d in **any connected subgraph** with w sites below degree three, between any two prescribed sites,
\[
                       E\ge \eta d-\tau c-C'_\tau(1+w)            \tag{2}
\]
at one absolute \(0<\eta\le1\) and each fixed \(\tau>0\). Indeed the subgraph's own circumference is bounded by c. Its low count must be measured after the restriction. The case of a trivial connector uses the actual singleton price zero.

Suppose (1) fails with \(a=\eta/3\) and some fixed \(\epsilon>0\) along examples requiring \(C_\epsilon\to\infty\). The singleton at the closest allowed pair gives excess \(-D\), so
\[
                D\longrightarrow\infty,\quad z+k=o(D),
                  \qquad c\le R D,\quad R=(1+a)/\epsilon .
\]
Use a smallest by order connected induced subgraph F of K containing an allowed pair and having at most \(B=\lceil\sqrt D\rceil\) sites incident in K to its exterior. Call those sites J. The whole K is eligible. Choose any allowed pair s,t retained in F and a shortest path Q between them there, of length \(d\ge D\). Our purpose is to obtain a connection with only \(o(D)\) low sites to pay, even if F still contains many marks.

## 2. A bounded cut across every fixed gap

Fix \(0<\kappa<1\). In Q take a nonempty prefix A and nonempty suffix T with their closest sites separated by at least \(\kappa d\) edges. The maximum number of disjoint A,T paths in F is bounded independently of D. We give details since the price assumption in [the earlier rung argument](label_detour.md#3-rungs-and-long-returns) is changed here. We use just the full circumference bound and (2).

Suppose this number is unbounded on a subsequence. Trim paths to proper rungs between A,T, meeting them just at their different tips. The rungs cost at least \(\kappa d\) by geodesicity. Take a growing sublist in monotone order of the tips by Erdős–Szekeres, reversing one rail for that order if necessary. Give the sites of each rung its index in this order. On each rail use rank i from tip i up to but excluding the next, extending constantly on the two ends.

An additional path between ladder sites, otherwise missing the ladder, has rank displacement at most \(C=10+\lceil 2R/\kappa\rceil\). For a larger difference \(i<j\), approach the chosen ends on their respective rails, using just an end portion of their own rung if necessary. Alternate across the whole rungs with indices strictly between i and j, omitting the last if needed to finish on the required side. The additional path closes this route to one cycle of length at least \((j-i-2)\kappa d\), impossible. The alternating route has no repeated sites by the common tip order.

All but boundedly many rungs have open parts in **different** components W off the two rails. Indeed each rung sharing its component with another has, from its interior to a different rung interior, a first connection otherwise missing the entire ladder and the rails. The other index differs by at most C. The two same-side returns following these rung portions and that connection have summed length at least \(2\kappa d\). Use the longer. For indices separated by more than \(8C\) these returns have disjoint open parts. Two intersecting connecting paths would otherwise give a route between far-apart rung interiors with no other ladder site. Choosing indices away from the extreme ranks, the corresponding rail spans are disjoint too. On one common side we may install all these changes simultaneously on the cycle of the two outer rungs and the two intervening rails. Its length bounds the size of any such spaced list by \(R/\kappa\), proving the assertion.

For a component W with just one rung all contacts on either rail have rank within C of that rung by the same first-contact argument. Thus at each fixed \(\lambda>0\) only boundedly many such components have a same-rail return of length at least \(\lambda d\), internally in W. Otherwise space those indices and install many disjoint long returns on one side as before. Take a growing sublist with all same-rail returns in the selected W of length \(o(d)\) uniformly, by a slow choice of \(\lambda\downarrow0\). Omit the possible W meeting the interior of the gap of Q.

For each W we now have a connected open V with only two neighbors x,y in F and with approaches from A to x and from T to y of lengths \(o(d)\). To check this, form in W with its A contacts the core of all paths between different A contacts, including those contacts and no rail edges. At a single contact use that vertex alone. Form the analogous core at T. At each core every site has a path of cost \(o(d)\) to its own rail by the return bound. Each outside component has one joint in that core by [the return-core property](return_volume.md#2-the-entrance-set-and-its-return-core). The two cores are disjoint and nonadjacent by the prescribed gap. Take a component V off both joining them, found on a shortest connection in W with both sets of contacts restored. By the one-joint property its only two neighbors are one site in each core. The short approaches through these cores have no V visit. The resulting tests for different W are disjoint off A,T. This includes coincident feet on a rail, even when a foot is itself a boundary site of V.

Consider the connected induced graphs on \(V\cup\{x,y\}\). Except for at most one, \(V\) contains at most \(B-2\) sites of J by disjointness and \(B\to\infty\). In that case the new graph has at most B sites exposed to the rest of K. It omits the ordinary sites of the other selected W, so is strictly smaller than F. By minimality it contains no allowed pair. Thus it has at most k marked sites and at most \(k+z+B+2=o(D)\) sites low within the graph. The distance between x and y is at least \(\kappa d-o(d)\) by the two approaches. In particular there is no direct edge between x and y.

Apply (2) at these x,y, with \(\tau\) small depending on \(\kappa,R\). This supplies a true interval of excess at least \(\eta\kappa d/2\). Among the growing list choose two with both pairs of feet within coordinate distances \(o(d)\) on the respective rails, by compactness on division by d. Their two crossing intervals, their separate short approaches and the two intervening rail portions give genuine simple cycles of positive interval excess. Equal feet just omit the corresponding rail portion. The interiors of the two crossings are in different W and the approaches meet the rails only at their own ends. Such an interval contains a dyadic. This contradiction proves the bounded cut claim. Notice that even a long crossing containing some of the original marked sites was allowed. The isolated subgraph used **at most k** of them, not necessarily zero or one.

## 3. Keep both ends and drop the one possible exceptional component

Choose a fixed integer \(q>100/\eta\). As in [the bounded separator construction](label_detour.md#5-retaining-the-route-while-dropping-the-exceptional-component), use q−1 prefix-suffix gaps of radius \(d/(10q)\) about positions \(i d/q\) on Q for \(1\le i<q\), rounding by at most two sites. Apply §2 and Menger at \(\kappa=1/(10q)\). Let S be the union of the resulting bounded separating sets with **both** s,t. Then \(|S|=O(1)\), and every component of \(F-S\) has Q contacts in a span of at most \(2d/q+O(1)\). Indeed any longer span covers one of the prescribed gaps. At most \(|S|+1\) components meet Q by counting runs after the deleted sites.

For each meeting component V restore its actual F neighbors, a subset of S, taking the induced graph on these vertices and V. It is connected and proper, since other Q sites are missing by the span bound. Except for at most one component, \(|V\cap J|\le B-|S|\). For all such regular components the restored graph has at most B sites with an outside K incidence. Thus by minimality of F each contains at most k marked sites. Use S and all regular meeting components, with every edge on this set, as H. Every retained site outside S keeps its entire F star. The total number of H-low sites is at most
\[
                  z+B+|S|+(|S|+1)k=o(D).
\]
We did not charge all neighbors of any removed site separately.

If s,t belong to one component of H use (2) there. Otherwise let v be the first visit along Q to the t component and u the last earlier visit to the s component. There must be an omitted meeting component. The u,v interval of Q has length \(w\le2d/q+O(1)\), since both transitions between these two H components must use the one omitted component, and its Q span has that bound. The open u,v interval avoids the s and t components. Use (2) from s to u and from v to t in their respective components and retain just the Q connector between u,v. This is a single proper installation of two independent intervals on a simple s,t path in F. By Q geodesicity the two distances sum to at least \(d-w\). Thus in either case, taking \(w=0\) in the first,
\[
                      E_K(s,t)\ge \eta(d-w)-2\tau c-w-o(D).
\]
Take \(\tau>0\) so small that \(2\tau R<\eta/10\). Then \(E_K(s,t)\ge\eta D/2\) at large order, contradicting the failure of (1).

## 4. A consequence with different exterior vertices

Let G be a larger dyadic-free host of these actual graphs. Suppose that each site of M in K has a selected private arm to one of r vertices off K. The arms meet K just at their own starts, and meet one another only at common exterior ends. Suppose all these arms have intervals of signed excess at least \(a_0D_0\), where \(a_0>0\) is fixed and \(D_0\to\infty\). If \(c\le R_0D_0\) at fixed \(R_0\), then
\[
                   |M|>r\qquad\Longrightarrow\qquad
                          1+r+z\gtrsim_{a_0,R_0}D_0 .           \tag{3}
\]
Use all allowed pairs of sites with a common exterior end. There is a pair by the size assumption, and their graph has independence number at most r. Each such pair has K-distance strictly greater than \(2a_0 D_0\), or the simple connector with the two arm intervals would give a dyadic. Apply (1) with small fixed \(\epsilon\), using this lower distance bound. At the guaranteed pair, the core interval and its two real arms again cannot attain nonnegative total signed excess. This gives (3). The pair may depend on the incidence choices. Other sites of M are permitted as internal visits because their arms are not used.

This inference needs no comparison on a graph obtained by identifying exterior names. The [parallel core application](shared_colored_spread.md) uses the result with a bounded number of actual hubs and their full arm structures.

[Checks](shared_pair_graph_check.py) and [receipt](shared_pair_graph_check.txt) test separator trimming, exposure losses and diameter charges. The analytic inputs to (2) remain separate.

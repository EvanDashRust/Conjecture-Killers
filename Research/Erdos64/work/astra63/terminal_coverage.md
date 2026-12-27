# Exact terminal coverage at the finite minimum

This argument is independent of the stationary, packing, slot and growing-order results. Its final application is a finite interface with the successful sides. Let H attain the least order N with minimum degree at least two, at most one bivalent and no dyadic cycle. Minimize edge count second, prefer a bivalent third, and then minimize the sum of squared degrees as in [the shore argument](shore_forest.md). Let m denote the unrestricted minimum order. Use the genuine bivalent case with bivalent q, neighbors s,t, and \(B=H-q\). Thus s,t have degree three in H, every neighbor of a site of degree at least four is cubic, and \(B\) has no s,t path of length \(D-2\) for a power \(D\ge4\). See [terminal comparison](terminal_comparison.md#exact-reduction). The separate cubic branch is not subject to this argument.

Say a site \(x\in B-\{s,t\}\) is reached if in B there is a simple path from **one of** s,t to x of length \(D-2\). It is permitted to contain the other terminal. Equivalently there is a simple path of length \(D-1\) from q to x in H. We will record avoidances as well. Powers in different tests can differ.

## A same-order test at every high incidence

Let h have degree d at least five and choose **any** of its edges hu. Every x outside \(q,s,t\) with \(\deg_H x\le d-2\) is reached **avoiding hu**. In particular if the maximum degree is at least five, every cubic site outside the terminal pair is reached, with any one prescribed incidence at such a high site forbidden. The path can depend on the forbidden incidence.

Indeed remove hu and add qx. No loop or duplicate is possible. Suppose first \(x\ne u\). The switch of q and u between degrees two and three cancels in the square sum. Site h stays above degree three. Writing \(b=\deg_H x\), the net change is
\[
                      (d-1)^2-d^2+(b+1)^2-b^2=2(b-d+1)<0.
\]
The order, edge count and one-bivalent status are unchanged. Hence there is a dyadic. If \(x=u\), the operation gives minimum degree three, with h still of degree at least four. Delete one further edge at h. At most one bivalent results, and the edge count has strictly decreased from H. Thus already before that further deletion there is a dyadic. In both cases every dyadic must use qx because all other edges are old. It opens to exactly the required path in \(H-hu\).

The same deletion supplies a **second root**. In \(H-hu\) the bivalents are q and u. To any x distinct from q,u,h, of old degree at most \(d-2\), and not adjacent to u, there is a u,x path of length \(D-1\) avoiding hu. Add ux instead of qx above. Now q stays bivalent, u returns to degree three, and the square decrease is the same. Equivalently one of the two other neighbors of u starts a path of length \(D-2\) ending at x in \(H-u\), with the starting neighbor chosen by the witness. For x=q when u and q are not adjacent, the q,u case follows from the preceding extra-deletion argument. Thus for every h the constraints are simultaneous for every one of its incident edges, without claiming mutually disjoint witnesses.

For any two vertices a,b not joined by an edge, adding ab and deleting two different edges ac,bd with c,d high and distinct, or \(c=d\) of degree at least five, also forces an a,b path of length \(D-1\) avoiding **both** edges. Here a,b are cubic in H, keep their degrees, and q is unchanged. The high sites stay full and the edge count drops by one. In particular two nonadjacent neighbors of the same site of degree at least five have such an odd return missing their two incident spokes. This does not ensure the return avoids the high vertex internally.

## What a missed site would force

If x is missed, then \(G=H+qx\) is an actual unrestricted example on N sites by the same opening test. Hence \(m=N\). In particular \(m>N\) suffices for reachability of **every** nonterminal. Further, every proper nonempty vertex set U in G has truncated deficit
\[
                         \sum_{w\in U}(3-d_{G[U]}(w))_+\ge2.       \tag{1}
\]
A smaller deficit is an earlier one-defect witness. The following restrictions on a missed site hold simultaneously.

* Distinct high sites of G cannot be adjacent unless they are the only two and both have degree four. Otherwise deleting their edge leaves minimum degree three with a high site, so another edge deletion there leaves at most one bivalent and strictly fewer edges than H.
* No two high sites in G have a common neighbor. If that neighbor is cubic its removal leaves at most one bivalent, contradicting (1). A high common neighbor violates the preceding adjacency rule.
* Consequently if x was cubic in H, its distance in H to every old high site is at least three, except possibly for adjacency to a single old high of degree four when there is no other old high. If H already has two high sites with a common neighbor, coverage is complete. The same-order test further forces \(\deg_H x\ge\Delta(H)-1\) when \(\Delta(H)\ge5\).

This separates the equal-order issue from the asymptotic problem. It makes no assumption that N is strictly smaller than m.

## Deleting a whole side

Suppose \(\varnothing\ne S\subseteq V(H)-\{q,s,t\}\) and \(H-S\) has minimum degree at least two with **at most one** bivalent besides q. By minimality there is exactly one other bivalent, say w. For every \(x\notin S\cup\{q,s,t\}\) the required path exists in \(B-S\). Add qx to \(H-S\). Only w can remain bivalent and the order is smaller. Open the forced dyadic at qx. This comparison has no degree-square or maximum-degree hypothesis. In particular two vertex-disjoint such S suffice to cover all nonterminals. For each x the witness can avoid **any one** of the sides missing x.

In \(H-S\) the same comparison at w gives a \(D-1\) path to every nonneighbor other than w. When \(|S|\ge2\), adding a fresh two-edge connection between q and w also gives an exact \(D-2\) path **from q to w** in \(H-S\). The new vertex is the only bivalent and the order is \(N-|S|+1<N\). The cycle has to traverse the new vertex. This last price has different endpoints from the original problem.

Here is how the test applies to a [successful block](successful_block.md) when it occurs inside the actual H. Use all its physical expansions. Suppose the interior U off its entry v has all its incidences, with exactly two edges to v and one each to the two distinct high labels y,z. Suppose \(q\notin U\cup\{v,y,z\}\), v is distinct from the labels and has at least one further incidence. No growth condition is necessary.

1. The degree of v in H is three or four. If it were at least five, deleting U would leave H with just the old defect, impossible.
2. If v has degree four use \(S=U\). Now v is the extra bivalent. If it has degree three use \(S=U\cup\{v\}\). Its former outside neighbor w loses one incidence. If \(w=q\), prune the resulting leaf q, giving at most one bivalent in a smaller nonempty graph. If w is y or z, that label pays for two lost edges. A label of degree four becomes the extra bivalent itself, and degree at least five leaves no extra defect. For a different high w there is no extra defect, impossible. Otherwise w is an ordinary cubic vertex and becomes bivalent.
3. More explicitly for the degree-four entry case, the labels lose just one edge each. For the degree-three entry case the extra loss at w is counted in addition to the two label losses. In all permitted cases q retains both neighbors, hence S misses s and t. The test applies. For labels of degree at least five the degree-three entry must lead to an ordinary cubic neighbor distinct from the labels.

In the degree-three case the edge vw is the only connection of v outside the side. If \(w=q\) the other neighbor of q survives, since no other site of U can be adjacent to q. This also verifies nonemptiness in the pruning argument. If the side is found inside a *new* folded body, the exterior conditions in H must be checked again before using this test.

## Many sides and the exterior price

For disjoint removable sides with distinct extra bivalents \(w_i\), take any three for which deleting their union keeps minimum degree two with exactly the defects \(q,w_1,w_2,w_3\). This simultaneous condition follows, for example, for disjoint supports with disjoint extra bivalents outside all three supports, each losing only its specified incidences, and all shared labels still full. Add a single new vertex and join it to the three \(w_i\). The order strictly decreases and q is the sole bivalent. Hence at least one pair of extra bivalents is connected in the common exterior by a path of length \(D-2\). The new simple cycle uses exactly two spokes. For a family of k sides where every triple qualifies, make the graph of pairs admitting such a path avoiding their two sides. Its **complement is triangle-free**, so at least
\[
                        {k\choose2}-\lfloor k^2/4\rfloor
\]
pairs are hit. For the bound, adjacent vertices in any triangle-free k-site graph have degree sum at most k. Summing gives \(\sum d_i^2\le k|E|\), and Cauchy gives the assertion. Each triple has a hit avoiding its third side too. There is no claim of one path avoiding all k sides.

## The exact remaining alignment

A hit to x is a genuine physical occurrence of the requested number of edges. It is **not** a hit between s and t. For instance suppose a path of length \(D_1-a\) from s and one of length \(D_2-b\) from t are vertex-disjoint, with a simple joining path of length g between their other ends, internally disjoint from both. A solution follows precisely when
\[
                       D_1+D_2+g-a-b+2
\]
is a power of two. In particular two hits with \(a=b=2\), the same power and a two-edge connector work. The comparisons above do not force opposite terminal choices, the same power, or the required disjointness. Even in a common exterior they must be established before using this criterion. The no-defect cubic branch also remains.

## A physical control for the compatibility gap

Take the cycle on \(0,1,\ldots,18\) in that order and add the six chords
\[
              1\,12,\quad 2\,8,\quad 3\,17,\quad
              6\,8,\quad 8\,14,\quad 13\,18
\]
where each space separates the two endpoints. Take \(q=0,s=1,t=18\). This is a **negative control with eight extra bivalents**, not a counterexample. The full graph has every cycle length from 3 through 19 except 4, 8 and 16. Removing q leaves a 2-connected B whose s,t path spectrum is **every** integer from 3 through 17 except exactly 6 and 14. Nevertheless all sixteen auxiliary sites are reached from **both** terminals, allowing the power to differ, and all sixteen are reached at price 14 from at least one terminal. Even deleting **any one edge of B** leaves all sixteen reached from the union of the two starts.

At price six there are 18 vertex-disjoint opposite-terminal path pairs, counted one choice at a time. None permits a simultaneous fresh two-edge join. At price fourteen there is no disjoint pair. So the spectrum, two-sided coverage, arbitrary single-edge avoidance in the union, and some same-price disjointness together still do not imply the required hit. Any application to a minimum needs an additional argument, for example using full degrees at precisely the sites where this example is deficient.

[The fixed-graph check](check_coverage_control.py) counts paths both by depth-first enumeration and by summing multiplicities of subset and endpoint states. It also counts simple cycles independently up to orientation and tests the joining condition. Run `python -B check_coverage_control.py` for [the receipt](check_coverage_control.txt). These are finite computational facts.

Run `python -B check_terminal_coverage.py` to exercise [the finite moves](check_terminal_coverage.py) and compare [the receipt](check_terminal_coverage.txt). The test graphs may have dyadics and are not presumed minimal. The checks concern degree budgets, exact openings and price alignment, independently of the minimality arguments.

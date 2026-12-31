# A quantitative version of the free-terminal test

31 December 2026 UTC. Written finite lemma, using the [free-walk calculation](rounded_walk_transfer.md) and [the even length interval theorem of Liu and Montgomery](hub_links.md#packing-paths-of-a-given-number-of-links). There is no order comparison. The aim is to handle a **variable** local order s with exceptional cost quasipolynomial in s, although the number of terminal maps and the number of underlying graphs can be much larger.

## 1. Statement

Fix \(L\ge4\) and \(0<\nu<1\). Use \(\rho=49/100\) and the nonnegative cost function
\[
             \psi(j)=\max(0,2-\lceil j/2\rceil).
\]
In a finite simple dyadic-free graph G assume the following two exclusions at all orders.

* No subgraph of minimum degree at least two has at most two bivalents.
* In each connected subgraph B of minimum degree at least two and order a,
\[
           \rho\sum_{v\in B}(d_B(v)-L-a^\nu)_+ < b(B),
                                                                  \tag{1}
\]
where \(b(B)\) counts its bivalents. Any stronger exclusion, including a smaller degree threshold, suffices.

On a connected subgraph of order at least three, even with leaves, the sum of
\[
             \psi(d)-\rho (d-L-a^\nu)_+
\]
is positive. Indeed peel leaves in a cyclic component. At fixed threshold the neighbor's cost increases by at most one and the leaf paid one. The threshold can only decrease as the order falls. On a tree use the lower bound \(2-\lceil d/2\rceil\) at each site, whose sum is positive. The argument also allows using the same larger order parameter a on several components.

Let Y be any subset of G and assign to each of some vertices off Y one actual edge to Y, recording its destination label. Call those vertices marked. Fix an integer \(s\ge3\). There is a set T off Y with
\[
                    |T|\le \exp(O_{L,\nu}(\log^5(2s)))\,|Y|       \tag{2}
\]
such that the following tests hold simultaneously. A pattern is a connected subgraph of \(G-(Y\cup T)\) of order at most s. Within a pattern take a connected subgraph U and a list of distinct marked positions. Prices between positions are lengths of simple paths in the pattern plus two for the recorded edges. Auxiliary positions may be outside U if not selected for cost. For a selected list S in U put
\[
                 P(U,S)=\sum_{v\in U}\psi(d_U(v)+{\bf1}_{v\in S}).
\]

1. If each pair of positions has a nonconstant price menu of difference gcd one or two then \(P(U,S)\ge\rho |S|\).
2. Designate at least one helper in the list. Suppose each helper has this difference gcd with every other position, and any three ordinary positions lie on some common simple path of the pattern, in some order. Either the same inequality holds with the whole selected list, or the ordinary positions have two nonempty private classes A,B and possibly some common positions. All helpers are common. One may retain the larger private class and all common positions, and the inequality \(P(U,S')\ge\rho |S'|\) holds on the resulting selection \(S'\). For some h and potentials \(\phi_i\) modulo h,
\[
 \begin{gathered}
       h\ge7,\qquad h\ne10,\qquad h/\gcd(h,2)\ge4,\\
       2(\phi_i-\phi_j)=0,\qquad
       p\equiv\phi_j-\phi_i\pmod h\quad
       (i\in A,\ j\in B,\ p\text{ any price on that pair}).
                                                               \tag{3}
 \end{gathered}
\]
The two private classes obey the same adjacency and spacing restrictions as [the qualitative version](rounded_walk_transfer.md#4-at-most-two-private-classes-on-a-path-or-in-a-block), provided no marked pair is two steps apart. They also allow the centered modulus-twelve exclusion of [the string argument](rounded_leaf_barrier.md#4-short-bivalent-strings-and-cycles) under its stated menus.

For later use one may require no distinct marks joined within the remaining graph by a simple path of length two or six. Indeed on the original labels take maximal families of extensions of such paths by their two designated edges. At a common label there is already a dyadic. Off-label disjointness allows at most one per label pair at each fixed power and gives a simple dyadic-free projection. Its edge count is \(O(|Y|)\) by the same average-degree theorem. Add these interiors to T.

## 2. Disjoint patterns and the first directed graph

It suffices to bound any vertex-disjoint list of putative failing patterns, each with its own U, positions and test, by the right hand side of (2) up to an extra power of s. In fact a maximal such list is a hitting family. Take one witness test per member and index its positions by distinct integers between 1 and s. Each member gives a tuple of actual labels in Y. No fixed equality pattern or common underlying graph is needed.

On Y put an undirected edge when a pair of different images of a required variable pair in one tuple occurs. This graph has degeneracy \(s^{O(1)}\). To verify, restrict to any subset of Y, fix the two position indices, keep one witness per unordered pair, and thin to one common minimum price m, losing at most \(s+2\). Distinct retained edges now use distinct patterns. There is a polynomial bound on average degree in this last graph.

Here are details of that bound to avoid any exponential dependence on the number of menus. A simple cycle with j links independently offers the sum of j menus of diameter at most \(R=s+2\), each of minimum m and difference gcd one or two. For \(j\ge 100 R^3\), all even increments between \(10R^3\) and \(j-10R^3\) above \(jm\) are possible. Indeed discard temporarily menus having any positive difference seen in fewer than \(5R\) menus, losing fewer than \(5R^2\). Use one remaining menu's differences as in [joint adjustment](bounded_star_piece.md#2-joint-adjustment-from-small-menus-without-a-common-difference). Take a difference h and a list of further differences dropping its running gcd to g, one or two. At a drop from \(h_i\) to \(h_{i+1}\) use \(h_i/h_{i+1}-1\) separate supports at that difference, at most \(h-1\) supports altogether. Reserve \(3R\) more supports for h. These selections can use the original menu list. Using one price pair per reserved support costs at most \(4R^2\) above the overall minimum. The drops give representatives of all multiples of g modulo h between zero and \(R(h-1)\). The h copies therefore fill all multiples of g in \([Rh,3Rh]\). For \(g=2\) and an odd baseline, first use one mixed-parity unreserved menu if available, as in the cited argument. If none is available, any one of the discarded or unreserved mixed menus would suffice. To make the parity automatic, **before choosing supports** set aside one arbitrary mixed-parity menu when one exists, then run the discard and allocation on the rest. When there is no mixed menu, all prices on each support agree in parity so the baseline differs from \(jm\) by an even number. When one exists, rounding the interval inward by at most R at one end makes the interval integral by two opposite-parity translates. The resulting width is at least R. If g is one the interval is already integral of width at least \(2R\). Restore all other menus by overlap, first handling any mixed menu if still necessary. Each adds at least one to the upper increment, and these lower and upper losses fit within \(10R^3\).

By the quoted [Liu–Montgomery theorem](hub_links.md#packing-paths-of-a-given-number-of-links), at sufficiently large polynomial average degree every even length from \((\log X)^8\) to X occurs for some \(X\ge 10^6 R^{10}\). Take a dyadic D between \(mX/4\) and \(mX/2\). Choose an even j near \(D/(m+1/2)\) so that the even increment \(D-jm\) lies in the displayed range. This j is in the guaranteed interval, and the simple cycle on actual distinct labels lifts to a physical dyadic, impossible. This proves the degeneracy assertion.

Orient by a degeneracy ordering, obtaining a directed graph \(E_0\) of polynomial outdegree. For each required pair the labels coincide or are joined by an arrow in this graph. A length-zero path in any directed graph will always count for reachability.

## 3. Adding the forced arrows

A test uses at most \(J=100\lceil\log_2(2s)\rceil\) ordinary position indices and one helper index k. It specifies a strongly connected directed graph of proposed **free steps** on the ordinary indices, with at least two indices. Every step has a nonempty list of prescribed prices. We need at most \(J^2\) prescribed prices altogether. Specify also the initial and final ordinary indices and one terminal-to-helper price at each. Call the test successful if **some** directed walk of positive length from initial to final, with the two terminal prices added, is dyadic and takes fewer than
\[
                           H=(100sJ)^{12}
\]
steps. There are \(\exp(O(\log^4(2s)))\) possible tests, since the choices of indices, graph and prices have this bound. Individual walk words do not need to be counted.

Consider one successful test and only the tuples having all its indicated positions and prices available. Require additionally that each tested label has a direct \(E_0\) arrow to the helper label and is different from it, and that prescribed step endpoints have different labels. Work separately for each actual helper label z. Whenever, for some free step \(i\to j\), a remaining i label x has fewer than \(2H\) remaining j labels in tuples at x, put arrows from x to all of them and remove those tuples. For this fixed test, x can be involved for at most \(\deg^+_{E_0}(x)\) different z. At each z it is erased at most once per ordered pair of indices. Over all tests the directed graph E consisting of these arrows and \(E_0\) has
\[
                     \max\deg^+(E)\le\exp(O(\log^4(2s))).        \tag{4}
\]

No tuple can survive this deletion in one of the tests. If it did, take its required initial label and follow the successful word on fresh labels and fresh tuples of this group. At each step at least \(2H\) different next labels are available, enough to avoid all used labels and all choices contributed at this step by used tuples. There are two further fresh tuples available, one at each endpoint, using the helper with the same label z. This follows from the outgoing free step at each endpoint. The two closures and all the steps use different patterns. Labels along the path are distinct, z is outside the path, and no alternative in one pattern has to coexist with another. This is a physical simple dyadic cycle.

Thus, in every tuple meeting a successful test's specifications, at least one of its proposed free arrows is an actual E arrow.

We give details on the small arithmetic witnesses used with this conclusion. In a strongly connected graph on at most J indices with prices at most \(s+2\), let h be the gcd of the weights of nonempty closed walks. At any fixed base the same gcd is generated by closed walks of weight at most \(3J(s+2)\). Indeed use simple directed cycles and precede and follow each by fixed simple paths to and from the base, also testing their concatenation without the cycle when nonempty. If \(h\in\{1,2,3,4,5,6,10\}\), use two helper prices at that base whose sum gives a recurrent dyadic residue modulo h, possible by [the small residue calculation](rounded_walk_transfer.md#3-free-walks-with-a-common-label). These two prices are all the test has to prescribe on the helper. Every multiple of h beyond \(h(3J(s+2))^2\) is an available closed walk cost. After dividing by h, take a generator and use shortest combinations of the other generators modulo it, then fill by that generator. A suitable dyadic above this bound plus the two prices can be chosen within a fixed factor, using the periods at 3 and 5. The test is successful with the stated H. The same applies at \(h=12\) when a sum of two terminal prices, possibly with one specified initial step, has residue four or eight modulo twelve. Use the closed walk at the initial index and append the specified step when needed.

## 4. Finding one or two controlling labels

For now call a list controlled if its labels can all be reached **within six E steps** from one label of Y. In the first test of §1, the distinct labels form a clique in the original graph. The earliest in the degeneracy ordering already controls all of them.

For the second test let W consist of ordinary positions whose labels have a direct \(E_0\) arrow to every helper label and do not coincide with any helper label. The helper labels form an oriented clique. If W is empty, the earliest helper label reaches all the positions within two steps. Otherwise each position of W reaches all positions outside W within two steps. In W there cannot be three positions with pairwise different labels having no E arrows among them. Use all six directions as free steps, prescribing the prices on the sections of one common simple path through the three positions, also its outer-pair price. At any closed-walk gcd h the two-way steps give potentials as in [the walk proof](rounded_walk_transfer.md#4-at-most-two-private-classes-on-a-path-or-in-a-block). Differences are killed by doubling, so the prices telescope regardless of the direction used. The two shorter sections have summed price the third price plus two, forcing \(h\mid2\). This would be a successful test with any helper, impossible.

Every finite directed graph has an independent set reaching every vertex in at most two steps. For a proof remove one vertex x and all its outneighbors, then take such a set in the remainder by induction. If some selected vertex points to x, x and all its outneighbors are reached in two steps. Otherwise append x. Apply this to the distinct labels in W. We have either control or two representatives X,Y in W reaching all of W in two steps. Here X,Y stand for two **positions** with distinct labels. If either reaches the other in at most four steps the whole list is controlled.

Suppose there is no such control. Call positions outside W common, and also those in W reached in two steps from both representatives. Of the remaining positions write A for those reached from X and B for those reached from Y. If \(i\in A\) has a different label from X it must have an E arrow to X. Otherwise the free steps
\[
                        X\leftrightarrow Y,\qquad
                    i\leftrightarrow Y,\qquad i\to X
\]
all lack E arrows. Indeed \(Y\to i\) would make i common and \(i\to Y\) would give control. Use one common path on these three positions and its same section prices on the indicated directions. The two-way steps connect all three, and the potentials again give \(h\mid2\). A successful test is impossible. Reversing roles gives the corresponding arrow to Y from every B label other than its own. Consequently there is no common label or E arrow **between** A and B, since otherwise one representative reaches the other in at most four steps. Either representative controls its own class and all common positions.

## 5. A single congruence on all the private pairs

Use all free steps between A and B, in both directions, with all corresponding prices. Let h be the gcd of all closed-walk costs. This h can already be witnessed on a test of the size in §3. Here are details independent of the size of the position list.

All costs on two-step closed walks and four-step closed walks generate h. Indeed longer simple cycles in a complete bipartite graph can be split by a chord used in both directions with the same price. Its two-step cost is then subtracted. Nonsimple closed walks split at repeated positions. Start with any two-step cost, at most \(2(s+2)\). Add a generator each time the running gcd can drop, so there are at most \(1+\lceil\log_2(2(s+2))\rceil\) selected walks. Use their indices and prices and add both directions, with one available price per missing direction, to connect this list as a complete bipartite graph on those indices. This stays within the stated J and price budget, and extending in this way preserves the gcd. A desired pair with a particular price can also be included within those bounds.

If h is in the small excluded list of §3, use the helper prices there. No actual E arrow between A and B exists, contradicting the forced-arrow result. The centered modulus-twelve exclusion uses the same reasoning, including the specified pair and the helper in the central branch. Thus (3) holds on the whole bipartite graph, by potentials defined from path weights modulo h exactly as in the qualitative proof. It implies the stated spacing and adjacent-position tests by doubling and subtraction. In particular the potentials can vary **within** a private class.

## 6. Paying for controlled lists

Each disjoint failing pattern supplies a controlled selection of t positions inside U with \(P(U,S)<\rho t\). Here \(S\) denotes that selection. In fact if the entire list is controlled use its required selection. Otherwise the classes just constructed have all the asserted geometric properties and the larger class with the common positions is controlled by one representative. Failure implies this choice violates the cost test too. In either case \(P(U,S)-\rho t\le-1/100\) by integrality.

For any one determining label the actual reached set has order at most \(D=\exp(O(\log^4(2s)))\) by (4). If p tuples use this label, retain their U's with the specified edges to the reached set. Use every distinct reached site just once. The total order is at most \(ps+D\). The sum of the costs of §1 at this order is bounded above by
\[
                -p/100+D\big(2+\rho(L+(ps+D)^\nu)\big).
\]
Indeed the internal cost is at most the sum of the P values and all \( \sum t\) selected edges contribute to the reached-site degrees. For \(p\) larger than a fixed polynomial in \(D,s,L\) depending on \(\nu\), the display is negative. Some connected component would have negative cost, impossible by §1. A singleton or an edge cannot have negative cost. This proves the requisite bound per determining label, hence (2) by a maximal disjoint selection of failing patterns.

It is essential here that the size estimate is for the union of possible **labels**. We do not enumerate arbitrary maps on s positions. Requiring an identical whole tuple would lose the quantitative bound. Every use of (1) still concerns one real subgraph with its true internal degrees.

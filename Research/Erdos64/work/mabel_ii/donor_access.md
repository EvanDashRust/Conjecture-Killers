# A fixed packing of actual cycles on one adjustable circuit

1 January 2027 UTC. The packing is fixed before any buffers, connectors or endpoint choices. The exits on a selected cycle can be chosen later. The proof combines the original physical donors of [Pass 738](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-738.md) and [Pass 740](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-740.md) with [disjoint maximal closures](../astra63/minimum_star_piece.md#3-counting-the-lost-sites-once), [short entrances](../astra63/expander_entrances.md) and [modular chain closure](../astra63/robust_two_step.md). The new points are persistence for a **specified** extremal packing, the extra arc pair in the alternating obstruction, and the construction that releases temporary buffers as the chain grows. This is a circuit selection argument. No radial estimate is assumed.

## 1. The positive theorem

For a finite simple graph K write
\[
           Z(K)=\sum_{v\in V(K)}(3-d_K(v))_+ .
\]
Fix \(p>1,\ 0<\kappa\le1/4\). Put \(f(s)=\kappa/(1+\ln s)^p\). Suppose K has order u, is free of squares and octagons, and
\[
     Z(K)\le uf(u),\qquad Z(K[S])>|S| f(|S|)\quad
                        (\varnothing\ne S\subsetneq V(K)).
                                                               \tag{1}
\]
For this section suppose K is induced in a 2-connected graph of maximum degree three. In fact containment as a subgraph suffices. Set
\[
    t=\left\lceil\kappa^{-1}(1+\ln u)^{p+2}\right\rceil,
    \qquad Q=t^4 .
\]
For all sufficiently large u, let B be the unique block of K with more than \(u/2\) vertices, whose existence is proved below. Take
\[
           g=2\lceil\log_{3/2}(|B|+1)\rceil+1.
\]
Fix **any** maximum-cardinality packing of vertex-disjoint induced cycles of length less than g in B, breaking ties by minimum total length.

For **each** multiple of four P in
\[
                         10^6 Q^2\le P\le u/t^{12}                 \tag{2}
\]
there is a simple cycle of length P in K containing at least \(P/(2Q)\) adjustable sections from different members of that one packing. Each section is an arc between two ports, interchangeable with the other arc of the same donor, changing its length in absolute value by 1, 2 or 4. All choices can be made simultaneously. Every selected donor is an innermost member of the original packing with connected exterior in B. Its two chosen exterior neighbors have degree three in B. The selected donor bodies are at pairwise graph distance at least three in K. Their labels are thus distinct across donors and have no edges into other selected donors.

In particular this **positive** assertion in the subcubic case does not need a minimum counterexample, a denial of powers above eight, or a one-defect comparison. For a dyadic-free cubic true minimum it bounds the size of the inclusion-minimal core (1), since (2) includes a power of two for large u. It gives no lower bound making that core large. We will also give a version at higher degrees in §8.

## 2. Persistence of the central block

For a nonempty set of \(s\le u/2\) sites with h exterior neighbors, assume \(h\le s/2\). Comparing the set with its neighbors adjoined and its complement in K, only the h sites can cost additional deficit, at most six each. Thus
\[
       6h> (s+h)f(s+h)+(u-s)f(u-s)-uf(u)
                    \ge s(f(3u/4)-f(u)).
\]
The derivative bound gives expansion at least \(1/t\) for large u. This is the [truncated deficit extraction of Pass 740 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-740.md).

We use two elementary facts from [entrances §2](../astra63/expander_entrances.md#2-two-elementary-expansion-facts). For expansion at least \(c/t\) on an order \(u-o(u)\) graph, with c a fixed positive constant, deletion of h sites with \(ht^2=o(u)\) permits further pruning of \(O(th)\) sites to retain half the expansion. Always prune afresh from the indicated graph. Also after these h deletions the original remainder has a giant missing \(O(th)\) vertices including the deletions, with diameter \(O(t(h+\ln u))\). A pruned graph itself has diameter \(O(t\ln u)\). A giant means the unique component containing more than half the order before deletion.

Consider any induced \(J=K-D\) of expansion at least \(1/(8t)\) with \(|D|\le Pt^8\). Include the case \(D=\varnothing\). Write \(d=uf(u)\) and
\[
                       L=1/f(t^3)=O_{\kappa,p}((1+\ln\ln u)^p).
\]
In the subcubic case \(Z(J)\le d+3|D|=O(d)\). A nonempty set of at most \(8t\) vertices of J with at most one exterior neighbor must contain a low site of J, meaning degree below three. Otherwise all its original ambient incidences are present and the one possible exterior neighbor separates it from the rest of the ambient graph.

Here is the central block argument for this J. Take the maximal nonempty sets of at most half its order with at most one outside neighbor. They have at most \(8t\) sites each. They are disjoint by submodularity of the exterior neighbor count, since a nonempty intersection has at least one neighbor and the union has size below half. Two different sets cannot be adjacent, or their union would have no outside neighbor. Nor do they share their single attachment. The sets need not be connected. For such a set W and its exterior neighbor x, (1) gives
\[
         |W|/L < Z(K[W\cup\{x\}])\le Z_J(W)+3\le4Z_J(W),
\]
where the subscript restricts the sum of deficits in J to the indicated sites. Thus these sets together have size \(O(Ld)=o(u)\). The remainder \(B'\) is connected, as no simple path between surviving sites can use a removed set. If a vertex of \(B'\) cuts it, some component enlarged by the removed sets attached there has size at most half of J. It would itself be one of the eligible sets, impossible. Therefore \(B'\) is the large 2-connected block and
\[
               |K-B'|=O(Ld),\qquad Z(B')\le4Z(J)=O(d).            \tag{3}
\]
Indeed only the attachment of each removed group can lose further degree. For \(D=\varnothing\) this proves existence of B. Every other \(B'\) lies in B, since two 2-connected subgraphs of K sharing at least two vertices lie in the same block.

The expansion of \(B'\) is \(\Omega(1/t)\). For a set of at most half of \(B'\) adjoin the removed groups attached to that set, with unchanged exterior in J. If this enlargement exceeds half of J, its complement has order at least the order of the original set in \(B'\). Remove also the exterior Y from that complement. The resulting set has exterior contained in Y and size at least the original size minus \(|Y|\). The expansion of J in either case gives the claim.

## 3. Inner donors survive even if the old packing is cut

The fixed packing covers \(\Omega(u)\) sites. Indeed delete its cycle edges in B. All covered sites now have degree at most one. The remainder has girth at least g, since an uncovered shorter cycle would contain an induced one. Its average degree is less than \(5/2\) by the [irregular Moore argument in Pass 737 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-737.md). Starting with degree sum at least \(3|B|-Z(B)\) and paying two per covered vertex proves the assertion.

Pass to any \(B'\) of §2. A packed cycle is intact if all its vertices survive in \(B'\). At most \(O(Ld)\) cycles are broken, costing \(O(gLd)=o(u)\) original packed sites. Mark in \(B'\) the following sites.

* All its low sites and all their neighbors. This costs at most \(3Z(B')\).
* On broken cycles mark the surviving neighbors **along that cycle** of each lost vertex. This costs at most \(2|B-B'|\). In particular each surviving fragment contains a mark.

The total is \(O(Ld)\). For each intact C put \(R_C=C\cup P_C\), where \(P_C\) comprises the small components of \(B'-C\), excluding its giant. The set \(R_C\) is connected and of order \(O(tg)<t^3\). These sets are nested or disjoint. If a second cycle lies in \(P_C\), the giant outside \(R_C\) survives in the second deletion and so does C connected to it. Thus the second closure is strictly inside \(R_C\). If each cycle lies in the other's giant, either connected closure misses the other cycle and lies wholly in that other giant.

The maximal closures are disjoint. Every site in \(P_C\) retains all its \(B'\) neighbors inside \(R_C\), so
\[
                       |R_C|<L\big(3g+Z_{B'}(P_C)\big).            \tag{4}
\]
Consequently **all maximal closures hitting a mark**, including all their nested descendants, have total order
\[
         O\big(L(gLd+d)\big)=o(u)
\]
since \(p>1\). Marking entire fragments instead of their endpoints would lose a logarithm. The unmarked maximal closures still contain \(\Omega(u)\) packed sites. Each has size at most \(3Lg\) by (4). Choose an innermost intact cycle in each. We have \(\Omega(u/(Lg))\) such choices.

For each one, \(P_C\) contains no intact donor and no surviving fragment of a broken donor. Indeed a fragment entering it must stay there by connectivity off C, and would carry a mark. Thus the pocket is clear of the **whole original packing**, and every site in \(R_C\) is full in \(B'\). Every shorter replacement of C inside \(R_C\) and every additional cycle of length less than g in the pocket would contradict the original extremal choice, taking a shortest induced cycle on the proposed sites. Here \(B'\) is induced in B.

In fact \(P_C\) is empty. This is the clean special case of [Pass 740 §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-740.md), which applies by the preceding paragraph even though the surviving family need not be extremal in \(B'\). To recall the argument, each pocket site has at most one C neighbor by shorter replacement or the square test on a triangle. The sites with a C neighbor induce maximum degree one. For cycle size at least seven even adjacency shortens. At six the neighbors of adjacent sites are antipodes, so a two-edge path would create a square. At five two successive steps at distance two on C either return or have endpoints adjacent on C, giving a square or an octagon using the long arc. On a triangle adjacent sites need the same neighbor, again precluding a two-edge path. For \(w>0\) pocket vertices and v attachment sites the pocket edge count e thus satisfies
\[
                        2e\ge3w-v,\qquad e\ge 3v/2 .
\]
Hence its average degree is at least \(9/4\). But its girth is at least g and \(w=O(tg)\), so the same Moore bound gives average at most \(2+o(1)\), impossible.

We can insist that C was already innermost with connected exterior in B. Use all preceding arguments first in B itself. Alternatively, any intact C just obtained that had a nonempty old pocket has lost at least one vertex of that pocket. Indeed the new giant still meets the old one, so a surviving old pocket vertex cannot enter the new giant. The chosen cycles are pairwise incomparable also in B, since containment of an intact descendant would persist. Thus the old pockets just charged are disjoint, costing at most \(|B-B'|=O(Ld)=o(u/(Lg))\) exceptions. No such pocket remains for the others. We have proved the claimed supply independently at every stage.

In the subcubic case we may further exclude any C at K distance at most two from a previously used donor. At most \(O(Pg)=o(u/(Lg))\) members of the original packing are excluded if there have been \(O(P)\) uses, by bounded degree and disjointness.

## 4. A fourth step when the parity classes are separated

Fix one of the surviving choices in §3. Put \(R=B'-C\), connected. Every site of C has a neighbor in R because C is induced and its sites are full. For \(z\in R\) put \(K_z=R-G_z\), where \(G_z\) is the giant in \(R-z\). This is the giant after deleting C and z from \(B'\), so \(|K_z|=O(tg)\) and \(G_z\) has diameter \(O(t\ln u)\). Each \(K_z\) is connected, including z and all the small components at z. As in [entrances §5](../astra63/expander_entrances.md#5-two-entrances-or-a-smaller-through-piece), these sets are nested or disjoint. If w lies in \(K_z\), the giant outside it survives removal of w. If neither defining site lies in the other's set, the two connected sets lie in opposite giants.

Say that a C site is blocked by a maximal \(K_z\) if every one of its R neighbors is there. It has at most one such blocker. For \(s=|C|\) try pairs with cyclic displacement \(j=\lfloor(s-1)/2\rfloor\). If a pair is never blocked together by the same set, keep the pair. The arc difference is one or two. Otherwise every displacement edge has its ends blocked together, so each displacement component has one common blocker. A single common blocker for all of C is impossible. Deleting its defining site z would separate C from \(G_z\) in the 2-connected graph \(B'\).

The displacement graph is connected unless \(s=4k+2\). In that case it has precisely the two parity classes. In the remaining obstruction these classes have **different** common blockers. Use displacement \(s/2-2\) instead. It is positive and odd, hence crosses the two classes. This pair is never blocked together, and its real arc difference is four.

Thus for the chosen pair, after any one further site deletion there is a surviving end with a first edge to the giant off C and that site. This also holds without deletion. When the deleted vertex is on C, use a surviving end and the connected R. In particular the argument does not require that deletion of earlier supports preserve 3-connectivity.

## 5. Protection and one step of the construction

All expansions used below are at least a fixed multiple of \(1/t\). A fixed number of prunings from fresh graphs is sufficient. We describe the choices so the expansion loss cannot accumulate with the length of a chain.

**Reserving a fixed number of buffers.** In an induced expanding graph of order \(u-o(u)\), reserve a fixed number of disjoint connected sets of size b, diameter \(O(t\ln u)\), whenever \(t^4 b=o(u)\). Each has a certificate, a pruned expanding graph missing \(o(u)\) sites that avoids every other buffer of this group and contains more than half this buffer. This is [the buffer proof](../astra63/expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports) at the following sizes. Make \(t^2\) disjoint candidates by successive breadth-first growth in graphs freshly pruned after deleting previous candidates. Earlier candidates cost at most \(t^2 b\), so §2 applies. A breadth-first prefix has the required internal diameter. Sample the fixed number without replacement. For each position, conditioning on all other choices, prune with just those other buffers removed by a fixed rule. The loss is \(O(tb)\), so only \(O(t)\) candidates can fail the half test. The sum of failure probabilities is \(o(1)\).

An additional forbidden set of size \(o(b/t)\) outside the certified buffer can be deleted and pruned in its certificate and the large graph will still meet that buffer. It has diameter \(O(t\ln u)\) and intersects every other such large graph. Consequently any two certified buffers can be joined at that cost, using internal paths from specified contacts if needed, provided all required exclusions hold for the used graphs. A join to a new buffer can always stop at first contact. A path from a buffer whose interior must be avoided can start at its last contact. We spell out the exclusions below.

Reserve **48 permanent buffers** of size \(b_0=Pt^6\) in K, two for each of 24 chains. The size condition follows from (2). Outside them the total cost of all committed material will be \(O(PQ)\), which is \(o(b_0/t)\). The cost counts unused alternative arcs in every chosen donor. We will also use pairs of temporary buffers of size \(b_1=t^8\), for which \(O(Q)=o(b_1/t)\). A temporary buffer only needs protection for one more step.

Consider the current tip. Initially it is one assigned permanent buffer with no fixed contact yet. Subsequently it is a temporary buffer U with a specified arrival site, disjoint from committed material except at that site. Its certificate excludes the permanent buffers and all committed material outside U **up to a last batch of size \(O(Q)\)**. This is the induction invariant.

To build the next switch, forbid the permanent buffers, all earlier material and the tip buffer. Prune **in K** to obtain F of expansion at least \(1/(2t)\). Reserve two fresh temporary buffers A,B in F by the selection above, with their individual certificates in F. Prune F with both removed, obtaining J of expansion at least \(1/(4t)\). This J is induced in K, with at most \(O(Pt^7+t^9)\le Pt^8\) omissions for large u by (2). Choose a donor in the central block \(B'\) of J by §§2–4. The buffer B here is local and distinct from the notation for the original block.

**Two simultaneous exits.** Use [the two-path argument](../astra63/expander_entrances.md#6-two-simultaneous-short-attachments) in F. Take the two ports as separate sources with outgoing edges only to their genuine neighbors in \(B'-C\). Use ordinary vertices off C and both temporary buffers, with ordinary edges in both directions. Allow entry to A and B only at their two separate sinks, recording every real final contact. For each deletion of one vertex of this network, including a source or a sink, or none, there is a source-to-sink path of length \(O(t\ln u)\). By §4 reach a surviving giant. Prune a surviving sink's certificate off C and the additional ordinary deletion. This still reaches its buffer, and intersects that giant. Use their diameter bounds and stop at first contact.

Keep one short path and, for each vertex on it, a short path avoiding that vertex. No vertex separates the sources from the sinks in this union. Directed vertex Menger with unit capacity also at terminals gives two disjoint paths using both starts and both sinks, all on \(O(t^2\ln^2 u)=o(Q)\) sites. Lift their last edges. The two paths and **all of C** form the support between A and B, meeting each buffer just at one end. They are in F, hence avoid U, every permanent buffer and all earlier material. This proves that the two actual arc options coexist with the same two approach paths.

**Advancing the tip.** Join U to the first of A,B reached, with the entire new support outside A and B forbidden. Use the current tip certificate freshly pruned with the last batch and new support off the buffers excluded. For an initial permanent tip, exclude all earlier material off that tip and the new support instead. These exclusions cost \(O(Q)\) or \(O(PQ)\) respectively. The pruned certificate reaches U and intersects a fresh certificate of A pruned with the new support off the buffers excluded. Both graphs avoid all other permanent buffers, and the A certificate, being in F, also avoids all earlier material and U. Use the intersection to go to A, but **stop at the first contact with either A or B**. There is no need to protect the second of these two sets during the search. The resulting path misses it. Start the very first step at the last visit to the permanent tip. At a temporary tip use an internal path from its actual arrival and erase repetitions in the join. This is possible because all the earlier material off U was avoided and the only earlier contact in U is that arrival.

Inside the first buffer reached, connect the contact to the support end. Take the support in the resulting direction, initially on the shorter arc. The other buffer is the new tip with a specified arrival and no further visit. Its certificate in F avoids all earlier material. The only new material it may need to avoid next time lies in this last batch of \(o(Q)\) sites. This reestablishes the invariant. The added length is positive and below Q. No unused portion of a consumed temporary buffer is needed again.

To finish a chain, join its temporary tip to the assigned final permanent buffer, with all material off the tip forbidden. The tip certificate covers old material and can be pruned off the last batch. The permanent certificate takes the whole actual cost \(O(PQ)\) off its buffer, including the old arrival site if necessary. The two large graphs intersect. Starting at the arrival, stop at first contact with the final permanent buffer. The cost is below Q. This chain meets its two permanent buffers only at its initial and final contacts and misses all other permanent buffers.

## 6. A small directed ordering lemma

Given arbitrary arc weights in \(\mathbb Z/4\) on a complete directed graph on 24 vertices, there is a simple directed cycle of **exactly twelve** vertices and weight zero. Here is an arc version of [zero-sum turns](../astra63/turn_zero_sum.md) with a telescoping count.

On the current set of sites take the subgroup F generated by all changes
\[
             w(a,y)+w(y,b)-w(a,x)-w(x,b)
\]
on four distinct sites. Pack disjoint such quadruples greedily as long as adjoining their change strictly enlarges the subset sums S, initially \(\{0\}\). If \(S=F\), finish this stage successfully. Otherwise all remaining changes preserve S, so on discarding the used sites and restarting, the next subgroup \(F'\) is contained in the stabilizer of S within F. This stabilizer is proper since S is nonempty and proper. As S is a union of cosets of \(F'\), \(|S|\le |F|-|F'|\). At this stage we discarded at most \(|S|-1\) quadruples. On the final successful stage at most \(|F|-1\) are kept. Telescoping gives at most three quadruples altogether.

In the successful stage, modulo its F, the price \(w(a,x)+w(x,b)\) is independent of x outside a,b. For any two columns x,y the difference \(w(a,y)-w(a,x)\) is independent of \(a\notin\{x,y\}\), by using the same b outside both proposed rows and the two columns. The column differences add by taking a common row. Thus \(w(a,x)=r(a)+s(x)\) off the diagonal, fixing a reference column and subtracting column offsets. The change identity now implies \(r(x)+s(x)\) constant. There are always at least twelve sites left for these arguments.

Consequently every twelve-cycle has weight zero modulo F. Use each retained word \(a,x,b\) intact, reserve its y, and fill up to twelve distinct sites arbitrarily within the stage. There is room since all discarded and retained quadruples together use at most twelve of the original sites. The weight lies in F. Use the subset of changes cancelling it. The words are disjoint and their endpoint letters stay fixed, proving the lemma.

## 7. The single circuit and all its adjustments

For each of the 24 chains stop at the first shorter-arc length at least \(P/12-8Q\). Then finish the chain as in §5. Its length \(l_i\) satisfies
\[
                    P/12-8Q\le l_i<P/12-6Q .
\]
The number of switches on this chain is at least \((P/12-8Q)/Q\), and is at most P since every step adds at least one edge. The full material including every alternative through all 24 chains costs \(O(PQ)\), justifying the budget throughout. In particular the lower bound on the number of switches exceeds \(200Q\).

For every ordered pair of different chains, prepare a directed connector from the last contact of the first to the first contact of the second. Use their two permanent certificates, excluding all committed material outside these two buffers and all earlier connector interiors off the buffers. It costs less than Q per path. Indeed the budget is \(O(PQ)\) and the joins have length \(O(t\ln u)\). Competing connectors need only avoid one another **off** the permanent buffers. In any simple cyclic ordering the used pairs of permanent buffers are disjoint, since the entering and leaving buffers of each chain are different. Thus the connectors selected by that ordering meet no support except at the required contacts and are mutually disjoint.

Apply §6 with weights \(l_i+\text{length of connector }ij\) modulo four. On the resulting twelve chains we have one simple cycle, of length divisible by four in \([P-96Q,P)\). Group the switches of absolute change four singly, those of change two in pairs, and those of change one in fours. On even one chain the available number of four-unit groups exceeds \(24Q\), since the number of switches exceeds \(200Q\) and at most four are left over. Use exactly as many groups as needed. Their physical choices are private and avoid all other supports and joins. The final cycle has length P. It still has at least \(12(P/12-8Q)/Q\ge P/(2Q)\) individually reversible switches.

This last assertion does not require that every subsequent switch preserve length P. It says that **every** selection of the two arcs on all chosen donors, including the selection realizing P, yields a genuine simple cycle. It makes no claim about use of all members of the original packing, or about port pairs specified in advance.

## 8. Higher degrees and a short support estimate

Here is a version for the one-defect comparison at higher degrees. Let K satisfy (1), be dyadic-free and have \(u\le2N-1\), where N is the [least one-defect order](../astra63/terminal_comparison.md#exact-reduction), allowing infinity. For a target P as in (2) require that
\[
                 Z(K-D)=O(uf(u))\quad (|D|\le Pt^8).              \tag{5}
\]
The implied bound is fixed. It suffices to have it on the expanding induced graphs used in §2. Then the proof forces P as before, apart from the distance and degree-three label requirements. In particular this rules out a growing sequence under (5) for a single eligible dyadic P. If \(\Delta(K)\le u^{1-\eta}\) for a fixed \(0<\eta\le1\), one can take \(P\le u^\eta/t^{12}\), since \(Z(K-D)\le Z(K)+\Delta(K)|D|\). High degrees without (5) are a separate case.

Only two steps require changes. For §2, if a small set of full sites has only one external neighbor x, restore x and prune it if a leaf. All sites except possibly one are full, and the order is \(O(t)<N\). The graph is nonempty and has minimum degree at least two by fullness on the original set. A set with no neighbor gives the contradiction directly. Thus (3) follows.

For §3 we record the following short-cycle support inequality at the **same cutoff g**. In any dyadic-free graph B of order \(m\le 2N-1\), let d' count sites below degree three. If S meets all cycles of length less than g, \(g=2\lceil\log_{3/2}(m+1)\rceil+1\), and \(s=|S|\), then
\[
                           m\le300d'+6601s .                       \tag{6}
\]
It is enough to consider \(14s<m\), so \(7s<N\). Clean at prices two and four as in [physical packing §2](../astra63/physical_chord_packing.md#2-actual-high-vertex-cleaning). Here are the details of the order license. On a set Y of fewer than N sites at most \(2|Y|\) paths of the same price two or four can be packed with distinct ends per path and pairwise private interiors off Y. Repetition of a pair gives a dyadic. A dyadic in the simple projection lifts with multiplier two or four. Hence the projection is 2-degenerate by the strict order comparison.

In \(B-S\) mark the old low sites and all sites losing at least two incidences, the latter costing at most \(2s\) by projection. The remaining low sites have degree two and one edge to S each. Pack a maximal disjoint family of two-edge paths between them in \(B-S\). The two terminal S edges give price four with different ends by square exclusion, so the used set Y has order at most \(6s\). Mark Y and every still eligible site adjacent to Y. The last group costs at most \(2(s+|Y|)\) by projecting at two on \(S\cup Y\). The total marked is at most \(d'+22s\). Remaining unmarked low sites have disjoint pairs of neighbors in \(B-S\), by maximality off Y and the extra marking at Y. Thus at most half the remaining graph consists of those sites, and its degree sum is at least
\[
                         (5/2)(m-s)-3(d'+22s).
\]

For the upper bound keep the integrality in the entropy calculation of [Pass 737 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-737.md). The average must be below \(249/100\). Otherwise prune leaves and isolates, retaining average \(a\ge249/100\). From a uniform oriented edge take \(r=(g-1)/2\) more nonbacktracking steps. Each oriented edge is uniform by stationarity, and with initial edge fixed the endpoint determines the continuation since the girth exceeds \(2r\). Its conditional entropy in bits is therefore at most \(\log_2 m\). For integer degrees \(j\ge2\),
\[
                  j\log_2(j-1)\ge3(j-2)
\]
by convexity and equality at two and three. Thus the conditional entropy is at least \(3r(a-2)/a\ge147r/249>r\log_2(3/2)\), since \(2^{147}>(3/2)^{249}\). This contradicts the choice of r. Comparison of the two degree sums gives (6). No assertion about entropy in a projected graph is used.

Apply (6) to the union of the packed cycles, which meets every shorter cycle by maximality. This gives the required coverage. The other arguments only need the number of low sites, the degree bound at a low site itself, and the stated full-vertex or exclusion tests. We omit the optional distance pruning in §3 at higher degrees.

The core conclusion remains local. Even for a minimum counterexample of very large order the inclusion-minimal set in (1) could have bounded order and several deficient sites. This theorem gives neither an absolute order ceiling nor an exclusion of such finite cases.

[Tests](check_donor_access.py) and [receipt](check_donor_access.txt) cover extremal packings after deletions, including fragments hitting pockets, two-path capacity in alternating obstructions, ordered changes modulo four, and simple cycles lifted from actual short and long arcs with independently abandoned choices. The finite assemblies use smaller numerical margins than the proof. They test the mechanism separately from the asymptotic pruning and support estimates.

# The large block of an expanding price network can be made entirely bare

31 December 2026 UTC. This strengthens [the price reduction](weighted_core_cut.md). We first cap the prices in one block. After that we use a single integer divisor for all transitions between robust sites, without assigning a price to an artificial edge. Exact activation of different alternatives is never assumed at the same visit.

## 1. Result

Use the hypotheses of [the expanding price theorem](weighted_core_cut.md#1-theorem), including the bound on occupied dyadic ranges. For all sufficiently large n one can delete at most \(t^{145}\) vertices and retain an induced J of expansion at least \(1/(4t)\) with these properties.

1. Its large 2-connected block B has only **bare unit edges**. It contains every 2-connected subgraph of J on more than \(4t+1\) vertices. All nonbare edges remaining in J are confined to small sides at single joints, each with at most \(4t\) sites off the joint, counting even their union at one joint.
2. Call a site robust if after deletion of any at most two other sites in J it stays in the component larger than half of J. Let a link be a direct edge between two such sites, or any one maximal small side with those two exterior neighbors, as in [the decomposition](pocket_torso.md#2-separate-all-small-sides-at-once). There is an integer \(g>2\) such that on **every** link, writing A for the simple through prices with internal path inside its open part,
\[
                         g\mid 2p,\quad g\mid p-q
                        \qquad(p,q\in A).                      \tag{1}
\]
For a link given by a maximal side its passages are required to have a nonempty open part there. In particular the robust sites are independent. Put \(d=g/\gcd(2,g)\). Every simple path between any two robust sites has length divisible by \(d\ge2\). One can take \(g\le 16t+2\).

This is a statement about the logical graph under its exact physical tests. It does not give a bound on the orders or prices within the single-joint sides or at deleted vertices.

## 2. Parameters and the physical cost of the joined paths

Apply [price reduction](weighted_core_cut.md) to obtain \(H_0\) of order \((1-o(1))n\), expansion at least \(1/(2t)\), with nonbare prices below \(2t^6\) in the large block \(B_0\). For this proof fix
\[
           R=\lceil t^8\rceil,\quad Q=\lceil t^{20}\rceil,\quad
           P=\text{the first dyadic at least }10^5 RQ^2.
\]
We use \(15P\le t^{50}\) buffers in \(H_0\), five for each possible support. The argument of [buffer selection](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports) applies with buffer size \(\lceil t^{85}\rceil\), candidate count \(\lceil t^{150}\rceil\), diameter \(O(t\log n)\le t^2\), and initial expansion \(1/(2t)\). Indeed the preliminary deletions cost \(O(t^{235})\), with \(O(t^{237})=o(n)\) at the pruning crossing test. In the conditional probability calculation the other selected buffers cost \(O(t^{135})\) sites, losing \(O(t^{136})\) including pruning. Thus at most \(O(t^{51})\) candidate sets can lose half their sites, and \(O(t^{101-150})=o(1)\) suffices over all positions. Later forbidden sets off an available buffer can have up to \(t^{72}\) sites, since a fresh pruning then loses only \(O(t^{73})\) further sites.

At each step take J by pruning from \(H_0\) after forbidding all buffers and any earlier off-buffer reservations. We require at most \(3PQ+10P<t^{72}\) further sites. The expansion is at least \(1/(4t)\), and the total deletion count from the original graph is \(O(t^{136})<t^{145}\). Its large block B lies in \(B_0\) by [block nesting](weighted_core_cut.md#2-blocks-in-the-nested-graphs). Every edge in B is in a link as in §1 and is on a through path of that link. Conversely every such through path lies entirely in B since both endpoints survive single deletions. Each link has at most \(8t\) open sites. Every link price is therefore at most R.

For any link and price p use the [three-port construction](three_port_buffer.md#2-three-short-escapes-with-multiplicity-at-a-pole) with this link as the passage to cross, allowing any chosen price of any through path there. At this point construct paths only in the logical graph. The factor of four instead of two in the expansion denominator has no effect on the bounds. A route after two deletions still needs at most \(t^{4.1}\) edges, since the cost in logical sites of a side is now at most \(8t\). The two small path unions cost \(O(t^{12.3})\) sites. The four connectors between the auxiliary buffers and the paths within buffers cost \(O(t^2)\) each. The resulting support including the link has order \(O(t^{12.3})<Q\), disjoint from all earlier supports. Its outer roots lie in two fresh buffers.

**Why all the prices used here are capped.** At this step, close the support just provisionally. A path between its two outer roots in \(H_0\) can be chosen off the entire support by the buffer property. The three inner buffers are avoided altogether. Inside the support choose the crossing route that uses the designated passage. Together with both attachment edges this yields a simple cycle through an edge of B. Thus the two roots are in \(B_0\). The provisional path need not be kept. Every other simple path between those roots in \(H_0\) also stays inside \(B_0\). This includes all six choices, each taken separately with its attachment edges, and any alternatives in the crossed link. At later steps the same proof puts **all** outer roots in \(B_0\), so actual inter-support joins are capped too. This argument avoids assuming that an arbitrarily chosen unused branch of a buffer has bounded price.

Assign a fixed actual menu value to each logical edge outside the chosen passage when measuring an access or connector. In particular use the same value at every reuse in a directed role of the signed identity. Every route is simple in the skeleton. When used in a final circuit, all the chosen costs therefore give a true sum. The price of any complete support route with its attachments is at most \(2t^6 O(t^{12.3})<Q\), and any connector with its two attachment edges costs at most \(2t^6 O(t^2)<Q\), for large t. No choice on two incompatible routes contributes to one circuit.

## 3. Choosing increments adaptively

At a stage make available every positive integer of either type
\[
               2p,\qquad |p-q|\quad(p,q\text{ in one link menu}).
\]
They are at most \(2R\). If their collective gcd is above two, stop. This is precisely (1). Otherwise we can select one such integer and build one support as in §2. A normal difference \(|p-q|\) uses two options through the fixed arms, changing just the passage. An offer \(2p\) uses the signed three-against-three identity with those six actual prices. Record which type was chosen. A single such record need not permit that increment on its own.

Make a separate initial group of supports for each of the three chains. Call a value frequent in that group when it already has \(1000Q\) records, counting either type. If no value is frequent yet, take any available value. If the gcd of the frequent values is greater than two, take an available value not divisible by that gcd. This is possible since the whole current list has gcd one or two. Thus each step increments a nonfrequent count until the frequent values have gcd one or two. At most \(2000RQ\) supports are used per group. No lower bound on the number of disjoint occurrences of a fixed price in a single residual graph is needed.

For each frequent value v, at least \(500Q\) of its records have one common type. Direct changes give at least that many disjoint increments of v. For the signed type group the three differences as in [triple selection](three_port_buffer.md#5-matching-at-linear-cost). Their sum is v. While more than \(4(2Q+1)\) such records remain there are three distinct ones realizing one increase v between two joint selections. So in both cases we have at least \(100Q\) independent increments v, each using either one support or three, private also across different v values.

As in [joint adjustment](bounded_star_piece.md#2-joint-adjustment-from-small-menus-without-a-common-difference), choose a frequent h and decrease the gcd by adjoining frequent values. At a reduction from \(g'\) to \(g''\) use \(g'/g''-1\) copies of the reducing change. At most \(2R\) such copies are needed altogether. The resulting subset sums represent all multiples of the final gcd modulo h by values at most \(4R^2\). Add the \(100Q\) independent h increments. In the interval \([4R^2,100Qh]\) all multiples of the final gcd occur, including all even integers there. Thus from one assignment of the group all even increases through \(24Q\) are possible, since \(R^2=o(Q)\).

## 4. The contradiction and the residual divisor

If the procedure has not stopped, complete the list to \(3P\) supports with arbitrary available choices (or stop if the gcd exceeds two). Assign P supports to each chain in advance, beginning with its prepared group. The three-chain proof needs fewer than P for each chain, since a single traversal already costs at least one. The initial group with its joins costs at most \(4000 RQ^2<P/2-12Q\). Extend up to the first baseline length at least \(P/2-12Q\). Each extension adds at most \(2Q\), including its connector and both attachment edges. Unused supports are avoided in full.

Use [the two joining trees](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement) at the actual outer roots, attaching to the three initial ends and likewise to the three final ends. All these routes stay in \(B_0\), as in §2. When taking a subtree of two intersecting root paths, fix the same edge lengths throughout that tree. It costs \(O(t^8)<2Q\) using the logical connector lengths. The three pair cycles have even total length, so one is even, with gap at most \(24Q\) below P. Its selected group on one chain attains the exact increment. No rerouting changes the used connector tree or the other chain. This violates the independent menu condition on a simple logical circuit.

Hence some working graph J has (1). On any through path, a nonbare edge would contribute all differences of its menu by fixing the rest, so the gcd-one condition forbids it. Every edge of B is therefore bare, including every price used in the now unweighted robust-to-robust tests. Nonempty link prices are now at most \(8t+1\), giving the claimed bound on g. Direct edges between robust sites are impossible since a cost of one supplies \(2p=2\). Breaking any robust-to-robust path at successive robust visits proves the divisibility assertion. This proves the result.

## 5. Scope

In particular for all-bare graphs under the expansion and cycle assumptions the same reduction applies with no occupied nonbare ranges. For a genuine marked logical graph backed by complete private slots, any high-priced surviving attachment can disappear from this block when its whole access is confined to a single joint. The statement does not assign a price to such an omitted attachment, or bound the number of neighbors of the deleted sites. Further comparisons must use their own order licenses.

The [checks](check_bare_expander_core.py) and [receipt](check_bare_expander_core.txt) exercise the adaptive selection, repeated signed increments, residue adjustment and divisibility of synthetic menus. The topology and flow checks for [price reduction](weighted_core_cut.md) and [the three-port construction](three_port_buffer.md) are separate. This is a written argument using those results, with no formal verification.

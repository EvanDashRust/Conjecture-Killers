# Full-support simple-cycle spaces of dimension at least a constant times \(n^{2/3}\)

30 December 2026 UTC. This improves the [quadratic construction](cycle_subspaces.md) while retaining high prescribed girth. The central step is a two-track insertion. The order of the receiving contacts is arbitrary.

## Statement

For each fixed \(g\ge4\) there are arbitrarily large 3-connected cubic graphs of girth at least g on n sites with a binary cycle subspace W satisfying
\[
                \dim W\ge c_g n^{2/3},\qquad c_g>0 .
\]
Every edge is used by some word of W, and **every nonzero word is one simple cycle of length divisible by six**. In particular
\[
                       \sigma(G)\ge c_g n^{2/3}
\]
for the [simple-cycle separator](separator_planarity.md#1-definition-and-dual-description). Removing s arbitrary vertices and e further edges still leaves a simple-cycle space of dimension at least \(\dim W-2s-e\), by restriction.

This exhibits an obstruction to arguing from the size, connectedness and coverage of a tested subspace alone. There are additional cycles **outside W**. We make no claim that the graph has no dyadic cycles beyond the chosen cutoff.

## 1. Building blocks

Use the following terminology during construction. Each wire has a nonzero binary linear form for its label. Under an assignment the wire is present if the form evaluates to one. A marked position on a wire can be cut and used as the location of a further operation. Arbitrarily many positions in order can be put along a wire. Temporary subdivision points are suppressed at the end. No independent label variables are introduced by this bookkeeping.

Use the [four-ended gate](cycle_subspaces.md#2-a-two-wire-construction) with forms u and v. In the pairing where each active position continues separately, the contacts are \(LL',RR'\) with labels u and v respectively. If both are active one can instead pair them \(LR,L'R'\), by attaching L,R at one trivalent vertex and the other two ends at another vertex with connecting label \(u+v\). The same construction works for the opposite cross-pairing by exchanging the ends on one wire. If at most one is active, the active position continues straight as required. There is no additional closed component inside the gate.

Repeat each transposition gate three times, in series on its two named wires. It has the same action and contributes either zero or six active trivalent sites. When the two labels are identical, simply cross the wires without a gate. This is valid since they are always present together or absent together. Thus all trivalent vertices have three nonzero labels, summing to zero and spanning a plane. Triple repetition applies also to the new gates in §2.

### Two synchronized sweeps

Fix an ordered list of N nonzero forms in one group of variables, spanning its dual. There is a graph costing \(O(N^2)\) trivalent sites in which every nonempty assignment gives one circuit. On that circuit we can mark **two successive sweeps** of the list. In a suitable direction of traversal, the order in each sweep is the specified increasing order with inactive positions omitted, and the directions across all active marked positions are specified in advance.

Indeed apply the stage construction of [the preceding proof](cycle_subspaces.md#joining-the-active-indices) to three concatenated copies of the list as the index variables. Restrict those variables to the listed linear forms, with the gate convention above. In the order of active indices \(j_1<\cdots<j_s\), the top caps are visited as follows:
\[
       a_{j_1}\to c_{j_1},\quad
       c_{j_2}\to a_{j_2},\ \ldots,\ c_{j_s}\to a_{j_s}.
\]
Here the arrows refer to the two positions joined by one top cap. To check the order, the first active pair is a circuit on its own until the second arrives. In the stage adding a new active index j, the permutation P of that proof sends \(c_j\) to \(a_{j_1}\). The total stage permutation sends the old \(a_{j_1}\) end to \(c_j\), sends \(a_j\) to \(a_{j_1}\), and sends \(c_j\) to \(a_j\). Thus the new cap is inserted just before the first active one in exactly the displayed orientation.

The first copy ensures that the other two copies lie after the exceptional first index. Use their top caps as the two sweeps. Each position of the list can be repeated any chosen number of times on its cap, possibly zero times, using the same order in both sweeps. This operation only increases the number of marks. It does not cost quadratically in the number of repetitions.

## 2. Inserting the sweeps into one receiving circuit

Let the preceding graph be A. Let B be a second graph on an independent group of variables, with the same one-circuit property. Suppose B has marked positions indexed by \(1,\ldots,m\), with arbitrary order and arbitrary directions, even depending on the assignment. At position i let its label be \(v_i\). Match these positions bijectively with the repeated list on each of the two A sweeps. Write \(u_i\) for that repeated label, using the same bijection in both sweeps. We require
\[
  \text{every pair of nonempty assignments on A and B has an i with }
                      u_i=v_i=1.                                 \tag{1}
\]
The order of indices in the sweeps need not be numerical. Only agreement of the two orders in A matters.

At each i let \(L_1,R_1\) and \(L_2,R_2\) be the ends of its two positions in A in the prescribed directions, with \(L_3,R_3\) those of the corresponding position in B in an arbitrary local direction. Use two gates, on the two parts of the B position in succession. In the both-active case the required pairing is
\[
                   L_1L_2,\qquad L_3R_1,\qquad R_2R_3 .           \tag{2}
\]
Indeed with an intermediate B connection use the first cross-pairing to join \(L_3\) to \(R_1\) and \(L_1\) to the intermediate connection. Use the second cross-pairing to join that connection to \(L_2\) and \(R_2\) to \(R_3\). If either bit is absent all present wires continue separately. Mark, for possible later use, **one** joining edge of the first gate at each i. This supplies m new positions, labeled \(u_i+v_i\). All are nonzero forms since the two groups of variables are independent.

Suppose both original assignments are nonempty. Call positions where both bits are active hits, ordered according to A. By (1) some hit exists. For each hit i before the last, the route from \(R_1\) of i follows the first sweep to the next hit's \(L_1\). There it goes to \(L_2\), then returns along the second sweep to \(R_2\) of i. At the **last** hit, the first sweep instead reaches the first hit's \(L_2\), via the portion joining the two sweeps. Continue through \(L_1\) and return to the last hit's \(R_2\) via the other joining portion. This works even with just one hit. These excursions partition all the old A segments between the cuts at hits. By (2) each is inserted into exactly its **own** severed B position. Thus B remains one circuit and absorbs all of A. This argument does not pair different B positions together and never assumes a constant ordering or orientation on B.

If just one assignment is nonempty, all its positions simply continue. This proves the one-circuit property after insertion. The new positions need no ordering for use as the receiving graph in the next insertion.

## 3. Maintaining many available positions

Let \(r=s^2\) with \(s\ge4\), and take s groups of s independent bits each. Fix
\[
                            N=1000s,\qquad m=1000r.
\]
In each group choose an N-term list of nonzero forms such that every nonzero assignment activates between \(N/3\) and \(2N/3\) terms. For a proof sample uniformly and independently among the nonzero forms, allowing repetitions. On any fixed nonzero assignment both outcomes have probability at least \(7/15\). The chance that the count of either one is below \(N/3\) is at most
\[
                    2(2^{1/3}\cdot23/30)^N ,
\]
by applying Markov's inequality to \(2^{-\text{count}}\). Sum over the assignments. This also proves that the forms span.

Begin with the first group's graph. Mark m positions by using s repetitions of each term on one sweep. The invariant is that every nonzero assignment on the current receiving graph B activates at least \(m/4\) of its m positions.

At an insertion sample the new label \(u_i\) for each B position independently and uniformly from the next group's N-term list. On A arrange these sampled terms in list order, repeating terms by their multiplicities. The bijections in §2 may refer to the same label many times, at distinct positions. For each pair of nonempty assignments the probability of no hit is at most \((2/3)^{m/4}\). For any old assignment and a nonempty new one, the bits \(u_i+v_i\) are independent in this sampling and have individual probabilities at least \(1/3\) of being one. Thus the probability of fewer than \(m/4\) ones is at most
\[
              \big((3/2)^{1/4}\cdot8/9\big)^m
\]
by applying Markov's inequality to \((2/3)^{\text{count}}\). For an empty new assignment the previous invariant applies verbatim. Both failure bounds together multiplied by \(2^r\) are below one. Thus we can realize the hit condition and the next invariant simultaneously.

The total number of trivalent vertices is \(O(sN^2+sm)=O(r^{3/2})\). After suppressing the temporary degree-two points the labeled graph is cubic. To see that no separate all-degree-two component is lost, any two edges with nonzero labels can be active together, and those active edges must then lie on one circuit. There are trivalent vertices since the lists span more than one dimension. Every assignment that was a single nonempty circuit before suppression remains so. Distinct assignments give different words by linearity and nonemptiness. The [label argument](cycle_subspaces.md#connectivity-follows-from-the-labels) gives simplicity and 3-connectivity. Each triple of genuine gates still contributes either zero or six active sites, as later insertions keep the bit carried at either end of every old wire. Thus all nonzero lengths are divisible by six.

For use below, the total edge count is even. In the original ordered stage construction every unordered index pair requires two transpositions, both kept or both made into unbranched wire crossings when labels agree. Each insertion per contact also uses two transpositions. Thus the number of triples of gates is even, and the final order is divisible by twelve.

## 4. Raising girth with linear overhead

Here is a variation of [the periodic buffer](cycle_subspaces.md#3-full-support-large-prescribed-girth-and-no-tested-dyadic). It applies to any sufficiently large cubic graph with an even number of edges labeled by nonzero binary forms as above, with three labels spanning a plane at every vertex. It preserves the entire subspace and its single-circuit property, including all edge labels at the old vertices.

Fix \(g\ge4\), put \(K=6\sum_{i=0}^{g-1}4^i\), and take a fixed even \(b>100K+100\). Partition the edges into bundles of even orders between \(b-2\) and \(2b\), with each label on at most two fifths of any bundle. In fact a given form occurs on a matching, since labels are distinct at a vertex. Thus it occurs on at most one third of all edges. For e edges, use \(\lfloor e/b\rfloor\) bundles. List edges by label, placing identical ones consecutively, and deal them round-robin to the bundles. Every multiplicity is at most the ceiling of the mean bundle size divided by three. Pair the odd bundles and move one edge from the first to the second in each such pair. This gives the bounds for large e.

Orient every old edge arbitrarily. In each bundle run the edges side by side as wires, replacing them by **two consecutive strips**, with no extra site at the interface. Both strips have one position per edge. Each strip has \(M=3(2b)!\) repetitions of a period of \(2g+2\) layers. Start with one degree-two site on each wire per layer, and in each layer match the positions in pairs, identifying the two corresponding sites. Make the same matching in the same layer of every copy of that period in that strip. Require paired wires to have **different** forms. Finally expand each identification to the trivalent gate of §1, as one ordinary transposition. These extra gates need no tripling. The M repetitions cancel their entire permutation on every active set. The number of active vertices added is a multiple of six for every assignment.

We justify the prescribed girth in the graph before expanding the identifications. The old vertices and the interfaces between consecutive strips are different kinds of ends. Even when two original edges share a vertex, one cannot go from one end of **a single strip** to the other externally without crossing some other whole strip, because one end is an interface. This is why two strips are used. All steps inside a strip change layer number by at most one. Exactly as in the earlier buffer proof, different copies of a given layer of a period are at distance at least g, and there are at most three contexts within distance \(g-1\) for those copies. Consequently a position has at most K other names within distance below g in any copy, even during a periodic partial matching. The graph begins with girth at least g because all old edges are long subdivided paths.

In a layer on h positions choose a largest partial matching preserving girth and avoiding equal labels. Suppose it leaves two or more unmatched. There are two cases.

* If all unmatched labels are different, there are at most \(K+1\) unmatched positions by maximality. Take two such i,j. There are more than \(2K\) matched pairs, so find one pair far from i,j in every copy. Orient that pair to match the two free positions with different labels. This is possible since the two free labels differ and so do the two matched labels.
* If two unmatched positions i,j have the same label, at most K unmatched positions have a different one. With u unmatched positions altogether, the number of matched pairs avoiding this common label is at least
\[
                   (h-u)/2-(2h/5-u+K)=h/10+u/2-K>2K .
\]
Again a far pair is available, in either orientation.

Undo that pair in all copies, then pair its ends to i,j in the chosen order. The two old ends are far from one another after undoing the identification, since a short approach would give a closed trail in the graph before undoing. The same [two-pair check](cycle_subspaces.md#filling-the-layers) excludes a new short cycle, contradicting maximality. This completes every layer. After expanding all gates, any physical circuit gives a nonempty closed trail on contraction since the added joining edges form a matching. Girth is therefore at least g. Every edge still has a nonzero label and the vertex labels still span planes. Connectivity and simplicity follow as before. The number of new vertices is \(O_g(e)\), proving the statement.

[Finite controls](check_dense_cycle_subspaces.py) and [receipt](check_dense_cycle_subspaces.txt) use actual graphs for the insertion, including the XOR positions reused in a later insertion. The existence estimates are written arguments and the finite checks are separate.

# Cleaning and short trees in a terminal majority

2 January 2027 UTC. Geometry for [stabilization on a short support](expander_terminal_congruence.md). We use a new cycle with linked sites whenever we need a tree. The number of **actual** tree vertices can then be made small enough to exclude every one of them. All probability laws here are paid by terminals, never by order of a giant.

## 1. Input and working domains

Use a real support U of order at most \(h^{3/2-\xi}\) inside a simple graph G, with the circumference of U at most p, where h tends to infinity and \(0<\xi<1/4\) is fixed. Put
\[
 L=\lceil\log_2(2h)\rceil,\qquad r=\lceil h^{1/2-\xi/2}\rceil .
\]
Let A be a set of \(\Theta(h)\) actual U sites. For each list of d sites with \(d\le c h/L^3\), some component after their deletion contains all but
\[
                              C L^3(d+h^{1-\zeta})
\]
sites of A, for fixed \(c,C,\zeta>0\). The support may itself be short of incidences of G. It suffices to use the specified edges of U throughout. All subsequent induced subgraphs in this construction are induced relative to U. We allow \(p\le h^{1+\xi/100}\). In applications \(p=O(h)\) permits larger ranks as detailed below.

Write \(a=|A|\). For all \(S\subseteq V(U)\) with \(|A\cap S|\le a/2\), we have
\[
                    |A\cap S|\le B(|\partial_U S|+h^{1-\zeta}),
                        \qquad B=C_0L^3                         \tag{1}
\]
for a sufficiently large constant \(C_0\). At a small enough boundary the indicated majority exceeds \(a/2\) and avoids S. At a larger one the estimate is automatic.

After explicit losses prune cumulatively, retaining the original coefficient B. On the current graph delete a nonempty set with terminal mass at most \(a/2\) if its current exterior size is below its mass divided by \(16B\). Allow also the discard of connected components with no terminals. Continue to exhaustion after each explicit batch. On a history of \(q=o(h/L^3)\) total explicit losses, the union of implicit losses has terminal mass
\[
                          m_{\rm imp}\le 2B(q+h^{1-\zeta}) .
\]
Indeed its original exterior is covered by the explicit list and successive surviving boundaries, hence has size at most \(q+m_{\rm imp}/(16B)\). This proves the estimate until a first crossing of \(a/2\) by (1). At that crossing the mass is at most \(a/2+o(h)\). Its complement off the exterior has mass at most \(a/2\) but at least \(a/2-o(h)\), contradicting (1) there with the same boundary bound. This also justifies keeping only the terminal-majority component after a further small cut, since the other components together can be discarded at empty surviving boundary. Each pruned graph is connected with \(a-o(h)\) terminals.

In such a graph J, after \(d=o(h/L^3)\) additional deletions, there is a component missing at most \((16B+1)d\) **of its current terminals**, including the deletions. If none exceeds \(a/2\), a union of surviving components of mass between \(a/5\) and \(a/2\) contradicts the pruning rule. Otherwise use that rule on the union of the smaller components. This bound holds also up to a sufficiently small fixed multiple of \(h/L^3\). It has no additive term from old losses, even if the next rank is much smaller than \(Bq\). Call this component the giant.

## 2. The skeleton and short connections

Use two rounds of maximal small sets with **terminal** mass in place of the order in [the physical construction](expander_physical_bags.md#1-use-the-whole-physical-order-in-the-second-round). In J first remove maximal sets of terminal mass at most \(a/2\) with at most one exterior neighbor. Their respective terminal masses are at most \(16B\), including zero. In a connected graph these sets are disjoint and nonadjacent by the union test: for a nonempty intersection the exterior has size at least one, submodularity applies, and disjoint adjacent sets would absorb each other's one boundary site. Group those with the same boundary. The remaining block is 2-connected. Indeed the removed parts were each attached at one retained site, and a further separation at a single site would yield a small enlarged component with one contact still containing a retained site. The terminal weight per retained site including its groups is at most \(16B+1\); in particular there are more than three sites left.

Run the second round on the block with this weight and boundary at most two, mass at most \(a/2\). Enlarging by attachments shows each set has mass at most \(32B\). Thus the [two-contact suppression](width_cycle.md#2-a-genuine-simple-skeleton) applies: unions of two such small sets have small mass, nonempty intersections have boundary at least two, maximal sets are disjoint, nonadjacent and have different contact pairs. The remaining anchors with one link per private opening or single bare edge form a simple 3-connected skeleton. At a hypothetical separating pair restore all incident openings and attachments with each surviving component to find a small enlarged side. There are at least four anchors since a bounded number of anchors and their binomially many links carry only \(O(B)\) terminals.

After at most two physical deletions the surviving anchors are all in the giant, by 3-connectivity with mixed edge and vertex losses. A component with no anchor has at most \(32B\) terminals. An anchor of any later working graph is an anchor of J, since a new one inside an old private part could be cut off from the majority by the old one or two boundary sites. This inheritance uses only inclusion and high terminal mass. After suppressing up to two whole links including any direct edges, and at most four first groups at anchors, the graph is connected and the anchors remain. After one further site loss its giant misses \(O(B)\) current terminals. Indeed the removed parts carry \(O(B)\) mass and one may include all their poles with the further loss when applying the giant count. The [four-choice test](expander_physical_bags.md#3-two-edge-choices-with-physical-giants) is unchanged, measuring the large components by terminals. In particular any two ends of a single suppressed link qualify. Terminal-free small pieces do not supply a new large component.

At all stages clean by [the gate-slab lemma](expander_gate_slabs.md#4-a-cleaned-graph) at auxiliary parameter 20 and path threshold r, interleaving the above prunings and taking the single terminal giant after a cut. Require also that every private opening and hanging group have no simple path of order r. If one does, explicitly delete its poles and retain the majority. Its small mass ensures the long path is lost. These cleanings together cost \(O(|U|/r)=O(h^{1-\xi/2})\) explicitly on any one nested history. Each cut is paid by disjoint paths outside the retained graph, including when the cut itself meets those paths. The accounting is on U, also on fresh histories starting from a fixed working graph.

In a cleaned graph and after the stated suppressions, any feasible demand of at most three disjoint paths between terminal sets has total price \(O(rL)\) for some solution, counting ends. The pole sets of the suppressions fit within 20, and off them the tested graph has the required component property. This includes diameter \(O(rL)\) without a suppression and after the indicated connected suppressions. Every actual simple link transit costs at most \(r+1\).

## 3. A fresh cycle and a short tree of prescribed capacity

Every working J has a simple cycle in its central block with \(\Omega(h/L^3)\) distinct anchors linked by disjoint physical paths to different surviving A sites. Indeed for deletions of fewer than \(c_1h/L^3\) sites in J, with \(c_1\) sufficiently small, use the anchor sets of their giants. These sets are connected in the abstract skeleton by projection, nonempty, and pairwise intersect since the union of two deletions has a common giant containing anchors. A component without a surviving anchor would lie in one private part. Apply the [depth-first hitting path and ten-cycle proof](width_cycle.md#3-one-hitting-path-then-one-cycle) verbatim with these giants. Menger is on the whole J, with a possible one-site path. This gives the stated cycle and linkages. The cycle has length at most p, but we charge no cost for including the witnessing linkages in the tree below. This argument is made afresh at the current graph. It does not rely on the earlier chosen A sites still lying together on their first cycle.

Let a desired integer rank K satisfy
\[
                |U|/r=o(K),\qquad K L^6=o(h) .
\]
A buffer is a genuine rooted tree in J of diameter \(O(rL)\), with root anywhere prescribed in J, and order
\[
              O\left(rL+K(p/h)L^7\right).                       \tag{2}
\]
To build it, take \(\lceil100 B K\rceil\) or more of the linked anchors on the cycle above. Divide its cyclic order into consecutive intervals of at most r sites, choosing those intervals with the most linked anchors first. Since the total number is \(\gtrsim h/L^3\), at most \(O(1+K(p/h)L^6/r)\) such intervals suffice. Connect each by a short path from the prescribed root, then take a breadth-first tree on their union and the chosen portions. This gives (2), even for overlapping approaches. Only the chosen anchors **on** the cycle, not their links to A, have to be included.

Deleting fewer than K sites leaves a giant meeting this tree. At most K of the disjoint approach paths can be hit, and at most \((16B+1)K\) of their original A ends can be outside that giant. Thus the tree sends K disjoint paths to every half of the current A sites, by Menger. Fewer than \(K/2\) can have more than r edges by the order of U. Mixing uniform choices of short paths over these targets as in [the target averaging proof](../short_rank.md#3-a-short-distribution-out-of-one-buffer) gives a law of paths from the tree of length at most r satisfying
\[
           \Pr(v\text{ visited})\le 2/K,\qquad
           \Pr(\text{end}=v)\le 3/a,\qquad
                         \text{end}\in A .
\]
Here \(a=|A|\) originally and \(a-o(a)\) are still present. For example at each round use the half of current terminals with smallest accumulated mass. At the last increase of an endpoint it had at most twice the prior average, and its last increment is at most \(2/K\). Use sufficiently many rounds. Retain only the suffix after the last visit to the tree when sampling. To move from a prescribed contact to this suffix use the genuine tree route.

## 4. Scales

When \(p=O(h)\), take
\[
     M_0=\lceil h/L^{180}\rceil,\quad M_1=\lceil h/L^{160}\rceil,\quad
                 K_i=\lceil h/L^{20+12i}\rceil\quad(1\le i\le7).
\]
More generally at \(p\le h^{1+\xi/100}\), one may use
\[
     M_0=\lceil h^{1-7\xi/8}\rceil,\quad M_1=\lceil h^{1-3\xi/4}\rceil,\quad
                 K_i=\lceil h^{1-\xi/8-2i\xi/100}\rceil .
\]
Use a trial budget \(f=\lfloor h/L^{12}\rfloor\), first-stage budget \(f_0=\lfloor h/L^8\rfloor\), and \(D=\lceil rL^{12}\rceil\). For either choice

\[
      |U|/r+D^2=o(K_7),\qquad D^2=o(M_0),\qquad
      M_0=o(M_1),\quad M_1=o(K_7),\quad f L^2=o(f_0).
\]
In particular the largest tree order is \(o(f)\). Each later numbered tree has order \(o(K_i)\) relative to the rank of the previous one, with room for any fixed number of them. The total explicit amount in an \(O(L)\)-stage history at budget \(f_0\) is \(o(h/L^3)\). These calculations use only the size of U, not \(\ln|G|\). One never needs to pay a multiplicative factor for all the implicit losses in a tree's order.

[Closing and reuse of the trees](expander_terminal_closing.md) is the next step. [Finite checks](expander_terminal_trial_check.py) and [receipt](expander_terminal_trial_check.txt) cover the terminal sizes, the ordering of trees, and the numerical budgets.

# All partitions of a high-vertex cut and its equality case

2 January 2027 UTC. **Finite result.** This extends [Vivian 988](https://github.com/EvanDashRust/Conjecture-Killers/blob/50e942845769bab22621e0963a547f1f8467eed7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-988.md) by paying only the sites actually split at a partition and using both sides of the minimum test. We require the high set S to be **independent**. This is automatic in a true one-defect minimum H chosen secondarily with the fewest edges, since an edge with both ends of degree at least four could be removed. Use the stated degree in this same representative. There is no transfer of a specific cut from an unreduced graph.

## 1. The two-sided test

Let H be a true vertex-minimal one-defect counterexample with genuine bivalent q, and let S be an independent set of s vertices of degrees at least five. Denote the components of \(H-S\) by \(A_0,\ldots,A_k\) with q in \(A_0\), taking \(k\ge1\). For \(v\in S\), let \(b_i(v)\) count its actual incidences in \(A_i\). For any nonempty \(I\subseteq\{1,\ldots,k\}\), write \(b_I=\sum_{i\in I} b_i\).

There are at least **two** different v with \(1\le b_I(v)\le2\) and at least **one further** v with
\[
                          1\le \deg_H(v)-b_I(v)\le2 .           \tag{1}
\]
In particular each of the three is actually incident on both sides. The first two follow from V988 by retaining the components of I and all their actual contacts. Fewer such sites would give a strict one-defect subgraph, pruning a sole leaf if necessary. For (1) retain instead all complementary components with their actual contacts, omitting sites of S which have **no** remaining incidence. Every ordinary site there has its original star including q, and the only possible further low sites are those contacts. At least one positive degree is below three. Independence of S ensures the exact complementary count. Since the original degree is at least five the labels for the two tests are disjoint.

For each partition of the \(k+1\) components into \(r\ge2\) parts, call a label crossing if it sees at least two parts. Then
\[
                        \boxed{\#\{\text{crossing labels}\}\ge r+1.}   \tag{2}
\]
Indeed every nonroot part gets a crossing site with all but one or two incidences in it, by (1). The root part gets two such sites from the first test on all the other parts together. These \(r+1\) sites are distinct since each is strictly concentrated in its part. The partition may be chosen after seeing **all** the incidence multiplicities. A high vertex wholly within one part cannot be used for (2).

## 2. Actual assignments and distinct paths

At the finest partition choose one of those sites at each nonroot and two at the root. Call the chosen sites assigned, the indicated component the home, and every incidence of an assigned site outside its home an arrow from its home to the receiving component. Each assigned site has one or two arrows. The remaining
\[
                                l=s-k-2
\]
sites are extra. Consider only arrows of the assigned sites for the next counts. The resulting directed multigraph on components has at most l sink strongly connected classes not containing the root. Indeed any such class receives the witness (1) in the sense of a high vertex concentrated there but sending an incidence out. No assigned label can do that. Different classes cannot use the same extra label.

The number of source strongly connected classes missing the root is at most \(2\max(0,l-1)\). For any nonempty union of these classes the first test of §1 requires two different sites with one or two incidences into the union. An assigned site based inside has at least three, and one outside would supply an incoming arrow. Thus both are extra. Choose one, remove all of the at most two classes it touches, and iterate. That label cannot pay again. At least two are needed before the last step. In particular with at most one extra site the root reaches every component on the assigned arrows.

Independently, even after prohibiting any two high sites, one can connect all the ordinary components in a tree with a different actual high site at every link. Here is the finite argument for the selection. Replace each available site by the clique on the components it meets, keeping its name as edge color. Every partition into r parts has at least \(r-1\) crossing colors by (2). Take a largest forest of differently colored edges. The following exchange proof supplies the required criterion.

Start by flagging every unused color. Flag every edge of each flagged color. Whenever a flagged edge outside the forest has its ends in one tree, flag the colors on its unique forest path, continuing to closure. If an outside edge ever joins different trees, a larger forest is possible. To verify this last assertion use a shortest exchange sequence \(e_0,f_1,e_1,\ldots,f_j,e_j\), with \(e_i\) outside the forest, \(e_0\) of unused color, \(f_i\) on the original forest path of \(e_{i-1}\), \(e_i\) the color of \(f_i\), and the final \(e_j\) joining different trees. Its colors can be taken distinct. Add \(e_j\) first and then for i descending from j to 1 exchange \(f_i\) for \(e_{i-1}\). The entire original forest path for \(e_{i-1}\) is still present since it uses no later \(f_m\), by shortestness of the sequence. Thus these exchanges preserve acyclicity and at the end the colors are distinct. This proves the assertion.

At closure every edge of a flagged color lies inside a component of the flagged forest edges. If the original forest was not spanning connected, contracting the flagged forest edges leaves more parts than the number of unflagged colors plus one. Only unflagged colors can cross and all were in the forest. This violates the criterion. With the resulting tree fixed, choose an actual incidence at each end of each link and one tree inside each ordinary component joining its required feet. The union is a physical tree, with possible repeated feet at a single ordinary site. No vertex-disjointness within a component is asserted.

## 3. Equality gives a linear list of exact two-pole bodies

Assume now \(s=k+2\). There are no extra labels. For a nonroot index i write \(u_i\) for its incoming arrow count, \(v_i\) for its outgoing count. The root has counts \(u_0,v_0\). At every nonroot \(u_i\ge2\), with arrows from at least two distinct high sites. Also \(v_i\le2\), \(v_0\le4\) and \(u_0\ge1\) by (1). Hence
\[
         \boxed{\quad
          \sum_{i=1}^k ((u_i-2)+(2-v_i))=v_0-u_0\le3 .\quad}      \tag{3}
\]
In particular all but at most three nonroot indices have \(u_i=v_i=2\). The arrow graph is strongly connected. Every nonempty group of nonroots has at least two incoming source labels and at least one outgoing arrow by §1. This gives both reachability directions with the root. It does not require balanced orientations at the exceptional components.

For each such regular index i let \(x_i\) be its unique home site, and put \(K_i=H[V(A_i)\cup\{x_i\}]\). The two incoming incidences are single edges from different high sites to ordinary feet \(a_i,b_i\). Every other vertex in \(A_i\) retains its full star; \(x_i\) has degree at least three in \(K_i\), missing precisely its two outgoing incidences.

The feet are distinct. Otherwise only one ordinary vertex could be low, and its degree is at least one. Prune it if a leaf to get a strict smaller admissible graph. Once distinct, both must actually be bivalent in \(K_i\), since otherwise at most one bivalent would remain. Thus
\[
                K_i\text{ is a connected strict two-defect pole}
                     \quad\text{with terminals }a_i,b_i .
\]
The two feet are globally cubic. Every nonbridge block lies on their chain, since an off-chain component has only one joint, and would have no original deficiency off that joint. The same pruning contradiction excludes it. Each nonbridge has both ends bivalent in that block by strict comparison. The site \(x_i\) is not an articulation since \(A_i\) is connected. Thus it belongs to one nonbridge block. The \(K_i\) are actual disjoint graphs, each missing exactly the two incoming edges at its terminals and two outgoing edges at its one special site. The description does **not** make that special site globally full inside the test.

## 4. Independent physical turns on an arbitrary circuit of regular indices

Use the undirected multigraph of the arrows, on just the regular indices. Every simple circuit has a true physical lift. At one visited i take the two incoming feet if both edges enter, one incoming foot and \(x_i\) if one enters, or use the trivial turn at \(x_i\) if both leave. The local paths can be any simple paths within \(K_i\) at those ends. Choices in distinct visited components are independent. Use each corresponding arrow as its single physical edge. Parallel pairs also lift, since a repeated actual edge is impossible and an incoming foot is distinct from its owner. Every nontrivial local turn has a unit price step by [Astra spare_unit](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/spare_unit.md) at the two real terminals, or at an incoming foot and the high site with the other foot as the single spare.

For each individual directed arrow into a regular index i, its edge plus the through prices between its foot and \(x_i\) include a power of two, allowing two. If the foot is adjacent to \(x_i\) take two. Otherwise add the missing edge between them **inside \(K_i\)**. Both become full and the other foot is the only bivalent, so a dyadic is forced and it uses that edge. Replace the test edge in the price count by the true arrow. For directed simple circuits one may therefore simultaneously choose an actual power at every step. For example a directed reciprocal pair cannot offer one common such power. These powers need not coincide across the entire circuit.

## 5. Boundary of the result

The cut counts and block shapes need only the stated finite comparison. No proof of the existence of a small nearly tight independent high separator is supplied. Many additional sites can remain unassigned, a regular row can have an unbounded ordinary order, and the physical choices on different circuits need not be jointly usable. The charge in (3) controls incidences between components, not the degree carried **inside** the component.

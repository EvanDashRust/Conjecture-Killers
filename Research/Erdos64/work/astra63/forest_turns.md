# Complementary forests for the exact missing terminal price

Here is a finite parity identity for arbitrary simple graphs, with a direct proof. It arose from the [two-color calculation](support_quota.md), but requires neither a field extension nor a matrix argument. The price on each physical edge is one. A power includes one and two. A dyadic cycle has length \(4,8,16,\ldots\).

## Two immediate cases

1. In a connected cubic graph G, if there is no dyadic cycle, an **odd number** of spanning forests F have both properties below.
   * Every component of F has even order.
   * The edges outside F form a disjoint union of paths of orders \(2,4,8,\ldots\), with isolated vertices allowed.

   If G instead has a single bivalent q and all other sites cubic, require each component of F to have an even number of **cubic** sites. A singleton q is permitted as a component of F. Again the number of such forests is odd in the absence of dyadics.

2. Let B be a simple graph with exactly two bivalents s,t and all other sites cubic, having no dyadic cycle. Then
\[
\begin{split}
  \#\{\text{simple }s,t\text{ paths in B of lengths }2,6,14,30,\ldots\}
   \quad \equiv\quad
  \#\{F\text{ spanning forest of B}:\;
       \text{all components even, and}\\
    \text{every nontrivial component off its edges a path of power order}\}
               \pmod2 .                                         \tag{1}
\end{split}
\]
This applies at the actual bivalent q when \(B=H-q\) is subcubic. In that case the left count must be zero because an occurrence closes through the two edges at q. At any given finite order, oddness on the right contradicts that case directly. The tests below also work after prescribed erasures, with the parity condition changed as specified.

In either case a successful forest has a large complement. Write n for the order, b for the number of bivalents, c for the number of components of F, and p for the number of nontrivial paths in the complement. The complement contains
\[
                  (n-b)/2+c \text{ edges,}\qquad
                  (n-b)/2+c+p \text{ nonisolated sites}.
\]
For cubic G this requires some path of order at least four. These counts concern **actual** edges. A contracted weighted edge should first be realized by the selected true path if the result is used on a subgraph.

## The general identity

Take any finite simple graph G. Fix an even-cardinality set A of terminals. For the two cases above take \(A=\varnothing\) or \(A=\{s,t\}\), respectively. Write \(\partial E\) for the set of sites of odd degree in an edge set E and put \(X=\partial E(G)\mathbin\triangle A\). All subgraphs specified by edges use the full vertex set, including isolates.

The following counts have the same parity.

* **Circuit and path count.** Take edge-disjoint simple dyadic cycles, and simple paths pairing the sites of A in any matching. Each path must have length \(2^j-2>0\). All these objects must be edge-disjoint, including between cycles and paths. They may meet at vertices. A terminal may occur internally on another path. Count the actual collection, not just its union. Include the empty choice when A is empty.
* **Forest count.** Take a spanning forest F, with each component containing an even number of sites of X. Set \(D=E(G)-E(F)\). At each vertex pair the incident D half-edges, leaving one loose end there if the degree in D is odd, and none otherwise. Require the resulting trails to be open, with lengths \(2^j-1>0\). Count the actual choices of F and of all the pairings. These trails need not be simple in general degree. A pairing is unordered and there is no orientation factor.

In the first case above, an ordinary cubic site cannot be isolated in F by the condition on X. Hence D has degree at most two throughout, and the allowed trails are just disjoint paths. In the second case all sites belong to X and the same conclusion holds, with the extra fact that s,t have D degree at most one. No pairing choices remain on a given admissible D. This gives the stated special cases.

### A marked set of unused edges

Temporarily allow an arbitrary complement \(F=E(G)-D\). In addition to a pairing of D with the prescribed open trails, choose \(B\subseteq F\) so that
\[
                       \partial(D\cup B)=A .
\]
There are no choices unless \(\partial D\triangle A\) has even intersection with each component of F. This is exactly the condition on X, since \(\partial F\) has even intersection with each of its own components. When feasible, the choices of B form a translate of the binary cycle space of F. The parity of their number is one precisely for forests. Equivalently, one can choose B uniquely in each tree by leaf stripping, and toggle a fixed circuit freely in any cyclic component. This proves that the augmented count has the same parity as the required forest count.

Reverse the order of counting. First fix \(S=D\cup B\) of boundary A. A **transition system** on S pairs all its incident half-edges at each site, leaving just one loose half-edge at each site of A. It decomposes S into closed and open trails. Mark the edges of B on these trails and call the others selected. Require every nonempty run of selected edges to have length \(2^j-1\). Forbid a wholly selected closed trail. A wholly selected open trail counts as one run. We claim that for fixed S and B, counting such systems gives precisely the parity of the previous admissible D pairings.

To check this, retain just the selected-to-selected transitions at a vertex and call the number of remaining selected incidences k. There are h incident B edges. For a vertex of A add one dummy half-edge which must be paired and serves as the loose end of the full system. Now there are \(l=h+\mathbf1_A\) available partners for the k residual selected ends. Each must be paired to a different one of the l and the rest of those l are paired with each other. The number of choices is zero if impossible, and otherwise is
\[
                     l(l-1)\cdots(l-k+1)\,(l-k-1)!! .
\]
Use \((-1)!!=1\). We always have \(l\equiv k\bmod 2\). Thus the local parity is zero if \(k\ge2\), and one for \(k=0\) or \(k=1\) according to its required parity. These choices at the different sites are independent. They do not alter the selected runs, which depend only on the retained selected-to-selected transitions. This proves the claim, including repeated sites of an open trail and uses of terminals in nonterminal roles.

### Why the two prices differ by one

For a fixed transition system mark its trails independently. Work modulo two with
\[
           T(z)=z+z^2+z^4+z^8+\cdots,\quad
           T+T^2=z,\qquad (1+T)^{-1}=T/z .
\]

On an open trail of length m, put a formal mark just before its first edge and just after its last. The successive distances between marks, including the real marks on B, are an ordered composition of \(m+1\) into positive powers. Indeed a gap of d contains \(d-1\) selected edges, including possibly zero. Each composition determines all real marks. The parity is
\[
                  [z^{m+1}]\,(1+T)^{-1}=[\,m+2\text{ a power}\,].
\]

On a closed trail of length l fix one reference edge and one reading direction. There is at least one mark. Identify the unique block starting at a marked edge and ending just before the next marked edge that contains the reference. For first block length d there are d choices of the position of the reference, and the remaining length \(l-d\) has an ordinary composition. Only \(d=1\) contributes modulo two. The parity is therefore
\[
                   [z^{l-1}]\,(1+T)^{-1}=[\,l\text{ a power}\,].
\]
This argument uses the actual positions and does not divide by the number of marks or by the length. It also handles one mark.

### Removal of nonsimple trails

It remains to sum over transition systems on a fixed S. Group by the partition of the edges into the actual edge sets of the trails, recording endpoints of open trails. For a closed trail with edge set K one must count the pairings on K yielding **a single** closed trail. If K is a simple cycle the choice is unique. If a site has degree \(2d\ge4\), fix all pairings away from that site. Either a closed component already detaches, or the remaining paths join its \(2d\) incidences in disjoint pairs. To complete one closed trail there are \(2^{d-1}(d-1)!\) choices. Indeed fix a first pair and its direction, order the other pairs and choose their directions. This is even. For an open trail add one distinguished auxiliary edge between its two distinct ends, allowing a parallel edge. Closing through it gives the same count, which is odd only for a simple path. These arguments apply independently on different edge sets of the partition even when they meet at a site. The length tests were determined by the edge sets and do not refer to any direction.

Thus only actual simple circuits and simple paths of the stated prices contribute. This finishes the identity. In particular it is not a count of lifted walks in a double cover or of all even sets of one total size.

## All erasures and the exact finite terminal reduction

Use any spanning subgraph of B without changing A. In particular while B has no dyadic cycles the forest count with \(A=\{s,t\}\), using the **remaining** odd degrees in X, is just the parity of its simple \(s,t\) paths of length a dyadic minus two. Thus the following are equivalent.

* The missing terminal price occurs.
* For some erasure set the forest count is odd.

For necessity retain just one witnessing path, allowing isolates. For sufficiency use the identity. The equivalence itself is not a nonvanishing argument. A useful restriction is that when erasing edges from a subcubic two-pole B, every original cubic site of degree three in the retained graph is still in X and cannot be isolated in F. All other sites still have degree at most two. Consequently the complementary trails are still disjoint paths and there are **no pairing multiplicities at all** in this entire test family.

For the undeleted graph with \(A=\varnothing\), the forest parity equals the parity of all packings of dyadic circuits, including the empty one. The existence of a spanning subgraph whose forest parity is even is therefore equivalent to a dyadic, by retaining just one dyadic cycle in the reverse direction. A graph without dyadics forces oddness on **every** spanning subgraph with this choice of A. The complementary forest conditions are exact on arbitrary finite witnesses, not only on graphs embedded into a growing class.

## Local evaluation on actually priced slots

A chosen true price w on an edge can be represented by a chain of w physical edges with private interiors. Different chosen edges may be used simultaneously only with the stated privacy. For the integer test one need not insert all the bivalents of the chains. Assume the terminals in A are original logical sites. At a chain of length w the following states, with multiplicity **one modulo two**, suffice.

* Take the whole chain in F, or the whole chain in D.
* Otherwise keep a prefix of i edges and a suffix of j edges in D. Use straight stubs stopping at private loose ends, with a zero stub omitted. For \(i+j>0\) admit the state exactly when
\[
                    w-i-j \text{ is a positive power of two}.
\]
  For \(i=j=0\) admit this extra disconnected state exactly when w is **not** a power of two. In both cases \(i+j<w\). This state does not connect the two logical ends in F.

Indeed if the chain has an F edge, the first and last such positions are \(i+1,w-j\). Their distance \(w-i-j-1\) must be composed of powers, by the run test. The parity of the number of choices is \([w-i-j\text{ a power}]\), including coincident positions. The case \(i=j=0\) counted the all-F choice once, which was retained separately because it joins the ends. Removing that choice gives precisely the additional state in the rule. Internal D runs that do not reach a logical end are already accounted for by the composition. No interior chain vertex belongs to X. Hence F components meeting no logical sites may be ignored. Connectivity of the others, and the forest condition, use exactly the whole F edges. For the D test concatenate weighted through edges and stubs using the retained pairings at logical sites, rejecting any closed component. Each open trail must still have its full **sum of true prices** one below a power. All this is independent of the order of a donor off its chosen path.

At true power prices the extra disconnected state without stubs disappears. Thus every omitted tree link in a contributing forest uses a true through path or charges at least one positive stub. For example with the power-two root return the broken option is just one stub of length one at either of the two ends. This local rule applies on any actual chosen paths through a [rigid torso](rigid_connector_budget.md), including a chosen physical exterior only at its real cost, or on a tree expansion of a [second quotient](weighted_second_quotient.md). A counted closed circuit in such a selected support is physical. No assertion that all possible arm or slot choices can be used at once enters the test.

## A sharp parity warning

The parity alone on the undeleted graph can cancel. Take two internally disjoint paths of six edges each from s to t, with no other edges. There are two target paths and the sole cycle has length twelve. There are also an even number of the corresponding forests. Deleting one edge of the first path isolates the second as a witness in the terminal test. This control has extra bivalents and only illustrates why one should keep the erasure family.

The missing implication at an actual one-defect minimum is now a concrete one. For a subcubic two-pole B with no dyadics and the full internal cubic degrees, force an erasure with odd terminal forest count, or construct a smaller admissible comparison. For a cubic minimum an even closed forest count on some erasure suffices. Full degree alone is not being asserted to have solved either parity problem.

## Replay

See [the checker](check_forest_turns.py) and [receipt](check_forest_turns.txt). They independently assemble the circuit/path side, the local transition and forest side, and the weighted chain compression. The high-degree cases use raw local pairings including nonsimple trails. Run with Python 3 and assertions enabled. These checks test the identity, not the absence of a finite counterexample.

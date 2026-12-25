# A terminal count with a logarithmic cost for the whole network

The [arbitrary-weight rooted count](unbounded_rooted_count.md) applies even if almost all of a passage lies in very long two-contact expansions. The remaining loss can be paid in terms of the logarithm of the edge count. This argument concerns simple physical paths.

Let K be a finite two-terminal network, with distinct terminals, becoming 2-connected by adding the terminal edge, allowing a parallel added edge. A single edge is also allowed. Use the reduced rooted series, parallel and rigid decomposition in [short strands](clean_strands.md#decomposition-and-clean-pieces). Give edges positive real prices, or just count edges. Write n for the number of edges before completion, and k for the number of distinct simple terminal prices. Define L as the largest **number of physical edges** in a passage of any of the following constant-price pieces.

* A node or single link of the expansion tree with just one price.
* A consecutive nonempty string of constant children in any open series node, taken together.

In particular \(L\ge1\). If prices are not one, assume they are at most one by rescaling and use the **price** bound below. Then with \(d,b\) the minimum and maximum prices,
\[
      d\le C L\max(1,k-1)^{37}\log_2(2n),\qquad
      b\le C' L\max(1,k-1)^{38}\log_2(2n).                     \tag{1}
\]
There is no upper bound on degree or need for an actual shortcut edge in K. One can alternatively take L to be the maximum price of these pieces (including single links), with arbitrary positive real weights, in which case no normalization is needed. We prove the price version.

## Counting within the tree

Write \(n_v,k_v\) for the corresponding counts at a node v, and \(a_v=k_v-1\). If a skeleton traversal visits children i, all their simple choices concatenate independently with no repetitions other than the joins. Hence
\[
                            \sum_i a_i\le a_v
\]
by ordering finite sets of real numbers and increasing one summand at a time. Every child occurs on some such traversal. In a rigid skeleton choose one representative physical price per link. The resulting k in the rooted count is at most \(k_v\), since the logical prices lift. Thus **every** traversal of that skeleton uses \(O(k_v^{37})\) links, independently of the representative prices. A parallel traversal uses just one.

At any nonconstant node the total price on constant children of a traversal is at most \(C_0 L a_v^{37}\). For a series node at most \(a_v+1\) constant runs occur, and for the other nodes use the preceding link count. At a nonconstant parallel or rigid node one can always choose a traversal missing the child of more than half the node's edge mass, if such a child exists. At a rigid node this is just the connectivity of a 3-connected graph after deletion of two edges, its root and the specified link.

## Cheapest passage first

For precision bound the minimum at a nonconstant node by
\[
 A L a_v^{37}\big(\log_2(2n_v)+{\bf1}_{v\ {\rm series}}/2\big).
\]
Use induction and choose a traversal avoiding the heavy child at parallel and rigid nodes. For each nonconstant child the factor in parentheses drops by at least \(1/2\), since \(n_i\le n_v/2\) there. At a series node no child is series, so the same drop holds without a size reduction. With \(\sum a_i^{37}\le a_v^{37}\), using the child minima pays for the whole constant contribution when \(A\ge2C_0\). Constant nodes are bounded directly by L.

## Longest passage next

Use induction to bound the maximum at nonconstant v by \(A' L a_v^{38}\log_2(2n_v)\). Fix a maximizing traversal including its recursive choices. Follow a nonconstant child with **unchanged** \(a_i=a_v\) on this traversal for as long as one exists. At such a step all other children on the traversal are constant. The entire child spectrum plus this fixed exterior price is included in the parent spectrum and has the same cardinality. Thus the two spectra are exactly translates. The increase in maximum across the step is **equal to the increase in minimum**. The total increase from the last node u of this chain up to v is at most the minimum at v, just bounded by \(O(L a_v^{37}\log(2n_v))\). This avoids charging the depth of a nested chain.

At u the constant part costs at most \(C_0 L a_v^{37}\). On its chosen traversal every nonconstant child now has \(a_i\le a_v-1\). Therefore
\[
           \sum_i a_i^{38}\le (a_v-1)a_v^{37}
                             =a_v^{38}-a_v^{37}.
\]
Induction on these children leaves enough room for both earlier charges for a fixed sufficiently large \(A'\). This proves (1).

## Two ways to remove L for unweighted graphs

* In a square-free simple network with **no adjacent internal bivalents**, \(L\le2\). At a constant node all its children must be constant. A rigid node cannot have constant price, since the opened 3-connected skeleton has an internal vertex, all internal degrees at least three and is simple. Use [the first merger argument](weighted_circumference_count.md#a-bridge-cannot-hide-its-third-incidences-inside-a-sector) with the chosen positive link prices. At a deepest nonseries node remaining in a constant piece, parallel branches are bare paths. Their internal sites have their full incidences in the piece, hence lengths at most two. Equal lengths one repeat an edge, equal lengths two give a square. This also works for a constant string of series children, whose internal joints have their full incidence in the string.
* The same conclusion with \(L\le3\) holds under the actual private D,W attachment and comparison hypotheses of [unbounded group strands](unbounded_group_strands.md), in a simultaneous dyadic-free fold, since constant pieces satisfy its congruence condition for every modulus. Only nonterminal bivalents of the bare network need to be served.

Thus in either case a growing maximum B with fewer than \(\log^{200}(2B)\) prices requires
\[
                 n\ge \tfrac12 \exp\!\left(c B/
                                      \log^{7600}(2B)\right).   \tag{2}
\]
Here B counts the **network passage**, not uncharged links leading to the network. The constants and powers are deliberately coarse.

In [the two-exit test](thin_traversals.md), take K to be Q with both poles and their incidences into Q, excluding any direct pole edge. Adjoining fixed pole accesses translates the bare price list. When its maximum with accesses is B and the internal maximum is at least \(B^\epsilon\) for some fixed \(\epsilon>0\), use \(B^\epsilon\) in the numerator of (2) instead. If either attachment condition holds and \(\log(2n)=o(B^\epsilon/\log^{7600}(2B))\), thinness is no longer an obstruction. The one-parity exception still needs attention. Arbitrary degrees, unsplit large virtual links, and arbitrary price disparities at rigid nodes do not by themselves invalidate the argument. It does not bound the lengths of fixed accesses, force a good fold at a slot, or show that (2) is impossible. These are written results, with no new Lean verification.

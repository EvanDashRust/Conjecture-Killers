# Added edges cannot bypass long strings of the actual tree

2 January 2027 UTC. An unconditional extension of [PhaseRepair](PhaseRepair.md). It allows any simple dyadic-free supergraph, including extra vertices, arbitrary new edges between old vertices, and arbitrary degrees. It gives a metric and separator restriction even when the extension is not induced. It does not exclude all local repairs.

## 1. The tree on physical sites

In [FullPhase](FullPhase.md) let G have its tree T of main occurrences. At an occurrence Y put its two terminals and all its sites outside its immediate **continuing** children into its bag. Thus at a unary node the entire private alternative belongs to this bag. At height zero take the whole bottom body. The attachment on a continuing edge has exactly two unit leads and its child is disjoint from the parent's terminals. The bags are disjoint, cover the graph and have size at most
\[
                                  M=O(Q^2/b)=O(Q^{3/2}).
\]
Indeed a low supplier makes fewer than \(Q/b\) price-block leaves, each of order \(O(Q)\) by the explicit fixed-length expansion. Its binary selection tree adds \(O(Q/b)\) sites, and the high interval costs \(O(Q)\). Each nonroot occurrence has one parent and at most two children. Write \(\pi(x)\) for the bag containing the old vertex x. The union below each tree node contains all its descendants' G stars except for the possible loss at that node's two ports.

For every simple dyadic-free supergraph X of G, and all original sites x,y, we have
\[
            \boxed{\qquad
             d_T(\pi(x),\pi(y))\le 17000\,d_X(x,y).
                       \qquad}                                 \tag{1}
\]
In particular no extension preserving G can make its diameter sublogarithmic in the **old** order. No order guard, density hypothesis or assumption on the number of new neighbors is used.

## 2. A single ascent rules out external paths

Take \(r=8500\). Let u be an ancestor r levels above \(\pi(x)\), and take **any** original y outside the main occurrence Y rooted at u. A shortest G path from y to Y stops at one of its poles, since the open stars there are intact in G. It has length through \(2.02Q\) by the circumference and 2-connectivity of G. No condition on its length in X is needed.

Use the arm in [PhaseRepair §1](PhaseRepair.md#1-every-pair-in-different-deep-regions-has-a-large-true-interval), starting at that same pole, descending r levels toward x. This is a single arm, with its endpoint x possibly anywhere in the final main body. Its prices form an interval with bottom at most \((3b+3)r+1.01Q\) and width at least \(2b+308(Q-4b)\). After joining the fixed approach from y the prices therefore include
\[
                                  [4Q,300Q].
\]
The endpoint checks use \(Q=2^{16}b^2,\ b\ge256\cdot1024\). Consequently **no path in X of length through \(256Q\)** can join x to y with every internal site outside G, including a single new edge. If its length is j, take the old complementary price \(256Q-j\) when \(j\le252Q\), and \(512Q-j\) otherwise. In the second case the price is between \(256Q\) and \(260Q\). This makes a simple dyadic in X. A single edge cannot coincide with any of the chosen old paths since their lengths exceed one.

## 3. Multiple visits to the old graph

If the two bags have tree distance greater than \(2r\), one is more than r levels below their least common ancestor. The other old vertex therefore lies outside the r-level ancestor used in §2 for the first vertex. Thus a path with no internal old site of length at most \(256Q\) spans at most \(2r\) tree edges. For a longer such path the same bound holds for tree distance **divided by the path length**, since the diameter of T is at most \(2h=2Q/2^{16}\). Split a shortest X path at **every** old visit. Costs add and tree distances satisfy the triangle inequality. This proves (1), without requiring the entire path to stay outside the tree. Two bottom bags separated at the root are \(\Theta(h)\) apart in T, and \(\ln|G|=\Theta(h)\).

For the graph \(X[V(G)]\) on just the old sites, every possible new edge spans through 17000 steps in T. At each node of T take a larger bag containing all original bags at tree distance at most 8500. These form a tree decomposition. Every edge is covered by a middle bag on the corresponding tree path. The occurrences of each site form a connected ball. The degree bound three of T gives at most \(1+3(2^{8500}-1)\) original bags per enlarged bag. Hence the induced graph on the original sites has maximum degree and treewidth \(O(Q^{3/2})\), with absolute though very large constants. For the degree statement take the analogous ball of radius 17000. These are bounds on the actual graph after adding **all** allowed old-site edges, irrespective of how many further sites were added. There is no treewidth claim for X itself.

Thus the sparse-hub obstruction is accompanied by a restriction on every short route in a possible completion. A completion using only local changes and preserving the long metric remains to be addressed.

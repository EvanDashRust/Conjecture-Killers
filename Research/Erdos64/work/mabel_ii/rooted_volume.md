# A subexponential order bound from the rooted path length

1 January 2027 UTC. This uses genuine folding below N, in addition to graph connectivity. The [cost of branching at a cut](../astra63/cut_order_bound.md#count-the-branching-toward-actual-labels) restricts how the mass of an arbitrary set of **targets** can split. We keep the target set in a recursive path problem. This allows two different blocks to pay additively for the logarithm of that mass on one simple path.

## 1. Setting and estimate

All logarithms in this note have base two. Let \(B\ge16\) be an integer. Take a finite simple graph G of logical sites with \(1\le|S_0|\le B\) exceptional sites. Suppose

* every simple path of G has at most B vertices,
* every site outside \(S_0\) has degree at least three,
* a real edge is a whole private slot as in the [physical decomposition](../astra63/general_pole_geometry.md), with maximum at most \(2^B\), and **all** edges are real,
* the physical graph on these slots is simple, dyadic-free and of order below N. Interior sites of every retained slot have full degree at least three. Bare physical edges are allowed throughout.

No promise is made about the stars of the exceptional sites. One may also work at physical order N if \(|S_0|\ge2\), the graph is 2-degenerate and the exceptions contain a physical site of degree at most two, disjoint from the interiors. In that case every comparison below making a new graph must have smaller order. In applications, when taking the projection on a set of sites S we only require the linear edge bound. If the projection has order N use the extra check below.

Put
\[
         J=128\log B,\qquad
       f(t)=t\max(0,\log(t/J))\quad(t>0),\qquad f(0)=0 .
\]
For \(S\supset S_0\) let H be a block of \(G-S\) (including a bridge or an isolated vertex), x any site of H and A a nonempty set of targets in H. Let p be the largest length in edges of a simple path in H starting at x and **ending in A**, allowing a trivial path. We prove, at \(|S|+Bp\le2B^2\),
\[
                     16p\ \ge\ f(\log|A|).                              \tag{1}
\]
A consequence for the whole graph is
\[
          |V(G)|\le F(B):=
              B+B^{12}\,2^{\max\{128\sqrt B\log B,\ 38B/\log B\}}
                   =2^{O(B/\log B)} .                                    \tag{2}
\]
The purpose of the explicit numbers is to keep the dependencies on B visible. For small B the [ordinary exponent](slot_counts.md) is usually better.

## 2. Branching along the block tree

We give the details also for logical slots. At every cut \(S\supset S_0\), \(c(G-S)\le 2|S|\) by the first-vertex argument of [slot counts (1)](slot_counts.md#1-component-accounting). Indeed G is 2-degenerate since a 3-core would lift to a physical 3-core. In the order-equality version use the asserted degeneracy. Under the full physical assumptions at order N, a logical 3-core avoiding a deficient exceptional site also lifts to a smaller physical 3-core. Removing levels from \(G-S\) therefore at most triples the accumulated size. In particular
\[
                         |G|\le |S_0|3^B                               \tag{3}
\]
by a rooted spanning search of depth at most B, for instance a depth-first forest in \(G-S_0\). In an undirected depth-first forest the ends of an edge are comparable. Alternatively remove one arbitrary vertex per component and then take, in each daughter component, a neighbor of the vertex just removed. The ancestors then form a simple path. For a block H of \(G-S\) with circumference l, when H is 2-connected,
\[
                             |H|\le |S|\,3^l .                           \tag{4}
\]
Use [treedepth at most circumference](https://arxiv.org/abs/2211.11410). Deletions inside H cannot create components joined outside H in \(G-S\), because every outside portion attaches to H at just one vertex. Thus one may count its own elimination levels by the component bound of G.

In each component of \(G-S\) root the block tree at an arbitrary actual vertex. Use one node for every actual vertex and a center joined to all its sites for each block, including a center for each bridge. A singleton uses only its own site. Let \(W_v\) consist of v and all actual sites below it. Depth here counts centers, at most B because one can traverse the chain of blocks by a simple path. Call v heavy if at least three edges from \(W_v\) go to S. Heavy sites are ancestor-closed.

**Power charge.** At one depth, use the disjoint heavy portions \(W_v\). Keep the subgraph on such a portion with its incidences to S, restoring all those whole slots, and merge the S contacts to a single site z. A duplicate gives a true length-two opening between different S labels. Otherwise z has degree at least three. Every other vertex except possibly v has degree at least three, since no descendant can have any other lost neighbors. If v is a leaf, prune it. The remaining neighbor loses one incidence, so there is at most one bivalent. The leaf case leaves a nonempty graph since z had at least three incidences. There is no isolated v since \(W_v\) is connected and heavy.

The comparison is strictly smaller than N, also at equality by compression of the whole set S to at most one site. Thus in the simple case a dyadic cycle opens to an actual path between two distinct S labels, since a same-label opening would be an old dyadic. Apart from the labels, all its slots belong to this portion. In particular its length in the physical graph is at most \(B2^B\) by projection to a simple logical path. There are at most \(2B\) powers including two. Different portions use distinct open interiors and distinct incident slots, even across repeated labels. At each power duplicate edges would give a doubled power and a projected dyadic cycle would lift with that multiplier. Consequently the projection on S is simple and dyadic-free and has at most \(2|S|\) edges by strict comparison. In the equality setting, when a projection is nonempty there is at least one original vertex outside S, so \(|S|<N\) as well.

For \(|S|\le2B^2\) there are thus at most \(4B^2|S|\le B^5\) heavy vertices over all depths. This is the folded comparison from [the physical order argument](../astra63/cut_order_bound.md#count-the-branching-toward-actual-labels) with true slots and the path bound in place of a separate low-circumference test.

**Light portions.** For a nonheavy u the subtree \(W_u\) contains at most \(2B\) descendant block centers. In fact each child block below u and all its descendants excluding the parent site must have an incidence to S. Otherwise that entire nonempty part, with the parent joint restored, gives a one-defect graph after pruning the joint if necessary. It is strictly below N since it avoids S. Equivalently here the omitted portion would be attached at only one site with all other real stars full. At any one depth these portions stemming from different centers are disjoint and each consumes one of at most two incidences. This proves the bound.

Let U be the first light sites, whose proper ancestors are heavy. Their portions are disjoint and cover all light sites. There are at most \(B^6\) groups of first light sites formed by a **common parent block**, treating an actual tree root separately. Indeed, after deleting the heavy sites as well as S, first light sites in different such groups are in separate components. The incidence-tree path between incomparable first light sites with different parent centers passes through a heavy actual vertex. The total is at most \(2(|S|+B^5)\le B^6\).

## 3. Paying for a target set with two blocks

Here is the exact selection used below. In one or several components of \(G-S\) specify m targets, \(m>B^{12}\), and choose an entrance in each component, rooting its block tree there. It is also permissible to restrict a component to an initial connected union of whole blocks containing that root, with no targets in the omitted parts. All costs can then be taken within the restricted graph. A singleton restriction is allowed.

There exist integers \(m_1,m_2\ge1\) with
\[
                       m/B^{12}\le m_1m_2\le m                            \tag{5}
\]
and a choice of one of the rooted components with the following property. First take a block with a prescribed entrance and a set of \(m_1\) targets. After a path to **any** of those targets one can continue through subsequent blocks into a second block with its prescribed entrance and \(m_2\) original targets. The second block can depend on the first target chosen. A singleton phase costs zero with count one. An arbitrary simple path in the first block from its entrance to a first target and an arbitrary such path to a selected second target can be joined to one simple path from the original entrance to an original target. Thus the two lengths add as a lower bound, with no requirement that one path simultaneously visit several selected targets.

For proof at most \(B^5\) targets are heavy. Choose a first-light group carrying at least \(m/(2B^6)\) targets in its descendant sets. Discard sites carrying none. Bin the sites by the number of targets in their own subtree in ranges \([a,2a)\) for powers of two a. There are at most \(3B\) bins by (3). Select one bin carrying at least \(m/(6B^7)\) targets. Take those \(m_1\) sites as first targets in their common block with entrance its parent vertex. If the group is the actual root, use a singleton phase. For each first target u, its own subtree is covered by u and at most \(2B\) whole descendant blocks. Thus one of these pieces carries at least \(m_2=\lceil a/(2B+1)\rceil\) original targets. Use any such piece, retaining exactly that many. This proves (5), since the chosen bin carries fewer than \(2am_1\) targets. When restricting, only use the descendant blocks still present and u itself. The same bounds apply. The block-tree path to the first entrance, between the two blocks and inside each one gives the asserted concatenation. An off-route attachment vertex visited in a block causes no repetition, because the route does not enter that attachment. In particular the count is valid when the first or second block is just an edge.

## 4. Recursion on a rooted path

Prove (1) by induction on p, allowing all S satisfying the budget. Put \(t=\log |A|\). For \(t\le J\) the bound is immediate. Otherwise H is 2-connected, and (4) gives circumference at least \(t/2\), since \(|S|\le2B^2\). In H there is a cycle C **through x** of length at least \(t/4\). From x off a longest cycle use two disjoint approaches and retain the longer arc. Put \(S'=S\cup V(C)\). Its size is at most \(|S|+B\), and at least \(|A|-B\) targets remain.

Every component K of \(H-C\) has a neighbor on C different from x by 2-connectivity. Choose an entry r of K at such an incidence. We can start at x, go the longer way around C to that neighbor and enter r, paying at least \(t/8\) in length. This path has no other vertex in K. Distinct such K lie in distinct components of \(G-S'\), since parts outside H attach singly in \(G-S\). Within that component K is an initial union of entire blocks when rooted at r: all omitted parts attach singly to K. A singleton K requires no block. Apply (5) with the remaining targets and these root choices, restricting to the K's. Here \(|S'|\le2B^2\) since \(p\ge1\).

Put \(t_i=\log m_i\) for the resulting two phases. For the first block take a longest path from its prescribed entrance ending at a first target. For the second block now specified by that choice take a longest path to a second target. Their lengths \(p_1,p_2\) satisfy
\[
             p\ge t/8+p_1+p_2,\qquad
                      t-20\log B\le t_1+t_2\le t.                          \tag{6}
\]
There is no recursion on a disconnected target state. Every nonsingleton phase is a block of \(G-S'\) with strictly smaller path parameter and \(|S'|+Bp_i\le2B^2\). Thus \(16p_i\ge f(t_i)\), including the singleton convention.

For clarity, if \(u=t_1+t_2\), then \(f(u)\le f(t_1)+f(t_2)+u\) by the binary entropy bound, also when one term is zero. The one-sided slopes of f on \([0,t]\) are at most \(\log(t/J)+2\). Therefore
\[
           f(t)-f(u)\le20(\log B)(\log(t/J)+2)\le t,
\]
using \(\log v+2\le 2v\) for \(v\ge1\). Together these give \(f(t)\le2t+f(t_1)+f(t_2)\). This proves (1) by (6). The extra \(t/8\) comes **before** either of the two target decisions, once for the entire descent at this node.

## 5. Total order

Apply (5) to all \(m=|G-S_0|\) sites when \(m>B^{12}\), at \(S=S_0\). The sum of the two path lengths is at most B and their budgets fit. Hence \(f(u)\le16B+u\le19B\) by (3), for \(u=\log(m_1m_2)\). If \(u\le J\sqrt B\) we have the first term of (2). Otherwise \(\log(u/J)>(\log B)/2\), giving its second term. The remaining small m case is covered too. This proves (2).

A bounded count of the heavy branching sites is essential in this proof. A tree of small blocks with no such control can produce an entire new branching loss at every descent. Similarly an estimate only on the order of a subblock, without allowing arbitrary endpoint targets, does not give the additive length statement in (6).

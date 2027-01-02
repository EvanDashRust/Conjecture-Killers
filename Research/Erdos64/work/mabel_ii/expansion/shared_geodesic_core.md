# Linear cycle rank survives deletion of any one shortest path

2 January 2027 UTC. This is an unrestricted **physical** bound. No one-defect comparison, order threshold, maximum degree, global minimality, price ratio, or signed interval estimate is used. It needs just the three forbidden lengths 4, 8 and 16. It applies in particular to every genuine shortest passage in a receiver. The proof has a [finite induction with 80 states](shared_geodesic_check.py). The [receipt](shared_geodesic_check.txt) is reproduced by running `python -B shared_geodesic_check.py`. The option `--dual` also verifies each queried cycle decision by a separate half-path test.

## 1. Bounds

Take a finite simple graph G containing no cycle of length 4, 8 or 16, and a true shortest path \(Q=(q_0,\ldots,q_d)\). Write z for the number of vertices below degree three, \(z_Q\) on Q and \(z_0=z-z_Q\) elsewhere. For each connected component Z of \(G-V(Q)\) write
\[
       r_Z=|E(Z)|-|V(Z)|+1,\qquad r=\sum_Z r_Z .
\]
This counts edges **within the open components**, ignoring all contacts to Q. It is the minimum number of edges one must remove to make the graph off Q a forest.

Then
\[
\boxed{\begin{aligned}
       |V(G)\setminus V(Q)|&\le d+2+1716(2r+z_0),\\
       |V(G)|&\le15444(2r+z_0)+4z_Q .
\end{aligned}}                                                     \tag{1}
\]
In particular, for an ordinary minimum of order n one has \(r\ge n/30888\) after **every** such deletion. For a one-defect graph of order N the corresponding lower bound is \((N-15444)/30888\). These bounds hold at any order. They are independent of the logical price model. Every off-Q component of rank zero or one contains an actual low vertex.

One can use just the first line for any subfamily of components, with only the ranks and off-path losses in that family. This includes all proper excursions of a simple path in the selected family by counting their open vertices and at most \(d+1\) additional edges, one per excursion. The proof of the second line spends the **actual** degree requirement along Q. Omitting other components can create losses there, which must then be counted.

The main geometric conclusion before bounding r is that at most \(1716(2r+z_0)\) open sites are exceptional. The remaining sites lie in disjoint runs with exactly one true Q contact at each site. Successive contacts advance by \(0,2,0,2,\ldots\) or by the reverse steps, with the two possible phases. Different such runs use disjoint sets of Q labels even at distance one. The [one-loss ladder](shared_even_ladder.md) explains why this near-equality structure can persist without controlling the low count on Q.

## 2. A finite calculation at one root

An open branch at an ordinary vertex v is one of the following physical subgraphs.

* A direct edge from v to a true Q label.
* An edge to a new ordinary child w with two branches at w.

In such a finite tree the ordinary vertices are all distinct. The two child branches are private off w except for their actual endpoints on Q. They have no further intersections with Q. Repetition of a Q label on different edges is allowed. The graph under test contains this tree and the portion of Q between its extreme labels. Other actual edges in G need not be used.

Use the integer potential \(\phi(x)=\operatorname{dist}_G(q_0,x)\) on the component of Q. It changes by at most one on every edge and equals i at \(q_i\). This gives a necessary interval for \(\phi(v)\) from an **entire** branch.

1. A direct edge to label i gives \([i-1,i+1]\).
2. At a child intersect the intervals of its two branches. If the intersection is empty the choice is impossible. Expand a nonempty intersection by one at each end to obtain the interval at v.

An ordinary chain of consecutive children each having one direct branch and one further ordinary branch can be arbitrarily long. Retain only its first six such children. At the sixth retain its direct edge and discard just its continuation. Perform the same operation on every such chain. A vertex with two direct branches and a vertex with two ordinary children are kept if reached. A branch state is this retained tree together with the **untruncated** potential interval. Translate the minimum retained Q label to zero, translating the potential endpoints as well. An integer denotes a direct branch, and a tuple denotes an ordinary edge to the root of its listed branches. A singleton tuple is the truncated end with its one direct edge. Child order is immaterial.

Here is the full transition rule. Start with the direct state \((0,[-1,1])\). For any two states, with intervals \([a,b],[c,e]\), use the first at its stored position and displace the second by every integer
\[
                             a-e\le j\le b-c .
\]
These are all translations with intersecting potential intervals at the common vertex. Reject a repeated direct edge. For contacts in different branches with coordinates x,y and distances i,k from the common root, reject \(|x-y|>i+k\) or \(i+k+|x-y|\in\{4,8,16\}\). The compared path uses only the specified two arms through the root, with the Q segment added for the cycle, allowing a common label. Also reject if the retained physical graph with Q has a 4-, 8- or 16-cycle through the common root. On the remaining pairs form a new branch by taking one incoming edge, the two indicated children, their intersected and expanded potential interval, then the prefix truncation and normalization just given. This is well defined from the retained trees alone because adding a new root cannot shorten a chain from the top. Any deeper status hidden by truncation is irrelevant to this operation.

A finite-height induction therefore includes every actually realizable branch in the least collection of states closed under this rule. The state set may overcount. Every rejection uses either true metric constraints or a genuine cycle on private open sites and real Q coordinates. The ledger of new states until closure is
\[
                  1,\ 1,\ 3,\ 6,\ 7,\ 12,\ 9,\ 14,\ 11,\ 16,\ 0 .
\]
The first entry is the direct state. This is a closure test on **all** pairs of final states, since every pair is tested when its later member becomes available.

The following further finite checks are included.

* None of the 431 placements of a state at a vertex having two additional direct labels 0 and 1 survives the common-root tests. For a state with interval \([a,b]\) one tries all translations from \(-b\) to \(1-a\).
* Call a child with two ordinary children a fork. No surviving pair uses a direct child alongside any branch containing a retained fork. The retained fork count on every transition therefore equals the sum for its two children plus one when both are ordinary. Consequently **no fork is lost** by truncation, by induction. Every branch has at most two forks.
* A retained contact in every state lies within distance three of its root.

The cycle routine extends simple vertex paths from a prescribed physical edge, checking closure at the three lengths. Its independent check searches the two paths from the ends of that edge to a common opposite site with lengths \(L/2\) and \(L/2-1\) for \(L=4,8,16\), requiring all other vertices disjoint and neither path visiting the opposite start. In particular the graph of retained coordinates is constructed before the cycle test. No identification of distinct labels or use of an even subgraph as a cycle is involved.

## 3. What a tree can contain

There is no nonempty tree of ordinary sites, with edges to Q, in which every ordinary site has degree at least three counting these edges. This statement concerns degrees **within that test**. At a single vertex three distinct Q contacts are impossible. Their extreme coordinates differ by at most two by the two-edge path, and difference two would make a square. Otherwise at a leaf of the ordinary tree choose two direct edges. They must have consecutive labels, so translate them to 0 and 1. Following the sole ordinary edge onward, retain two further edges at each new ordinary vertex, choosing among direct edges and edges to children. This produces a finite branch of §2, impossible at that leaf by the 431 placements.

Suppose an ordinary tree is attached to another ordinary site by just one incoming edge and every site in the tree has degree at least three counting that edge and the incidences to Q. At every vertex the number of edges to children plus contacts is exactly two. Indeed more than two would give a forbidden full tree starting there and keeping just its descendants. Thus this whole tree is a branch of §2, so has at most two forks and at most three ordinary leaves with no children. In the ambient ordinary tree including the incoming edge it has at most five vertices of tree degree different from two.

## 4. Six consecutive positions

Take six consecutive ordinary vertices on a simple path off Q. At each position suppose there is one branch of §2, otherwise missing the entire path. These branches must be disjoint from each other except for their Q labels. **The branches at positions 3 and 4 are both direct.**

Here is the check for this assertion and two short-cycle cases. At two positions h apart, the intervals \([a,b],[c,e]\) of their branches permit relative translations
\[
                           a-e-h\le j\le b-c+h .
\]
For each such translation use the cross-contact price \(i+k+h\) in the two tests of §2, since the h rail edges now join the roots. Build consecutive words of branch states with integer displacements, keeping the first displacement zero. Begin with all singletons. To extend, require a surviving prefix and suffix one position shorter, the allowed cross-contact test on the first and last positions, and no cycle of length 4, 8 or 16 through the first or last rail edge in the retained graph. These are necessary conditions on any such physical subpath. Taking all displacements allowed at adjacent positions makes the enumeration finite. At lengths one to six the surviving counts are respectively
\[
                           80,\ 320,\ 332,\ 362,\ 328,\ 308 .
\]
The middle two entries are direct in all 308 words. At lengths three and five try also closing the two ends by an ordinary edge, testing the pair conditions around the opposite arc for all pairs and cycles through the added edge. No word survives either closure.

When all six entries are direct, retain the five successive **differences** of their Q coordinates. There are 24 words. Repeatedly discard any word with no possible preceding or following word with matching four-term overlap. Three rounds leave \(12,8,4\) words successively. The final four are
\[
                  (a,0,a,0,a),\quad (0,a,0,a,0)
                                      \qquad (a=2,-2).
\]
Thus any direct six-position window with at least three positions to spare on each side in a direct run has one of these forms. Overlapping such windows have the same direction and consistent phase.

This also excludes an open unicyclic component having all its ordinary sites full. At each vertex of its unique cycle one can choose a direct edge or an outgoing full tree by §3. The selected arms are private off Q. At length three or five use the checked closures. Four is forbidden. At length at least six apply the six-position test cyclically to force every chosen branch direct. Reading the resulting periodic sequence, each six-position window survives every overlap round. All its nonzero differences therefore have the same sign, impossible on a closed circuit. Together with §3 this proves the component claim in §1.

## 5. Reducing arbitrary components to direct paths

In each off-Q component choose an ordinary spanning tree T, deleting \(r_Z\) edges. Mark all endpoints of the deleted edges and all originally low ordinary sites, using at most
\[
                                m\le 2r+z_0
\]
marks across the forest. Every nonempty T has at least one mark by §3. All unmarked sites have degree at least three with the Q contacts in this forest test.

Inside each T take the minimal subtree S spanning its marks. Let J consist of the marked sites and those of degree at least three in S. There are at most \(2m\) sites in J in all, by the leaf count since every leaf of S is marked. A single mark gives a singleton S. The degree-two runs of \(S-J\) number at most \(2m\) in all, by suppressing them to edges of the trees on J. Every component off S in T is a full attached tree of §3. At any S site at most two such trees can occur, since three would themselves give a forbidden full tree with that site as root.

At each site in an \(S-J\) run there is at least one direct incidence or attached tree, since two edges belong to S and the site is unmarked. These branches have disjoint open supports. Choose one arbitrarily per position. By §4 no attached tree is possible at any position from the third through the third-last in a run of at least six sites, since **any** choice there must be direct. Thus per run at most five sites can have attachments, allowing also the shorter runs. The total number of candidate sites including J is at most \(12m\). There are at most \(24m\) attached trees, each with at most five sites of T-degree different from two by §3.

Now let F be the union of marks and sites of ordinary T-degree different from two in the entire forest. Then
\[
                       |F|\le12m+5\cdot24m=132m .
\]
All remaining open sites lie in runs of T-degree two with at least one direct incidence to Q at each site. There are at most \(|F|\) such runs, by suppression again. Call a site deep if at least six sites of its run precede it and at least six follow it. The number B of ordinary sites outside the deep list satisfies
\[
                       B\le 13|F|\le1716m .                    \tag{2}
\]

## 6. Actual contacts at deep sites

In each of these runs choose one direct contact at each site. At a deep site i the seven entries from \(i-3\) through \(i+3\) have differences alternating 0 and a fixed \(a\in\{2,-2\}\) by §4. The choice at i is **unique**. Indeed keep every other entry fixed. The two-step difference from \(i-3\) to \(i-1\) fixes a, and the two-step difference from \(i-2\) to i then fixes the contact. Consecutive deep sites have the same direction, so their distinct labels have separation at least two and each label occurs at most twice per run.

Write y for the contact at any deep site. That run supplies passages of both lengths three and four from \(q_y\) to \(q_{y+2}\). Move in the direction of increasing contacts. A two-step separation between stations gives price four with the two incidences. Among those two steps one adjacent pair realizes the same contact change and gives price three. Each passage is individually simple and open off Q.

If two different runs have the same deep label, use their two price-four passages to make a simple eight-cycle. If they have adjacent deep labels \(y,y+1\), use the two price-three passages on \(y,y+2\) and \(y+1,y+3\), together with the Q edges on \(y,y+1\) and \(y+2,y+3\). This also gives a simple eight-cycle, since the four labels differ and the runs are disjoint. Neither is possible. Therefore for the set H of distinct deep labels, the total deep count is at most \(2|H|\le d+2\). Adding (2) proves the first line of (1).

Every Q site of degree at least three must have an incidence off Q, since Q is shortest and hence chordless. Any one ordinary vertex can see at most two different Q sites by the distance and square argument of §3. All deep incidences are at H, with no alternative contacts. Every y in H gives a distinct \(y+1\) on Q outside H. Consequently
\[
              |H|\le 2B+z_Q,\qquad
              d+1\le |H|+2B+z_Q\le4B+2z_Q .
\]
Finally \(|V(G)|\le B+2|H|+d+1\le9B+4z_Q\), proving the second bound in (1).

The conclusion requires a linear number of independent graph cycles off Q in the sense of cycle-space dimension. These can intersect heavily. It gives no assertion of a large packing of vertex-disjoint cycles and no expansion lower bound by itself. A region of high rank can have weak external expansion. The geometric reduction confines all long departures sustained by a forest with few losses to the specific direct-contact patterns in §6.

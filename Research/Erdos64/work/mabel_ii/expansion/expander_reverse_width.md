# A reverse separator bound with the contact losses included

1 January 2027 UTC. This direction starts from a **lower** certificate for separator width on an actual subgraph. It extracts one induced 2-connected region with both expansion and control of the damaged-site ratio. Starting from a large-width subgraph and declaring all its external incidences harmless would not give such a transfer. The strict gain in [the expansion exponent](expander_beyond_half.md) makes square order in this test sufficient.

## 1. A descent with an explicit lower bound

Let X be simple and dyadic-free at order at most \(2N\) for a numerical one-defect cutoff N. Take any induced region G, of order m and d sites of degree below three **in G**. Write \(w=1+\operatorname{tw}(G)\), using ordinary treewidth (bag size minus one). More generally we can start with any certified lower bound \(w\le 1+\operatorname{tw}(G)\). Let \(0<s<1,\ T\ge d+4,\ w\ge12\), and suppose
\[
                      T(2m/w)^s\le w/100.                         \tag{1}
\]
There is a genuine induced 2-connected subgraph K on v vertices with \(z\) sites below degree three such that, writing \(R(v)=T(m/v)^s\),
\[
 \boxed{\quad
       v\ge w/2,\qquad 1+\operatorname{tw}(K)\ge w-R(v),\qquad
       z\le 2 R(v),\qquad \alpha(K)\ge
                              \frac{s R(v)}{12v}.
       \quad}                                                     \tag{2}
\]
In particular \(z/(\alpha(K)v)\le24/s\). Repeated appearances of a single vertex on a boundary have no multiplier in (2). No connectedness of G is required.

Use the following algorithm on nested induced graphs. At order l first take a block with largest treewidth if the graph is not 2-connected, allowing singletons and bridges in the definition of blocks. This preserves treewidth: join decompositions across bags containing the common articulation along the block tree, and use separate decompositions for components. Conversely each block is a subgraph. We will always have width above two, so the chosen block is nontrivial and 2-connected. This restriction does not increase the low count except possibly by one per omitted single-joint group with no current low site. Such a group has at least \(N-1\) sites, since restoring the joint, pruning the joint if it has degree one, gives a one-defect test. The groups with current lows pay for their newly low joints from distinct disappearing sites. Uncharged groups lost over the entire descent are disjoint in X, so there are at most four of them, since \(m\le2N\) and \(N\ge6\). This count is zero at infinite N. Extra original marks, if desired, can be retained, with the same accounting if they are included in d.

At a 2-connected graph on l vertices, stop if its internal expansion is at least \(s R(l)/(12l)\). Otherwise take a violating side of size \(x\le l/2\) with exterior Y of size y. Use as children the side together with Y, and its complement in the sense of deleting the x sites alone. One has bag size at least the current bag size minus y. Indeed decompositions of the two parts off Y can be joined by including Y in all bags. Choose the better child. The next low count increases by at most y, because every site off Y in the retained child keeps its whole current star. The same estimate holds if Y is explicitly marked.

To keep track of sizes, let the old cumulative sum of y be J. At each stage
\[
                      J\le R(l)/6,\qquad
                 1+\operatorname{tw}\ge w-J .
\]
In fact every split at \(l\ge w/2\) has \(y<x/2\) by (1). The new order \(l'\le l-x/2\) satisfies \(R(l')-R(l)\ge s R(l)x/(2l)>6y\). Block restrictions only increase the allowed potential. The next graph still has at least \(w/2\) sites: the old J is at most \(w/600\), and the one next y is at most \(w/100\) even before using the new potential. Thus the estimates hold by induction. The descent is finite. The final low count is at most \(d+4+J\), proving (2).

## 2. The strict exponent turns into a lower volume requirement

Use \(a=a_*=1/(2-\zeta)>1/2\) with the hypotheses of [large-block escape](expander_subquadratic_escape.md#1-escape-and-the-new-scale). For each fixed \(0<s<1\), all these actual induced regions obey
\[
         \boxed{\quad w^{1+s}\ll_s
                        m^s(d+4+m^{1-a}) .\quad}                 \tag{3}
\]
If not, take \(T=d+4+m^{1-a}\) and pass to violations with diverging ratio. Then \(w\to\infty\), (1) holds, and \(R(v)=o(w)\) uniformly for \(v\ge w/2\). In (2), \(z=o(v)\) and \(\alpha(K)\ge(s/12)v^{-a}\) since \(R(v)\ge m^{1-a}\). The displayed bound on \(z/(\alpha(K)v)\) contradicts the large-block escape. The geometric descent itself uses neither the escape input nor any path-packing theorem.

In particular choose \(0<s<2a-1\). Whenever \(d=O(m^{1-a})\) we have
\[
                   w\ll m^{1-a/(1+s)},\qquad
                   m\gtrsim w^{(1+s)/(1+s-a)} .                 \tag{4}
\]
The first exponent is **strictly below** \(1/2\), the second **strictly above** two. The lower requirement on m applies to the order of the actual induced region supporting this width, not to the number of vertices in a quotient. More generally for any fixed \(\epsilon>0\), \(d=O(m^{1/2-\epsilon})\) still forces \(w=O(m^{1/2-\epsilon'})\) for some \(\epsilon'>0\), by decreasing s.

## 3. Contact criteria for the lower witness

Any of the following supplies the w in (1)–(4), up to the indicated constants.

* A family of connected subgraphs pairwise intersecting or adjacent, whose minimum vertex hitting number is h, gives \(w\ge h\). Indeed the bags meeting each connected subgraph form a subtree. Two such subtrees intersect by the edge or common vertex. Pairwise intersecting subtrees of a finite tree have a common node, as seen by rooting and taking a member whose top node is deepest. Its bag hits all the subgraphs.
* In particular two families of h vertex-disjoint connected sets each, such that every set of the first family meets or is adjacent to every set of the second, give \(w\ge h\). Use all unions of one set from each family. Fewer than h sites miss a whole set in each family. Within a single family disjointness is essential; a repeated common hub does not count as h.
* Take h actual contact vertices. Suppose for each set D of at most \(h/8\) sites of G some component of \(G-D\) contains more than \(h/2\) of these same contacts. Then \(w>h/8\). A centroid of a bag tree with one unit assigned per contact would contradict this. A sufficient version is that each two disjoint contact lists of size \(\lfloor h/4\rfloor\) can be joined by that many vertex-disjoint paths inside G, in any order, for \(h\ge16\). If all components off D had at most \(h/2\) contacts, choose a group with between \(h/4\) and \(h/2\) contacts by taking one such component or grouping smaller ones greedily. There are still at least \(h/4\) elsewhere. The asserted paths cannot all hit D.

For example, an induced closure supporting h such contacts on \(O(h^2)\) sites with \(d=O(h^{1-\epsilon})\) would suffice for the desired contradiction at large h. Indeed \(w\gtrsim h\) and (3) would require \(h^{1-s}\ll_s h^{1-\epsilon}+h^{2(1-a)}+4\), impossible at \(s<\min(\epsilon,2a-1)\). The same holds starting with a noninduced union when the stated low count is verified there, since adding its missing internal edges can only reduce d and preserve the width lower bound. If all h terminals remain damaged, this particular comparison needs improvement. The implication is a test for a witness, not a claim that a minimum necessarily has one.

## 4. An alternative width upper bound without the extra block-ratio input

One can also **exclude the width certificate itself** at the near-square scales, using just the structural stop and partition inputs of [the subquadratic partition](expander_subquadratic_partition.md). For every \(0<\epsilon<\min(a,1/2)\),
\[
             1+\operatorname{tw}(G)
               \ \ll_\epsilon\ m^{1-a+\epsilon}
                                    +d m^\epsilon .              \tag{5}
\]
This uses no large-block escape and hence no additional fixed-modulus or damaged-service comparison from §2. The direct descent §1 is still useful when the actual induced K is wanted.

Here is a decomposition proof. Use the two types of steps in [the partition](expander_subquadratic_partition.md#1-a-large-node-step), retaining marks on all appearances of original damage and on every copied name. At order m and b marks a high-fanout step has child order at most \(3m/R\), total child marks at most \(D_R b\), where \(D_R=O_\epsilon(1+R^{\epsilon/2})\), and at most that many names appearing in more than one child. Every unmarked occurrence retains its whole star. For treewidth it is convenient to pay also for edges **between two marked but unshared sites**: put all the names marked in any child into a common bag and into all child decomposition bags. Joining each child to that common bag is then a tree decomposition. The increase beyond the largest child bag size is at most \(D_R b\). At a weak split of a side of size \(x\le m/2\) with y boundary sites the two orders are at most \(m-x/2\) for sufficiently large m, each child has at most \(b+y\) marks, and
\[
                  y\le C_0 x m^{-a}+\frac{bx}{Jm}
\]
for fixed \(C_0\) and \(J\ge100/\epsilon\). Add only the y boundary sites in joining the two decompositions. No edge goes between the two remaining open sides.

Induct on the maximum bag size with target
\[
                       A m^{1-a+\epsilon}+D b m^\epsilon .
\]
At high fanout take R large so \(D_R(3/R)^\epsilon<1/4\) and \((3/R)^{1-a+\epsilon}<1/2\). The savings cover the increase \(D_R b\) for large m. At a weak split the two terms save respectively at least
\[
           A(1-a+\epsilon)x m^{\epsilon-a}/2,\qquad
                             D\epsilon b x m^{\epsilon-1}/2
\]
before the extra y marks. The total price including these marks is at most \(y(1+D m^\epsilon)\), absorbed by the displayed savings at \(D\ge1\) and \(A\ge 8D C_0/(1-a+\epsilon)\). Increase A for the finitely many small orders. This proves (5).

In particular for a measured region of order \(m=O(h^2)\) with \(d=O(h^{1-\kappa})\), any fixed \(\kappa>0\), the width is \(o(h)\) already by (5). Take \(\epsilon\) small compared to \(\kappa\) and \(2a-1\). At the thresholds of [the outward-path test](expander_width_ball.md#2-a-cheap-cut-would-give-the-induced-region), one has \(m\le h^{2+s},\ d=O(h^{1-2s})\) and \(2a-1=8s\), so \(\epsilon=s/4\) suffices. Thus the actual width conclusion of the outward-path test does not additionally require the fixed-modulus block-ratio argument when this alternative is used.

# Acyclicity of the entire incidence graph at a bounded passage ratio

2 January 2027 UTC. [The signed selection](label_signed.md) gives a forest with one paid pair per component even at unbounded label count. Here is a stronger conclusion for components of bounded arity, or at unbounded arity when through routes visiting intermediate labels also have controlled price. It counts the whole boundary list with repetitions across all the regions. In particular a single hub adjacent to many of them has only **one vertex** in the forest.

## 1. The actual incidence test

Take pairwise disjoint connected nonempty sets \(Z_i\) off a common set T of sites in a finite simple dyadic-free graph. In each i retain a connected subgraph on \(Z_i\) and some incidences to a set \(L_i\subseteq T\), \(k_i=|L_i|\ge2\), each label used. Call that graph \(F_i\), of strict order less than the numerical one-defect cutoff N. It has no edge between labels. There is no order test on the union. Use the following quantities on each graph separately.

* \(D_i\) is the shortest proper price between different labels, using no other label. It is also the minimum of all distances between different labels in \(F_i\), by splitting at successive labels.
* \(P_i\) is the largest proper price. Write \(M_i\) for the greatest length of a simple path between different labels in \(F_i\), **allowing** other labels internally. Thus \(P_i\le M_i\le(k_i-1)P_i\).
* \(r_i\) counts sites of degree below three in \(F_i\), including such labels. With \(z_i\) the internal count this satisfies \(r_i\le z_i+k_i\).

Use the [guarded connected signed bound](label_detour.md#1-statement-and-price-input) and the guarded arbitrary-terminal detour theorem it uses. For each fixed \(R\ge1\) there is a constant \(A_R<\infty\) for which the incidence graph of the indices meeting
\[
                 D_i\ge A_R(1+r_i),\qquad M_i\le R D_i           \tag{1}
\]
and all their actual labels is a forest.

A consequence on any nonempty eligible sublist is
\[
               \boxed{\displaystyle\sum_i(k_i-1)
                          \le\left|\bigcup_i L_i\right|-1.}      \tag{2}
\]
The prices in different regions need **no scale comparison with one another**. For instance at \(k_i\le K\) it suffices to bound \(P_i/D_i\) and require \(D_i/(z_i+1)\) sufficiently large, with constants depending on K and that bound. Repeated uses of the same label by different components are fully paid, even if their incident degrees are unbounded.

## 2. A route with fixed behavior at every label

For the uniform claim we can argue by contradiction on a sequence with \(A_R\to\infty\). Thus \(D=D_i\to\infty,\ r=r_i=o(D)\), uniformly in the chosen regions. Fix one \(F=F_i\) and any two labels x,y. Take a shortest **ordinary F path** Q between them, allowing visits to additional labels. It has length d in \([D,RD]\). We will give this route independent interval choices, leaving its visits to **all** label sites fixed. They need not be visits only to x and y.

Use the genuine chain of blocks of F from x to y, including bridges. A site of a block that is low inside the block but not in F pays an F-low site in a hanging part by the one-joint comparison, since the whole graph is strictly below N. Such parts for different joints of that block are disjoint. In particular each block has at most \(2r\) low sites. For the through chain itself all such losses together are bounded by \(2r\), using hanging parts outside the entire chain. Each segment of Q in a traversed block is shortest between its contacts. The individual block maxima at the chain contacts sum to at most \(M_i\le RD\), by independence.

Mark a chain block if it contains any label. Each such block has **at most one**. Two labels in a nonbridge block would have maximum at most \(RD\) and minimum at least D, contrary to [the arbitrary-terminal bound](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) there. A bridge between labels is excluded by definition.

The number of marked blocks is \(O_R(1)\), even with unbounded k. For a label v in a marked block choose as its representative the entry joint from the x side, taking x itself in the first block. The distance from this joint to v is \(o(D)\) uniformly. It is zero for coincident sites and at most one on a bridge. Otherwise if v differs from x and the entry joint, every simple passage inside the block from that joint to v extends by the Q prefix to a simple x,v path in F, of cost at most \(RD\). If \(v=x\) the entry is x. Thus the same arbitrary-terminal bound applies. Representatives of **different** labels are consequently separated along Q by at least \(D-o(D)\), since any walk between labels of length below D is impossible. Each label is in at most two blocks of a simple block chain. In fact the labels here are not cutvertices since the open graph is connected. The bound with multiplicity two suffices.

Freeze every marked block at its actual Q portion, including any contacts with intermediate labels. The total frozen length f is \(o(D)\). This follows from the arbitrary-terminal estimate in each nonbridge block on its two chain contacts and the bounded count, paying one per bridge. The remaining blocks form \(O_R(1)\) maximal nonempty runs. Each run is a connected graph consisting of its whole chain of blocks. It contains no label. Its only new losses relative to the full through chain can be at its two ends. Its maximum price is at most \(RD\), and its actual minimum is the length of the corresponding Q section. Using (2) of [the signed proof](label_detour.md#1-statement-and-price-input) independently on each run gives integer intervals \([l_j,u_j]\) with
\[
                    \sum_j(u_j-2l_j)-f
                      \ \ge\ \gamma(d-f)-f-o(D)>0.              \tag{3}
\]
A run may consist of just a bridge. A singleton interval at its sole price is allowed. Every replacement in one of these runs is disjoint from all T sites and from all other parts of the route except at its indicated two contacts. All choices can be made simultaneously.

## 3. From an incidence cycle to one true cycle

Take a simple cycle of the bipartite incidence graph if one exists. At each selected index use §2 between its two indicated labels. The different route supports in different interiors are disjoint. Two routes can meet at a true label, even at one other than their prescribed two. We do **not** assume the concatenation is simple.

Represent each variable run by a separate edge between its two ends, with signed value \(u_j-2l_j\). Keep all frozen path portions as actual edges of value \(-1\). Every retained edge is distinct, since each original edge meets its own private interior. The resulting abstract graph is even by concatenation of the routes, counting incidence at extra shared labels as well. Its summed value is strictly positive by (3). Partition the edges into simple circuits, permitting parallel pairs. At least one circuit has positive value.

Lift just that circuit. Its visits are to distinct real sites. The interior options of any used run avoid every other retained site and every other used run, since runs consist of unmarked blocks on one block chain per region. No unit edge is duplicated in a lift, so even a digon gives a physical simple cycle of length at least three. Its attainable lengths include a full interval of excess equal to the value of that circuit. Its upper price is greater than twice its lower, forcing a power of two. This contradiction is independent of the number of times a boundary site participated in the original routes. Hence the incidence graph is acyclic. Counting its vertices and edges proves (2).

## 4. A finite weighted test for arbitrary lists

There is also a useful test without (1). Take any simple incidence cycle. In each visited \(F_i\) write \(d_i,m_i\) for the shortest and longest **full** lengths between the two corresponding labels, allowing intermediate labels. Then for every fixed \(\eta>0\), with \(C_\eta\) independent of the number of regions and their orders,
\[
                    \boxed{\gamma\sum_i d_i
                         < \eta\sum_i m_i+
                                  C_\eta\sum_i(k_i+z_i).}        \tag{4}
\]
Here \(\gamma\) is the coefficient from §2. The strict order guard is still applied separately.

Use the same Q in each component and freeze all its marked chain blocks. As in [the label distance comparison](radial_label_metric.md#2-distances-in-the-graph-with-labels-restored), there are at most \(2k_i\) marked blocks. At contacts of the chain charge at most two extra sites per marked block and per unfrozen run. Thus by the arbitrary-terminal estimate at fixed \(\xi>0\) the frozen length in i satisfies
\[
                       f_i\le\xi m_i+O_\xi(k_i+z_i).
\]
The maximum sum of the remaining runs is at most \(m_i\). Their connected signed bounds, with the same tolerance, give total value in that route at least
\[
             \gamma d_i-(2+\gamma)\xi m_i-O_\xi(k_i+z_i),
\]
including the frozen cost. Use \(\xi\le\eta/(2+\gamma)\). Section 3 implies that the sum of these values must be negative, proving (4). The same calculation works when including a graph of real edges between labels, with one unit paid for each used edge and with a single passage per tested index. A cycle of two distinct kinds of edges is then read on the label graph with the component names as additional sites.

In particular, every sublist with
\[
             \gamma D_i\ge \eta M_i+C_\eta(k_i+z_i)
\]
gives a forest directly. The stronger §1 replaces this count of all k labels by just the actual low count, for fixed R. New tests can be taken at every subgraph actually retained, with all hypotheses on those subgraphs. The conclusions permit a very short proper pair, or very long passages relative to the contact distances, at enough of the separating components. No estimate yet excludes all such mixtures.

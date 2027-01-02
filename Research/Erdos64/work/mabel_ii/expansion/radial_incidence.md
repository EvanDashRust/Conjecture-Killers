# Almost all original incidences form a forest at bounded proper price ratio

2 January 2027 UTC. The [earlier weighted deletion](radial_cut_forest.md) controls the sum of the minimum prices of exceptional **regions**. Here we control the number of **incidences** to delete, even if individual arities are arbitrarily large and even when the whole host has no numerical order guard. The proof uses a depth-first search in each open graph and [signed connections to one short outside path](radial_rail_cut.md).

## 1. Simultaneous bound

In one simple dyadic-free graph take pairwise disjoint connected open graphs \(Z_i\) off a common set T of real labels. In each individual test \(G_i\) keep \(Z_i\) with all its indicated incidences to labels \(L_i\subseteq T\), each used, and no edges between labels. Write \(k_i=|L_i|\ge2\). Require each \(G_i\) to have order **strictly below** the numerical one-defect comparison N. Count \(z_i\) sites of \(Z_i\) below degree three in \(G_i\). Let \(D_i,P_i\) be the least and greatest lengths of **proper** simple paths through \(Z_i\) between different labels in \(L_i\), with nonempty open part entirely in \(Z_i\).

Fix \(R\ge1,\ 0<\epsilon<1\). There is a finite \(D_*=D_*(R,\epsilon)\) using the [guarded signed inputs](label_detour.md#1-statement-and-price-input) and [the smaller power of the label count](radial_cut_power.md). For any list satisfying
\[
                P_i\le RD_i,\qquad D_i\ge D_* ,
\]
put \(z=\sum_i z_i\) and let \(\lambda\) count labels belonging to **exactly one** list. The bipartite incidence graph on the indices i and the actual labels T, with edges \(ix\) for \(x\in L_i\), becomes a forest after deleting at most
\[
              \boxed{\displaystyle\epsilon(\lambda+z)
                              \quad\text{original incidence edges}.}      \tag{1}
\]
In particular
\[
            \boxed{\displaystyle\sum_i(k_i-1)
                          \le|T|+\epsilon(\lambda+z) .}               \tag{2}
\]
If \(z_i\le a D_i\) for all tests at a sufficiently small fixed \(a=a(R,\epsilon)>0\), one can drop the z term altogether. In particular at \(\lambda=0\) there is then **no nonempty list**. For nonempty lists one can subtract the number of connected components of the original incidence graph on the right. Every sublist gets the same estimate with its own distinct label union. A bound on arities or on the ratio of the largest to the smallest \(D_i\) is unnecessary.

In one \(G_i\) the graph distance between any two labels is at least \(D_i\), since a path allowing other label visits splits into proper sections. This elementary fact will be used for counting. The actual price upper bound remains the proper one. The proof does not assert that every pair of labels in the same open graph has positive signed value.

## 2. Short pieces of a rooted depth-first search

Fix
\[
      c=1/5,\quad \delta=\gamma c/16,\quad
             J=3+\lceil4R/\delta\rceil,\qquad
                  M>4J+16J/\epsilon ,
\]
with M an integer and \(0<\gamma\le1\) the connected signed coefficient. Work first at one large list \(k_i\ge M\), suppressing i and writing \(D,P\) for its prices. Take \(D\ge2/\delta\).

Choose any label x of the test and a neighbor r in Z. Run ordinary undirected depth-first search in Z starting at r. Its non-tree edges have one end an ancestor of the other, because a finished exploration of a subtree has visited all adjacent sites. Every site with a label neighbor has depth at most \(2P\). Indeed follow the tree from r to that site, adjoining the x incidence initially and its own label incidence at the end. If its final label differs from x this is a proper passage. For the same x and a nontrivial tree path, this is a simple cycle. Reach its ordinary part from a different label through Z up to the first hit. Taking each direction to x then gives two proper prices, whose sum pays the cycle length. Depth zero needs no argument.

Partition the tree into pieces by cutting every tree edge entering a depth that is a positive multiple of \(h=\lfloor\delta D\rfloor\). Each piece has tree diameter at most \(2h\). The piece tree, rooted at r's piece, has at most J pieces along any root path to one carrying a label incidence. Indeed \(h\ge\delta D/2\). For a piece A let \(K(A)\) count distinct labels touching any vertex in A or its descendant pieces, with no multiplicity at repeated incidences. Retain a piece if \(K(A)\ge M\). These retained pieces form one rooted subtree, and the total number s of retained pieces is at most J times its leaf count.

Every child piece of a retained piece which is itself unretained starts one **whole** open subtree U of Z, including all its descendants. Such subtrees are disjoint. Each sees fewer than M distinct actual labels, denoted L. Ignore those seeing none. Its ordinary contacts in Z are a nonempty list B on the one ancestor path from r to the parent of its root. Call this path A. It consists exclusively of retained vertices and has length at most \(2P\), since U has a descendant carrying a label incidence.

## 3. One physical test at each unretained subtree

Use the actual graph F on U with its indicated incidences to L and B, no edges between label sites. Every U star is intact within \(G_i\). This graph has strict order. All proper prices in this test are at most \(4P\), as follows.

* Between L labels use the original cap P.
* From a label in L to a site b of B extend along A to r and by the edge to x. This costs at most P for different original labels. Returning to the same x gives a simple cycle whose ordinary part is in Z. It costs at most \(2P\) by the two-direction argument of §2. The extension uses no site in U.
* For an open passage between different B contacts, reach its interior through U from some L label, stopping at first hit. Both continuations toward its endpoints cost at most \(2P\) by the preceding test. Their sum pays its length.

Every two distinct L labels still have distance at least D in F since it is an actual subgraph of \(G_i\). Use [the remote label theorem](radial_rail_cut.md#2-serving-every-remote-label-by-disjoint-clusters) with its \(R,m,c\) set to \(4R,M,1/5\), outside path A and scale D. The remote labels here are those \(u\in L\) at F-distance at least \(cD\) from B. Each U with at most \(aD\) low sites, at a sufficiently small fixed \(a>0\), thus partitions its remote labels into groups. Each group supplies one record per remote label. All its records use **one** actual end \(b\in B\) assigned to the group. Its other end is the respective true label. For two distinct records in the same group one can instead request a route between their true ends. Every such single request has value at least \(\gamma cD/2\). All label visits are fixed and the only possible visit to A is its assigned end b on a request using it. The U supports of different groups are disjoint. Each group will be used at most once per projected circuit.

We discard the subtrees with more than \(aD\) low sites, charging their fewer than M remote labels to these losses. In this charge and in records, a label occurring in different U is counted separately in each. This is intentional.

## 4. Two counts on the retained pieces

Say a label of \(G_i\) is near a retained piece if its \(G_i\)-distance to that piece is less than \(cD\), including direct incidences at large D. At most one label is near any one piece since \(2cD+2h<D\). If a label appears in an unretained subtree U but is not remote there, it is near a retained piece of its ancestor path A. In particular the number of labels of \(G_i\) with **no** remote occurrence in these subtrees is at most s. This also counts labels all of whose incidences are on retained pieces.

At a leaf of the retained subtree consider the at least M labels counted at that leaf. Those not having a remote occurrence in any child subtree of that leaf must be near one of the at most J retained pieces on the root-to-leaf path, including the leaf itself. Therefore at least \(M-J\) remote occurrences are counted in its child subtrees. Different leaves use disjoint subtrees, even if a label name is repeated.

Now let s count retained pieces over **all** large-list tests, and write e for the total number of records issued, including repetitions. Let \(b_0\) be an upper bound on the total labels charged to excessive losses, also paying the small tests below. Since each large-list test has at most J retained pieces per leaf in total, we have
\[
                            s\le \frac{J}{M-J}(e+b_0).                    \tag{3}
\]
The number of original large-list incidences left without a record is at most \(s+b_0\), using the large-test share of \(b_0\) in this last term.

For \(k_i<M\) no search is required. For \(z_i\le aD_i\) the whole test serves any two distinct labels on one route of positive value with all label visits fixed. This is [the fixed-visit estimate](radial_rail_cut.md#3-the-value-at-any-requested-pair) directly in \(G_i\), without any cuts, replacing d there by a distance at least \(D_i\). The total low count is at most \(M+z_i\), and every path between labels costs at most \(MRD_i\) by splitting at successive labels. Take a smaller fixed a if necessary and increase \(D_*\). Regard such a test as one group with an artificial center, its k records going to that center. Charge **all** \(k_i\) incidences of the other small tests to \(b_0\). With the counts inside unretained subtrees disjoint and all their stars intact, we may use
\[
                          b_0=\frac{M}{a}\sum_{i:\ z_i>aD_i}\frac{z_i}{D_i}\le\frac{M}{aD_*}z .                           \tag{4}
\]
This combines both loss charges because an unretained subtree has no more low sites than its original test.

## 5. A projected forest with the extra pieces

Build a bipartite multigraph whose left vertices are the actual sites of T. On the right use one vertex per retained piece in the large tests and one per served small test. Put in all e records of §3, joining each label to the retained piece containing its assigned real b. Also put in all records of the served small tests. We show this is a forest.

Suppose it has a simple circuit, allowing two parallel edges. At each visited right vertex use the following real routes.

* At a small test request the route between the two incident labels.
* In a retained piece, if both records belong to the same group, use its route directly between the two incident labels. These labels differ as the group has just one record per label.
* Otherwise use each group's route to its assigned contact. Join those contacts by their tree path in this retained piece, possibly trivial. It costs at most \(2h\le2\delta D\), less than the sum of the two promised values.

Each group is assigned to just one right vertex, so it is never used twice. The joint value of the routes and all actual tree connections is positive. The tree paths in distinct pieces are disjoint and do not enter any U. The U supports are disjoint between groups. Even if two groups use the same assigned site, it is only a contact. No visit to a true label varies, and a single group can use other true labels in fixed positions.

For precision, a projected circuit may meet a true label again during lifting. Compress the variable sections of each used route to single edges, of value equal to their interval excesses. Keep the actual frozen edges, of value \(-1\) each. We obtain an even multigraph of positive total value. No frozen physical edge has to be used twice. Every non-tree-connector edge of a service touches the private ordinary support of the corresponding group, and these edges are off all retained pieces except possibly at the assigned contact. The small tests have disjoint interiors and no label-to-label edges. In a route both the used variable sections and all their choices meet the other frozen or variable portions only at their successive ends, by the actual block chain. They contain no label or other shared site in their interiors.

Decompose this even graph into simple circuits and take one of positive value. Expand **only this one**, with all its interval choices. This is a genuine simple physical cycle with all choices independent. Even two parallel edges give a cycle of length at least three by simplicity and physical edge disjointness. The resulting cycle lengths contain an integer interval with upper endpoint greater than twice the lower, forcing a dyadic. This contradiction proves the forest assertion, including when some original labels occur in many different descendant subtrees.

## 6. Returning to the original incidence graph

We can discard unused sites from T. Write \(K_H\) for the sum of list sizes in the large tests and \(K_S\) for that sum in all small tests. Since every label off the \(\lambda\) private ones has at least two incidences,
\[
                2|T|\le K_H+K_S+\lambda,\qquad K_H\le e+s+b_0 .
\]
The second inequality uses the uncovered count in §4. The served small tests have \(\sum (k_i-1)\ge(K_S-b_0)/2\). Counting edges of the projected forest therefore gives
\[
   e+\frac{K_S-b_0}{2}\le |T|+s
           \quad\Longrightarrow\quad
          e\le \frac{K_H+\lambda+b_0}{2}+s
           \quad\Longrightarrow\quad e\le3s+2b_0+\lambda .
\]
Together with (3) this gives
\[
                            s\le \frac{J}{M-4J}(\lambda+3b_0).          \tag{5}
\]
Now keep just one available record per original incidence. Delete from the original graph the incidences without a record, at most \(s+b_0\) including the unserved small tests. The remaining graph is obtained from a subforest by identifying the retained pieces in each large-list test to its one index, and adding possible isolated vertices. Each identification increases cycle rank by at most one. At most s further edge deletions suffice to leave a forest. By (4)–(5) the whole deletion costs at most
\[
          2s+b_0\le \frac{2J}{M-4J}(\lambda+3b_0)+b_0
                              \le \epsilon\lambda+2b_0
                              \le \epsilon(\lambda+z),
\]
by the choice of M and \(D_*\ge4M/(a\epsilon)\). This proves (1) and (2).

The order of choices is the connected coefficient, then \(c,\delta,J,M\), then the short-path test's constants \(a,D_0\) for \(4R,M,c\), then the smaller a and larger \(D_*\) here. No resulting threshold depends on the maximum arity or an incidence-degree bound.

## 7. A private contact is necessary

Let q count connected components of the original incidence graph, dropping unused sites. Let r denote its cycle rank. Write \(d_x\) for the number of regions using label x. The exact degree identity and (1) give
\[
 \boxed{\begin{aligned}
 2q+\sum_i(k_i-2)+\sum_{x\in T}(d_x-2)_+
         &=\lambda+2r\\
         &\le (1+2\epsilon)\lambda+4b_0 .
 \end{aligned}}                                                        \tag{6}
\]
If \(z_i\le aD_i\) throughout, then \(b_0=0\). Every nonempty sublist must have a label occurring in **exactly one** of its lists. In particular there is no nonempty family all of whose labels are shared. For example, two such regions cannot have identical lists of any cardinality. Repeatedly remove a region incident with a private label, updating multiplicities. This always exhausts the list, even if some unremoved region's order or arity is extremely large.

The private labels are measured against the listed regions, and need not be of degree one in the physical host. A physical separating set all of whose sites are contacted by at least two different eligible components cannot have all these components in the bounded-ratio, large-minimum range. Other possible escapes include small prices, large detour ratios, or unrepresented contacts. The conclusion allows some incidence cycles supported by enough private labels. It supplies no absolute graph-order bound.

[Finite geometry and arithmetic controls](radial_incidence_check.py) and [receipt](radial_incidence_check.txt) cover 18,011 proper passages, 1,288 ancestor price comparisons, 2,768 whole subtree tests, 2,928 retained paths and 1,500 rank checks. Run `python -B radial_incidence_check.py` with NetworkX. The synthetic graphs test local interfaces. They do not verify the uniform signed constants.

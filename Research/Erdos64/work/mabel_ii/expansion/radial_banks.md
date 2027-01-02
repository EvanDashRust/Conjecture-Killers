# Shared exterior sets can replace individual labels in the private-contact test

2 January 2027 UTC. This combines [separated classes](radial_label_clusters.md) and [the private-label bound](radial_incidence.md). The sites used for a turn in a class can differ. They are joined by a **real exterior path**. A spanning tree on the classes selects which actual shortest paths to protect. The tree edges themselves need not admit simultaneous installation.

## 1. The assertion

Use disjoint connected ordinary graphs \(Z_i\) with strict individual tests \(G_i\) as in [the incidence theorem](radial_incidence.md#1-simultaneous-bound). Partition the union of actual labels into classes, common to all the tests. Let \(m_i\ge2\) count classes present in \(L_i\). Fix \(R,s\ge1,\ 0<\epsilon<1\). There are finite \(A_{R,s,\epsilon}\) and \(b_{R,s,\epsilon}>0\) with the following property. Assume individual scales \(D_i\) with

* \(|L_i|\le D_i^s,\ D_i\ge A_{R,s,\epsilon}(1+z_i)\), using the open low count \(z_i\),
* all proper prices between labels in **different** classes between \(D_i\) and \(R D_i\),
* for each class occurring at i the diameter of all its actual sites in a common exterior graph is at most \(b_{R,s,\epsilon}D_i\). This exterior lies off all \(Z_i\) in the same simple dyadic-free host. Different class connections may overlap. Distances in this row include sites used by other tests, so at an incidence turn across regions the two actual sites can be joined at the cheaper scale.

Form the incidence graph of **classes and regions** with one edge per nonempty occurrence, irrespective of the number of labels and original edges. Let \(\lambda\) count classes present at exactly one region and r be the cycle rank of this incidence graph. Then
\[
                        \boxed{r\le\epsilon\lambda .}                 \tag{1}
\]
In particular every nonempty sublist has a class present at just one of its regions. At bounded \(m_i\) the whole incidence graph is a forest for suitable constants depending on that bound, even if individual classes have unboundedly many labels.

A proper path with different actual ends of the **same** class costs at most \(2R D_i\). Reach its open part through \(Z_i\) from a label of another class, stopping on first hit, then use both directions. Thus we may assume the upper bound \(RD_i\) for all proper prices below, increasing R by a factor of two. The constants use the [marked-site and prescribed-cut inputs](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites). Only the indicated exterior paths are used outside the actual tests.

## 2. A bounded number of classes and one outside path

We first prove an auxiliary statement on a connected open graph U. Its exterior labels are divided into at most M nonempty terminal classes. In one version there is also a nonempty set B of contacts on a single outside path P of length at most \(R'D\), disjoint from U and the terminal classes. Use just U and its real contacts as the strict test, with all proper prices at most \(R'D\), contact count at most \(C D^{s'}\) for fixed \(C,s'\ge1\) and ordinary low count z. The terminal classes have actual connecting paths of length at most \(bD\) outside U, and off P in the version with P. This last disjointness will hold because P is an ancestor path in \(Z_i\), and the terminal-class paths are external to all the regions.

Fix \(0<c\le1\). We work with a partition of these labels into at most \(M+1\) nonempty parts, each consisting of one terminal class, with the following possible exception. In the path version one part called the root comprises B together with any selection of terminal classes. Require two or more parts in the test, and that every proper path across parts have length at least \(cD\). Use the parts distinct from the root as the active classes. With no P there is no root.

For large D, sufficiently small \(z/D\) and b, all in terms of the fixed data, we will prove the following.

* Without a root, one may request a route between any two different active classes.
* With a root, the active classes can be partitioned into groups. Each group is assigned **one** root label, either an actual B site or a site of one terminal class in the root part. One may request a route joining two different classes of the group, or joining one to its assigned root label. At most one request is made per group.

Each route uses actual contacts in the requested classes, private variable sections with true integer intervals, and fixed edges, including short connections between sites in the same terminal class. The total value, sum of interval excesses less fixed costs, is at least \(\gamma cD/3\). Repetitions among fixed vertices and edges are allowed. There is no variable visit to any terminal class, to P or to any other selected section. The only P site used is a possible requested B end. The use below is by even-subgraph decomposition, so the asserted routes in this auxiliary statement can be walks rather than proper paths.

## 3. Which actual shortest paths to protect

On the parts put the complete graph weighted at a pair by the least proper price between labels of the two parts. Take a minimum spanning tree. Each of its edges is lightest across the cut of parts obtained by deleting it. Choose one attaining proper path Q per edge. Its length d is in \([cD,R'D]\). Its interior is in U. For small fixed \(\kappa<c/10\) use as J the interval of Q at coordinates from \(\lceil\kappa D\rceil\) to \(d-\lceil\kappa D\rceil\). All approaches from J to any label through U have length at least \(\kappa D\). Indeed append the appropriate Q portion toward the **opposite** side of this tree-edge cut and erase loops. A shorter approach would contradict the minimum across that cut.

For each J there is a cut of size \(O_{R',M,s',C,\kappa}(1+z)\) in U meeting all paths from J to neighbors of **any** label, with b chosen sufficiently small. Here is the required version of [the rail cut](radial_rail_cut.md#1-a-separation-test), where no bounded list of actual near labels is needed. Run the private branch extraction there, targeting all labels. This yields a bounded set S and disjoint connected branches at separate bases near J, up to \(O(1+z)\) exceptions. For the split near S use distances from J in U and use \(S'=S\). All labels are far. Keep the same two types of tests, with the base either ordinary in the presence of a near S contact, or kept as the sole near label otherwise. Their cut minima are at least \(\rho D\) for fixed \(\rho>0\) and maxima at most \(4R'D\), exactly as there. The number of labels is polynomial in D, so the [prescribed-cut theorem](radial_cut_power.md#1-result) with exponent \(1/(2s')\) gives actual intervals of excess at least \(\gamma\rho D/2\) in these tests.

Classify the far ends by identity at an S contact, by terminal class otherwise, or by their position in bins of length at most \(\gamma\rho D/4\) on P for B. There are boundedly many classes. Two records in the same far class can join at a cost at most \(\gamma\rho D/4\), taking \(b\le\gamma\rho/4\), with all nontrivial far connections outside U. The near ends either coincide at S or use the same short-bin approach on J as in the rail cut. In the latter case \(\rho=\kappa/3-\theta,\ \theta=\gamma\kappa/10^5\), and the connector costs at most \(3\theta D\). In either type a repeated near and far choice gives a simple cycle with two private intervals of positive total value after connectors. The exterior connection in this individual test avoids both open supports and the near ends. This proves the cut by Menger. Only a fixed number of Q paths is being tested.

## 4. A connection graph that respects simultaneous supports

Let T be the union of the boundedly many cuts, retaining all components of \(U-T\) meeting surviving sites of any J, and restoring T in the induced ordinary graph. Each J is present and entire in one component of this graph. Every site off T in the retained graph keeps its full U star and has no label incidence. Its total low count is at most \(z+|T|\).

At this point keep all the actual shortest paths for their **end portions only**. For each tree edge and its retained component containing J, register each of its two parts with this component. Give the registration the actual end label and the Q subpath from that label to the **first hit** of this component, of cost at most \(\lceil\kappa D\rceil\). Such a path can hit other retained components along the way. Mark every ordinary site on all registration paths, at most \(2M(\lceil\kappa D\rceil+1)\) sites.

For two different parts registered at one component, use any one registration each, giving those two actual end labels. The short paths for them are disjoint, since an intersection would imply a proper passage across parts costing at most \(2\lceil\kappa D\rceil<cD\). They meet the component only at their different entry sites. Every path inside the component between those entries thus extends to a proper passage at these labels. Its maximum is at most \(R'D\), minimum at least \(cD-2\lceil\kappa D\rceil\). Use [the connected signed estimate with frozen sites](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites) inside the component. Include the two fixed approaches. The resulting value is at least
\[
 \gamma cD-2(1+\gamma)\lceil\kappa D\rceil-\nu R'D
       -C_\nu\{1+z+|T|+2M(\lceil\kappa D\rceil+1)\}
                                      \ \ge\ \gamma cD/2 .
\]
Choose \(\nu\) first, then \(\kappa\), then b for the cut and for the class connections, finally \(z/D\) small and D sufficiently large. The coefficient for \(|T|=O(1+z)\) can depend on the fixed \(\kappa\). This order of choices is important. Because the marked vertices are frozen, no variable interior can meet any other registration path, even one used at another component.

On the parts and retained registration components draw the bipartite graph of registrations. Discard unused components. It is connected since each spanning-tree edge is represented via its own component. In the version without root any simple graph path between requested part nodes uses a given component at most once. Use its supplied value on one pair of registrations. At each intermediate part join the respective labels by their actual exterior path of cost at most \(bD\). In the version with a root, remove that part node. Each remaining component defines a group of active classes. Choose **one** old registration to the root for that group, retaining just this registration with its actual endpoint label. Join requested pairs within the group or follow the path to this root leaf. Components used by different groups are disjoint. An intermediate part is always a single terminal class.

These walks have the promised value at \(b\le\gamma c/10\). Interiors of the variable choices are private and independent, within a walk and between different requested groups. All contacts between different portions are fixed, so this also covers approaches joining a common hub. This proves §2.

## 5. The class incidence count

Run the [fixed-threshold partition](radial_incidence.md#2-short-pieces-of-a-rooted-depth-first-search) in each \(Z_i\), this time retaining pieces whose subtrees meet at least M **classes**. Use \(c=1/5,\ \delta_0=\gamma c/100,\ J=3+\lceil 4R/\delta_0\rceil\) and integer \(M>4J+20J/\epsilon\). The same search depth bound holds. Each retained piece of tree diameter at most \(2\delta_0 D_i\) is near at most one class in the sense of having a site at distance below \(cD_i\) from a label of that class. This uses only the actual separation between classes in \(G_i\), without any exterior connections.

At a small test \(m_i<M\) apply §2 without a root, giving one possible request between any two different classes. At each whole unretained child subtree U of a retained piece, use its ancestor path P and contacts B as in [the actual child tests](radial_incidence.md#3-one-physical-test-at-each-unretained-subtree). These have upper proper price at most \(4RD_i\), polynomial label count and at most \(z_i\) low sites. Use as active classes the classes all of whose labels in this child test have distance at least \(cD_i\) to B there. Put every remaining class of this test together with B into one root part. Ignore children with no active class. Every passage across parts costs at least \(cD_i\). Thus §2 applies, using \(R'=4R\) and \(C=2R+2,\ s'=s\). Choose b sufficiently small for all these tests. The only required connectors off the ancestor path are the given exterior class connections.

Create a record per active class per such subtree, directed from its class node to either a retained piece at the group's assigned B site, or the actual class of its assigned root label. The target class in the latter case is distinct from the source. Also create one record per incident class at a small test, directed to that test's artificial center.

The multigraph of records is a forest. In a proposed simple circuit, at most two records of any one group can occur, because its assigned target is fixed. If two occur replace them by a single request joining their two distinct source classes. For a single record request the passage to its assigned site. Use the usual one request at any small test. At a retained piece when still needed join the two actual sites by their tree path of cost at most \(2\delta_0D_i\). At a class node when still needed join the actual sites by the prescribed exterior connection. In particular a class visit between two different scales costs at most b times the smaller scale. Taking \(b\le\gamma c/100\) leaves positive total value since each route has at most two such ends and value at least \(\gamma cD_i/3\) at its own scale.

Use the compressed even multigraph of the resulting walks. Fixed edges have negative value even when repeated. The positive component in a decomposition into simple circuits cannot consist of a repeated fixed edge alone. Every variable passage is private, and its possible physical unit edge cannot occur as a repeated edge elsewhere. Indeed within the registration components all blocks touching marked registration sites were frozen, and the variable runs on a single block chain have disjoint edges. No exterior or retained tree connection enters a variable run. Thus the [physical circuit test](radial_joint_cut.md#5-closing-with-real-fixed-connectors) gives a genuine simple cycle whose prices include a power of two. This proves acyclicity.

The remaining count is [the split-target calculation](radial_incidence_rate.md#4-projection-and-rates) with no loss charge. Explicitly let e count records in the large tests and u count retained pieces. Each retained leaf has at least \(M-J\) active occurrences in its child subtrees, since an exception must be near one of the at most J ancestor pieces. Hence \(u\le J e/(M-J)\). The number of large-test class incidences is at most \(e+u\), since any missing class must be near a retained piece. If there are t class names and a total of f class incidences at small tests, then
\[
               2t\le e+u+f+\lambda,\qquad e+f/2\le t+u .
\]
The latter uses the record forest and at least two incidences per small center. Thus \(e\le3u+\lambda\) and \(u\le J\lambda/(M-4J)\).

For each large test and each class used as an actual target in that test split off a separate auxiliary vertex receiving those ends. This is a splitting of a forest. There are at most u auxiliary vertices in all, since every such target is near a retained piece in its test. Use just one record per represented original incidence. Identifying the pieces and auxiliary vertices of each large test costs at most \(2u\) in cycle rank. Adding the missing class incidences costs at most u more, so \(r\le3u\le\epsilon\lambda\). This proves (1).

## 6. A geometric application

Consider connected exterior sets of small diameter, separated through disjoint open components at bounded proper ratio. Group the labels on each exterior set together, assigning them once if sets meet. Suppose every open component touches at least two sets and every set is contacted by at least two different open components. With the scale and numerical conditions of §1 this is impossible. All incidence nodes would have degree at least two, whereas \(\lambda=0\) forces a forest. Applying the same test to any sublist proves the private-class assertion. If all \(m_i\) are bounded, take M larger in §5 so every region is small and the initial record forest is the actual incidence graph.

An arbitrary large complement component need not have the stated diameter. The statement neither asserts an expansion constant for a physical graph nor supplies a lower bound on distances across the classes of a given partition.

[Finite controls](radial_banks_check.py) and [receipt](radial_banks_check.txt) test 2,174 actual class-to-class transits, 6,842 even-set cut charges, 209 seven-layer covers and 1,314 physical cycles with at least three distinct designations. Run `python -B radial_banks_check.py` with NetworkX. These synthetic controls do not prove the uniform price inputs or the eight-flow theorem.

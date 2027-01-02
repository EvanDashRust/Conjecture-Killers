# A uniform density gap on every subgraph of the reduced minimum

2 January 2027 UTC. This is a physical version of the assignment method in [Vivian 297 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/d08e938d32817e3c5023d1ff71dbf8499259d935/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-297.md), combined with a two-price bound for a growing forest. The low sites will be peeled first, leaving all **original** high sites of the requested subgraph in the test even if their current degree is small. This is how the bound will apply to arbitrary subgraphs with unrestricted lost incidences.

## 1. Two-price forest lemma

Let a simple dyadic-free graph of order at most N have an initial set B of size b. Here N is the numerical one-defect cutoff. Suppose each subsequent vertex has at least two neighbors before it and at most one neighbor after it in the chosen ordering. Then
\[
                               |V|\le19 b.                     \tag{1}
\]
We can also work directly on a selected ordered subgraph. In particular, every partial closure of [Vivian 935](https://github.com/EvanDashRust/Conjecture-Killers/blob/d08e938d32817e3c5023d1ff71dbf8499259d935/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-935.md) under its two-in, at-most-one-out rule has at most 19 times the initial order. This does not need the fixed-width analytic input there.

For each new site retain exactly two distinct incoming edges from older sites. Direct from earlier to later. On new sites the result is a forest, since the earliest site of any undirected cycle would have two outgoing edges. Among new sites let a count those having no new-site predecessor and f count those having two. By edge counting \(f\le a\). The a sites give internally disjoint two-edge paths between distinct B sites. At any fixed power \(d\ge2\) a family of such d-edge paths with private open parts off B projects to a simple graph on B. A repeated pair yields a \(2d\)-cycle, and any dyadic cycle in the simple projection lifts at multiplier d. When any path is present we have \(b<N\); the projection is then 2-degenerate by the numerical cutoff. Hence \(a\le2b\).

The remaining sites have one new-site predecessor and one B predecessor. They form strings, at most \(a+f\) of them since each starts immediately after a site of one of the other two sorts, and each such site has at most one outgoing edge. In each string take disjoint consecutive triples, leaving at most two sites. A triple gives a four-edge path using the B predecessors of its ends; coincident predecessors would give a square. These four-edge paths have disjoint open parts and therefore number at most \(2b\) by the same projection. Thus the number of new sites is at most
\[
                    3(a+f)+6b\le18b ,
\]
as claimed. No assumption on the degree of a B site or on the number of appearances of its name in the two projections is needed. The two prices need not be compatible with each other. Without the numerical cutoff one may use \(\binom b2\) for each projection, obtaining \(b+9\binom b2\) in any simple dyadic-free graph.

## 2. Hereditary theorem

Let H be a true vertex-minimal one-defect graph, of order N, with **no edge between two sites of degree at least four**. No other edge tie-break is needed. In particular one may use the reduced representative of [V869](https://github.com/EvanDashRust/Conjecture-Killers/blob/d08e938d32817e3c5023d1ff71dbf8499259d935/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-869.md) for a genuine series class. For every subgraph X,
\[
                 \boxed{\quad |E(X)|\le(2-1/57)|V(X)|.\quad}     \tag{2}
\]
This is independent of the size and the true exterior of X. It is not a density bound on arbitrary dyadic-free graphs, on all logical projections, or on an unreduced representative with high-high edges restored.

### Peel only original low sites

It suffices to prove the assertion for an induced X. Write \(\Delta=2|V(X)|-|E(X)|\). Use **high** for sites of H of degree at least four. Keep every high site in X to the end of this stage. Repeatedly remove any other site of current degree at most two. Keep a record E of removals at current degree at most one. With R the remainder and \(\Delta_R=2|R|-|E(R)|\),
\[
                        |E|\le\Delta-\Delta_R .
\]
Here \(|R|\) counts vertices, and E without an argument denotes the record of sites. Every nonhigh site still in R has degree three in H and retains its entire star. In particular none has a removed neighbor. The true defect, if included, cannot be one of them.

Let C be the set of c high sites in R, let U be the remaining sites of R, and let q and r be the number of components and cycle rank of \(H[U]\), respectively. Counting at U and using that C is independent gives
\[
              |E(R)|=3|U|-|E(H[U])|=2|U|+q-r,\qquad
                              \Delta_R=2c-q+r .                 \tag{3}
\]
If \(c=0\), either R is empty or it is the whole cubic H by connectivity. In the latter case X is already cubic and (2) is immediate.

### Use deletion in H even though X may be very small

When \(c>0\), delete just one entire component of \(H[U]\) from **H**. Every lost neighbor of a remaining vertex is at a site of C because U has its original stars. Some such high site must lose at least \(\deg_H(v)-2\) incidences, since otherwise the smaller nonempty subgraph is admissible with at most the old defect. Assign the component to one such site. A high site can be assigned at most twice, and twice only at degree four with two incidences in each assigned component. In that event the four neighbors are exhausted. With \(c_i\) the counts of sites assigned i components, (3) becomes
\[
                        \Delta_R=2c_0+c_1+r .                  \tag{4}
\]

For each twice-assigned site make a group of that site together with both its assigned components. Different groups have no edges between them. All their exterior neighbors are among the \(c_0+c_1\) other high sites. For a sublist of groups retain all their incident edges, including those into their exterior neighbors. Whenever the retained sites are a proper subset of H and the sublist is nonempty, some used exterior site has degree at most two in this test. Otherwise the test has minimum degree at least three. Remove from the list all groups incident to that site, at most two. No later test uses that site again. If \(c_1>0\), an entire singly assigned component was omitted to start with, so \(c_2\le 2(c_0+c_1)\). If \(c_1=0\), set one group aside first when necessary, giving \(c_2\le 2c_0+1\).

The case \(c_0=c_1=0,\ c>0\) is impossible. Each group would have no external neighbors, hence by connectivity would be H. Its central high site would separate its two components. The true one-defect minimum is 2-connected by the one-joint comparison in [Survivor](Survivor.md). Thus when the extra unit was used we have \(c_0\ge1\), and in all cases
\[
                              c+r\le3\Delta_R.                  \tag{5}
\]
This includes an empty R. In particular the proof pays no term for **outside incidences of high sites**. Their true degree is used for the deletion assignment and they can have very small degree in R.

### Recover all vertices by one forest

Take all of C, at most r further sites meeting all cycles of \(H[U]\), and all of E for the initial B. For the cycle cover choose one end of every edge off a spanning forest. Thus
\[
             b\le c+r+|E|\le3\Delta_R+\Delta-\Delta_R\le3\Delta.
\]
First add the remaining U sites of the forest in a children-before-parent ordering, rooting each tree arbitrarily. At most one neighbor comes later and the full cubic degree gives at least two earlier. None is adjacent to any peeled site. Then add all the remaining peeled vertices in reverse removal order. Each had exactly two surviving neighbors on removal, both now present since all exceptional removals are already in B. Its original H degree was at most three, so again at most one neighbor comes later. This is exactly (1) and proves \(|V(X)|\le57\Delta\), equivalent to (2).

## 3. Consequences for simultaneous demands

Starting at **any** k sites in this H, add sites one at a time whenever they have at least two earlier neighbors, with no limit on the number of later neighbors. Even ignoring every extra edge, each intermediate set S has
\[
                  2(|S|-k)\le |E(H[S])|\le(2-1/57)|S|.
\]
Thus every such growth process has order at most \(114k\). One can take the full closure by always adding an available site until none is left. Every outside vertex now has **at most one** incidence into it. Unlike a closure that only protects against threatened degree losses, identifying the whole set creates no parallel incidence to an outside site even at arbitrarily high degree. A contraction still needs the new vertex's own degree checked and a separate cycle analysis.

For arbitrary X here denoting a vertex set, take Y to be all external sites with at least two neighbors in X. With \(d_X\) counting these incidences, one also has the single simultaneous bound
\[
       |E(H[X])|+\sum_{y\in Y}(d_X(y)-2)+|Y|/57
                                      \ \le\ (2-1/57)|X|.       \tag{6}
\]
This follows by counting the same actual edges in \(H[X\cup Y]\). Large sets of high sites with disjoint exterior neighborhoods need not pay this charge. The sign in (6) leaves the case of many one-neighbor attachments completely open.

### Scope audit

The order cutoff licenses a 2-degeneracy test on the projected B **only because** each nonempty family leaves at least one new site off B. The argument that permits unrestricted two-neighbor growth uses true minimality again at the component deletion in §2. An arbitrary proper test graph with external losses does not itself permit that argument. One must run it inside H with the original H degrees, keeping all originally high sites. Erasing a high site because its degree in X is small would lose precisely this guarantee.

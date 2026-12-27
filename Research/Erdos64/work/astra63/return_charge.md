# Paying for overlapping returns, including repeated outside labels

This is a finite strengthening of the [circuit test at a lowest violation](lowest_route.md). It does not require disjoint tips or disjoint linkage paths. It counts a distinct exposed slot only once. Counting it once for every way of reaching it would give a different inequality.

## One circuit inequality, many returns

Let G be a finite simple graph and let \(c_e\ge0\) be edge costs with
\[
                  \sum_{e\in C} c_e\le |C|+K                       \tag{1}
\]
for each simple circuit C, with \(K\ge0\). In the [rigid node application](lowest_route.md#weight-on-a-region) take
\[
               c_e=z_e+\eta M_e,\qquad K=K_A .
\]
Here \(M_e\) counts the sum of the child charged maxima on that slot. Bare slots cost zero. All circuits and paths below avoid the omitted marker. The physical justification of (1) uses each child on a skeleton circuit only once.

Fix any connected subgraph T of G, using b edges. A return to T is a simple path between distinct sites of T with interior off T and all edges outside T, or a simple cycle meeting T in one site. Let D consist of the edges outside T occurring in any such returns. For e in D let \(r_e\) be the least number of edges of a return containing e. Then
\[
                 \sum_{e\in D}(c_e-K-r_e)_+\le b .                \tag{2}
\]
Lengths \(r_e\) are in **skeleton edges** and need not be equal. The number of chosen paths sharing a vertex, or even a whole subpath, is immaterial.

Indeed take any set S of edges in D and a witness return for each. In the union with T each edge of S lies on a circuit. Draw a uniform even edge set in the union. Each selected edge of S occurs with probability one half by toggling a circuit containing it. Split the even set into edge-disjoint simple circuits. Apply (1) on only those circuits using an edge of S. Their number is at most the number of used S edges. Thus
\[
            \sum_{e\in S} c_e
                     \le K |S|+\#\{\text{edges in the union}\}.
\]
Here we took expectations and multiplied by two. The probability on any other edge is at most one half, including zero on a bridge. The last term is at most \(b+\sum_{e\in S}r_e\) for shortest witnesses. Choose S to contain just the positive terms in (2).

More generally, for **any** set of edges S outside T, if adding a subgraph of d further edges makes every edge of S a nonbridge in the union, then
\[
                  \sum_{e\in S} c_e\le K|S|+b+d .                \tag{3}
\]
S must be included in the union, and d includes all new edges. The proof above is unchanged. In particular any number of overlapping routes exposing S cost only the order of their **edge union** outside T, once, plus the fixed allowance per tested edge.

### Disconnected starting sets

Start with h disjoint connected subgraphs in place of T, with b edges in total. Allow any number of prescribed additional labels by counting each as a singleton component. Consider all simple paths of length at most r between sites of the starting set with interiors outside it, and simple cycles of length at most r meeting it once. It suffices to consider any selected subfamily.

Use at most \(h-1\) members of the family to join components of the starting set. Add a member whenever it meets two different current components, whether or not those meetings are at its ends. Use the rule to completion. The enlarged set has at most \(b+r(h-1)\) edges. Each remaining path or cycle now meets only one enlarged component. Each edge still outside on such a path is on a circuit of its union with the enlarged set, by using the portion between consecutive hits and a return inside that component. A single hit on a cycle suffices.

Consequently, apart from at most \(r(h-1)\) added edges, the edges e exposed outside the starting set obey
\[
                     \sum_e(c_e-K-r)_+\le b+r(h-1).               \tag{4}
\]
For the expectation argument the witness edges need only become nonbridges, so different enlarged components may be treated in the same union. The result is simultaneous for an entire family, including repeated terminal labels. In particular in (4) the cost of having many routes to a common label is not proportional to their multiplicity.

## Trimming a bounded neighborhood

Use a physical opened skeleton G at a lowest violation for fixed A, so (1) and [the hereditary nonbridge estimate](lowest_route.md#weight-on-a-region) hold with fixed constants. We take G to have all **actual** expanded slots, with the marker omitted. One may additionally omit an exempted slot and mark its endpoints. Let F be any subgraph of this skeleton containing a set P. Let D include the marker and omission ends present in F and all sites of F with an original skeleton incidence missing in F. Assume each site of F is at distance at most r in F from P, using logical edges. Let M bound the total number of sites on the original system of tracks (or single path), with P consisting of retained skeleton sites of that system. Write \(d=|D|\).

There are two useful conclusions.

### An entire small region

If \(|F|\le C M\) and \(d\le\alpha M\), we can keep all its skeleton sites and restore a physical graph of order \(O_{\alpha,C,A}(M)\) losing original stars at \(O(\alpha M)\) skeleton sites. Here A in subscripts denotes the fixed cost parameter, and the implicit constant in the star loss is absolute.

There are at most \(2d\) bridges. Contract the components after deleting bridges. Every node of forest degree at most two contains a site of D, since otherwise the corresponding nonempty set off the omitted endpoints has at most two exits in the original 3-connected skeleton, counting cut edges. A proper set is assured by the marker ends. Branching nodes number at most the leaves. Mark both ends of all bridges and omit those slots. By (3) of the [weight estimate](lowest_route.md#weight-on-a-region) and its edge bound, all other edges have total child maxima \(O_A(CM)\). Omit also those above a sufficiently large fixed cutoff, costing at most another \(2\alpha M\) ends. Every remaining slot has bounded physical order. Indeed each child has bounded maximum and hence bounded order by the [depth-first argument](maximizing_routes.md#at-the-actual-minimum), and (1) of [the physical formulas](general_pole_geometry.md#physical-bodies-and-decomposition) bounds the number of children. The number of remaining links is \(O_A(CM)\). This proves the first conclusion, which needs no distance condition on F.

### A small region from a bounded radius

If \(|F|\) is not controlled in advance, the same result holds with constants depending on r as well, provided all the sites are at the stated distance and \(d\le\alpha M\). Here one can either use paths to a common retained track or work as follows when P is disconnected.

Regard each site of P as a separate root and take a breadth-first forest of depth at most r. There is a sharper form of (3) for any nonbridge in F regardless of where its witnesses lie. For this proof we use instead a return-to-roots construction. Assume the original track system can be restored as a base T of at most two components, of total logical length at most M, containing P. Use the graph in which those tracks are present for the estimates, always avoiding the omitted edges. For each edge not in the breadth-first forest, take its fundamental cycle or the path it creates between two different roots. These use at most \(2r+1\) edges each. At most one added path of this length is needed to connect the two track components if a path meets both. Include it in T in that case. Even if there is no such path, every witnessed edge is now a nonbridge in the union of T with its witness. This is also true when a witness has internal overlaps with the restored tracks, by taking the successive hits, or when a fundamental cycle lies away from the tracks. An edge in none of these witnesses, unless already on T, is a bridge of F, since every nonbridge occurs on some fundamental cycle after identifying the roots. The latter assertion follows also by looking at the descendant cut of a forest edge. If any nontree edge crosses this cut its witness uses that edge.

Consequently, summing only on a chosen set of exposed edges and using (3) with one witness per edge, we obtain
\[
 \sum_{e\ {\rm witnessed},\ e\notin T}
            (c_e-K-2r-1)_+\le M+2r+1 .                          \tag{5}
\]
The base may have two components since (3) only requires the selected edges to be nonbridges. Omit the at most \(2d\) bridges of F and all slots in F with \(M_e\) above a sufficiently large cutoff depending on \(\alpha,r,A\). Estimate (5) bounds the cost in incident sites by \(O(\alpha M)\) for M sufficiently large. On the original base paths themselves the sum of \(M_e\) is at most twice their physical passage budget when the passages are maximizing. This follows from \(M_e\le2(1+M_e-z_e)\). The one potentially added path costs at most \(2(2r+1)\) endpoints even if all its slots are omitted.

Restore all the other slots. Keep every site of P and add to the distance boundary all damaged sites and ends of omitted slots. Every skeleton site can reach this boundary in a bounded number of physical steps. Follow a former breadth-first path, stopping before any missing slot. Internal slot sites also have bounded distance because retained slot orders are bounded. Every site off this boundary has all incidences and degree at least three. The [bounded-radius theorem](radius_N.md) bounds the entire retained physical order by \(O_{\alpha,r,A}(M)\). The stated comparisons there hold when N exceeds its fixed cutoff. For smaller N the graph is already bounded in this application. This establishes the radius conclusion.

Neither assertion presumes that all physical vertices of omitted slots survive. The [controlled skeleton proof](controlled_skeleton.md#localizing-physical-paths-without-a-hidden-volume-assumption) accounts for their interiors separately when retaining paths in a limit.

The [finite checks](check_weighted_patch.py) with [receipt](check_weighted_patch.txt) evaluate the overlap bound on a fixed graph over 78,125 cost vectors, and test the two-sided order inequality of [weighted extraction](weighted_patch.md) on a small example. They are arithmetic and counting controls, independent of the degree and cycle assumptions of the geometric application. Use Python 3.10 or later with assertions enabled.

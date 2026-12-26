# Two contractions to expose a passage at a prescribed incident edge

The issue is that a return through a marked edge can enter its own patch twice. The section on contractions below is purely finite. It does not use degree, optimality or any length hypothesis.

## The separator

Let J be a finite simple graph with terminal set T. For each center y in a set Y take two connected vertex sets \(B_{y,0},B_{y,1}\) and an edge \(y v_{y,j}\) with \(v_{y,j}\in B_{y,j}\) for each j. All the sets B are mutually disjoint and miss \(T\cup Y\). Centers may be terminals. A passage exposing an edge consists of disjoint links from two distinct terminals, one reaching y and the other reaching a site of its B, the former missing B and the latter stopped at its first B site. Require the links to be internally off T and to meet T only at their specified starts, allowing a trivial link at y. Its support includes **all of B** and both links. Let p be the maximum number of these passages with pairwise vertex-disjoint supports. If an entry directly at \(v_{y,j}\) is unwanted it suffices to require that \(yv_{y,j}\) is the only edge at \(v_{y,j}\) leaving B.

For each color j separately contract *only* the sets of color j to single vertices. Keep the identity of the designated edges, permitting parallel edges, and remove loops. Use the [marked-path theorem](long_access_cut.md) on subdivisions of the designated edges with new marked midpoints. A packing of disjoint T paths through the marks gives at least that many disjoint exposed passages. Indeed trim each around one mark to have interior disjoint from T. Cut it at that marked edge. The two portions to y and to the contracted vertex lift independently by simple paths through every other contracted set on them. The selected set itself was visited just once. The portion to that set stops at its first original entry, and the other misses it. Distinct lifts use disjoint sets even when whole selected sets are included. This uses no prescribed route inside the selected B.

We obtain in each color a transversal of order at most \(2p\). A selected midpoint can be replaced by the center of its designated edge. A selected contracted site is paid for by removing its entire original set. Take the union of the two transversals in J, and whenever a center or one of its two sets is touched remove that center and **both** sets. Write Q for the resulting actual deletion. For \(|B|\le K\) this gives
\[
                              |Q|\le4(2K+1)p .
\]
In \(J-Q\) after either separate contraction there is no T path using an indicated edge of that color, with terminals always restricted to the survivors. Taking whole triples in Q guarantees that the residual contraction is a subgraph of the corresponding tested graph.

## Separators that must come earlier

In the uncontracted graph \(J-Q\) take the return core D on the surviving terminals. Call an untouched center good if y and **both** designated neighbors v belong to D. Call the other untouched centers bad.

**Every path in \(J-Q\) from a surviving terminal to a good center hits one of the two sets of some bad center.**

To prove this, for color j let \(D_j\) be the core after that contraction. For a good y, the image b of its designated B has an edge to y. They cannot both belong to \(D_j\). Two different core sites link disjointly to distinct terminals by [the two-start property](long_access_cut.md#statement), so the designated edge itself would lie on a T path. This works for parallel edges by using the indicated copy.

In fact **y is outside \(D_j\)**. Otherwise b would lie in an exterior component with sole core neighbor y. Since y was not contracted, the preimage of that component has only y as an exit in \(J-Q\), and no terminal. It could not contain the designated neighbor v of the good center, a site of D.

The component containing y outside \(D_j\) meets the core because y can still reach a terminal. Its unique joint must be a contracted set: an uncontracted joint gives the same one-exit contradiction to membership of y in D. Denote this contracted set by \(B_{z,j}\). In the uncontracted graph *every* path from any surviving terminal to y hits \(B_{z,j}\). Moreover z lies outside \(D_j\), behind this very joint, by the designated edge of the joint. Thus every path from a terminal to z hits \(B_{z,j}\) too.

Suppose a terminal-to-good-center path avoids all bad sets. Among its initial portions ending at good centers, or at a set \(B_{z,j}\) which separates its own good center z from all terminals, take a shortest one, in either color. Such a portion exists by the final good center. If it ends at a center, the preceding paragraph supplies a strictly earlier set of a center which must be good, a contradiction. If it ends on the separating set \(B_{z,j}\), continue inside this connected set to its designated neighbor and then to z. Apply the preceding paragraph to z in the **other** color. The resulting separating set is disjoint from all the continuation vertices, by the disjointness of the two colors and because no set contains a center. It must have been met strictly earlier in the original portion. Its owner must again be good, impossible. The continuation may be read as a walk and simplified, since the separator hits every path. This proves the assertion. The [Lean file](TwoCuts.lean) verifies this implication for walks given the two separator hypotheses, patch access to its own center and the disjointness conditions. The two graph contractions supplying those hypotheses are a written argument. See [the replay](two_cuts_lean.txt).

In particular, any family of disjoint paths from T to distinct centers in J has size at most
\[
                        |Q|+(2K+1)\#\{\text{bad centers}\}.            \tag{1}
\]
Drop paths meeting Q and those ending at bad centers. All remaining paths must hit bad sets and the paths are disjoint. A bound using just **one** contraction would miss the possibility of the first set separating its own center.

## Protecting the designated edges

Use the embedded hypotheses of [the access test](access_residues.md), take \(J=G\), and suppose the centers are jointly linked to T, each with \(X\)-degree at least five. For each designated set B require the following.

1. It induces a 2-connected graph off \(T\cup Y\), of order at most fixed K. Its designated v has only the edge yv to the outside in G.
2. A site \(w\ne v\) of B has an old successful hanging component W in \(X-C\) off G with maximum internal path length tending uniformly to infinity. Use one W per set.
3. For every \(u\ne v\) of B with an external G edge, the u,v prices and the accesses to w pass the [residue test](access_residues.md) with at least two main prices.

**Conclusion.** The number of centers is \(o(m)\). All the linkages in this application start at different packing sites. No linked path is required to avoid any patch before the argument, and there is no restriction on its length.

Indeed the access theorem gives \(p=o(m)\). After taking Q, the new core D in \(G-Q\) agrees with the core in \(X-(C\cup Q)\), since every new terminal path was an old one. Take the original disjoint approaches in G to the centers, trimmed at T, and discard those hit by Q. We prove that all but \(o(m)\) of the remaining centers are good.

First suppose many of them are outside D. Take the last D sites on their approaches. These are distinct joints with private approaches in D. The suffixes including the centers now lie in components hanging from these joints. In each hanging component every failed block is a bridge apart from a negligible family of joints by [arbitrary access](free_failure_tree.md). Every failed bridge endpoint has X-degree at most four by [the joint bound](joint_degree.md#stability-under-another-sparse-cut). Thus the lost center must lie in the open interior of an individually successful new component, possibly one reached below failed bridges. Call its base x. It has two actual label edges to \(C\cup Q\), at least one going to Q: an old return through the center misses C and cannot use x twice. There are no other exits apart from x. Of the two intact paths from y to its two old W bases using the respective designated edges and sets, at least one misses x. It stays inside the open new body. The old W at its end also lies inside: its interior is disjoint from G, hence misses Q, and x cannot lie in that interior. For the last point, x is either in D or a cutvertex of the new hanging piece separating the new body from D. In the latter case there is a path from y to D via x made entirely of old G sites, namely the original intact approach in reverse up to its last D site. Thus x belongs to G. The old W supplies **two** edges to C, impossible with the additional edge to Q.

The surviving centers have their original approaches entirely in D, by the single-attachment property. If v is missing at one of them, the whole intact B is inside a new hanging component at y, since B is connected and avoids y. Indeed a path from v through B to any other core site would place v in the core. Take a path in B from v to w and then append the old W at w. Every block along this route from y through w in the new hanging component, with y restored, fails its fold. As in [the old-body suffix argument](deep_marks.md#what-survives-after-another-cut), the descending part contains the two old label edges of W, and a contact to Q is necessary for an old return through w to escape other than at the entrance. The block containing B is a nonbridge and is traversed because \(v\ne w\), contrary to arbitrary access outside \(o(m)\) joints. Equivalently apply the old-body suffix argument to the disjoint bounded extensions, thinning first if they meet other approaches. Thus the number of bad centers is \(o(m)\), and (1) proves the conclusion.

## One cut for all bounded obstructions

For any fixed K and any diverging threshold for the chosen W maxima, the conclusion holds with the following quantifiers. Delete \(o(m)\) sites of G so that in the union U of the components still meeting the surviving T, no complete such center with two disjoint qualifying patches remains. The qualification is in the **original** G, not in a graph with neighbors already removed.

For proof consider the connected footprint formed by the center and its two patches. A disjoint family of footprints jointly reachable from T at arbitrary sites can be reached at the centers instead, retaining a fixed fraction. Trim the approaches at the first hit of any selected footprint and keep one per hit footprint, losing at most a factor \(2K+1\) by disjointness. Continue inside the footprint to its center. Its only possible T site is the center, at which a trivial approach may be used. Thus the rank of a largest such disjoint selection is \(o(m)\) by the result just proved. The [bounded-footprint separator](stretched_branches.md#controlling-the-decorations-after-a-sparse-cut) applies: delete the selected footprints and a minimum separator for the selected starts and all sites of footprints disjoint from the selection. By augmentation their joint rank is unchanged. The union has order \(o(m)\).

This is a written consequence under the stated geometric inputs. Marks at a *removed* center, entrances failing the residue test, and two sets intersecting each other off a center are outside this last conclusion.

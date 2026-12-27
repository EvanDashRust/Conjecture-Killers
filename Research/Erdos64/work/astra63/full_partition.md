# A full-edge partition criterion for dyadic cycles

Here is an exact finite reformulation, obtained from [the complementary forests](forest_turns.md). It uses the whole edge set of an arbitrary graph and two disjoint lists of admissible path lengths. There is no minimum-order assumption. In particular the result applies to the actual physical graph in either branch of the one-defect minimum.

## The identity

For a finite simple graph G, color-partition **every edge** into nonempty simple paths subject to the following rules.

* Red lengths are \(1,3,7,15,\ldots\), one below a power of two. Blue lengths are \(2,6,14,30,\ldots\), two below a power of two.
* A vertex can be an endpoint of at most one red path and at most one blue path. Internal visits are unrestricted between different paths. Inside one path all vertices are distinct.
* Count unordered paths up to reversal and unordered collections. Length already determines the color.

Then
\[
 \#\{\text{such partitions of }E(G)\}
    \ \equiv\
 \#\{\text{edge-disjoint collections of simple dyadic cycles in G}\}
                                      \pmod2 .                    \tag{1}
\]
Include the empty cycle collection. A graph without dyadic cycles therefore has an **odd number** of the path partitions on its entire edge set and on every subset. Conversely if a dyadic exists, its own edge set gives an even count. More strongly, any inclusion-minimal edge set giving an even count is the edge set of a dyadic cycle.

### Proof

For an edge subset S write \(R(S),B(S)\) for the two one-color partition parities with the stated endpoint rule, and let \(C(S)\) denote the parity of the cycle **collections** inside S, allowing unused edges. All three functions have value one at the empty set. For functions on the edge subsets set
\[
                  (f*g)(S)=\sum_{J\subseteq S}f(J)g(S-J)
\]
over the binary field. This convolution is associative by the ordered three-partition formula. Each function with value one at the empty set is its own inverse. Indeed in its square on a nonempty S the terms for J and \(S-J\) cancel.

Apply the [general forest identity](forest_turns.md#the-general-identity) to the graph on S, summing over **all** even terminal sets A. On the circuit and path side the result is \(C*B\). Once the disjoint blue paths have been selected, their endpoints are distinct and determine the unique A. The remaining edges can be used for a dyadic packing. On the forest side a spanning forest F has a parity requirement on the number of terminals in each component. The number of choices of A is \(2^{|V|-c(F)}\). Indeed one parity per component is fixed, and total evenness follows because the number of odd vertices of the graph on S is even. Thus parity kills every F with an edge, leaving the empty forest.

What remains is a pairing of all incidences of S, leaving one loose end at each odd site, with every resulting trail open of length one below a power. A fixed partition into the trail edge sets has odd multiplicity precisely when every trail is a simple path. To see this, the odd sites of each trail determine its two distinct ends. Temporarily close them by one distinguished edge. If the trail was nonsimple, the resulting closed edge set has a site of degree \(2d\ge4\). Fixing the transitions elsewhere permits zero completions or \(2^{d-1}(d-1)!\) completions to one closed trail, by ordering and directing the other d-1 paired portions after fixing the first. This is even. For a simple path there is exactly one completion. This argument applies separately in each part of the partition because the prescribed ends occur just once overall. Consequently the surviving parity is R. We have \(C*B=R\), hence \(C=R*B\), proving (1).

## The cubic condition

When G is cubic every vertex is an endpoint **exactly once**, by degree parity, and occurs internally exactly once. These two visits must be on different paths. Conversely any partition into the listed simple path lengths with one endpoint at every site satisfies the color rules. The number of paths is \(n/2\) and their average length is exactly three. If \(a_l\) counts length l then
\[
               2a_1+a_2=\sum_{l\ge6}(l-3)a_l.                  \tag{2}
\]
An all-short partition (all lengths at most three) uses only threes. Its middle edges are a perfect matching. The remaining degree-two graph is a collection of cycles, each admitting two independent cyclic directions. Direct its edges so that each vertex sends its endpoint edge to the middle of a path. Every vertex then also receives exactly one edge at its internal visit. Each middle edge and the two received edges form a simple three-edge path. The two tips cannot coincide since a common tip would have to send twice. This is reversible. Thus the all-short count is even. In a dyadic-free cubic graph an odd number of partitions use at least one path of length six or more. By (2) such a partition also uses at least two paths of length one or two.

The same long-path conclusion holds with a single bivalent q and all other sites cubic. If q is not an end, there are \((n-1)/2\) paths and one edge above three times that number. Some path must be long. Otherwise q is an end of both colors and the number of paths is \((n+1)/2\), with two edges below three times that number. In an all-short partition q must lie at the end of a blue two-edge path. Hence there are precisely two paths of length two, all others having length three.

For this last case split q into two separate leaves. In the resulting graph \(G'\), with all degrees one or three, mark the middle edges of the length-three paths as a matching M. Orient each other edge from the endpoint of its path toward its internal site. Every vertex, including each leaf, sends exactly once. Every component of \(G'-M\) is therefore unicyclic with exactly two orientations of outdegree one at each site. Reverse the orientation of the cycle in the first component, fixing an arbitrary order in advance. The edge of each leaf is fixed and whether it belongs to a two- or three-edge path depends only on whether its neighbor meets M. These two lengths remain different for the two leaves. The new system again yields simple paths, by the same argument on distinct tips at a middle edge and by simplicity for a two-edge turn. On reidentifying the leaves no path is spoiled, since they belong to different lengths. This gives a fixed-point-free involution of the all-short systems.

## Peeling the endpoints of all paths simultaneously

Here use a cubic graph again. The following criterion counts its partitions modulo two without any orientations.

Choose a spanning linear forest D, allowing isolates, all of whose components have orders in
\[
                          1,2,5,6,13,14,\ldots .               \tag{3}
\]
These are the positive numbers obtained by subtracting one from a permitted path length. Use \(F=G-E(D)\) for the complementary edges. Call an edge of F internal to D if both ends are in the **same component** of D. The retained tests on F are:

1. F is a forest.
2. Each tree of F contains at most one edge internal to D.
3. Each tree of F without such an edge has even order.

The number of D passing these three tests is the parity in (1).

For proof, delete both endpoint edges of each path of length at least two, retaining its sequence of internal vertices in D. Single-edge paths disappear. Every vertex belongs to exactly one such sequence, so D is spanning with orders (3). Direct each edge of F from the site using it as an endpoint to the site using it internally. For a single-edge path use both directions. Every site sends once. In a component with v sites and m edges the number used in both directions is \(v-m\). Thus it is a tree with one doubled direction or a unicyclic graph with none.

Conversely these orientations supply the missing ends of each path of D. The number of incoming **singly** directed edges at a site x is \(d_F(x)-1=2-d_D(x)\), including the case when x sends on a bidirectional edge. The new tips cannot coincide because no site can send twice. For simplicity it is necessary and sufficient that every edge of F internal to D be bidirectional. A singly directed one would put a tip on its own internal path. All bidirectional edges are singleton paths. This exhausts the conditions.

A retained unicyclic component has no internal edge to D, and its cycle admits two choices which cancel. On a tree the one bidirectional edge determines the orientation toward it. There is exactly one choice with a required internal edge, no choice with two, and \(v-1\) choices with none. This proves the tests.

In particular at a dyadic-free cubic graph there is a system in which the number of singleton paths equals \(c(F)\ge1\). Each tree of F contains at least two sites strictly internal to components of D of order at least five. Indeed these are precisely its leaves because \(d_F(x)=3-d_D(x)\). The trivalent sites of F are exactly the isolated sites of D. This is a different forest from either in the original counting proof.

The exact reduction still needs a way to force even parity on some edge subset in a minimum graph. Averaged lengths alone do not control the positions of the long paths, and nothing here applies the same cubic counting argument at a vertex of larger degree.

## Controls

Run `python -B check_full_partition.py` with assertions on. The [checker](check_full_partition.py) directly counts the two one-color systems and the dyadic cycle packings, checks the full identity on every subgraph of its small hosts and compares the peeled criterion on explicit cubic graphs. The [receipt](check_full_partition.txt) is separate from the proof.

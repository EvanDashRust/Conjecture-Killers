# From ordinary distance to a short simple cycle through two prescribed edges

2 January 2027 UTC. This is a two-path consequence of [short physical extensions](radial_contact_layers.md#2-a-physical-forest-joining-the-assigned-inward-feet). The Steiner repairs need not be disjoint. They will be used in the residual graph of **one augmentation**, before selecting any final pair of physical paths.

## 1. A comparison of two distances

Let K be simple, 2-connected and dyadic-free with \(v\le 2N\) vertices and z sites below degree three. Use the [signed power estimate](signed_power.md#1-result) with
\[
                  \beta=\tfrac12+(\delta/4)^2/10^5>1/2 .
\]
For two different edges e,f let d be the minimum ordinary distance between their endpoint sets. Denote the shortest length of a simple cycle containing both by \(c(e,f)\). Then
\[
                 \boxed{\displaystyle
                  c(e,f)\ll z+v^{1-\beta}(1+d)^\beta .}          \tag{1}
\]
The same estimate holds for two different prescribed sites with d their ordinary distance. No vertex degree bound is needed. No order comparison is made on a graph obtained by subdividing a physical edge.

For example if \(z\le v^{1/2-\xi}\) with \(\xi>0\) fixed, and
\[
                 0\le u<(2\beta-1)/(2\beta),
\]
then every pair of edges at physical separation at most \(v^u\) belongs to a common genuine cycle at price at most \(v^{1/2-\epsilon}\), for any fixed \(\epsilon<\min(\xi,\beta-1/2-u\beta)\) at sufficiently large v. Thus a ball of this price around a physical edge contains **all** edges at such ordinary distance. This is the converse direction to bounding ordinary distance by half the length of a witnessing cycle. It does not convert the expansion of the cycle relation into one-step physical expansion.

## 2. One augmentation from an actual packing

Use the undirected edges of K in both directions and give each site a unit gate. More precisely introduce input and output nodes for each site with a single arc from input to output of capacity one. Each original edge permits an arc of unrestricted capacity from either site's output to the other's input. Attach an abstract source to the inputs of the starting sites, and a sink from the outputs of the finishing sites. Terminal gates have unit capacity too. No pairing is prescribed. A common terminal can give a one-site path.

Suppose a linkage of j vertex-disjoint paths has already been chosen and a linkage of size \(j+1\) exists. Let A be **any connected** set of s sites covering the existing paths and all allowed starting and finishing sites. In this section A need not be 2-connected. There exists a linkage of size \(j+1\) with total order
\[
                         \boxed{O(z+v^{1-\beta}s^\beta).}        \tag{2}
\]
The connected set can contain auxiliary sites that need not be in the final linkage. The only order guard here is on the original K.

Route the j original paths as a unit flow each and take one simple augmenting path in the residual digraph, by the integral augmenting-path criterion. Away from A all gates are free. Every piece of this residual path having a nonempty run at ordinary sites outside A starts with an arc from an A output to an outside input. It ends with an arc from an outside output into an A input. All intermediate gates are unused and traversed forwards. Its actual sites outside A lie in a single component of \(K-A\). There are at most \(2s\) such pieces since the original residual path is simple and there are only two nodes per A site.

Record the two actual incidence edges of each of these pieces. In each used component take a minimum tree spanning their outside feet as in [the extension argument](radial_contact_layers.md#2-a-physical-forest-joining-the-assigned-inward-feet). Their total length is \(O(z+v^{1-\beta}s^\beta)\). To check that input, there are \(O(s)\) selected edges. The Steiner exchange and test isolation off A require no connectivity of A. Every tree edge used here is cyclic in the closure by just a spanning tree of A and the chosen incidences. Each of its two sides has a chosen foot. Even if the two ends in A agree, the trivial exterior join suffices. The second distinct A contact in the earlier extension was required only to make its whole induced **output** 2-connected. The length estimate itself applies as stated here. One can also use [the route repair estimate](radial_repair.md#2-arbitrary-return-demands-at-the-deleted-sites) since A is connected.

Replace each outside piece of the residual path by the indicated two incidence arcs and the tree connection between their outside feet, traversing every outside site by its free gate. The resulting walk is directed in the original residual graph. It may repeat large portions of those trees. Erase loops in **this directed residual walk** to obtain one simple augmenting path. Every used physical site now belongs either to A or to the supplied trees. Augment by one, cancel circulations and decompose into source-to-sink paths. The original unit vertex gates give internally and terminally vertex-disjoint ordinary paths, with the stated total order. Nothing requires disjointness of the preliminary repairs.

## 3. Two real edges or vertices

For vertex-disjoint edges e,f, take their two endpoint sets as the source and target sets. Add the two edges to one ordinary shortest connecting path to make the connected A, of order at most \(d+3\). Use that shortest path as the first linkage. A second augmentation exists by 2-connectivity and vertex Menger. Two disjoint paths between these two-by-two sets must use all four distinct ends and can use neither e nor f. Joining by e,f makes the required single simple cycle. If the edges have one site in common use the same argument, beginning with the trivial path at this site. The second path avoids it and closes with the two edges. This proves (1).

For vertices x,y at distance at least two, use x and y as the uncharged source and sink and unit gates at all other sites, allowing no incoming arc to x or outgoing arc from y. Begin with a shortest path. Internally disjoint x,y paths exist, and the same residual proof applies, adding the two terminals to A. There is no direct edge available to use twice. For adjacent sites it suffices to take the [rank-one support](expander_quotient_support.md#1-the-support-bound) on their edge parity, of order \(O(z+v^{1/q}\ln^{1-1/q}(2+v))\). This fits (1) since \(1-1/q>\beta\).

In particular, given two disjoint bounded private networks with a chosen marker edge at each, (1) gives one physical cycle through both at that price. When an actual transit between the two contacts is forced, the independent choices in those networks can be substituted on this cycle with only their bounded additional cost. No such consequence for a prescribed third marker follows from two disjoint paths.

## 4. Iterating at fixed rank

Suppose the starting and finishing lists admit an unpaired linkage of size k and all lie in a connected subgraph of order s. Start with one path in this subgraph. After each augmentation adjoin all the new paths to that subgraph, retaining the old sites to preserve its connectivity. Iterating (2) gives total order
\[
              O_k\big(v^{1-\beta^{k-1}}(s+z)^{\beta^{k-1}}\big)
\]
for a k-linkage, since this bound at each step absorbs the earlier order for \(s+z=O(v)\). There is no prescription of which two endpoints must meet. This proves a small linkage bound within arbitrary ambient geometry at fixed k. For many disjoint connected seed sets, [the simultaneous calculation](radial_envelope.md) avoids paying separately at each such set.

[Finite controls](radial_contact_check.py) and [receipt](radial_contact_check.txt) verify 673 prescribed contacts, 4,272 auxiliary deletion connections, 150 cyclic metric repairs, 3,872 lifted ears in 1,114 enlarged seeds and 320 actual two-edge augmentations. Run `python -B radial_contact_check.py` with NetworkX. The synthetic tests check the graph operations independently of the signed and order hypotheses.

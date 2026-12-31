# A cycle of length 4, 8 or 16 at radius three

31 December 2026 UTC. Computer-assisted finite proof and a separate written transfer. There is **no minimum-order assumption**. Each graph is simple and undirected.

## 1. The central-vertex test

Let o be a vertex of a connected graph with at least one other vertex. Suppose every site has distance at most three from o, and every site other than o has degree at least three. Then there is a simple cycle of length **4, 8 or 16**. No restriction on the degree of o is needed. The proof works for infinite graphs as well, even with infinite degrees.

In particular every vertex of a dyadic-free graph of minimum degree three has eccentricity at least four within its component. A finite counterexample cannot have radius three even with a single possible defect at its center. The different [four-layer estimate](four_d.md) uses only the 4 and 8 tests.

Here is the decision tree. Use levels 0 through 3 from o, with only o at level 0. In a graph without a square each level-two site has exactly one level-one neighbor. Retain the actual edges used, allowing other old edges to be discovered later. Start with o, any one neighbor, and that edge. Maintain the following.

* Every stored level-one site has its edge to o. Every stored level-two site has its edge to the unique parent in level one.
* A site other than o is unfinished if it has fewer than three stored neighbors or it lacks a neighbor in the preceding level.

The [strategy](radius_three.trace) chooses an unfinished site x at each node in preorder. If x lacks a parent, ask for one. Otherwise ask for a further neighbor. The obligatory edge exists in the target. The following list exhausts its possible images.

1. Use any stored site y distinct from x with no stored edge xy and level differing by at most one. If a parent was requested use only the preceding level. No old edge from level one to two can be missing, by uniqueness. All possible edges to o are already stored.
2. Use a fresh site y of any permitted level in 1 through 3. A stored level-two x cannot use a fresh level-one parent. At a new level-one site add its edge to o.
3. At a new level-two y born from a level-one x, x already supplies its parent. Otherwise try every stored level-one site and one fresh level-one site as its parent, including the edge from a fresh parent to o. A level-three site needs no further action at birth.

No limit on later incidences at a finished site is imposed. Old-site cases are listed first in increasing index, then fresh sites by increasing level, then parent choices in order of birth with fresh last. A fresh y is numbered before its prospective fresh parent. In each branch all edges except the last one to be tested just grow leaves. The last edge is rejected if it joins vertices already linked by a simple path of length 3, 7 or 15. The order of installing a fresh two-edge connection may be reversed, with exactly the same rejection condition. In particular this tests an actual cycle, including a cycle avoiding o if applicable.

The independent [Python verifier](check_radius_three.py) needs only the trace and standard Python. It checks the choice at every node and generates its own complete list of extensions. To reject a branch for length \(2k\) it requires paths of lengths \(k-1,k\) from the old endpoints meeting only at their common last vertex, also excluding the other endpoint. Their concatenation is simple. Conversely, splitting a simple path of length \(2k-1\) gives exactly this test. The trace is exhausted precisely at completion. No size, degree, number of neighborhoods or maximum depth cutoff is used to reject a branch.

The [receipt](check_radius_three.txt) records 22,590 states with 6,641 leaves. The largest state has 44 sites including o. There are 58,836, 271,364 and 20,422 rejections at lengths 4, 8 and 16 respectively. No surviving child terminates without a new choice. A putative target without these three cycles could therefore follow edges forever in a finite tree. The optional [C++20 generator](radius_three.cpp) picks sites in a different computation, testing single paths. Its storage guard aborts the entire run on overflow. It never declares a branch impossible because of the size of the array. The verifier does not require this generator.

## 2. Many centers and actual labels

Let G be a finite dyadic-free graph, let H include all sites of degree below three, and let R consist of the sites at distance greater than three from H, including infinite distance. Fix c such that every simple dyadic-free graph used in the projections below has at most c times its order in edges. There is an absolute such c by [Liu and Montgomery](https://arxiv.org/abs/2010.15802). With
\[
               Q=22590,\qquad K=21Q,\qquad B=1+26c,
\]
we have
\[
                          |G|\le B^K(|H|+|R|).                 \tag{1}
\]
For a graph at most the order of the smallest unrestricted example of minimum degree three, one can use \(c=2\) on each proper projection, hence \(B=53\). Indeed every strictly smaller projected graph is 2-degenerate. Stop as soon as the enlarged set is all of G. There is no need to assert 2-degeneracy of an arbitrary dyadic-free graph. The exponent here has been chosen for a simple proof, without any optimization.

The transfer uses the [two-step enlargement idea](two_step_domination.md) with a choice of the working level during each query. The point is that level three may lose a different neighbor to an enlarged exceptional set as the search proceeds.

Set \(H_0=H\cup R\). At every stage i and each \(D=2,4,8,16\), take a maximal family of length-D simple paths with **distinct** endpoints in \(H_i\), all open parts outside \(H_i\) and mutually vertex-disjoint for that one D. Different paths may share endpoints. The graph of pairs is simple since parallel paths give a physical \(2D\)-cycle. It is dyadic-free since a dyadic cycle in it lifts with common multiplier D, visiting each distinct endpoint just once. Hence at most \(c|H_i|\) paths are selected per D. Add all their internal vertices to obtain \(H_{i+1}\), of size at most \(B|H_i|\) since \(1+3+7+15=26\).

Two properties will suffice at any \(0\le i<K\).

* Every site outside \(H_{i+1}\) has at most one neighbor in \(H_i\), by the length-two projection.
* A simple path of length \(4,8,16\) between different \(H_i\) sites with its open part outside \(H_{i+1}\) is impossible by maximality. A return at the same label with distinct internal sites and the same length is already a forbidden physical cycle.

Consequently a partial graph made of actual sites outside \(H_{i+1}\), using their actual edges and one artificial center o adjacent only to sites with a contact in \(H_i\), has no cycle of any of the three lengths. An alleged cycle through o uses just two real incidences. They either have the same label or different labels, and both cases are covered. No folded graph is used as a smaller degree comparison.

## 3. Choosing the levels as the proof proceeds

Assume some v stays outside \(H_K\). Its distances to the \(H_i\) are nonincreasing and take values in \(\{1,2,3\}\). Thus on an interval of at least \(7Q\) consecutive indices they are constant. If the interval is \([a,b]\), choose a shortest path from v to \(H_a\). Its distance labels remain unchanged throughout this interval. Indeed any decrease along this path would decrease the distance from v. Take just its last open site of level one and o to start the strategy of §1.

At a node with t states in its entire surviving subtree, including itself, keep at least \(7t\) consecutive indices on which every stored physical site has the prescribed positive distance to the corresponding \(H_i\). Keep real adjacencies off o. A level-one vertex has a neighbor in \(H_a\), and its stored edge to o uses such a neighbor. Upon restricting the interval, that neighbor remains available. With at least two indices, the two properties in §2 apply at the left endpoint a. They also imply uniqueness of the stored parent for each level-two site by the square test.

At the selected x with current interval \([a,b]\), do the following.

* If a parent is requested, take the first step of a shortest path to \(H_a\). The selected neighbor has the required preceding level throughout. Only level three can lack a parent.
* Otherwise x has fewer than three stored neighbors. It has degree at least three in G because it is outside \(H_0\). For level one, x has just one neighbor in \(H_{b-1}\), the one already represented by o, since x is outside \(H_b\). For levels two and three it has no neighbor in \(H_b\). In all cases we can take a new incidence to a real y outside \(H_{b-1}\).

For a previously stored y the levels agree throughout and an old edge between levels one and two would have to coincide with the stored edge. Otherwise the two parents and o would make a square. For a fresh y, on \([a,b-1]\) its distance has at most three constant runs. These levels satisfy the adjacency rule. If y has level two, assign one actual parent by a shortest path at the left endpoint of the selected run, using x if already at level one. The parent has level one on the whole run by the same distance argument. It is either a stored site or a fresh one. The same interval gives the real contact for any new level-one site.

To see that a sufficiently long run can always be used, group the surviving children by the prospective level j of y, including both old and new choices. Let \(t_j\) be the sum of their subtree sizes. Then \(\sum_j t_j=t-1\). The length after dropping the last index is at least \(7t-1=\sum_{j=1}^3(2+7t_j)\). Some run has length at least \(2+7t_j\) for its level j, also when some levels are absent. Realize the edge and any required parent **on that run**. Its length at least two means that no rejection can occur, by §2 applied at its left endpoint. The corresponding child is therefore present and has its entire required interval budget. If no child was listed, this already contradicts the rejection test.

Descent in the finite strategy is impossible. Hence \(H_K=V(G)\) and (1) follows. Neither a simultaneous quotient of G at all levels nor a bound on the number of sites adjacent to an eliminated center was used. The same reasoning works with any finite strategy using these questions and nonincreasing levels, replacing the count of possible levels and the projection costs accordingly.

## 4. A bounded-orbit consequence

For a finite connected simple dyadic-free graph of minimum degree at least three with at most four vertex orbits, choose H to be an orbit of maximum-degree vertices. The connected graph of orbits has diameter at most three. Every vertex can follow a shortest orbit path to H because adjacency to another orbit holds throughout a given orbit. Thus \(R=\varnothing\). From (1) and the same absolute edge bound on G we obtain
\[
                             \Delta(G)\le 2cB^K .
\]
No regularity premise is needed.

Consequently **3-connected** examples with at most four orbits have bounded order. Here use the bounded-degree [vertex separator limit](../shore_push/VertexSeparatorLimit.md) and [local bypass theorem](../shore_push/GeodesicBypassStrip.md), with their written upstream hypotheses. To detail the deduction, suppose the orders grow. Every vertex orbit has proportion at least \(1/(4\Delta^3)\) by counting incidences between successive orbits. Take a uniform-root subsequential limit. It is infinite and 3-connected almost surely by the first result, and all its vertices have degree at least three. Hence the finite-radius preparation condition at the start of the second note holds at the root at some finite radius almost surely. Choose a common radius with failure probability less than half the orbit lower bound. The condition is local, monotone in the radius and constant on orbits, so eventually *every* finite site is prepared at that radius. A diametral geodesic then has unbounded length by bounded degree. The second theorem gives a physical dyadic, impossible. This last step is asymptotic with unevaluated threshold. The cubic version of the bounded-orbit implication was already given in the bypass note.

A connected graph under the same four-orbit assumptions is at least 2-connected. Otherwise its cut vertices form a nonempty union of orbits. Every vertex is within three of that set. In a leaf block its sole cut vertex must therefore be within three steps of every site in that block, with all other stars intact, contradicting §1. This observation does not dispose of two-site separators. The connected vertex-transitive conclusion without a 3-connectivity premise is treated separately in [the transitive limit](transitive_limit.md).

## Status

The radius theorem is a finite calculation with an independent replay, and §§2–4 are written deductions. There is no formal verification of the strategy semantics. The argument does not bound the radius of a general minimum, imply 3-connectivity from four orbits, or supply a numerical order cutoff in §4.

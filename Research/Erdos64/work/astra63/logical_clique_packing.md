# Uniform local supply of subdivisions of the four-clique in logical atoms

29 December 2026 UTC. This is a written, noneffective implication. It depends on [weak activation](weak_activation.md), [the marked apex law, Theorem 1](weak_apex_law.md), [polynomial groups and their fragmentation consequence](polynomial_groups.md), and their prior inputs, including [bare embedded loss](embedded_loss.md). The [finite series-parallel argument](weak_series_parallel.md) handles short sides using only the chosen intervals. In particular no assertion about a full physical fold is needed here.

## Statement

Use simple logical graphs of order \(n\le N\), with at most \(An\) edges for an absolute \(A\). Every edge is a bare unit or supplies a chosen interval \([l,2l+1]\) with \(l\ge1\). Independent sums on all simple circuits avoid every power of two at least four. Mark the initial damage \(Z\), so every nonempty set avoiding it with at least three sites outside has three distinct exterior neighbors. Each undamaged vertex has degree at least three.

There are constants \(K,C\), depending only on the fixed inputs, such that if \(p\) is a maximal packing by vertex-disjoint subdivisions of \(K_4\) of order at most \(K\), then
\[
                         n\le C(1+|Z|+p).                       \tag{1}
\]
In an actual opened atom take \(A=2\) and the two marker ends as initial damage. Thus every sufficiently large opening has linearly many disjoint bounded models. A linear subfamily has bounded logical degree and bounded chosen interval endpoints **on all slots incident to its own sites**, by [weak activation](weak_activation.md) and degree counting. This gives genuine simultaneous physical subdivisions of bounded order by using chosen lows and the private slot geometry. The maximum of the full through menu can be larger. These models need not occur as members of any particular packing by simple cycles.

## A finite unmarked estimate

In a finite simple graph with no four-cycle and no \(K_4\) subdivision write \(z\) for the number of vertices of degree at most two. Then
\[
                              n\le300z .                        \tag{2}
\]
Here the exclusions are purely logical. In the interval model every four-cycle is already forbidden by the sign test.

In any 2-connected block \(B\) choose an actual edge as pole edge. By [the series-parallel recursion](weak_series_parallel.md#application-to-a-finite-side) the block has a reduced series-parallel expression. The parallel root contains this edge. Let \(z_B\) count the vertices bivalent in \(B\) and \(w\) the number of these off the poles. Keep just the internal nodes of the expression tree. A leaf of this smaller tree is a series of single edges, creating at least one bivalent, since a parallel node of just such edges violates simplicity. At any series node, each pair of consecutive single edges creates a different internal bivalent. These charges are disjoint across the tree. With \(k\) nonsingle children and \(w_i\) charges at the node there are at most \(k+1+w_i\) single children. A parallel node has at most one single child.

There are at most \(w\) charged nodes and at most \(w-1\) branching nodes. Each remaining node is unary. A consecutive chain of uncharged unary nodes has at most five nodes. Indeed a parallel node of this kind adds a direct edge. A series node between two such parallel nodes adds an edge at one or both ends. Adding at both ends makes a four-cycle with the two direct edges. Adding at just one end makes a triangle with those two edges. Two consecutive such triangles share an edge and have different third vertices, also making a four-cycle. This excludes a parallel–series–parallel–series–parallel segment. Contracting the chains, including a possible initial chain, gives at most \(12w\) internal nodes in all. Summing single children shows
\[
                     |V(B)|\le |E(B)|\le25w .
\]

Also \(z_B\ge3\). Otherwise choose a root edge incident with a bivalent, which exists by the leaf argument. Then \(w\le1\), so the internal tree is a single chain with its sole charge at the last node. That node consists of exactly two edges in series. Its parent gives a triangle. If this is the entire block there are three bivalents. Otherwise the next series and enclosing parallel node either make a square or place a second triangle on an edge of the first. Both are impossible.

For a connected nontrivial graph write \(b\) for its number of nonbridge blocks and \(j\) for its number of bridges. The total number of block occurrences of cutvertices is at most \(2(b+j-1)\) by the block-cutvertex tree. Counting two low vertices in each bridge gives
\[
              3b+2j\le\sum_{B} z_B+2j\le z+2(b+j-1)
\]
where the sum runs over nonbridge blocks. Thus \(b\le z\) and \(\sum z_B\le3z\). The cycle rank \(\mu\) is at most \(\sum |E(B)|\le75z\). Finally \(n-z\le\sum_v(\deg v-2)_+\le2\mu+2z\). Isolated vertices and disconnected graphs follow by summation. This proves (2) with room.

## Deleting a sparse set and taking the local limit

If (1) fails choose \(K\to\infty,\ C=K^3\) and offending graphs. Their orders grow. Put the union of the packed models and \(Z\) into \(Y\), of size \(o(n)\). Pad to three sites. Now \(F=G-Y\) has no \(K_4\) subdivision of any fixed order eventually. Enlarge \(Y\) further by including all sites above a slowly diverging degree cutoff and take \(F\) after this enlargement. Its degrees are uniformly integrable per \(n\). Indeed take subsequential limits of the degree sums divided by \(n\) at every fixed degree. Their sum is at most \(2A\). Increase the cutoff slowly enough that the sums through that cutoff converge to this sum. The additional deleted count is \(o(n)\). By iteration every fixed-radius neighborhood in \(F\) of any \(o(n)\) sites has size \(o(n)\).

Mark sites of \(F\) touching \(Y\) as terminals and retain one true spoke per terminal. For each fixed \(k\ge2\) take the exceptional sites of [the signed access test](dyadic_access_bank.md#local-exclusion-after-a-cut) at length \(k\) with these intervals. The cost \(O_k(|Y|)\) is \(o(n)\). Away from the two-step exceptions, a site has at most one neighbor in \(Y\). A path inside \(F\) between distinct terminals, with a spoke at each end, cannot realize a dyadic within any fixed radius and length about a typical site in the limit. Indeed equal labels close a real old cycle. For distinct labels use the exceptional set at the given logical length including the two spokes. This conclusion applies to the chosen intervals. It says nothing about possible power hits at prices outside them.

By [weak activation](weak_activation.md) on the original graphs, the chosen interval endpoints are tight by number, also on spokes. A uniform site of \(F\) thus has a subsequential locally finite rooted limit with finite prices throughout. To justify tightness at each radius, the fixed-radius neighborhood estimate is uniform at vanishing exceptional proportions by diagonal selection. Apply it to the high degrees within \(F\) and to the endpoints of the high-price edges. Bounded degrees and bounded integer prices within each fixed ball leave only finitely many rooted patterns there. The limit is unimodular by the finite uniform-root counting identity, with finite expected degree. It has no \(K_4\) subdivision, every bivalent has an arm and all sites have degree at least two. Each required local path and cycle test holds simultaneously by countable intersection.

## Excluding the limit

The [finite-side calculation](weak_series_parallel.md#application-to-a-finite-side) shows that the root component is infinite and that no deletion of a single site can cut off a nonempty finite side. Every vertex therefore lies on a double ray. For example, two disjoint escapes to distant spheres, disjoint apart from the starting site, follow by the two-path theorem and the absence of a finite side, and local finiteness gives the limit rays.

If the component has a terminal with positive probability, condition on this invariant event. Unimodularity and finite expected degree persist. The hypotheses of [Theorem 1 of the marked apex law](weak_apex_law.md#data-and-conclusions) have just been verified. Therefore the component is 2-connected and one-ended. This was also ruled out by the finite-side calculation, using the bounded size of every cycle. Thus there is no terminal in the limiting component almost surely.

In particular the number of sites in \(F\) touching \(Y\) is \(o(n)\). Mark them as damage. Each set disjoint from them retains all its original incident edges. Thus the original three-neighbor hypothesis holds with this damage in \(F\). The size comparison and interval tests persist, and its degrees are uniformly integrable. Apply [polynomial groups](polynomial_groups.md#consequences-for-sparse-damage) with the embedded bare input. Deleting at most \(\eta |F|\) edges, for any fixed \(\eta>0\), suffices to leave components of bounded order. All those components are eventually \(K_4\)-subdivision-free. Four-cycles are impossible. They have at most \(o(n)+2\eta |F|\) sites of degree at most two in total. Applying (2) componentwise gives
\[
                       |F|\le300(o(n)+2\eta |F|).
\]
Taking \(\eta=1/1200\) contradicts \(|F|=n-o(n)\). This proves (1).

## Switches at arbitrary contacts

For every two distinct logical sites \(s,t\) of a subdivision from the bounded-star subfamily there are two different simple transit prices at the chosen lows, with bounded positive difference. To see this give each branch its positive total length, splitting at the contacts.

* On the same branch \(uv\), take outside routes using the two other branch vertices \(a,b\). Compare \(uav,ubv\) with \(uabv,ubav\). The second sum is larger by twice the length of \(ab\), with identical tails at \(s,t\).
* On adjacent branches \(uv,uw\), write \(a\) for the fourth vertex. Compare the pair \(sut,svawt\) with \(svaut,suawt\). The second sum is larger by twice the length of \(ua\).
* In the interiors of opposite branches \(uv,wx\), compare \(suwt,svxt\) with \(suwvxt,svwt\). The second sum is larger by twice the length of \(vw\).

When a contact is a branch vertex, use the same-branch case if possible. Otherwise choose the adjacent-branch case with that contact at \(v\) or \(w\), using a zero-length tail. Each comparison uses four individual simple paths. One can use any one of them inside a route entering and leaving at the two specified contacts, assuming the exterior misses the rest of the model. Choices on distinct private models then coexist. This supplies no claim that the step has gcd one or two, or that a particular exterior can reach a positive fraction of the models.

The proof is a growing-sequence argument with the indicated earlier inputs. It does not supply a numerical cutoff, rule out an isolated finite failure, or imply that a two-contact loss in the original physical graph can be replaced by a single formal edge.

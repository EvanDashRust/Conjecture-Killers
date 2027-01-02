# A connected exterior pays for every separated class of proper prices

2 January 2027 UTC. This variant of [the full-incidence result](radial_exterior.md) allows arbitrarily small prices inside prescribed classes of labels. It asks for polynomial label count at the price scale and only needs [the free-pair estimate on a prescribed cut](radial_cut_power.md). Classes are used for selection only. None becomes a physical vertex.

## 1. Statement

Use disjoint open regions \(Z_i\) and their actual tests \(G_i\) as in [the incidence theorem](radial_incidence.md#1-simultaneous-bound), each of strict order below N. In each test partition the true label set \(L_i\subseteq T\) into \(m_i\ge2\) nonempty classes. Fix \(R,s\ge1\) and take individual scales \(d_i\) with

* \(d_i\ge A_{R,s}(1+z_i)\), with \(z_i\) the open low count and the constant sufficiently large,
* \(|L_i|\le d_i^s\),
* every proper price at most \(Rd_i\), and those between **different classes** at least \(d_i\).

Let F be any connected actual graph containing all the labels off the open sets, in the common simple dyadic-free host. As in [the exterior test](exterior_forest.md#1-the-lower-bound), let \(\sigma(F)\) be the minimum number of edges in a connected subgraph of F spanning all labels. Then
\[
                  \boxed{\displaystyle \sum_i m_i d_i
                                       \ll_{R,s}\sigma(F).}      \tag{1}
\]
No order bound applies to F.

Distances between different classes even with intervening label visits are at least \(d_i\), since some segment between successive labels must cross classes. The argument allows both repeated incidences at a true site and the same site being placed in unrelated classes at different tests.

## 2. A bounded-depth search with decreasing thresholds

Suppress i and put
\[
           c=1/5,\quad a=\gamma c/16,\quad
           J=3+\lceil4R/a\rceil,\quad \mu=20J,\quad
                   M_j=\mu^{J+1-j}\quad(0\le j\le J).
\]
Use [the depth-first search](radial_incidence.md#2-short-pieces-of-a-rooted-depth-first-search) rooted at one neighbor of a label. The depth of every site having a label incidence is at most \(2Rd\). Cut into rooted pieces at depths that are positive multiples of \(h=\lfloor ad\rfloor\). A piece has tree diameter at most \(2h\). Hence at most one class has any label at distance less than \(cd\) from it. There are at most J pieces on any root path to one carrying a label incidence.

With the root at level zero, at a piece of level j count distinct classes present on it or below it. Retain it when every ancestor piece has been retained and this count is at least \(M_j\). Work only in the terminal-bearing part of the piece tree for retention. We first treat \(m\ge M_0\), so the root is retained. Let r count retained pieces, and l count leaves of their rooted subtree. Then \(r\le Jl\).

As before take each whole subtree U beginning with an unretained child of a retained piece. Its contacts are actual labels L and a nonempty set B on one ancestor path entirely in retained pieces. Ignore those with L empty. The ancestor path costs at most \(2Rd\). With all U incidences kept, every proper price between contacts costs at most \(4Rd\), by [the original three cases](radial_incidence.md#3-one-physical-test-at-each-unretained-subtree).

Call U useful if at least one class represented in L has **all** its L contacts at distance at least \(cd\) from B inside this actual test. Write e for the number of useful U. Any class without such an occurrence is near a retained piece, including any with only direct incidences into retained pieces. Since each useful U sees fewer than \(M_0\) classes,
\[
                               m\le r+M_0 e .                         \tag{2}
\]
At a retained leaf of level j, all but at most J of its at least \(M_j\) descendant classes have a useful occurrence in one of its child subtrees. Every exception is close to a retained piece of the root-to-leaf path. Each of the child subtrees sees fewer than \(M_{j+1}=M_j/\mu\) classes. The leaf is above level J by the height bound. Hence it supplies at least \(\mu/2\) useful U and these are distinct across leaves. Thus
\[
                              r\le 2Je/\mu\le e/10.                  \tag{3}
\]
With constant thresholds a leaf could instead be paid for by just two large child subtrees.

## 3. A private signed passage per useful subtree

In each useful U choose one witnessing class and color its L contacts on one side, the rest of L and all B on the other. Both sides occur. Every transverse passage costs at least \(cd\), by usefulness and separation of different classes, and at most \(4Rd\). The open low count is at most z, since all original open stars were kept. The total number of contacts is at most \(d^s+2Rd+1\). Apply [the prescribed-cut result](radial_cut_power.md#1-result) with exponent \(1/(2s)\) and tolerance \(\gamma c/(16R)\). At sufficiently large \(A_{R,s}\) this yields a true proper interval of excess at least \(\gamma cd/2\) between one label of the class and one opposite contact. It is private to U except for the ends.

For \(m<M_0\) choose a single cut separating one class from all others in the original test. The same result gives one signed proper interval between different true labels with the same excess guarantee. Put \(e=1,r=0\) for this test. Thus (2) and (3) still hold, including their uniform constant independent of the arity.

## 4. A binary count on actual labels and retained pieces

Return to the family. Use a minimum exterior tree of cost \(\sigma(F)\) on the required labels. Add one edge per supplied interval. Its ends are the corresponding true labels, or a true label and the retained piece containing its assigned B site when the chosen target is in B. Add a separate node for each such retained piece. No class is identified. Charge each added edge of test i the positive value \(\gamma c d_i/4\) and each exterior edge \(-1\).

On visiting a retained piece in a simple circuit, join its two assigned contact sites by their actual tree path of cost at most \(2ad_i\). This is paid by the unused interval excess. No other visit to that piece in the same circuit is required. The open U supports of different choices are disjoint and off every such connector. The other contacts are distinct physical label sites along the circuit. Thus every simple circuit of nonnegative charged value would lift to a genuine simple cycle with a full interval of prices reaching a dyadic. Parallel edges also lift since each new edge has nonempty private open part.

Every true-label-to-true-label edge is cyclic since the exterior is connected. At each retained node of degree at least two all its incident edges are cyclic for the same reason. A remaining leaf node costs just one edge. As in [the binary exterior test](exterior_forest.md#1-the-lower-bound), summing on a uniform binary even set therefore gives
\[
              \frac{\gamma c}{4}\sum_i(e_i-r_i)d_i
                                               \le \sigma(F).
\]
Only individual simple circuits were lifted in obtaining their price tests. Now (2) and (3) give (1).

## 5. The large edges of a proper-distance spanning tree

On each \(L_i\) form the complete graph with edge weights equal to proper minima. At a prescribed d partition its vertices into components using only edges of weight **below** d. In a minimum spanning tree on these weights the number of edges of weight at least d is exactly the number of components minus one. Indeed inside each component any missing tree connection by smaller edges could replace a larger edge by an edge below d. This calculation makes no triangle inequality assumption on proper minima.

Consequently (1) charges all such long tree edges, each at its test scale \(d_i\) when the other hypotheses hold. For example take a real exterior rail of m edges, with all proper maxima in the disjoint tested regions bounded by \(Rm\) and open low counts \(o(m)\) uniformly. At each fixed \(\eta>0\) the total number of tree edges of weight at least \(\eta m\), **including many edges of a single tree**, is \(O_{R,\eta}(1)\). Indeed use \(d_i=\eta m,\ s=2\) in all the tests with a nontrivial resulting partition and \(\sigma(F)\le m\). The remaining tests have no such edges. This bound requires strict order on each tested region including its actual rail labels. It does not claim that the paths of a spanning tree are simultaneously realizable in the same region.

[Finite controls](radial_exterior_check.py) and [receipt](radial_exterior_check.txt) test 6,436 even-set extensions, 2,480 preserved incidence statuses, 9,000 connector prices, 3,738 disjoint starting paths and the separated-class threshold arithmetic. Run `python -B radial_exterior_check.py` with NetworkX. These checks use synthetic graphs and do not establish the uniform analytic inputs.

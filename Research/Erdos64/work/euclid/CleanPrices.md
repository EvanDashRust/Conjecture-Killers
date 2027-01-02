# A finite terminal price bound after deletion of one apex

2 January 2027 UTC. Proposed proof with explicit constants. This is a small-cardinality result with no hypothesis of a consecutive interval of positive relative width in every smaller two-terminal body. It uses the clean-strands lemma, a standard network decomposition, two classical results on 3-connected graphs and the original strict numerical comparison. It does not use Broken Chain, (W), an ambient order growth bound, or an asymptotic expansion theorem.

## 1. Theorem

Let N be a numerical cutoff such that at every order **strictly below N** no simple dyadic-free graph has minimum degree at least two and at most one bivalent. N may be infinity. Take a simple finite network F with distinct terminals x,y, 2-connected after adding xy if necessary, or a single edge. Require

1. \(|V(F)|+1<N\).
2. F has no dyadic cycle.
3. No two distinct internal bivalents of F are joined in F by a simple path of length \(2^j-2\), for any \(j\ge2\). Equivalently adding one fresh site adjacent to all the internal bivalents makes no dyadic cycle.

Write k for the number of **distinct** simple x,y lengths and m for the greatest. Define integers
\[
 \begin{split}
 B_1&=3,\qquad D_k=10^{70}(k+2)^{50}(B_{k-1}+1),\\
 B_k&=10^{21}(D_k+1)\qquad(k\ge2).
 \end{split}
\]
Then
\[
                             \boxed{m\le B_k}.                  \tag{1}
\]
In particular \(\ln(2+m)=O(k\ln(2+k))\) with an absolute effective coefficient. The increase relative to the ordinary count is significant. The number of bivalents exposed on deleting the apex is unrestricted.

Every test of §1 is clean in [RigidPrices §1](RigidPrices.md#1-data-and-bound). We use [Astra clean strands](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/clean_strands.md), with the following two consequences. If all terminal prices agree modulo four, the network is just a path of length at most three. If only up to d internal bivalents are exceptional to the two- and six-step exclusion and all prices are equal, the network has at most \(3000(d+1)\) vertices plus edges. It is enough that the distance tests concern actual simple paths. No physical closure using a formal completion edge is assumed. In particular the first consequence settles k equal to one.

## 2. A fixed palette and its descendants

Use the usual reduced SPQR decomposition rooted at an extra formal xy edge, parallel to the true one if present, as in clean strands. An occurrence opened at its parent link is a two-terminal network, with the internal vertices of different immediate children disjoint. A real single edge is allowed as a child. We recall exactly the properties used here.

* At a series node the opening is a chain of at least two children, and at a parallel node it is a bundle of at least two children. Series does not immediately follow series and parallel does not immediately follow parallel.
* The remaining nodes have a simple 3-connected skeleton with a distinguished parent edge. Their opening is exactly the expansion in RigidPrices. At all nodes the paths of an opened skeleton expand with arbitrary child choices. Every child is used on some through path, by a cycle containing its edge and the parent marker. A formal parallel edge added at the root is removed in making the opening.
* Each occurrence has a 2-connected completion or is a single edge. Its interior sites keep every original incidence, and no original terminal occurs in the interior of a descendant. Thus it satisfies §1 with its own poles. A vertex that becomes bivalent only on restriction to a child can occur only at that child's poles.

A child price set translates into the parent's by fixing the other parts of any one through path using it. Consequently cardinalities never increase on descent. When the two cardinalities agree the translation gives **the entire palette**, and the rest of every such through path has the very same length, by comparing the maxima. Call this equality of cardinalities saturation. Two different saturated children at a node of cardinality \(k\ge2\) cannot occur together in one through path, since the sum of two independent k-element integer sets has at least \(2k-1\) elements.

## 3. A rigid node has at most one saturated child

We give the argument because a choice of two such children could otherwise imitate the parallel construction in §5. Write e for the parent edge in the simple 3-connected skeleton R. Suppose two children f,g are saturated. There is no cycle containing all three edges.

Use the [three-edge criterion](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972#page=2) for **independent** prescribed edges in a 3-connected graph, in the form recorded in [Astra's three-edge discussion](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/two_mark_boundaries.md). If two of the three edges meet and the third misses their common vertex, delete this vertex. The remaining 2-connected graph has a path between their other ends through the third edge, so a required cycle would exist. Thus either all three edges meet at one vertex, or they are an independent three-edge cut.

Give all other edges fixed actual through prices, which are strictly positive. In a 2-connected positive-weight graph, for three distinct sites a,b,c, the weights of all a,b paths and of all a,c paths cannot both be constant. Indeed take an a,b path through c, and an a,c path through b. Each would force its own constant strictly larger than the other by taking the prefix.

If all three edges meet at one site, delete it. In the 2-connected remainder, take a,b,c to be the other ends of e,f,g respectively. Every a,b path closes with e and f, and every a,c path closes with e and g. Saturation forces each of the two path lengths to be constant, impossible.

In the independent cut case each shore induces a 2-connected subgraph. To see this, the cut is minimum by 3-connectivity, its three feet in each shore are distinct, and each shore is connected and has at least three vertices. If one shore broke up on deleting a vertex, every surviving piece would require two different remaining boundary edges to the other shore. With at most one such edge remove its opposite end as well to contradict 3-connectivity. There are only three edges. In one shore take the three ends a,b,c of e,f,g. Fix an a-to-b counterpart on the opposite shore for the f comparison and likewise an a-to-c counterpart for g. Again all a,b lengths and all a,c lengths would have to be constant. This proves the assertion.

## 4. Bounded spread first

Induct on k. Suppose \(k\ge2\) and (1) holds up through \(k-1\). At any node of cardinality k having **no** saturated child, all child maxima are at most \(B=B_{k-1}\).

* A parallel node has maximum at most B.
* A series node has at most \(k-1\) nonconstant children, by adding cardinality excesses. Each intervening run of constant children, including either end run, is a single path of length at most three in total. Each child in that run is a path by clean strands and each join internal to the run is bivalent. The two-step exclusion forbids three consecutive internal bivalents. Thus the maximum is at most \((k-1)B+3k\).
* A rigid node has maximum at most \(D_k\) by [RigidPrices](RigidPrices.md) with no omitted edge.

In every case the maximum is at most \(D_k\). From any cardinality-k node follow saturated children as long as possible in the finite decomposition. Their palette widths are unchanged. At the stopping node use the preceding calculation. Thus the width at **every** cardinality-k node is at most \(D_k\), even when the maximum has not yet been bounded.

In fact **every rigid node** of this cardinality has maximum at most \(2D_k\). Otherwise delete its one saturated child edge f from the opened skeleton. A through path remains because deleting e and f cannot disconnect R. Every remaining through path has price at least the old maximum minus \(D_k\), strictly above half the old maximum. By §3 every remaining child has maximum at most B. Apply RigidPrices with this single omitted link. The remaining maximum is at most \(D_k\), a contradiction. This use of the half condition is only after the spread bound.

## 5. At large price only genuine double branches remain

Put \(A=4D_k+10\). At any parallel node with maximum above A every child has at least one price above \(A-D_k>B\), by the width bound. Thus all are saturated, each has the full common spectrum, and each is a series node by reduction and the rigid bound. In such a series child exactly one grandchild is saturated, and the other links are constant. This follows by §4 and the independence of the sum at a series node. Each of the two flanking runs has length at most three, allowing zero for now. The continuing grandchild has maximum at least the incoming maximum minus six, above \(2D_k\), so it is itself parallel.

We must prove that a large parallel node has exactly two branches, and that **both** flanks on each branch have positive length. Count the internal bivalents of that occurrence. If there are at most two, the maximum is at most
\[
                   (12(k-1)^2+2)(k+1)+3 .
\]
Indeed use the argument of [ComponentPrices §2](ComponentPrices.md#2-a-bound-on-the-maximum-with-a-charge-for-every-additional-label) on an actual longest path, without third labels. Every off-path component has at least two contacts by 2-connectivity of the completion. Charge the at most two components with a low internal vertex directly at at most \(k+1\) contacts each, and two possible low path sites separately. Each other component gives the powered link by identifying its contacts at one new site, of strict order. The chord list here includes a direct edge of the two poles if present, since that path is legal. The pendant-tree estimate and the original \(12(k-1)^2\) count apply. This bound is below A.

Thus the node has at least three internal bivalents. Adjoin one fresh site and join it to **exactly** these bivalents. The result is simple and dyadic-free by §1, has strict order below N and retains full degree at all sites except possibly its two terminals. Both terminals have degree at least two in the opening by the parallel split. If either had higher degree there would be at most one bivalent, contrary to the numerical comparison. Thus each terminal has degree exactly two. There are exactly two branches and each uses just one edge at each terminal. If a flank were absent the child parallel bundle on that side would itself use at least two edges at this terminal, leaving no edge for the other branch. This proves the required positivity.

## 6. The two marked trees

Consider a parallel node with maximum above A as root. Generate the two continuing grandchildren of §5 at every visited node above A, stopping a branch at its first maximum at most A. In each branch orient its continuing terminals consistently with the two incoming poles. Both movements have length between one and three. On each side we have an actual subdivided binary tree, with the two sides following the same branch indices. Branch interiors in either tree are separate by the physical network decomposition. At a split, paths to the two continuing grandchildren meet only at the corresponding old terminal, and each continuing pole is different from both old terminals by positivity.

Every subdividing site of either tree is internal to a constant flank, hence a genuine internal bivalent. The paths in these trees are simple actual F paths. Therefore on each tree no two subdivision sites are joined at distance \(2^i-2\) for \(i\ge2\). No claim about independence between the two trees is needed. Each fork has a common set of price decrements \(\mathcal D\) from its own maximum, identical throughout by §2 and of width at most \(D_k\). Some member is not divisible by four. Otherwise all prices are congruent modulo four and clean strands would force a path of length at most three.

At either parallel choice the two alternatives are internally disjoint and their prices sum to an actual simple cycle for **any** pair of choices. Both contain the whole palette. Apply [ForkDepth §2](ForkDepth.md#2-two-sided-movements-through-a-price-palette). The root maximum is below \(10^{18}(A+1)\).

Finally if the original root was a series node above A, it has just one saturated child and loses at most six in reaching it. That child is parallel, unless the rigid bound already puts the root below A. The other cases were settled above. These bounds are less than \(B_k\), completing the induction.

## 7. Limits

The comparison at the fresh site in §5 uses **all** shifted dyadic exclusions and the strict order guard. A network in which the clean sites merely avoid two- and six-step connections need not pass this step or §6. A general many-label exposure must first justify this extra condition, including for paths through other old labels. No step reuses the artificial SPQR marker as a physical edge. The bound is on the terminal maximum, not on the number of sites of a deleted apex. It is compatible with gaps growing much faster than the cardinality.

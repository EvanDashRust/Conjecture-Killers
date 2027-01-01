# A sharp warning about connected interiors

1 January 2027 UTC. An [extremal side](ambient_extremal.md) chosen by ambient vertex boundary may have **only three vertices per connected component**. This failure persists with high vertices independent, minimum degree three, deletion of each edge spoiling the degree condition, 2-connectivity, and exclusion of all nontriangle cycles up to any prescribed fixed length. The construction is a control for proposed local proofs. It cannot be a counterexample to the conjecture.

## 1. The example at an arbitrary fixed test length

Fix a length \(M\ge8\) and \(0<\gamma<1/(2M+1)\). We first construct a simple 3-uniform hypergraph with b labels and m triples such that \(m/b\to\infty\), each label belongs to at least four triples, and its incidence graph has girth greater than \(2M\). Here b may range over a subsequence.

Start with B labels and select triples independently with probability \(B^{-2+1/(2M)}\). The expected number of triples is of order \(B^{1+1/(2M)}\). An incidence cycle of length \(2j\) with \(2\le j\le M\) uses j distinct labels and j distinct triples, each determined by two consecutive labels and one extra choice. Its expected count is at most
\[
                   B^{2j}(B^{-2+1/(2M)})^j\le B^{1/2}.
\]
Thus some realization retains \(\Omega(B^{1+1/(2M)})\) triples after deleting one triple per short incidence cycle. Peel any label of degree at most three together with its triples, losing at most \(3B\) triples. In a remaining component with maximum triple-to-label ratio that ratio diverges. Use that component, with counts b,m. It has b tending to infinity by simplicity.

We can ensure 2-connectivity without sacrificing the ratio. In the connected incidence graph one side consists of degree-three triple nodes. A simpler way to rule out articulations is to choose, among all nonempty induced hypergraphs on subsets of the labels, one maximizing \(m/(b-1)\), breaking ties by minimum b. Only consider b at least three and at least one triple. At this optimum minimum label degree is at least \(m/(b-1)>4\) for large B by removing one label. The incidence graph is connected by the ratio. A label articulation would split it into pieces sharing one label, where the denominators \(b_i-1\) sum to \(b-1\) and the numerators sum to m. One piece has at least the same ratio, impossible. If the removal of one triple node disconnects it into j pieces with disjoint label sets, then \(j\ge2\), all pieces have at least one triple, and the summed denominators are \(b-j\), the summed numerators \(m-1\). Since \(m/(b-1)>1\), a piece has strictly larger ratio, also impossible. Thus the incidence graph is 2-connected.

Replace each triple node by a separate triangle, connecting its three distinct corners to its three labels by single edges. Labels are independent and high. All corners are cubic, so every edge deletion causes a degree loss below three. Deleting one corner keeps the other two adjacent and the rest connected by 2-connectivity of the incidence graph. Deleting a label preserves connectivity as well. A simple cycle leaving one triangle to enter another has a simple incidence cycle as its projection. Indeed at a visited triangle the three exterior edges permit precisely two crossings, and no label can be repeated. Its length is at least three per visited triangle, so is greater than M. In particular this graph passes all forbidden length tests through M, and any subgraph with minimum degree at least two and at most one bivalent already needs order greater than M since a cactus of disjoint triangles with bridges has at least two low sites.

## 2. Making the ambient side small enough

Use a ring of \(q=2^{\lceil\log_2(M+1)\rceil}\) copies, identifying one label in each with one label in its successor. The two labels used in any one copy are distinct members of a common triple. The ring is 2-connected since deleting a shared label leaves a chain and each affected copy is still connected. Edges still have cubic ends. A simple cycle using more than one copy must traverse every copy from one shared label to the other, hence has length greater than M. Each copy has exactly the same stars at its triangle vertices as before.

Let T denote all \(3m\) triangle vertices in the first copy. Then \(|T|\le n/2\) and \(|\partial T|=b\). With \(0<\gamma<1/(2M+1)\) we have \((3m)^{1-\gamma}/b\to\infty\), since \(m/b\gtrsim B^{1/(2M)}\) and \(b\le B\), also after maximizing the ratio. Take \(\lambda=(3m)^{1-\gamma}/b\).

Choose any inclusion-minimal nonempty \(U\subseteq T\) satisfying the ambient test
\[
                     |\partial_G U|\le |U|^{1-\gamma}/\lambda .
\]
It exists because T qualifies. Minimality among subsets of T is inclusion-minimality in G. Every induced component has at most three vertices. In fact it is a union of whole triangles. If exactly one corner of a triangle is selected, removing it loses two exterior corners without adding any new one. For exactly two corners, removing both loses the third and adds none. In either case the rest is nonempty for large \(\lambda\) and the loss of at least one exceeds the drop of the test threshold, at most \(2/\lambda\). Thus these cases contradict minimality.

By connectedness of the host \(u\ge\lambda^{1/(1-\gamma)}\to\infty\), so there are unboundedly many components. Also \(b_U=|\partial U|\to\infty\), since a fixed number of labels can support only a bounded number of distinct triples. Each triangle component has three outside neighbors and fails the weak test on its own. The closed side remains connected by [the selection proof](ambient_extremal.md#1-selection-and-the-internal-inequality).

## 3. The missing global hypothesis

For each triangle choose any two of its three attached labels, and use the four-edge path between them through all three corners. The chosen label pairs are distinct since two triples cannot share a pair. Their graph on b labels has m edges, with \(m>2b\). This forces a subgraph of minimum degree at least three, by peeling. If the original graph avoided **all** dyadic cycles, so would this smaller graph by lifting each edge on one simple cycle using its own private triangle. That would contradict order-minimality. This is exactly where a bounded length test loses information.

In the chosen ring there is even an explicit forbidden length. Take a four-edge route between the two linking labels in each copy, using all corners of their common triple. They form one simple cycle of length \(4q\), beyond M. Thus this is a counterexample to the proposed local selection rule alone. In an actual minimum the [strict shared-incidence inequality](shared_strict.md) excludes such a sparse induced interior at small boundary.

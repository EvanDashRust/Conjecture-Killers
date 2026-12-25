# Moving a spacer between folded pieces

Written comparison at the [one-defect minimum](terminal_comparison.md) N, allowing infinity. Dyadics are powers of two at least four. Prices count physical edges on simple paths.

## Four exact offsets

Let \(F_1,F_2\) be disjoint finite simple dyadic-free graphs with distinct terminals \(a_i,r_i\) of degree at least two and all other vertices of degree at least three. Write \(P_i\) for the simple \(a_i,r_i\) lengths. If
\[
                     |F_1|+|F_2|+1<N,
\]
then **for each** \(t=0,1,2,3\) there is a dyadic in \(P_1+P_2+t\), allowing 2 instead at zero if both terminal edges exist. The powers need not agree.

Use connectors between the two a's and between the two r's of lengths respectively \((0,0),(1,0),(1,1),(2,1)\), with zero identifying the indicated vertices. If both terminal edges exist at zero, take their sum 2 directly. Otherwise the graph is simple. Even one identification only joins neighborhoods of disjoint graphs and the other connector has distinct ends. At most one new vertex is bivalent. The old terminal degrees rise to at least three, all other degrees stay unchanged. A forced dyadic must use both pieces since the identifications are injective on each and a cycle wholly in either is excluded. The only crossings are the two connectors, each used once. Each offset requires only that its own comparison has order below N. Putting all three edges on one side would leave two new bivalents.

For \(k\ge3\) disjoint poles the same construction gives a dyadic in \(\sum P_i+t\) for every \(0\le t\le k+1\) if \(\sum |F_i|+1<N\). Arrange the poles cyclically, joining \(r_i\) to \(a_{i+1}\) with price zero or one, or at the last total use one price two and all others one. Even when all connectors identify their ends these joints are distinct and no two poles share more than one joint. Any cycle using more than one pole goes once around the ring.

## The next offset costs a single-pole alternative

If \(|F_1|+|F_2|+2<N\) then at least one of
\[
           P_1+P_2+4,\qquad P_1+3,\qquad P_2+3
\]
contains a dyadic. Put length two on each side and join the two new interior sites by an edge. The graph has minimum degree at least three. A dyadic avoiding that edge gives the first alternative. One using it completes its path through just one pole.

## Physical reading for private records

Take a family as in [parallel labels](parallel_labels.md) in dyadic-free X of order at most N. Use the three distinct sockets and degree conclusion there, or assume these directly. For a record with one edge to \(x_i\) put \(e_i=1\), remove that edge and the leaf, and let \(a_i\) be its inward end. With two inward edges put \(e_i=0\) and retain \(a_i=x_i\) with both edges. Write \(B_i\) for this trimmed graph before adding any label. Put the two label edges back but replace their two ends outside \(B_i\) by a single new \(r_i\). This is \(F_i\). The inward ends are distinct. The fold hypothesis excludes internal dyadics, and its degrees meet the pole test. Each price in \(P_i\) measures a path **from the spare**, excluding the optional lead. Every such path unfolds to an arm to an actual label, determined by its last edge. Restoring the lead gives the price at \(x_i\).

Suppose an exterior path of length l between \(x_i,x_j\) has interior disjoint from both supports and all labels. If
\[
                      l+e_i+e_j\le3,
\]
the offset theorem at the displayed total yields a physical power path between two **distinct** labels. Concatenate the two arms with that exterior path. They visit no other labels, and disjointness gives a simple path unless the labels agree. Agreement gives a physical simple dyadic, impossible. The comparison needs only \(|B_i|+|B_j|+3<N\), automatic when X has at least four other vertices. Neither equality of label sets nor comparable spectra is required.

For a disjoint collection of pairs with mutually disjoint exterior paths avoiding all other supports and labels, at any one resulting price D the corresponding edges on the label set form a simple dyadic-free graph. Two equal unordered pairs at that price would close a simple \(2D\)-cycle. A simple logical dyadic would lift to a simple dyadic of D times its length. This gives a linear bound per price by hereditary sparsity. A logarithmic loss is possible if one merely sums over prices.

At total four, with one further site of order slack, either the same power projection is available or a spare-to-label price \(D-3\) occurs on one side. This last arm need not end at a prescribed label.

## A comparison keeping the two actual labels

Take three records i,j,k with common label pair y,z. Keep all three \(B\)'s with their two actual label edges per piece, with no other edges added at y,z. Suppose this graph has order below N. It is physical and both labels have degree three. The only possible bivalents are the three spares. Joining \(a_i,a_j\) by an edge leaves at most \(a_k\) bivalent. A forced dyadic gives a path of length \(D-1\) between these spares in the retained graph. It goes via one common label, or via both and a passage through **k**, because a simple path cannot revisit a label. In particular no physical exterior edge \(a_i a_j\) can exist. This is stronger about the labels than folding at total one. It does not supply the same conclusion at total three.

All arguments are written, with no new Lean check. The four-offset comparison concerns ordinary two-poles. It does **not** give offset four unconditionally for the p,q turn of a three-socket piece.

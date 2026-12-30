# Simple-cycle subspaces with no dyadic in the entire subspace

30 December 2026 UTC. Written construction and a limitation on a polynomial separator strategy. A nonzero binary subspace of the cycle space can have **every nonzero word a single simple circuit** and have no dyadic weight, even if it uses every edge of a 3-connected cubic graph. The dimension can grow as the square root of the graph order, even at arbitrarily high prescribed girth. These are statements on selected words in a graph. They do not exclude dyadics among the other cycle-space words.

## 1. The separator question

For a finite simple graph G use binary coordinates on its cycle space V. Define \(\sigma(G)\) as the least degree of a binary polynomial on those coordinates that is zero at zero and one on every simple cycle. Equivalently, add one to seek a function that is one at zero and zero on every simple cycle. Values on the other nonzero words are unrestricted. Multilinear reduction is understood. This degree does not depend on the cycle basis, by linear substitution in either direction.

For any subspace W in which every nonzero word is a simple cycle,
\[
                              \sigma(G)\ge\dim W.                 \tag{1}
\]
Indeed the restriction must equal \(1+\prod_i(1+x_i)\) in independent coordinates on W, a function of full binary degree. Equivalently its sum over W is one, while every monomial below full degree sums to zero.

For context, let p be a power of two. On a subcubic graph with circumference below \(3p\), if there are no dyadic cycles, \(\sigma(G)\le p-1\). Use one plus the [weight-divisibility polynomial](dyadic_support.md#the-parity-and-the-count) in the edge bits. This is one on each simple cycle since the only positive multiples of p below \(3p\) are powers. One may use the physical circumference here since values on disconnected even supports were not prescribed. Thus any proof of \(\sigma(G)\ge p\) at that scale would suffice. The construction below shows why a large circuit subspace, considered on its own, can still miss every power of two. The [even-support theorem](dyadic_support.md) uses more dimension than is available in our selected subspaces.

## 2. A two-wire construction

Fix \(r\ge2\). Use independent binary variables \(x_1,\ldots,x_r\). Draw two wire positions \(a_i,c_i\) for each i, both carrying bit \(x_i\). At the bottom and separately at the top pair the two positions of each index by a cap edge. Between top and bottom allow a sequence of gates, each coupling positions of two different indices. They have no effect on any other position.

A gate coupling a position of index i to one of index j has two distinct trivalent sites u,v. At u attach the input of i and the output of j, at v the input of j and the output of i. Join u to v by one edge. A continuing wire is an edge from its last gate to its next gate. At either boundary, connect the corresponding first or last gates by the cap. In the special case that one position of i meets no gate, the two caps and that empty position are represented by a single edge from the final gate to the initial gate on the other position. Both positions together will meet at least one gate.

Label a continuing edge or a cap by its index bit. Label the joining edge within the gate by \(x_i+x_j\). Each edge is a nonzero linear form. At an assignment take exactly the edges of value one. This is an even set. For a gate with one active index, the entering path goes via the joining edge to the output of its own position. With both active it switches positions, with two disjoint passages using u and v separately. Neither active gives an empty gate. Hence the gate acts on the active positions by a transposition precisely when both are active. In particular there is no extra closed component inside any sequence of gates.

### Joining the active indices

For \(j=2,\ldots,r\), in increasing order, do the following stage.

1. In decreasing order \(i=j-1,\ldots,1\) couple \(a_i,c_j\).
2. In increasing order \(i=1,\ldots,j-1\) couple \(a_i,a_j\).

For each nonempty assignment this joins all active indices into one circuit. To prove it use the top caps provisionally after each stage. The inactive j case needs no change. If j is active let P be the permutation on active positions from coupling \(a_i,c_j\) for increasing i. Let T interchange \(a_j,c_j\). The first half is \(P^{-1}\) and the second \(TPT\), composing rightmost first. Thus the stage acts as
\[
                              T(PTP^{-1}).
\]
With no earlier active index it is the identity. Otherwise \(P(c_j)\) is one of the earlier active positions and \(P(a_j)=a_j\). So the right transposition exchanges one end of the new pair with one end on the old single circuit. At the top caps this joins the two circuits into one. The remaining T preserves the cap pairing. Inducting on j gives the assertion, including a lone active index.

The construction gives an injective linear map into even sets, since each nonempty assignment is present on its active wires. Let W be its image. All its nonzero words are single circuits. The model can first be regarded as a multigraph, as the following argument ensures simplicity.

### Connectivity follows from the labels

In this construction and its buffered version below, every site has three incident labels spanning a two-dimensional space. Given any two sites there exists an assignment active at both, since two proper linear subspaces cannot cover a binary vector space. The single-circuit property then gives connectivity. A bridge would carry the zero label. On a two-edge cut the two labels must be equal by parity on every assignment. Restrict to the kernel of this common label. The active condition at each site is still the complement of a proper subspace. Take one site in either shore and activate both simultaneously in this restriction, contradicting the single circuit.

The graphs have at least four vertices. A loop or multiple edge in a connected cubic multigraph of this order gives a cut of size at most two around its incident site or sites. Thus the graphs are simple. They are also 3-connected. A cutvertex would have to send at least three edges to each component. At a separating pair the only possibility is exactly three edges to each of two sides, with no edge between the separating sites. Moving one of the two sites to the side where it sends at least two edges gives a cut of size at most two.

### Sizes

There are \(r(r-1)\) gates, so \(2r(r-1)\) vertices. On an assignment with h active bits, a gate contributes both of its sites if either of its indices is active. There are two gates per pair of indices. The resulting simple cycle has length
\[
                       4\left(\binom r2-\binom{r-h}2\right)
                                   =2h(2r-h-1).                   \tag{2}
\]
For \(r\ge4\) the last two factors h and \(2r-h-1\) have opposite parity and the latter is at least three. A power requires \(h=1\) and \(r-1\) a power. Thus for every even \(r\ge4\), W has no power-sized word. That parity restriction on r is just a convenient sufficient choice.

This construction does not supply high girth by itself. In a stage the consecutive appearances of the two earliest wires can be very close in the physical graph. We next separate them while retaining nonzero labels at every edge.

## 3. Full support, large prescribed girth and no tested dyadic

For every fixed integer \(g\ge4\) and arbitrarily large r we obtain a 3-connected simple cubic graph on \(O_g(r^2)\) vertices of girth at least g. Every edge still occurs in W, and **all** nonzero words are single cycles of lengths divisible by six.

Use the stage prescription of §2 but replace each specified gate by three consecutive copies, called events, before inserting any buffers. A transposition cubed is unchanged, including on a restriction of the active positions. We add extra sequences of gates that act as the identity on every assignment. First prepare a graph in which each event, and later each extra gate, is contracted to a single four-valent vertex by contracting just its joining edge. A wire runs straight through such a site in the corresponding position. This graph is used only for the girth test.

Set
\[
                   C_g=6\sum_{j=0}^{g-1}4^j,\qquad
                   b>6C_g+10\ \text{even},\qquad r\in b\mathbb N .
\]
Partition the \(a_i\) into fixed bundles of b positions, and separately do the same for the \(c_i\). Thus no bundle repeats an index. In each bundle, list all events touching it in the original order, listing an event touching two of its positions just once. Include a bottom and top boundary in each list. Between every consecutive pair of items of each list put one strip. At an event only the two specified positions meet, the others of any touched bundle simply continue through to their next strip. A strip in an untouched bundle can be run all at once. More generally the gates of a strip can be run immediately before its last item, since no intervening event uses its positions.

A strip has b parallel wires through \(tM\) successive layers, with \(t=2g+2\) and \(M=3b!\). At each layer put a degree-two site on each wire. A matching of all b positions at that layer will identify each matched pair of sites into a four-valent site, representing one gate. Use the **same** choices in every one of the M consecutive periods of t layers within this strip. Different strips can use different matchings. The action of a period on any active subset is a permutation of at most b symbols. Its M-th power is the identity. Thus the buffers will preserve the one-circuit property. The total number of strips is at most twice the number of events plus the number of bundles.

### Filling the layers

Before the identifications the graph has girth at least g. Indeed each path through a whole strip from one end to the other requires at least \(tM-1\) wire edges. At the boundaries alone one has just single event vertices, straight connections and cap pairs, with no circuit. To use these observations also during construction, notice two facts for an arbitrary strip, even when arbitrary identifications within layers have already been made.

* There is no short exterior connection between its two ends. The two end items are distinct events or distinct boundaries. If the strips' interiors are removed, circuits cannot travel between different items at all. Thus to get from one end to the other while avoiding this strip requires traversing some **other** whole strip. A formal way to see this is to group all wire contacts of a single event as one item and all bottom contacts as one item and all top contacts as one item. Straight continuations and caps stay at an item, and all inter-item motion uses whole strips. A partial entry and return at the same end of a strip does not change items.
* Different copies of a fixed layer in the period are at distance at least g. Inside the strip each step changes the layer by at most one. Going out and coming back at the same end requires reaching there from the farther copy. Going between opposite ends externally is covered by the preceding observation. For a fixed layer of the period, all its copies except possibly the first and last have identical neighborhoods through distance \(g-1\), by translation within the strip whenever the partial matchings are periodic. Indeed each of these copies lies at least t layers from either boundary. Thus at most three contexts need to be tested for this layer.

Process one strip and one layer of its period at a time, applying each partial matching of this layer simultaneously to all its M copies. Assume the current graph has girth at least g, counting loops and pairs of parallel edges as lengths one and two. For a specified position at most \(C_g\) position names have distance less than g from it in **any** copy. In each of three contexts use the maximum degree four ball bound and count at most two names per current layer site.

Choose a largest partial matching of these b positions whose identifications retain girth at least g. At most \(C_g+1\) positions remain unmatched. Otherwise two free positions far apart in every copy could be identified. A new short cycle could only meet one copy of the layer, and lifting it there gives an old short cycle or a short path between the identified sites.

If i,j are still free, more than \(2C_g\) pairs have been used. Choose one pair a,b′ whose common site in every copy is far from both i and j. Undo this pair in all copies. The sites a and b′ are now also far from one another. A shorter path between them would have been a closed trail of distinct edges after the earlier identification, contradicting girth. Undoing an identification cannot decrease any distance to another position. Now pair i with a and j with b′. Again a new short cycle could meet just one copy of the layer. If it switches between the two original positions at only one new site, it would give a short path between a far pair. If it switches at both, it would give short paths between i,j and a,b′ respectively, or between i,b′ and j,a respectively. Both possibilities include a forbidden path. Thus the matching can be increased. This proves that the layer can always be completed, since b is even.

After filling every layer expand each four-valent gate as in §2. A physical cycle must use a wire edge, since the joining edges are a matching. After contraction its wire edges give a nonempty closed trail of distinct edges. Thus its length is at least g. The argument of §2 gives 3-connectivity. For the chosen words each event triple contributes a multiple of six sites, and each strip contributes a multiple of six since the M identical periods count the same number of active gates. This proves the assertion, including the order bound since \(b,t,M\) are fixed at fixed g.

## 4. Robustness under deletion

After removing a set of s physical vertices and e further edges from either construction, the remaining graph has a simple-cycle subspace of dimension at least \(r-2s-e\). Set all incident labels at removed sites to zero and impose the e additional equations. Only two linear conditions per site are needed. Every surviving nonzero assignment still gives its original entire cycle. In the high-girth version no nonempty word of this new subspace has dyadic length.

The [finite controls](check_cycle_subspaces.py) and [receipt](check_cycle_subspaces.txt) test the routing, sizes and separator implications. The large prescribed-girth assertion is a written existence argument, with no claim that the very large buffers were needed for the finite controls.

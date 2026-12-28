# Vanishing density of wide links at arbitrary degree

Use the graph assumptions of [wide exterior](wide_exterior.md#a-sparse-damage-version). In this note $G$ is 2-connected, has $n$ sites and $m$ links, with $z$ marked sites. Its unit graph $L$ may be disconnected. Each light component is dyadic-free of order below the one-defect minimum $N$, and the positive price intervals on the links have excess at least one over doubling and satisfy the independent circuit test. Marks cover all bivalents and both shores of each cut of size at most two separating link ends.

**Claim.** Along every sequence with $z=o(n)$ and minimum width $W\to\infty$,
\[
                                  m=o(n).
\]
No degree bound is assumed. Equivalently for every $\epsilon>0$ there are a positive damage tolerance and a finite width threshold excluding $m\ge\epsilon n$ in this class. The order $n$ counts all sites of the unit graph after the selected slots have been represented by single links. For the choice of every nonbare slot, this is the logical order.

We use the short-cycle partition and projection lemmas of [the bounded-degree argument](activation_components.md). The point of this extension is to handle arbitrarily many contacts at sites of unbounded degree. The constants denoted fixed below may depend on a chosen error tolerance and on a fixed degree cutoff. They never depend on the length of the sequence.

## Controlling the high sites

Suppose $m\ge\epsilon n$ along such a sequence. By the two-mark exclusion of [wide exterior](wide_exterior.md), we may pass to $n\to\infty$. Indeed if orders stayed bounded on a subsequence, eventually $z=0$ there and the turn lengths are bounded. Take $0<\alpha<\epsilon/100000$ also smaller than $1/10$.

The links form a forest, since any circuit of just links has upper price at least twice its lower. The unit graph is 2-degenerate by the order comparison, since a subgraph of minimum degree three would already violate $N$. Thus $G$ has at most $3n$ edges, and the same bound with the local order holds on each induced subgraph.

After passage to a subsequence we have a set $X$ of $o(n)$ sites, called hubs, and can delete at most $\alpha n$ edges so that there are no edges between hubs and every other site has degree at most a fixed $D\ge3$. Indeed pass to limits of the fractions of total degree divided by $n$ at each exact degree. Their sum is at most six. Choose $D$ such that the sum of the limiting terms above $D$ is less than $\alpha/4$, and choose a slowly diverging cutoff $D_n$ so degrees strictly between $D$ and $D_n$ inclusive at the upper end contribute at most $\alpha n/2$ in total. Delete all edges incident to these intermediate sites. Take $X$ to consist of sites above $D_n$, and delete the at most $3|X|$ edges inside $X$.

Add the endpoints of every paid deletion to the initial marks. A subgraph used in the proof may mark further sites. Whenever every omitted incidence at a retained vertex is marked there, the degree and cut hypotheses transfer. A shore without marks keeps its original cut if it separates link ends in the retained subgraph. The unit components are subgraphs of the original ones. Thus any such subgraph with a fixed bound on **all simple unit path lengths** has at most $1192$ times its number of marks in links for all sufficiently late inputs, by applying [wide exterior](wide_exterior.md) componentwise.

## Three elementary path tests

**Bounded paths through links.** Suppose each edge of a simple graph on a set of sites is represented by a path in $G$ of at most a fixed $M$ edges, containing a link. All interiors are disjoint and outside that set. The simple graph has at most $K$ edges per vertex for a fixed absolute $K$. Indeed lift a balanced four-clique subdivision as in [wide exterior](wide_exterior.md). If each branch has $p$ paths it has at least $p$ links and at most $pM$ edges. Each triangle has at most $3pM$ unit edges, so by the circuit test each branch has lower price at least $pW-3pM$, and signed cost at most $pM$. For $W\ge5M$ the [seven-interval contradiction](disjoint_rails_loss.md#seven-intervals) applies. The same bound holds if some endpoint sites instead represent disjoint connected sets of bounded internal radius. Use the paths only between sets with open interiors off all sets, and inside each set use a tree for two or three contacts. This increases $M$ by a fixed amount in the argument.

**Four paths to one hub.** Let four simple paths, each using a link and of at most $M$ edges, start at one hub $c$, end at four distinct sites $v_i$ and share just $c$. Suppose there are unit paths for pairs $12,34,13,24$ of lengths $d_{ij}\le T$, with open interiors off the four paths and with no occurrence of $c$. Different unit paths need not coexist. It suffices that each avoids the two spoke paths it closes, apart from the specified contacts. Write $P_i$ for the lower price of the path to $v_i$. On the pair circuit with lower power $D_{ij}$ the price test gives
\[
                (d_{ij}-2M)/2<D_{ij}-P_i-P_j<d_{ij}.                            \tag{1}
\]
Indeed the lower end exceeds $D_{ij}$ and the upper end is at least $2P_i+2P_j-2M+d_{ij}$ and below $2D_{ij}$. The four powers are multiples of a common power at least $W+2$. By cancellation of the $P_i$, for fixed $M,T$ and $W$ sufficiently large this implies
\[
                          D_{12}+D_{34}=D_{13}+D_{24}.
\]
In particular the following pattern is impossible, for any fixed $a$:
\[
                 d_{12},d_{34}\le a,\qquad
                 d_{13},d_{24}>2a+2M.                                          \tag{2}
\]
Here the right two residuals in (1) have strictly larger sum than the left two.

**Terminal paths in one cell.** Consider a connected subgraph on at most $H$ nonhub sites, which we call a cell. Its external labels consist of hub incidences and possibly one distinguished site $v$ in the cell. Represent each hub incidence by a separate leaf carrying its hub label. The site $v$, when present, has a separate special label there. A simple tree path between different labels gives an actual simple path, since other hub leaves cannot occur internally. If some simple path between different labels uses a link, then a path from any prescribed label to a different label can be made to use a link. Take a spanning tree of the cell with the leaves containing the given path. Deleting one of its links separates its two labels. From any prescribed occurrence, choose a label on the other side different from it if one exists. If not, the other side has only that label, so start with an occurrence there and end at one of the different labels on the first side. In particular, if $v$ is present, such a path can be taken from $v$ to a hub.

## Small cells and large inactive components

Work just on the graph outside $X$, retaining the edges to $X$ separately. Apply the construction through the many-contact count of [the bounded-degree proof](activation_components.md) with degree $D$ and error $\alpha$. This step uses only the circuit test, with no 2-connectivity or mark hypothesis. The cuts made there delete at most $3\alpha n$ edges in total. Together with the first deletion, the current marks have size at most
\[
                            z+8\alpha n .
\]
We recall the features needed here.

* The nonhub sites are partitioned into connected cells of order at most a fixed $H$. The retained edges outside the cells and away from hubs are unit edges in disjoint connected large components, each of order at least $S$. These are the large components of the inactive graph in that proof.
* A cell contact means any one of its vertices in these large components. The number of cells with at least two distinct contacts is at most $\alpha n/(DH)$. Thus all their links together, including those to hubs, number at most $\alpha n$.
* The choice of $S$ can be made arbitrarily large as a function of $D,\alpha,H$ and the previously fixed short-cycle threshold. It is fixed **after** $H$ at each candidate pair of parameters and **before** the larger gap threshold. Only finitely many choices are involved, so all bounds requiring sufficiently large $W$ can be imposed for all of them.

We now count cells with just one contact $v$ that have a path from $v$ to a hub through a link. Choose one such path per cell. Its length is at most $M=H+1$. Its interior stays off all hubs and large components, and the selected paths are disjoint except for possible common hubs.

Fix $\eta=\alpha/(2DHK)$ with $K\ge1$ from the bounded-path test. Partition each large component into disjoint connected sets of order between $R$ and $(D+2)R$, for a sufficiently large **fixed** $R$ chosen below, requiring $S\ge R$. For instance, root a spanning tree and successively take a deepest subtree of current order at least $R$. Its children each have smaller subtrees, so its order is at most $1+D(R-1)$. Attach a final nonempty remainder of fewer than $R$ sites to an adjacent set. Keep one tree on each set.

Use these sets and the hubs as vertices of a bipartite graph. The number of distinct adjacent pairs realized by our selected paths is at most $K(|X|+n/R)$, since we may keep one representative per pair and apply the bounded-path test.

A pair has at most $\eta R$ representatives for sufficiently large fixed $R$. Indeed, the targets in the corresponding set are distinct. Put $a=\lceil8(D+2)/\eta\rceil$. A family pairwise farther than $a$ in the chosen tree has cardinality at most $2(D+2)R/a$ when $R>a$, by the disjoint balls of radius $\lfloor a/2\rfloor$. Thus more than $\eta R$ targets give a pair at distance at most $a$. Discard both balls of radius $2a+2M$ about that pair. These balls have bounded size depending on $D,a,M$ alone, so for large enough $R$ a second such pair remains. The four paths and the unit connectors in the tree give the forbidden pattern (2), with $T=(D+2)R$. This proves the multiplicity claim in the stated order of parameters.

Thus the links in all these cells, including incident links to hubs, number at most
\[
                       DH\,\eta R K (|X|+n/R)
                         \le\alpha n/2+o(n).
\]

## Pieces attached at one site

We next dispose of cells in the following cases.

1. There is one contact $v$ and no path from $v$ to a hub through a link.
2. There is no contact and at most one distinct hub label.
3. There is no contact, there are several hub labels, and no path between distinct labels uses a link.

For case 2 with no hub, apply the damaged width theorem directly to the cell. With one hub include it and mark it as well. A cell with a link using this extra mark has a current mark within the nonhub cell. Otherwise it would be attached in $G$ at just the hub, contrary to 2-connectivity, since $n>H+1$.

In cases 1 and 3 let $T$ consist of all sites in the cell having hub incidences and also $v$ when present. No edge to a hub can be a link in these cases, since it could be used on a path to the other label. No path in the cell between two distinct sites of $T$ uses a link. To verify the latter, a path involving a distinguished site $v$ would immediately work by extending at the other end. For a path with two hub labels one can extend at both ends, initially with the labels possibly identical. If a link occurs, take a spanning tree including that path and attach all the labelled leaves. On deleting that link each side has a label. There are at least two distinct labels in total, so a distinct pair across the two sides exists. The terminal-path test then applies.

Keep the chain of blocks spanning $T$, meaning the union of all block chains between its sites, including every vertex of the blocks used. For $|T|=1$ keep just that site. Every edge of the kept blocks belongs to a path between distinct sites of $T$, since a path between two different entries in a 2-connected block can use any prescribed edge. Thus links can occur only in the parts hanging from this union at one site each. Group the parts by attachment, include that site and mark it. A part with a link has a current mark off the attachment, else removing the attachment disconnects $G$ since all retained exterior incidences are at sites of $T$ and there are sites outside the cell.

All these tests are on graphs with bounded light paths. The added mark in each test is paid by a current mark in a disjoint interior, and current marks at shared attachment sites need not be counted separately from the attachment itself. Hence the number of links from all three cases is at most $2384(z+8\alpha n)$.

## Grouping cells attached only to hubs

The remaining cells have no contact and each admits a path using a link between distinct hub labels. In each such cell take a spanning tree with its labelled leaves including this path and split it at one link on that path. Write $A,B$ for the two sets of labels on opposite sides. They need not be disjoint. Every pair of different labels across the split has a path through the chosen link of length at most $M=H+1$, with interior in this cell and off all hubs.

On $X$ put all these distinct cross pairs as edges of a simple graph. Its degeneracy is bounded by a fixed $k$. In fact choose one realizing cell per pair. A cell realizes at most $(DH)^2$ different pairs. Partition the edges into that many classes so no cell is used twice in one class. In each class, and on each induced subgraph of it, the bounded-path test applies with singleton hub sites. Therefore every subgraph of the union has at most $K(DH)^2$ edges per vertex. Order the hubs with at most $k=\lceil2K(DH)^2\rceil$ later neighbors for each, by successive minimum degree removal. Write $O(x)$ for the later neighbors.

In each cell name the two sides so that the earliest label $y$ belongs to $A$. Put $c=\min B$ in the order and group the cells according to the pair of sets
\[
                              (B,S),\qquad S=B\cup\{x\in A:x\ge c\}.
\]
Then $B\subseteq\{y\}\cup O(y)$ and $S\subseteq B\cup O(c)$. Hence the number of groups, and the sum of their $|S|$, are $O_{D,H}(|X|)$. Within a group call the labels outside $S$ ordinary. Every ordinary label $x$ has $B\subseteq O(x)$, so it occurs as ordinary in only $O_{D,H}(1)$ different groups. This follows by counting the choices of $B$, then $c$ is determined and the extra part of $S$ is a subset of $O(c)$. Every occurrence of $x$ offers a path to the common hub $c$ through the chosen link. The total count of all hub labels **per group**, with repetitions across groups, is therefore $o(n)$.

In each group take the graph on its cells and its hub labels with all their incidences from these cells. Mark its hubs. Put $T_0=16(H+2)$. Omit the group incidences of any ordinary label appearing in fewer than $T_0+6$ different cells, marking the inside endpoints as well. The total number of further omitted edges and new marks is $o(n)$ because a single cell has at most $DH$ such incidences. A surviving ordinary label still offers paths to $c$ in at least $T_0+6$ cells. Each such tree path uses only its two hub endpoints, so omitting the incidences of other ordinary labels does not affect it.

There is no simple unit path of length $T_0$ in the group avoiding $S$. On such a path, between consecutive ordinary labels all intervening sites belong to one cell. Initial and final portions off the labels have length at most $H$, and consecutive labels are at distance at most $H+1$ along the path. The first two and last two labels are therefore distinct, each close pair has distance at most $a=H+1$, and the pairs are separated by more than $2a+2M$. Choose their four paths to $c$ in different cells avoiding the at most $T_0+1$ cells visited by the unit path. This realizes (2), with $T=T_0$. Since $|S|\le 2k+1$, every simple unit path of the group has bounded length, by splitting at its visits to $S$.

The [damaged width theorem](wide_exterior.md#a-sparse-damage-version) applies in each group. Its hypotheses hold because all hubs are marked, and all omitted incidences off the hubs have been marked. Each nonhub site occurs in just one of these groups. Their total number of links, including the $o(n)$ last omissions, is therefore at most $1192(z+8\alpha n)+o(n)$.

## Sum

The first and the three bounded-degree deletions cost at most $4\alpha n$ edges. The many-contact and paired-contact estimates cost at most $2\alpha n+o(n)$ links together. With the two marked estimates, we obtain
\[
                       m\le6\alpha n+3576(z+8\alpha n)+o(n),
\]
contrary to the choice of $\alpha$. All constants from the gap selections have only finitely many candidate values for a fixed $D,\alpha$. The $o(n)$ terms involving $|X|$ therefore remain valid when the actual gap choices vary with the input.

The proof gives a density statement for one common lower width threshold. It does not claim a simultaneous estimate of total widths over many scales or a bound on prices outside the supplied intervals.

# Additive offsets against arbitrary physical components

The light part need not be connected in this result. The signs of the link offsets are unrestricted. The argument uses global conservativity on simple circuits even when a circuit visits one light component repeatedly. Its other circuit inequality is needed only on lifts visiting each light component at most once.

## Statement

Let $G$ be a finite simple 2-connected graph, $F$ a nonempty set of $m$ edges called links, $L=G-F$ retaining all vertices. All edges of $L$ have unit length. Assume the following.

* $L$ is dyadic-free, and each of its components has order strictly below the [one-defect minimum](terminal_comparison.md) $N$.
* There are distinct sites $s,t$ in $G$ with every other degree at least three. In a set $A$ of anchors include $s,t$ and all ends of links. Every cut of $G+st$ separating anchors has size at least three. Here $st$ is one formal extra edge used only for this cut condition.

Contract the components of $L$ to form the multigraph $Q$ on the links, allowing loops and parallel edges. In $Q$ a simple circuit can be a single loop or two parallel edges. A simple circuit $D$ of $Q$ has a **longest lift** obtained by joining its two incident link ends in each visited component by a longest simple path there, trivial for coincident ends. Write $b(D)$ for the total number of unit edges used. This is a simple circuit in $G$, because components are visited just once. In particular a loop has distinct ends before contraction. For a parallel pair, both local paths cannot be trivial by simplicity of $G$.

For $m\ge2$ there do not exist real numbers $r_e$, one for each link, satisfying both
\[
       \sum_{e\in C\cap F}r_e\le |E(C)\cap E(L)|\quad
                           \text{for every simple circuit }C\text{ of }G,       \tag{1}
\]
\[
       2\sum_{e\in D}r_e\ \ge\ b(D)+|E(D)|+1\quad
                           \text{for every simple circuit }D\text{ of }Q.       \tag{2}
\]

For the price application, suppose each link offers $[\ell_e,u_e]$ with $u_e\ge2\ell_e+1$. If the power immediately below the occupied band of each simple circuit with links equals $\sum_{e\in C\cap F}(\ell_e+r_e)$, the lower-end test gives (1) with room to spare, and the upper-end test on a longest lift gives (2). The statement itself requires no common formula for the powers beyond these two inequalities.

The hypotheses hold for the partially expanded opened rigid atom of [the connected proof](connected_exterior.md), with actual physical slots on all edges outside $F$. Every anchor cut after adding the marker contains at least three edges, since the three or more crossing edges of the restored 3-connected skeleton have edge-disjoint realizations. The strict order comparison is on the physical light components. The graph $G$ serves to hold the links and need not be dyadic-free as an unweighted graph.

## Two comparisons on the same sum

Write $R=\sum_{e\in F}r_e$. Give a link signed cost $-r_e$ and a unit edge cost one. Put $P=\{e\in F:r_e>0\}$ and let $T$ be the odd-degree sites of $P$. In the **absolute** cost metric, $P$ is a minimum $T$-join. Indeed, taking symmetric difference with any other $T$-join gives an even graph. The change in absolute cost is its signed cost, nonnegative by decomposition into simple circuits and (1).

Use the standard [Edmonds–Johnson $T$-join theorem](https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf) and [Theorem 2.19, LP (2.9)](https://www.dm.uni-bonn.de/tspbook/book.pdf#page=45), by linear programming duality, in the cut-dual form also used in [Pass 338](https://github.com/EvanDashRust/Conjecture-Killers/blob/4115922d172a993e2fbf9b9953394cb719b55f2a/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-338.md). There are nonnegative weights $\lambda_S$ on $T$-odd cuts, with edge loads at most the absolute costs, whose sum is $\sum_{e\in P}r_e$. Every positive cut crosses exactly one edge of $P$, by summing the load inequalities on $P$ and using oddness. Subtracting the absolute costs of $F\setminus P$ therefore gives
\[
 R\le\sum_S\lambda_S(1-|\partial S\cap(F\setminus P)|)
    \le\sum_{S:\,|\partial S\cap F|=1}\lambda_S=:\Lambda.                       \tag{3}
\]
Retain only those last cuts. No nonnegativity assumption on the $r_e$ has entered.

Independently, take a uniformly random even edge set of $Q$ and decompose it into edge-disjoint simple circuits by any fixed rule. Every link lies on a circuit since $G$ is 2-connected, so has probability $1/2$ of inclusion, by toggling one such circuit in $Q$. Give each circuit $D$ weight $x_D$ equal to **twice** its expected number of occurrences. Each link then has load one. Define
\[
                     B=\sum_D x_D b(D).
\]
By (2),
\[
                      2R\ge B+m+\sum_D x_D>B+m.                                 \tag{4}
\]
We will show $2\Lambda\le B+m$, a contradiction.

## Loads in the light blocks

Use the ordinary block decomposition in each component $H$ of $L$. Count a bridge as a block of one edge. Every simple path of a turn in $H$ traverses its own unique chain of blocks. Inside those blocks all path choices are independent. Hence $B$ is a sum of contributions from the traversed blocks, using the longest path between the two respective sites in each. Singleton components contribute zero.

In a nonbridge block $K$, removal of its edges separates $H$ into branches $H_i$, one at each site $i$ of $K$, possibly just that site. The **exits** of $K$ are the sites whose branches contain a link end. Every nontrivial branch contains a link end, else deleting its root disconnects $G$. At least two exits are present, since a sole exit would separate $K$ from all links in $G$. Here and below a link within $H$ still gives two occurrences of link ends.

For each unordered pair of distinct exits $i,j$ let $\pi_{ij}$ be the total weight $x_D$ of circuits whose turn in $H$ joins $H_i$ and $H_j$. Write $w_i=\sum_{j\ne i}\pi_{ij}$. Then
\[
                                    w_i\ge1.                                      \tag{5}
\]
Indeed, from $H_i$ to $H-H_i$ there is a path with its interior outside $H$ and using links. To see this, delete $i$. If $H_i-\{i\}$ is nonempty, connectivity to $K-i$ provides an excursion from $H_i$ into its complement, by taking consecutive visits to $H$ on opposite sides. If $H_i=\{i\}$, start with a link at $i$ and return to $K-i$ avoiding $i$. A link directly across already suffices. Projecting such an excursion and erasing repetitions off the vertex for $H$ gives a simple circuit of $Q$ through exactly one link incidence from $H_i$ at $H$. Thus parity of the number of selected incidences there is a nonzero binary linear functional on the even edge sets. It is odd half the time. When odd, every decomposition uses at least one turn crossing this partition, proving (5). The same reasoning for either side of a light bridge uses connectivity of $G$ after deleting that bridge. It shows that every light bridge contributes at least one to $B$.

For each nonbridge block $K$, let $\Lambda_K$ count the retained cut mass separating at least two exits of $K$. A cut may count for several blocks. For exits $i,j$ put $d_{ij},b_{ij}$ equal to the minimum and maximum simple path lengths in $K$, with zeros on the diagonal. The loads on every unit edge are at most one, so
\[
 d_{ij}\ge \sum_{S\text{ separating }i,j}\lambda_S .
\]
If there are at least three exits, then
\[
                      B_K:=\sum_{i<j}\pi_{ij}b_{ij}\ \ge\ 2\Lambda_K .           \tag{6}
\]
In fact a simple $i,j$ path through any given exit $z$ exists by 2-connectivity, so $b_{ij}\ge d_{iz}+d_{zj}$. Put $p=\sum_i w_i$. For each pair average over $z$ with probabilities
\[
            \frac{w_z-\mathbf1_{z=i}-\mathbf1_{z=j}}{p-2}.
\]
These are nonnegative by (5). Consider a cut splitting the exits, with total $w$-mass $a$ on its lighter side and $p-a$ on the other, and let $c$ be the $\pi$-mass crossing the cut. Its coefficient in this lower bound on $B_K$ is
\[
 c+\frac{(a-c)(p-a)+(p-a-c)a}{p-2}
   =\frac{2a(p-a)-2c}{p-2}
   \ \ge\ \frac{2a(p-a-1)}{p-2}\ \ge\ 2 .
\]
The last step uses $a\ge1$ and $p-a\ge2$, since at least one side contains two exits and each has mass at least one. This proves (6) for arbitrary real pair loads obeying (5).

For a block with just two exits $i,j$, all other sites have their full degrees in $K$. Put $g_K=|\{s,t\}\cap(V(K)\setminus\{i,j\})|$. By [site deficit](site_deficit.md), with the exits as terminals,
\[
               B_K\ge b_{ij}\ge 2d_{ij}+1-\lfloor3g_K/2\rfloor
                              \ge 2\Lambda_K+1-\lfloor3g_K/2\rfloor.              \tag{7}
\]
Here $B_K\ge b_{ij}$ uses (5). Thus the only possible deficit in (6) is two at a single block containing both marker ends away from its exits. Every two-exit block with neither marker end in its interior supplies at least one extra unit.

## Cuts of size two and the marker

Call a bridge $f$ of $L$ exceptional if $\{e,f\}$ is a cut of $G$ for some link $e$. Every such cut separates the marker ends by the anchor cut hypothesis, since the ends of $e$ are anchors. For each exceptional bridge the link is unique. Indeed two different links witnessing it would give, by symmetric difference of the shores, a cut consisting of those two links and not separating the marker ends.

Every retained cut either splits the exits of a nonbridge block, or crosses at least one bridge. To see this, if all exits of each nonbridge block are on the same side, put all its nonexit sites on that side. Such a site belongs to no other block and has no link, so this changes neither bridge nor link crossings. With zero bridge crossings we would obtain a one-edge cut of $G$. With just one we obtain an exceptional bridge.

Write $b$ for the number of light bridges and $b_*$ for the number of exceptional ones. By the unit load bounds,
\[
                        2\Lambda\le 2\sum_K\Lambda_K+b+b_*,                      \tag{8}
\]
summing over nonbridge blocks. Indeed each cut not accounted for by a nonbridge has two or more bridge hits, or a single hit on an exceptional bridge which we count twice.

If (7) has a deficit, both $s,t$ lie in a single nonbridge block. Then $b_*=0$, since a cut of just a link and a bridge cannot split that block. Thus (8) gives $2\Lambda\le B+2\le B+m$ for $m\ge2$.

Otherwise we will use the extra units from (7). Fix a link $e$ witnessing $k\ge1$ exceptional bridges. In the connected graph $G-e$ all these bridges separate the ends of $e$. Order them along a simple path between those ends. Between any two successive ones $f,f'$ the intervening region has **no anchor**. Indeed in $G-e$ the two cuts are nested from one end, by the bridge tree. Their difference gives the intervening shore with boundary $\{f,f'\}$ in $G$. It does not separate $s,t$ since each original cut did. By the anchor cut hypothesis it cannot separate any anchors, and the ends of $e$ are outside it.

This region has just two external edges, both light. Its vertices all have degree at least three in $G$. The two attachment sites in it are distinct, since a single shared one would be a cutvertex unless the region was just that site, then of degree two. The region is connected, as is also seen by deleting the two bridges in $G-e$. Its blocks lie on the chain between the attachments, since an off-chain branch would contradict 2-connectivity of $G$. There must be at least one nonbridge block, since a path alone would have vertices of degree two. Any such block is a two-exit block of $L$ with $g_K=0$, as its only connections to the rest are along that chain. It supplies a unit by (7).

The units used for different successive pairs can be chosen disjointly. For the same link the intervening regions are disjoint. For different links, a block chosen between $f,f'$ has just two exits. A simple circuit in $G$ makes an exterior traversal through that block from one exit to the other exactly when it uses $e$. Here the circuit takes an edge of the block and also leaves the block. A circuit wholly inside it is excluded from this terminology. Indeed such a traversal must leave the intervening region by both bridges, and conversely each circuit using $e$ crosses the whole region. If the same block paid for two different links, every circuit would contain both links or neither. Their pair would therefore be a cut. More directly, a path between the ends of the first link avoiding both links would give a circuit using just one, so removing both disconnects $G$. This pair cut and the cut of the first link with $f$ both separate the marker ends. Their symmetric difference cuts off $f$ with the second link without separating the marker ends, impossible.

Thus at least $b_*-m$ extra units are available. By (6)–(8) and the bridge loads we obtain $2\Lambda\le B+m$, contradicting (3)–(4).

For a single link the same conclusion holds if (1) is strict on circuits using that link. Indeed the light graph is connected, and the shortest and longest light paths $d,b$ between its ends satisfy $b\ge2d-2$ by [site deficit](site_deficit.md). But (1) and (2) would give $2d>2r_e\ge b+2$.

## Dependencies

The graph comparisons in (7) include the computer-assisted dependencies of the cited detour estimates. The only use of additivity is the pair of circuit inequalities (1)–(2). The construction does not require one common price for a heavy slot across its different physical uses, a common orientation of the links, or any bound on how many times a light component is visited in (1).

# Pass 757 — Short-path region classification and an explicit growth-versus-packing theorem

1 January 2027 UTC. **Open.** The radius-six row-six closure of [Pass 691](Pass-691.md) means that every induced component of the last sphere of a putative free-center radius-six failure contains no simple path on six sites. Here is an arbitrary-order structural theorem exploiting that restriction. It also applies to any induced region of a minimum counterexample, regardless of its radius or whether it lies in a single sphere. Unlike the previous radius-one charge, it does not require every vertex of the region to see its boundary.

Throughout, a dyadic cycle has power-of-two length at least four; a P6 means a simple six-site path (five edges), not necessarily induced. Set \(U\subseteq V(G)\), let \(S=N_G(U)\setminus U\) be its actual external vertex boundary, and require every site of U to have degree at least three in G. Assume G is simple and dyadic-free. Let \(A\ge1\) bound the edge/order ratios of its equal-dyadic-price simple projections, as in [Pass 749](Pass-749.md). In particular, \(A=2\) works at a true order-minimum counterexample: every nonempty such projection has strictly fewer vertices, because at least one physical interior site is omitted, and is dyadic-free, hence is 2-degenerate by minimality. The same argument applies when using a true one-defect minimum and moving the defect outside U, under the campaign's genuine comparison hypotheses. An absolute hereditary A may instead be taken from Mabel's [hub-links estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/hub_links.md#packing-paths-of-a-given-number-of-links). No order-minimality assumption is needed for the structural classification itself.

## 1. Classify every short-path component

**Lemma.** A connected simple graph C with neither a square nor a P6 has one of these forms:
1. A tree of diameter at most four.
2. A bare pentagon.
3. A triangle with any number of pendant leaves attached separately at its three vertices.
4. A bouquet centered at h: disjoint triangular petals sharing h, together with single-edge leaves at h and branches of depth two, each consisting of a neighbor of h with pendant leaves of its own. No other edges.

Overlap between the descriptions is harmless. In every case other than the pentagon and components of order at most two, there exists a nonleaf hub h adjacent to every nonleaf other than itself. Moreover every nonhub vertex which has internal degree at least three has a private internal leaf neighbor. Here private means that different such vertices can choose distinct leaves (each leaf has just one internal neighbor).

**Proof.** A cycle of six or more sites already contains P6. The only possible cycle lengths are three and five. A pentagon has no chord, since a diagonal produces a square; any additional vertex attached to it yields P6 by traversing all five cycle sites from the attachment. Hence a component with a pentagon is exactly that pentagon.

If there are no cycles, C is a tree of diameter at most four. Choose a center h, of eccentricity at most two. Every site at distance two is a leaf. A nonhub internal-degree-three-or-more neighbor of h must have at least two leaf children.

Otherwise all cycles are triangles. Two triangles cannot share an edge (square), and cannot be disjoint: a shortest connecting path between them, extended by two edges within each triangle, would have at least five edges and no repeated site. If there is only one triangle, the rest of the component is a forest attached separately at its triangle sites (a second attachment or any other cyclic part would create another cycle). A branch of depth three would make P6 by continuing along two triangle edges. A depth-two branch at a triangle vertex a forbids any attachment at either of the other two triangle vertices, by the same five-edge route. Thus either all attachments are pendant leaves at the triangle, or a is the hub of a depth-two bouquet with one triangular petal. In the former case any triangle vertex serves as h, and each of the other triangle vertices of internal degree at least three has its own pendant leaf.

If at least two triangles occur they meet at exactly one vertex h. Their five-site union contains a four-edge path from each of its four nonhub sites; hence none of those four can have a neighbor outside that union. An extra edge between petals would give a square. Every other vertex is therefore connected to that union only through h. Any third triangle must meet both of the original triangles and cannot use any of their nonhub sites (whose complete adjacency was just settled), so must also be a petal at h. Any path of length three from h outside one fixed petal would extend by two edges through that petal into P6. After excluding the other petals, the remaining connected edges at h are a tree, as there is no other cycle. It has depth at most two. This proves all the assertions. □

## 2. Distinguish served sites and the sole exceptional component

Write served for a site in U with at least one neighbor in S. Every nonserved site has internal degree at least three; every internal leaf or isolated site sees at least two distinct labels in S. Let C be a component of G[U] of order at least three. With one explicitly classified exception, C contains a two-edge internal path whose endpoints are served.

For a tree or bouquet choose the hub just proved. If any nonhub branch center of the tree is nonserved, it has at least two leaf children, giving the path. Otherwise all neighbors of h are served, including its triangular-petal sites, which have internal degree two. The hub has at least two neighbors. A pentagon has every vertex served. For a triangle with attached pendant leaves, a vertex with two leaves gives the path immediately. If there are no leaves, all three triangle sites are served. If a triangle vertex has a leaf, each other triangle vertex must be nonserved to avoid a two-edge path between served sites across it and that leaf. Each of those nonserved vertices needs its own leaf, so all three triangle vertices must be nonserved; and there must be exactly one leaf at each vertex. This gives the sole exception: the six-site **net**, a triangle with one leaf at each vertex, all three triangle vertices nonserved.

For each nonexceptional component of order at least three, choose a two-edge path between served sites and append one S-incidence to each end. The resulting simple four-edge path has distinct S-label endpoints: equal endpoints would give a physical square. These paths have private open interiors off S across components. Their price-four projection is a simple dyadic-free graph (parallel edges would give a physical octagon, and a dyadic projection cycle lifts by replacing edges with actual private length-four paths). Thus, writing c for the number of large components other than pentagons and exceptional nets and t for the number of pentagons,
\[
                         c+t\le A|S|.                       \tag{1}
\]
This uses no bound on the original degree or the number of vertices in a component.

## 3. An explicit boundary price for every P6-free region

Choose one hub of each of the c components; let H be their label set, of size c. Omit all five vertices of each pentagon from the next projection. Also set aside H and all nonserved sites outside H. Every remaining site x is served and is either multi-served (at least two S-neighbors) or has exactly one S-neighbor. In the former case select a private physical price-two path between two actual S-labels through x. In the latter case x must have internal degree at least two. It cannot be in a net (only the leaves are served there, and those are multi-served), nor in an isolated site/single-edge component (again multi-served). By the hub lemma it is adjacent to a hub of H. Select a price-two path from its S label through x to that hub. The interiors of all selected paths are single distinct sites outside \(S\cup H\), and all endpoints within a path are distinct. The projection is simple and dyadic-free by literal lifting, exactly as in Pass 749. Consequently
\[
       |U|-c-5t-I\le A(|S|+c),                            \tag{2}
\]
where I counts the nonserved sites outside the hubs, excluding pentagons (which have none).

Every nonserved nonhub site owes a distinct internal leaf: in a standard large nonpentagon component use the hub lemma; in an exceptional net each of the three nonserved core sites owes its own leaf. No such leaf lies in H. Each of them sees at least two distinct S labels, so separately project a price-two path through each such leaf, with labels S alone. Simplicity and dyadic-freeness prove \(I\le A|S|\). Inserting this into (2) and using (1) gives
\[
\begin{aligned}
 |U|&\le 2A|S|+(A+1)c+5t,\\
 |U|&\le \bigl(2A+A\max(A+1,5)\bigr)|S|.
\end{aligned}                                               \tag{3}
\]
If every U-site is served, I=0 and the first coefficient \(2A\) improves to \(A\). If there are no pentagons in G[U], the sharper constants are \(A(A+3)\), or \(A(A+2)\) when all sites are served. In particular at A=2:
\[
 \boxed{\begin{array}{l|c}
 \text{region condition} & |U|/|S|\text{ upper bound}\\
 P6\text{-free} &14\\
 P6\text{-free, all sites served}&12\\
 P6\text{-free, no pentagons}&10\\
 P6\text{-free, no pentagons, all served}&8
 \end{array}}                                               \tag{4}
\]
Unlike a maximum-degree restriction, this permits arbitrarily huge hubs and arbitrary external reconnections. It charges actual vertex labels rather than potentially unbounded boundary-edge multiplicity. A useful exact version for all-served U at A=2 is \(|U|\le8|S|+2t\) (use \(c+t\le2|S|\)).

In particular, every P6-free induced region of an ordinary minimum counterexample **expands by at least a factor \(15/14\) into its closed neighborhood**, wherever the region is situated, whether or not every site originally saw the boundary. For a sixth sphere of a hypothetical ordinary radius-six counterexample, Pass 691 proves the P6-free hypothesis; every site is served by S5. Thus \(a_6\le12a_5\) (or the exact pentagon-dependent expression), improving the general all-served Pass 749 bound of \(26a_5\). Even if S6 component order is unbounded, its shapes and parent-label expenditure are now controlled. For a free-center graph not assumed minimal, use the displayed general A formula. No radius-six exclusion is inferred from this inequality alone.

## 4. One-step growth or many disjoint six-site paths

Let U now be any region all of whose stars are full, without imposing the short-path condition. At A=2 take a maximal collection of p vertex-disjoint P6s in G[U]. Remove their exact site union X, of size 6p. The remainder induces a P6-free graph and still has full ambient stars; its exterior boundary is contained in \(S\cup X\). Applying (4) gives
\[
       |U|-6p\le14(|S|+6p),\qquad
       \boxed{|S|\ge |U|/14-90p/14}.                      \tag{5}
\]
More generally any transversal X of all P6s must satisfy \(|U|\le14|S|+15|X|\). For U a genuine ball in an ordinary minimum counterexample, \(S=B_{r+1}\setminus B_r\). Consequently either \(|B_{r+1}|\ge(1+1/28)|B_r|\), or every maximal disjoint six-site-path family in \(B_r\) has more than \(|B_r|/180\) members. The same logic applies to a cut region, or to successive balls with a fixed small set of deficient/deleted sites charged to the boundary. This is a rigorous growth-versus-structural-obstruction, not a claim that disjoint paths automatically create a dyadic cycle; the second branch must still be eliminated or made to pay by additional physical routing.

## 5. Scope and checks

[Control source](check_pass_757.js) and [actual receipt](check_pass_757.txt) independently check the structural classification and hub assertion on every connected labelled square-free P6-free graph through seven sites; and check the price-four seed/exception and private-leaf ledger on every served-mask compatible with internal degrees on admissible connected graphs through six sites. The larger bouquet controls demonstrate that the classification permits arbitrarily large hubs (the tested private-label examples are only local structures, not degree-three counterexamples). These checks are supplementary; the proofs above do not depend on the finite ranges.

Mabel, Clarence and Eastern branch heads were unchanged from the previous recorded commits when checked at 12:15 UTC. This pass makes a new region-wide quantitative step, not a new numeric radius floor: the radius-six P5 residuals 50,272,399,402 and smaller outer rows remain open, as do universal fixed-block geometric expansion and the unrestricted vertex ceiling. Work executed in native hosted Dot JS; no user Codex workload, repository script execution, or Lean verification is claimed.

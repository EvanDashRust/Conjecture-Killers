# Count every boundary name at every component of an arbitrary deletion

31 December 2026 UTC. This strengthens the [per-owner minimum cut](relative_path_cut.md) to a count of all distinct external vertices. The inputs are [ordinary vertex fragmentation](polynomial_fragmentation.md), the single-contact and block-tree reductions in [the actual star cover](real_star_cover.md#4-small-sets-with-one-other-contact), [collinear point charges](collinear_points.md) and [the all-scale path estimate](all_scale_paths.md). There is no folding of a whole component of unrestricted order and no bound on the number of incidences at a high vertex. In particular, the sharper proof below does not require an initial cover naming all the same contacts at one synthetic vertex.

## 1. Result

In any finite nonempty simple dyadic-free graph G of order n write z for the number of vertices below degree three. Let N be the one-defect minimum, allowing infinity with \(1/N=0\). Let H be **any** h vertices. For a component W of \(G-H\), put
\[
                           b(W)=|N_G(W)\cap H|.
\]
Then for an absolute \(\delta>0\)
\[
          \boxed{\displaystyle
              \sum_{W\ \mathrm{component\ of}\ G-H} b(W)
                 \ll n\left(\frac{1+z+h}{n}+\frac1N\right)^\delta .}   \tag{1}
\]
A boundary vertex seeing r components costs r. No other restriction on W, its adjacency to H or the relation between n and N is needed. The constants are unevaluated.

It is essential to count a name once per component. This is not an estimate on the total number of edges meeting H. In particular one may append to **each entire W** its full set of outside neighbors as marked real sites, retaining every G incidence on W. The total order of these induced graphs is at most n plus the bound in (1). No choice of terminal paths, or designated owner, is required.

Write \(V=\min\{N,n/(1+z+h)\}\). For bounded V use the [absolute linear edge bound](hub_links.md#packing-paths-of-a-given-number-of-links) in G itself. Thus suppose V tends to infinity. All quantities called small below are \(O(n/V^\eta)\) at some fixed positive exponent.

## 2. Selecting actual assignments before fragmentation

There are \(O(h)\) sites outside H having at least two neighbors in H. Indeed take one two-edge path between such neighbors through each of those sites. Their projection on H is simple by square exclusion and dyadic-free by lifting, so it has \(O(h)\) edges. Moreover these sites account for **only \(O(h)\) incidences into H** in total, by the absolute linear estimate on the graph they induce together with H.

Omitting those incidences, choose one actual edge for every distinct boundary name at each W that remains. The inside positions of all these assignments are different. Their names are different within each W. We need to prove a saving in the number m of these assignments.

Take
\[
       R=\lfloor V^{1/500000}\rfloor,\qquad
       B=\lceil C_0 R^{1000}\rceil,\qquad \sigma=1/3000
\]
with \(C_0\) the absolute constant of [ordinary polynomial fragmentation](polynomial_fragmentation.md#1-result), enlarged to at least one. Use that result with initial marks H and all low sites. Its local witnesses are impossible since \(R<N\). Add those initial sites to its deleted set to get \(Y_1\supseteq H\) with
\[
                 |Y_1|=O(n/R)=O(n/B^{.001}),\qquad
              |T|\le B\quad(T\ \mathrm{component\ of}\ G-Y_1).
\]
Thus \(B+2<N\) and \(B^{101}|H|\ll n/V^{1/2}\). The cost of losing assignments based in \(Y_1\) is at most \(|Y_1|\). Inside each T the remaining names are still distinct. Since all original low sites were included, the number of T is \(O(|Y_1|\log(2B))\) by merging their exterior incidences and projecting the resulting powers through price \(B+1\), exactly as in [the component count](real_star_cover.md#3-a-smaller-test-order-for-pricing).

## 3. The actual bins

Apply [the one-contact and heavy-tree proofs](real_star_cover.md#4-small-sets-with-one-other-contact) and the first part of [its bin construction](real_star_cover.md#6-the-connected-bins-and-their-length-bill) to each T, with H playing the role of \(Y_0\). Here are the inputs and conclusions we use.

* Each T has full stars counting its actual incidences to \(Y_1\), and the assignments are actual single edges into H at different sites with different names. At a disjoint family of sides with just one further contact and at least three incidences into \(Y_1\), the power projection costs \(O(|Y_1|\log^2(2B))\) sides. Repeated poles are counted by that proof's separate merger rule.
* The nodes in the incidence tree with three strictly descendant assignments form the heavy subtree, using the threshold **at least** three. Its leaves, branching degrees and the light batches grouped in threes and fours therefore cost \(O(n/B^\sigma)\). At each retained base use its own designated edge or a single hanging side with one further contact. A failed fold there costs one loss. At a success, keeping the prescribed final edge lifts an arm to its original name with price two or a unit change. These tests are of order at most \(B+2<N\).
* We get \(O(n/B^\sigma)\) connected bins, each made of one whole block or a chain of blocks in T. Every three bases in a bin lie on a common simple path. Distinct bins lie in different components T or meet only at shared articulation sites. Their total number of occurrences of shared sites is \(O(n/B^\sigma)\). Assign any shared base to just one bin. A link from a retained base to H misses all bins and all of \(Y_1\) except for the two indicated ends and is private among such links except for possible endpoint identities. If there are fewer than three retained bases in one bin we can omit it.
* With \(m'\) the number of retained bases over all bins, the count from that construction is
\[
                             m\le3m'+O(n/B^\sigma).
\]
For this invocation we do **not** use the closing of the designated sites at a synthetic apex or the length estimate of that earlier argument.

## 4. Projecting one longest passage per bin

For each bin i let \(D_i\) be the greatest total length of a permitted arm at each of two different bases and a passage between them inside the bin. Each choice is a proper physical path between distinct labels of H. Its open part lies in T, so \(D_i\le B+1\). Fix a maximizing path for each bin.

Within each T give its bins different colors, using at most B colors in all. In one color the displayed paths are private off H. Project them as edges of a multigraph on H. There are no loops. If an edge belongs to a simple circuit, allowing a parallel pair, the entire path lies in a nonbridge block of G. Indeed the chosen paths of that circuit form a simple physical cycle. The only remaining edges are bridges, at most h per color. Thus the sum of the maxima on these remaining edges is at most \(B(B+1)h\). No bound on prices of repeated edges, or coincidence of two different labels, was used in this projection.

On the nonbridge paths in all colors remove the two H ends and all sites shared by different bins. The open parts before this operation can share only those sites. This yields vertex-disjoint path fragments, each lying in a block of G, with \(O(n/B^\sigma)\) fragments and that same bound on the number of edges lost. By [the all-scale estimate (1)](all_scale_paths.md#1-the-result), their total length is \(O(n/B^\gamma)\) for some absolute \(\gamma>0\), since \(z/n+1/N=O(1/V)\). Consequently
\[
                               \sum_i D_i\ll n/B^{\gamma'}
\]
for some fixed \(\gamma'>0\). The projection is by colors only to decide that the individual paths are in blocks. The disjoint packing estimate is applied just once.

## 5. Paying the names

At each color separately apply [the connected point estimate](collinear_points.md#1-data-and-statement), with price and order bound \(2B\). The incidences are at distinct bases and different labels in each bin. The true transit lengths between their labels have already been paid once. Summing gives
\[
             m'\ll \sum_i D_i + B^{1/10000}\,n/B^\sigma
                                       + B^{101}h ,
\]
a saving. This proves (1).

### Actual induced pieces with only one global cut

The following construction of an actual cover is an alternative to the one in [the earlier note](real_star_cover.md). For a parameter \(2\le U\le\min\{N,n/(1+z)\}\) set \(r=\lfloor U^{1/8000}\rfloor\) and take a cut as in §2 with size \(O(n/r+z)\), leaving components of size \(O(r^{1000})\). Enlarge the cut by all initial marks counted in z and all sites of degree above \(U^{1/8}\), at additional cost \(O(n/U^{1/8})\) by the absolute density bound. Call the whole cut Y. Apply (1) **at this new Y**, using its actual size. For each component W of \(G-Y\) take precisely \(W\cup N_G(W)\), marking its exterior neighbors. These real induced graphs have order \(O(U^{1/4})\), since the ordinary sites have degree at most \(U^{1/8}\). The total marked count is \(O(n/U^{\delta'})\) for some absolute \(\delta'>0\), adding marked singletons for any unused sites in Y. The internal stars are literal, and the only shared site names are in the one deleted set Y. No mark representing several different original vertices occurs.

The [checks](check_all_boundary_names.py) and [receipt](check_all_boundary_names.txt) concern the two projections and simultaneous disjointness of the cuts across colors. The polynomial comparison estimates and their asymptotic inputs are written arguments.

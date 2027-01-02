# Pass 923 — Leviathan: a bounded exterior hub cover forces cycle rank or a repeated true three-edge arm

This is an additional physical attack on the large matching demanded by Passes 920–921. It does not assume a maximum degree, edge-minimum, or bounded ordinary order. For an actual direct exterior hub cover it shows that the large matching cannot be supported only by many ordinary tree-like branches: the receiver must pay in actual ordinary cycle rank or in a very particular repeated pair of three-edge physical passages.

## 1. Eliminate arbitrary multiplicity of ordinary sites with two uncaptured labels

Let Z be a connected ordinary open region in the actual dyadic-free host and L its true used exterior labels. Suppose there is a real set X of h hub vertices outside Z and L, and every label has an actual edge to at least one hub. Fix one assignment a:L→X along such an edge. No uniqueness of the adjacency is assumed. No labels or hubs are identified. Let D>=4 and P be the actual minimum and maximum proper prices across a nontrivial color cut of L; same-color prices are not assumed bounded. Let z be the actual low ordinary count and beta the cycle rank of Z.

Any ordinary site v has at most one label assigned to a given hub, since two different labels at v sharing an assigned hub would make a C4. For each unordered pair of different hubs x,y that occurs at a site with two labels assigned to those hubs, select one actual path
```
x -- a -- v -- b -- y
```
with a,b in L, v in Z. Mark its two exterior labels, gathering a set S of size at most 2q where q=binom(h,2), and its ordinary site, gathering a set F of size at most q.

Any other such path for this pair with a different ordinary site and both labels outside S would be internally vertex-disjoint from the selected reference path, giving a genuine C8. Hence **every ordinary vertex outside F has at most one incident label outside S**. It may have many incidences to S. At most binom(|S|,2) ordinary sites anywhere in Z have at least two different S neighbors: for each unordered pair of S sites there is at most one common ordinary neighbor by C4. Denote this set by G. This extracts an actual bounded core of labels, not a bound on their degrees.

## 2. Pay the matching by spanning-tree leaves

For any two different ordinary contact feet v,w (sites in Z seeing L), the unique path between them in **any spanning tree T of Z** has length at most 2P-4. Indeed choose one exterior label at each foot. If the labels have opposite colors this is a proper crossing path after adjoining the two incidence edges, so has length <=P-2. If the labels have the same color, even if they are the same actual label, choose a label of the opposite color and take a shortest proper approach from it to the actual tree path, stopping on first entry. Concatenating either tree tail to its end label gives an actual transverse path with at least the corresponding tail length plus two incidence edges (the first approach has length at least one). Both tails therefore have length <=P-2. Ordinary interiors are simple and no other label appears. This establishes the stated length bound; it does NOT bound all Z paths with arbitrary noncontact endpoints.

Take the minimal subtree of T spanning all contact feet. Its diameter is at most 2P-4 because its leaves are contact feet. Each of its leaves can be charged to a distinct leaf of the full spanning tree (if not itself a leaf, choose a leaf in a branch leaving the subtree; the chosen branches for different subtree leaves are disjoint). A tree with L_T leaves and diameter at most B in the spanned subtree has at most 1+B L_T vertices there, by taking the union of root-to-leaf paths. This also covers a singleton contact footprint with that bound.

Let tau be the maximum actual incidence matching from Z to L. Then tau<=1+(2P-4)L_T. There are exactly beta non-tree ordinary edges; at most 2beta sites are endpoints of these edges. Every leaf of T outside these sites has ordinary degree one in Z (the singleton case Z=one vertex has tau<=1 and may be handled separately).

If such a leaf is full, outside F,G, then it must meet exactly one label in S and exactly one outside S: it needs at least two label incidences, it can have at most one in each group by §1. Hence it is an actual cubic ordinary site, with exactly one Z neighbor. Define M to be the count of these clean leaves (full T leaves outside all the listed exceptional sets and non-tree edge endpoints). The entire matching thus obeys
```
tau <= 1+(2P-4)[z+2beta+q+binom(2q,2)+M].
```
This finite inequality uses no prior signed theorem.

## 3. The residual repeated-arm mechanism is physical

Each clean leaf v has its unique S neighbor s and residual label b. Let y=a(b) be the assigned hub of b. Record the actual length-three arm s-v-b-y. The hub assigned to s is distinct from y by C4. Also there cannot be an edge s-y in the actual host, since it would close this length-three path to a C4.

For fixed pair (s,y), the arms from different clean leaves are pairwise internally vertex-disjoint: the v sites are distinct, and a repeated b would give C4 between s,b and the two leaves. All interior labels b are actual distinct sites outside Z. Therefore some genuine pair (s,y) supports at least M/(h |S|) such private three-edge arms when M>0. Each v has its extra ordinary tree incidence, and is not a formal bivalent path site. For a pair of these leaves v,w, every actual ordinary v-w path has length p such that neither p+2 nor p+4 is a power of two (first close via the common s, then via their private residual labels and y). In particular p cannot equal 2 or 4. Thus two of these clean leaves cannot share a parent in the ordinary tree, and their parents cannot have ordinary distance two along a path avoiding the leaves. We do not assert that many disjoint length-three arms alone force a dyadic: the pair lengths sum to six, not a power.

In the bounded-ratio short-exterior regime of Pass920, if h is fixed, P=O(D) and z=o(D), its guarded superpolynomial matching demand implies a superpolynomial value of beta+M, in the sense that for each fixed exponent the sum eventually exceeds that power of D. Consequently either the actual ordinary cycle rank grows superpolynomially on a subsequence, or a bounded pair of real exterior sites supplies superpolynomially many such private length-three arms with a separated ordinary leaf bank. The enormous flexible high-degree labels cannot just hide in a bounded ordinary tree: the precise residual low-cycle-rank mechanism is this three-edge repeated arm. If none occurs then the cycle-rank bill is compulsory. No independent exterior path or shortcut has been added to the graph.

The assumption of a direct actual hub cover is substantive. A general bounded-diameter exterior graph need not have a bounded hub cover of this form. Even in this special case the repeated-arm branch remains to be eliminated. No universal graph-independent ceiling yet; BC-WEAK and BC-STRONG remain open.

[Controls](check_pass923.js) and [receipt](check_pass923.txt) test finite C4/C8 hub-cover constraints, repeated leaves and tree matching bills. They do not establish existence of dyadic-free minima or the conditional signed inequality of Pass920.

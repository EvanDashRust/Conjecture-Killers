# Repeated label sets at finite leaf blocks

29 December 2026 UTC. Written argument in actual opened atoms below the one-defect minimum \(N\). The projection in Section 1 only uses chosen prices. The comparisons in the later sections use the **full physical expansions** of retained slots, so their power witnesses may lie outside any chosen weak interval.

Take the positive-density family in the finite-side alternative of the bounded all-pairs argument. The following hypotheses make the use of that argument precise.

* A set \(Y\) of \(h=o(n)\) logical labels includes both markers. There are \(\Omega(n)\) pairwise vertex-disjoint 2-connected leaf blocks \(B_i\) of bounded order off \(Y\), each with one designated joint \(x_i\). Every other site of \(B_i\) keeps its full original star counting spokes to \(Y\).
* No interior site has more than one neighbor in \(Y\). Each \(B_i\) has bounded chosen interval endpoints on all incident slots. For each pair of distinct sites in \(B_i\) there is an available finite menu of simple passages, with difference gcd one or two. The menu may depend on the pair.
* Write \(L_i\subseteq Y\) for the neighbors of \(B_i-x_i\) in \(Y\). There are at least two distinct labels there by the original three-neighbor property. Do not include any direct \(x_i\)-to-\(Y\) incidence in this definition.

All constants implicit below can depend on the fixed bounds on these blocks and their incident prices. The same proof works in a bounded part of the family before passing to a limit.

## 1. A linear number of different label sets

Form the simple graph \(J\) on \(Y\) by making every \(L_i\) a clique. Its degeneracy is bounded by a constant. For each edge choose a witnessing block and its two spokes. Their inner sites are distinct. The corresponding label-to-label passages in this block have a bounded menu \(S\) with difference gcd one or two, by holding the spokes at fixed chosen prices. Assign different colors to edges using the same block, with at most \(\max_i\binom{|L_i|}{2}\) colors, and further separate by the finitely many exact menus. Within one color, different edges have disjoint supports off their label endpoints. These supports include the joint whenever it is used.

For completeness, fix one menu \(S\) with \(a=\min S<b=\max S\), \(g=\gcd(S-a)\in\{1,2\}\) and \(d=(b-a)/g\). The set \(T=(S-a)/g\) contains 0 and \(d\) and generates every residue modulo \(d\) by nonnegative sums. Choose one such sum per residue. Let the largest of these sums be \(t\) and the largest number of terms used be \(u\). With \(W=g\max(t,du)\), the \(k\)-fold sum of \(S\) contains every integer of residue \(ka\bmod g\) in
\[
                       [ka+W,kb-W].
\]
Indeed use the prescribed residue sum and then copies of \(d\) and zero.

A balanced \(K_r\) subdivision of common branch length \(p\) in the color class supplies these intervals with \(k=pj\) for all even \(4\le j\le r\). They contain all even prices in the stated range. Choose even \(j_0\ge4\) with \(j_0(b-a)\ge 2a+2W+2\) and even \(r\) with \(rb\ge2j_0a+3W+2\). For successive even \(j\) from \(j_0\) the intervals overlap and together cover at least a factor of two. A dyadic is realized on one genuine lifted cycle. By [the balanced-subdivision theorem](https://arxiv.org/pdf/2204.12012#page=2) this bounds the color class's edge density, likewise on every induced subset of \(Y\). Summing gives the asserted degeneracy bound.

In a degeneracy order with at most \(d_J\) later neighbors per site, charge a clique to its first site and the chosen subset of later neighbors. Hence the number of distinct \(L_i\) is at most \(2^{d_J}h\). This gives the same linear bound on the number of types obtained by also recording the bounded logical graph, joint, spoke positions, chosen menus, ordered label roles and the one- or two-incidence flags at the ends of the physical slots. Those flags record actual incidences, independent of payment in a length formula. It does **not** require bounded full slot menus or bounded physical volumes. Outside \(o(n)\) blocks the type multiplicity tends to infinity, by discarding types of multiplicity below a sufficiently slowly growing threshold.

## 2. Two incidences at a repeated joint

Keep the actual expansion of each block, with all its interior spokes to \(L_i\) but no direct joint spoke. Call it \(W_i\). Its physical sites outside \(L_i\cup\{x_i\}\) have full degree. The joint has at least two incidences, since distinct slots supply distinct neighbors. Distinct \(W_i\)'s meet only at shared labels, and all included edges are old.

In any family of at least three copies with the same \(L_i=L\), at most one joint has degree above two in its own \(W_i\). Otherwise retain those two copies and any third. Each label has degree at least three, the chosen two joints are full and the third has degree at least two. This would already be a forbidden one-defect subgraph below \(N\). Thus after the preceding type refinement **each repeated joint has exactly two logical and two physical incidences on its block side**. In particular both retained slots supply just one incidence at the joint.

There is also no direct joint spoke to \(Y\) except on \(o(n)\) blocks. For every joint with such a spoke choose one, and keep that spoke with its entire block. All nonlabels in this augmented support now have degree at least three. There can be at most \(2h\) such disjoint supports off \(Y\). In their union some used label has degree at most two, by the one-defect minimum, and removing all supports touching it removes at most two supports. Repeat after dropping unused labels.

The same peeling bound applies to any family of supports disjoint off \(Y\) whose nonlabels are full, including larger supports obtained by connecting several of the blocks at their joints. It uses the actual private supports and their incidences, without any extrapolation from a projected degree.

## 3. Power tests at the joints

For any three copies with the same \(L\), let \(U=W_i\cup W_j\cup W_k\). All labels are full. The only potential bivalents are the three joints, and there is no edge or common neighbor between any two joints. In particular there is no common neighbor in \(Y\), because direct joint spokes were excluded.

For any specified pair \(x_i,x_j\), both of the following tests succeed in \(U\), possibly on different simple physical paths and at different powers.

1. Identify \(x_i,x_j\). The quotient is simple, both degrees contribute to the new joint and only \(x_k\) can be bivalent. A forced dyadic cycle in the quotient must use the new joint and change sides there, since otherwise it lifts to an old forbidden cycle. It opens to a genuine \(x_i,x_j\) path of length \(D\) for a dyadic \(D\).
2. Instead add one unit edge between the two joints. A forced dyadic must use it, giving a genuine \(x_i,x_j\) path of length \(D'-1\).

Both comparisons have order strictly below \(N\). Every third copy works. The third copy may be used internally, and the passage may visit more than one label, each at most once. It need not be a direct arm to a specified label.

For the triple as a whole add one new site adjacent to all three joints. Require a fourth disjoint block and omit at least one of its interior sites, so the augmented order is at most that of the original body. A dyadic through the new site gives a path of price \(D''-2\) on **some** pair, in the specified original triple. Choosing the new site's three incidences as the real exterior stem slots works too, when those slots have disjoint interiors, contain no other retained site, and their three far ends can be made one simple fresh center. Then the test yields a dyadic with the actual two chosen stem prices included. The path between the two original joints is simple. Interpreting this as an opening between far ends in the original graph requires the stem supports to be private there too.

## 4. Mixed label sets and the actual connector tree

The first two tests apply verbatim to any real subgraph below \(N\) with the specified joints nonadjacent and without a common neighbor, provided those two joints have degree at least two and the rest are full except at most one bivalent. Thus one may mix different \(L_i\)'s whenever the **sum of actual incidences at each retained label** pays its degree requirement and all other deficits besides the chosen pair total at most one. In particular two copies alone suffice for both tests when every used label has at least three contacts in their union except possibly one with exactly two. If all labels are full and only those two joints are deficient, the subgraph is a genuine two-defect comparison. A proper such graph in the least failed singleton has the ordinary block-chain interval by the smaller-order license. This last claim uses the stronger physical comparison and properness.

Take a tree of actual exterior logical slots, disjoint from the blocks except at the selected joints, with no labels inside it and every leaf a joint. Retain its full physical slots and the blocks at its joints. Count any additional private spokes to the retained labels only if actually present. Every tree joint is full because its block gave two incidences, and so is every internal branching site. If all labels are full, **at least two** nonjoint degree-two tree sites must remain bivalent after this expansion. Otherwise the union itself contradicts \(N\). In particular a star of one-slot branches from three joints of one label set to a common site is impossible. In the two-bivalent case the interval conclusion of the preceding paragraph applies at their actual sites if the subgraph is proper. This gives a constraint on genuine connected supports. Repetition of a type alone does not provide the tree or bound its lengths.

Whenever two copies alone have all labels full, their two-joint subgraph is proper if any further disjoint copy exists. With exactly the joints bivalent the raw through interval has excess at least three under the smaller-order license. Indeed either it is an ordinary two-terminal block or its nonbridge blocks form a chain with bivalent ends and no consecutive bridges, by the one-defect comparison. For \(k\) nonbridge blocks the excess is at least \(3k-(k-1)\). Thus any genuine exterior path between the two joints, private from these two copies and their labels, has signed cost **at least six** at the chosen intervals. Otherwise the summed interval has signed cost at most two and contains a dyadic. In particular the joints cannot be joined by such a path of at most five logical slots.

## 5. Repetition of connected clusters

For a stronger use of Section 1, take disjoint bounded clusters off \(Y\), each containing finitely many whole leaf blocks connected at their joints by a private tree outside the open blocks. Require a uniform size and chosen price bound throughout, including the retained spokes. Record the labels on **all interior spokes of the leaf blocks** in each cluster. Any two distinct recorded labels can be joined by a bounded menu of difference gcd one or two. If both occur in one block, use that block. Otherwise use the first spoke, a passage to its joint, the tree path to the second joint, a passage inside the second block and its spoke. Fix all choices except the first block's variable passage. The path avoids all other labels and all other open blocks. The joint may lie on the tree only at the relevant path endpoint. The construction is also valid with any connected private region in place of the tree, by choosing one tree on its sites.

Section 1 therefore bounds the number of complete ordered label patterns in these clusters by \(O(h)\). Counting only the sets in individual blocks separately would give no such conclusion for a whole cluster. In particular any fixed bounded cluster shape occurring with positive density in a disjoint family has arbitrarily many disjoint copies with exactly the same label names outside an exceptional subfamily of vanishing density. Additional direct spokes from arbitrary tree vertices were **not** put into this label count, since there need not be a variable passage between their sites.

If all nonlabels of a retained cluster are full except at a root carrying at least two incidences, the same repeated-copy comparisons apply there. When each label is contacted at least twice within one cluster, any two copies of the same type give the signed-distance-six exclusion at their roots. These are assertions using actual compatible paths in one cluster or one comparison at a time. There is no permission to concatenate passages through different replicas that revisit a common label.

No tested power from Section 3 is asserted to be inside a chosen weak interval. The missing steps include bounding or using those actual prices when they are very large, and obtaining compatible exterior routes without repeated visits to a common label.

## 6. Two distinct labels, including thin incidences

Suppose the only two labels of a repeated type are \(y,z\), and let their degrees in one physical \(W_i\) be \(a,b\). If both degrees are at least two, two copies have full labels, so the signed-distance-six exclusion applies. Otherwise each copy supplies an actual path from its joint \(x\) to a label, of power-of-two length allowing two, with open interior outside all labels.

Indeed suppose \(a=1\). Remove \(y\) with its sole physical edge and call its inward neighbor \(u\). The neighbor is distinct from \(x\). If \(b\ge2\), identify \(x\) with \(z\) in the remaining graph. They have no direct edge by construction. A common neighbor already gives a two-edge path. Otherwise the identification is simple and the only possible bivalent is \(u\). A dyadic cycle opens to a physical \(x,z\) power path in the old graph avoiding \(y\).

If \(a=b=1\), remove both labels and their leads. Their two inward neighbors \(u,v\) are distinct since a single site cannot have two label spokes and nonbare slot interiors are private. Only \(x,u,v\) can be bivalent. If \(xu\) is an edge, use it and the lead for price two. Otherwise add the edge \(xu\), leaving at most the one bivalent \(v\). The forced dyadic uses this edge, and replacing it at the end of the opened path by the original lead gives the required power from \(x\) to \(y\). Interchange \(u,v\) for access to \(z\). These tests use the original order comparison and give no upper bound on the selected powers.

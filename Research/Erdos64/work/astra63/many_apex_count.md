# Signed terminal growth and step gcd after deleting many actual labels

Use a finite simple physical graph \(U^+\) without a dyadic cycle, of order below the one-defect minimum N, with (W) available on all ordinary bodies of at most that order. Take any set H of h sites and put \(U=U^+-H\). In U prescribe distinct connected roots x,y and d exceptional sites including both roots. Every other site of U has degree at least three **in \(U^+\)**. There is no upper degree bound. All edges here are physical unit edges.

Write m for the maximum length of a simple x,y path in U, A for the terminal prices in U, and \(q=|3A-A|-1\). Let L be a sufficiently large integer with \(2^L\ge8(2+\mu)\), where \(\mu\) bounds every simple path length in U. With the same function \(\Phi\) at this L as in [one-apex growth](one_apex_count.md#statement-and-comparison), set \(F_0=\Phi(6m)\). Then
\[
                m\le L^{100} F_0 (q+d+h+1).                    \tag{1}
\]
Also, independently,
\[
 m>4000(d+1000 h L^2+1)
      \quad\Longrightarrow\quad \gcd(A-A)\in\{1,2\}.           \tag{2}
\]

The different labels in H need not be identified in any tested through path. In both parts we use this projection rule. A family of simple paths between labels in a set Y, with private open interiors missing Y, of a common power length \(p\ge2\), has size at most \(2|Y|\) when the endpoints are different. Two parallel paths would close at twice the power. The simple projection has no dyadic since a projected dyadic lifts with multiplier p. Its order is below N and every nonempty subgraph has a site of degree at most two. A return to a single label at an actual dyadic is already impossible. In every use summing over prices, the interior lies in U and the length is at most \(\mu+2\), hence L powers suffice.

## One simultaneous packet payment

Suppose (1) fails. Use [positive matching](positive_matching.md) on a longest x,y path in U, with all h deleted sites as the initial exterior labels instead of v. The two original charges are on U alone. All the remaining components have an incidence to some label of H, since otherwise they would be full. If \(h=0\) the same small-matching contradiction still works. The enlarged label set J in the extraction has
\[
                      |J|=O(L(q+d+h+1)).
\]
Here are the details of this change. Every temporary single-component fold uses the current full label set, including H. A failure costs a genuine power path between two of those labels. At every successful fold all ordinary internal stars are full. The direct one-edge offers may choose any one available true label in H. All tests on triples of stations in the small-matching contradiction use just two distinct supports. The bound for failed folds or offending triples is \(2L\) times the size of the current label set, including any additional fresh feet retained as labels. The order is strict since only four path sites at most are retained in any component fold. No global availability of one particular apex for all the arms is used. The positive-pair, remote-foot and binning arguments are otherwise unchanged. Thus, weakening the denominator of the scale bound if necessary, we have a common D with
\[
       m/(L^{10}(q+d+h+1))\le D\le m ,
\]
and at least \(m/L^{15}\) rungs in \(O(m/D)\) ladders. All the underlying nonapex graphs of the successful folds are actual subgraphs of U.

Now use the **proved one-apex theorem** in each of these smaller folds. The new apex is the only deleted site there. At most four exceptional feet remain, and the price cap L is inherited. In the oriented menus R,
\[
       D/2\le m'=\max R\le6D,\qquad
                        |3R-R|\ge m'/F_0-4 .
\]
Since \(D> L^{90} F_0\), this is at least \(D/(4F_0)\), and the [one-apex difference rule](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) gives difference gcd one or two.

Use the [small-scale packet argument](one_apex_count.md#one-induction-cost) **at every D**. Cut the two rails at J sites, discarding any contact hull hit. This loses \(O(|J|)\) rungs and leaves \(O(m/D+|J|)\) lists. Group into packets of \(r=\lceil F_0 L^5\rceil\) consecutive records. Both the omitted count \(O((m/D+|J|)r+|J|)\) and the potential charge \(2|J|Lr\) are \(o(m/L^{15})\) by the assumed failure of (1). The [weave](apex_packet.md#forcing-a-power-between-two-end-arms) applies with \(F=2F_0\), arm signed cost at most \(4D+1\), and available contacts in their assigned intervals. An endpoint price can choose its own actual label in J. More than \(2|J|L\) disjoint packets therefore give the projection contradiction. No large-D assumption or artificial joint closure of two different labels is used.

## Preserving the gcd after deleting labels

Use the actual x,y return core R in U. Charge every original exceptional site there and every attachment of a hanging component with an exceptional site. This uses at most d sites. Each uncharged internal bivalent of R has either a direct unit arm to H or a hanging component meeting H with a single joint here. Otherwise it could not have been full. A hanging component missing H and containing no exception would violate the one-defect test after adjoining its joint and pruning a possible leaf.

Choose one such hanging component if needed at each site. Fold its H ends to a new apex. Duplicate edges or dyadics in this comparison cost at most \(2hL\) failures over the private supports. This fold retains its joint and omits the other core sites, so its order is strictly smaller. The [single-joint comparison](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) gives an interval \([a,2a+1]\) at success. Thus outside the charged sites and failures every internal bivalent can be marked, with its own unit or weak arm to H. The arms are private away from H and meet R only at their own base. We delete some **mark designations** below, without deleting or adding any edge of R.

### Two steps and adjacent marks

A simple two-step path between marked sites together with both arms gives a power by direct addition in the unit case or by signed cost at most two with an active arm. A maximal vertex-disjoint family of such paths in R therefore uses at most \(2hL\) paths. Let Q be their at most \(6hL\) sites. To eliminate every two-step violation, unmark the marked sites in Q or adjacent to Q.

The latter count needs a separate argument because of possible high degree in Q. For each such mark outside Q choose one edge into Q. Its arm plus the edge offers a power at least two: the unit gives two, and the other case contains \([a+1,2a+2]\). These are simultaneous private passages between labels in \(Q\cup H\), with each marked base used just once and off that label set. The projection rule bounds the number by \(2(|Q|+h)L\). Thus the total loss from this step is at most \(20hL^2\).

For adjacent remaining marks with at least one active arm, the one-edge path and both arms have signed cost at most one, again giving a power. Unmark the endpoints of a maximal disjoint family of such pairs, at most \(4hL\) sites. Henceforth a marked site with a marked neighbor is called paired. That neighbor is unique by the two-step exclusion. Every paired arm is a true unit.

### Six steps between paired sites

A six-edge path between two paired sites closes to price eight by their arms. A maximal vertex-disjoint family of these six-step paths has at most \(2h\) members. Write Q for its sites, so \(|Q|\le14h\). It suffices to unmark every paired site at graph distance at most three from Q in R. Indeed some such endpoint exists on any violating six-step path. Fewer marks cannot create new paired sites.

For **any** site set A in R, at most \(7|A|+4h\) paired sites lie at distance at most two from A. Distance zero or one costs at most \(2|A|\), since any site has at most one marked neighbor. For each distance-two site x choose a shortest path \(a,u,x\) from A. The intermediate sites u are distinct by the same rule. At most \(|A|\) are marked. In the others, u is unmarked. Extend to the marked partner y of x and then by its unit arm to H. The partner y is outside A since x was at distance two. Retain one representative per marked pair. All resulting four-edge paths have disjoint interiors off \(A\cup H\), because the intermediate u's are distinct and unmarked and the chosen marked pairs are disjoint. Thus the projection rule costs at most \(2(|A|+h)\) paths. Restoring the factor two gives the claimed bound.

For paired sites at distance exactly three from Q choose a maximal family of shortest Q-to-site paths with pairwise disjoint supports outside Q. Append the paired sites' unit arms. Again the resulting paths have price four, now with labels \(Q\cup H\). Add the at most \(6(|Q|+h)\) used R sites outside Q to Q, making \(Q'\) of size at most \(104h\). Every original paired site at distance at most three from Q is at distance at most two from \(Q'\). This holds by maximality on the last class, using intersection strictly outside Q. The two-distance bound at \(Q'\) therefore costs at most \(732h\) paired sites.

In total the internal bivalents left unmarked number at most \(d+1000hL^2\). The [paired clean-strand bound](paired_clean_strands.md) now applies to R. Its length tests are on genuine edges of R, which is square-free and octagon-free. The x,y core is 2-connected on adjoining the pole edge, or just one edge. If the difference gcd were not one or two, the bound would contradict the hypothesis in (2). This proves the second assertion.

The [joint controls](vertex_tile_cut.md#checks) include arithmetic for these losses and small contact-support examples. These are separate from the written proof.

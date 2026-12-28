# Linear terminal spectra at bounded physical order per path edge

Let N be the [one-defect comparison order](terminal_comparison.md), possibly infinite. Let G be a finite simple dyadic-free graph on \(n\le N\) vertices with z vertices of degree below three, including any low terminals. Prescribe distinct connected vertices and a longest simple path P between them of m edges. Write K for all actual savings from m, including zero, and \(k=|K|\).

**Written theorem.** For an absolute C and every positive integer H,
\[
              m\le 1+3z+C H(k-1)+C n/H.                         \tag{1}
\]
Consequently \(k-1=\Omega((m-1-3z)_+^2/n)\). In particular for \(n=O(m)\) and \(z=o(m)\), the **single physical spectrum** has linearly many lengths. No bound on degrees is needed. The conclusion is uniform in G and the choice of a longest path. Nothing is assumed about any route through a decomposition.

The proof uses [unequal power prices on two paths](power_rails.md), including a common-price variant below, and the [common-price normalized diameter](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor). It does not require the damaged margin, the tagged limits or a computational cut-off. We give the intermediate assertions separately to make the role of n explicit.

## A shared final arm

In the [two-path theorem](power_rails.md) suppose **all** prices are a common positive p. Permit joins ending at the same Y site to share the final arm from a common center to that site. The center is outside the rails unless the common arm has length zero, when it is just the Y site. Require the other arms private, each of positive length from its X foot to that center. Different Y sites have separate supports. Then the same \(\rho\) works.

Indeed all comparisons and selections are hereditary on taking subsets, and (1) of that proof holds by the common price. Uses of one join, or two with distinct Y sites, still give the displayed lengths. Disjoint ordered groups never share a Y site. In the increasing-order case all exchanges use distinct Y sites. In the decreasing-order case the pivot triples have distinct Y sites, and inductive subproblems use the same version. The only extra case in a chosen block is a path switching immediately from f to e at their common Y site in the first family. Join just the two X arms through their center instead, omitting the shared arm of length a both ways. This is a simple path with the same two extreme X ends. Compared with the difference \(p_f+r-2i\) in that proof, exactly the tied choices lose \(2a\), constant for those choices. Thus \(|U-V|\ge |T_h|/2\). The second family still has at least two lengths, since using e costs \(i+p+q-j>p\). Therefore \(|U-V|-1\ge |T_h|/4\), and the final \(\eta^2/20\) need only be replaced by \(\eta^2/40\), still above \(\rho\).

## An induction on marked positions

A support has a nonempty set of contacts on P. Its other vertices are private, off P and off every other support. A chord may be a support. Give each support some of its contacts as marks, at least one each, using each site at most once. In each subfamily use only P and those supports. Write \(e\) for its mark count, \(Q\) for the attainable savings in this subsystem and \(q=|Q|-1\). Assume for every nonempty subfamily

* \(q\ge1\) and \(\max Q/\gcd Q\ge e/F\),
* at every cut between successive sites of P the supports with contacts on both sides have at most \(Fq\) marks in total.

Here \(F\ge1\) is fixed throughout the induction. Then \(e\le 100 F q\).

Take a violation with fewest marks. Cut after the median mark and drop the straddling supports. Each side keeps at least \(0.48e\) marks, since \(e>100F\). The two sides together keep at least \(0.99e\). Both are smaller. Their savings add physically, since in each subsystem the portion of P beyond its contacts is obligatory. Translate the two sets to minimum zero and divide both by the gcd of their union, naming the result of larger diameter B and the other A. Put \(a=|A|-1,\ b=|B|-1,\ l=\max B\). By induction \(a,b\ge0.48e/(100F)\), and \(l\ge0.48e/F\) since the shared divisor is no larger than B's original divisor.

If \(\gcd B>1\), A meets at least two classes modulo it. Applying the integer sumset inequality in each gives \(q\ge a+2b\). Otherwise reduce modulo l. Write bars for reduction and D for the stabilizer of \(\bar A+\bar B\). If the sum is incomplete then \(\bar B\) meets at least two D-cosets, since it contains zero and generates. By [Kneser's theorem](https://arxiv.org/abs/1303.3539),
\[
       |\bar A+\bar B|\ \ge\ |\bar A|+|\bar B+D|-|D|
                           \ \ge\ a+b/2 .
\]
Lifting adds at least \(|A|\) elements beyond one per residue. Indeed \(A\cup(A+l)\) already gives this extra count on the residues of A, including a possible triple at zero. Hence \(q\ge a+\min(l,a+b/2)\) also allowing complete coverage. Both alternatives contradict \(q< e/(100F)\). This proves the induction.

## Two ways to pay for marked positions

**Private ears of one price.** Take any family with distinct left feet, pairwise disjoint interiors, common price p and spans strictly greater than p. Mark the left feet. Then
\[
                              e=O(k-1)                            \tag{2}
\]
uniformly in p. Indeed each subfamily has a positive saving, and \(\max Q/\gcd Q\ge e/512\) by the [normalized diameter proof](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor). At any cut the two rails with the straddling joins give at least \(\rho\) times their number in actual path lengths. Since \(q+1\le2q\), the mark induction applies. Reflection covers distinct right feet too.

**Stars with short arms.** Take stars subdivided into private paths, with centers outside P, having at least three leaves each, all on P. Require the stars vertex-disjoint, meeting P just in the leaves, and all arm lengths between 1 and H. Mark every leaf. Then
\[
                              e=O(H(k-1)).                       \tag{3}
\]
To check normalization in any subfamily, for leaves \(i<j\) on one star with arm lengths \(a_i,a_j\), use the saving \(s_{ij}=j-i-a_i-a_j\ge0\). For three ordered leaves \(i<j<h\),
\[
                   s_{ih}-s_{ij}-s_{jh}=2a_j .
\]
Thus the extreme saving of each star is positive and \(g=\gcd Q\le2H\). Its full span S and extreme saving s satisfy \(S\le s+2H\le 4Hs/g\). Greedily take disjoint closed spans in decreasing order. Each discarded span lies in the threefold enlargement of an intersecting selected span, which contains at most \(4S\) sites after enlargement. The selected extreme savings add physically. Consequently \(e\le 16H\max Q/g\).

At a cut fix one right leaf of each straddling star and use its joins from every left leaf. Group by their price in \([2,2H]\). In each class the fixed right arms are exactly the shared arms handled above. This counts at most \(2H(q+1)/\rho\) left leaves. Reflect to pay for the others. The mark induction proves (3).

## From arbitrary exterior components to stars

Call an off-P component full if all its vertices have degree at least three in G. Consider first those of order at most H. By the [power selection](length_growth.md#5-counting-all-full-connections), with its [order-equality check](length_growth.md#7-at-the-comparison-order-and-through-every-edge), choose one power ear in each. Its length is at most \(H+1\) and strictly less than its span. Briefly, one attachment site would give a smaller one-defect graph, pruning a possible leaf. A common neighbor of two distinct sites gives a two-edge ear. Otherwise folding all sites to one is simple and gives degree at least two there and full degrees elsewhere, on fewer than N vertices. The forced dyadic opens at the merger to the required ear. Equality of span and power price would close another dyadic.

At fixed price the projection of these choices on the sites is simple, since parallel choices would close a dyadic. It is dyadic-free since such a cycle lifts with power multiplier. Its number of edges is at most three times its number of incident sites. Indeed below N all its subgraphs are 2-degenerate, and at equality one can delete a vertex first. Use (2) on representatives for distinct left and then right tips to bound the number of components at this price by \(O(k-1)\). Across the powers this gives \(O((1+\log(1+H))(k-1))\). The remaining full components number at most \(n/H\), and at most z components are nonfull. Chord sites themselves number \(O(k-1)\) by (2).

Of the \(m-1\) internal P sites leave aside at most z of low degree and the chord sites. Assign each other site to one incident exterior component. In each such component choose a tree joining its assigned sites as pendant leaves, using just one incidence per assigned site. Root it inside the component. The trees are disjoint and their total number of edges is at most n.

While three or more assigned leaves remain in a tree, take a deepest vertex with at least three assigned descendants. Each of its child branches contains at most two assigned leaves. With at least three occupied branches, take one leaf per occupied branch, giving a subdivided star and using at least half the assigned descendants. With two occupied branches, take any three assigned leaves. Their minimal connecting subtree is a subdivided three-leaf star centered at its branching vertex, and there were at most four assigned descendants. Remove the whole rooted subtree just considered and repeat. Empty remnants are ignored. All the stars are disjoint, and there are at most two leftover assignments per component in addition to those removed with the stars. In counting the removed assignments one may charge at most twice the total number of star leaves.

Drop arms longer than H, of which there are at most \(n/H\). Discard any star left with fewer than three arms. This last step loses at most two further leaves per dropped arm. All remaining leaves are counted by (3). Combining the losses gives (1), using \(1+\log(1+H)=O(H)\). For \(D=m-1-3z>0\) choose \(H=\lceil 2Cn/D\rceil\) to obtain the stated consequence.

## Scope of the order term

The proof only spends n to bound the number of components without a short power offer and the cost of the assigned trees. It suffices, more generally, to pay for those two quantities directly. Full exterior components that are large but have short chosen power ears are already counted in (2). One may use the shortest connecting trees for the assignments and ignore the rest of the graph. Conversely, a bound on the number of vertices of a contracted skeleton does not supply this tree cost.

For any edge of a least one-defect graph of order N, delete the edge and take its ends as terminals. The graph is 2-connected before deletion, and there are at most three low vertices afterwards. If the maximum cycle length through that edge is c, the number of distinct cycle lengths through it is therefore at least \(1+\Omega((c-11)_+^2/N)\). In particular this is linear in c when \(c=\Omega(N)\). This does not establish that a given fractional circumference holds, nor that any of the lengths is a power of two.

# Switching one four-contact middle excludes two or three high branches

29 December 2026 UTC. Finite proof at the actual two-defect comparison M. This uses the [two-free cut calculation](tight_two.md) with its prior small inputs, and the [large-middle exclusion](four_high_two_free.md). The new argument needs no enumeration of cliques or upper bound on any high branch degree. The use of a switch at one middle is related to [one high](one_high.md), which has a different, one-defect setting.

**Theorem.** At a least two-defect graph with fewest edges second, if three monochromatic edges suffice in a maximum cut, **each side contains at least four high sites**. Any side with exactly four high sites forces all opposite high degrees to equal four. If just four high sites in the graph have even degree then each side contains **at least five** high sites.

All degrees in the argument are crossing degrees. At this maximum cut the high vertices are unchanged, no two of them are adjacent or have a common neighbor, and all their neighbors are cubic. There are at least two high sites per side. These statements use [the previous comparison](tight_two.md#application-to-a-maximum-cut-at-m). We show that if the branch side A has \(t=2\) or 3 high sites, an opposite high middle z of degree four is impossible. Such a z exists under that assumption by [the large-middle exclusion](four_high_two_free.md). The four-even conclusion then follows from the equal-degree count in that note.

## Binary data at a deleted row

Trim every high middle other than z to any three contacts. Name the four neighboring branches of z by \(I_0,\ldots,I_3\). Delete z. In the space on the remaining middle rows Y divide by the incidence triples at all branches still cubic, giving W. Call these triples ordinary. Denote the label of a row y by \(w_y\), and the sum of the two remaining labels at \(I_i\) by \(s_i\). Write \(U=\bigoplus U_j\) for the independent incidence coordinates at the t high branches, and \(\phi:U\to W\) for the label map. Write \(P=\phi(U),\ C=\ker\phi\) and \(k=\dim(W/P)\).

We recall the relevant counts and give the cut checks here. The ordinary triples are independent by the physical incidence test. Indeed a dependence uses the selected triples at their full degrees, with row occupancies zero or two. Their projection would be a smaller graph with minimum degree three and all cycles lifting at twice their lengths. With D the dimension of U, the same count as in [deleting one high middle](four_high_two_free.md#deleting-one-high-middle) gives
\[
               \dim W=D-2t+6,\qquad \dim C=2t-6+k .
\]
For any triple i,j,l, the two differences \(s_i+s_j,s_i+s_l\) span \(W/P\) modulo P. Indeed restore z with just those three neighbors. In the row quotient, z equals their common label, imposing exactly those two relations. The high coordinates span the resulting quotient by [full row rank at a final trim](tight_two.md#application-to-a-maximum-cut-at-m). Thus \(k\le2\).

Adjoin a dummy bit in each high block so that it is represented by an even set of symbols. A **bad block** is a two-element set, called an edge. It corresponds to one or two chosen incidences. For an element in P a lift means any representative in U.

* Every nonzero element of C and every lift of \(s_i+s_j\) for distinct indices have at least three bad blocks.
* Every lift of \(\alpha=s_0+s_1+s_2+s_3\) has at least one bad block.
* Call a row ordinary for this next test if it is not adjacent to any high branch. Let L be either the label of such a row or the sum at any bivalent branch after deleting z. Then every lift, whenever it exists, of
\[
                         L,\qquad L+s_i+s_j\quad(i\ne j)
\]
has at least two bad blocks.

For the first assertion, correct the indicated incidence parities with ordinary triples. A pair of \(I_i\)'s uses its two remaining edges each and is repaired at z. Two possible bad high sites are the allowed free branches with disjoint neighborhoods. For the second, use all four \(I_i\)'s, pairing only two of them at z and paying two deficits on the other two. For the third, the row label leaves one odd row where an incidence can be dropped. A bivalent branch sum uses both its remaining incidences and leaves one loss. If it is one of the \(I_i\)'s, cancel repeated indices and pair two of the three at z if three occur. This still leaves one loss. A single bad high site can be paid in addition, pruning a leaf if necessary. The row test cannot be empty after pruning since either a repaired pair or an ordinary triple was necessary at a row not seeing any high branch. The other tests likewise keep a nonempty selection. These impossible projections use the order below M and the true private two-edge lifts of [tight incidence](tight_two.md#controlled-binary-labels).

In the final trim restoring any three of the four neighbors, the same tests apply in the new quotient, with its new kernel of dimension \(2t-4\). In particular the labels of all rows not seeing a high branch and the sums at all bivalents have at least two bad blocks **in every lift**, and the sum of a row label and the sum at a bivalent have at least one when the bivalent has nonzero incidence. For the last claim, if all high blocks are good, use this bivalent and make the indicated row odd, then drop an incidence. A possible leaf consumes the two deficits and can be pruned. The only edge at issue in the use below is the omitted edge at z, so the bivalent is not incident to the row.

## Two useful plane facts

When \(t=3\), any final trim has a plane kernel whose nonzero words have **three** bad blocks. In each block its image is therefore all three edges of a triangle together with zero. Use common plane coordinates \(c\in\mathbb F_2^2\); write \(\psi_j(c)\) for its image in block j.

Consider a translate of this plane having at least two bad blocks on every word. In block j write the value X at direction zero as \(\psi_j(a_j)\) plus its outside subset, toggling the full triangle as well if the outside size is odd. This is a linear coordinate description. When the outside size is zero or one, there is an edge at exactly the three directions other than \(a_j\). With two outside symbols it occurs at \(a_j\) alone, and otherwise never. The three block scores have to sum to at least eight. Thus every outside size is at most one and the three missing directions \(a_j\) are distinct.

Here is a linear separation consequence in the final quotient \(U/C_{\rm trim}\). Let \(\alpha'\) be any element having at least one bad block in **every** representative. Call an element good for this paragraph if it has at least two bad blocks in every representative. There is a linear functional \(\ell\) with
\[
                  \ell(X)=1
            \qquad\text{whenever both }X,\ X+\alpha'\text{ are good}.       \tag{1}
\]
Indeed each \(a_i+a_j\) descends to the quotient. If any such coordinate takes a nonzero value v on \(\alpha'\), choose the linear functional on that plane vanishing exactly on \(\{0,v\}\). The two translated coordinates on good elements are nonzero, proving (1). If all these coordinates vanish on \(\alpha'\), take its representative with all three \(a_i=0\). Some block there is an edge, necessarily two outside symbols because its triangle coordinate is zero. Good elements translated by it have precisely one outside symbol there on either side. Parity of that outside size proves (1).

For \(t=2\) the final kernel is zero. Every good element is a pair of edges. At a block where \(\alpha'\) is an edge, intersection parity with that edge proves (1), since an edge translated by another edge is an edge only if they intersect once.

## Two remaining dimensions

Suppose \(k=2\), as necessarily when \(t=2\). The images of the four \(s_i\) in \(W/P\) are all four points of the plane since every triple spans affinely. Hence \(\alpha\in P\). The four possible final quotients identify with P by four retractions fixing P pointwise. In more detail take \(r=s_1+s_0,\ v=s_2+s_0\) as lifts of plane coordinates. The retractions set
\[
                  (r,v)=(\epsilon\alpha,\eta\alpha)
                        \qquad(\epsilon,\eta\in\mathbb F_2).
\]
Indeed the three retained \(s_i\)'s become equal in each quotient. Their common value is the label of z, and the fourth value is the corresponding bivalent sum. Their difference is \(\alpha\), which has at least one bad block in every lift. Both values are good by the final-trim tests.

Use (1) with \(\alpha'=\alpha\) in P. A row \(y\in Y\) with nonzero plane image has no high branch neighbor, so its four evaluations are good. They include both a value and its translate by \(\alpha\). Thus the linear functional from (1), applied after the default retraction, is one at every such row. It is also one at every \(s_i\).

In each ordinary triple the three labels sum to zero, so at most two have nonzero plane image. If two do, their images coincide. Of the two rows summing to any \(s_i\), at most one has nonzero image since the functional sums to one. In particular all three nonzero plane values occur as actual row images, since they occur among the \(s_i\).

The three indicator functions of these nonzero classes of rows are now independent. Each annihilates every ordinary triple and vanishes at every high contact. They give three independent functionals on the two-dimensional \(W/P\), impossible.

## Zero remaining dimensions

Only \(t=3\) remains. If \(k=0\), then \(\phi\) is an isomorphism. In each block the four \(s_i\) have all their pair differences edges. Translate the first to zero. The remaining three edges are distinct and intersect pairwise, so they form a star or triangle. Their sum is a four-set or zero. Thus the lift of \(\alpha\) has no bad block, a contradiction.

## One remaining dimension

Suppose \(k=1\) with \(t=3\). The four \(s_i\)'s split two and two modulo P since every triple spans the quotient affinely. Number them so \(s_0,s_1\) have zero image and \(s_2,s_3\) have image one. Let c generate the one-dimensional kernel C. Choose lifts \(d,e\) of \(s_0+s_1,s_2+s_3\) respectively. The three words \(c,d,e\) are independent, since all lifts of each pair difference and of \(\alpha\) must have an edge. In every block
\[
                         c,\ d,\ c+d,\ e,\ c+e
\]
are edges. Thus \(c,d\) span a triangle and \(c,e\) span a triangle there.

Use the retraction \(\pi:W\to P\) killing \(s_0+s_2\). For each label L in the third test at the deleted row, take a lift X of \(\pi(L)\). In each block use
\[
                   \chi_j(L)=\langle X_j,c_j\rangle ,
                 \qquad \chi=(\chi_1,\chi_2,\chi_3).
\]
This gives linear functions on W, independent of the lift since \(c_j\) has even size. We have \(\chi(s_2+s_3)=111\) since each \(e_j\) meets \(c_j\) once.

**No physical row has \(\chi=111\).** For a row with image zero outside the high contacts, all four words \(X+s c+t' d\) have at least two bad blocks. The plane observation gives three different missing points \((s,t')\). At each missing point the block value is either empty or a four-set containing the triangle. In particular its dot product with \(c_j\) is zero. Thus the \(t'\) coordinate of the j-th missing point is \(\chi_j\). All three cannot have \(t'=1\). A row at a high contact has a lift supported in one high block and also cannot have \(\chi=111\). For image one the same plane argument applies as part of the following stronger assertion.

**Two possible values for image one.** For any L from the third test with image one, including \(s_2,s_3\), every word in
\[
                  X+s c+t' d+u e,\qquad s,t',u\in\mathbb F_2          \tag{2}
\]
has at least two bad blocks. The four offsets before lifting are precisely the four index pairs with one index of either kind. Each fixed-u face and each fixed-\(t'\) face is a triangle-plane test as above. Each block therefore misses exactly two points of the cube, the two different in both \(t'\) and u. The three pairs of missed points are disjoint. For each point missed by block j,
\[
                          t'+u=\chi_j(L)
\]
by taking the dot product with \(c_j\).

The j-th pair has difference \((\lambda_j,1,1)\) depending only on the block. To see this, within the block the edges d and e each consist of one of the two symbols in c and one external symbol. Of the two sets \(d+e\) and \(c+d+e\), exactly one is an edge, the other empty or a four-set. At a missed point the block value is empty or a four-set containing **both** triangles of \(c,d\) and \(c,e\). If the external symbols differ, the union of the triangles has four symbols, so the two missing values differ by zero or the full four-set. If the external symbols coincide, the difference is supported on their common triangle since it is \(d+e\) or \(c+d+e\). Two distinct allowed missing values cannot have such a difference: a nonempty one has a fourth symbol off that triangle. In either case the difference is the nonedge. Thus \(\lambda_j\) chooses the nonedge in \(d_j+e_j+\lambda_j c_j\).

The three \(\lambda_j\) are not identical, since neither lift of \(\alpha\) can have zero bad blocks. Name the blocks so \(\lambda_1=\lambda_2\ne\lambda_3\). The three missing pairs lie in the two planes \(t'+u=0,1\). Two disjoint lines in the same four-point plane have the same direction. A pair in block 3 therefore cannot lie in the plane of either other pair. This proves that the only possible values of \(\chi(L)\) at image one are \(001,110\).

An ordinary triple meets either zero or two rows of image one. In the latter case both have the same \(\chi\), since otherwise the third row would have value 111. The two class indicators on the rows of image one therefore annihilate every ordinary triple, and vanish at all high contacts. Since \(\dim(W/P)=1\), at most one class occurs. But \(s_2,s_3\) each sum one row of image one and one of image zero. The latter cannot have \(\chi=111\), so each sum has the same \(\chi\) as its image-one row. This contradicts \(\chi(s_2+s_3)=111\) and proves the theorem.

## Independent finite controls

The [algebra controls](check_switched_high_cut.py) and [receipt](check_switched_high_cut.txt) test the local triangle and repeated-direction calculations, the TTN color obstruction used in [the earlier step](four_high_two_free.md), the missed pairs in the cube, and the final-trim translated-label test on two outside symbols per block. They are not used as hypotheses of the arguments.

A separate [clique check](check_two_high_cut.py) and [receipt](check_two_high_cut.txt) exclude the two-by-two degree-four case directly, independently of the switch. Here is its scope.

Use [the two-high label argument](tight_two.md#two-high-branches) after trimming every opposite high row. Apart from the eight high-neighbor row labels, there are \(n-2\) distinct pairs of edges on two five-symbol sets, with n the number of branches, and \(n\le18\). Any distinct pair of these records must intersect in exactly one symbol in at least one block. They include the private formal rows added at bivalent branches in the cited proof.

Each high-neighbor row has two further incidences at ordinary branches. These give sixteen incidences. An ordinary branch seeing two such rows must see one at each high, by square exclusion. There are at most two such branches: two disjoint pairs of rows would give an eight-cycle through the high sites, and the distinct pairs form an intersecting family of edges in a bipartite graph. They have a common end, with only two incidences available. Thus \(16\le n-2+2=n\). Every one of the ordinary branch triples sums to zero after including any formal row, and no four- or eight-cycle can involve a formal row of degree one.

For each \(n=16,17,18\) the script partitions the candidate records by their first edge. A fiber is an intersecting family of second edges, of size at most four. Fibers on disjoint first edges are disjoint and their union is intersecting. Retain a largest size vector under the 120 permutations of the first symbols. Choose a least representative of each next fiber under permutations of the second symbols fixing the earlier fibers. These choices are made **before** prescribing either dummy symbol, and both dummies are then tried freely. The two high stars give the eight single-edge coordinate labels through the respective dummies. Finally require each high-neighbor row to have two additional incidences in triples of distinct labels summing to zero. Search on the unfilled row with fewest choices, disallowing four- and eight-cycles after each addition. No completion survives even without asking for all the degrees of other rows. This is a finite supplementary exclusion, restricted to degree four at the two high branches.

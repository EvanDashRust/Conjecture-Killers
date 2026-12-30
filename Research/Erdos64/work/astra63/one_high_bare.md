# One high site forces degree four without a restored pair of sockets

30 December 2026 UTC. A finite proof for a physical bipartite four-defect graph. In contrast to the [genuine-defect calculation](one_high.md), the four bivalents can be split 2–2 or 0–4, and there is no requirement that any two of them can be repaired by a common outside apex.

## Statement

Let W be a finite simple bipartite dyadic-free graph of minimum degree at least two with exactly four bivalents, independent high sites (degree at least four), and the [one-free incidence license](capacity_stars.md#physical-license-for-a-free-branch) in both directions. Also assume the same license on the smaller physical projections used in [the subcubic test](capacity_rainbow.md). It suffices for W to have order at most the one-defect minimum N. Alternatively it suffices that there is no smaller unrestricted minimum-degree-three witness than W.

If one part A has a unique high site h, then **its degree is four**. Consequently either the parts have equal size and each has one high of degree four, or A is smaller by one, its opposite part B has two highs of degree four, and all four bivalents are in B.

In particular the assertion concerns the actual graph after high–high edges have been trimmed away when this can be done without changing the deficits. No conclusion about the degree before trimming is needed.

## 1. Quotient and simultaneous controls

Write \(D=d(h)\), \(\Delta=|A|-|B|\), and use binary vector spaces. The [two orientations at equality](capacity_stars.md#application-to-four-units-of-deficit) give the following facts.

* There are \(2+2\Delta\) bivalents in A and \(2-2\Delta\) in B, with \(\Delta\in\{-1,0,1\}\).
* Each high site has only cubic neighbors, and no two high sites have a common neighbor. There is a high site on each side by [the rainbow reduction](capacity_rainbow.md).
* All high sites of B have degree four by the same simultaneous-star test with one high branch on A. Their number k satisfies \(D=3+\Delta+k\), by the degree sum.

Call A the columns and B the rows. Delete the k high rows, writing Y for the remaining rows. The four column neighbors of a deleted row j are \(I_{j0},\ldots,I_{j3}\). Form V from the binary space on Y by quotienting by the incidence vectors of the columns still cubic. These are independent, since a dependence would give a nonempty physical projection with full branches and zero or two incidences per middle. Write \(y_w\) for the image of a row w, \(p_1,\ldots,p_D\) for the images of the neighbors of h, and \(T_{ji}\) for the sum of the two remaining row images at \(I_{ji}\). Then
\[
                       \dim V=3+\Delta+3k=D+2k.
\]

The D named p's together with two differences spanning the differences on any chosen triple of each four \(T_{ji}\)'s form a basis. A dependence would select incidences at h, zero or two of the I's at each deleted row, and some of the still cubic columns. Restore each selected pair through its own row. The selected incidences at Y can be made even by precisely the quotient relation. Only h is allowed to be low, impossible. This also proves the distinctness needed for every chosen triple.

Use
\[
 r_{j1}=T_{j1}+T_{j0},\qquad r_{j2}=T_{j2}+T_{j0},\qquad
 \alpha_j=\sum_{i=0}^3 T_{ji}.
\]
The other three choices of triple replace the basis pair \(r_j\) by \(r_j+\sigma_j\alpha_j\), with \(\sigma_j\) any two-bit column. Reorder the controls so
\[
                \alpha_j=L_j+\sum_{i<j}d_{ji}r_i,\qquad
                        L_j\in P=\langle p_1,\ldots,p_D\rangle .          \tag{1}
\]
Here every \(d_{ji}\) is a binary row of length two. For completeness, draw an arrow from any block used in the initial expansion of \(\alpha_j\) to j. In a shortest directed cycle, including a loop, each member involves just its predecessor among the cycle members. At each member change one coordinate used by its successor. Modulo all unchanged coordinates, including P, the sum of these changed coordinates is zero. This contradicts the simultaneous basis condition.

For any fixed controls \(\sigma\), evaluate in P by the triangular substitutions
\[
                                  r_i=\sigma_i\alpha_i .                 \tag{2}
\]
They correspond to restoring each deleted row with any three of its four incidences. The retained three T's at each site have a common evaluated value, precisely the label of the restored row.

Identify P with even subsets of the \(D+1\) symbols \(0,1,\ldots,D\), using \(p_i=\{0,i\}\). Call a two-element set an edge. Define the four **low labels** to be the row labels at bivalent rows, and the sums of the two adjacent row labels at bivalent columns. In every evaluation the following are edges:
\[
     y_w\ (w\in Y),\qquad T_{ji}\ \text{for all }j,i,\qquad
                       \text{the four low labels}.                       \tag{3}
\]
Indeed for an ordinary or restored row label of coordinate weight zero or at least three, use those incidences at h and some cubic columns after restoration to give just one odd row. This follows from the quotient and the basis property. Drop any one selected incidence at that row. The projection is nonempty and only one branch can be low. For a bivalent column sum with such a weight, use that column and make all rows even instead. Its two incidences already witness nonemptiness. These arguments apply to a trimmed bivalent column at an omitted contact as well, proving the assertion for the fourth T. We used only the full-trim projection at each evaluation.

The ordinary cubic triples sum to zero. Pad every other nonhigh column with two remaining neighbors by its sum label, including all columns \(I_{ji}\). Each such triple also sums to zero. Thus in every evaluation **each triple is a triangle of three distinct edges**. Every \(y_w\) belongs to at least one triple since each row in Y has at least two neighbors, at most one of which is h.

## 2. A control cannot shift by an edge

Fix all choices in (2) except one at j. The evaluated value \(J\) of \(\alpha_j\) is independent of that choice. Each label Z varies in the form
\[
                        Z_0+(a_Z\sigma_j)J
\]
by linearity of the later substitutions, where \(a_Z\) is a two-bit row. Assume \(J\ne0\). In a given evaluation it is the difference between the fourth and common T values, so it is either an edge or a four-element set.

Suppose it is an edge. Every responsive label in (3), meaning \(a_Z\ne0\), must give an edge meeting J once, since adding J still gives an edge. These edges belong to a bipartite graph on the symbols, cut by J. Hence in any of the triangles above, all three labels cannot be responsive. Their coefficient rows sum to zero. Any nonzero coefficient there occurs exactly twice.

Fix any nonzero two-bit row a. On Y assign bit one precisely at labels having coefficient a. This defines a **linear functional on V**, since each original unpadded cubic triple has even bit sum. On any padded label its value is just the indicator for coefficient a, by the same triangle rule. It vanishes on P. At all other deleted rows the retained three T's have identical coefficient, so the functional kills the two retained differences at every such row. By (1) it therefore kills \(\alpha_j\), using the fixed substitutions at earlier rows. But the four coefficients on \(T_{ji}\) are all distinct: relative to \(T_{j0}\) the three differences are \(r_{j1}, r_{j2}, r_{j1}+r_{j2}+\alpha_j\). Thus exactly one of those four labels has coefficient a. This gives value one on \(\alpha_j\), a contradiction.

Every nonzero shift is consequently a four-element set.

## 3. Different four-element sets cannot interact

First vary two controls \(i<j\), with the others fixed. Suppose changing the first toggles the shift at j from J to \(J+I\), where I is the nonzero shift at i. We claim \(J=0\) or \(J=I\). Otherwise I, J and \(I+J\) all have size four, so \(|I\cap J|=2\).

With these fixed other controls the coefficient row describing responsiveness to j does not depend on the choice at i. This follows by eliminating the later substitutions first. At \(\sigma_j=0\), a label responsive to j gives an edge e contained in J before the change at i. Its new value is either e or \(e+I\) and must be contained in \(J+I\). In the first case \(e=J-I\), the two-element difference of sets. In the second case \(e=J\cap I\) since e and \(e+I\) are both edges. Thus all labels responsive to j, at the first choice and \(\sigma_j=0\), are among just two **disjoint** edges. No triangle can use two such labels, whereas a nonzero coefficient row in a triangle requires at least two responsive members. This is impossible. Some Y label must respond, since Y spans V and \(r_j\) varies by the nonzero J. This proves the claim.

We spell out the resulting grouping. Call i effective if \(\alpha_i\) is ever nonzero under (2). For each effective i there is a fixed four-set \(J_i\) with \(\alpha_i\) always zero or \(J_i\). Controls with the same \(J_i\) form one group. In (1), an effective predecessor with nonzero coefficient can only belong to the same group. An ineffective control has no effective predecessor with nonzero coefficient.

For induction suppose this proved at all indices before j. The evaluation of \(\alpha_j\) is \(L_j\) plus one contribution per earlier group J. Such a contribution is a bit times J and depends only on choices in that group. Whenever a nonzero coefficient from an effective member occurs, this bit takes both values. In fact take the last such member i in the group, activate it by earlier choices and change \(\sigma_i\) to toggle the indicated bit. There are no later contributing members in that group, and the other groups are unaffected. The two-control claim now says that the resulting two values of \(\alpha_j\) are 0 and J, whatever the choices in other groups. This excludes a second distinct contributing group and puts \(L_j\) in \(\{0,J\}\). If no group contributes the shift is constant. This proves the induction. It also proves that the value of an effective shift depends only on its own group.

Set the variables \(r_i\) of ineffective controls to zero in the formal expansions in V. Every label in (3) can then involve coefficients of the remaining r variables in at most one group. Indeed two such groups I,J would permit independent toggles by I and J as just proved. The four values \(e,e+I,e+J,e+I+J\) cannot all be edges. The two edges \(e,e+I\) would have to be contained in J while covering I. A label with one such group J consequently has its constant part an edge inside J.

For an effective control j in group J all four labels \(T_{ji}\) have their constant parts inside J and can use only variables of this group after the indicated restriction. Indeed fix the group so its shift is J. The four T labels are all contained in J, since the common and remaining edges are complementary there. Another group's nonzero coefficient would allow a toggle by a different four-set while both edges remain in J, impossible. The assertion about constant parts follows as the only remaining toggles are by J itself.

## 4. A free row and four low bits

Now take an arbitrary linear functional on V. Its values on \(p_i\) form a binary column p of length D. Denote its scalar pairs on the \(r_i\)'s by R, setting all ineffective pairs to zero. Until further notice these scalar pairs are **free variables**, without the restriction (2). Use the values of the four low labels as linear forms \(Z_1,\ldots,Z_4\) in p and R. For each deleted row j let \(F_j\) be the binary indicator that its four T labels evaluate on the functional to a word of weight zero, three or four. It has degree at most two, using one plus the sum of those four bits plus their six pair products. At an ineffective row \(F_j=1\) automatically since \(\alpha_j\) and \(r_j\) both vanish, making the four bits equal.

Suppose there is an effective control and choose any one of them as the free row f. Define
\[
 M_f(p)=\sum_R\ \prod_{\nu=1}^4(1+Z_\nu)
                        \prod_{j\text{ effective},\ j\ne f}F_j .          \tag{4}
\]
Then
\[
               M_f(0)=1,\qquad M_f(p)=0\quad\text{if }|p|=2.              \tag{5}
\]
To see this, use rows as branches. Select each Y row whose label has value one, with its full incidences. At each deleted row choose precisely the incidences indicated by its four T values. Every \(I_{ji}\) has even count, every ordinary cubic column has even count, and the low bits ensure that any bivalent column has even count and that no bivalent row is selected. At h the count is zero or two in these tests. Thus every used column supplies exactly two contacts. All branches except possibly f are full. For a nonzero functional some Y row is used, as its labels span V. The one-free license now leaves only the zero assignment, proving (5).

The degree of (4) is at most two. More precisely it factors into the individual \(1+Z_\nu\) for low labels without an effective group, and a factor for each effective group J. The latter sums over that group's R pairs the product of its indicated \(F_j\)'s and its own low factors. This is a factorization of ordinary functions by disjoint summation variables, by §3. Each factor is one at the origin, by (5). With \(m_J\) low labels using group J, its degree is at most
\[
                              m_J-2\mathbf1_{f\in J},
\]
where \(f\in J\) means f is in that control group. Indeed summation kills every monomial missing a bit of that group's R pairs. Every group factor depends on p only through edge evaluations on the corresponding four symbols, with symbol 0 given the fixed bit zero. As f can be chosen in any effective group, each \(m_J\ge2\). Hence there are at most two groups.

## 5. The degree bound

If there are two groups, the free one's factor is constant and the other contributes a quadratic function of edges on a single four-set. The same description holds with one group and four responsive low labels. With one group and two or three responsive low labels, (4) instead factors into two affine linear functions equal to one at zero, allowing a constant factor.

In the affine-product case the two linear parts must give different two-bit tags to any two of the D coordinate vectors, by (5). Thus \(D\le4\).

In the single-four-set case at most one tested symbol lies outside the four-set, again by (5). If \(D>4\), this forces \(D=5\) with the four-set containing four tested symbols and omitting the anchor 0. The function on these four bits is invariant under their simultaneous complementation. It vanishes at weight two and, by pairing with the single outside tested symbol, at weight one. It therefore vanishes at weight three as well. It is the indicator of all four bits being equal. Fixing one to zero gives the three-bit indicator of the origin, of degree three, impossible.

Finally suppose there are no effective controls. Take the last row f as free, set all earlier R pairs zero, and allow the last pair arbitrary. All earlier rows are good for every p and this last pair, since their four T values are equal by (1). The map from the last pair to the four low bits at \(p=0\) must have rank two by the same physical projection as in (5). Modulo that two-dimensional image the four low bits at the D coordinate vectors of p must be distinct, or the pair could cancel a weight-two choice of p. Thus again \(D\le4\).

This proves \(D=4\). Now \(k=1-\Delta\ge1\), giving the stated possibilities. No outside path between any two bivalents was inserted in the proof.

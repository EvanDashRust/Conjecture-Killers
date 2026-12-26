# A single high vertex on one side forces a single high vertex on the other

This finite argument uses both the rank of a binary incidence space and the positions of its changing edge labels. It does not pass to larger counterexamples.

Take a [genuine defect with nonadjacent neighbors](terminal_comparison.md#two-matchings-and-a-disjoint-alternative-at-a-genuine-defect) at the one-defect minimum \(N\). Write \(q\) for the defect and \(s,t\) for its neighbors. Suppose the exterior \(X=H-\{q,s,t\}\) is bipartite. Use the earlier coloring with red sockets \(a,c\) and blue sockets \(b,d\), attached as \(a,b\) to \(s\) and \(c,d\) to \(t\). Thus \(X\) has equally many vertices \(n\) on each side. The sockets are bivalent, every other vertex has degree at least three, and the high sites (degrees at least four) are independent.

**Theorem.** If one part has just one high site, then both parts have just one, and their degrees are four.

The proof is independent of all computed graph classifications. It uses the elementary [one-column comparison](high_opposite.md). The remaining degree-four case has the [earlier four-pole extraction](bipartite_exterior.md), a separate computational result.

## Free choices at all high rows

Say \(h\) is the only high red site, of degree \(D\). Use red columns and blue rows. By [the one-column theorem](high_opposite.md) all high rows have degree four. Write \(u\) for their number. Equality of total degree excess gives \(D=u+3\). On either side each neighbor of a high site is cubic and no two high sites have a common neighbor, by the [equality argument](high_opposite.md#projection-and-equality).

We repeatedly use that selecting incidences in \(X\) with row occupancies zero or two and all used columns of degree at least three except possibly one is impossible. Pair the incidences through their rows. The resulting graph is simple by square exclusion and every cycle lifts to twice its length. Delete a possible leaf at the one exceptional site to get the contradiction to \(N\). The colors may be exchanged.

Delete all \(u\) high rows. Use the vector space \(W\) over \(\mathbb F_2\) on the other \(n-u\) rows, factored by the incidence vectors of the \(n-3-4u\) columns still cubic. These vectors are independent by the projection argument. Thus \(\dim W=D+2u\). Denote the remaining row labels (images of coordinate vectors) by \(y_v\). The labels of the \(D\) neighbors of \(h\) give \(D\) coordinate directions, called \(p_1,\ldots,p_D\). Use \(P\) for their span. Let \(A,C\) be the sums of the two row labels at \(a,c\) respectively.

Each deleted row \(j\) had four neighboring columns \(I_{j0},I_{j1},I_{j2},I_{j3}\). Write \(T_{ji}\) for the sum of the two remaining row labels at each such column. Choose **any three** of the four indices at each row. The \(D\) coordinates above, together with two independent formal differences on each chosen triple, are a basis of \(W\). Indeed, a nonempty relation gives some subsets of incidences at \(h\), and either zero or a pair of the \(I\)'s at each high row. Select the corresponding retained incidences, then use cubic columns to make every remaining row even. Via the deleted high rows restore the indicated pairs of columns. Only \(h\) could be low, which contradicts the projection. This proves independence, including that of the \(D\) named coordinates.

Take as default the triple \(0,1,2\), and write
\[
  r_{j1}=T_{j1}+T_{j0},\qquad r_{j2}=T_{j2}+T_{j0},\qquad
  \alpha_j=\sum_{i=0}^3 T_{ji},\qquad
  \beta_j=T_{j0}+r_{j1}+r_{j2}.
\]
The other three choices of a basis pair in block \(j\) may be written
\[
               r_j+\sigma_j\alpha_j,\qquad
               \sigma_j\in\mathbb F_2^2,
\]
with \(\sigma_j=0\) denoting the default. For example omitting 1 replaces the first difference by \(r_{j1}+\alpha_j=T_{j2}+T_{j3}\).

The rows can be ordered so that
\[
       \alpha_j=L_j+\sum_{i<j}\delta_{ji}r_i,\qquad L_j\in P.       \tag{1}
\]
Here and below a coefficient of a pair \(r_i\) is a binary linear form in its two coordinates. To see the ordering, draw an arrow \(i\to j\) if \(\alpha_j\) uses \(r_i\). A shortest directed cycle, including a loop, has no other arrows between its vertices. At each cycle vertex \(i\) choose one coordinate used with coefficient one by \(\alpha_{\mathrm{succ}(i)}\), and change just that coordinate by adding \(\alpha_i\). Modulo the unchanged coordinates and \(P\), each changed vector is now the sum of its old coordinate and the preceding old coordinate. Their sum vanishes. This contradicts the basis assertion. A topological order gives (1).

For any \(\sigma=(\sigma_j)\) evaluate all forms in \(P\) by the triangular substitutions
\[
                         r_j=\sigma_j\alpha_j                      \tag{2}
\]
in increasing order. Call these the evaluations. Identify \(P\) with even subsets of symbols \(\{0,1,\ldots,D\}\), using \(p_i=\{0,i\}\). Call two-element sets edges. For every evaluation the images of
\[
                 A,\ C,\ A+C,\ \beta_j,\ \beta_j+\alpha_j         \tag{3}
\]
are edges. Here and below these expressions use the labels of the corresponding physical sites.

For verification, restore the high rows, retaining just the selected triple of incidences at each. In the row space modulo the columns now cubic, each restored row's label equals the common value on its three retained \(T\)'s. The omitted column has the fourth value. These two values are the evaluations of \(\beta_j,\beta_j+\alpha_j\) in some order. Indeed \(r_{j1},r_{j2}\) evaluate to multiples of \(\alpha_j\). In this quotient the \(p_i\)'s form a basis by the preceding argument. If the label of any physical row has coordinate weight zero or at least three, use the indicated incidences of \(h\) and some cubic columns to realize the singleton error at that row. Omit one selected incidence there, giving a forbidden projection. If a bivalent column sum has such a weight, include that column to make all rows even with at most one low column. This works also for \(A+C\) by including both \(a,c\) and adding the new projected vertex \(q\) with its two edges represented by \(a,s,q\) and \(c,t,q\). These repair the two bivalents and leave only \(q\) low. All supports are private, and even after adding \(q\) the order is at most \(n+1<N\). This proves (3).

## A quadratic from the opposite choice of columns

Use the basis coordinates \(p_i,r_{j1},r_{j2}\) also as binary variables. An assignment is a linear functional on \(W\). Write \(t_j=T_{j0}\) for this calculation. The four values at the \(I\)'s have the form
\[
         t_j,\quad t_j+r_{j1},\quad t_j+r_{j2},\quad
         t_j+r_{j1}+r_{j2}+\alpha_j .
\]
Call block \(j\) good if their weight is zero, three, or four. The binary polynomial equal to one in the good cases and zero otherwise is
\[
       F_j=1+r_{j1}+r_{j2}+r_{j1}r_{j2}
                       +\alpha_j(1+\beta_j).                       \tag{4}
\]
This follows by expanding one plus the sum of the four values plus their six pair products and using \(x^2=x\). If \(\alpha_j=0\), goodness requires both \(r\)'s zero. Thus every good assignment is obtained by some evaluation (2) followed by the assignment to \(P\).

For a fixed \(p\) sum over all \(2u\) remaining binary variables and set
\[
       M(p)=\sum_r(1+A)(1+C)\prod_j F_j
                \quad\text{in }\mathbb F_2.                        \tag{5}
\]
Only monomials containing all \(r\)'s survive. The degree of \(M\) is at most two. With the first two factors omitted, the degree is at most zero, and the constant is one. Indeed when \(p=0\) the unique good choice is \(r=0\), by (1). Also \(M(0)=1\).

If exactly two coordinates of \(p\) are one then \(M(p)=0\). In fact no good choice can have \(A=C=0\). To see this, use blue sites as projected branches. Select each remaining blue row whose assigned label has value one, using all its incidences. At each deleted high row \(j\), select the incidences for which the corresponding \(T_{ji}\) has value one. By goodness this row is unused or has at least three such incidences. Every red site now has count zero or two. This follows from the cubic relations, the two ones at \(h\), the conditions at \(a,c\) and the rule at each \(I_{ji}\). The projected graph has at most \(b,d\) bivalent. If both are used, restore them by including \(q\) with the private links through \(s,t\), just as for \(a,c\) above. In every case the two incidences at \(h\) guarantee nonemptiness. This contradicts the minimum.

The union \(G\) of the triangles with edges \(A,C,A+C\) over all evaluations consequently uses at least \(D-1\) of the \(D\) tested symbols \(1,\ldots,D\). Otherwise put the two ones on symbols it misses. A good choice exists by the constant sum following (5) and is an evaluation, so \(A=C=0\), impossible.

The triangle union is connected on its used symbols. Changing a single control \(\sigma_j\) changes each endpoint form by zero or the same \(\alpha_j\) evaluated at the earlier choices. This follows by linearity of all the later substitutions at fixed controls. Thus an edge of the triangle stays fixed. In particular if \(m\) symbols are used, the span of the triangle edges has dimension \(m-1\). This is the usual even-subset space on a connected graph, as sums along paths give every two-symbol set. Writing \(A_0,C_0\) for the default values obtained by zeroing all \(r\)'s, we obtain
\[
 \operatorname{rank}\{A_0,C_0,L_1,\ldots,L_u\}\ge m-1
                     \ge D-2=u+1.                                 \tag{6}
\]

Write the coefficients of the multilinear polynomial (5) as
\[
             M(p)=1+\sum_i l_i p_i+\sum_{i<k}B_{ik}p_ip_k .
\]
The pair tests imply
\[
                    B_{ik}=1+l_i+l_k.                              \tag{7}
\]
Thus its off-diagonal ones are the edges of a union of two disjoint cliques, allowing an empty clique.

## Why the quadratic cannot introduce arbitrary new pairs

Here is the exterior-algebra step, including the case where the \(\beta_j\)'s use variables later in the ordering (1). Work over \(\mathbb F_2\) with exterior products, written by juxtaposition. These products commute, and a repeated vector gives zero. Define
\[
                f_j=r_{j1}r_{j2}+\alpha_j\beta_j .
\]
Then
\[
     B=\sum_{i<k}B_{ik}p_ip_k
          =[r_{11}r_{12}\cdots r_{u1}r_{u2}]\,AC\prod_j f_j.        \tag{8}
\]
Indeed only terms of total degree \(2u+2\) with no repeated variable can contribute to those coefficients of (5). In (8) the square of a variable is zero, whereas (5) evaluated binary functions.

**Claim.** \(B\) lies in the span in \(\bigwedge^2 P\) of all evaluated triangle forms \(A(\sigma)C(\sigma)\).

Let \(\mathcal T\) denote this span, let \(L=\langle L_1,\ldots,L_u\rangle\), and put \(e=\dim\langle A_0,C_0\rangle\bmod L\), meaning the dimension of their images in \(P/L\). A four-symbol set \(J\) has an even-subset subspace \(P_J\) of dimension three. For this proof call it certified when
\[
             \bigwedge^2P_J\subseteq\mathcal T,\qquad
             \dim(P_J\bmod L)\ge e.
\]
For any initial segment of the controls, call a pair \(U,V\) of linear forms on its variables and \(P\) allowed if one of the following holds throughout its evaluations.

1. It is the terminal pair \(A,C\) with all later controls fixed.
2. Its two images are edges which are equal or disjoint. Whenever disjoint, their union is a certified four-set.

A product of an allowed pair on zero controls belongs to \(\mathcal T\). This is immediate for the first type and follows from equality or certification for the second. We will descend from \(u\) controls to zero.

**A full response in one block.** Suppose that in an allowed pair on \(j\) controls the two coefficient rows on \(r_j\) are independent. Fix an earlier evaluation with \(J=\alpha_j\ne0\). Each of \(U,V\) can independently be changed by \(J\) by varying \(\sigma_j\). The fact that an edge stays an edge after the change implies \(|J|=2\) or \(4\). The former is impossible. In fact the parity of intersection of the two edges is fixed throughout the four choices, one for terminal triangles and zero in type 2. If \(J\) is an edge, the second edge meets it once, so changing the first by \(J\) reverses this parity.

Thus \(|J|=4\) and the two edges and their complements lie in \(J\). For type 2 there is a disjoint choice, so \(J\) is certified. For type 1 the two chosen edges form a triangle in \(J\). Together with \(J\) they span \(P_J\). The four evaluated products include their product and give each of their products with \(J\) by subtraction. Hence \(\bigwedge^2P_J\subseteq\mathcal T\). Modulo \(L\) the terminal edges are always \(A_0,C_0\), giving the required dimension.

If \(\alpha_j\) evaluates to zero for every earlier choice it can be removed by elementary preprocessing. In increasing order, if \(\alpha_i\) is formally zero set \(r_i=0\) everywhere and omit \(f_i\), since \(f_i=r_{i1}r_{i2}\) already provides those variables in (8). This leaves the same evaluated terminal pairs and preserves the lower bound \(\operatorname{rank}(L)+e\ge u+1\) with the reduced number of blocks. After this operation any linear form evaluating identically to zero is formally zero. Otherwise take its last nonzero block coefficient and change that control with a preceding evaluation at which its \(\alpha\) is nonzero, using induction over the blocks. Thus whenever we need a nonzero earlier evaluation for a remaining \(\alpha_j\), one exists.

**The possible later coefficient.** Under the full response hypothesis just proved, \(\beta_j\) uses at most one later block \(r_k\). If it does, then
\[
                  \alpha_k\text{ has no coefficient in }
                           r_{j+1},\ldots,r_{k-1}.                  \tag{9}
\]
For this assertion fix an earlier evaluation with \(\alpha_j=J\ne0\) and set all controls from \(j\) on to zero. Denote the resulting values of \(\alpha_i\) by \(L_i'\) for every \(i\). They are a triangular transformation with unit diagonal of the \(L_i\)'s. At most two indices can have \(L_i'\in P_J\), since their number is bounded by
\[
            \dim(P_J\cap L)+(u-\dim L)
                 \le 3-e+u-\dim L\le2                              \tag{10}
\]
by (6). One index is \(j\). By (3) both \(\beta_j,\beta_j+\alpha_j\) always evaluate to edges in \(J\) for this earlier evaluation, even with arbitrary later controls. If \(\beta_j\) uses \(r_k\) with \(k>j\), changing just \(\sigma_k\) shows \(L_k'\in P_J\). This proves uniqueness. If \(\alpha_k\) used an intervening \(r_i\), switch \(\sigma_i\) so that the value at \(\alpha_k\) changes by \(L_i'\) and vary \(\sigma_k\) as well. Both possible \(\alpha_k\) values must lie in \(P_J\), giving a third index, impossible. This proves (9).

We need one more fact in the case of (9) when \(\alpha_k\) does use \(r_j\). Then \(\beta_k\) has **no** coefficient on any \(r_i\) with \(i>j,\ i\ne k\). Moreover for any earlier evaluation with \(\alpha_j=J\ne0\), its value \(\beta_k\) is an edge in \(J\) for every continuation.

Indeed, for fixed earlier choices, varying \(\sigma_k\) changes \(\beta_j\) by \(\alpha_k\) for a suitable change, as \(k\) is its only later coefficient. Thus \(\alpha_k\in P_J\) throughout. Fix all later controls and change \(\sigma_j\) to make \(\alpha_k\) change by \(J\), possible by (9). The two edges \(\beta_k,\beta_k+\alpha_k\) each change by zero or \(J\) by linearity, and exactly one changes by \(J\). That one must be contained in \(J\), and then so must the other, since their sum belongs to \(P_J\). This applies starting from any continuation. If \(\beta_k\) had a coefficient at a third index \(i>j,\ i\ne k\), setting every control from \(j\) on to zero and then changing just \(\sigma_i\) gives \(L_i'\in P_J\), contrary to (10).

## The exterior product descent

Here are the details to avoid assuming that a later coefficient can simply be specialized before taking (8). At step \(j\) each term has the form
\[
           \Xi\ \prod_{i\le j} f_i\ \prod_{k>j} g_k,              \tag{11}
\]
where \(\Xi\) is a binary sum of products of allowed pairs on \(j\) controls. Each later factor \(g_k\) has one of the forms

* \(f_k\) (unchanged),
* \(\rho_k\beta_k\) with \(\rho_k\) a nonzero linear form on \(r_k\) (single),
* \(r_{k1}r_{k2}\) (double).

All factors keep their original variables, without substituting earlier choices. For a single \(k\) we maintain this condition. If \(\alpha_k\) uses none of \(r_{j+1},\ldots,r_{k-1}\), then \(\Xi=\alpha_k D'\) for some linear form \(D'\) on the remaining variables and \(P\). Initially \(\Xi=AC\) and there are no later factors.

Write uniquely
\[
       \Xi=\Xi_0+r_{j1}D_1+r_{j2}D_2+c\,r_{j1}r_{j2},
                    \qquad c\in\mathbb F_2,
\]
with the coefficients using only earlier variables and \(P\). Expand (11) by these four summands.

1. For \(\Xi_0\), leave \(g_j=f_j\). Specializing \(\sigma_j=0\) preserves allowed pairs.
2. For \(r_{ja}D_a\), multiplication by \(f_j\) leaves \(r_{ja}\beta_j\) as a single factor and moves \(\alpha_jD_a\) into the earlier product. This product belongs to the required span since it is the difference of \(\Xi\) at \(\sigma_j=0\) and at the corresponding unit choice. It has the required divisor for the new single. For any previous single whose divisor is required after this step, \(\alpha_k\) was already a required divisor and has no \(r_j\) term. Taking the constant and linear coefficients above preserves divisibility in each of these first two steps.
3. If \(c=1\), some allowed pair in the sum has independent coefficient rows at \(j\). Apply the full response argument. No previous single can already require a divisor independent of \(r_j\), since that would force \(c=0\). Replace \(g_j\) by the double \(r_{j1}r_{j2}\) and move \(\alpha_j\beta_j\) into the earlier product. All \(r_j\) terms there vanish against the double.

In step 3 write \(\bar\beta_j\) for \(\beta_j\) with \(r_i=0\) for \(i\ge j\). The part \(\alpha_j\bar\beta_j\) is the product of \(\bar\beta_j\) and \(\bar\beta_j+\alpha_j\), an allowed pair of type 2 by (3) and certification. There is at most one more term \(\alpha_j\rho\), with \(\rho\) a nonzero linear form on the sole later block \(r_k\) of (9).

* If \(g_k\) is double, this term vanishes.
* If \(g_k=f_k\), multiplication by \(\rho\) leaves the new single factor \(\rho\beta_k\), moving \(\alpha_j\alpha_k^0\) into the earlier product, where \(\alpha_k^0\) sets \(r_j=0\) in \(\alpha_k\). There are no intervening terms by (9). This earlier product is the sum of the products \(\alpha_j\bar\beta_j\) and \(\alpha_j(\bar\beta_j+\alpha_k^0)\). Both come from allowed pairs of type 2, the latter by setting all controls from \(j\) on to zero except a suitable choice at \(k\). If \(\alpha_k\) has no \(r_j\) term the new product is divisible by \(\alpha_k\), as required. Otherwise the divisor condition at \(j-1\) does not apply to this single.
* If \(g_k=\rho_k\beta_k\) is single, a coincident linear form \(\rho=\rho_k\) gives zero. Otherwise \(\rho\rho_k=r_{k1}r_{k2}\), so change \(g_k\) to double. By (9) the divisor condition **before** the step gives \(\Xi=\alpha_kD'\). Hence \(c=1\) implies that \(\alpha_k\) uses \(r_j\). The extra fact after (10) now applies. Against the two doubles at \(j,k\), the remaining product \(\alpha_j\beta_k\) equals \(\alpha_j\bar\beta_k\) where \(\bar\beta_k\) sets all \(r_i,\ i\ge j\) to zero. The pair \(\bar\beta_k,\bar\beta_k+\alpha_j\) is allowed, since it consists of equal edges when \(\alpha_j=0\) and complementary edges in the certified four-set otherwise.

No other previous single needs a divisor at the new step in case 3, by the observation concerning \(c=1\). This proves the descent. At zero controls every remaining \(\Xi\) belongs to \(\mathcal T\). In (8) the other factors can contribute only a scalar to its coefficient, as they already have the total degree of the internal variables. The claim follows.

## Counting symbols and colors

In the tested coordinates \(1,\ldots,D\), a triangle form \(UV\) with \(U,V\) adjacent edges has coefficient one on each pair of its triangle not using symbol zero, and zero elsewhere. By the claim every pair with \(B_{ik}=1\) occurs in the triangle union \(G\). If symbol zero is unused, every degree in this binary coefficient graph is even, since it is a sum of triangles on the tested symbols.

Build \(G\) from the default triangle by releasing the controls in **decreasing** order, leaving all earlier controls zero. At step \(j\) each of the previous triangles can change only by toggling two of its edges by the same vector \(L_j\), since later controls stay fixed. If there is a nontrivial change, the toggled edges are both edges before and after it.

* If \(L_j\) has two symbols, each toggled edge meets those symbols in exactly one position. The change is the transposition of these two symbols in the triangle. If a new symbol appears it can be assigned the color of the old symbol it replaces. Its new neighbors are old neighbors of that symbol, and the two do not become adjacent. If no new symbol appears, assigning the two symbols distinct fresh colors suffices.
* If \(L_j\) has four symbols, any changing triangle is contained in them since its two toggled edges are contained in them. At most one symbol can be new. When one is new, it can be colored within four colors or the old palette if larger, since it has at most three old neighbors. If none is new, at most one additional color suffices, as three of the four already form a triangle.
* Other sizes cannot change the triangle.

At most one symbol is added per step, so \(m\le 3+u=D\). Since \(m\ge D-1\), at most one step fails to add a symbol. Consequently \(G\) has a proper coloring with at most four colors if \(m=D\), and at most six if \(m=D-1\). This counting uses the original list of controls, including any zero control removed in the algebra argument.

If all tested symbols occur then \(m=D\) and symbol zero is absent. The tested symbols are partitioned by (7) into two cliques in \(G\), each of size at most four. Each nonempty clique has odd size by even coefficient degrees. If \(D>4\), the only possibility is six in two triangles. But at \(m=D\) the \(u+2=D-1\) vectors \(A_0,C_0,L_1,\ldots,L_u\) are independent. Reduce modulo \(L\). The image of \(B\) is the nonzero product of the images of \(A_0,C_0\). Indeed restricting the binary assignment \(p\) to the annihilator of \(L\) forces \(r=0\) for all good choices in (5), so its quadratic part there is that of \((1+A_0)(1+C_0)\). This restriction of the exterior form is exactly reduction modulo \(L\).

Every edge that occurs in \(G\) has one of the three nonzero images of \(A_0,C_0,A_0+C_0\). The three edges of any triangle in \(G\) must take all three values since they sum to zero. Thus the two triangle forms making up \(B\) have identical images and cancel, a contradiction.

If a tested symbol is unused, it is alone in its clique. The other \(D-1\) form a clique. For \(m=D\) this gives \(D\le5\). At five the coefficient graph on the four used tested symbols is \(K_4\). Extend \(B\) to all symbols by the original representation \(p_i=\{0,i\}\). Each evaluated triangle form becomes the three edges of that triangle, including symbol zero if present. Hence the extension of \(B\) has even degrees and is supported on \(G\). Each of the four odd degrees of \(K_4\) must be repaired by its edge to zero. This forces \(K_5\) in a four-colorable graph, impossible.

There remains \(m=D-1\), missing one tested symbol \(w\) and symbol zero. The clique of order \(D-1\) is odd and has size at most six. Thus the only \(D>4\) possibility is \(D=6\), with the clique on a set \(R\) of five symbols. Every step must change at least one triangle, since otherwise the one non-growth step has no effect, leaving a four-colorable graph. Hence each \(L_j\) is the difference of two edges on \(R\). Both the unit assignment at \(w\) and the indicator of \(R\) vanish on \(L\) and on \(A_0,C_0\). Thus \(M\) is one at both. The first gives \(l_w=0\), so (7) gives \(l_i=1\) on \(R\). But then \(M\) on the indicator of \(R\) is \(1+5+\binom52=0\) in the binary field. This is the final contradiction. Therefore \(D=4\) and \(u=1\).

## Independent arithmetic controls

Run [check_one_high.py](check_one_high.py) with Python 3.10 or later and assertions enabled. It tests the exterior-product claim directly by evaluating the goodness table on binary assignments. It then sums over all internal choices, recovers pair coefficients by second differences at zero, and tests membership in the span of the evaluated triangle products. No steps of the exterior product descent are used for the arithmetic check.

~~~sh
python -B check_one_high.py
~~~

The test fixes the default triangle \(A_0=p_1,C_0=p_2\), uses one and two blocks with \(D=u+3\), lists default shifts up to permutations of the unused symbols, and for the second block uses either zero or a normalized first-coordinate coefficient on the first block. It lists compatible linear forms at the two terminal labels and at each \(\beta_j\), filtering by (3) and (6). Coincident internal truth tables are counted once per network. The [receipt](check_one_high.txt) records the number of direct coefficient tests. These are controls on synthetic data. There is no computer-assisted dependency of the written theorem on this calculation.

The final control demonstrates why simply omitting a later coefficient of \(\beta_j\) in (8) would be unsafe. In the two-block model set
\[
\begin{aligned}
  A&=p_1+r_{11},& C&=p_2+r_{21},\\
  \alpha_1&=p_1+p_2+p_3,&\alpha_2&=p_1+r_{12},\\
  \beta_1&=p_2+\epsilon r_{22},&\beta_2&=p_1+p_2 .
\end{aligned}
\]
For both values of \(\epsilon\) the edge conditions (3) hold, the rank in (6) is three and the terminal evaluations are identical. Direct evaluation of (5) gives quadratic part \(p_1p_2\) for \(\epsilon=0\), but \(p_1p_2+p_1p_3+p_2p_3\) for \(\epsilon=1\). These are masks 1 and 19 using lexicographic pairs on five coordinates. The example tests the algebraic replacement only. It does not satisfy all the graph conditions.

## Scope

All uses of \(q\) are physical and require the two shared pairs of length-two links described at the start. The general tight bipartite subgraph statement in the earlier notes does not supply these links. This proof has no asymptotic hypotheses. It still permits one degree-four site on each side and an arbitrary number of high sites when both parts have at least two. It does not assert that a least graph must have a bipartite exterior.

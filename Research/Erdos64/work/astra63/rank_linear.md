# Toward a linear price count

**Shutdown draft, 23 December.** Contributor argument saved for review. No independent audit of this extension is recorded. It is not used as an input to the main results.

Use the ordinary records, A, B, \(\Delta\), E and q of length_growth.md. The following results concern fixed price or grouped records unless noted. I take the physical inclusion (5) and the elementary equal-y and monotonicity checks from that proof.

## A density-sensitive preimage estimate

For a family D of \(n\ge1\) records let W be one plus the diameter of the x positions. Then
\[
       n \le C\big(1+\log(W/n)\big)\,|A(D)-\Delta(D)|.        \tag{1}
\]
Thus the preimage estimate of Section 3 loses **no factor growing with m** on a family with positive lower density of first tips in its own x window. This holds also for the virtual records in parity_virtual.md, with the same conclusion and an absolute change of constant.

Here is a proof. Write V for the difference set, \(v=|V|\). Translate x to start at zero, shifting A and B equally, and use precisely the suffix-minimum flags and last representatives \(f_1,\ldots,f_t\) of (6)–(7). The flags themselves cost at most v since A strictly increases there. Set \(x_{f_0}=-1,\ d_j=x_{f_j}-x_{f_{j-1}}\). For every unflagged i in this j block, the value
\[
                     B_{f_j}-2(x_{f_j}-x_i)\in V
\]
is distinct within that block. The relevant output interval is
\(I_j=[B_{f_j}-2d_j,B_{f_j}]\).
On each parity of j the rightmost subintervals \(J_j\) of length \(d_j/4\) in these intervals have disjoint interiors. This follows from \(B_{f_j}-B_{f_{j-2}}\ge d_j\) in the ordinary case and the same inequality with \(d_j/4\) in the virtual case. We have \(\sum_j d_j\le W\). Let \(n_j\) count the unflagged inputs here. Split into groups by
\[
                    2^{-a-1}<n_j/d_j\le2^{-a}
\]
for integers \(a\ge0\), ignoring empty blocks.

For a fixed group take a disjoint subfamily of its closed \(I_j\)'s by greedy decreasing length. The triples of the retained intervals cover the entire group. Since the \(J_j\)'s are disjoint on each parity, the total of all \(d_j\)'s in the group is at most an absolute multiple of the sum of the retained \(d_j\)'s. The retained intervals supply disjoint subsets of V of sizes \(n_j>2^{-a-1} d_j\), so the group contributes at most \(C v\) inputs. The groups with \(2^{-a}<n/(4W)\) together cost at most \(n/4\) by the sum of all \(d_j\)'s. The remaining number of groups is \(O(1+\log(W/n))\). This proves (1).

Consequently every ordered rectangle B with \(|Z+A(B)|\le q,\ |Z+\Delta(B)|\le F|Z|\), \(Z\ne\varnothing\), satisfies
\[
       |B|\le C F q\big(1+\log(W_B/|B|)\big).                \tag{2}
\]
This follows by the difference injection of length_growth.md. In particular a sequence of positive-density rectangles of diverging width with \(q=o(|B|)\) must have expansion by an unbounded factor for every eligible Z.

## A test using a later or earlier anchor

There is a useful stronger physical form of (5). Use any ordered list of disjoint rectangles \(D_1\prec\cdots\prec D_s\) in the strict order of the growth proof. In each one use no change or one inverted pair. Include also one strict ascending pair g,i in its own position among these rectangles, with all earlier rectangles preceding g and all later ones succeeding i. Then
\[
                  A_i-B_g+\sum_j\Delta(D_j)\subset E.
\]
The ordinary earlier swaps are as in (5). The later swaps are legal as well. Indeed an inverted pair with its two within-rail gaps deleted pairs the two left ends of the rails to the two right ends by a swap. The ascending pair connects the two left ends together and connects the two right ends together. The swaps on both sides preserve this latter matching without a detached cycle. Gluing the middle segment of P gives a single terminal path, omitting exactly the stipulated gaps. The choices are private by strict separation. This also works in one color and for virtual records interpreted with their physical corrections.

In particular, with any fixed ordered subfamilies \(D_1\prec\cdots\prec D_s\) and a strict final record g after them, write \(W_j\) for the sum of the diameters of the x and y coordinates in \(D_j\). For ordinary fixed price p one has
\[
  \sum_{j=2}^s |\{B_i:i\in D_j\}-\Delta(D_{j-1})|
                          \ \le\ 2|E|+O(s)                  \tag{3}
\]
when \(\Delta(D_{j-1})\) is restricted to its nonnegative part. More precisely the right side \(2|E|\) suffices with this restriction. The negatives can be handled too by separating zero from the nonzero-pair choices and using one common translation \(2p\), giving \(O(|E|)\) for the entire sum. Indeed the marks \(T_i=x_i+y_i\) in two rectangles at index distance two are separated by more than the whole intervening \(W_j\). A nonzero-pair choice before subtracting its price \(2p\) is in \([0,W_{j-1}]\). Therefore the translated sets \(A_g-B(D_j)+\Delta(D_{j-1})\), using only pair choices, are disjoint within each index parity. The versions using only zero are disjoint even without index parity. This proves the assertion. There is a symmetric estimate with a first anchor, \(A(D_j)+\Delta(D_{j+1})\).

For clarity, (3) is a statement about cardinality, so the reversal of sign of the entire set compared with the physical expression does not matter.


## A linear bound for disjoint windows admitting positive reversals

Here is a separate linear estimate. It does not lose a factor depending on the number of scales, the distribution of local prices or the order of the windows. A reversal may use a very long pair of rungs. Only its two **local gaps** need disjointness from the other work.

Take two disjoint intervals of P in order as rails. A record has one tip x on the first and one tip y on the second, joined by a proper ear of price p. All record interiors are disjoint. Suppose there are n units. Unit i comprises two records \(g_i,h_i\) with both tips strictly increasing within the unit. Its windows are the two closed rail intervals between the corresponding tips. Assume all first windows are disjoint, all second windows are disjoint, and
\[
             w_i=A_{h_i}-B_{g_i}>0,\qquad
             A_g=x_g+y_g-p_g,\quad B_g=x_g+y_g+p_g.
\]
No condition is placed on the permutation of the second windows relative to the first. Let k count lengths of simple paths with P's endpoints, including P itself. Then
\[
                               k\ge n/9.                    \tag{4}
\]
The statement also holds for lengths of P's prescribed parity when all records have a common saving color. In the ordinary setting neither maximality of P nor a cycle exclusion is needed once the displayed strict inequalities are supplied.

Any collection of units which already gives a positive independent switch on one rail only can of course be treated directly by adding its switches. The issue in (4) is that a two-ear reversal joins the two left ends of the two windows to each other and the two right ends to each other. Two such choices may detach a cycle. In particular it is not sufficient to declare the two projected intervals disjoint.

### Routing at a binary matrix

For a subproblem on a set of consecutive windows on each rail, use as boundary the four ends of the two rail intervals covering those windows. A straight routing S consists of two vertex-disjoint paths joining each rail's own ends. A reversal routing R joins the two left ends and joins the two right ends. Define saving as the total length of the old two rails minus the total new length of the two paths. We use only the windows, the two rails and the private rungs, and no connecting P segment between the rails. In particular S choices can be inserted in any disjoint pair of intervals while keeping the rest of a route, even if one of those intervals is traversed backwards. S choices add independently over any collection of disjoint window rectangles, irrespective of their relative order. Each single unit has a straight choice of zero and a reversal choice of gain \(w_i\).

For any number of disjoint window rectangles in first-rail order, let \(\pi_i\) be their second-rail ranks and let H be the symmetric binary matrix with diagonal zero and \(H_{ij}=1\) at inversions of this permutation. On rectangles indexed by J use R choices, and use S choices elsewhere. **If \(H[J]\) is nonsingular over the two-element field, the resulting routing is straight and has no detached cycle.**

Here is an elementary check of the criterion. Disregard all the straight substitutions, which preserve every exposed connection. Join the end of the first rail to the start of the second by a formal bridge, and consider the path order along the two rails. Without any detached cycles the two remaining ends would give a single path. A detached cycle exists exactly when one can color the intervening rail pieces by bits, constant on each joined component, with the path component colored zero and some bit nonzero. Every component has an intervening piece, allowing boundary pieces of zero length or inserting formal subdivisions for this test. The color changes by a bit \(\xi_i\) at the first window of each active rectangle, and by the same bit at its second window, since R joins the two preceding pieces and joins the two following pieces. The two preceding pieces have equal colors exactly when
\[
                  \xi_i+\sum_{j:\ {\rm interlaces}\ i}\xi_j=0.
\]
Indeed one occurrence of i and one occurrence of each interlacing j lie between the two preceding pieces, up to complete pairs. Starting with zero this is also sufficient. In the given order the system matrix is \(H[J]+\mathbf 1\mathbf 1^{\mathsf T}\), since interlacing means the same order on the two rails. Now use the bridge to the **end** of the second rail, traversing it backwards. The preceding piece at its window is now joined to the following piece at the first window, and interlacing is the inversion relation. The system becomes \(H[J]\xi=0\). If the latter matrix is nonsingular then so is the former. Indeed a kernel vector of the former satisfies \(H[J]\xi=\mathbf1(\mathbf1^{\mathsf T}\xi)\), and multiplication by \(\xi^{\mathsf T}\) gives \(\mathbf1^{\mathsf T}\xi=0\) since H is alternating. Both bridge tests thus give a single path. Only S of the three possible matchings is compatible with both bridges. This proves the criterion. The formal bridges are only for checking which boundary matching results.

We will use two elementary linear algebra facts. A symmetric matrix of rank r has a nonsingular principal submatrix on any row basis. Indeed the chosen columns span all columns too, so restricting the chosen rows to them preserves their rank. For an alternating matrix one can take a nested sequence of nonsingular principal sets of sizes \(0,2,\ldots,r\). Pivot on a nonzero off-diagonal pair and apply the same operation to its Schur complement, which remains alternating. Block elimination verifies the principal minors in the original matrix.

### A row rank bound for permutations without identical rows

Assume H has no zero row and no two equal rows. For **every** subset W of s rows, the rank of those rows on the full column set is at least \(s/3\). To see this, list W in first-rail order, and let \(p_1,\ldots,p_s\) be the induced permutation of the second coordinates among W. For the sums over the binary field of rows at consecutive positions i and \(i+1\), first restrict the columns to W and sort by their second coordinates. Each sum is the indicator of the open interval between \(p_i,p_{i+1}\) if \(p_i<p_{i+1}\), and of the closed interval between them otherwise. Its binary boundary vector on \(1,\ldots,s+1\) is
\[
                         e_{p_i+1}+e_{p_{i+1}} .
\]
The boundary map is injective, with zero extension past both ends. Each boundary coordinate occurs at most twice, once in each role. If b of these row sums are nonzero on W, they have rank at least \(b/2\). For example take a basis of the columns of their boundary matrix. Its supports have to cover all b rows, and each has size at most two.

The other \(s-1-b\) row sums vanish on W but are nonzero on the full columns by distinctness. Each is from a pair consecutive in first order and consecutive increasing in the second order within W. A column outside W can appear in such a sum only when its first coordinate is between the pair's first coordinates or its second coordinate is between their second coordinates. Each can happen for at most one such pair per coordinate. Thus the same column-support argument gives rank at least \((s-1-b)/2\) for these sums. Their span is in the kernel of restriction to W, so the two lower bounds add. Rounding up gives \(s/3\) for \(s\ge2\), and nonzero rows handle \(s=1\).

Consequently for any nonnegative weights there is a row basis carrying at least one third of their sum. Greedily take independent rows in decreasing weight order. At every weight threshold the selected rows above threshold span all rows above threshold. Apply the bound just proved and sum, or integrate over thresholds.

### Contracting the equal-row classes

Two units have equal rows of H precisely when they are increasing relative to one another, and the open interval of indices between them on one rail contains exactly the same units as the open interval on the other. In fact their mutual matrix entry must be zero, and the row sum at every other index detects belonging to just one of the open intervals. In particular their closed span is a contiguous set on both rails.

For each class of equal rows take its span from the first member to the last, allowing a singleton. These spans are laminar. If \(a<c<b<d\), with a,b equal rows and c,d equal rows, the two interval assertions give the same order for these four units on both rails. Moreover the open interval from a to c has the same members on both rails, by removing the part from c onwards of the first span using the second. Thus a,c have equal rows too. This rules out partial overlap of distinct classes.

In a subproblem with **no isolated unit**, meaning no zero row, take the maximal class spans as disjoint blocks. They cover all units and appear as whole intervals on each rail. The quotient permutation on the blocks has inversion matrix with no zero or repeated row. Indeed every class member of a block is increasing with every unit of its own block, and has constant relation to each other block. Thus a zero row or equal rows would already give such rows of the representatives before contraction. Equal rows of representatives in different maximal spans are impossible by construction.

Inside a block with t class members, those t units occur in increasing order, separated by \(t-1\) possibly empty gap families \(G_i\). Each gap is on corresponding intervals of both rails, and has no isolated unit in its **own** inversion graph. An isolated unit in the gap would be increasing with the entire block and have the same relations as the class members to all outside units, hence belong to the class. The gap families are strictly smaller subproblems.

### The additive lower bound in one block

For a subproblem D write \(f(D)\) for the number of obtainable straight savings minus one, counting zero and using the recorded rungs. Set \(f(\varnothing)=0\). Use only even savings if working in a prescribed parity. In one block put \(F=\sum_{i<t} f(G_i)\). It offers at least \(1+F\) straight choices, by taking independent straight selections in its gaps. It also offers at least
\[
                             t+F                              \tag{5}
\]
distinct reversal savings. The **addition** of F here avoids a loss at each depth in the contraction tree.

Write \(g_i,h_i\) for the two rungs at the i-th class member. Use \(g_i\) and \(h_t\) for a reversal, of saving \(u_i=A_{h_t}-B_{g_i}\). For \(i>1\) one can additionally use any straight choice inside the preceding gap \(G_{i-1}\). Both its rail intervals are retained, and each is entirely before the start of this reversal's omitted interval on the corresponding rail. For \(i=1\) use just \(u_1\). Let \(W_i\) be the total length of the two rail hulls of \(G_i\), taking zero for an empty gap. Each straight saving in the gap lies in \([0,W_i]\) if P is longest in the relevant parity. Without maximality we can simply use the nonnegative savings constructed inductively below. For successive starting rungs,
\[
\begin{split}
 u_i-u_{i+1}
   &=B_{g_{i+1}}-B_{g_i}  \\
   &=(T_{g_{i+1}}-T_{h_i})+p_{g_{i+1}}+p_{h_i}+w_i
      > W_i,\qquad T=x+y .
\end{split}
\]
Here the two tip gaps from \(h_i\) to \(g_{i+1}\) already contain the two hulls. Thus the contributions \(u_1\) and \(u_{i+1}+[0,W_i]\) occupy disjoint price intervals, proving (5). All the gains are positive since \(u_t=w_t>0\). For an additional use of this block, turning only at the two rungs of its **first** class member gives a fixed positive reversal gain independent of every straight choice in all gaps, since it omits no gap edges.

### Induction

For clarity take f to count only nonnegative straight savings throughout this argument. The baseline and every gain just described remain valid with this convention. We claim that every subproblem without an isolated unit has
\[
                              f(D)\ge |D|/9 .
\]
The empty case is immediate. For its maximal blocks numbered j let \(t_j\) be their class sizes, \(F_j\) the corresponding sums of gap counts, \(T_*=\sum_j t_j,\ F_*=\sum_j F_j\), and b the number of blocks. By induction \(F_*\) pays at least one ninth of all units other than the class members.

The quotient inversion matrix has rank at least \(b/3\). Its nested sequence of nonsingular principal sets gives at least \(1+b/6\) distinct straight gains by activating the fixed first-member turn at the selected blocks, since all those gains are positive. Every one of the gap menus remains usable for every choice. Adding those same gap menus gives
\[
                           f(D)\ge F_*+b/6 .
\]
Independently choose a row basis carrying at least a third of the total weights \(t_j-1\) and use the corresponding nonsingular principal set. Activate the block reversal menu (5) at those blocks and the straight menu at the others. All choices add physically by the routing criterion and cardinalities add after subtracting one. This gives
\[
                           f(D)\ge F_*+(T_*-b)/3 .
\]
The larger of the last two bonuses is at least \(T_*/9\), closing the induction.

If the whole permutation has no isolated unit, all its straight choices close on P and give the result. Otherwise its isolated units are in increasing order and have no inversions with any other unit. All the gaps between them, as well as the initial and final gaps, have no isolated unit internally. Apply (5) to the isolated units and the intervening gaps. Include the two outer gaps independently by their straight choices. A single reversal routing of the resulting two rails closes with the middle P segment to one simple path. Thus we obtain at least the number of isolated units plus one ninth the number of other units. This proves (4).

The same argument gives actual simultaneous short switches in one important case. If all \(w_i\) are bounded by B and the inversion matrix has rank r, the chain of nonsingular principal sets gives \(1+r/2\) attainable savings increasing in steps between 2 and \(2B\). If the quotient step is needed the large menus in (5) need not have bounded successive gaps. The proof above bounds their cardinalities only.

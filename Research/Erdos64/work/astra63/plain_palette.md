# Counting dyadic colors at the rows of a plain binary tree

29 December 2026 UTC. Written result about one part of the unrestricted minimum-price problem, with a numerical model at the end.

## 1. Pure binary splits

Use [actual ordinary bodies](general_pole_geometry.md#physical-bodies-and-decomposition) of order strictly below N. A plain binary split has two parallel alternatives, each a single child body and two unit leads. Write h for a full depth of such splits, meaning that all nodes through depth \(h-1\) split. For each internal node v and each of its outgoing branches e there is a true price \(P_e\) on e, counting the two leads, which is a power of two at least four. Indeed close its child with a fresh bivalent. This graph omits the two fork sites and is strictly below N. Choose one such power per branch. The two choices at v are distinct or their sum would be a forbidden cycle.

Let q count the different powers chosen. Define \(D(0)=D(1)=0\), and
\[
             D(q)=D(q-1)+2^{q-2}(D(q-2)+1)\quad(q\ge2).
\]
Then
\[
                  h\ \le\ 2D(q)\ \le\ 2^{q^2/4+O(q)}.          \tag{1}
\]
For example \(D(2),\ldots,D(7)\) are \(1,3,11,43,235,1643\). In particular, if throughout such a tree the prices are in \([d,p]\) with \(d>0\), one can take \(q\le1+\lfloor\log_2(p/d)\rfloor\). For any tree of depth h at a root of actual extrema d,p, the costs at depth i are at least \(d-2i\) and at most p. Thus the top \(\min(h,\lceil d/4\rceil)\) levels use at most \(1+\lfloor\log_2(2p/d)\rfloor\) colors.

### A missing color in a subfamily of a row

Call the chosen powers colors. Suppose a color P occurs at some internal node v. Follow a witness for that specified price. For an integer \(r\ge1\) with internal nodes available \(2r\) levels below v, let w be the node r levels down on this witness. In w the residual price is \(P-2r\). In the child of w opposite to the witness, take **any** internal node z at level \(2r\) below v. Color P is absent there. Otherwise its price lifts to w with added cost \(2r\), and the two branches there close to a physical cycle of cost \(2P\). Thus on that row a whole subtree with \(r-1\) levels left to the row loses color P. This is the singleton-offset test in [binary poles](binary_poles.md#the-constant-case-costs-at-most-two-levels).

### Row induction

Count only internal nodes on even rows, numbered \(0,1,\ldots\) at original depths \(0,2,\ldots\). We prove the number of these rows is at most \(D(q)\) if **the colors on these rows alone** are confined to q labels. This assertion for zero or one label is immediate. For larger q assume it already for smaller palettes. Put
\[
          T(2)=0,\qquad T(k+1)=2T(k)+1+D(q-k)\quad(2\le k\le q).
\]
On the same palette of q labels we claim that every even row of number \(n\ge T(k)\) uses at least k different colors. The claim concerns any rooted subtree with the required even rows, using its own numbering. The case \(k=2\) holds at each node.

Suppose row n with \(n\ge T(k+1)\) uses only k labels. Some one of those labels occurs on an even row of index \(i\le D(q-k)\). Otherwise that many initial rows **including index zero** have \(q-k\) labels available, violating the outer induction. Use the missing-color test at that node with \(r=n-i\ge2T(k)+1\). The resulting subtree starts at original depth \(2i+r+1\), with \(r-1\) levels left to row n. Move its start one level farther down if needed to achieve even depth. The even row of index \(\lfloor(r-1)/2\rfloor\ge T(k)\) there uses at most \(k-1\) labels. This contradicts the row induction. Thus the claim follows through \(k=q+1\).

Consequently the number of even rows is at most
\[
                  T(q+1)=\sum_{a=0}^{q-2}2^a(1+D(a))=D(q)
\]
by the recurrence, proving the first bound in (1). The value \(1+D(q)\) is the sum of \(2^{\sum_{i\in S} i}\) over sets S of pairwise nonconsecutive integers in \(\{0,\ldots,q-2\}\), by conditioning on the largest allowed index. The exponent in each term is at most \((q-2)+(q-4)+\cdots\le q^2/4\) up to the last nonnegative term. This proves the displayed growth bound.

The induction is quadratic in the logarithm of the price ratio. Replacing the exponent by \(O(q)\) would be stronger. The loss is the factor \(2^a\) multiplying \(D(a)\) when only a labels may still be used on earlier rows. Nothing in the preceding proof bounds that recursive cost by a fixed exponential in q.

## 2. A numerical control on any possible sharpening

For every \(h\ge2\) the exact branching rules admit a full tree of depth h with \(\lfloor\log_2 h\rfloor+O(1)\) colors. The leaves here are integer sets. They need not be spectra of physical bodies.

Use a complete ordered binary tree. On a node v of depth i give each of its two outgoing edges e a distinct label c. The price attached to that label will be a power \(P_c\) in the menu at v, attained by going down e and then always choosing the left branch to a leaf. These witness paths are fixed before assigning the labels.

Work from the root down. A label at v is forbidden by an ancestor u of depth \(i-2r\), \(r\ge1\), when the following conditions hold.
* Take the edge of u on the path to v, with its already assigned label.
* The next \(r-1\) edges on that path are left, and the following edge is right.

For each such r disallow the indicated ancestor label at v. If two values \(r<s\) contribute, then \(s\ge2r\). Indeed the right edge for s enters depth \(i-s+1\), which for \(r<s\le2r-1\) is in \([i-2r+2,i-r]\), required left by r. There are at most \(\lfloor\log_2 h\rfloor\) contributing r's as \(2r\le i<h\). Thus a palette of \(\lfloor\log_2 h\rfloor+2\) suffices, since two different available labels may be chosen arbitrarily.

At a leaf apply the same exclusion rule to request one power there with zero further descent. Use also two new labels, one for each parity of depth. Every node of depth i requests an additional price \(P_c-1\) using the new label of that parity. Choose any one witness leaf below it, allowing the node itself for a leaf.

Take W the first power of two at least \(64h\). Use consecutive distinct powers \(P_c\) starting at \(8W\), one per label. Let P be the largest. At a leaf insert every request reaching it, reduced by two per traversed level. In addition insert **all** integers \(u\in[W/4,P]\) with
\[
                      W/4\le u\bmod W\le 3W/8 .
\]
At each higher node take precisely the union of both child menus translated by two. Each branch then supplies a power, each node a power minus one as well, and all internal nodes pass the fresh two-lead power test in their incoming branch when one exists.

Every sibling closure avoids all dyadics. Indeed at a node of depth d choose one option on each outgoing branch.
* A pair involving a modular entry has sum at least \(W/2\), with residue strictly between zero and W modulo W, including the shifts of at most \(4h\) and a possible negative one. Its sum exceeds \(W/2\) since at least two is added on each outgoing branch. So no dyadic is attained.
* Two requests originating at depths i,j give price
\[
                      P_c+P_{c'}+2(i+j-2d)-b ,
\]
where b counts odd requests. Distinct basic powers cannot give a dyadic with this error of at most \(4h+2\), since they are separated from any possible dyadic sum by at least \(8W\). If the labels coincide and both requests are odd, i and j have the same parity so \(i+j-2d\ne1\). For identical ordinary labels it would take \(i+j=2d\). The case \(i=j=d\) violates distinctness at d. In the other case \(i<d<j\), after exchanging the requests, the two witnesses separate at d. The earlier one followed the left track after its initial choice. Thus the later one enters the opposite right branch at d, exactly the forbidden label rule. This proves the exclusion.

All menus have minimum comparable to h, maximum comparable to \(h^2\), gap \(O(h)\), positive absolute density and consecutive entries, by the common modular part. In particular the usual positive margin at the extrema holds for sufficiently large h. This construction does not test arbitrary fresh comparisons, including those at much smaller pieces inside a real leaf. It only shows why an upper bound on depth using the specified numerical properties alone cannot be subexponential in the color count.


## 3. An adaptive labeling matching the quadratic exponent

In fact one can use
\[
                  q\le\left\lceil\sqrt{24(\log_2 h+4)}\right\rceil+5
                                                                    \tag{2}
\]
colors in Section 2, with the same tests. Using just this many consecutive powers starting at \(8W\) changes the common maximum scale to \(h\,2^{O(\sqrt{\log h})}\). Hence an exponential bound \(C^q\) cannot follow from these numerical conditions. We give the proof because merely noting conflicts at a node and its grandchildren would miss dependencies among many levels at once.

Change the designated witness after the requested edge. It next takes a right edge if one remains, and then always goes left. Along any root-to-node path index the edges \(1,2,\ldots\). The edge taken at \(i+1\) carries one of the two colors chosen at depth i. The criterion preventing a paired dyadic is still exactly the earlier exclusion rule with the new witnesses. At depth \(i+2r\) disallow the color assigned on the earlier edge if the path followed its witness for r steps and then left that witness on step \(r+1\). Here we count steps from depth i and \(r\ge1\).

* For \(r=1\), disallow that color at \(i+2\) if edge \(i+2\) goes left. This excludes at most one color at any node.
* For \(r\ge2\), the edges at \(s=i+2\) and \(b=i+r+1\) are consecutive right turns with only left edges between. Conversely any such pair \(s,b\) with \(s\ge2\) gives the exclusion at
\[
                   T=2b-s=i+2r.
\]
Call this a signal, with origin \(i=s-2\), color that of edge \(i+1\), reveal time b and deadline T. It is the only signal of that origin on the path. Include even signals with deadline beyond the current path.

At a node of depth t give each ordinary label priority equal to the number of its signals with \(b\le t<T\). Exclude the colors forbidden by the two rules at t. Use the two highest-priority remaining colors, with arbitrary tie breaking, or one of them for the power at a leaf. These data use only the path already taken. The two parity labels of Section 2 for the odd requests play no role in these choices. We show that on any path up to the next assignment fewer than \(q-3\) colors are forbidden, taking q equal to the right hand side of (2).

### Counting simultaneous signals

Fix a path of length at most h, with all assignments prior to its last node made by this rule. For the counting argument only, extend each signal backward to its origin, using the closed **real interval** \([i,T]\). At any real time t up to the end of the path at most \(\log_2 h+4\) such intervals are present. Indeed for the signals with \(b\le t\le T\), successive starting right turns s have the nonnegative distances \(t-s\) decreasing by a factor of at least two. To see this, the next s is at least b, and \(b\ge(t+s)/2\). All these distances are at least one since \(b\le t\), so their count is at most \(1+\log_2 h\). For \(b>t\) there is at most one with \(s\le t\) because the intervals \([s,b]\) from consecutive right turns have disjoint interiors. The condition \(i\le t<s=i+2\) permits at most two more.

Suppose at a time t there are k distinct colors of multiplicity at least m, \(m\ge1\), among these closed intervals. We claim that at some time there are at least \(k-6\) distinct colors of multiplicity at least \(m+1\). We need only prove this for \(k>6\).

For each of the k colors take the earliest time \(i_j\) from which its multiplicity stays continuously at least m through t. This is the left endpoint of a component of the set of times of multiplicity at least m. It is the origin of a signal of the given color, and immediately before that origin its multiplicity was at most \(m-1\). At most one signal starts at each time. Order these k origins increasingly and take the penultimate one \(i=i_{k-1}<t\).

The color assigned at i on the ensuing path thus had priority at most \(m-1\) before selection. Among the \(k-2\) earlier colors each has multiplicity at least m immediately before i. Ignore colors having some interval ending at i for the moment. For every other earlier color the priority in the selection is at least m with at most two exceptions. Indeed signals counted immediately before i whose reveal time is greater than i have \(b\le i+2\), since the new signal of origin i has starting right turn \(i+2\). The only possible such reveal times are \(i+1,i+2\), each used once. At most one further color could have been excluded by the \(r=1\) rule, and at most one unexcluded color of higher priority could have been passed to the other outgoing edge. Therefore at least \(k-6\) earlier colors have signals ending at i. Every one of these maintains multiplicity at least m immediately **after** i, and has multiplicity at least \(m+1\) at i itself by the closed intervals. This proves the claim.

Begin with any k colors of multiplicity at least one at some time. Iterating through \(m=1+\lfloor k/12\rfloor\) gives at least \(k/2\) colors of multiplicity at least \(k/12\) at a single time. Hence
\[
                              k^2/24\le\log_2 h+4 .
\]
This bounds all the deadline exclusions at the last node of the chosen path. Together with the single short exclusion it guarantees two available ordinary labels. Induction through the tree gives (2). All pair tests in Section 2 still work, since in the only changed case the earlier designated path diverges from the later one precisely as tested here.

## 4. Simultaneous numerical tests for small donors

The same adaptive model survives a collection of fresh comparisons. Write \(J=\max(1,\lfloor h/\log_2(2h)\rfloor)\). Permit any finite nonempty list of actual ordinary donor menus \(B_1,\ldots,B_k\) of maxima at most J. Repetitions are allowed. Assume the ordinary charged margin with the same absolute \(\gamma>0\), and the additive inputs of [the explicit endpoint loss](route_trim.md#an-explicit-interval-loss) for this list. At **every** node and on each full outgoing branch, let A be its price menu. We can impose
\[
       A+B_1+\cdots+B_k+w
                    \text{ contains a dyadic},\qquad
                         0\le w\le k+2                           \tag{3}
\]
for every integer w and every such donor list. This includes the [fixed donor comparisons](stationary_depth.md#a-finite-palette-with-unbounded-offsets) at all sufficiently large h for any fixed donor and **all** numbers of copies. The resulting tree still has depth h, price ratio \(2^{O(\sqrt{\log h})}\), gaps \(O(h)\), unit steps, linear cardinalities and the exact two-power branch and sibling tests above. There is no implication that arbitrary fresh comparisons involving the large numerical leaves also work.

Here are the menu details. Use a power \(W_0\in[64h,128h)\). Use as common modular entries at every leaf **even** integers only, in the old residue band now taken modulo \(W_0\), through the largest basic power. In particular every A contains an even price \(x\le34h\) from the lower end of this band, including the step lifts.

The total donor endpoint loss at J is at most \(C_5 h\) for an absolute constant. Put \(T=\lceil C_6 h\rceil\) with \(C_6\) sufficiently large in terms of \(C_5,\gamma\), and take the first basic power at least \(64(T+W_0)\). Use the same ordinary requests as in Section 3. Replace the odd requests by the following entries at **all leaves** using the same two extra labels. At the first of these powers D include \(D-r\) for all \(1\le r\le T+2h\) with \(r\equiv1\pmod4\); at the other power use \(r\equiv3\pmod4\). Thus every A offers every odd offset from one through T at one of these two colors, including when a branch is specified. It also has a consecutive pair. For instance use a leaf entry with r equal to \(3W_0/4+1\) at the first extra power. Adding one to that price gives a modular entry of residue \(W_0/4\). The pair lifts together.

All sibling tests work. Odd plus even cannot make a dyadic at these heights. Odd prices at one color entering a given split have one common odd residue modulo four, since all these entries come from the leaf layer. Their sum is two modulo four. Different basic powers remain beyond reach of a dyadic sum since the changes under consideration cost at most \(2T+4h+2\) in total. For modular entries paired with each other or with an ordinary request, use the residue check of Section 2 at \(W_0\). A power value in an ordinary request is divisible by \(W_0\). The ordinary requests keep their previous exclusions.

Let \(b_i,d_i\) be the donor extrema and \(B=\sum b_i\). If \(B\le T/3\), each price in \(w+\sum B_i\) is at most \(2B+2\le T\). Some price there is odd since at least one donor has a unit step. Use its matching offset on A. For \(B>T/3\) use the same cheap x in A. The resulting interval from explicit addition has endpoints
\[
                     x+w+\sum d_i+E,\qquad x+w+B-E
\]
with \(E\le C_5h\), and excess at least \(\gamma B+k-x-w-3E>0\) for the indicated choice of \(C_6\). This proves (3). The two cases do not require one choice to work for different lists.


[Finite controls](check_plain_palette.py) and [receipt](check_plain_palette.txt) verify the recurrence and sample exact label assignments. The numerical model supplies no graph counterexample.

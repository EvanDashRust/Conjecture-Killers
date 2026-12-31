# A direct power bound for high incidence, without a degree shell

31 December 2026 UTC. This argument uses the [finite marked tests](finite_role_reach.md) with their [polynomial cost](polynomial_role_reach.md), [finite mark charge](finite_mark_charge.md), and the combined [robust-link test](marked_dose_tail.md#2-a-finite-expanding-graph-input). The grouping of small sides is adapted from [direct star cutoffs](direct_star_cutoff.md#the-number-of-copies-pays-for-all-their-boundary-labels). The proof is finite and has no order-minimality license. The absolute numerical constants in the underlying results are not evaluated.

## 1. Claim and parameters

There are absolute \(C,A,R_0\). Use integers \(R\ge M\ge R_0\), and a finite simple dyadic-free graph X of order n with d sites of degree below three. Require every site of degree above three to have only cubic neighbors. We can always achieve this by removing edges while preserving the low set, without introducing a new subgraph. Let
\[
             Y=\{v:d_X(v)>2M\},\qquad Q=\sum_{v\in Y}d_X(v).
\]
Suppose no actual connected subgraph of X of order through \(R^A\) with minimum degree at least two has at most two bivalents, or satisfies
\[
             \rho\sum_v(d_v-M/100)_+\ge b,\qquad
                                      \rho=49/100,              \tag{1}
\]
where b counts bivalents, and all degrees are internal. Then
\[
                              Q\le C d+ C n/R.                  \tag{2}
\]
The large gap between M and \(M/100\) permits paying different pieces of a star in separate tests. E.g., by taking \(R=M^j\) the final error is \(O(n/M^j)\) for any fixed j.

We use two immediate consequences on the indicated range of orders. For every subgraph V there, connected or otherwise, let \(d(V)\) count the sites below degree three. Then
\[
                   \sum_{v\in V}(d_V(v)-M/100)_+
                                   \le 5d(V).                  \tag{3}
\]
Indeed the sum of costs \(\psi(d_v)-\rho(d_v-M/100)_+\) is nonnegative, by the leaf-pruning proof in [the finite setup](finite_role_reach.md#1-statement), with \(\psi(j)=\max(0,2-\lceil j/2\rceil)\). The positive costs total at most \(2d(V)\).

Also fix the pattern bound \(S=R^{200}\). The role and charge tests at this order for any set of labels in X cost at most \(R^{C_0}\) exceptional sites per label, for some absolute \(C_0\), using only (1) and the first exclusion through \(R^{C_0}\) after increasing \(C_0\). Indeed as in [the order ledger](finite_growth_rate.md#2-order-ledger) the grouping needs only polynomially many rows at any one source, using parameter \(L=\lceil M/100\rceil\le R\) and, for example, \(\nu=1/2\). Call the two absolute constants in the [finite charge](finite_mark_charge.md) \(C_1\) for the mark-to-defect ratio and h for the upper bound on number of consecutive clean links. A is chosen sufficiently large in terms of these fixed constants. Later fixed constants implicit in O bounds do not depend on M or R.

## 2. The weighted minimum

Choose a large absolute constant B at the end. On an induced subgraph V count
\[
        P(V)=\sum_{y\in Y\cap V}(d_V(y)-M)-B d(V),\quad
        f(u)=R^{-1}\big(1-(2+\log u)^{-1/10}\big).
\]
In particular the local center term is signed, using the original set Y throughout. If \(Q>2B d+2n/R\), then \(P(X)>nf(n)\). Take an induced H of least order m satisfying \(P(H)>mf(m)\). Necessarily \(m>R^A\) by (3). Let E be its low set.

For a subset U write e(U) for the number of H edges meeting U **and** incident with Y, counting an edge once, and put
\[
             p(U)=e(U)-M|U\cap Y|-B|U\cap E|.
\]
This convention counts even the incidences to centers outside U. The independence of Y is used here. For a proper nonempty U with w sites and q exterior contacts in H we have
\[
              p(U)>w f(m)-B q,\qquad
              p(U)\le (w+q)f(w+q)+(M+B)q                       \tag{4}
\]
when \(w+q<m\); the first inequality always holds. For the first use \(H-U\), since exactly e(U) center incidences are lost and at most q new low sites occur. For the second restore all the contacts. They can cost at most M per contact as new center costs and B as new low costs. In the first inequality one need pay B only for each contact that can actually become a new low site.

For \(w\le m/2\) and \(q\le w/2\), subtraction gives expansion at least \(1/t\), with
\[
                     t=R^4(2+\log m)^5 .
\]
Indeed \((M+2B+1)q>w(f(m)-f(3m/4))\gtrsim w/(R(2+\log m)^{1.1})\). We use the [combined robust-link test](marked_dose_tail.md#2-a-finite-expanding-graph-input) at this value of t. Its variable-parameter estimates are those of [the protected construction](bounded_star_piece.md#3-set-up-the-protected-supports), since \(t\ge(\log m)^4,\ t^{300}\le m\). The fixed chain counts and factors in the mixed test are absorbed by the same bounds. In particular we can and will take A large enough that \(t\le m^{5/A}\) for all large m, using \(m>R^A\).

We obtain an induced \(J=H-K\), \(|K|\le t^{83}\), of expansion at least \(1/(2t)\). Its robust sites have no mutual edges. Its maximal [small sides](pocket_torso.md#2-separate-all-small-sides-at-once) are disjoint and nonadjacent, have order at most \(4t\), and each has one or two exterior neighbors in J, all robust. Every other site is robust. No two-contact side has a passage of two or four edges, or through menu of difference gcd one or two. Contacts to K are ignored in this last test.

## 3. The marked prunings

A set of \(t^{O(1)}\) exceptional sites will be harmless. More precisely every such term used below, including multiplication by the size or incidence bound on a small side, is at most \(m^{1/3}\) for sufficiently large m on fixing A large enough. The exponents are absolute and fixed before A. The notation counts sites, not all their neighbors. High-degree exceptional sites will be guarded through actual marks.

For each site of K choose up to three H neighbors, three if possible, to protect removals away from them in (4). Mark these in J as exceptions. Also count as exceptions all neighbors in J of \(K-Y\), at most \(2M|K|\). For each of the next \(h+5\) rounds use the following tests, starting with \(Y_0=K\cap Y\).

* Use as labels \(Y_i\subseteq Y\), giving a Boolean mark to each remaining neighbor in \(H-Y_i\) by one actual incident edge to a label. The marked vertices have degree at most two off the labels because neighbors of Y are cubic in X.
* Take an exceptional set \(T_i\) in \(H-Y_i\) for all patterns of order at most S by §1. Include also every remaining site with two or more label neighbors. These cost \(O(|Y_i|)\) by the common length-two projection. For this calculation, choose one pair per such site, use the square test for repeats and the common-power lifting and linear edge bound on the projection.
* Set \(Y_{i+1}=Y_i\cup(T_i\cap Y)\). Preserve as exceptions the sites of \(T_i\) and all neighbors of \(T_i-Y\) in J. The latter cost at most \(2M|T_i|\).

All sets in these rounds, the initial exceptions, and all the additional exceptions below have \(t^{O(1)}\) sites by (2) of [the finite test](finite_role_reach.md#1-statement) with its polynomial strengthening. The sets \(T_i\cap Y\) are disjoint across the rounds. In particular a **high** site in J can lie in at most one of the exceptional sets \(T_i\). A site outside Y can occur more than once, but if it occurs even once we have counted all its neighbors as exceptions. No such extra count is made for a high site.

Initially discard from the side count every maximal side containing any exception. These sides have total order and incident edge count \(t^{O(1)}\); even a high site internal to a side has all neighbors among at most \(4t+2+|K|\) vertices. Keep their robust contacts for later accounting. Other sides see K only at \(Y_0\) and have at most one such neighbor per site. They miss the three-neighbor guards, so in (4) only the at most two exterior neighbors in J can create low losses upon deleting a union of these sides.

## 4. A polynomial order bound for all but negligible sides

For the remaining sides W let w denote their order. For any family of p such sides put u equal to their total order. The quantities p(W) of §2 are additive over this union since no edge meets two sides. To avoid confusion write \(b_0\) for the number of different K contacts used by the family. The first comparison in (4), using the guards, and the second comparison with the K contacts included just once give
\[
 u\big(f(m)-f(u+2p+b_0)\big)
                         <(M+2B+1)(2p+b_0)                    \tag{5}
\]
whenever \(u+2p+b_0<m\).

We can discard further sides of total order at most \(m^{o(1)}\) (or \(t^{O(1)}\)) to leave
\[
                                w\le R^{80}.                   \tag{6}
\]
Here the \(m^{o(1)}\) case will occur only when t is polylogarithmic in m. Write \(l=2+\log m\). If any side exceeds \(R^{80}\), then \(4t>R^{80}\), hence \(R\le l^{.07}\) and \(t\le l^6\) for large m.

For \(w>R^{80}\) and \(w\ge\sqrt l\), there cannot be \(\lceil t^{100}\rceil\) such sides. Use that many in (5), so \(b_0\le t^{83}\) and \(u+2p+b_0\le t^{103}\). The difference of f-values is at least \(1/(R l^{.1})\) for large m, since the smaller argument is polylogarithmic. The left side divided by p is then at least \(l^{.4}/R\), contradicting (5) for \(M\le R\le l^{.07}\). Discard these sides.

For \(R^{80}<w<\sqrt l\), group by order w and the entire set of K neighbors. There are at most w such neighbors by §3. For \(p=w^2\) members of one group we would have \(b_0\le w,\ u=w^3\). Now the left side of (5) divided by p is at least
\[
                          c\, w/(R (2+\log w)^{.1})
\]
for an absolute \(c>0\) and large m. Indeed the smaller argument is at most \(4w^3\) while \(w<\sqrt l\). This is too large since \(w>R^{80}\). The total order of these exceptions is at most
\[
                 O(l^2)(1+t^{83})^{\lceil\sqrt l\rceil}
                             =\exp(O(\sqrt l\log l))=m^{o(1)} .
\]
Their marked and ordinary incidences collectively cost \(m^{o(1)}\) as well, by the side-neighborhood bound. This proves (6). We henceforth include both sorts of discarded sides among the exceptions. All resulting exceptional counts, when multiplied by any further fixed power of t needed below, can still be taken at most \(m^{1/3}\) by choosing A sufficiently large.

## 5. A bounded-height forest on the remaining robust sites

The robust sites in \(T_0\cap Y\) will be removed from the forest, but **not** charged with all their incidences as losses. Call them deleted centers. Before the side discards of §§3–4 include up to three neighbors of each deleted center as additional exceptions just as for K. Thus an undeleted set avoiding these guards creates no new low at a deleted center. All previous cost and size estimates remain valid. Also declare as exceptions any neighbors of robust sites in \(\bigcup_i(T_i-Y)\); these have already been budgeted in §3.

Retain the other robust vertices as the nodes of the forest calculation. Call a nondiscarded side clean when its interior misses E, and dirty otherwise. There are at most \(|E|\) dirty sides. Each retained robust site is declared bad if in E, if exceptional itself, or if adjacent to a discarded or dirty side. There are \(O(|E|+m^{1/3})\) such sites, by the two-contact rule. A retained robust site in some \(T_i\) belongs to the bad set, including the option \(i>0\).

On the retained robust sites join the two ends of each clean side having both ends retained, ignoring parallel multiplicities for this simple graph. The length of any simple path there is at most h. Indeed for just \(h+1\) steps the nominal size by (6) is below S. Its open sides and robust endpoints avoid \(T_0\). To check this last fact, a robust site in \(T_0\cap Y\) was deleted; a site in \(T_0-Y\) has all its neighbors included as exceptions, so no incident side was kept. The only exterior neighbors of the open sites not restored are in \(Y_0\), at most one incidence apiece. The zeroth mark test therefore applies and all the interior stars are full counting these marks. The [clean-chain bound](finite_mark_charge.md#4-many-clean-links-sharing-ordered-joints) contradicts that length, since no link is usable by §2.

Take a depth-first spanning forest. Its height is at most h and every edge joins comparable nodes. Assign each clean side with two retained ends to its lower node. Assign any clean side with just one retained end to that end, even when another end is a deleted center. A clean side with **no** retained end is impossible. In the first round after \(Y_0\), all its external contacts are included among the labels \(Y_1\), the interior misses \(T_1\), and all its sites are full counting their marks. This is impossible by [the finite no-defect exclusion](finite_mark_charge.md#1-the-local-facts).

Declare the bad sites and all their ancestors special. We will see that in every tree the root is special. A bag at a special site x consists, excluding x, of

* every open clean side assigned to x,
* all nonspecial child subtrees there in full, including their own assigned clean sides.

In a tree with no special site, use the entire tree with its assigned clean sides as a potential additional bag. For each bag the only possible outside contacts are in K, at deleted centers, or on the ancestor stack, including x itself when applicable. The stack size is at most \(h+1\). The same assertion holds for any nonspecial descendant subtree and for a union of whole child subtrees and assigned sides at a node, excluding that node. Here we only take nonspecial subtrees, so no interior incidence to a discarded side or to a dirty side occurs. The sets in question avoid all the guards. Only their stack can create new low sites in (4).

## 6. Controlling a bag even with exceptional ancestors

Let U be any of the sets just described with order at most \(S/2\). We also allow U to be an individual dirty side, with its at most two retained contacts as its stack. Put
\[
                  z_U=|U\cap E|,\qquad l_U=
                    \text{number of actual stack contacts}.
\]
Thus \(z_U=0\) on the clean sets and \(l_U\le h+2\). A site in U avoids all the \(T_i\). In a clean set its robust sites are nonspecial and open sides avoid exceptions. A dirty side is still nondiscarded. Any actual stack contact outside Y also avoids every \(T_i\), since all the neighbors in J of such exceptional contacts were included among the exceptions. A high contact belongs to at most one \(T_i\). Therefore among the \(h+4\) rounds **after the zeroth** choose i with \(T_i\) missing the stack.

Include the stack contacts outside \(Y_i\) in the test, using all H edges meeting U except those to \(Y_i\). Write \(U^+\) for this subgraph. It misses both \(T_i\) and \(Y_i\), and has order at most S. Every omitted edge at U goes to \(Y_i\), since all its K contacts are in \(Y_0\) and all deleted centers are in \(Y_1\). Each site of U has at most one such edge by the multiple-incidence exception in round i. The number of omitted edges is consequently at most
\[
                              C_1(z_U+l_U),                    \tag{7}
\]
by the finite mark charge on \(U^+\). Indeed at sites of U the marks restore the required H degrees, and all included contacts together cost at most \(l_U\) more defect sites. This is valid also if \(U^+\) is disconnected.

The number of low sites of \(U^+\) before the marks are used is at most \((C_1+1)(z_U+l_U)\). By (3) in §1 all high incidences beyond \(M/100\) there cost at most \(5(C_1+1)(z_U+l_U)\). Interior sites of Y have their entire H degrees in the test because Y is independent. For a stack contact y in Y, at most \(M/100\) further incidences must be paid when the contact is included. If omitted it is already tested in (7). We obtain
\[
          p(U)\ \le\  C_2(z_U+l_U)+ (M/100)l_U                \tag{8}
\]
for an absolute \(C_2\). Indeed each Y-incidence counted by e(U) is either an omitted edge, incident to an interior center (whose M allowance is subtracted), or reaches an included stack center. No sign was assumed on the contribution of a center with degree below M.

These inequalities prove that every clean bag has order below \(S/2\). Otherwise descend into any nonspecial child subtree of order at least \(S/5\), counting its assigned sides, until no child reaches that size. If this gives a whole subtree of order at most \(S/2\), keep it. Otherwise omit the current top site and take whole child subtrees and individual assigned sides until first reaching \(S/5\). Do the same at the initial top site if no initial child subtree is large. Each assigned side has size at most \(R^{80}\), so the resulting set has order between \(S/5\) and \(S/2\), with contacts as claimed. It has no E site, and by the guards the lower bound in (4) pays at most \(B l_U\). As \(f(m)\gtrsim 1/R\), this contradicts (8). All such sets are proper since \(m>R^A\). A whole tree without any special site would now give a nonempty clean bag with \(l_U=0\). Equations (4) and (8) exclude that too.

We are left with disjoint nonempty bags, namely those at special sites and the individual dirty sides. Write \(\mathcal U\) for this collection. Their number and \(\sum_{U\in\mathcal U}(z_U+l_U+1)\) are \(O_h(|E|+m^{1/3})\). This uses that the number of special sites is at most \(h+1\) times the number of bad sites. Keep the chosen \(U^+\) for each bag separately. No simultaneous mark test between different bags is being asserted.

## 7. Charging a high stack center once

We bound the total **positive** excess over M at the Y sites of H. The counts on the discarded sides already cost at most \(m^{1/3}\) incidences. All edges incident with \(K-Y\) cost at most \(2M|K|\). Edges between a high site in K and a special robust site can be paid at most three per special site, since that site must be cubic in X. Robust sites have no mutual edges in J. The remaining edges relevant to the sum all meet a bag.

Pay in full the omitted incidences of (7) on every bag. This treats every remaining edge to a high K site or deleted center, and perhaps some edges to other high stack sites. For Y sites inside a bag, charge the positive excess over M by (3) applied to its \(U^+\), with total cost at most \(5(C_1+1)(z_U+l_U)\). It remains to treat Y sites on the stacks. At each such y retain the numbers \(d_{U,y}\) of edges from y to U when y is an included contact of \(U^+\). It suffices to pay
\[
                         \left(\sum_U d_{U,y}-M\right)_+,
\]
since all other incidences at y were paid in full.

For this y group the positive terms, in any order, into batches stopping at total at least \(M/2\), and ignore the last incomplete batch. Each full batch contains at most \(M+1\) bags even if its last term is large. The **actual union** of the corresponding \(U^+\)'s has order at most \((M+1)S\le R^A\). Its number of low sites is at most the sum of the individual low counts, because all edges are retained and no site degree decreases. At y the batch contributes different actual edges since the bag interiors are disjoint. Hence (3) applied to this union charges the entire batch sum by at most
\[
                    10(C_1+1)\sum_{U\text{ in batch}}(z_U+l_U).
\]
Indeed its total is at least \(M/2\) and only the first \(M/100\) is free in (3). No factor M for charging individual bags at the center is needed. Each bag participates at most once per stack contact and has at most \(h+2\) of them. This is where we use connected regions in (1). The union may have articulation vertices.

We conclude, with an absolute constant \(C_3\) independent of B,
\[
             \sum_{y\in H\cap Y}(d_H(y)-M)_+
                        \le C_3(|E|+m^{1/3}) .
\]
Choose \(B>2C_3\). This contradicts \(P(H)>m f(m)\gtrsim m/R\). This proves (2) with all constants chosen independently of R and M.

To make the order choices explicit, the constants of the mark and clean-chain tests are chosen first. The patterns have order \(R^{200}\), so the projection exceptions in any round cost at most a fixed power of R times the current label count. There are only \(h+5\) rounds and the initial \(|K|\) is at most \(t^{83}\). All exceptions except the polylogarithmic signature count in §4 therefore cost a fixed power of t even after paying incident edges in small sides. Take A above the required finite-test powers, with \(5/A\) times every such t-exponent less than \(1/4\), and \(1500/A<1\). Then (after increasing \(R_0\) if necessary) all exceptional bills asserted above are valid. The logarithmic grouping case uses \(t\le (2+\log m)^6\), so the exceptional order there remains \(m^{o(1)}\) even with those costs. The argument does not calculate an absolute value of A.

The [local controls](check_direct_pressure.py) and [receipt](check_direct_pressure.txt) test signed subset costs, deletion guards, incidence batching, depth-first ancestor bills and the numerical parameter inequalities. They do not prove the structural or asymptotic claims.

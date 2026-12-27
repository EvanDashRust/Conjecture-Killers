# Combining the forest cover with the zero chains

**Written theorem, 27 December 2026.** For an unrestricted counterexample to Erdős–Gyárfás of minimum order \(n\) and then minimum size \(e\),
\[
 \boxed{144n-77e\ge 16\rho+143\varepsilon+x/2,\qquad e/n\le144/77.}
\]
Here \(\rho\) is the cycle rank of the induced graph on the cubic vertices. This theorem uses [ZeroChains](../review/ZeroChains.md) and the packet choices of [ZeroLayer](../ZeroLayer.md), hence the short finite check of [EndpointExposure](../incidence/EndpointExposure.md). The forest cover used here refines [TreeCover](TreeCover.md). The new local comparisons below use no enumeration.

## 1. Accounting

Retain the hypotheses and notation of ZeroChains. Assume there are high vertices, since otherwise \(e=3n/2,\ x=\varepsilon=0,\ \rho\le3n/2\) suffice. We recall the relevant definitions.

* The high vertices are those of degree at least four. They form an independent set. Each component of the cubic subgraph has an owner, a high vertex with at most two contacts outside that component. Components with the same owner form a group. Two components in one group force exactly two owner contacts in each, none elsewhere. Let \(t\) count high vertices without groups, called free, and \(\varepsilon=\mathbf1_{t>0}\). Put \(x=2|H|-|L_2|\), where \(H\) is the high set and \(L_j\) denotes the cubic vertices with \(j\) high neighbors.
* Work within a group and suppress subscripts. Let \(c=1+w\) count its components and \(\tau\) the mixed ones, those meeting the \(a\) vertices of \(L_0\) called zeros. The remaining components are clean. The vertices in \(L_1\cup L_2\) are sites, their induced paths and cycles are pieces. A mixed piece is pendant if it has one link to a zero, internal if two. Let \(K\) be the sum over pieces of their orders divided by three and rounded down individually, and \(r\) the sum of remainders on clean pieces.
* On mixed pieces of positive remainder use the assignments maximizing \(u=k'_i\) in ZeroChains. Write \(P\) for the number of mixed pieces of remainder one and \(O\) for the number of zeros receiving no assignment. Then \(L=P+2O\) and the sum of mixed remainders is \(2a+2u-L\). Let \(\delta\) be the repeated-owner charge of [WholeComponents](../WholeComponents.md), zero at a single owner, with \(r\le1+2\delta\) at a double owner.
* A marked site has a free high neighbor or its owner as a neighbor. Let \(X\) count unmarked sites, \(d\) count sites having both sorts of neighbors, capped at two. Denote the maximum marked packet weight by \(M\), and the four- and eight-edge weights by \(f,g\) respectively. We use the larger eight-edge option of ZeroLayer, allowing the owner as a terminal at cost two. Thus all the choices in both sources are available. The usual two- and three-terminal labels always have paths of one common length per projection. A pair of equal proposed ends with a simple interior would already give a forbidden cycle. Let
\[
 H_i=K+u-X-f-g+d,\quad C=2-H_i,\quad D=1+C+2\delta-r,\qquad
 \nu=M-K+X-u.
\]
Then \(D\ge0,\ 0\le\nu\le C,\ g\le d+C-\nu\). If \(d=0\), then \(\nu\le C-1\).

Put \(q=2n-e,\ \Lambda=8q-n\). In each group define
\[
 \begin{aligned}
 W_i&=a+2(w+D+u+L),\\
 S_i&=18C+10+2d+6w+24\delta-14r+14u+14L+4\rho-a-2X ,
 \end{aligned}
\]
where \(\rho\) here denotes only that group's share. Combining the exact identities in Section 1 of ZeroChains with \(2t=\sum(a+2w)+x-2\rho\) gives
\[
\begin{aligned}
 2\Lambda&=x+2\rho+4E+2U+2F+2B+\sum W_i,\\
 14\Lambda-4q&=x+22\rho+24E+16U+18F+18B+\sum S_i .
\end{aligned}\tag{1}
\]
Here \(E=x+2|H|-\sum(K+u+\delta)\ge4\varepsilon\), \(U=x+\sum(d-X-2w)\), \(F=2t-\sum f, B=2t-\sum g\), each of the last three at least \(2\varepsilon\). The local goal \(W_i\le3S_i\) is equivalent to
\[
 2a+3X\le 26C+14+3d+8w+34\delta-20r+20u+20L+6\rho .\tag{2}
\]

## 2. An unmarked-site bound from zero-vertex deletions

We claim
\[
 X\le2c-r+u+L+3\nu .\tag{3}
\]
To prove this first consider just the mixed components, with \(s\) sites and cycle rank \(\rho_m\). Every cycle here contains a zero. Indeed a cycle on sites alone would exhaust its vertices' cubic neighbors and be a clean component. Repeatedly delete a zero on a cycle until a forest remains. At most \(\rho_m\) deletions suffice as each drops cycle rank by at least one.

In that forest hit all paths on three vertices with marked ends by at most \(M_m\) vertices, where \(M_m\) is the maximum marked packet weight in the mixed components. As in TreeCover, root the trees and choose a path whose vertex nearest the root is deepest possible, then record that vertex and discard all paths containing it. Every path meeting the chosen path is discarded. Iteration gives disjoint paths, each a possible unit of marked weight, and the desired hitting set.

Let \(Y\) comprise these hits and the earlier zero deletions. Outside \(Y\) no vertex has two marked neighbors outside \(Y\). The sum of the degrees of the marked vertices within the original cubic subgraph is therefore at most
\[
 s+a-|Y|+
 \sum_{v\in Y}|N(v)\cap(\text{marked}\setminus Y)|
 +\sum_{v\in Y\ \mathrm{marked}}\deg(v)
 \le s+a+3M_m+2\rho_m.
\]
Indeed any hit costs at most three after the subtraction, and a zero costs at most two. The same degree sum is at least \(2(s-X_m)-(a+2\tau-2\rho_m)\), since the subtracted parenthesis counts mixed sites in \(L_2\). Consequently
\[
 s\le 2X_m+2a+2\tau+3M_m .
\]
Each clean piece with order \(s_P\), unmarked count \(X_P\) and maximum marked packing \(M_P\) satisfies \(s_P\le2X_P+2+3M_P\) by [EndpointExposure, Section 2](../incidence/EndpointExposure.md#2-counting-unused-sites-by-exposing-ends). Sum, noting that marked packet weight is additive across whole components. This gives
\[
 3K+r+2a+2u-L\le2X+2a+2c+3M,
\]
which proves (3). When there is exactly one clean component of remainder one, and it is fully marked, (3) improves by one. Indeed then \(s_P=3M_P+1\).

## 3. Reducing to three exceptional cases

For groups with no mixed components, use the clean bound of EndpointExposure,
\[
 T=2(H_i-1)+2\delta-4w+X-d\le4D .
\]
Thus \(3S_i-W_i=40D-6T-8w+12\rho\ge16D-8w\). Only a double with \(D=0\) remains. Then \(C=\nu=0,\ r=1+2\delta\), and all positive-remainder pieces are fully marked, by protected-site packing. In particular \(\delta\) is zero or one. We have \(d\ge1\), and in fact \(d=2\). At \(\delta=0\) a dual end must be on the positive path, since both owner contacts in the other component lie in \(L_1\). At \(\delta=1\) both components are positive. In either case the path with a dual end has at least three sites. A two-site component would contain both owner contacts, forcing charge at least two here. Indeed when the other component is also positive, zero, one or two owner contacts there in \(L_2\) give charge at least two by the spoke bonus, by one protected contact, or by the four \(L_2\) incidences respectively. Start a full packing at the dual end. Its first triple is simultaneously a leg and free-to-free. If \(d=1\), the improvement in [ZeroChains, Section 2](../review/ZeroChains.md#2-the-marked-packing-with-additional-direct-routes) forces \(C\ge1\), impossible. This uses maximum marked packings on the other component. For \(\delta=1\) we have \(X=0\), and for \(\delta=0\) the clean remainder-zero piece has at most two unmarked sites by the piece bound. Both cases give (2).

Suppose now \(\tau>0\). Write \(n_c=\sum_P(M_P-\lfloor s_P/3\rfloor+X_P)\) on clean pieces, and let \(j=1\) if \(r=1, n_c=0\), zero otherwise. The one clean piece in the former case is fully marked. Let \(\beta=1\) if \(d=0\), or if \(d=1,j=1,\delta=0\), and zero otherwise. We use
\[
 \begin{aligned}
 X&\le2c-r+u+L+3C-j,\\
 a&\le(\ell-1)\tau+(\ell+1)(C-n_c-\beta)+\ell P+3\ell O+u,\quad
 \ell=7-2w .
 \end{aligned}\tag{4}
\]
The first follows from (3). The second is [ZeroChains, equation (8)](../review/ZeroChains.md#4-counting-the-zeros), with its clean convertible-leg improvement. At a single owner we also have
\[
 a\le 8+4L+6C+2u+3d .\tag{5}
\]
Indeed [ZeroLayer, equation (8)](../ZeroLayer.md#3-a-forest-on-the-zero-layer) gives \(8+4L+4\nu+2n_++3g\), where \(n_+\le\nu+u\). Use \(g\le d+C-\nu\).

Subtract the left side of (2) from its right side. The following lower bounds result directly by substitution.

* For singles, (4) gives \(C-4+3d+15u+3P-8O+16\beta+6\rho\), and (5) with the first line of (4) gives \(5C-8-3d+13u+9P+18O+6\rho\). If \(O\ge1\) use the second, otherwise the first. Only \(d=1, C=u=P=O=\rho=0\) remains. Failure then requires \(a=6,X=2\).
* For doubles, (4) gives
\[
 5C+10-8\tau+3d+34\delta-17r+15u+7P+4O+12n_c+12\beta+3j+6\rho .
\]
At \(\tau=2\) only \(d=1, C=u=P=O=\rho=\delta=0\) remains. Failure requires \(a\ge7,X=4\).
* At \(\tau=1\) in a double, only \(r=1,\delta=0\) needs attention since \(r\le1+2\delta\). If \(n_c\ge1\), or \(n_c=0,d\le1\), the bound is nonnegative. Otherwise \(d=2,j=1\), giving \(5C-6+15u+7P+4O+6\rho\). We need only \(u=P=\rho=0, C+O\le1\).

## 4. The mixed and clean pair

Take the last case just listed. Both owner contacts on the clean path are dual ends, and the mixed component has two owner contacts in \(L_1\). The clean path is fully marked and its first triple can be used as a leg or as a free-to-free route.

Use the packing of [ZeroChains, Section 3](../review/ZeroChains.md#3-constructing-simultaneous-packets-and-direct-routes), with the clean packing starting at this dual end. Recall its conventions. Offer every assigned end, both ends of every internal piece of remainder two and both ends of every internal piece of remainder zero. Write \(I_0,I_2\) for the counts of those internal pieces. A regular zero receives just the one original offer from a fully marked pendant piece of remainder two, its arm. Let \(J\) count the otherwise regular zeros with an unmarked site on the arm. The packing has weight
\[
 m\ge K-X+I_0+I_2+J-O
\]
and leaves all regular zeros and the first two sites \(s_z,b_z\) of their arms unused. Let \(b_*\) count regular zeros where \(b_z\) lacks a free contact.

Let \(l\) count the mixed packets which cannot retain all weight with free contacts. Each uses an owner contact and can serve as a leg. Thus \(l+b_*\le2, f\ge m-l\). It follows from \(d=2,u=0\) that
\[
 g\le l+C+O-I_0-I_2-J .
\]
On the other hand each of the \(b_*\) sites is an owner contact in \(L_1\), so its arm is of order at least five. Its second through fourth sites give a leg, by square avoidance and full marking. Together with the clean leg these disjoint choices give \(g\ge b_*\), using the three-terminal choice if \(b_*=2\). Since \(C+O\le1\), necessarily \(b_*\le1\).

A simple refinement of the chain count now gives
\[
 a\le2+4C+9O+2b_* .\tag{6}
\]
In each direct chain of regular zeros of order \(s\), take a maximum collection of disjoint three-vertex subpaths whose two outer \(b_z\) sites have free contacts. If the chain contains \(b'\) exceptions, its collection size \(p'\) satisfies \(s\le2+2b'+3p'\). This is the forest hitting argument of ZeroLayer equation (7) applied to a path. Explicitly the good vertices have total degree at least \(2s-2-2b'\), and by the hitting set at most \(s+3p'\). Extend those subpaths by the arm heads at both ends. The resulting eight-edge routes between free contacts are disjoint from the packing above. Their total count \(p\) therefore satisfies \(p+I_0+I_2+J\le C+O\) by ZeroChains equation (3). In the chain count of ZeroChains equations (7)–(8) take block length three, using \(p\) and adding \(2b_*\). This gives
\[
 a\le3p+2+4(I_0+I_2)+5O+3J+2b_*\le 2+4C+9O+2b_* .
\]
Thus if \(C=1,O=0\), then \(a\le8,X\le5\), and if \(C=0,O=1\), then \(a\le13,X\le4\). Both imply (2). The only remaining case has \(C=O=0\).

## 5. Endpoints on a chain without losses

All remaining cases have \(C=u=P=O=\rho=0\). There are no internal pieces and all zeros are regular, by [ZeroChains, equation (6)](../review/ZeroChains.md#3-constructing-simultaneous-packets-and-direct-routes). Thus each mixed component is a path of zeros joined directly, with one regular arm of remainder two at every zero and two further pendant pieces of remainder zero, at the ends of the path. They can both be at the same zero when the path has order one.

Each of those two further pieces has at most one unmarked site, necessarily the first site next to its zero. For if the first site were marked and a later site unmarked, reserve the first, protect one unmarked site in the suffix of remainder two and add the marked packet through the zero and the regular arm head. This saves one above \(K-X\), contradicting \(\nu=0\). If the first site and another were both unmarked, reserve the first and protect the other, again saving one. On a piece with such an unmarked first site omit its first three sites, using the remaining base triples. The third site \(v_i\) is marked, where \(i\) indexes its zero along the path. In all regular arms keep only the last multiple of three sites in the packing. This realizes \(K-X\), including the clean packing if present, while leaving all zeros, all arm heads \(s_i,b_i\), and the omitted triples available.

There can be no pair of those unused marked sites having free contacts and joined by a six-edge path on unused cubic vertices. Otherwise this gives an extra eight-edge route contradicting ZeroChains equation (3). For sites on different arms reached at their zeros in \(u_1,u_2\) steps, the length along the zero path is \(u_1+|i-j|+u_2\). We use only this explicit route length.

1. The exceptional single requires six zeros and both omitted triples. The pairs of the cyclic list
   \[
       v_1,\ b_2,\ b_4,\ b_6,\ s_3,\ v_1
   \]
   all have this length six. Each pair must have exactly one owner contact. Two such contacts already give an octagon and no such contact gives the excluded free pair. Alternation around this odd list is impossible.
2. The exceptional double with two mixed components requires \(X=4\), so both extremes in both components have omitted triples. Each component has at most four zeros by the five-block argument of ZeroChains. For three zeros, take the pairs \((b_1,b_3),(b_2,v_1),(s_1,v_3)\). For four take \((b_1,b_3),(b_2,b_4),(s_3,v_1)\). Each list consists of three pairs with disjoint endpoints and the required six-edge paths. At most two of the pairs have an owner contact in the component. Thus each component has at most two zeros, contradicting \(a\ge7\).
3. The exceptional mixed and clean pair needs \(2a+3X\le8\). We already have \(a\le4\) and \(X\le2\). If \(a\ge3, X\ge1\), orient from an omitted triple and take \((b_1,b_3),(b_2,v_1)\). If \(a=2,X=2\), take \((b_1,v_2),(b_2,v_1)\). Each pair must have an owner contact. Thus both mixed owner contacts are on unused sites, giving \(f\ge K-X\) and so \(g=0\). But those owner contacts lie in \(L_1\), and from any of them the next two sites along its piece exist and are marked. Indeed the contact is either the second site on a piece of remainder two or the third on a piece of remainder zero, and cannot be the last site. Those three sites yield a leg by square avoidance. With the clean leg this gives \(g\ge1\), a contradiction.

This proves (2) in every case.

## 6. Summation

Subtract the first identity of (1) from three times its second. The group terms are nonnegative, giving
\[
 4(144n-77e)=40\Lambda-12q
 \ge2x+64\rho+68E+46U+52F+52B
 \ge2x+64\rho+572\varepsilon .
\]
The conclusion is a restriction on the density at an unrestricted minimum. Cubic graphs are still possible under this restriction.

The [Lean certificate](ForestChains.lean) checks the arithmetic of the cover, the case reductions and the summation conditional on the graph inequalities. The underlying graph arguments are written mathematics.

# A cut in the two-edge graph beyond the 43/23 estimate

**Written theorem with finite certificates, 27 December 2026.** Take the unrestricted minimum by order \(n\), then size \(e\), among all nonempty simple graphs of minimum degree three or more with no dyadic simple cycle. Let \(\rho\) be the cycle rank of the graph induced by cubic vertices and \(\varepsilon\) indicate at least one free high vertex in the assignment below. Then
\[
 \boxed{6607n-3534e\ge845\rho+6216\varepsilon .} \tag{A}
\]
The coefficient \(6607/3534\) improves \(43/23\) by exactly \(1/81282\). This bound still allows cubic graphs. The proof uses [PhaseTree](../incidence/PhaseTree.md), [EqualityTree](../incidence/EqualityTree.md) and the simultaneous extra charge at clean doubles from [Clean](../parity/Clean.md). To isolate the dependence on EqualityTree, we keep an explicit error term \(76N\) up to the final estimate, where \(N\) counts acyclic single-owner mixed groups with \(T=0\).

The key point is that a double owner of vanishing local cost can sometimes be retained at full four-edge capacity while leaving all its crossing two-edge sites unused. Others can be omitted entirely. This makes a cut argument on the clean singles possible even when there are many double owners.

## 1. Interface

Use [WholeComponents](../WholeComponents.md) for the witness assignment and projection rule, [PhaseTree](../incidence/PhaseTree.md) for the local scores, [TwoScores](../review/TwoScores.md) for the second tree bound and [TightSpokes](TightSpokes.md) for the clean path properties at a cut. We spell out which bounds are used. Suppose that there is a high vertex, as otherwise \(e=3n/2,\ \rho\le3n/2,\ \varepsilon=0\) imply (A).

The high set \(H\) consists of the vertices of degree at least four, with \(h=|H|\). All other vertices are cubic. Those with \(j\) high neighbors comprise \(L_j\), where \(j=0,1,2\). Zeros are vertices in \(L_0\), sites those in \(L_1\cup L_2\). The ordinary two-edge graph \(J\) on \(H\) has one edge per \(L_2\) site, and is simple and 2-degenerate by square avoidance, uniform lifting and order minimality.

Assign each whole component of the cubic subgraph to a high owner with at most two contacts outside it. The \(m\) groups are the unions of components with the same owner, and \(t=h-m\) high vertices are free, without groups. A double owner has exactly two contacts in each of its two components and none elsewhere. A mixed component contains zeros. A clean one does not. The components induced on sites are pieces. A mixed piece links to one zero by one edge if pendant, or by two edges to possibly different zeros if internal.

Within a group let \(w\) indicate a double, \(a\) count zeros, \(\rho\) be the cycle rank of the group on cubic vertices, \(K\) sum the floors of the piece orders divided by three, and \(r\) sum the remainders of clean pieces. Keep the maximizing assignments and extra packet weight \(u=k'_i\) of [ZeroChains](../review/ZeroChains.md). The loss \(L\) counts mixed pieces of remainder one plus twice the number of zeros receiving no assignment. Let \(\delta=\delta_x+\delta_y\) be the double-owner charge of WholeComponents, with \(\delta_x=(2-b_v)_+\) when a double owner has \(b_v\) neighbors in \(L_2\). These charges vanish at singles. At doubles \(\delta\le2\) and \(r\le1+2\delta\).

A mark means a free contact or an owner contact. A dual site has both. Count unmarked sites by \(X\) and dual sites by \(d\), capping only \(d\) at two. Write \(X_2\) for unmarked sites in \(L_2\). Use the four-edge weight \(f\) of StrictGap and the eight-edge weight \(g\) of PhaseTree, including the extra owner-terminal option of ZeroLayer and the [binary choices](../parity/Configurations.md) of Clean. With \(M\) the maximum marked packet weight, put
\[
 \begin{aligned}
 A&=a+X,\quad C=2-K-u+X+f+g-d,\quad D=1+C+2\delta-r,\\
 T&=8C+4+d+2w+10\delta-6r+6(u+L)-A .
 \end{aligned}
\]
Then \(C,D,T\ge0\) and \(0\le M-K+X-u\le C\). Increasing \(g\) by allowing more choices only increases these three lower-bounded quantities. All eight-edge interiors for each group use only its cubic vertices and possibly its owner. Sums of chosen weights on free terminals, net of cost two per promoted owner, satisfy the usual projection budget. When using the additional binary choices, apply the binary configuration theorem to the union of the terminal sets.

Call a group **tight** if \(T=0\). Global variables are sums when repeated locally, and we set
\[
 \begin{aligned}
 x&=2h-|L_2|,\quad y=2h-\sum(K+u),\\
 E_x&=x-\sum\delta_x,\quad E_y=y-\sum\delta_y,\quad E=E_x+E_y,\\
 U&=x+\sum(d-X-2w),\quad F=2t-\sum f,\quad B=2t-\sum g .
 \end{aligned}
\]
These differences are nonnegative. In fact \(E\ge4\varepsilon\) and \(U,F,B\ge2\varepsilon\) by PhaseTree. With \(q=2n-e,\ \Lambda=8q-n,\ Z=3\Lambda-q=43n-23e\), we use the exact identities
\[
 \begin{aligned}
 q&=m+2t+\rho-w,\qquad 2t=a+x+2w-2\rho,\\
 \Lambda&=t+2\rho+2E+U+F+B+\sum(D+u+L),\\
 2Z&=12\rho+10E+7U+8F+8B+\sum T .
 \end{aligned}\tag{1}
\]
The last is PhaseTree equation (1). The preceding line is [ZeroChains, equation (1)](../review/ZeroChains.md#1-inputs-and-exact-accounting).

## 2. Tight doubles in a forest

Assume \(\rho=0\) in the group in this section. When \(C=u=L=0\), every mixed component has the following simple form by [ForestChains, Section 5](ForestChains.md#5-endpoints-on-a-chain-without-losses). Its zeros form a direct path, each carrying a fully marked pendant arm of order two modulo three. There are two additional pendant pieces of remainder zero, one at either extreme, both at the same zero for a singleton. Only the first site next to the zero on either additional piece can be unmarked. When this happens treat that first site as an extra vertex extending the direct path. Its remaining piece is an arm of order two modulo three. The resulting path in a mixed component has as many vertices as its \(A\). We call this the extended path.

Leave all extended path vertices and each arm's first two sites \(s_i,b_i\) unused. Pack the remaining multiples of three completely, including the untouched extra pieces. On the mixed part this gives \(K_m-X_m\) marked triples. On any clean part below take the full marked packing of the fully marked path. A direct eight-edge free-to-free route on unused vertices would contradict \(C=0\) by ZeroChains equation (3). Thus of each pair of unused marked sites at distance six along this tree, exactly one sees the owner, and that site has no free contact. Indeed two owner contacts give an octagon, and a pair of free contacts gives the excluded route.

### Two mixed components

By [PhaseTree, Sections 2 and 4](../incidence/PhaseTree.md#4-group-verification), each component has packing score at most 12, improved to at most \(-3\) when its blank count \(A_i\) is at least five. We may use ordinary scores without the dual bonus here. In its equation (2) the constant on a double before subtracting these scores is \(36,15,18\) at \(d=0,1,2\) respectively, plus \(6+30\delta-10r\). Here \(r=0\). Tightness requires \(d\ge1\), \(\delta=0\) and both \(A_i\le4\). Then \(T=0\) forces \(C=u=L=0,\ A=6+d\).

At \(d=2\) the two extended paths both have order four. The pairs \((b_1,b_3)\) and \((b_2,b_4)\) in each component need four distinct owner-only contacts in total, impossible with two dual contacts. At \(d=1\) the extended paths have orders three and four. The same argument gives three owner-only contacts, using just \((b_1,b_3)\) at order three. These are all possible owner-only contacts. Hence the remaining \(K-X\) triples have free contacts at both ends, giving \(f\ge K-X\). But \(C=0,d=1\) requires \(f+g=K-X-1\). This excludes both cases.

### One mixed component

Here PhaseTree gives strict positivity unless \(r=1,\delta=0,d=2\) and the clean path is fully marked. To verify this, the clean score is at most \(6,8,16\) for \(r=0,1,2\), respectively, and the mixed score is at most 12. The lower constant in PhaseTree equation (2) is at least \(21+30\delta-10r\), strictly larger than the sum if \(r=0\) or \(\delta\ge1\). At \(r=1,\delta=0\), positive clean packing excess gives clean score at most \(-4\), enough again. Otherwise the clean path is fully marked. The case \(d=0\) gives the constant \(36+6-10\). At \(d=1\) start the packing at the dual end, using the clean leg improvement to give \(60-21+6-10\). Both give strictness.

At \(d=2\) the owner's only contacts in \(L_2\) are the two dual ends of the clean path. The two owner contacts on the mixed component belong to \(L_1\). The score bound at \(A\ge5\) gives \(3T\ge6-(-3)>0\). Thus \(T=8C+2+6(u+L)-A=0\) forces \(A=2,\ C=u=L=0\).

In the full four-edge projection on high vertices one can avoid at least one of the two mixed \(L_1\) contacts as a label end, except when both are first sites next to zeros on the additional pendant pieces of remainder zero. For a contact on a piece of remainder two use single-site protection. For a contact farther out than the first site on a piece of remainder zero, reserve the first site. Use it with the assigned arm head through that zero, and protect the contact in the suffix of remainder two. The suffix gives one fewer base triple, restored by the packet through the zero. Pack the assigned arm leaving its head unused. The four-edge weight remains \(K\) since \(u=0\). Here all sites are usable, including sites counted in X.

When this avoidance is possible it gives one extra unit against \(y\). Choose the nonowner contact on each clean end. The double owner occurs at most once, so omitting it costs at most one unit of weight and saves two in terminal budget. This choice is simultaneous with all extra charges for the clean doubles in [Clean, equation (1)](../parity/Clean.md#1-statement) and with the original charges in WholeComponents. Indeed each double spends every incidence on its own two components. Thus together the number of newly charged doubles and the acyclic tight clean doubles of charge zero is at most \(E_y\).

In the remaining case both first sites of the additional pieces see the owner. No unmarked site remains, so \(a=2,X=0\). Each of those pieces gives a leg on its first triple. The clean path gives another from its first dual end. Thus \(g\ge2\) and \(f+2\le f+g=K\). Moreover one can realize \(f+2\) four-edge labels with the owner retained, **leaving all four mixed \(L_2\) sites unused**. At each zero take the triple through the first sites of the two incident pieces. On the assigned arm pack its interior leaving both ends unused. On the other piece pack the remaining suffix, leaving the outermost site unused. This keeps the full weight \(K\) together with the clean path, whose two extreme sites are dual.

### Clean doubles

The acyclic tight clean doubles of charge zero have already been charged to \(E_y\). Each other acyclic tight clean double has \(\delta=1,\ C=D=u=L=0,\ r=3,\ X=0,\ d=2\) by Clean Section 2. Its only owner contacts in \(L_2\) are the dual ends of the path of remainder one. It has \(g\ge1\), since the latter path gives a leg and the other path has two interior owner contacts, either of which can give another leg. The second path has order at least five, and square avoidance makes the opposite site in any such triple free.

With the owner omitted we can achieve \(f=K-g\) free four-edge labels avoiding both ends of the second path. Indeed tile its interior completely and take a full packing on the first path from a dual end. At most two triples lose a free end. If \(g=1\), at most one does, since two such triples and the dual-end leg would give \(g\ge2\). Thus these owners can stay omitted at no cost to the four-edge count. They have exactly two neighbors in \(J\), both free.

## 3. The exceptional groups

Put the following groups in \(\mathcal D\).

* A group with \(T>0\) or \(\rho>0\).
* Any acyclic tight double charged to \(E_y\) as in Section 2.
* The \(N\) acyclic tight mixed singles.

Consequently
\[
 \sum_{i\in\mathcal D}\max(1,T_i)\le\sum T+\rho+E+N . \tag{3}
\]
Use a subscript \(*\) for sums over \(\mathcal D\), so \(w_*\) counts its doubles. Write \(w_1,w_2\) for the numbers of clean and mixed doubles outside \(\mathcal D\), and let \(b_*=|\mathcal D|\). Then
\[
 \begin{aligned}
 w&=w_1+w_2+w_*,\quad a=2w_2+a_*,\\
 t&=2w-w_1-w_*+(a_*+x)/2-\rho,\qquad x\le E+\sum_*\delta_x .
 \end{aligned}\tag{4}
\]
The last follows from \(x=E_x+\sum\delta_x\) because the uncharged tight doubles have \(\delta_x=0\).

We need a four-edge packing on every group of \(\mathcal D\), with its owner retained and using only marked ends. It can give weight at least \(K+u-X\), at cost relative to \(f+2\) at most
\[
 c_i=C_i+d_i,\qquad
 f+2-(K+u-X)=C+d-g .
\]
The count of \(L_2\) sites used can be limited to
\[
 \mu_i=2+2w_i+C_i+L_i-u_i . \tag{5}
\]
Indeed in the base packing with assigned ends, reserve both ends of each pendant piece of remainder two. Its outer \(L_2\) site is left unused. The count of such pieces is \(a-O+u-P_1-I_2\), with \(O\) empty zeros, \(P_1\) mixed pieces of remainder one and \(I_2\) internal pieces of remainder two. By [ZeroLayer, equation (4)](../ZeroLayer.md#2-exposing-both-ends-of-internal-pieces), \(I_2\le O+C\). Thus at least \(a+u-L-C\) sites are left unused among the \(a+2+2w-2\rho\) sites in \(L_2\). Discard any unmarked ends as in StrictGap, losing weight at most \(X\). This gives (5).

## 4. A cut adapted to both kinds of double owners

The remaining single groups outside \(\mathcal D\) are tight clean paths. By [Clean, Section 2](../parity/Clean.md#2-remainders) these satisfy the regularity hypotheses of [TightSpokes](TightSpokes.md). In detail, \(D=0\). At remainder one both ends are dual, \(X=0,\ K=f+g\), and at remainder two \(X=d,\ K=1+f+g\). Let \(Q\) be the owners of such paths with \(g=0\) and \(Y\) the owners with \(g=1\). In \(Q\) there are \(p\) paths of order four and \(v\) paths of order five. The preceding properties also follow without the binary enlargement. Indeed \(T\ge0\) already before enlargement, so an enlarged choice cannot strictly raise \(g\) at a tight group.

Use these four-edge choices from [TightSpokes, Section 2](TightSpokes.md#which-terminals-can-be-changed).

* In \(Q\) omit the owner and use the \(f\) free labels, consuming at most one extreme site of an order-four path, none on an order-five path.
* In \(Y\) use \(f\) free labels if the owner is omitted, \(f+2\) labels if retained. Either choice avoids all extreme sites.
* On the other remaining clean singles retain the owner and use \(f+2\) labels. Every extreme site used is dual.

All extreme sites of the tight clean single paths are marked. Writing \(e_Q\) for the number of edges of \(J[Q]\), we have
\[
 e_Q\le5B+(X_2)_*,\qquad
 2p\le U+\sum_*(X+2w-d). \tag{6}
\]
For the first estimate a marked \(L_2\) site between two owners in \(Q\) is on a five-site path. As in [TightSpokes, Section 4](TightSpokes.md#a-mixed-pair-with-exact-total-length-eight), use its other owner to join a route to a free contact on the first path with a complementary route to a free contact on the second. The two lengths are \(3,5\), \(4,4\) or \(5,3\). Their sum is exactly eight, and the two path interiors lie on different clean components apart from the joining owner. A matching supplies that many additional disjoint eight-edge labels since both groups originally have \(g=0\). Its size is at most \(B\). This graph of marked edges admits five matching classes by 2-degeneracy and maximum degree four. The only possible unmarked \(L_2\) sites are on exceptional groups. For the second estimate use \(U=x+\sum(d-X-2w)\). Outside \(\mathcal D\), each path counted by \(p\) contributes two, other clean singles contribute nonnegatively, and both kinds of double contribute zero.

For any independent set \(I\) of \(J[Y]\), put \(S=Q\cup I\). We claim
\[
 v+|I|\le e_J(S)+R,\qquad
 R=x+\mu_*+\tfrac32(F+c_*). \tag{7}
\]
Use the high terminals with \(S\) and the \(w_1\) clean doubles omitted. Keep all mixed doubles outside \(\mathcal D\) as terminals and use the choices of Section 2 on both kinds of doubles. Keep all exceptional owners as terminals and use Section 3. The total four-edge weight supplied is at least
\[
 \sum f+2(m-|S|-w_1)-c_* .
\]
For each \(z\in S\) let \(j_z\) count the edges of \(J\) from \(z\) to surviving terminals with their \(L_2\) sites still unused. No edge goes from \(S\) to a deleted clean double, whose neighbors in \(J\) are free. Of the crossing sites, at most \(p+\mu_*\) are used. To check this, the two double-owner choices avoid all nondual extreme sites and any dual site used there belongs to no crossing edge of \(S\). The omitted clean doubles themselves are not in \(S\). The same check applies to the retained single owners. Thus
\[
 2|S|-x-e_J(S)-p-\mu_*\le\sum_{z\in S}j_z
\]
by the edge bound on \(J[H\setminus S]\).

Each \(z\) has \(j_z\le4\) by at most two incidences from its own clean path and at most two exterior contacts. Use up to three unused crossing edges to make one extra label of weight \(s_z=\min(2,(j_z-1)_+)\). Its four-edge routes use the two crossing sites and \(z\) as interior vertices. These labels have disjoint interiors from the retained packing and each other. The four-edge budget gives \(\sum s_z\le F+c_*\). Since \(j_z\le1+3s_z/2\) for \(j_z\le4\), we get (7).

In particular \(v\le e_Q+R\). Partition \(Y\) into three independent sets by 2-degeneracy of \(J\) and sum (7) for the three sets. Each order-four owner has two edges to free terminals. Thus
\[
 3v+|Y|\le3e_Q+e_J(Q,Y)+3R\le e_Q+4v+2p+3R .
\]
Together these imply \(v+p+|Y|/2\le2e_Q+2p+3R\). Since the \(w_1\) clean doubles have \(g\ge1\) and all groups outside \(\mathcal D,Q,Y\) and those clean doubles have \(g\ge2\), we obtain
\[
 m\le b_*+t-B/2+w_1/2+2e_Q+2p+3R .\tag{8}
\]

## 5. Bounding the cost of an exceptional group

For each exceptional group set
\[
 z_i=4+8X_2+4X+6w-4d+12\mu+18c_i-10(D+u+L)+a+13\delta_x .
\]
We prove
\[
 z_i\le152\max(1,T_i). \tag{9}
\]
Here \(\mu\) means the upper bound (5), not an observed packing count. Use
\[
 X+X_2\le2+2w-r+u+L+3C .\tag{10}
\]
This is the [forest inequality](ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions) keeping the degree lost at unmarked \(L_2\) sites. In the lower bound on the sum of degrees of marked sites subtract only the **marked** sites of \(L_2\). Apply that forest argument to mixed components and clean paths together. On a clean cycle use the separate ordinary path bound as in ForestChains, since no \(L_2\) sites occur there. This gives (10) by \(M-K+X-u\le C\).

Also, [TwoScores, equations (4) and (5)](../review/TwoScores.md#2-two-tree-packings) give
\[
 4A+10(u+L)\le3T+52+10w+21d-30\delta+10r. \tag{11}
\]
Indeed its all-marked score \(8P-9A-24W_m\) is at most 16 per component. That score's induction includes blank count zero, so it also applies on a spanning tree of any clean component. Promoting the owner as a terminal separately at lengths four and eight costs at most four in total. Thus \(f+g\ge W_m-4\), which gives (11).

Using \(8X_2+3X\le11(X+X_2)/2\), substitution of (5), \(c_i=C+d\), and (10) yields
\[
 2z_i\le58+82w+28d+73C-40\delta+9r-33u+15L+2A+26\delta_x .
 \tag{12}
\]
Eliminating \(C\) using \(T\), we get
\[
 16z_i\le172+510w+151d-1050\delta+510r-702u-318L+89A+208\delta_x+73T .
\]
The part \(510w-1050\delta+510r+208\delta_x\) is at most 1376 by \(r\le2\) on singles, \(r\le1+2\delta\) on doubles and \(\delta_x\le\delta\le2\). The right side of (11) is at most \(3T+114\). These inequalities imply (9) when \(T\ge2\).

Suppose \(T\le1\). For a clean single the endpoint bound \(T\ge2D\) gives \(D=0\), hence \(C\le1,\ A\le3\) by (10), sufficient in (12). For a mixed single (11) gives \(32C+34(u+L)\le77\) after substitution for \(A\), so \(C+u+L\le2\). Then \(A\le22\), and (12) gives \(2z_i\le304\).

For a double with \(T\le1\), we have \(A\le8\). Here are details.
* On an all-clean double, (10) gives \(T\ge5C+2+d+10\delta-5r\ge5C-3\), so \(C=0,\ X\le4\).
* On a double with two mixed components, either component having at least five blanks makes the sum of the ordinary PhaseTree scores at most \(-3+12=9\), giving \(3T\ge21-9>3\).
* With one mixed and one clean component, five blanks on the mixed component give score at most \(-3\) there. The clean score is at most \(6,8,16\) at \(r=0,1,2\) as before. Since the constant is at least \(21+30\delta-10r\), these give \(3T>3\). Five unmarked sites on the clean component force \(n_c\ge1\), and \(n_c\ge2\) when \(r>0\), by \(X_c\le3n_c+2-r\). Thus the clean score is at most \(-9\) by the bound \(6+5r-15n_c\), again giving \(3T>3\).

Using \(A\le8\), the definition of \(T\) gives \(8C+6L\le13\). Hence \(C\le1\), with \(L=0\) if \(C=1\), and \(L\le2\) otherwise. Equation (12) gives \(2z_i\le304\) in both cases, proving (9).

## 6. Summation

Combine (6)–(8) with \(q=m+2t+\rho-w\) and \(Z=3\Lambda-q\). The good groups all have \(D=u=L=0\). Therefore
\[
\begin{aligned}
 w-w_1/2\le{}&Z-5\rho-6E-2U+3F/2+13B/2+3x\\
 &+\sum_*\big(1+2X_2+X+2w-d+3\mu+9c_i/2-3(D+u+L)\big).
\end{aligned}
\]
Apply (4) in the expression for \(\Lambda\) in (1) and use \(x\le E+\sum_*\delta_x\). This yields
\[
 \Lambda\le2Z-9\rho-7E/2-3U+4F+14B+\tfrac12\sum_*z_i .
\]
By (3), (9) and (1),
\[
 \begin{aligned}
 6607n-3534e+76N&=154Z-\Lambda+76N\\
 &\ge845\rho+\tfrac{1375}2E+535U+604F+594B\\
 &\ge845\rho+6216\varepsilon .
 \end{aligned}
\]
[EqualityTree, equation (1)](../incidence/EqualityTree.md) proves \(N=0\), giving (A).

The [Lean certificate](CutClosure.lean) checks the principal quantitative steps with the graph inequalities supplied as hypotheses. The hypotheses on clean and mixed paths are the written and finite-certificate results cited above. Replay from this directory with the Lean toolchain on the path.

~~~sh
cd ../Lean
lean ../projection/CutClosure.lean | diff -u ../projection/CutClosure.log -
~~~

## 7. Independent reduction before the equality certificate

This section gives an alternative check on the cases needed from EqualityTree. Suppose an acyclic mixed single belongs to the \(N\) counted above. Then \(d\ge1\), since the ordinary score in PhaseTree is at most 18 and the constant at \(d=0\) is 36. We have
\[
 A=8C+4+d+6(u+L),\qquad 32C+34(u+L)\le36+17d
\]
by (11). This gives \(A\le22\) at \(d=2\) and \(A\le13\) at \(d=1\). The bounds \(R\le22,\ R^+\le15\) of TwoScores for the ordinary and dual-root scores **without** the \(10(u+L)\) subtraction now force \(u=L=0\) by its equation (4). At \(d=1,C=0,A=5\), the actual dual-root bound is 7 by [the table](../review/check_two_scores.txt), too small. At \(d=2,C=0\), we have \(A=6\). We show this is also impossible.

Use the extended path of Section 2, now with six vertices. The packing away from the first two arm sites has \(m_0=K-X\) triples. If one dual site is among the reserved second sites \(b_i\), there is a second site two positions away along the extended path, at cubic distance six. That site cannot see the owner. The resulting direct route between free contacts is disjoint from the packing, impossible. Thus the dual sites all occur at ends of retained triples, either on sufficiently long arms or on untouched additional pendant pieces. There are at least two, in distinct triples. Each such triple is both a leg and free-to-free.

Write \(l\) for the number of triples able to supply a leg. If \(2\le l\le3\), at least \(m_0-l+2\) triples can be retained with free ends, and \(g\ge l-1\). This contradicts \(f+g=m_0\). Hence \(l\ge4\). We have \(f\ge m_0-2\) by the owner-terminal option, so \(g\le2\). Now even a direct free-to-free eight-edge route on the unused vertices **and at most one retained triple** is impossible. Three other legs still give an additional label of weight two disjoint from it, using the owner internally.

There must be some third marked site at depth three from an extended path vertex. Indeed a dual end has already been located beyond the reserved head of an arm or on an untouched additional piece. Write \(v_i\) for its arm's or piece's third site. The first three sites of the branch containing \(v_i\) use at most one retained triple. If \(2\le i\le5\), the three sites
\[
 v_i,\ b_{i-1},\ b_{i+1}
\]
are pairwise at distance six along the indicated paths. At \(i=1\) use instead the cyclic list \(v_1,b_2,b_4,b_6,s_3,v_1\). At \(i=6\) reverse the indexing. Every pair in the triangle or consecutive pair in the list has an available six-edge path using at most one retained triple. Thus each pair must have exactly one owner contact. This is impossible on an odd cycle.

Thus even without EqualityTree the only possibilities still counted in \(N\) have
\[
 (d,C,A)\in\{(1,1,13),(2,1,14),(2,2,22)\},\qquad u=L=0 .
\]
All direct routes in this argument have six cubic edges plus two high-contact edges. The legs used for weight two have four edges each and are joined through their common owner. No mixed-length cycle is lifted.

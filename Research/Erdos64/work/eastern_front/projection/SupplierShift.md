# Paying for the sites supplied by other owners

**Written theorem with finite certificates, 27 December 2026.** Among all nonempty finite simple graphs of minimum degree at least three without a simple cycle of power-of-two length, suppose one minimizes order \(n\) and then size \(e\). With \(\rho\) the cycle rank of its induced cubic subgraph and \(\varepsilon\) indicating a free high vertex in the assignment below, we have
\[
 \boxed{6(157n-84e)\ge106\rho+678\varepsilon,\qquad e/n\le157/84.} \tag{A}
\]
The coefficient \(1.8690476\ldots\) improves on \(501/268\) from [Transfer](../parity/Transfer.md). Cubic graphs remain possible.

The key change is to treat a long path with two missing marks as a potential beneficiary of adding another terminal. Its two missing sites have distinct suppliers, so either can restore the whole missing triple. The same distinction lets us protect multiple requests from one owner. Even a group one unit away from the local equality case now has a useful role in either deleting or restoring an owner.

## 1. Inputs

Use [WholeComponents](../WholeComponents.md) for the witness assignment and projection rule, [StrictGap](../StrictGap.md) for the four-edge choices, and [Transfer, Sections 1–2](../parity/Transfer.md#1-inputs-and-notation) for the inequalities and local classifications, including [EqualityTree](../incidence/EqualityTree.md) and [Clean](../parity/Clean.md). No change of assignment is needed. If there are no high vertices, (A) follows from \(e=3n/2,\ \rho\le3n/2,\ \varepsilon=0\). Assume there are high vertices.

Here is the notation used in this proof.

* There are \(h\) high vertices of degree at least four, independent by edge minimality. A cubic vertex lies in \(L_j\) according to its \(j=0,1,2\) high neighbors. The vertices of \(L_0\) are zeros and the others among the cubic vertices are sites.
* Assign each component of the induced cubic graph to one high owner having at most two contacts outside it. A group comprises the one or two components of an owner. Double owners have exactly two contacts in each component and none elsewhere. Free high vertices have no groups. Their number is \(t\), and \(\varepsilon=\mathbf1_{t>0}\).
* A clean component has no zeros. A mixed component has at least one. Pieces are the components induced by sites in each group. Let \(K\) sum the floors of their orders divided by three. Let \(r\) sum the remainders on clean components. Use the extra weight \(u\) at zeros and the loss \(L\) of [PhaseTree](../incidence/PhaseTree.md). Write \(k=u+L\), \(a\) for the number of zeros, \(w\) for the double indicator and \(\delta=\delta_x+\delta_y\) for the double charge of WholeComponents.
* A site is marked if it sees a free high vertex or its owner. The letters A, V, D, X indicate respectively free only, owner only, both and neither. Let \(X\) also count the unmarked sites, and \(d\) count dual sites capped at two. Let \(M\) be maximum marked packet weight, \(f\) the four-edge weight and \(g\) the eight-edge weight on free terminals, with the owner options and the binary enlargement of Clean.
* Locally keep
\[
 \begin{aligned}
 C&=2-K-u+X+f+g-d,\qquad D=1+C+2\delta-r,\\
 T&=8C+4+d+2w+10\delta-6r+6k-a-X .
 \end{aligned}
\]
All three are nonnegative. We have \(0\le M-K-u+X\le C\), \(f\ge M-2\), \(\delta\le2w\), \(r\le\min(4,2-w+2\delta)\). On all-clean groups \(T\ge2D-2w\).

Use \(q=2n-e\), \(x=2h-|L_2|\), \(y=2h-\sum(K+u)\). Globally write
\[
 E_x=x-\sum\delta_x,\quad E_y=y-\sum\delta_y,\quad
 U=x+\sum(d-X-2w),\quad F=2t-\sum f,\quad B=2t-\sum g .
\]
Each difference is at least \(2\varepsilon\), and \(E=E_x+E_y\). By PhaseTree,
\[
 2(43n-23e)=12\rho+10E+7U+8F+8B+\sum T . \tag{1}
\]

### The exceptional set and the other groups

Use exactly the exceptional set \(\mathcal R\) of Transfer. It includes all groups with \(T>0\) or positive cycle rank, and also \(j\) further acyclic doubles with \(T=0\) whose owners save one extra unit each on deletion at length four. Thus \(j\le E_y\) and there are at most \(\rho+j\) groups of cost zero in \(\mathcal R\).

Use the following counts outside \(\mathcal R\).

|Count|Groups|
|---|---|
|\(P\)|Single DAAD|
|\(c\)|All five-site singles|
|\(v\)|Single VAAVVAAV|
|\(H\)|Eight- and eleven-site singles with \(d=1\)|
|\(N\)|Seventeen-site singles|
|\(J\)|Clean doubles|
|\(Z\)|Mixed doubles|

Put \(L_*=P+c+v\), \(s=L_*-P+H+N\). In particular the \(H\) here is a count of groups. We use Transfer equation (10) in the form
\[
 \begin{aligned}
 U&=x+2P+\sum_{\mathcal R}(d-X-2w),\\
 s-J-2Z+\sum_{\mathcal R}(C-a-\delta)&=x+E-U-F-B-2\rho,\\
 q&=P+s+2J+4Z+\sum_{\mathcal R}(1+w+a)+x-\rho .
 \end{aligned} \tag{2}
\]

All changes at length four below use disjoint interiors in each family. The two- and eight-edge tests are separate. Coincident chosen terminals on a single proposed route produce a physical square or octagon, respectively for lengths four or eight. Every application uses one common length, with exactly the owner-terminal charge or internal-owner option of the cited projections.

## 2. Three changes to the local accounting

### The long path

The word for \(N\) is
\[
 \mathrm{DAAAVVAAVVXXVVAAD}.
\]
Its two X sites are in \(L_1\). Each has a single high neighbor belonging to another owner, called the supplier. These suppliers are distinct. A common supplier \(z\) would give the simple octagon
\[
 \text{owner},\ 9,\ 10,\ 11,\ z,\ 12,\ 13,\ 14,\ \text{owner}
\]
in the printed indexing.

This path has \(f=2,\ M=4\). Promoting the owner to a terminal gives the four marked triples at cost two. If a supplier is also a terminal then we can take **five** triples instead. Indeed there is at most one remaining unmarked site, which we can protect from endpoint use in a path of order \(3\cdot5+2\). This works even when both suppliers become terminals. Only one unit of improvement per target is claimed.

The paths counted by \(H\) have \(f=M-2\) as well. Their single X site is third from the dual end. If its supplier becomes a terminal and the owner stays outside, the first triple from the dual end has usable contacts. At order eleven the far triple also has two free ends. This gives \(f+1\) in either case as in Transfer.

### Clean singles with \(T=1\) and positive remainder

From \(T\ge2D\) these have \(D=0\). The formulas of Section 1 give \(r=2,\ C=1,\ X=d-1\), in particular \(X\le1\). Such a component is a path since \(d\ge1\). Both \(M=K\) by single-site protection and \(f+g=K\) hold. Separate these groups by \(g\).

|Count|Value of \(g\)|Available choice|
|---|---:|---|
|\(A_0\)|0|\(K\) units with only free terminals|
|\(W\)|1|\(K-1\) units with only free terminals|
|part of \(G_0\)|2|\(K=f+2\) marked units when the owner is a terminal|

These are exhaustive by \(f\ge M-2\). For the first two rows \(f>M-2\), so a maximizing choice in StrictGap uses only free terminals, allowing the owner as an interior vertex. Thus in an all-high count we can delete this owner at a loss of at most zero or one unit on its own group. In all three rows put \(\eta=X\). On every other exceptional group put \(\eta=0\).

### Mixed singles with \(T=1,\ C=k=0\)

These also allow promotion at no net cost. At \(d=0\), \(M-K-u+X\le C-1\) by the leg bound, impossible. At \(d=1\), \(a+X=4\). The dual-root score bound \(4\) in [TwoScores, equation (5)](../review/TwoScores.md#3-finite-certificates-independent-of-tree-height) would give \(3T\ge15-4\), impossible.

At \(d=2\) we have \(a+X=5,\ M=K-X=f+g\). Apply [EqualityTree, Section 3](../incidence/EqualityTree.md#3-six-blanks) through its construction of the extended path or cycle. That construction uses \(C=u=L=0\) and works for any length. In this case there are five positions, each with a fully marked arm of order two modulo three. Leave the first two sites of each arm unused, keeping \(M\) marked triples elsewhere. Every second arm site has another two positions away, at cubic distance six on unused vertices. No such second site can be dual. Its partner could not have an owner contact, and their two free contacts would give an extra eight-edge route disjoint from the packing, contradicting \(f+g=M\) by the leg estimate at \(d=2\).

The dual sites therefore occur at ends of retained triples, in distinct triples by square avoidance. At least two such triples can both serve as legs and be retained on free contacts. If there were only two leg triples in total, we would have \(f\ge M,\ g\ge1\). Hence there are at least three, giving \(g\ge2\). Since \(f\ge M-2\) we get \(f=M-2\), as claimed.

Use \(G_0\) for all the promotion cases in these two cost-one analyses. Let \(G_1\) count the remaining exceptional singles, excluding \(A_0,W,G_0\). These are the four classes of exceptional singles.

## 3. Which contacts can obstruct a deletion

Use the all-high four-edge packing with the usual double deletions of WholeComponents and the \(j\) extra deletions of Transfer. Let \(p_i\) count potential obstructions at exceptional groups as in [Transfer, Section 3](../parity/Transfer.md#3-low-owners-need-two-outside-contacts). These are used \(L_2\) sites meeting a deleted double owner and another nonfree high vertex, including any used by the additional spoke. All other \(p_i\) vanish. The original bounds and two refinements are
\[
 \begin{aligned}
 p_i>0&\ \Longrightarrow\ 1\le\delta,\quad p_i\le2+\delta-d,\\
 r\ge2&\ \Longrightarrow\ p_i\le2,\\
 \delta=1,\ r\ge2,\ d\ge1&\ \Longrightarrow\ p_i\le1 .
 \end{aligned} \tag{3}
\]
To verify them let \(b_v\) be the owner's number of \(L_2\) contacts and \(\alpha_v\) its number of positive-remainder clean components with at least one \(L_1\) owner contact. A deleted double has \(b_v\le2+\delta\) by the charge formula. The extra deletions have only dual \(L_2\) owner contacts.

For \(r\ge2\), suppose first there is a clean component of remainder two. It and the other component each have just two owner contacts. When the two \(L_2\) ends of the remainder-two component meet the owner, omit both from the packing there. If a spoke uses them, then \(b_v=2\) and all potential obstructions are there. When just one end meets the owner, omit that end and protect the \(L_1\) owner contact in the remaining piece of remainder one. When neither end meets the owner no obstruction is possible there. This gives \(p_i\le2\) in all cases. Otherwise both components have remainder one. On each component with both \(L_2\) ends meeting the owner leave one end unused, again enough. These packing choices preserve the original double savings. Clean cycles have no \(L_2\) sites.

For the last bound in (3) only \(b_v=3\) needs attention. Then \(\alpha_v=0\), since \(b_v+\alpha_v-2\le\delta\). Every clean component of positive remainder must have both owner contacts in \(L_2\). There is just one such component, of remainder two, so we can omit both of those contacts. No spoke is needed at \(b_v=3\). This proves (3).

### A charged double costs at least two when the cost is positive

For a double with \(\delta>0\) the small-case argument of [Transfer, Section 5](../parity/Transfer.md#5-local-allowance-for-an-exceptional-group) gives
\[
 1\le T\le2\quad\Longrightarrow\quad
 \delta=1,\quad r=2,\quad d\ge1 .
\]
At \(T=1\) it gives \(d=1,\ C=k=0\), a clean path of order two with the two owner contacts, and \(a+X=4\) on the mixed component. We can exclude this last case completely.

As in Section 2 the mixed component has an extended path or cycle of four positions. A four-cycle is forbidden. On the path leave the arm heads unused, keeping \(K-X\) marked triples. The pairs of second arm sites at positions \((1,3)\) and \((2,4)\) each have distance six on unused vertices. A free pair gives a further direct eight-edge route. Even with the one-unit leg loss at \(d=1\) this gives \(f+g\ge K-X\), impossible. Thus both pairs require owner contacts, exhausting the owner's two mixed contacts. Every retained triple now has free ends, contradicting \(f+g=K-X-1\). We have shown
\[
 \delta>0,\quad 1\le T\le2
 \quad\Longrightarrow\quad T=2,\quad \delta=1,\quad r=2,\quad d\ge1 . \tag{4}
\]

## 4. Simultaneous requests

For this section an exterior \(L_1\) contact is *eligible* if it is at a group outside \(\mathcal R\) or at one of the clean singles with \(T=1,\ r=2\) of Section 2. Any exterior \(L_1\) contact is an X in its own group, since its sole high neighbor is a different owner. Thus eligible contacts occur on clean paths of remainder two. A request to protect any one of them from triple-end use costs no base triple. There is at most one eligible position in any group, except in \(N\), where the two suppliers are distinct.

Take the following candidates.

* Among \(L_*\) and \(A_0\), take every owner with at most one ineligible exterior \(L_1\) contact. Count these by \(R_0\).
* Among \(W\), take every owner with no ineligible exterior \(L_1\) contacts. Count these by \(R_1\).

Set \(R=R_0+R_1\). Write \(m_1\) for the number of owners in \(W\) outside the candidates that supply a site of \(H\) or \(N\). Each such owner supplies at most one of these sites, having at least one ineligible exterior contact. Counting distinct ineligible sites gives
\[
 2(L_*+A_0-R_0)+m_1\le\sum_{\mathcal R}(X-\eta),\qquad m_1\le W . \tag{5}
\]
We claim
\[
 R\le E_x+5(E_y-j)+\sum_{\mathcal R}p_i . \tag{6}
\]

First discard the AAVVA candidates with fewer than two total \(L_2\) contacts. Their number is at most \(E_x\) by deleting them simultaneously with the original double deletions in the two-edge count. Discard also the candidates adjacent to the obstructing sites counted by \(p_i\).

The remaining candidates make the following choices when deleted.

1. A remaining AAVVA has both exterior contacts in \(L_2\), so the one original triple loses at most one unit. Every other \(L_*\) owner can avoid all its own \(L_1\) contacts as triple ends by the packings in Transfer Section 3. An \(A_0\) or \(W\) owner uses the free-terminal packing of Section 2, possibly using that owner internally.
2. For an \(R_0\) candidate with two exterior \(L_1\) contacts, request protection on an eligible one. No request is needed for the others of \(R_0\). Every \(R_1\) candidate requests protection on **all** its exterior \(L_1\) contacts. These are at distinct groups by the observation about \(N\). Thus the total possible loss on own and exterior \(L_1\) contacts is at most one per candidate.
3. Make conflicts between candidates sharing a two-edge adjacency, between a requester and a candidate owning its target, and between two requesters at a common group. For any subset of \(z\) candidates there are at most \(2z\) edges of this conflict graph. Each two-edge adjacency uses at least one exterior \(L_2\) contact of an endpoint. Each request uses a distinct exterior \(L_1\) contact. A request targeting a candidate owner has no other requester there, since a common target can only be an \(N\) group, which is **never** a candidate. Hence at most one conflict edge per request suffices. This proves the claimed edge bound since each candidate has at most two exterior contacts.

The conflict graph is 4-degenerate and has a proper five-coloring. Delete one color simultaneously. The requests are compatible and no request changes a group making its own deletion choice. Whenever an \(L_2\) end is needed, choose a surviving terminal. The preliminary discard using \(p_i\) accounts for every possible conflict with a deleted double, while two deleted candidates at one site would have been adjacent. Double owners have no exterior contacts. The only internal use of a deleted single owner occurs on that owner's own group. Thus all choices are compatible with the retained packets and the original spoke additions. Each color has size at most \(E_y-j\) by the four-edge count, proving (6).

## 5. Restoring other owners

We claim
\[
 H+N\le4F+2R+m_1+2G_1 . \tag{7}
\]
Use the projection on free terminals, independently of Section 4. Call a target in \(H\) or \(N\) available when at least one of its X sites has a supplier in \(H,N,G_0\). Promote every owner in \(N\) and \(G_0\), and independently promote each owner in \(H\) with probability \(1/2\). These promotions have no net cost, since each such owner admits \(f+2\) marked units at a charge of two for its extra terminal.

For each available target choose a supplying owner in these classes. It belongs to a different group. An \(H\) target gains one unit whenever its chosen supplier is promoted and the target itself is not. An \(N\) target gains one whenever that supplier is promoted. By Section 2 these gains all use disjoint regions across targets, with the supplying owners appearing only as terminals. Thus the number gaining in any realization is at most \(F\). Each available target gains with probability at least \(1/4\), so there are at most \(4F\) available targets.

Each remaining target must have an exterior contact supplied from outside the three classes. A double can supply none. Among \(L_*,A_0\) only candidates have a spare contact for these targets, and noncandidate suppliers in \(W\) supply at most \(m_1\) in total. The other possible suppliers are \(G_1\). This proves (7).

## 6. Local and global arithmetic

For each exceptional group put \(h_i=-2,1,0,4\) on the four classes \(A_0,W,G_0,G_1\), respectively, and \(h_i=0\) on doubles. Define
\[
 z_i=2-2w-2a-4\delta+4C+X+2d+3h_i-3\eta+18p_i.
\]
We prove
\[
 z_i\le
 \begin{cases}
 20 & T=0,\\
 11T & T>0 .
 \end{cases} \tag{8}
\]
Use [ForestChains, equation (3)](ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions) giving
\[
 X\le3C+2+2w-r+k,
\]
improved by three at \(d=0\) since \(M-K-u+X\le C-1\). With \(h_i\le4-4w\), substitution for \(a\) from \(T\) gives
\[
 z_i\le12-12w+2T-3C-24\delta+9r-9k+18p_i , \tag{9}
\]
improved by nine when \(d=0\). At \(T=0\), Transfer Section 5 gives \(p_i=0,C\le1\), with \(C=0\) on doubles and \(d=0\) on exceptional singles. The definition of \(z_i\) and the forest inequality give (8) directly.

For a single with \(r>0\) we have \(a=k=0\). At \(T=1\) we have \(C=1,\ X=d-1=\eta,\ h_i\le1\), so \(z_i\le11\). At \(T=2\), \(r=1\) implies \(C\ge1\), enough in (9). At \(r=2\), \(T=2\) requires \(C=1,\ d=2,\ X=0\), giving \(z_i\le22\). Indeed \(C\ge1\) since \(D\ge0\), while \(X=8C-10+d\le3C\) would require \(d=0\) at \(C=2\), when the improved exposure bound rules this out. Equation (9) suffices for \(T\ge3\).

For a single with \(r=0\), (9) suffices unless \(T=1,\ C=k=0\). Such a group has \(a+X=3+d\) and \(X\le2\), so it is mixed and belongs to \(G_0\). Using \(h_i=0\) saves twelve in (9).

For a double with \(\delta=0\), (9) suffices since \(p_i=0,\ r\le1\). For \(\delta>0,\ 1\le T\le2\) use (3)–(4) in (9). For \(T\ge3\) the right side of (9), with the \(d=0\) improvement when applicable, is at most \(2T+27\). To see this, at \(r\le1\) use \(p_i\le2+\delta-d\) whenever positive. At \(r\ge2\) use \(p_i\le2\), improved to one for \(\delta=1,\ d\ge1\), and \(r\le\min(4,1+2\delta)\). In both cases \(d=0\) saves at least twelve from the exposure improvement and \(C\ge1\). This proves (8).

Use \(s=L_*-P+H+N\) with (5) and (7), then eliminate \(P\) by the first equation of (2). The result is
\[
 2s\le6R+8F+x-U+\sum_{\mathcal R}(h_i+d-2w-\eta).
\]
Substitute in the last two equations of (2), applying (6), to obtain
\[
 2q\le14E_x+86E_y-90j+28F+2U+4B+6\rho+\sum_{\mathcal R}z_i.
\]
The sum is at most \(11\sum T+20(\rho+j)\) by (8). Subtracting this estimate for \(2q\) from eleven times (1) gives
\[
 \begin{aligned}
 6(157n-84e)
 &=22(43n-23e)-2q\\
 &\ge106\rho+70j+96E_x+24E_y+60F+84B+75U\\
 &\ge106\rho+70j+678\varepsilon .
 \end{aligned}
\]
This proves (A).

## Verification

The [Lean arithmetic](SupplierShift.lean) checks the numerical inequalities with the stated graph bounds as hypotheses. The graph choices and structural claims are written arguments using the cited results. Replay from this directory with the Lean toolchain on the path.

~~~sh
cd ../Lean
lean ../projection/SupplierShift.lean | diff -u ../projection/SupplierShift.log -
~~~

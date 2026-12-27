# A local projection bound using lengths two, four and eight

**Written proof with a finite integer check, 27 December 2026.** At a hypothetical unrestricted order minimum, with edge count minimized second, one has
\[
 30n\le258h+123a+45x
 \quad\Longrightarrow\quad
 43q-5n\ge a+14x
 \quad\Longrightarrow\quad
 e\le\frac{81}{43}n.
\]
Here \(q=2n-e=h+(a+x)/2\) and \(x=2h-b\). This excludes the interval above \(81/43\approx1.883721\) at such a minimum. It leaves every cubic case open. There is no claim of a Lean proof for the finite enumeration.

## Setup and dependencies

Use the degree partition, projection principle, Alice packing and witnesses from [MarkedTriples](MarkedTriples.md). None of this argument uses a defect comparison. We restate the interface to make the new accounting precise.

* The independent high set \(H\) has \(h\) vertices. The cubic classes \(L_0,L_1,L_2\) have zero, one, two high neighbors, respectively, with \(|L_0|=a,\ |L_2|=b\). There is no \(L_3\). Put \(D=G[L_1\cup L_2]\), \(S=|V(D)|=n-h-a\), \(z=|E_G(V(D),L_0)|\le3a\). The case \(h=0\) follows immediately by degree counting, so assume \(h>0\).
* An internally disjoint collection of equal-length dyadic paths between members of a subset \(R\subseteq H\), with interiors outside \(R\), gives at most \(2|R|\) paths. A proposed equal-end route of length at least four would be a forbidden simple cycle, and every two-edge route below has distinct ends by construction. Parallel edges lift to a simple cycle of twice the chosen length. A projected dyadic cycle lifts to a simple dyadic cycle by multiplying its length by the common path length. Hence the projection is simple and 2-degenerate by unrestricted order minimality.
* Components of \(D\) are paths and cycles. In a component of order \(s=3k+r\), \(0\le r\le2\), Alice chooses \(k\) disjoint triples. Put \(l=1\) for a positive remainder in a component touching \(L_0\), and \(l=0\) otherwise. Every component with \(l=1\) reserves an uncovered endpoint and assigns it to a neighbor in \(L_0\). Add one triple through each vertex of \(L_0\) receiving two or three assignments. With \(k'\) added triples and \(p=\sum k+k'\), the assignment count gives \(\sum l\le a+2k'\).
* The \(J\) components with \(r>0\) and no edge to \(L_0\) receive witnesses with at most two high-to-cubic incidences outside their respective component. Indeed these are entire components after deleting \(H\), so deletion of any one must drop some high degree to at most two. A double witness has exactly two contacts on each of two assigned components. No triple witness exists. If there are \(w\) doubles, Alice's projection argument gives
  \[
  b+2p+2w\le 6h.\tag{1}
  \]
  The required packing choices and their compatibility with the added triples are proved in [MarkedTriples](MarkedTriples.md#supplying-the-assignment-and-closing-the-estimate).
* Retain one component per distinct witness. These \(m=J-w\) components each have one **owner**, their retained witness. Owners are distinct. The other \(t=h-m\) high vertices are called **free**. For one component write \(m_i=1\) if retained, \(w_i=1\) if one of the discarded \(J\)-components, and zero otherwise for each indicator. Thus \(\sum m_i=m\), \(\sum w_i=w\). This assignment is fixed for the rest of the proof.

## Local records and their projection budgets

For a component write \(b_i\) for the number of \(L_2\) sites, \(z_i\) for the number of edges to \(L_0\). A path has \(b_i+z_i=2\); a cycle has \(b_i=z_i=0\). An owned path has two \(L_2\) endpoints, since it avoids \(L_0\). Each site has at least one high neighbor. Use sets of sites
\[
 A=\{\text{sites with a free high neighbor}\},\qquad
 V=\{\text{sites adjacent to this component's owner}\}.
\]
For an unowned component \(V=\varnothing\). Let \(B=|A\cup V|\) and \(d=|A\cap V|\). A member of \(A\cap V\) must be a path endpoint. Write \(T_i\) for the number of incidences with owners of **other** components. Each owner has at most two such incidences, so \(\sum T_i\le2m\). Write \(f_2\) for the number of sites with two free neighbors. If \(U=T_i+f_2\), counting the \(s+b_i\) incidences gives
\[
 s+b_i=B+d+U.\tag{2}
\]
All \(f_2\) routes have distinct ends and private interiors, so \(\sum f_2\le2t\).

For a set of sites \(R\), let \(M(R)\) be the maximum number of disjoint consecutive triples whose outer sites are in \(R\). Their middle sites can be arbitrary. Put \(M=M(A\cup V)\). The path hitting bound and the cycle argument in [MarkedTriples](MarkedTriples.md#marked-triples) give
\[
 2B-s\le3M+2,\qquad s\le2U+2d+3M+2-2b_i.\tag{3}
\]
On a cycle with \(M=0\) the stronger bound is \(2B-s\le0\).

Let \(f\) be the maximum of the following available entries.
1. \(M(A)\).
2. If \(d=2\), \(1+M(A\setminus V)\).
3. If owned, \(M-2\).

Then
\[
 \sum f\le2t.\tag{4}
\]
The first option uses only free endpoints on four-edge paths. The second uses the four-edge route through the two dual endpoints and the owner, with triples avoiding both of those endpoints. In the third option add this owner to the projection's branch set and take all \(M\) routes. Each outer site has a neighbor in the enlarged set. Two equal ends of one path are impossible. With \(c\) third options chosen, the simultaneous length-four projection has at least \(\sum f+2c\) edges and \(t+c\) vertices. Owners used internally by option two never belong to this branch set because each owner has a unique retained component. This proves (4), also in the presence of ties.

Define \(g\) as the maximum, capped at two, of the number of internally disjoint length-eight free-to-free routes within the following list.

* Use a consecutive interval of seven sites with both ends in \(A\), adding the free contacts at both ends.
* Join two disjoint intervals via the owner. Each interval goes from a site of \(A\) to a site of \(V\) and may have zero edges. The two interval lengths must add to four. The owner edges and free contacts contribute exactly four more edges.

The two listed types may be packed together. At most one route per owner uses that owner. The interiors on different components are disjoint, and all free ends are exterior to them. Hence
\[
 \sum g\le2t.\tag{5}
\]
No mixture of lengths is lifted. Comparing (4) and (5) only uses their separate counts.

Some immediate relations will reduce the remaining work. When unowned, \(f=M\). When owned,
\[
 M\le f+2,\qquad M\le f+1+g.\tag{6}
\]
Indeed, if \(g=0\), at most one of the disjoint triples in an optimal packing can support a leg between the owner and a free vertex. Otherwise concatenate two such legs at the owner to obtain a listed length-eight route. Every other triple supports a free-to-free path. Two owner contacts at gap two are impossible because they close a four-cycle. If \(d=2\) and \(g=0\), even \(M\le f\) holds. A triple using a dual endpoint can be used as an owner-to-free leg, because its opposite endpoint cannot be in \(V\). Thus all but at most one of the triples are free-to-free and avoid the two dual endpoints, giving the improved bound by option two.

## The per-component estimate

For each component we claim
\[
 4s+26r+6b_i\ \le\
 18z_i+39l+66m_i+78w_i+9U+18f+15g.\tag{7}
\]

**Unowned.** Here \(d=0\), and (3) gives
\[
 4s+26r+6b_i\le8U+12f+8+26r-2b_i.
\]
If \(w_i=1\), the constant on the right is at most 60. If \(z_i>0\), compare it to \(18z_i+39l\). The only shortage is one unit at \(z_i=b_i=1,\ r=2\), covered by \(U+6f\ge1\), since (3) and \(s>0\) imply this inequality.

Otherwise \(r=z_i=0\). On a path it suffices that \(U+6f\ge4\). If this fails, \(f=0,\ U\le3\) and \(s\le2U-2\le4\) by (3), so \(s=3,\ U=3\), which satisfies (7). On a cycle with \(f=0\), the stronger version of (3) gives \(s\le2U\). With \(f>0\) it suffices that \(U+6f\ge8\). If this fails then \(f=1,\ U\le1,\ s\le2U+5\). Thus \(s=3\) or \(s=6\), the latter requiring \(U=1\), and (7) holds in both cases.

**Owned.** Here \(z_i=l=w_i=0\) and \(b_i\) is two for paths and zero for cycles. We have \(r=1\) or \(2\). By (3) and \(M\le f+2\),
\[
 4s+6b_i\le8U+12f+32+8d-2b_i.
\]
For \(r=1\) this gives (7) immediately when \(d\le1\), and \(d=2\) ensures \(f\ge1\) by option two, also enough. For \(r=2,\ g=2\) the displayed bound suffices as \(8d-2b_i\le12\). It remains to treat \(r=2,\ g\in\{0,1\}\). By (6), a violation of (7) would require
\[
 U+6f+3g<6+8d-2b_i\le18.
\]
Hence \(0\le U\le17,\ 0\le f\le2\). The possible orders obey
\[
 \begin{split}
 4s &> 14-6b_i+9U+18f+15g,\\
 s &\le 2U+2d+3(f+1+g-\mathbf{1}_{d=2,\ g=0})+2-2b_i.
 \end{split}\tag{8}
\]

**Finite residual check.** The standard-library [script](verify_local.py) and [receipt](verify_local.log) complete this finite exhaustion. The code uses only the following operations.

1. Loop through the finite ranges above and all \(s\equiv2\bmod3\) satisfying (8). Skip \(d=2,f=0\), and cycle orders that are powers of two. This gives 16 candidate rows, the largest with 23 sites.
2. Enumerate supports \(A\cup V\) of cardinality \(s+b_i-d-U\) as forced by (2), rejecting any whose triple packing exceeds \(f+1+g\). Choose all \(d\) dual sites among the occupied path endpoints. Assign each other occupied site independently to \(A\) or \(V\). This enumeration allows impossible configurations, so ruling out every assignment is sufficient.
3. Every owner must have at least two contacts. Two owner sites with a linear or cyclic gap of 2, 6, or 14 would close a simple cycle of length 4, 8, or 16. Reject these. Check the lower bounds on \(f\) from options one and two. Finally reject whenever the explicit intervals give more than \(g\) routes of length eight. With \(g=1\) two disjoint routes must include at least one direct interval, because two routes through the same owner are prohibited in one packing.

The packing routine greedily scans a path from its start. Earliest finish is optimal since any first triple of an optimal solution can be replaced by the earliest finishing triple. On a cycle at least one of any three successive edge cuts misses the interiors of every triple in a disjoint packing, because three consecutive covered edges would require two triples to share a site. Hence the best of the first three rotations gives the exact cyclic answer. The interval tests explicitly use disjoint site masks and allow paths of zero gap only as legs at dual sites. The replay checks 114,822 candidate supports and 677,184 color choices, with zero survivors. This proves (7).

## Summation

Use \(r=s-3k\) in (7) and sum. Equations (4) and (5), the two-edge projection, \(\sum T_i\le2m\), \(z\le3a\), and \(\sum l\le a+2k'\) give
\[
 \begin{aligned}
 30S+6b
 &\le 93a+78p+66m+78w+18m+84t\\
 &=93a+84h+78(w+p)\\
 &\le93a+318h-39b
 \end{aligned}
\]
by (1). Therefore
\[
 30n\le123a+348h-45b=123a+258h+45x.
\]
Subtracting from \(258q\) and dividing by six gives \(43q-5n\ge a+14x\) as claimed.

## Tests that matter

The following are local incidence words. They are not examples of whole counterexamples.

* At eight sites, owner positions \(1,4,5,8\) and free positions \(2,3,6,7\) have no direct free-to-free seven-site interval. Nonetheless the route through \(2,3,4,v,5,6,7\), where \(v\) is the owner, has eight edges after the two free contacts are appended. Ignoring such concatenations would lose (6).
* Capping \(g\) at **one** fails for the local inequality. On fourteen sites take \(V=\{1,5,6,9,10,13,14\}\) and \(A=\{1,4,7,8,11,12,14\}\). Here \(d=2\), \(U=2\), \(f=1\), and both \(1\) through \(7\) and \(8\) through \(14\) are direct intervals. With the erroneous one-route cap (7) would read \(120\le117\). This case arose in the finite check and necessitated the two-route allowance.

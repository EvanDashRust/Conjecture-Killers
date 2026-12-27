# The equality structure of the forest cover

**Written theorem, 27 December 2026.** In the unrestricted class of counterexamples to Erdős–Gyárfás, let a graph have minimum order \(n\), then minimum size \(e\). Then
\[
 \boxed{187n-100e\ \ge\ 21\rho+186\varepsilon+x/2,\qquad e/n\le1.87 .}
\]
Here \(\rho\) is the cycle rank on cubic vertices, \(x\) the two-edge projection slack and \(\varepsilon\) indicates the presence of a free high vertex. These inequalities do not rule out cubic counterexamples. This proof combines [ForestChains](ForestChains.md), the empty-zero refinement in [EndpointDeficit](../review/EndpointDeficit.md) and a new analysis of a tight forest hitting set. It inherits the short finite check of [EndpointExposure](../incidence/EndpointExposure.md). The additional graph arguments are analytic.

## 1. Reducing the target to a local inequality

Use the notation, witness assignments and projection choices from [ForestChains, Section 1](ForestChains.md#1-accounting). Assume there are high vertices, since otherwise \(e=3n/2,\ x=\varepsilon=0,\ \rho\le3n/2\) imply the result. Put \(q=2n-e,\ \Lambda=8q-n\).

All counts below are local to one group until the final summation. It has \(c=1+w\) whole components, \(\tau\) meeting the zero layer \(L_0\). We call these mixed, the others clean. There are \(a\) zeros, and \(X\) unmarked sites. A site is a cubic vertex with at least one high neighbor, marked if a neighbor is free or is the group owner. A site with both types of neighbor is dual. Write \(d\) for the number of dual sites capped at two. Within the sites, connected pieces are paths or cycles, the latter necessarily clean. A mixed piece has two links to zeros if internal, one if pendant. Write \(r\) for the sum of clean remainders modulo three. In the mixed components, \(P\) counts pieces of remainder one, \(O\) counts zeros with no assignment of an end, \(L=P+2O\), and \(u\) is the extra weight \(k'_i\) from those assignments, maximized as in [ZeroChains](../review/ZeroChains.md). The repeated-owner charge is \(\delta\). Keep
\[
 C=2-K-u+X+f+g-d,\quad D=1+C+2\delta-r,\quad
 \nu=M-K+X-u,\qquad 0\le\nu\le C .
\]
Here \(K\) counts base triples, \(M\) is the maximum marked packet weight and \(f,g\) are the separate four- and eight-edge projection weights. In particular, for a marked packing of weight \(m\), together with \(Z\) direct eight-edge free-to-free routes disjoint in their interiors from one another and the packets,
\[
 m-K+X-u+Z\le C. \tag{1}
\]
This is [ZeroChains, equation (3)](../review/ZeroChains.md#2-the-marked-packing-with-additional-direct-routes). When \(\nu=C\), even one such route alongside a maximum marked packing is impossible. Only projections at one common physical length are used.

With \(W_i,S_i\) from ForestChains we will prove \(W_i\le2S_i\), or equivalently
\[
 3a+4X\le34C+18+4d+10w+44\delta-26r+26u+26L+8\rho .\tag{2}
\]
If there are no mixed components, then as in [ForestChains, Section 3](ForestChains.md#3-reducing-to-three-exceptional-cases),
\[
 T=2(1-C)+2\delta-4w+X-d\le4D .
\]
Here \(2S_i-W_i=26D-4T-6w+8\rho\ge10D-6w\). For a double with \(D=0\), the same section gives \(C=0,d=2\) and either \(\delta=0,r=1,X\le2\) or \(\delta=1,r=3,X=0\). These give (2).

Suppose \(\tau>0\). As in ForestChains let \(n_c\) be the sum, over the clean pieces, of their marked packing number minus their base triple count plus their unmarked count. Write \(j=1\) if \(r=1,n_c=0\), zero otherwise, and let \(\beta=1\) if \(d=0\) or if \(d=1,j=1,\delta=0\), zero otherwise. Define the **forest deficit**
\[
 b=2c-r+u+L+3\nu-j-X\ge0. \tag{3}
\]
Its sign follows from [ForestChains, Section 2](ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions). Use also
\[
 a\le(\ell-1)\tau+(\ell+1)(C-n_c-\beta)+\ell P+(2\ell+1)O+u,\qquad
 \ell=7-2w . \tag{4}
\]
This is [EndpointDeficit, equation (6)](../review/EndpointDeficit.md#3-empty-zeros), with the stated improvement when \(\beta=1\). Its marked packing argument remains valid for the enlarged \(g\) in ForestChains. At a single owner we keep one more estimate,
\[
 a\le 8+4P+7O+3C+3\nu+2u+3d .\tag{5}
\]
In [ZeroLayer, Section 3](../ZeroLayer.md#3-a-forest-on-the-zero-layer) use the bound \(2(1+I)+2b_0+O+3g+6\) before replacing the terms involving \(O\). There \(I\le O+\nu+P\) counts internal pieces, \(b_0\le L+\nu+n_+\) counts the zeros failing its mark test, \(n_+\le\nu+u\), and \(g\le d+C-\nu\). This gives (5).

## 2. When the forest deficit is zero or one

We prove a local lemma for groups with
\[
 \tau=c,\quad \rho=u=0,\quad \nu=C,\quad b\le1 .
\]
There are no clean components here. If \(O=0\) every zero has just one assigned positive piece, which must be pendant. Indeed an internal positive piece can be reassigned to the opposite, already occupied zero to increase \(u\). Both links at the same zero would give a cycle. Thus in this case all internal pieces have remainder zero and \(I\le C\) by [ZeroLayer, equation (4)](../ZeroLayer.md#2-exposing-both-ends-of-internal-pieces). In general \(I\le O+C+P\).

The lemma consists of three conclusions.
\[
\begin{array}{ll}
 b=0,\ O=0:&a\le(\ell-1)(\tau+C);\\
 b=0,\ w=C=P=0,\ O=1:&a\le19;\\
 b=1,\ w=O=0:&a\le13+6C,\quad a\le7+6C\ \text{if }P=0 .
\end{array}\tag{6}
\]

### The hitting set and the marked runs

The cubic subgraph of the group is a forest. Hit its three-vertex paths with marked ends by a set \(Y\) of size at most \(M\) using the rooted forest construction of ForestChains. Let \(R\) be the marked sites outside \(Y\), and \(\deg_R(v)\) count neighbors in \(R\). Every vertex off \(Y\) has at most one such neighbor. The count underlying the forest bound is exact with its deficits kept:
\[
\begin{aligned}
 b={}&3(M-|Y|)+\#\{\text{unmarked sites in }L_2\}\\
 &+\sum_{v\notin Y}(1-\deg_R(v))
 +\sum_{v\in Y}\big(4-\deg_R(v)-\mathbf1_{v\text{ marked}}\deg(v)\big).
\end{aligned}\tag{7}
\]
Degrees are inside the cubic subgraph. Indeed the actual sum of degrees of marked sites equals twice their count minus the number of marked sites in \(L_2\), where \(|L_2|=a+2c\) locally. In the upper count separate the neighbors in \(R\) at each vertex and the degrees of marked vertices of \(Y\). Subtract using the site count \(3K+2a+2u-L\) and \(M=K+u-X+\nu\). Each term on the right in (7) is nonnegative.

Thus \(|Y|=M\). A site in \(Y\) must be marked and in \(L_1\), since an unmarked site or a site in \(L_2\) costs at least two. A zero in \(Y\) costs at least one, and if present has three neighbors in \(R\). Two adjacent sites of \(Y\) would cost at least one each, which is impossible.

Within each piece split the marked sites into consecutive runs. For a run with \(h\) sites in \(Y\), its \(h+1\) gaps before, between and after these sites consist of sites in \(R\). Every gap has size two, with at most one exceptional gap **in the entire group**. Indeed three consecutive \(R\) sites are forbidden. A single \(R\) in a gap has no neighbor in \(R\), costing one. An empty interior gap is impossible and an empty end gap costs one at its adjacent hit. This proves the assertion even for a run with no hits. Each ordinary run has order \(3h+2\). A run with an exceptional gap has order \(3h+1\) or \(3h\).

Every run supports \(h\) marked triples. On an ordinary run we can leave its first two or its last two sites unused. A zero outside \(Y\), except possibly one with a deficit in (7), has exactly one neighbor in \(R\). If this neighbor begins an ordinary run, request its first two sites, reading away from the zero. These form an **arm** of two marked sites. We honor all requests unless two would need the same run. This conflict requires a fully marked internal piece of order \(3h+2\). It cannot occur for \(O=0\). In the second line of (6), at most one internal piece exists, so at most one request is lost. With an exceptional run at most one request can fail for that reason. Indeed a run touching both zeros must itself be an internal piece, hence of remainder zero for \(O=0\). A run of order \(3h\) with an empty end gap starts or ends at a hit, and thus is only requested at the other end.

Use the triples from the runs. If a zero lies in \(Y\), all gaps are ordinary, and its three marked neighbors can also be left available by the same choices when \(O=0\). Use one marked triple through that zero. Thus we have a packing of weight \(|Y|=M\). Outside any excluded zero, all retained arms are pairwise disjoint and unused. At \(b=0\) every zero has such an arm, except for the one possible conflict at \(O=1\) described above. At \(b=1,O=0\) we may have to exclude at most one zero, which could itself lie in \(Y\).

### The chain lengths

Direct edges between zeros form at most \(\tau+I\) paths in these cases. At \(O=0\) each zero has an assigned pendant piece, and at \(b=0\) each has a neighbor in \(R\). Either ensures direct degree at most two. A direct path of \(\ell\) retained zeros yields an extra eight-edge route on unused vertices, exactly as in [ZeroChains, Section 3](../review/ZeroChains.md#3-constructing-simultaneous-packets-and-direct-routes). At a single owner, the pairs around the list \(b_1,b_3,b_5,b_7,s_4,b_1\), with \(s_i,b_i\) the two arm sites, have six-edge paths. They cannot all have exactly one owner contact. Two owner contacts yield an octagon, so some pair is free-to-free. At a double owner use the endpoint-disjoint pairs \((b_1,b_3),(b_2,b_4),(s_1,s_5)\). There are only two owner contacts in that whole component. The extra route is impossible by (1) and \(\nu=C\).

This gives the first line of (6). Excluding a zero increases the path count by at most one. This gives \(1+6(1+1+1)=19\) in the second line and \(13+6C\) in the third.

For the sharper third line, if \(I<C\) the same count gives \(7+6C\). Otherwise \(I=C,P=0\). In this case a zero of direct degree two has only its assigned pendant piece as a nondirect link. The entire pendant piece is marked. In fact the \(I\) internal pieces of remainder zero already exhaust \(C\) in [ZeroChains, equation (6)](../review/ZeroChains.md#3-constructing-simultaneous-packets-and-direct-routes), so their \(J\) is zero. This pendant piece is a single marked run of remainder two, necessarily ordinary. Its first two sites are therefore available. Such a zero also cannot belong to \(Y\), as a hit zero has three marked neighbors. Thus any excluded zero has direct degree at most one, and its exclusion does not increase path count. This proves (6).

## 3. Mixed singles

Set \(v=C-\nu\ge0\). Substituting (3) and the two bounds (4) and (5) into (2), the right side of (2) minus its left side is at least each of
\[
\begin{aligned}
 &-8+4d-2C+12v+P-O+19u+8\rho+4b+24\beta,\\
 &-14-5d+4C+21v+10P+23O+16u+8\rho+4b .
\end{aligned}\tag{8}
\]
Suppose (2) fails. Twice the first bound plus the second is then negative. This forces \(u=v=0,\ d\ge1,\ O\le1\). If \(2\rho+b\ge2\) this combination forces \(d=1,P=O=0\), and then the first bound forces \(C\ge3\), the second \(C\le2\). So \(\rho=0,b\le1\). If \(O=1\), negativity of the second bound requires \(d=2,C=P=b=0\). Now (6) gives \(a\le19\), while \(X=4\), proving (2).

Thus \(O=0\). After substitution of (3) the required inequality becomes
\[
 3a\le22C+10+4d+22P+4b .
\]
If \(b=1\), use the third line of (6). It suffices for \(P\ge1\), and for \(P=0,C\ge1\). At \(P=C=0\) use \(a\le6\) from (4). If \(b=0\), use \(a\le6+6C\) from (6). This suffices unless \(d=1,C=P=0\), when \(X=2\) and it remains to show \(a\le4\).

Use [ForestChains, Section 5](ForestChains.md#5-endpoints-on-a-chain-without-losses). Each of the zeros on a single direct path has a regular arm with unused marked heads \(s_i,b_i\). At each end there is an additional pendant piece of remainder zero whose first site is unmarked. Its first three sites can be left unused, including the marked third site \(v_i\). The retained packing has weight \(K-X\). In a path of six zeros the cyclic list \(v_1,b_2,b_4,b_6,s_3,v_1\) has six-edge paths for consecutive pairs. In a path of five use \(v_1,b_2,b_4,v_5,s_3,v_1\). The path lengths follow by adding the two depths and the distance along the zeros. As in Section 2, each odd list gives a forbidden octagon or a direct free-to-free route contradicting (1). This proves (2) for mixed singles.

## 4. Doubles with mixed components

Now (3) and (4) give the following lower bound on the right side of (2) minus the left:
\[
 4C+12-12\tau+4d+44\delta-22r+7P+11O+19u+8\rho
       +4b+12v+18n_c+18\beta+4j .\tag{9}
\]

### Two mixed components

Here \(r=0\). If (9) is negative then \(d\ge1,\ \delta=O=u=\rho=v=0\), and \(4C+7P+4b<12-4d\). Consequently \(C+P+b\le1\). When \(C=1\) or \(P=1\), the first line of (6) gives \(a\le4(2+C)\), sufficient for (2).

If \(C=P=0\), we have \(X=4-b\in\{3,4\}\). Again use ForestChains Section 5. Each mixed component has at most two unmarked sites and at most four zeros. A component with both extra pendant pieces beginning at an unmarked site has at most two zeros by the endpoint pairs proved there. Therefore \(a\le4\) when \(X=4\), and \(a\le6\) when \(X=3\). These give (2).

### One mixed component

In this case (9) suffices unless \(r=1,\delta=0\), since otherwise \(r\le2\delta\). If \(n_c\ge1\), then \(4d+18n_c+18\beta\ge22\). If \(n_c=0\) then \(j=1\), and at \(d\le1\) also \(\beta=1\). Thus only \(n_c=0,d=2\) needs attention. Then both contacts on the clean path are its dual ends. Both contacts on the mixed component are in \(L_1\). A failure of (2) requires
\[
 4C+7P+11O+19u+8\rho+4b+12v<10.
\]
In particular \(O=u=v=0\). If \(C+P>0\), then \(\rho=0\) and the possibilities are \(C=1,2\) with \(P=0\), or \(C=0,P=1\).

Use [ForestChains, Section 4](ForestChains.md#4-the-mixed-and-clean-pair) with the same packing and \(O=u=0\). Allow the possible remainder-one pendant piece. It contributes at most three in the length-three chain count, as in ZeroChains equation (7). Indeed deleting a zero of this type costs at most \(1+2(2-1)=3\), and the piece uses its original assignment and a base packing avoiding the assigned end. All positive pieces are pendant by maximality. With \(b_*\) counting the regular second sites without free contacts, we have
\[
 a\le2+4C+3P+2b_*,\qquad 2b_*\le2+C,\qquad b_*\le2 .
\]
For clarity, the first estimate follows from \(p+I_0+J\le C\) and \(a\le3p+2+4I_0+3P+3J+2b_*\), with \(p\) the number of disjoint three-zero routes as in that proof. For the second estimate, the \(b_*\) sites give disjoint possible legs on their regular arms. Together with the clean leg these give \(g\ge b_*\). In the marked packing at most \(2-b_*\) owner contacts need be dropped to use only free ends, giving \(g\le2-b_*+C\). Thus \(a\le8,14,7\) in the three cases respectively. Each suffices in
\[
 3a+4X\le34C+10+26P+8\rho ,
 \qquad X\le 2+P+3C .
\]

### The last pair

We have \(C=P=O=u=0,\ X\le2,\ a\le4\). If \(\rho>0\), no internal pieces or unmarked assigned arms remain by ZeroChains equation (6). All mixed zeros have just one assigned regular pendant arm. The zeros are directly connected, of maximum direct degree two. Positive rank means they form a cycle, leaving no spare links for other pieces, so \(X=0\). This suffices. Assume \(\rho=0\) from now on.

The target is \(3a+4X\le10\). ForestChains Section 5 already rules out \(a\ge3,X\ge1\) and \(a=2,X=2\). At \(a=4,X=0\) the endpoint pairs \((b_1,b_3),(b_2,b_4)\) would each require an owner contact, contradicting \(2b_*\le2+C=2\). Only \(a=1,X=2\) remains.

There is a single zero, a regular arm with first two sites \(s,b_1\), and two other pendant pieces whose orders are multiples of three, each with just the first site unmarked. Use again the packing leaving their first triples unused. It has weight \(K-X\), and the omitted third sites are at distance six through the zero. Thus one must contact the owner and both cannot. Index its piece outwards by \(1,2,3,\ldots\), with site 3 the indicated owner contact. This site is in \(L_1\), so the piece has order at least six. Sites 3 through 5 give a leg. The clean path has a leg, so \(g\ge1\). Only one more owner contact is available on the mixed component, hence \(f\ge K-X-1\). Since \(f+g=K-X\), we have \(g=1\) and that other contact has to occur as an outer site of a retained triple.

This triple must intersect sites 3 through 5. Otherwise its leg, that from 3 through 5 and the clean leg would give a three-terminal label of weight two. Thus it is the triple 4 through 6, with the remaining mixed contact at 4 or 6. If it is at 6, the piece has order at least nine since the contact is in \(L_1\). Use the leg on sites 6 through 8 together with the clean leg, and separately the direct eight-edge route with free contacts at site 4 and \(b_1\). These labels have disjoint interiors, impossible.

Suppose the contact is at site 4. The clean path has order \(1\bmod3\), at least four. Order seven would produce an octagon with the owner. At order at least ten its first seven sites provide a direct route between free contacts, disjoint from a route via the leg on its final three sites and the mixed leg. Again \(g\ge2\). Thus the clean path is \(t_1,t_2,t_3,t_4\).

The free contacts at site 5, at \(s\) and at \(t_1\) now supply a three-terminal label of weight two. Each path **between the sites** has six edges.
* Site 5 to \(s\) goes inward along its piece and through the zero.
* \(s\) to \(t_1\) goes through the zero, sites \(1,2,3\), then the owner.
* Site 5 to \(t_1\) goes through site 4, the owner and \(t_4,t_3,t_2\).

The added free-contact edges give eight edges. Coinciding free contacts would yield a forbidden octagon. These three routes can overlap within the one label. This contradicts \(g=1\) and finishes (2).

## 5. Summation and scope

From [ForestChains, equation (1)](ForestChains.md#1-accounting), subtract its first identity from twice its second and use \(W_i\le2S_i\). This gives
\[
 2(187n-100e)=26\Lambda-8q
 \ge x+42\rho+44E+30U+34F+34B
 \ge x+42\rho+372\varepsilon .
\]
This proves the result at unrestricted order and edge minima. The owner is always the original high vertex assigned to its group. No change in the minimum being compared is needed.

The [Lean certificate](CoverEquality.lean) checks the arithmetic given the local graph inequalities. The equality structure and the individual labels are written proofs.

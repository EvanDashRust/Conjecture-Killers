# Two obstructions to a half-degree rank proof

31 December 2026 UTC. This tests an edge-dependent extension of [the rounded rank polynomial](dyadic_slack_rank.md). Positive monomial residues fail already on thirteen sites with four bivalents. A longer variant obstructs arbitrary binary **edge power series** at the exact deletion ranks. Neither graph refutes Erdős–Gyárfás.

## 1. Why this particular certificate would suffice

Write \(u=1+t\). Choose any \(f_e\in1+u\mathbb F_2[[u]]\) on each edge. Write \(r=r(G)\) for cycle rank and \(\lambda(C)=r(G)-r(G-E(C))\). Ask for each actual simple cycle C of length j for a polynomial \(P_C(t)\) over the binary field with
\[
 \deg P_C\le\lfloor j/2\rfloor,\qquad P_C(0)=0,\qquad
             P_C(t)\equiv\prod_{e\in C}f_e\bmod u^{\lambda(C)}.     \tag{1}
\]
In particular \(P_C(1)=1\). The coefficients can depend on the individual cycle.

If such data exist then \(2r\le\sum_v\lfloor d(v)/2\rfloor\). Indeed the sum over edge-disjoint cycle families of products of the \(P_C\)'s has constant coefficient one in t and degree at most half this last sum. It vanishes to order at least r at \(t=1\) by [the deletion identity](dyadic_slack_rank.md#2-the-deletion-identity). The proof there uses only \(f_e-1\in u\mathbb F_2[[u]]\) for its edge expansion, and exact multiplicativity over every cycle decomposition of a fixed support. Thus a universal certificate for dyadic-free graphs would settle the conjecture, even through one bivalent. In particular it would suffice to find integral weights \(w_e\) with the positive residue of \(\sum_{e\in C}w_e\) modulo the next power of two at least \(\lambda(C)\) never exceeding \(j/2\). Take \(f_e=t^{w_e}\) and \(P_C\) the corresponding positive monomial.

## 2. A finite graph

Take a triangle oab. At each \(a'=a,b\) install a disjoint fresh set of five sites p,q,h,k,r, with edges
\[
               op,\ oq,\ pq,\ ph,\ hr,\ qk,\ kr,\ ra'.
\]
Only o and the respective \(a'\) are old. Then o has degree six, each h and k is bivalent, and every other vertex is cubic. There are 13 vertices, 19 edges and rank seven. The outer alternative paths from o to \(a'\) have lengths 4,4,5,5, distinguished by using pq or not. Each of the two outer networks has internal cycles of lengths 3,5,6. The remaining cycles use two routes between o and a fixed triangle neighbor or traverse the central triangle using a choice of direct edge or detour on each side. Thus the complete cycle lengths are \(3,5,6,7,9,10,11\).

The [elementary check](check_edge_half.py) gives the following ranks by deleting the edges of each indicated circuit. For a single outer network write \(x,y,z,w\) in that order for the two short alternatives and the two long alternatives. Here x starts at p, y at q, z starts at p and crosses to q, and w starts at q and crosses to p. The other route through the middle is the two-edge path through the third vertex of oab.

| cycle | length | \(\lambda\) |
|---|---:|---:|
| any triangle | 3 | 3 |
| lower outer cycle ph r k q p | 5 | 3 |
| outer perimeter op h r k q o | 6 | 3 |
| one short or long alternative with the direct edge | 5 or 6 | 4 |
| one short or long alternative with the two-edge route | 6 or 7 | 5 |
| two outer alternatives and ab | 9, 10 or 11 | 7 |

Also use the graph obtained by adding one path of length 13 between the two sites named h, one in each network, with twelve new internal sites. The original h sites are at distance four and every simple path in the old graph has length at most twelve, so the new cycles all have lengths in \([17,25]\). The graph is still dyadic-free. The rank of projection onto every old cycle weakly increases because the old cycle space embeds. For either perimeter the rank increases from three to four, since the h site is isolated on deleting those perimeter edges and the new path joins it to a different component.

We will exclude the following two proposals.

1. On the original graph, the positive residue test at the end of §1. This uses a single positive monomial per cycle of degree at most half its length and precision at least \(\lambda(C)\).
2. On the enlarged graph, (1) in full. The proof on the old edges uses only the increase of the two perimeter ranks.

## 3. The local eight-element group

Work first modulo \(u^4\), where every unit has unique form
\[
         t^\alpha (1+u^3)^\beta,\qquad
                 (\alpha,\beta)\in\mathbb Z/4\times\mathbb Z/2 .
\]
This follows by listing the eight distinct products, or by first reducing modulo \(u^3\), where t has order four. Add these coordinates when multiplying factors. Use capital letters for the coordinates of a path or edge product. The central triangle has coordinates \(T=(1,b)\) since (1) prescribes t modulo \(u^3\). Write A for the direct edge \(oa'\), and \(a_0\) for its first coordinate modulo two.

Let X,Y,Z,W denote the products on the cycles consisting of the respective alternative x,y,z,w and the two-edge route. Precision modulo \(u^5\) on those cycles requires each of X,Y,Z,W to be in
\[
                       J=\{(1,0),(2,0),(3,0),(0,1)\}.
\]
Indeed the only polynomials of degree at most three vanishing at zero and equal to one at one are \(t,t^2,t^3,t+t^2+t^3\), the last equal to \(1+u^3\). The same list is necessary already at precision four. Write \(\alpha(X),\beta(X)\) for coordinates, and similarly for other letters. We record all the local restrictions needed.

1. Put \(I=(2a_0-1,b)=2A-T\). Then \(X+I,Y+I\) are in the **first two** entries of J, while \(Z+I,W+I\) are in J. These are the direct-edge closures.
2. Both \(\alpha(Z-Y)\) and \(\alpha(W-X)\) are odd. Each difference gives the outer triangle product minus twice a single edge. Also
\[
               Z+W-X-Y=2\,\mathrm{coord}(pq).
\]
Thus \(\beta(Z+W-X-Y)=0\). Put \(D=\alpha(Z+W-X-Y)\) modulo four.
3. The outer perimeter product must have coordinates
\[
          U=X+Y+2A-2T-2\,\mathrm{coord}(ra')\in J.
\]
On the enlarged graph membership in J follows from the precision four. On the original graph the positive monomial representative has degree one, two or three and is congruent to the product modulo \(u^4\) since the residue modulus at rank three is four. In particular \(\beta(U)=\beta(X+Y)\). The lower outer cycle is obtained by removing the two edges to o and adding pq. Its first coordinate is \(\alpha(U)-1+D\bmod4\), and must be 1 or 2 by (1) modulo \(u^3\).

The last term in U cannot be dropped: both alternative paths use the terminal connector \(ra'\). If its first coordinate is odd it changes \(\alpha(U)\) by two.

These conditions force \(a_0=b=0\) and \(\{X,Y\}=\{(2,0),(3,0)\}\). Here is a short elimination.

* When \(b=0\), X and Y have second coordinate zero. If \(a_0=0\) their first coordinates are 2 or 3, and if \(a_0=1\) they must both be 1. Z and W have second coordinate zero as well, since adding the odd first coordinate of I to \((0,1)\) would leave J. Their first coordinates are in \(\{2,3\}\) for \(a_0=0\), or \(\{1,2\}\) otherwise.
* When \(b=1\), the direct short closures require \(X=Y=(0,1)\) and \(a_0=1\). Then the odd first coordinates of Z and W and the direct long closures force \(Z=W=(3,0)\).
* In every case with \(X=Y\), the opposite parities imply \(Z=W\) and \(D=2\). Now U has even first coordinate and second coordinate zero, so \(U=(2,0)\). The lower outer cycle would have first coordinate three, impossible.

## 4. Closing through both outer networks

Go to precision modulo \(u^5\). Since \(b=0\), the central triangle product is \(t+\epsilon u^4\) for a single bit \(\epsilon\). On **each** side the two short alternatives closed via the two-edge route have products \(t^2,t^3\) in some order, exactly modulo \(u^5\), because their polynomials have degree at most three.

Use the two short alternatives of type \(t^2\), one on each side, and close via ab. The product on this nine-cycle is the product of their two closures **divided by** the central triangle, hence \(t^3+\epsilon u^4\bmod u^5\). Its unique degree-at-most-four representative must vanish at \(t=0\), giving \(\epsilon=0\). Using both alternatives of type \(t^3\) gives \(t^5+\epsilon u^4\). But \(t^5=(1+u)^5\equiv1+u+u^4\bmod u^5\). This time evaluation of the degree-at-most-four representative at \(t=0\) gives \(\epsilon=1\), a contradiction.

This proves both exclusions. The rank and degree sum of each graph satisfy \(2r\le\sum_v\lfloor d(v)/2\rfloor\). The distinction is necessary. The original thirteen-site graph **does** pass (1) at the residual ranks. Give weight one to ab, to each pq, and to each \(ra'\). Give weight zero elsewhere and take \(f_e=t^{w_e}\). On the two perimeters use the polynomial \(1+u^3\), which is congruent to one modulo \(u^3\) and vanishes at \(t=0\). On every other cycle use the monomial with exponent the actual weight sum. The lengths and weights are checked directly in the [script](check_edge_half.py).

The [receipt](check_edge_half.txt) verifies the rank table, finite group calculation and final polynomial reductions. The argument does not exclude nonbinary coefficients, budgets pooled over different cycles, or other comparisons at an actual minimum.

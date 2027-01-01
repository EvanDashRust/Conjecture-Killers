# Pass 730 — all mixed inactive receivers and recursive cross-anchor covers

1 January 2027 UTC. **Erdős #64 remains OPEN.** We extend the service analysis from mixed pairs having cubic active neighbors to **all** ordinary mixed isolated pairs, including those whose active mate has only high P-neighbors. A maximal matching of actual triples now charges the same matched high-P excess against both this new cross-anchor bank and the previously counted mixed high-only recipients. Separately, triangle cross edges and the W2-to-G0 interface admit smaller-label recursive cover projections. The resulting bounds are
$$
\boxed{\begin{split}
 e_H(U)&\ge {18731\over14232}|U|-127|\partial U|,\\
 e_H(U)&\ge {37\over28}|U|-\tfrac{11}{16}(X-y)-167|\partial U|.
\end{split}}
$$
The first threshold is approximately 1.316119; the second is 1.321429 for an internally cubic-or-lower region. These improve the previous general and low-excess density thresholds. They are genuine conditional neighborhood-increment bounds, not yet unrestricted all-radius expansion.

## 1. Retained actual objects

Use the same true order-minimum and secondary edge-minimum hypotheses as [Pass 729](Pass-729.md). For a nonempty proper induced U, put u=|U| and b=|B|, where B is its actual external vertex boundary. All P,T,Y, residual P0 and ordinary service paths are as in Passes 720–729. We retain \(a=t_0,\ y=|Y|,\ p=|P|,\ m=m_3,\ X=\sum_Y(d_U-2),\ s=\sum_P(d_U-3),\ \eta=2e(P_0)\), and
$$
 X-y-s=E_G+E_R+E_W,\quad E_G\ge E_I\ge E_J,\quad D\le6b,
 \quad e_H(U)=u+(X-D)/2 .
$$
The actual receiver sets \(G_0,Z_0,I,J,W_2,N,W,R\), their orders \(g,z,i,j,w_2,n,w,r\), and the incidence counts \(c=e(P,Y'), c_R=e(P,R), f_W=e(I,W), f_R=e(I,R)\) have their former meanings; \(r=y-p-g-w\). Write k for R receivers having an actual P-neighbor.

In this pass, \(I^*\) is the set of **all** mixed inactive recipients: an ordinary good isolated T anchor has one inactive G0 recipient z and another active G0 recipient h with at least one actual P-neighbor, not necessarily cubic. Let \(J^*\subseteq I^*\) be those with the direct z-h triangle edge. Write \(i^*,j^*,E_{I^*}\) for their order and actual excess, and \(f_W^*=e(I^*,W), f_R^*=e(I^*,R)\). The former I is precisely the subset whose active mate has a cubic-in-U P-neighbor, so \(H_m=i^*-i\) counts mixed high-only active recipients, and \(z\ge i^*,\ E_G\ge E_{I^*}\). The actual P matched endpoint set A, its excess \(s_A\), and the both-active count F remain as in Pass 727. We use \(s_A-F\ge-6b\) and \(i^*-g+z+2F\ge-28b\).

## 2. Triangular cross-anchor contacts admit a recursive cover

Let us first refine only the original I incidence, without involving \(I^*\). Two distinct J sites on an actual edge are on different mixed isolated anchors. Choose at one end its true length-four service, using the direct triangle edge to its active mate h, h's chosen cubic P-neighbor, and that neighbor's own length-two paired service. At the other end choose its genuine triangle length-three service. With the actual edge between the J sites we get a physical path of length eight.

Choose a maximal matching of M actual J-J edges, one candidate per matched edge. Distinct J sites have distinct triangles, so their G0 and isolated T interiors are private. The length-four service uses a cubic P start, which can occur in at most two candidates: every P start spends one edge on its own paired T site, and the active mates h of distinct selected J sites are distinct. Own paired T services at distinct P starts are disjoint even when the starts are mates. Thus conflict degree at most one, and an independent half projects onto B. We have \(M\le4b\).

Let S⊂J be the actual matching endpoint cover, \(|S|\le8b\). For every J neighbor t of S outside S, choose one edge from a label in S to t and append t's genuine triangle length-three service. This is a power-four route from S to B. Distinct outside J neighbors use distinct triangles; the active mate and ordinary isolated T never lie in S (which consists of inactive J sites). The open interiors are private. Hence at most \(2(|S|+b)\le18b\) outside J neighbors exist. The graph on S and these neighbors is proper and 2-degenerate, containing every J-J edge. Therefore
$$
                              \boxed{e(J)\le52b.}               \tag{1}
$$
This is independent of their high excess; the second equal-power projection has removed the possible high-degree concentration at the matching cover.

Every I site consumes one mandatory isolated T incidence. Hence the I-I edges not wholly inside J can be paid at the nontriangle endpoint, at most \(2(i-j)+E_I-E_J\). Combine with (1):
$$
                       e(I)\le52b+2(i-j)+E_I-E_J.
$$
The actual unordered cross-anchor I-to-G0 edge count of Pass 724 is at most \(28b+E_G\). All I-I edges are between distinct isolated anchors (I has exactly one inactive site per mixed anchor), so counting cross-anchor incidences *at I* counts those edges a second time and all other edges once. Thus the total is at most \(80b+E_G+2(i-j)+E_I-E_J\). Each I requires two edges beyond its ordinary isolated T edge; the only same-anchor mate edge is at J, and other low/T losses cost at most 35b. Therefore
$$
                2i\le j+115b+E_G+2(i-j)+E_I-E_J+f_W+f_R .
$$
The I population cancels:
$$
                     \boxed{f_W+f_R+E_G+E_I-E_J-j\ge-115b.}    \tag{T}
$$
This targets the genuinely triangular inactive branch rather than charging the same high J excess at both ends of every possible new connection.

## 3. All mixed inactive anchors share the matched excess budget

Now allow every site of \(I^*\), and choose one actual P-neighbor \(q(z)\) of its active mate h(z). If there is a cubic P-neighbor, choose a cubic one; otherwise the start is high P and z belongs to \(I^*\setminus I\).

Every z∈\(I^*\) has a genuine five-edge service \(z,T_z,h(z),q(z),T_q,B\), even if q(z) has very high degree. For each actual edge joining \(I^*\) to G0 on distinct isolated anchors, choose an orientation with the first end z∈\(I^*\), and use its length-five service and the other G0 endpoint's own length-two service, with the actual joining edge. The total is eight. If both endpoints belong to \(I^*\), choose either orientation once per actual edge.

Choose a maximal matching of triples of actual labels: the two distinct isolated T anchors and the P start q(z). The two anchor labels lie in one shared label universe. Matched triples give private length-eight open interiors because the anchor labels are all distinct, each active or inactive mate is unique to its anchor, and the P starts have distinct own paired T sites even if some starts are service mates. Thus \(M\le2b\).

Let Q be the actual set of q labels in the matching, \(s_Q\) their true degree excess \(\sum_Q(d_U-3)\). The candidate-incidence budget of the matched labels is:
* each isolated anchor has at most two G0 recipients, with at most two plus their excess actual incidences beyond that recipient's own isolated service edge; across the 2M matched anchors this contributes at most \(8M+E_G\);
* each chosen P label q has at most \(2+(d_U(q)-3)\) active mate neighbors assigned to it. Each corresponding mixed inactive z has at most two plus its own excess cross edges. The assigned inactive sets of different q are disjoint, so this contributes at most \(4M+2s_Q+E_{I^*}\).

By maximality every candidate edge meets a matched label, and the M selected candidates are counted three times. Subtract 2M. The unordered cross-anchor edge count is at most
$$
                            10M+E_G+E_{I^*}+2s_Q.              \tag{2}
$$

Crucially we do not bound \(s_Q\) by all s and then independently pay for the old high-only mixed sites. Let \(H_m=i^*-i\). Each such inactive site's chosen active-mate neighbor is an actual high P vertex. Those assigned to Q require distinct active adjacency edges from the high vertices of Q and cost at most \(2M+s_Q\); those outside Q cost at most \(3(s-s_Q)\), since a high P vertex with mandatory paired T edge has degree beyond that edge at most three times its excess. Hence
$$
             H_m\le2M+3s-2s_Q,\qquad 2s_Q\le2M+3s-H_m.
$$
Substitute in (2):
$$
 \boxed{\#\{\text{actual cross-anchor }I^*\text{-to-G0 edges}\}
                                \le24b+E_G+E_{I^*}+3s-H_m.}   \tag{3}
$$
The gain comes from the same high-P adjacency pool having to serve the mixed high-only recipients. A few enormous P degrees cannot pay for both this matching cover and a separate unlimited population of mixed high-only sites.

Count actual remaining induced-U incidences at \(I^*\). Each site has at least two beyond its mandatory T edge, none to P; same-anchor mate edges cost \(j^*\), and the exceptional low/T budget is at most 35b as previously. Cross-anchor edges counted twice cost at most twice (3); all others go into N. Thus
$$
          2i^*\le j^*+83b+2E_G+2E_{I^*}
                                 +6s-2(i^*-i)+f_W^*+f_R^*,
$$
or
$$
             \boxed{j^*+2E_G+2E_{I^*}+6s-4i^*+2i+
                                          f_W^*+f_R^*\ge-83b.} \tag{M}
$$
This is a genuinely enlarged physical service class. The preceding originally cubic-mate-restricted I bank is retained too; we do not identify I with \(I^*\) or count all their edges twice.

The simple W receiver degree bound extends to \(f_W^*\le2w+E_W\). Moreover the active-mate triangle/W2 incompatibility of Pass 725 (9) still holds for \(J^*\): if its active mate is a W2 receiver, it has an eligible cubic P neighbor, and the true triangle length-three service plus the edge and the eligible four-edge service again makes length eight. The active mates are distinct G0 sites outside Z0, so
$$
                         g-z-w_2+w-j^*\ge-16b.                \tag{4}
$$

## 4. Refine the served-to-isolated receiver edge budget

Recall Pass 728's actual W2-to-\(G_0\setminus W_2\) maximal edge matching. Its routes use the W2 length-five service, the cross edge, and the isolated recipient length-two service. The conflict thinning proved M≤8b. Denote the matched G0 and W2 receiver sets by S_G,S_W, each of order at most 8b. Their union covers every actual edge in the interface.

For each W2 receiver adjacent to S_G, choose one actual S_G label and append the receiver's length-three service via its own eligible P endpoint and own paired T site. These are genuine length-four paths from S_G to B. All chosen W2 receivers have distinct eligible starts and own T sites, disjoint from the G0 labels (which lie outside W2). Hence the W2 neighbor set has order at most \(2(|S_G|+b)\le18b\). The proper induced graph on S_G and its W2 neighbors is 2-degenerate, so these edges cost at most 52b.

Every remaining cross-interface edge touches S_W, whose actual adjacency budget beyond the mandatory P edge is at most \(2|S_W|+E_{W_2}\). Consequently
$$
                         e(W_2,G_0\setminus W_2)
                                      \le68b+E_{W_2}.          \tag{5}
$$
Compared with Pass 728's \(24b+E_G+E_W\) this has a larger absolute boundary coefficient but retains the actual excess on W2 alone, instead of paying it also at every isolated-service recipient.

Insert (5) into Pass 729's W2 actual degree sum:
* P contact cap at W2 is \(w_2+76b+E_{W_2}+3s-2s_A-(i^*-i)\) (matched high-P budget and the distinct high-only recipients outside W2);
* non-Y incidence is at most \(w_2-w+62b\);
* internal W2 edge incidence is at most 440b, by Pass 729 (4);
* (5) pays the other G0 receiver incidences.

Subtracting these disjoint categories from \(3w_2+E_{W_2}\) gives
$$
              e(W_2,R)\ge w_2+w-3s+2s_A+(i^*-i)-646b-E_{W_2}.
$$
The actual set \(W_2\) is disjoint from \(I^*\) (inactive sites have no P neighbor). Hence \(E_{W_2}\le E_G+E_W-E_{I^*}\). Likewise it is disjoint from I. At R, both the P incidence and the relevant I or \(I^*\) incidence must be paid from the actual degree sum. This yields two simultaneous constraints, using I and the larger \(I^*\) respectively:
$$
\boxed{\begin{split}
3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+E_G-E_I+E_R+E_W-c_R-f_R
                                                       &\ge-646b,\\
3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+E_G-E_{I^*}+E_R+E_W-c_R-f_R^*
                                                       &\ge-646b .
\end{split}}                                                     \tag{Q,Q^*}
$$
The two constraints use the same receiver network; we retain them as distinct inequalities rather than adding their degree budgets as if the populations were disjoint.

## 5. Two exact certificates

The following table gives the exact complete ledger for the new bounds. All unproved-in-this-pass rows are retained original inequalities of Passes 725–729. In particular the alternating I-to-R estimate is the pre-collapse inequality of Pass 726, the matched P occupation and both new pentagon arm/receiver capacity estimates are from Pass 729, and the I incidence original budget is from Pass 725. The new rows are (T), (M), (Q), and (Q*). The simple \(f_W^*\le2w+E_W\) is the true W degree budget beyond its mandatory P contact. Every listed multiplier is nonnegative; zero means the row is not used in that certificate. We use the excess-sensitive column without assuming \(X=y\).

| Left side | Lower bound | General | Excess-sensitive |
|---|---:|---:|---:|
| \(X-y-s-E_G-E_R-E_W\) | 0 | 31404 | 345 |
| \(E_G-E_I\) | 0 | 5010 | 54 |
| \(E_I-E_J\) | 0 | 2226 | 36 |
| \(p+y+a\) | \(u-47b\) | 26994 | 108 |
| \(g-2a\) | \(-29b\) | 13497 | 12 |
| \(3\eta-4m\) | 0 | 942 | 3 |
| \(c-2p-s+\eta\) | \(-339b\) | 5646 | 24 |
| \(3w_2-3\eta+2m+3X-3y\) | \(-375b\) | 2824 | 11 |
| \(3w-2m+3X-3y+6E_G\) | \(-351b\) | 940 | 7 |
| \(y-p-g-w-k\) | 0 | 2376 | 0 |
| \(c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s-2s_A\) | \(-90b\) | 5646 | 24 |
| \(y-p-g-w-k-j+2s+2E_G+2E_I+2E_J+2E_R+E_W\) | \(-137b\) | 48 | 12 |
| \(i-j+y-p-g-w+E_I+E_J+2E_R-f_R\) | \(-28b\) | 3612 | 12 |
| \(j+2E_G+f_R+f_W-2i\) | \(-91b\) | 5142 | 24 |
| \(z-i^*\) | 0 | 2205 | 0 |
| \(E_G-E_{I^*}\) | 0 | 210 | 0 |
| \(i^*-g+z+2F\) | \(-28b\) | 9297 | 0 |
| \(s_A-F\) | \(-6b\) | 23796 | 102 |
| \(2w+E_W-f_W^*\) | 0 | 210 | 0 |
| \(g-z-w_2+w-j^*\) | \(-16b\) | 210 | 0 |
| \(3y-3p-3g-3w+4k+18s-12s_A-6F-6(i^*-i)+5E_R-5c_R-f_R\) | \(-1142b\) | 606 | 3 |
| \(E_W-f_W\) | \(-68b\) | 22884 | 282 |
| \(f_W+f_R+E_G+E_I-E_J-j\) | \(-115b\) | 1482 | 0 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+E_G-E_I+E_R+E_W-c_R-f_R\) | \(-646b\) | 2406 | 0 |
| \(j^*+2E_G+2E_{I^*}+6s-4i^*+2i+f_W^*+f_R^*\) | \(-83b\) | 210 | 0 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+E_G-E_{I^*}+E_R+E_W-c_R-f_R^*\) | \(-646b\) | 210 | 0 |
| \(z-a+s\) | \(-34b\) | 0 | 12 |
| \(i-2a+z+5s\) | \(-70b\) | 0 | 36 |
| \(i^*-i\) | 0 | 0 | 27 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+3E_G-2E_I+E_R+3E_W-c_R-f_R\) | \(-270b\) | 0 | 9 |

Adding the first column gives exactly
$$
     42696X-3576w-16260f_W-12792E_R-8838F
                                        \ge26994u-10579251b.
$$
All four subtracted quantities are nonnegative actual populations or incidence charges. In particular \(42696X\ge26994u-10579251b\). Hence \(e_H(U)\ge(18731/14232)u-127b\).

Adding the second column without any degree assumption gives
$$
 168X+231(X-y)-4m-258f_W-126E_G-249E_R-120F
                                               \ge108u-55038b .
$$
Discard its nonpositive terms:
$$
                     X\ge (9/14)u-(11/8)(X-y)-(55038/168)b .
$$
The same exact degree identity now gives
$$
                           e_H(U)\ge(37/28)u-(11/16)(X-y)-167b .
$$
In particular, if H[U] has maximum degree at most three, then \(X=y\) exactly. For either appropriate density threshold, a fixed positive margin from the threshold implies a fixed positive increment in \(|N_H[U]|\) relative to u; at a proper actual root ball this is its next sphere. As in earlier passes, these are not upper bounds on the density of arbitrary balls, so they cannot alone prove all-root geometric expansion.

The new matching mechanism counts high-only mixed sites and repeated high P labels using their *common real adjacency budget*. It also explicitly retains both mixed classes and excess distributions, rather than silently treating high-only recipients as if they possessed cubic neighbors. This is important if the eventual proof must handle arbitrarily large ambient maximum degree.

[Deterministic controls](check_pass_730.js), [receipt](check_pass_730.txt) check actual length-eight mixed and triangle routes, the shared matched-excess budget, recursive projection covers, and both exact integer coefficient cancellations. These are synthetic controls, not a graph census or an independently machine-checked Lean proof. The ordinary radius floor at least six, five p5 configurations and unrestricted order/circumference ceiling remain unchanged.

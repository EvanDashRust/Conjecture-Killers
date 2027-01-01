# Pass 731 — private free-receiver injection and an explicit short-odd-cycle bill

1 January 2027 UTC. **Erdős #64 remains OPEN.** We obtain a new physical obstruction to compression at occupied receivers, and use the exact joint ledger to extract an explicit penalty for actual disjoint triangles and pentagons. Let \(T_3(U)\) and \(T_5(U)\) be the maximum numbers of pairwise vertex-disjoint actual triangles and pentagons in the induced region U (the two packings need not be disjoint from one another). In the same true minimum setting as [Pass 730](Pass-730.md), the new bounds are
$$
\boxed{\begin{split}
 e_H(U)&\ge {1423\over1072}u
             -{228\over6432}T_3(U)-{1266\over6432}T_5(U)-104b,\\
 e_H(U)&\ge {53\over40}u
             -{133\over120}(X-y)-206b ,
\end{split}}
$$
where u=|U|, b is its external vertex boundary, and \(X-y\) is its internal degree excess above three, as before. The first bound proves fixed one-step expansion below approximately 1.327425 when U contains neither triangles nor pentagons, *without* a maximum-degree assumption, and explicitly quantifies how much short odd-cycle material a low-growth region of smaller density must contain. The second gives threshold 1.325 for an induced maximum-degree-three region, improving the previous 37/28. Neither establishes unrestricted growth in arbitrary dense balls.

## 1. Retained actual objects

H is a true order minimum, edge-minimized secondarily, in the full or one-defect class; all U are nonempty and proper induced actual vertex sets. Use the notation of Passes 728–730, with a=t0, y=|Y|, p=|P|, m=m3, \(\eta=2e(P_0)\), \(X=\sum_Y(d_U-2)\), \(s=\sum_P(d_U-3)\), and \(X-y-s=E_G+E_R+E_W\). We retain \(e_H(U)=u+(X-D)/2,\ D\le6b\).

The isolated-service receiver sets \(G_0,Z_0,I,J,I^*,J^*\), their orders \(g,z,i,j,i^*,j^*\), and the actual excesses \(E_G,E_I,E_J,E_{I^*}\) are as in Pass 730. In particular I consists of mixed inactive sites whose active mate has a cubic P neighbor; J consists of those with a direct triangle edge to that mate. Distinct I sites belong to distinct actual isolated anchors. The enlarged \(I^*\) admits any active P start, and \(J^*\) denotes its direct triangle subset.

As before \(W_2\) is the eligible P2/P3 receiver set, \(N=Y'\setminus G_0\), \(W=W_2\cap N\), \(R=N\setminus W\), where \(Y'=Y\setminus P\). Write \(w_2=|W_2|,\ w=|W|,\ r=|R|=y-p-g-w\). Split R into the genuinely P-occupied receivers \(R_P=\{v\in R:d_P(v)>0\}\) of order k and the ordinary P-free receivers \(R_f=R\setminus R_P\). Write \(c=e(P,Y'), c_R=e(P,R), f_W=e(I,W), f_R=e(I,R)\), and \(f_W^*, f_R^*\) for the analogous incidences from \(I^*\). Use F for the both-active isolated sites and \(s_A\) for the actual excess on their maximal matched P endpoint set, exactly as in Pass 729, so \(F\le s_A+6b\). A fixed high P neighbor is chosen when a mixed site's active mate has no cubic P-neighbor; these mixed high-only contacts number \(i^*-i\). All labels, degree constraints and service lengths are the actual ones; projections are onto strictly smaller graphs, with private physical open interiors.

## 2. Two occupied neighbors cannot cheaply serve the same inactive site

Call a nontriangle cubic I site z a double-occupied center if its two actual spare internal neighbors beyond its own isolated T edge lie in \(R_P\). For each occupied site w fix one genuine P-neighbor q(w). For the two distinct occupied neighbors \(w_1,w_2\) of z, the chosen P vertices \(q_1,q_2\) must be distinct: otherwise \(q_1,w_1,z,w_2,q_1\) is a square.

The path from B along \(q_1\)'s own two-edge service, then the real four-edge connection \(q_1-w_1-z-w_2-q_2\), then \(q_2\)'s own two-edge service is a genuine eight-edge route. Even if \(q_1,q_2\) are service mates, their own T service interiors are distinct. Choose one candidate per center. Take a maximal family of candidates disjoint on their five actual high-site labels (center z, two R receivers, and two P starts). Their ordinary own T services are private and do not use any of those high sites except their starts. Projection shows the number M of selected candidates is at most 2b.

The matched label budgets count all candidates covered by this maximal family:
* a selected center occurs only once as center;
* each occupied receiver w has at least one P contact, so at most \(2+(d_U(w)-3)\) possible center incidences; the 2M matched receivers contribute at most \(4M+E_R\);
* each P label q is assigned no more than \(2+(d_U(q)-3)\) different occupied receivers, because it spends one ordinary paired T edge. Each assigned receiver has at most two plus its actual excess possible centers. Thus the 2M matched P labels contribute at most \(8M+2s+E_R\), since each receiver chose only one q(w) so its excess appears once in this bound.

Every candidate hits at least one matched label; a selected candidate is counted five times, so subtract 4M in the sum. There are at most \(9M+2E_R+2s\le18b+2E_R+2s\) such centers. Each supplies two occupied edges, hence their total occupied incidence is at most
$$
                                 36b+4E_R+4s.                  \tag{1}
$$
No maximum-degree restriction was imposed.

## 3. An occupied neighbor and a shared free neighbor also cost a power-eight route

Now consider a cubic nontriangle I center z with one occupied R neighbor w and one free R neighbor v∈\(R_f\) whose degree in the actual I-to-R bipartite graph is at least two. Choose some other actual I-neighbor \(z'\ne z\) of v. The route from B along q(w)'s own length-two service, the four edges \(q(w)-w-z-v-z'\), and \(z'\)'s own length-two isolated service is a real length-eight path.

To control repeated choices, at each eligible v fix two actual distinct I-neighbors, and choose \(z'\) as the first of these unequal to z. Thus for any v there are at most two possible chosen other endpoints. Choose one candidate per center. As before select a maximal matching of disjoint five-site label sets (two I labels, two R labels, one P label), giving M≤2b. The actual own paired and isolated T services in different selected candidates are private: distinct I sites have distinct mixed anchors and distinct P starts have distinct own paired service sites.

The full candidate budgets at selected labels are as follows.
* An I site can occur once as center. As the chosen other endpoint, its possible v neighbors number at most two plus its own degree excess, since its own isolated T edge is mandatory. Each such v can have at most \(2+(d_U(v)-3)\) other potential centers once that endpoint is excluded. The endpoint budget is therefore at most four plus twice the excess of the I site plus the sum of actual excesses of its chosen-adjacent v sites. Across selected I labels, a v occurs at most twice in the latter sum, because only two fixed I neighbors were designated at v. The 2M I labels contribute at most \(10M+2E_I+2E_R\), including both center and endpoint roles.
* The M occupied w and M free v labels are in disjoint sets. Each w budgets at most two plus its own excess possible centers (mandatory P edge), and each v at most three plus its excess. Thus \(5M+E_R\).
* For the M selected P starts, the same fixed-receiver assignment as §2 contributes at most \(4M+2s+E_R\).

As all candidates hit the maximal matching labels, subtract the four extra counts on each of the M selected paths. We obtain at most \(15M+2E_I+4E_R+2s\le30b+2E_I+4E_R+2s\) centers of this type, each contributing one occupied incidence:
$$
                               30b+2E_I+4E_R+2s .              \tag{2}
$$
The purpose of both banks is to make the subsequent free-side injection valid without assuming that shared high endpoints can each be used only once.

## 4. Almost every occupied edge needs a private free receiver

Count actual I-to-\(R_P\) edges, and exclude the following exceptional incidences.

* J-to-\(R_P\) was bounded in Pass 726 (7) by \(18b+E_J+2s+2E_{R_P}\), from the genuine triangle-to-occupied eight-edge triple matching.
* Nontriangle high I sites can contribute at most \(3E_I\) incidences beyond their mandatory ordinary isolated T edge.
* A cubic nontriangle I site with one occupied R neighbor and its other spare edge outside R is charged to that single other edge. Since it has no direct mate edge, possible other destinations are cross-isolated-anchor G0 sites, W sites, or the existing exceptional low/T sites. The bounds of Pass 724 §3 and Pass 726 (5) give a total at most \(56b+2E_G+24b+2E_I+E_W+35b=115b+2E_G+2E_I+E_W\).
* The cubic nontriangle centers covered by (1) and (2) cost at most their respective occupied incidence bounds.

These categories may be taken by exclusion in the stated order. Summing actual incidence costs, with \(E_{R_P}\le E_R\), gives a total bad occupied-edge budget
$$
          \boxed{K_{\rm bad}=199b+8s+E_J+7E_I+2E_G+10E_R+E_W.} \tag{3}
$$

Every remaining occupied incidence belongs to a cubic nontriangle I site z with exactly one occupied R neighbor and one free R neighbor v. The latter must have I-degree exactly one in the actual I-to-R graph, because the shared-free case was excluded in §3. Consequently these remaining occupied incidences inject into distinct degree-one free receivers. Let L be the number of such distinct free receivers; equivalently the number of good occupied incidences after the stated exclusions. Their cubic center sites are also distinct. In particular
$$
                     e(I,R_P)\le L+K_{\rm bad}.
$$
This is stronger than merely counting free receiver capacity: most occupied edges require their *own* free receiver, which cannot be used by other inactive centers.

Now apply the alternating-five-site path theorem of Pass 725 §5 in the actual I-to-\(R_f\) bipartite graph. A maximal disjoint family of I-Rf-I-Rf-I paths supplies power-eight routes via the two actual isolated length-two services at the ends. It has at most 2b paths; delete at most 6b I and 4b Rf vertices, paying at most \(24b+E_{\rm del}\le24b+E_I+E_R\) edges. In the residual graph classify the free receivers by degree one and degree≥2 (zero-degree receivers contribute no edges). Each I has at most one degree≥2 neighbor, since two would either yield a square or an unremoved five-site path.

But *none* of the L good cubic centers can contribute a degree≥2 Rf incidence: each had precisely one free receiver, of original degree one within I-to-R, and deletion cannot raise its degree. All these good centers are nontriangle by construction. Thus only at most \(i-j-L\) other nontriangle sites can contribute one edge into residual degree≥2 Rf sites. Triangle J edges into those receivers satisfy Pass 726 (4), at most their number plus \(4b+E_J+E_R\). Degree-one receivers contribute one each. Restoring the deleted edges gives
$$
            e(I,R_f)\le i-j-L+(r-k)+28b+E_I+E_J+2E_R.
$$
Add the occupied incidence bound; the private L terms cancel exactly. We obtain the new alternating-free charge
$$
\boxed{f_R\le i-j+r-k+227b+8s+2E_J+8E_I+2E_G+12E_R+E_W.}      \tag{Q}
$$
This theorem is useful precisely when most receivers are already occupied. Treating all R vertices as free in the earlier alternating obstruction had missed this forced private-receiver cost. The new deduction is valid without a maximum-degree assumption.

## 5. Odd-cycle packing, not an assumption of large girth

Let \(T=T_3(U)\), \(P_5=T_5(U)\) be the maximum numbers of pairwise vertex-disjoint actual 3- and 5-cycles in H[U], separately. These are true packing counts, not total cycle counts. The triangle sets \(J\subseteq J^*\) have private isolated anchors and distinct actual mates, so
$$
                    j\le T,\qquad j^*\le T .
$$
Every residual P3 component has service-mated endpoints, with a real two-edge P3 path plus a real three-edge T-pair return, making a pentagon. The pentagons from distinct such components have disjoint P and T supports. Hence \(m\le3P_5\).

We can also directly account for those paired mate contacts at actual Y' receivers which do not produce the nonmate cubic collision projection. At most 14b receivers have two *nonmated* cubic P neighbors: this is precisely the Pass 724 physical length-eight bank, with at most six inter-candidate service conflicts. Beyond a baseline of one cubic P incidence per non-Z0 site, their extra incidences cost at most \(28b+E'\). Every remaining site having at least two cubic P neighbors must have exactly two actual mates. Such a receiver and its two ordinary paired P starts with their actual T-pair connection make a pentagon. These pentagons are pairwise disjoint across distinct mate-only receivers, since a given P mate pair cannot have two common receivers (square). Their extra cubic incidence count is therefore at most \(P_5\). The full high P incidence budget is at most \(3s-2s_A+8b\) from Pass 729 (1). We conclude
$$
      \boxed{c\le y-p-z+P_5+E'+3s-2s_A+36b.}                 \tag{P1}
$$

Similarly at R use its k occupied labels as receiver baseline. The exceptional nonmate receiver incidences cost at most \(28b+E_R\); the mate-only receivers contribute at most \(P_5\); and the actual high P-to-R budget is at most \(3s-2s_A-F-(i^*-i)+16b\) from Pass 729 (2). Hence
$$
       \boxed{c_R\le k+P_5+E_R+3s-2s_A-F-(i^*-i)+44b.}         \tag{P2}
$$
No triangle-free or pentagon-free assumption is necessary for (P1),(P2). Instead the actual vertex-disjoint packing numbers appear as explicit costs. The two pentagon packings used to prove them need not be simultaneous with the residual P3 packing; we charge the same maximum packing \(P_5\) as a dominating quantity in each separate bound.

## 6. Exact odd-cycle-sensitive certificate

Retain the actual joint incidence ledger of Passes 727–730. The following table gives a nonnegative integer combination; the new input rows are (Q), (P1), (P2), and the inequalities \(T-j\ge0,\ T-j^*\ge0,\ 3P_5-m\ge0\) just proved. All other rows are retained physical comparisons, with \(i^*\) denoting the all-mixed inactive count, \(H_m=i^*-i\), F the both-active pair count, and \(s_A\) the matched P excess as before.

| Left side | Lower bound | Multiplier |
|---|---:|---:|
| \(X-y-s-E_G-E_R-E_W\) | 0 | 2718 |
| \(E_G-E_I\) | 0 | 696 |
| \(E_I-E_J\) | 0 | 240 |
| \(p+y+a\) | \(u-47b\) | 2106 |
| \(g-2a\) | \(-29b\) | 1053 |
| \(c-2p-s+\eta\) | \(-339b\) | 498 |
| \(3w_2-3\eta+2m+3X-3y\) | \(-375b\) | 166 |
| \(c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s-2s_A\) | \(-90b\) | 270 |
| \(i-j+y-p-g-w+E_I+E_J+2E_R-f_R\) | \(-28b\) | 156 |
| \(j+2E_G+f_R+f_W-2i\) | \(-91b\) | 330 |
| \(z-i^*\) | 0 | 57 |
| \(E_{I^*}-E_I\) | 0 | 36 |
| \(f_R^*-f_R\) | 0 | 132 |
| \(i^*-g+z+2F\) | \(-28b\) | 711 |
| \(s_A-F\) | \(-6b\) | 1536 |
| \(2w+E_W-f_W^*\) | 0 | 96 |
| \(E_W-f_W\) | \(-68b\) | 330 |
| \(j^*+2E_G+2E_{I^*}+6s-4i^*+2i+f_W^*+f_R^*\) | \(-83b\) | 96 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+E_G-E_{I^*}+E_R+E_W-c_R-f_R^*\) | \(-646b\) | 228 |
| \(T-j\) | 0 | 132 |
| \(T-j^*\) | 0 | 96 |
| \(3P_5-m\) | 0 | 332 |
| \(k+P_5+E_R+3s-2s_A-F-i^*+i-c_R\) | \(-44b\) | 42 |
| \(y-p-z+P_5+E_G+E_R+E_W+3s-2s_A-c\) | \(-36b\) | 228 |
| \(i-j+y-p-g-w-k+8s+2E_J+8E_I+2E_G+12E_R+E_W-f_R\) | \(-227b\) | 42 |

The sum cancels all other variables, leaving
$$
 3216X+228T+1266P_5-378w-360E_G-1134E_R-1524E_W-156F
                                         \ge2106u-645699b.
$$
Drop the explicitly nonpositive charges, then use \(e_H(U)=u+(X-D)/2,\ D\le6b\):
$$
                 e_H(U)\ge{1423\over1072}u
                       -{228\over6432}T-{1266\over6432}P_5-104b.
$$
In particular, writing \(T/U=T/u\) and \(P/U=P_5/u\) for the packing densities, the inequality gives a positive fixed outward increment for every region whose internal edge density is bounded by a fixed gap below
$$
                 \frac{1423}{1072}-\frac{19}{536}\frac Tu
                                        -\frac{211}{1072}\frac{P_5}{u}.
$$
If U contains neither triangles nor pentagons, both packing penalties vanish. Even without that restriction, a small actual boundary and density below \(1423/1072\) force a linear weighted packing of short odd-cycle material. For example, for \(e_H(U)\le(33/25)u\) we get
$$
                              38T+211P_5\ge \frac{199}{25}u-111488b .
$$
This is a structural growth-versus-short-odd-cycle obstruction. It counts pairwise disjoint actual short cycles, not their potentially enormous number of overlapping copies. No claim is made that a general ball lacks those cycles.

## 7. Separate excess-sensitive certificate

The same occupied/free injection improves an independent earlier cubic-regime estimate. The following table lists the precise certificate, using the same notation; it uses the previously proved pentagon selective arm occupancy inequality from the construction preceding Pass 729 (P): \(k\ge q+\nu\), with the true q and spare lower estimates (Pass 729 (6),(7)); consequently \(4k+12s-8s_A-4F-4(i^*-i)+3E_R-3c_R\ge-635b\).

| Left side | Lower bound | Multiplier |
|---|---:|---:|
| \(X-y-s-E_G-E_R-E_W\) | 0 | 175 |
| \(E_G-E_I\) | 0 | 64 |
| \(E_I-E_J\) | 0 | 20 |
| \(p+y+a\) | \(u-47b\) | 39 |
| \(g-2a\) | \(-29b\) | 3 |
| \(z-a+s\) | \(-34b\) | 3 |
| \(i-2a+z+5s\) | \(-70b\) | 15 |
| \(3\eta-4m\) | 0 | 1 |
| \(c-2p-s+\eta\) | \(-339b\) | 9 |
| \(3w_2-3\eta+2m+3X-3y\) | \(-375b\) | 4 |
| \(3w-2m+3X-3y+6E_G\) | \(-351b\) | 2 |
| \(c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s-2s_A\) | \(-90b\) | 9 |
| \(y-p-g-w-k-j+2s+2E_G+2E_I+2E_J+2E_R+E_W\) | \(-137b\) | 3 |
| \(i-j+y-p-g-w+E_I+E_J+2E_R-f_R\) | \(-28b\) | 4 |
| \(j+2E_G+f_R+f_W-2i\) | \(-91b\) | 12 |
| \(i^*-i\) | 0 | 11 |
| \(s_A-F\) | \(-6b\) | 40 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+3E_G-2E_I+E_R+3E_W-c_R-f_R\) | \(-270b\) | 3 |
| \(4k+12s-8s_A-4F-4(i^*-i)+3E_R-3c_R\) | \(-635b\) | 2 |
| \(E_W-f_W\) | \(-68b\) | 149 |
| \(i-j+y-p-g-w-k+8s+2E_J+8E_I+2E_G+12E_R+E_W-f_R\) | \(-227b\) | 5 |

The exact sum is
$$
           60X+133(X-y)-137f_W-41E_G-83E_R-48F
                                              \ge39u-24337b.
$$
No artificial inequality \(y-X\ge0\) was used: the actual excess remains on the left. Dropping the nonpositive terms and using the degree identity yields \(e_H(U)\ge (53/40)u-(133/120)(X-y)-206b\). In particular for internally maximum-degree-three U, \(X=y\) exactly, so the coefficient is 1.325. The two new bounds have different useful premises; the earlier arbitrary-density-threshold bound of Pass 730 remains available with its own constants.

At an actual proper ball, each bound gives a one-step increment when its corresponding density and excess/short-cycle penalties lie below the coefficient by a fixed positive margin. The new structural target is now explicit: slow growth that avoids high excess and cannot use many triangles or pentagons has less room to survive. Conversely, sustained compression must account for the **physical packing** of these odd-cycle cells, not merely the existence of isolated short cycles.

[Deterministic controls](check_pass_731.js), [receipt](check_pass_731.txt) check the actual two occupied/shared-free route layouts, the matched label degree budgets, the disjoint pentagon packing logic and exact two certificate cancellations. These are synthetic path/combinatorial and arithmetic controls, not a census, Lean proof, or an unrestricted resolution. The radius floor at least six, five p5 configurations, and unrestricted order/circumference ceilings still remain unchanged.

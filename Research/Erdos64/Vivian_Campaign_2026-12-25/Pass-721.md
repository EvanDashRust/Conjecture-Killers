# Pass 721 — two additional service banks raise the fixed expansion threshold to \(189/148\)

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 720](Pass-720.md) derived
\(e_H(U)\ge(19/15)|U|-23|\partial U|\) using paired internal-degree-two sites and length-three services. We now use two further equal-power route banks through the high core, plus one through its isolated degree-two services. Their genuinely private length-eight routes force a larger external vertex bill. The resulting explicit inequality improves the density threshold to \(189/148\simeq1.27703\). The proof still does not bound the density of arbitrary balls from above; the fixed growth factor is for a strictly larger sparse-density regime.

## 1. Statement and retained setup

Let H be a true full or one-defect order minimum, as in Passes 718–720, and U a nonempty proper induced vertex set. Put \(u=|U|\), \(B=\partial U=N_H(U)\setminus U\), \(b=|B|\ge1\). We establish
$$
                  \boxed{e_H(U)\ge\frac{189}{148}u-31b.}       \tag{1}
$$
In particular for every fixed \(\alpha>0\),
$$
      \boxed{\displaystyle
       e_H(U)\le(189/148-\alpha)u
               \quad\Longrightarrow\quad
                   |N_H[U]|\ge(1+\alpha/31)u.}                \tag{2}
$$
For instance, density at most 1.27 implies \(\alpha=189/148-127/100=13/1850\), so the next-layer factor for an actual ball satisfying that premise is at least \(1+13/57350\), and hence at least \(1+1/4412\). Constants are elementary and deliberately conservative.

All projects below use the genuine [equal-power projection lemma](Pass-718.md#1-a-general-real-projection-bound-for-equal-power-length-routes): private physical routes of the same power-of-two length between labels outside U give a smaller simple dyadic-free graph on those labels. Equal labels or duplicate pairs give forbidden actual power cycles, and every simple dyadic projection cycle lifts with the same multiplier. Minimality makes the projection 2-degenerate, so at most \(2b\) routes are possible.

Use the notation and actual contacts of [Pass 720](Pass-720.md):
$$
 L=\{d_U\le1\},\quad T=\{d_U=2\},\quad Y=\{d_U\ge3\}.
$$
Write l,y for the orders of L,Y; partition T into isolated sites, paired sites, and long components (total orders \(t_0,t_1,t_\ell\)). Let
$$
     X=\sum_{Y}(d_U-2),\qquad D=\sum_L(2-d_U).
$$
We recall the already established elementary bounds
$$
 l\le3b,\quad t_\ell\le15b,\quad D\le6b,\quad y\le X .
                                                               \tag{3}
$$
The repeated-recipient argument of Pass 719 gives
$$
    \sum_{z:k_z\ge2} k_z\le24b,\quad
       2t_0+t_1\le y+29b,\quad t_0\le2y-u+47b,                \tag{4}
$$
where \(k_z\) counts the **ordinary** small-T neighbors of the real nonT recipient z before choosing any service orientation.

Let P⊂Y be exactly the paired-served high set of Pass 720: a site has precisely one ordinary small-T neighbor in a paired T component, both sites of the pair being ordinary. Write \(p=|P|\). It has a length-two service through its own T site to an actual outside label and a length-three service through its pair to an outside label of the mate. The partial mate matching on P records starts attached to opposite ends of the same T-pair. We know
$$
                 p\ge t_1-29b\ge u-y-t_0-47b.                 \tag{5}
$$
Every vertex of P has only one ordinary small-T incidence, and distinct sites of P have distinct own T sites. The length-three services conflict only at mates.

From Pass 720, a maximal vertex-disjoint bank of actual two-edge paths of H[P] with nonmated endpoints has size at most \(6b\); deleting its vertices \(R_P\) (at most \(18b\)) leaves \(P_0=P\setminus R_P\) with all components paths of order at most three. Indeed every surviving actual length-two path has mated endpoints, making degree≥3 or triangles impossible; overlapping matched pairs on a four-vertex path give a real octagon via the two length-three pair links. Write \(m_3\) for the total number of vertices in the order-three path components of \(H[P_0]\). Every such P3's two endpoints are genuine mates in the actual paired T link. They have no mate in another component. The middle need not be mated to a different P3 middle. All these are actual induced-core components after the explicitly bounded vertex deletion, not weighted or folded proxy vertices.

## 2. Quantify the number of surviving P3 components

Let \(Y'=Y\setminus P\). From Pass 720, the total P-to-nonY incidence count in U is at most \(p+35b\): one ordinary small-T neighbor per P site, plus at most two incidences of a skipped original defect and the degree sums of L and long T. Also every ordinary isolated T site has two nonT neighbors and neither is in P. Thus
$$
                  e(P,Y')\le X+2y-3p-2t_0+5b .                \tag{7}
$$
This is the real induced degree budget on Y' after paying its ordinary isolated T neighbors. Regardless of P's higher degrees, its total induced-U degree is at least 3p, so
$$
                   2e_H(P)\ge5p+2t_0-X-2y-40b.              \tag{8}
$$
Removing \(R_P\) costs at most \(54b+(X-y)\) edges of H[P], by its actual degree sum (no maximum degree assumption). In \(H[P_0]\) the components of order one or two have at most one half edge per site, and every P3 has two thirds edge per site. Hence
$$
                 m_3\ge6e_H(P_0)-3|P_0|.
$$
Using (8) and the removed degree bound yields the key inequality
$$
                    \boxed{m_3\ge12p+6t_0-9X-444b.}          \tag{9}
$$
It is a lower estimate on the number of actual sites in residual three-vertex paths, not an assumption that all served sites form such configurations.

## 3. A gap-free bank through collision recipients of P3 endpoints

Define an eligible endpoint of a P3 to have induced-U degree exactly three, no neighbor in L, in the long T components, or at a skipped original defect, and no neighbor in \(R_P\). It then has its unique ordinary paired T neighbor, one neighbor within its P3 path, and a unique third neighbor in \(Y'\). We can count ineligible endpoints without assuming a degree bound on the removed sites. Let \(X_P=\sum_{z\in P}(d_U(z)-3)\); define \(X_{Y'}\) analogously. They are nonnegative and \(X_P+X_{Y'}=X-y\). Vertices of \(P_0\) of degree above three number at most their excess; incidences into \(R_P\) are bounded by \(54b\) plus the excess on \(R_P\). These excess sets are disjoint. The other excluded incidences cost at most \(35b\) by (3) and the single existing defect. Therefore the total number of ineligible endpoints is at most \(X_P+89b\).

For each \(z\in Y'\) adjacent to two or more eligible endpoints, choose two of those endpoints a,c. They cannot be mates of the same paired T component: if they were, both are ends of the same residual P3 (because every P3's endpoints are mates of each other). Their actual length-two path in the P3 together with the edges through z would give a square. So their two private length-three services come from distinct T-pairs. Combine those services with the genuine two-edge path a-z-c. It is a true power-eight route from B to B. Each eligible endpoint has a unique neighbor in Y', so routes chosen at different z use distinct eligible endpoints and distinct middle vertices. Their T-pair interiors can conflict only when some chosen endpoints from different z are mates, giving conflict degree at most two as in Pass 720. An independent subbank of at least one third, projected by length eight, shows that the number of such collision recipients z is at most \(6b\).

Every other site in Y' receives at most one eligible incidence. At a collision recipient the number in excess of one is at most \(d_U(z)-1\), with total over these recipients at most \(12b+X_{Y'}\). Consequently the total eligible incidences is at most
\(y-p+12b+X_{Y'}\). On the other hand there are \(2m_3/3\) P3 endpoints and all but at most \(X_P+89b\) are eligible. Hence
$$
                        \tfrac23m_3\le X-p+101b.              \tag{10}
$$
No projected degree sum is counted twice: the two excess charges \(X_P\) and \(X_{Y'}\) concern disjoint high sets. Combining (9)–(10) gives \(7X\ge9p+4t_0-397b\). Insert (5) to obtain our first additional linear constraint
$$
                       \boxed{7X+9y+5t_0\ge9u-820b.}          \tag{11}
$$
This charges even those unserved high recipients that have no convenient isolated-T service of their own.

## 4. Isolated service sites and the actual two-way contact obstruction

A high vertex \(z\in Y'\) will be an isolated-service recipient if it has exactly one ordinary small-T neighbor, that site a is isolated within T, and a is ordinary. Its length-two path \(z,a,x_a\) to a chosen actual exterior neighbor of a is an available service. Let \(G_0\) denote this set. There are at least \(2t_0-29b\) distinct such recipients. Indeed count both real nonT incidences of each ordinary isolated T site, omit at most two incidences of the possible defect, the at most \(24b\) repeated incidences from (4), and at most l unique recipients in L. Such a high recipient cannot be in P, since its unique ordinary small-T neighbor is isolated rather than paired. Each isolated service site can serve at most two such recipients, via its two actual nonT edges.

Let \(Z_0\subseteq G_0\) be those service recipients with no actual P neighbor. We claim
$$
                            t_0\le |Z_0|+3(X-y)+34b.          \tag{12}
$$
To see this, first exclude isolated T sites that are the possible defect or lack two good distinct recipients in \(G_0\); at most \(1+l+24b\le28b\) such sites by the actual repeated-incidence count. Exclude any of the remainder whose recipient lies in \(Z_0\), costing at most \(|Z_0|\), since a recipient in \(G_0\) has a unique isolated service neighbor. At each remaining recipient there is a P neighbor. Exclude the T sites for which some recipient has no P neighbor of induced-U degree three. Each such bad recipient is joined to some P vertex of degree at least four. A P vertex of degree d≥4 has one mandatory paired T incidence, so it has at most \(d-1\le3(d-3)\) possible such Y' adjacencies. The total exclusion costs at most \(3(X-y)\). Distinct isolated-service sites have distinct good recipients, so each exclusion can be charged to an actual adjacency at most once.

For every remaining isolated T site a, its two distinct service recipients \(z_1,z_2\in G_0\) each have a chosen P neighbor \(p_1,p_2\) of induced-U degree three. They must be distinct: if the same P vertex met both recipients, the real path \(z_1,a,z_2\) together with those two edges would be a square. Construct the true route of length eight from B by using the length-two paired service of \(p_1\), its edge to \(z_1\), the actual isolated T route \(z_1,a,z_2\), the edge to \(p_2\), and the length-two service out to B at \(p_2\). The two P services use different own T sites, even if these P endpoints are mates. These interiors are disjoint from the isolated T sites and their recipients. Different a give different recipients; a chosen P site can be used by at most two candidates because it has degree three in U and one paired T neighbor. Thus their conflict graph has degree at most two, and an independent third of them gives private genuine length-eight routes onto B. The projection bound shows at most \(6b\) candidates before conflict selection. Summing the exclusions proves (12).

For the cross-edge budget (7), every ordinary isolated T incidence into Y' already costs one actual edge there, total at least \(2t_0-2-l\). In addition every recipient in \(Z_0\) has at least two further induced-U incidences (its degree≥3 and its one ordinary isolated T service incidence), none to P. They are disjoint from the ordinary isolated T incidences already counted, by uniqueness of its ordinary small-T neighbor. Hence (7) improves to
$$
        e(P,Y')\le X+2y-3p-2t_0+5b-2|Z_0|.
$$
Insert (12):
$$
        e(P,Y')\le 7X-4y-3p-4t_0+73b.                         \tag{13}
$$
In conjunction with the lower degree budget on P this now gives
$$
                    2e_H(P)\ge5p+4t_0-7X+4y-108b.
$$
Using the same \(R_P\) deletion and residual component estimate as in §2 gives a new P3 bound
$$
                 \boxed{m_3\ge12p+12t_0-27X+18y-648b.}       \tag{14}
$$
The actual components and selected pack are unchanged; this is a stronger inequality in a different tradeoff regime, not a second deletion of the same sites.

## 5. A productive P3 can use an isolated-service recipient

Call a residual P3 component productive if either of its endpoints has an actual neighbor in \(G_0\). We place no restriction here on the degree of that endpoint, or on whether its other endpoint has an eligible neighbor. A P3 whose endpoints lack such a neighbor must provide other physical incidences: each endpoint is a served high site, has internal degree at least three, one P3 edge and its one ordinary T-pair site. It needs at least one further internal edge. The other endpoint of that additional edge cannot lie in a different residual component or be the other P3 endpoint, by the induced \(P_0\) decomposition. It lies in \(R_P\), in \(Y'\setminus G_0\), or in L, long T, or at the possibly skipped defect. It cannot go to a second ordinary small-T site by the uniqueness defining P.

The last group costs at most \(35b\) incidences as before. The first two bad sets are disjoint high subsets and their degree excess above three in total is at most \(X-y\). In fact
$$
 |R_P|\le18b,\qquad |Y'\setminus G_0|\le y-p-2t_0+29b .
$$
Hence the **total** incidences touching those by the actual U-degree budget are at most
$$
        3(18b+y-p-2t_0+29b)+(X-y)
                              =X+2y-3p-6t_0+141b .
$$
With the other 35b, each nonproductive P3 must contribute two different endpoint incidences to these bad sets. Even if they meet at the same bad site the edges are distinct. Therefore if \(k_{\rm prod}\) is the number of productive P3s,
$$
 \begin{split}
 k_{\rm prod}
    &\ge m_3/3-\tfrac12(X+2y-3p-6t_0+176b)\\
    &\ge \tfrac{11}{2}p+7t_0-\tfrac{19}{2}X+5y-304b,
 \end{split}                                                   \tag{15}
$$
where we used (14). Negative right sides are harmless.

For each productive P3 choose one endpoint a with a genuine neighbor z in \(G_0\). Let the P3 be a-v-c; its endpoints a,c are actual mates. Use z's length-two isolated service from B to z, edge z-a, the P3's length-two path to c, and c's length-three paired service out to B. The real route has total length
$$
                                 2+1+2+3=8.
$$
The service interiors lie in distinct small T types: the first in an isolated T site, the other two in the P3's actual paired T sites. They avoid high sites. Different P3s have disjoint interiors and distinct paired T-pairs. The only possible new conflict is reusing z or its isolated T service site. Group the chosen P3 routes by their used isolated T site. Each such site supplies at most two good recipients in \(G_0\), and if a recipient z is chosen by several routes, the associated P3 endpoints are distinct actual neighbors. Its count is at most \(d_U(z)-1=2+(d_U(z)-3)\), since its own isolated T service neighbor is not an assigned P endpoint. Thus each T0 group contains at most four routes plus the sum of its recipients' excess degrees above three. The recipient sets of distinct groups are disjoint by uniqueness of their isolated service incidence.

Choose one route per nonempty group. Those routes have pairwise private open supports, all inside U, with boundary labels in B. Projecting power eight shows at most \(2b\) groups, hence
$$
                            k_{\rm prod}\le8b+(X-y).            \tag{16}
$$
This construction pays the possible high-degree sharing by actual excess, instead of assuming maximum degree three. Compare (15)–(16):
$$
                  21X\ge11p+14t_0+12y-624b .
$$
Using (5) gives the second linear constraint
$$
                    \boxed{21X-y-3t_0\ge11u-1141b.}            \tag{17}
$$

## 6. Eliminate the remaining core parameter

Multiply (11) by three and (17) by five. The isolated T count cancels:
$$
 \begin{split}
       21X+27y+15t_0&\ge27u-2460b,\\
      105X-5y-15t_0&\ge55u-5705b,\\
           126X+22y&\ge82u-8165b .
 \end{split}
$$
Since \(y\le X\),
$$
                         148X\ge82u-8165b.
$$
Insert this and \(D\le6b\) into \(e_H(U)=u+(X-D)/2\):
$$
                  e_H(U)\ge\frac{189}{148}u
                               -\left(\frac{8165}{296}+3\right)b
                            \ge\frac{189}{148}u-31b .
$$
This proves (1) and (2). There were no asymptotic constants in the new numerical bound, no assumed upper degree, and no summing of two mixed-multiplier projection graphs. Every outside vertex count arose from a separate bank of equal physical power lengths.

At the genuine next ordinary layer of a proper root ball, (1) gives
$$
             |B_{r+1}|-|B_r|
                 \ge\frac{(189/148)|B_r|-e_H(B_r)}{31}.
$$
For a general ball whose internal density is larger this right side may be negative and is then just vacuous. Over a consecutive run of balls whose densities are bounded away below the new threshold, (2) gives a true fixed multiplicative expansion throughout. The unrestricted challenge is to control balls with larger density, not to repeatedly apply a threshold that those balls need not satisfy.

The equality pressure has changed: the old limiting \(19/15\) core had both isolated T-service recipients and P3 components, which the two new banks make incompatible without a positive boundary fraction. In a putative near-\(189/148\) limiting configuration, much sharper simultaneous constraints hold on the relative sizes of P, T0, and Y. One can inspect those actual residual patterns next, rather than only optimizing constants in the previous triangle estimate.

### Controls

[Deterministic controls](check_pass_721.js), [receipt](check_pass_721.txt) check all three physical eight-edge route constructions, actual private interiors, duplicate-route sixteen-cycles, and the final linear-inequality combination. Generic fixtures can contain forbidden cycles; the controls verify route geometry and algebra, not a census of minima or an end-to-end Lean proof. The result strengthens the conditional fixed growth theorem but does not improve the numerical radius floor or provide an unrestricted ceiling or solution.

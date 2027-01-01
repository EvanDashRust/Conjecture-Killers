# Pass 726 — occupied triangle receipts and an all-degree joint matching certificate

1 January 2027 UTC. **Erdős #64 remains OPEN.** We strengthen [Pass 725](Pass-725.md) by counting the same physical triangle, inactive-site, and paired-service contacts through maximal matchings, without assuming a degree bound. A particular improvement is that triangle-bearing inactive sites cannot cheaply re-enter a receiver already adjacent to the paired core: there is a genuine power-eight route using the triangle's length-three service and the other side's length-three paired service. The new exact bound is
$$
                      \boxed{e_H(U)\ge{957\over736}|U|-64|\partial U|.}
$$
The threshold \(957/736\approx1.300272\) is strictly above 1.3. This gives a fixed one-step growth factor for all regions with a fixed density gap below that threshold. Denser radial balls and the unrestricted problem remain open.

## 1. Notation and retained licenses

H is a true order minimum in the full or one-defect class, edge-minimized after minimizing order. U is a nonempty proper induced set, u=|U|, B its external vertex boundary, b=|B|≥1. All notation is as in Pass 725: y=|Y|, a=t0, P the paired-served high set (order p), m=m3 residual P3 vertex count, \(X=\sum_Y(d_U-2)\), \(s=\sum_P(d_U-3)\), \(E'=X-y-s=\sum_{Y'}(d_U-3)\). We have
$$
X\ge y,\quad s\ge0,\quad E'\ge0,\quad
p\ge u-y-a-47b,\quad e_H(U)=u+(X-D)/2,\quad D\le6b.
$$
G0 is the set of good isolated-service recipients, Z0 those without P contact, I the mixed inactive sites with a cubic P-neighbor at the active mate, J the subset of I carrying the direct triangle edge to that mate. Write g,z,i,j for their orders. Define \(N=Y'\setminus G_0\), \(W=W_2\cap N\), \(R=N\setminus W\), with n,w,r their orders. The actual true degree excess of a high subset S is denoted \(E_S=\sum_S(d_U-3)\). In particular \(E_{G_0}+E_N=E'\).

We retain from Pass 725
$$
\begin{split}
g&\ge2a-29b,\qquad z\ge a-s-34b,\qquad i\ge2a-z-5s-70b,\\
e(P,Y')&\ge p+s-m/3-339b,\qquad
w_2\ge5p-y+4a-2X-2m/3-537b,\\
2z&\le3X+2y+s-8p-4a+m+958b.
\end{split}                                                       \tag{1}
$$
Here \(W_2\) denotes the actual eligible P2/P3 recipients in Y', of order \(w_2\), and \(W_3\subseteq W_2\) the eligible P3 recipients. The productive P3 bound gives
$$
             |W_3\setminus G_0|\ge\tfrac23m-(X-y)-2E_{G_0}-117b.
                                                                     \tag{2}
$$
The physical degree budget for a mixed inactive site, from Pass 725 (11), is
$$
                      2i\le j+91b+2E_{G_0}+e(I,N).             \tag{3}
$$
Every such I site has one ordinary isolated T edge, at least two other internal edges, no P-neighbor, and exactly one possible same-anchor mate edge; that last edge occurs exactly on J. The boundary term charges at most two incidences per cross-isolated-anchor edge and the genuine exceptional low/T incidence budget. Every J site must have at least one further internal incidence beyond its two triangle edges. Matching anchors always record the actual T and P labels, not a quotient distance.

## 2. Reprice triangle-to-non-G0 collisions with a true disjoint matching

For any chosen subset S⊂N consider the physical bipartite graph of J-to-S edges. Choose a maximal vertex-disjoint family of paths \(j_1,w,j_2\) with two J endpoints and w∈S. Distinct J endpoints belong to distinct mixed isolated anchors; append both genuine length-three triangle services to B. Each route has length eight and the chosen interiors are private. Therefore the number M of selected paths is at most 2b. Delete their 2M J and M S vertices. Every remaining S vertex has at most one J neighbor.

The residual edge count is at most \(|S|-M\). Deleted S vertices cost at most \(3M+E_{S,\mathrm{del}}\), and deleted J vertices at most \(2M+E_{J,\mathrm{del}}\) because their two triangle edges already occupy two actual incidences. Subtract the 2M selected path edges counted twice. Restoring gives
$$
                       \boxed{e(J,S)\le |S|+4b+E_J+E_S.}       \tag{4}
$$
In contrast to the cubic-only receiver thinning in Pass 725 (7), this directly counts high J vertices using their actual deleted degree excess once.

## 3. Reprice inactive-to-paired endpoint collisions at arbitrary degree

Recall the true length-four alternate service at every eligible P2/P3 endpoint from Pass 725 §4. A P2 endpoint traverses its residual edge to the partner and then that partner's length-three service. A P3 endpoint traverses its actual residual two-edge path to the opposite end and its length-two service. Both lead to B in four edges.

For every w∈W having an I-neighbor, choose one actual I site z and an eligible P endpoint at w. The path made of z's length-two isolated service, z-w, the edge to the eligible endpoint and that endpoint's length-four service has length eight. Group the candidates by their I site and keep one representative per group. Because I has at most one site per mixed isolated anchor, those representative isolated services are private. The only possible remaining overlap is in residual P components (at most two candidates per component, because each eligible endpoint has one receiver) or paired T service pairs (at most two candidates per pair, because the mapping from eligible endpoint to service start is injective). The conflict degree is at most two, so at most 6b I groups occur.

An I site z can be chosen by at most \(d_U(z)-1=2+(d_U(z)-3)\) receivers, because it spends one incidence on its own isolated service. Hence there are at most \(12b+E_I\) receivers with an I-neighbor. Each such receiver already has at least one P edge, so it has at most two plus its own excess I-incidences. Thus
$$
                       \boxed{e(I,W)\le24b+2E_I+E_W.}          \tag{5}
$$
We did not have to classify the I site as cubic or discard its high-degree adjacencies.

## 4. Stronger alternating five-site obstruction

Use the actual I-to-R subgraph and the maximal disjoint I-R-I-R-I path bank from Pass 725 §5. At most 2b paths project by their endpoint two-edge services; deleting their at most 6b I and 4b R vertices costs at most \(24b+E_{\mathrm{del}}\), where \(E_{\mathrm{del}}\le E_I+E_R\). In the residual bipartite graph define R1 and R2 by degrees one and at least two. Each I vertex has at most one R2 neighbor (two would either produce a square or another five-site path). Nontriangle I sites therefore contribute at most i-j R2 incidences. Apply the stronger (4) to J-to-R2: at most \(|R_2|+4b+E_J+E_R\). Degree-one R recipients contribute one each. Restoring deleted edges gives
$$
                 e(I,R)\le i-j+r+28b+E_R+E_J+E_{\mathrm{del}} .
$$
Add (5), using \(E_R+E_W=E_N\) and \(E_J\le E_I\): the excess sum is bounded by \(4E_I+2E_N\le4E'\). Thus
$$
 e(I,N)\le i-j+r+52b+4E',
 \qquad i\le r+143b+6E'                                      \tag{6}
$$
by (3). The latter is a two-excess-unit improvement over Pass 725 (12).

By (2), since \(r=y-p-g-w\) and \(w\ge |W_3\setminus G_0|\),
$$
                          r\le X-p-2a-2m/3+2E_{G_0}+146b .
$$
Combine with (1) and (6):
$$
\begin{split}
2a-z-5s-70b&\le X-p-2a-2m/3+289b+8E',\\
8a+2p+4m/3&\le18X-16y-6s+2z+718b.
\end{split}
$$
After substituting p, keep z as an actual variable rather than prematurely replacing it by its lower estimate:
$$
                   \boxed{18X-14y-6a-6s-\tfrac43m+2z
                                                   \ge2u-812b.} \tag{G}
$$

## 5. Occupied triangle receivers generate an actual eight-edge route

Let \(R_P=\{w\in R:d_P(w)>0\}\), with order k. For every w∈R_P choose one genuine P-neighbor p(w). For every actual J-to-R_P edge z-w, form a candidate route. Use z's three-edge triangle service from B to z (including its unique active mate and isolated T site), the edge z-w, the edge w-p(w), and p(w)'s ordinary paired length-three service to B. This is a genuine eight-edge path, and its triangle and paired T support are disjoint. No condition on the degree of p(w), w, or z is imposed.

We use a maximal matching of triples of *actual labels*: the J site z, the receiver w, and the actual ordinary paired T component of p(w). Each candidate carries its full physical route. Matching triples with disjoint labels give pairwise private open interiors because different J triangles have different mate/isolated T sites; receivers lie in N; and disjoint paired T components separate the P service starts and their paired T interiors. Thus a maximal matching of M triples has \(M\le2b\).

For the matched label sets, their full candidate-incidence budgets are:
* each J site has at most one plus its actual excess incidences beyond its two mandatory triangle edges, so at most \(M+E_J\);
* each receiver w has its mandatory P edge, so at most \(2+E_w\) J neighbors, giving at most \(2M+E_{R_P}\);
* each actual paired T component has at most two P starts. Each start p has at most \(2+(d_U(p)-3)\) receiver neighbors, since one paired T edge is mandatory. Each assigned receiver has at most \(2+E_w\) J neighbors. Over matched pair labels this budgets at most \(8M+2s+E_{R_P}\); every receiver chose only one p(w), so its excess appears at most once in this last sum.

Every candidate meets some matched label by maximality. Each of the M matched candidates is counted three times in the sum of the three budgets, so subtract 2M. This proves the genuinely all-degree bound
$$
                       \boxed{e(J,R_P)\le18b+E_J+2s+2E_{R_P}.} \tag{7}
$$
Use (4) on \(R\setminus R_P\), giving
$$
                           e(J,R)\le r-k+22b+2s+2E_J+2E_R .
$$
Each J needs a further incidence beyond its two triangle edges. Its total cross-anchor/exceptional incidence cost is at most \(91b+2E_{G_0}\), by the same actual incidence estimate as (3); contacts into W satisfy (5). The remaining contacts are precisely those into R. Summing these disjoint categories and bounding actual excess by \(6E'\) yields
$$
                              j\le r-k+137b+2s+6E'.             \tag{8}
$$
In particular the occupied receiver count k cannot be treated as free triangle-exit capacity.

## 6. Joint occupation of the receiver pool

Retain the actual restriction of Pass 725's paired-degree counting to \(G_0\cup W\):
$$
 e(P,G_0\cup W)\le2(g-z)-w_2+2w+82b+E'+3s .
$$
Together with the cross lower bound in (1),
$$
              e(P,R)\ge p-2g+2z+w_2-2w-m/3-E'-2s-421b.         \tag{9}
$$
On the other hand, the old non-W2 triple-cubic collision bank (Pass 724 §2) shows that at most 14b receivers have at least three cubic P-neighbors. At the k genuine P-occupied receivers two cubic P contacts are the free budget; extra cubic incidences are at most \(14b+E_R\). The high P incidences cost at most 3s. Hence
$$
                             e(P,R)\le2k+14b+E_R+3s.
$$
Using (9) to eliminate k from twice (8), and \(r=y-p-g-w,\ E_R\le E'\), gives
$$
                2j\le2y-3p-2z-w_2+m/3+14E'+9s+709b.           \tag{10}
$$

There is also a simultaneous degree bound at R: \(e(I,R)\le3r+E_R-e(P,R)\), because I and P are disjoint high sets. Add (5) and substitute (9) and the order formula for r. The total excess \(E_N+E'+2E_I\) is at most \(3E'\), hence
$$
 e(I,N)\le3y-4p-g-w-2z-w_2+m/3+3E'+2s+445b .
$$
Insert in (3):
$$
       2i\le j+3y-4p-g-w-2z-w_2+m/3+5E'+2s+536b .
$$
Double this and use (10):
$$
     4i\le8y-11p-2g-2w-6z-3w_2+m+24E'+13s+1781b .
$$
Now (1), (2) imply \(g\ge2a,\ w\ge\tfrac23m-(X-y)-2E_{G_0}-117b\). Substitute these and \(E_{G_0}\le E'\):
$$
       4i\le6y-11p-4a-6z-3w_2-m/3+2X+28E'+13s+2015b .
$$
Using the lower bounds for i and w2 in (1), then \(E'=X-y-s\), yields
$$
\begin{split}
12a+11p-6y+2z+3w_2+m/3&\le2X+28E'+33s+2295b,\\
24a+26p-9y+2z-5m/3&\le8X+28E'+33s+3906b,\\
24a+26p+19y+2z-5m/3&\le36X+5s+3906b .
\end{split}
$$
Finally substitute p≥u−y−a−47b:
$$
                \boxed{36X+7y+2a+5s+\tfrac53m-2z
                                                  \ge26u-5128b.} \tag{N}
$$
This prices the actual triangle contacts, the paired occupancy, and the nontriangle inactive exits simultaneously. It does not assume R vertices have bounded degree or that all triangle-bearing sites are cubic.

## 7. Retain the true inactive count in the joint W3 estimate

Previously the U constraint in Pass 725 replaced z by its lower bound. We now keep z in the original joint W3/Z0 cross estimate of Pass 722 §4. Subtract \(2z\) for the distinct inactive Z0 site set, and the already proved \(2|W_3|-68b-3s-2E_{G_0}\) non-P extra incidences at W3 beyond its ordinary isolated services. Together with \(|W_3|\ge2m/3-(X-y)-101b\), this gives
$$
 e(P,Y')\le 5X-2y-3p-2a-2z-\tfrac43m+275b.
$$
The exact P degree identity and removed-edge bound therefore yield
$$
 2e(P_0)\ge5p+2a+2z+\tfrac43m-5X+2y+s-614b.
$$
Compare Pass 723's endpoint cap before eliminating z,
$$
               2e(P_0)-\tfrac23m\le X-p-z+125b.
$$
So \(6p+2a+3z+\tfrac23m\le6X-2y-s+739b\); substitute p lower:
$$
               \boxed{6X+4y+4a-s-\tfrac23m-3z\ge6u-1021b.}     \tag{U}
$$
The two actual recipient deficits are still disjoint, and the raw variable z now participates in the final joint constraint instead of being separately eliminated from each inequality.

## 8. Exact nonnegative certificate crossing density 1.3

Multiply the following inequalities by the listed nonnegative integers:
* \(X-y\ge0\) by 10;
* \(X-y-s\ge0\) by 84;
* \(z-a+s\ge-34b\) by 74, from (1);
* (U) by 20;
* (G) by 5;
* (N) by 12.

The coefficients of y,a,s,m,z cancel exactly. The result is
$$
                              736X\ge442u-88532b.
$$
Thus by the exact degree identity,
$$
                  e_H(U)\ge \frac{957}{736}u-
                               \left(\frac{88532}{1472}+3\right)b
                           \ge\frac{957}{736}u-64b.
$$
Consequently
$$
             e_H(U)\le(957/736-\alpha)u
                   \ \Longrightarrow\ |N_H[U]|\ge(1+\alpha/64)u.
$$
In particular at density exactly 13/10 the new explicit increment is at least \(1/235520\) of the region order, since \(957/736-13/10=1/3680\). For any actual ball before its eccentricity, this is an increment in its next sphere. The fixed-factor theorem remains conditional on the density premise. Its conceptual advance is the all-degree triangle-occupied-receiver obstruction: even high-degree sites pay for compressed volume through real length-eight supports; maximal disjoint matchings count repeated labels without pretending those paths are already independent.

[Deterministic controls](check_pass_726.js), [receipt](check_pass_726.txt) verify the true power-eight route layouts, maximal matchings with repeated labels, and final integer coefficient cancellation. These are synthetic structural and arithmetic checks, not a census, independent Lean proof, or unrestricted solution. Radius≥6, the remaining five p5 arrangements and unrestricted vertex/circumference ceilings are unchanged.

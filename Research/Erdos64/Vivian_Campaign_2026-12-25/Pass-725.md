# Pass 725 — high-degree service matching and a genuine five-site obstruction

1 January 2027 UTC. **Erdős #64 remains OPEN.** We improve the mixed isolated and paired-service machinery of [Pass 724](Pass-724.md) in three respects: matching actual active service recipients without any maximum-degree hypothesis, eliminating inactive contacts into paired endpoint receivers by a real length-four alternative service, and bounding the remaining inactive interface by a physical five-site path obstruction and its occupied degree budget. The resulting fixed-expansion density threshold is
$$
                        \boxed{e_H(U)\ge {421\over324}|U|-61|\partial U|.}
$$
This is approximately 1.299383, up from 1233/952. More importantly, the new projection argument removes a source of artificial high-degree loss, and the alternating five-site obstruction explicitly classifies how the remaining inactive sites can compress. An unrestricted exponential radial growth or absolute order bound does not yet follow.

## 1. Setup and preserved hypotheses

As in Passes 720–724, H is a true order minimum in the full or one-defect class, edge-minimized after minimizing order. U is any nonempty proper induced vertex set, u=|U|, B its external vertex boundary, b=|B|≥1. Write y=|Y| for its high internal-degree set, \(a=t_0\) for its isolated T sites, P for the actual paired-served high set of order p, and Y'=Y\P. Let
$$
 X=\sum_Y(d_U-2),\quad s=\sum_P(d_U-3),\quad
 E'=X-y-s,\quad D=\sum_L(2-d_U).
$$
We retain \(X\ge y,\ s\ge0,\ E'\ge0,\ D\le6b,\ p\ge u-y-a-47b\), and \(e_H(U)=u+(X-D)/2\). As in Pass 722, P0 is the surviving paired core after the bounded deletion F (at most 18b sites); its components are paths of orders one, two and three. Write m=m3 for the total order of the three-vertex paths. We use the previously proved deletion and incidence bounds
$$
 e(P)-e(P_0)\le152b,\qquad e(P,Y')\ge p+s-m/3-339b.
$$
The latter follows from Pass 722 (6), (8), independent of any estimate on isolated-service inactive sites. Let G0 be the ordinary isolated-T served high recipients, Z0 those with no P-neighbor, \(g=|G_0|,\ z=|Z_0|\). We retain \(g\ge2a-29b\). Their own service paths to B have length two; the ordinary paired services have length two through their own T site or length three through both actual paired T sites. Distinct paired starts have distinct own T sites. All projections use actual private open supports of equal power length; true minimum order implies at most 2b projected edges on B.

## 2. Replace the high-P exclusion by a maximal physical matching

Previously, isolated-service sites whose recipients had only high-degree P neighbors were discarded at a cost of up to 3s. We can avoid this discard altogether when both recipients have a P-neighbor.

For each ordinary isolated T site whose two G0 recipients both have some P-neighbor, choose one P-neighbor at each recipient. The two chosen P vertices must be distinct: a common P vertex adjacent to both recipients would form a real square with their path through the isolated T site. Form a multigraph on P whose edges represent these actual chosen pairs; no identification of underlying physical sites is made.

Choose a maximal matching of M such pairs. For a pair of distinct P endpoints, use their length-two paired services, their two actual edges to the two distinct isolated G0 recipients, and the length-two connection through the actual isolated T site. The resulting physical path has length eight. Matched endpoints are distinct, different isolated sites have different G0 recipients by the unique-incidence property, and own paired T services are disjoint even when their starts are paired mates. Hence every matching edge supplies one private path; \(M\le2b\).

Because the multigraph matching is maximal, each edge meets its matched endpoint set. A P vertex of internal degree d can appear as a chosen endpoint at most d−1 times, because it has one mandatory paired T edge. For the at most 2M matched P endpoints, the sum of these budgets is ≤4M+s; subtract the M actual matched edges counted twice. The number of good both-active isolated sites is at most
$$
                              3M+s\le6b+s.                     \tag{1}
$$
This bound applies regardless of the maximum degree: genuine excess is paid only once, not at three times its value. At most 28b isolated T sites are bad (lack two ordinary G0 recipients, including the possible defect); the remaining non-both-active sites use distinct Z0 recipients. It follows that
$$
                                  \boxed{z\ge a-s-34b.}         \tag{2}
$$

Define I⊂Z0 as in Pass 724: its ordinary isolated T site has a distinct active G0 mate with a cubic-in-U P-neighbor. Denote its order by i. The at least \(2a-29b-z\) active G0 endpoints lose at most 28b endpoints on bad sites (at most one good endpoint per bad site), at most \(2s+12b\) on the both-active sites from (1), and at most 3s high-only active endpoints on the remaining mixed sites. The last count is the genuine high-P adjacency bound \(d_U-1\le3(d_U-3)\) for \(d_U\ge4\); a mixed site's high-only active endpoint needs one such edge. The exclusions give
$$
                                  \boxed{i\ge2a-z-5s-70b.}      \tag{3}
$$

## 3. Propagate the improved isolated budget into W2 and the residual P count

Let W2 be the Y' recipients of eligible endpoints in residual P2 and P3 components, and \(w_2=|W_2|\). The old actual degree identity
$$
 e(P,Y')\le3(y-p)+E'-2a+5b-2z
$$
from Pass 722, together with (2), gives
$$
 2e(P_0)\ge5p-2y+4a-X-412b.                                    \tag{4}
$$
Indeed, replace \(z\) by \(a-s-34b\), use \(2e(P)\ge2p+s-35b-e(P,Y')\), and subtract at most 304b in twice the removed edge count. In particular the explicit high-P excess cancels. Pass 723's endpoint census (and \(2e(P_0)=m_2+4m/3\)) then proves
$$
                          w_2\ge5p-y+4a-2X-2m/3-537b.          \tag{5}
$$
Use Pass 724 §2's cubic incidence bounds on W2 and on other non-Z0 receivers. The same inequalities, without any new assumptions on high degrees, yield
$$
             e(P,Y')\le2(y-p-z)-w_2+82b+E'+3s.
$$
Insert the retained cross lower bound and (5), obtaining
$$
                    \boxed{2z\le3X+2y+s-8p-4a+m+958b.}         \tag{6}
$$

The joint W3 and Z0 degree-budget argument from Pass 722 (14) is also improved by precisely 4s, since (2) increases the lower bound on z by 2s. Its new cross upper bound is
$$
 e(P,Y')\le5X-2y-3p-4a-\tfrac43m+2s+343b.
$$
Therefore \(2e(P_0)\ge5p+4a+\tfrac43m-5X+2y-s-682b\).
On the other side, Pass 723's exact endpoint census before inserting z is
$$
             2e(P_0)-\tfrac23m\le X-p-z+125b
                                  \le X-p-a+s+159b.
$$
Compare the two, substitute \(p\ge u-y-a-47b\), round upward, and obtain
$$
                     \boxed{9X+6y+\tfrac32a+3s-m\ge9u-1685b.}  \tag{U}
$$

## 4. Triangles and a genuine four-edge paired service

Use \(N=Y'\setminus G_0\), \(W=W_2\cap N\) and \(R=N\setminus W\), with their corresponding orders n,w,r. Set \(J\subset I\) to be those inactive mixed sites having an actual direct edge to their active isolated-T mate. This is a genuine triangle, giving each J site a length-three service to B via its active mate and isolated T site. Write j=|J|. The distinct I sites have distinct isolated T anchors, hence their triangles have disjoint supports.

First, if a site in N has at least two cubic-in-U J neighbors, choose two. Their length-three services with the actual two-edge path through that site yield length eight. Every cubic J site has only one internal edge beyond its two triangle edges; across different selected receivers the supports are therefore entirely private. At most 2b such receivers exist. Extra cubic incidences are at most \(4b+E_N\), and high J incidences to N are at most \(2E_J\), since \(d_U-2\le2(d_U-3)\) at high sites. The same proof applies to any chosen subset S⊂N:
$$
                        e(J,S)\le|S|+4b+E_S+2E_J.             \tag{7}
$$

We now extend the paired service available to every eligible endpoint a (not the isolated-site count a in the formulas). For a P2, traverse its one actual residual edge to its partner, then the partner's length-three service. For a P3, traverse the two residual edges to the opposite endpoint, followed by that endpoint's own length-two service. Both produce an actual length-four path from the original eligible endpoint to B.

For every W receiver with a cubic I-neighbor z, choose such a z and one eligible P endpoint at the receiver. The path from B along z's own length-two isolated service, the edge from z to the W receiver, the edge to the eligible endpoint, then its just described length-four service is an actual length-eight path. Since z is cubic with one mandatory isolated service, it occurs in at most two chosen paths. Each residual P2/P3 component has at most two eligible ends and each eligible end has its unique receiver; thus the P-core portion creates at most one conflict per path. The chosen end-to-service-start map is injective, so a paired T service pair occurs in at most two candidates. This creates at most one further conflict. Finally the I service sites conflict only at the same inactive I site, at most one more. The W receivers are distinct and outside G0 and P. Conflict degree≤3, hence at most 8b receivers in W have a cubic I-neighbor. Their cubic incidence budget costs at most \(24b+E_W\), and high I vertices have at most \(3E_I\) incidences beyond their own mandatory T sites. Thus
$$
                         \boxed{e(I,W)\le24b+E_W+3E_I.}         \tag{8}
$$
This is stronger than merely subtracting one occupied P edge at these receivers. Direct inactive exits into paired endpoint receivers essentially vanish in the boundary-free, excess-free regime.

We also require a related triangle contact count. The active mates h of J sites are distinct G0 recipients outside Z0. If such an h lies in W2, choose its actual eligible P endpoint, not necessarily the P-neighbor previously chosen to license I. Use h's length-three triangle service \(h,z,T,B\), the edge h-to-eligible-endpoint, and that endpoint's length-four service; total length eight. Different h use distinct triangles, distinct chosen eligible ends, at most two candidates per residual P component, and at most two per T service pair. A conservative conflict degree bound seven suffices (indeed the preceding bounds give at most two here). Thus at most 16b such h lie in W2. Counting their actual disjoint G0 recipients together with Z0 gives
$$
                          \boxed{j\le g-z-w_2+w+16b.}          \tag{9}
$$

## 5. Genuine alternating five-site obstruction in the remaining interface

Consider only the actual bipartite subgraph of I-to-R edges. Choose a maximal vertex-disjoint family of length-four paths with vertex types I-R-I-R-I. Each path has two distinct I endpoints; append their own length-two isolated services. Distinct I sites have distinct isolated service anchors, neither anchor is a high vertex of the path, and the selected interiors are disjoint. The resulting physical routes have length eight. Hence there are at most 2b paths in the family. Delete their at most 6b I and 4b R vertices. The number of deleted actual bipartite edges is at most \(24b+E_{\mathrm{del}}\), since I sites have internal degree beyond their mandatory T edge at most two plus excess and R sites at most three plus excess. The deleted excess is confined to I and R.

In the residual bipartite graph, let R1 be the vertices of degree one and R2 those of degree at least two. Each remaining I vertex has at most one R2 neighbor: if it had two, their other I neighbors must be distinct (otherwise there is a square), giving another I-R-I-R-I path contrary to maximality. Thus the I\J sites contribute at most i-j actual incidences into residual R2. Triangle-site J incidences into R2 are bounded by (7), at most \(|R_2|+4b+E_R+2E_J\). The residual R1 vertices each contribute one incidence. Restore the deleted edges to find
$$
                  e(I,R)\le i-j+r+28b+E_R+2E_J+E_{\rm del}.
$$
Combine with (8), noting \(E_R+E_W=E_N,\ E_{\rm del}\le E_I+E_R,\ E_J\le E_I\), so all actual excess on the right is at most \(6E'\). We obtain
$$
                            e(I,N)\le i-j+r+52b+6E'.            \tag{10}
$$

Pass 724 (6) bounds the cross-isolated-anchor I-to-G0 edge count by \(28b+E_{G_0}\), and there are at most 35b other exceptional incidences. Every I site has at least two remaining incidences after its unique ordinary T edge, of which at most one is its direct mate edge and that occurs exactly at J. Hence
$$
                         2i\le j+91b+2E_{G_0}+e(I,N).          \tag{11}
$$
Combine (10) and (11) to cancel the triangle count rather than charging the same triangle twice:
$$
                                  i\le r+143b+8E'.             \tag{12}
$$

Let W3 be the recipients of eligible P3 ends, so W3⊂W2. The productive P3 bound from Passes 721–722 gives
$$
             |W_3\setminus G_0|\ge\tfrac23m-(X-y)-2E_{G_0}-117b .
$$
Since \(r=n-w\le y-p-g-|W_3\setminus G_0|\), we have
$$
                         r\le X-p-2a-2m/3+2E_{G_0}+146b.
$$
Together with (3), (12) and (6) this gives
$$
\begin{split}
2a-z-5s-70b &\le X-p-2a-2m/3+289b+10E',\\
8a+2p+4m/3 &\le22X-20y-10s+2z+718b,\\
12a+10p+18y+m/3 &\le25X-9s+1676b.
\end{split}
$$
Using the same p inequality gives the first new mixed-interface constraint
$$
                    \boxed{25X-8y-2a-9s-m/3\ge10u-2146b.}     \tag{G}
$$
The key combinatorial point is the actual five-site path: sustained inactive contacts to well-used receivers cannot simply be piled up without manufacturing a power-eight projection.

## 6. Deduct P occupation even at the unmarked receivers

The preceding estimate did not yet count the P incidence already demanded at R. Restrict the W2 collision estimate of Pass 724 to \(G_0\cup W\); the cubic budget is two per site of G0 outside Z0 and W2, and one per W2 site, with total exception cost≤82b+E' and high P contribution≤3s. Thus
$$
 e(P,G_0\cup W)\le2(g-z)-w_2+2w+82b+E'+3s .
$$
The actual total cross lower bound from §1 then demands
$$
                 e(P,R)\ge p-2g+2z+w_2-2w-m/3-E'-2s-421b.
$$
At these R recipients, the actual I-edge capacity is at most \(3r+E_R-e(P,R)\), because P and I are disjoint. Combine this with (8), substitute \(r=y-p-g-w\), and use \(E_N+3E_I\le3E'\):
$$
             e(I,N)\le3y-4p-g-w-2z-w_2+m/3+4E'+2s+445b.
$$
Insert in (11), followed by (9) to eliminate j:
$$
               2i\le3y-4p-3z-2w_2+m/3+6E'+2s+552b.
$$
Thus using (3), (2) and (5), respectively,
$$
\begin{split}
4a+4p-3y+z+2w_2-m/3 &\le12s+692b+6E',\\
13a+14p-5y-5m/3 &\le4X+13s+1800b+6E',\\
13a+14p+y-5m/3 &\le10X+7s+1800b .
\end{split}
$$
Substitute the p lower bound to obtain the second new mixed-interface constraint
$$
                    \boxed{10X+13y+a+7s+5m/3\ge14u-2458b.}    \tag{J}
$$
This is a distinct physical occupancy argument: the W2 and R labels cannot simultaneously serve as a free bank of inactive exits and carry their compulsory P adjacencies.

## 7. Explicit nonnegative certificate

Multiply \(X-y\ge0\) by 45, \(s\ge0\) by 10, (U) by 6, (G) by 7 and (J) by 5. All terms in y,a,s,m cancel, leaving
$$
                              324X\ge194u-37422b .
$$
Hence \(X\ge97u/162-(37422/324)b\); using \(D\le6b\) in the exact degree identity yields
$$
             e_H(U)\ge {421\over324}u-
                       (37422/648+3)b
                     \ge {421\over324}u-61b.
$$
Consequently if \(e_H(U)\le(421/324-\alpha)u\) for fixed \(\alpha>0\), then
$$
                         |N_H[U]|\ge(1+\alpha/61)u.
$$
For an actual proper ball this is its next sphere increment, giving true multiplicative growth while the density premise remains satisfied. The theorem does not force all radial balls to satisfy that premise.

[Deterministic controls](check_pass_725.js), [receipt](check_pass_725.txt) check the all-degree matching accounting, the genuine four-edge alternate services, the five-site path obstruction, and the exact nonnegative arithmetic certificate. These are synthetic geometry and combinatorial controls, not a census or an end-to-end Lean check. Radius≥6, five p5 arrangements and the unrestricted vertex/circumference ceilings are unchanged. The next task is to transfer the same genuine service accounting to the denser core, including arbitrary sequences of already occupied receiver sites.

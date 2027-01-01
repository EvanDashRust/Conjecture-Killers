# Pass 724 — mixed isolated-service anchors and the nonpaired interface bill

1 January 2027 UTC. **Erdős #64 remains OPEN.** We strengthen [Pass 723](Pass-723.md) in two independent ways. First, the repaired mate-route construction controls *all* cubic P incidences at an eligible endpoint receiver, not just the eligible ones. Second, a mixed inactive/active isolated service pair has a genuine five-edge outward route, so a single edge to another isolated-service receiver makes a power-eight route. Charging these mixed edges and the already occupied P3 recipients to the same physical degree budget yields
$$
                \boxed{e_H(U)\ge {1233\over952}|U|-56|\partial U|.}
$$
This raises the explicit fixed one-step expansion threshold from \(31/24\) to \(1233/952\approx1.295168\). Arbitrarily dense radial balls and the unrestricted problem remain open.

## 1. Retained setup and licenses

Work in the same actual true order-minimum H, edge-minimized secondarily, in the full or one-defect class. Let U be any nonempty proper induced set, u its order, B its external vertex boundary, b=|B|≥1. Retain Passes 721–723 notation: Y is the high internal-degree set, y=|Y|, \(t_0\) counts isolated T sites, P the paired-served high set, p=|P|, Y'=Y\P; \(X=\sum_Y(d_U-2)\), \(s=\sum_P(d_U-3)\) and \(E'=X-y-s=\sum_{Y'}(d_U-3)\). The original degree minima and actual services yield
$$
0\le s\le X-y,\quad p\ge u-y-t_0-47b,\quad
e_H(U)=u+(X-D)/2,\quad D\le6b.
$$
Residual P0 is obtained by deleting the actual F of order≤18b; its components are isolated vertices, edges and P3s, whose total vertex counts are \(m_2,m_3\) for edges and P3s respectively. Pass 722 proved
$$
2e(P_0)=m_2+\tfrac43m_3,\qquad e(P)-e(P_0)\le152b,
$$
and in particular
$$
\begin{split}
2e(P_0)&\ge5p-2y+4t_0-X-4s-412b,\\
e(P,Y')&\ge p+s-m_3/3-339b. 
\end{split}                                                     \tag{1}
$$
The second inequality is from the exact P incidence identity (Pass 722 (8)) and its upper bound (6). The ordinary paired T services have length two through their own T site or length three through both paired T sites. G0 and Z0 denote the ordinary unique isolated-T served high recipients and the subset without P adjacency, respectively; set \(g_0=|G_0|,z_0=|Z_0|\). Pass 722 (7) gives
$$
                g_0\ge2t_0-29b,\qquad z_0\ge t_0-3s-34b.         \tag{2}
$$
Projection always uses open-interior-disjoint actual paths of one common power length; coincident exterior endpoints or duplicate pairs would already form forbidden cycles, and every dyadic projected cycle lifts. True minimality gives at most \(2b\) private length-eight routes on B. We do not assume the resulting arbitrary actual graph is cubic.

## 2. All cubic incidences into an eligible P2 or P3 receiver

Let W2 be the set of Y' recipients of eligible endpoints of P2 and P3 components, with eligibility exactly as Pass 723 (induced degree three, one ordinary T-pair site, one residual P edge, no removed or exceptional neighbor, hence exactly one further Y' neighbor). The previous endpoint census gives
$$
 |W_2|\ge m_2+\tfrac23m_3-(X-y)-125b.
$$
Substituting (1) and the exact residual edge count:
$$
             |W_2|\ge5p-y+4t_0-2X-4s-\tfrac23m_3-537b.          \tag{3}
$$

Now take every W2 recipient z with at least two cubic-in-U P-neighbors. Pick one eligible neighbor a and another cubic P-neighbor c. If not service mates, their length-three services with a-z-c give a genuine length-eight route. If mates, a cannot be a P3 end, since the actual two-edge P3 path and their common receiver form a square. It is a P2 end; its residual partner d is distinct from c (adjacent mates form a square using their T-pair). Use d's length-three service, the actual d-a-z-c path, and c's length-two service. The service starts d and c are not mates, and the open support is simple. Here c need not itself be eligible, or even belong to P0.

Each P vertex can appear as a or c in at most two candidates, because each such vertex is cubic within U and has its mandatory T-pair neighbor. It can appear once more as a repaired P2 partner d: its unique actual P2 partner, if eligible, has only one recipient. Thus a route's at most three P vertices cause conflicts with at most six other candidates. Each service pair can be used in at most six candidates (two possible service starts, at most three appearances each); two distinct pairs cause at most ten further conflicts. The actual receiver vertices are distinct and disjoint from P and T. Therefore conflict degree≤16, and an independent seventeenth projects onto B. The number of such W2 collision receivers is at most 34b.

For comparison, at any Y' receiver with at least three cubic P neighbors, choose two which are nonmates, possible because mates form a partial matching. Their length-three services and two-edge connection through that receiver form a length-eight route. Each cubic P start can occur in at most two candidates, so each T pair occurs at most four times, and conflict degree is at most six. Hence the number of such receivers is at most 14b.

At W2, there is at least one cubic P-neighbor, and all additional cubic incidences cost at most \(68b+E_{W_2}\) by the first collision count. At sites of \(Y'\setminus(W_2\cup Z_0)\), at most two cubic P incidences are free; the excess costs at most \(14b+E_{Y'\setminus(W_2\cup Z_0)}\) by the second count. The high excess terms are on disjoint site sets. High-degree-in-U P vertices contribute to Y' at most 3s incidences, since each has one mandatory paired T edge and \(d_U-1\le 3(d_U-3)\). W2 and Z0 are disjoint by definition. Summing actual incidence budgets, 
$$
 e(P,Y')\le2(y-p-z_0)-|W_2|+82b+E'+3s.
$$
Together with (1) and (3), this yields the strengthened isolated-inactive cap
$$
           \boxed{2z_0\le3X+2y+5s-8p-4t_0+m_3+958b.}           \tag{4}
$$
Comparing it with (2) and substituting the p lower bound gives
$$
               \boxed{3X+10y+2t_0+11s+m_3\ge 8u-1402b.}        \tag{A}
$$

## 3. Mixed isolated pairs have an actual five-edge service

Define I⊂Z0 as follows: z∈I if its unique ordinary isolated T site a has two G0 recipients, namely z and h; z has no P-neighbor, while h has a cubic-in-U P-neighbor q. Choose one such q per mixed pair. This creates a real five-edge service \(z,a,h,q,c,x\), where c is q's own ordinary paired T site and x∈B. The other available service at z has length two through a directly. These are physical alternatives, not independent services at the same vertex.

There is at most one inactive I site on a mixed pair. Count active G0 endpoints (those outside Z0); there are at least \(2t_0-29b-z_0\). Of the at most 28b bad isolated T sites lacking two ordinary G0 recipients (Pass 721 §4), each has at most one such counted endpoint. Among good pairs with any active high-only recipient (no cubic P neighbor), the active endpoints lost are at most twice the number of high-only recipients. The latter number is at most 3s by the P degree budget, so the cost is at most 6s. Finally good pairs with two active recipients both having cubic P neighbors number at most 6b by Pass 722 (7)'s actual length-eight bank; discard their at most 12b endpoints. Each remaining active endpoint is the mate of a distinct I site, giving
$$
                     \boxed{|I|\ge2t_0-z_0-6s-70b.}             \tag{5}
$$
The factor two in the high-only exclusion covers both endpoints on a single pair rather than charging a second high excess independently.

An edge zw with z∈I, w∈G0 lying on a *different* isolated T site makes a length-eight physical route. Let the isolated T service site of w be a'. Use its ordinary two-edge service from B to w, w-z, then the five-edge service at z. Distinct isolated T sites mean both G0 recipient pairs and both T sites are disjoint, and q and q's own paired T site are separate from them. The total length is \(2+1+5=8\). If z,w are themselves both in I, choose either orientation.

Define a multigraph on the real ordinary isolated T anchors by retaining an edge for each actual edge of this type, between the two distinct underlying isolated T sites. Choose a maximal matching of M of these edges, carrying their actual endpoints. Disjoint matching anchors make all G0 and isolated T interiors private. Cubic q can occur at most twice because each appearance uses its edge to a distinct active mixed mate h; even when two q are service mates their length-two services have distinct own T sites. Thus a conflict thinning by at most a factor two makes the routes fully private, and \(M\le4b\).

Each anchor has at most two good recipients, with total actual incidence budget beyond their own isolated T edge at most four plus their true high degree excess. Since a maximal matching covers every multigraph edge by its endpoints, paying at most eight per matching edge plus true excess and subtracting at least the matched edges counted twice gives
$$
\boxed{\#\{\text{actual cross-anchor edges from I to G0}\}
                    \le7M+E_{G_0}\le28b+E_{G_0}.}              \tag{6}
$$
The counted edges are actual unordered edges, including possible edges between two inactive I sites; there is no claim about disjointness before matching. A direct edge to the same isolated T anchor's active mate is allowed and is not counted by (6).

## 4. Occupied non-G0 recipients are not free escape volume

Every site of I has two or more induced-U incidences besides its unique ordinary isolated T site; none can lead to P. At most one leads directly to its own active mate. All other incidences into G0 cost at most twice (6), because an edge between two I sites is counted at both endpoints. Incidences into L, long T, or a skipped defect cost at most 35b, as in the earlier P eligibility bounds. There are no other ordinary small-T neighbors of I.

The remaining incidences must meet actual high sites \(Y'\setminus G_0\). These have a total degree budget of \(3(y-p-g_0)+E_{Y'\setminus G_0}\). Let W3 denote the Y' recipients of eligible residual P3 ends, as in Pass 722, so \(W_3\subseteq W_2\). Each site in \(W_3\setminus G_0\) already spends an edge to P, disjoint from any I-to-site incidence. Subtract these occupied incidences from the non-G0 degree budget. Write \(E_G=E_{G_0}\) to make its actual excess explicit:
$$
\begin{split}
2|I|&\le |I|+56b+2E_G+35b\\
&\quad+3(y-p-g_0)+E_{Y'\setminus G_0}-|W_3\setminus G_0|,\\
 |I|&\le2X+y-3p-6t_0-2s+178b-|W_3\setminus G_0|.
\end{split}                                                     \tag{7}
$$
In the second line we used \(2E_G+E_{Y'\setminus G_0}\le2E'\) and (2). This does not subtract a P incidence from an I incidence, since I is wholly in Y', with no P-neighbor.

Pass 722 §4 and Pass 721 §5 establish
$$
 |W_3|\ge\tfrac23m_3-(X-y)-101b,\qquad
 |W_3\cap G_0|\le2k_{\rm prod}\le16b+2E_G,
$$
where productive P3s have a real eligible or other endpoint contact to G0, and their private length-eight services bound \(k_{\rm prod}\le8b+E_G\). The two expressions imply both
$$
 |W_3\setminus G_0|\ge\tfrac23m_3-(X-y)-2E_G-117b,
$$
and, using its upper bound \(y-p-g_0\),
$$
 \boxed{\tfrac92X-\tfrac32y-\tfrac32t_0-3s-m_3
                                      \ge\tfrac32u-290b.}      \tag{B}
$$
The latter follows first as \(m_3\le(3/2)(3X-2y-p-2t_0-2s)+219b\), then from the p lower bound.

Inserting the lower estimate for \(|W_3\setminus G_0|\) into (7), and using \(E_G\le E'\), gives
$$
                    |I|\le5X-2y-3p-6t_0-4s-\tfrac23m_3+295b.
$$
Compare with (5), double, and then use the *same* upper cap (4) on z0:
$$
\begin{split}
8t_0+3p+2y+\tfrac23m_3&\le5X+z_0+2s+365b,\\
20t_0+14p+2y+m_3/3&\le13X+9s+1688b.
\end{split}
$$
Finally substitute p≥u−y−t0−47b:
$$
          \boxed{13X+12y-6t_0+9s-m_3/3\ge14u-2346b.}            \tag{C}
$$
The shared P3 recipient subtraction is crucial. Without it, this separate mixed bank would be weaker.

## 5. Exact certificate and fixed-factor growth

Retain Pass 723 (U)
$$
             9X+6y+\tfrac32t_0+12s-m_3\ge9u-1685b.             \tag{U}
$$
Multiply \(X-y-s\ge0\) by 1530; (U) by 16; (A) by 135; (B) by 112; and (C) by 21. All nuisance terms cancel exactly, including the signed residual-P3 count:
$$
             2856X\ge1686u-297976b.
$$
Consequently
$$
 e_H(U)=u+(X-D)/2\ge\frac{1233}{952}u-
                 \left(\frac{297976}{5712}+3\right)b
             \ge\frac{1233}{952}u-56b.
$$
Hence for any fixed \(\alpha>0\), every induced region with \(e_H(U)\le(1233/952-\alpha)u\) satisfies \(|N_H[U]|\ge(1+\alpha/56)u\). For an actual proper ball, the neighborhood increment is exactly its next sphere. At the previous density threshold 31/24, this now gives growth by at least \(5/79968\) of the ball's order.

The new structural charge survives unbounded maximum degree: arbitrarily many inactive mixed service sites cannot use a small set of other isolated-service receivers for their spare internal connections. Most must either have their direct mate edge (a physical triangle) or use non-G0 sites. Those non-G0 sites themselves pay for actual productive P3 attachments; that budget is not free. A next analytic target is to count collisions from the triangle-bearing inactive sites specifically, using their available length-three alternative services. The above theorem still does not bound the density of an arbitrary ball from above, so does not give an unrestricted exponential radius-to-order law.

[Deterministic controls](check_pass_724.js), [receipt](check_pass_724.txt) test genuine eight-edge route layouts, maximal anchor matching incidence bounds, and the exact nonnegative certificate. These are synthetic geometry/algebra checks, not a graph census or Lean theorem. Radius≥6 and the five remaining radius-six row-five arrangements are unchanged; no unrestricted vertex/circumference ceiling or solution.

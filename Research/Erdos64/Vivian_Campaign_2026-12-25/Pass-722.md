# Pass 722 — density \(9/7\) by controlling removed high sites and joint interface deficits

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 721](Pass-721.md) obtained an explicit fixed-layer factor for actual induced regions below density \(189/148\), by paired and isolated service projections. Here we close an important high-degree bookkeeping loophole: the small set deleted to obtain a residual matched-path forest could contain a few extremely high-degree sites. Instead of charging their entire degree excess, we project their genuine length-four connections to the boundary and pay only linearly in boundary size. Separately, we combine two disjoint deficits at the nonpaired high sites rather than treating them independently. The resulting bound is
$$
                            e_H(U)\ge \frac97|U|-51|\partial U|.
$$
Thus the fixed expansion regime reaches all induced sets with a fixed density gap below \(9/7\approx1.285714\). It still does not encompass arbitrary radial balls.

## 1. Licenses and the claimed theorem

Let H be a true minimum in the full or one-defect class, **edge-minimized after minimizing order**. We use this last condition here: every edge of H has an endpoint of original degree at most three. Removing an edge whose two endpoints both have higher degree would preserve the required degrees, dyadic avoidance, and the order; this contradicts the secondary minimization. Every ordinary vertex has degree at least three, with at most one original genuine bivalent defect. H is connected. As in the earlier passes, the equal-power route projection gives a simple smaller dyadic-free graph on actual labels, with no subgraph of minimum degree three, so at most twice as many edges as labels. All route banks below have one common power length per projection.

For every proper nonempty induced U, let \(u=|U|\), \(B=\partial U=N_H(U)\setminus U\), and \(b=|B|\ge1\). We claim
$$
             \boxed{\displaystyle e_H(U)\ge(9/7)u-51b.}       \tag{1}
$$
Hence for any fixed \(\alpha>0\)
$$
     \boxed{ e_H(U)\le(9/7-\alpha)u
       \quad\Longrightarrow\quad
                  |N_H[U]|\ge(1+\alpha/51)u .}                \tag{2}
$$
For example at density 1.28 (=32/25), \(\alpha=1/175\), so the next-layer expansion is at least a fraction \(1/8925\). This is an absolute elementary constant independent of ambient order, not a bound involving an unevaluated path-comparison theorem.

Retain the notation of Passes 720–721: L,T,Y are the sets of internal degree ≤1, =2, and ≥3. Their relevant orders are l,y; T is partitioned into isolated, paired, and long components with site counts \(t_0,t_1,t_\ell\). Put
$$
           X=\sum_{z\in Y}(d_U(z)-2),\quad
           D=\sum_{z\in L}(2-d_U(z)),\quad y\le X.
$$
The exact relation is \(e_H(U)=u+(X-D)/2\). Write P for the paired-served high set, and p for its order. Its sites have precisely one ordinary small-T neighbor in an ordinary pair, giving actual length-three services to exterior labels through that pair, with mate conflicts only within the original T-pair. Define \(s=\sum_{z\in P}(d_U(z)-3)\), so \(0\le s\le X-y\), and the complementary high-set excess is \(X-y-s\). Recall the previously proved bounds
$$
                 l\le3b,\quad t_\ell\le15b,\quad D\le6b,
          \qquad p\ge t_1-29b\ge u-y-t_0-47b.                 \tag{3}
$$
All original defect exclusions and actual repeated small-T contact costs were included in these bounds.

By Pass 720 a maximal vertex-disjoint family of length-two paths in H[P] with nonmated endpoints contains at most \(6b\) paths (their length-three services extend them to private length-eight paths after a degree-two conflict thinning). Delete its path vertex set F, of order≤\(18b\), and put \(P_0=P\setminus F\). Every residual component of \(H[P_0]\) is an isolated vertex, an edge, or a three-vertex path whose two endpoints are genuine service mates. Otherwise a two-edge path with nonmated ends would survive, or an actual square/octagon is already present. Let \(m_3\) be the total order of three-vertex components in this residual set.

## 2. The true removed high sites can be charged to the boundary, not their degree excess

Previous estimates paid every edge of H[P] touching F by
\(54b+\sum_{z\in F}(d_U(z)-3)\). The second term could remain macroscopic even when b/u tends to zero, since a few removed high vertices may hold a large excess. We now bound this cost by \(152b\), with no excess term.

Let \(F_H\subseteq F\) be its sites of original degree at least four in H. Every P-neighbor of \(F_H\) has original degree at most three by edge minimality. Since a P site is in Y (induced degree at least three), it is then exactly cubic both in H and within U. It has one mandatory ordinary small-T paired neighbor, hence at most **two** P-neighbors in \(F_H\). Also \(F_H\) is independent by the same edge-minimality property. For every P site z adjacent to \(F_H\) choose one such neighbor f. This retains at least half of all the actual edges from \(F_H\) to P, interpreted as one chosen edge per distinct cubic site z.

Each chosen z has its real length-three service \(z,a,c,x\) through its own ordinary T-pair to a label \(x\in B\). Thin this family by keeping at least half the sites so that no two chosen sites are service mates (the conflict graph is a matching). The routes
$$
                               f,z,a,c,x
$$
have length four and private open interiors. The interior z sites are cubic and so disjoint from the high endpoint set \(F_H\); the T-pair interiors are private by the thinning. All B labels lie outside U. Distinct routes may share an endpoint in \(F_H\) or B, as allowed by the projection. Applying the power-four projection on the actual label set \(F_H\cup B\) gives
$$
                 e_H(F_H,P)\le 8(|F_H|+b).                    \tag{4}
$$
This is the crucial new control. In particular there is no hidden dependence on the actual degrees of the deleted high recipients. The remaining sites of F have original degree at most three, costing at most three each. Charging all edges of P incident to F (possibly counting some twice is harmless), we obtain
$$
   \boxed{e_H(P)-e_H(P_0)
                  \le8(|F_H|+b)+3|F\setminus F_H|
                  \le8|F|+8b\le152b.}                         \tag{5}
$$
This does not claim that arbitrary high-degree site deletion has a linear cost. The special point is the presence of real paired services at the cubic neighbors **inside P**, with the edge-minimized high-low incidence structure. No high-high adjacency or arbitrary assumed short route has been used.

Since the residual components have order at most three,
$$
                  e_H(P_0)\le |P_0|/2+m_3/6 .
$$
Together with (5) this gives
$$
                        2e_H(P)\le p+m_3/3+304b.              \tag{6}
$$
Unlike the earlier removed-site estimate, this does not contain \(X-y\) or the excess on F.

## 3. A stronger residual P3 count from isolated-service recipients

We reuse the isolated-service construction of Pass 721 with explicit excess tracking. Let \(Y'=Y\setminus P\). Let \(G_0\subseteq Y'\) consist of high sites having exactly one ordinary small-T neighbor, that neighbor being an ordinary isolated T site. They have genuine length-two services to outside labels. A single such T site can serve at most two recipients. The actual multiplicity bound of Pass 719 ensures
$$
                            |G_0|\ge2t_0-29b.
$$
Let \(Z_0\subseteq G_0\) be the recipients having no actual P-neighbor.

We claim, in the refined form needed here,
$$
                             t_0\le |Z_0|+3s+34b.             \tag{7}
$$
Recall the proof. Exclude isolated T sites lacking two ordinary unique high isolated-service recipients (at most \(28b\), by the repeated-incidence count, low recipients, and one defect). Exclude those having a recipient in \(Z_0\), at most \(|Z_0|\) because each such recipient serves only one isolated T site. If a remaining recipient has no degree-three-in-U P-neighbor, its chosen P-neighbor has degree at least four in U. Each such high P site contributes at most \(d_U-1\le3(d_U-3)\) relevant adjacencies since it has one mandatory paired T neighbor. These exclusions therefore cost at most \(3s\), rather than using all of the excess \(X-y\). The remaining T sites each have two recipients, both admitting a cubic-in-U P-neighbor; choose one at each recipient. Those P-neighbors are distinct (otherwise the recipient–isolated-T–recipient path and the two edges to the same P site give a square). Concatenate the two genuine paired length-two services through the P-neighbors, their edges to the two recipients, and the actual two-edge through the isolated T site. This is a length-eight physical route. Each chosen cubic P site can serve at most two such candidates, because one of its three internal edges is its Tpaired adjacency. Thus the service conflict graph has degree at most two. An independent third, projected onto B, gives at most \(2b\) routes; the candidate count is at most \(6b\). This proves (7), including its explicit constants. The outside labels may be shared but all selected open supports are genuinely private.

The actual edge count from P to \(L\cup T\) is at most \(p+35b\), by its one ordinary small-T neighbor and the degree sums of L, long T, and the possible skipped defect. Its total induced-U degree is \(3p+s\), hence
$$
                 2 e_H(P)\ \ge\ 2p+s-35b-e(P,Y').             \tag{8}
$$
Keep the additional \(s\) here; it matters to the final bound.

On the other side, the degree budget of \(Y'\) is \(3(y-p)+(X-y-s)\). At least \(2t_0-2-l\) actual ordinary isolated-T incidences go into \(Y'\): such sites have two nonT neighbors and cannot be ordinary isolated-T neighbors of P, whose unique ordinary small-T neighbor lies in a pair. Possible skipped-defect incidences cost at most two. For each \(z\in Z_0\), its remaining induced-U incidences after the one ordinary isolated-T service neighbor are at least two and none to P, by definition. These incidences are different from those already charged as ordinary isolated-T incidences. Thus
$$
 e(P,Y')\le 3(y-p)+(X-y-s)-2t_0+5b-2|Z_0|.
$$
Insert (7); this gives
$$
                  e(P,Y')\le
                 3(y-p)+(X-y-s)-4t_0+6s+73b .
$$
From (8),
$$
                  2e_H(P)\ge5p-3y+4t_0
                                  -5s-(X-y-s)-108b .           \tag{9}
$$
As in Pass 721, \(m_3\ge6e_H(P_0)-3|P_0|\). But now apply (5) instead of charging the removed high excess:
$$
 \boxed{\displaystyle
               m_3\ge12p-6y+12t_0-3X-12s-1236b .}            \tag{10}
$$
This is a sharper estimate in the regime where a few high sites could otherwise account for almost all the hidden excess.

## 4. Price the eligible P3 recipients and isolated-service deficiencies jointly

We use a second independent estimate on \(e(P,Y')\), with particular attention to not charging the same missing incidence twice.

An endpoint of a residual P3 is eligible, as in Pass 721, if it has induced degree three, no neighbor in L, long T or the skipped original defect, and no Y-neighbor in the removed set F. It then has exactly one actual P3 edge, exactly one ordinary paired T neighbor, and a unique additional neighbor in Y'. The number of ineligible endpoints is at most \(s+89b\): high induced-degree sites in \(P_0\) contribute at most their excess, neighbors into F cost at most \(54b\) plus the induced high excess on F (we may use this conservative earlier bound just for this eligibility count), and the other excluded incidences cost at most \(35b\). The two charged excess sets in P are disjoint.

Let W⊂Y' be the actual recipients of the eligible endpoints. A recipient with at least two eligible endpoints cannot have those two endpoints service mates, because the mates at the ends of a P3 have the actual length-two P3 path between them and meeting the same recipient would form a square. Choose two at each collision recipient, join their two length-three services through that receiver site, and select a private subbank after mate conflict thinning. Each eligible endpoint has a unique recipient, so the conflict graph has degree at most two, exactly as in Pass 721. Thus at most \(6b\) recipients have multiplicity at least two. Their count of incidences in excess of one is at most \(12b+(X-y-s)\), paying genuine excess on Y' but not on P. Since there are \(2m_3/3\) P3 endpoints, this yields
$$
                      |W|\ge\tfrac23m_3-(X-y)-101b .           \tag{11}
$$

We next bound **all** P incidence at these sites W, not just eligible endpoints. Each has an eligible P3 end as one neighbor. If a site in W has some other P-neighbor of induced-U degree three, those two P endpoints cannot be mates: the eligible endpoint's unique mate is the other end of its P3, and having both at the same recipient is the square just excluded. Choose such an additional cubic-in-U P neighbor and form the actual length-eight route via W, using both length-three services. Each P endpoint in these choices appears in at most two selected routes, because a cubic-in-U P vertex already has its paired T incidence and at most two remaining Y-neighbors. Each T-pair service can therefore appear in at most four routes (two choices at each start). A route's two distinct service pairs can jointly conflict with at most six other routes. Select an independent seventh and project length eight, giving at most \(14b\) such recipients. This controls the multiple-cubic-neighbor W sites even when they draw their other P neighbor from a different P3 or from a removed path.

Each W site has at least one cubic eligible neighbor. The total of its *additional* cubic P incidences is therefore at most \(28b+E_W\), where \(E_W=\sum_{W}(d_U-3)\): charge \(d_U-1=2+(d_U-3)\) at the at most \(14b\) multiple-cubic recipients. Additional P incidences from sites of induced degree at least four cost at most \(3s\), by their mandatory paired T edge and \(d_U-1\le3(d_U-3)\). It follows that the total P incidences into W is at most
$$
                     |W|+28b+E_W+3s.
$$
In particular the actual non-P incidences at W number at least
$$
           3|W|+E_W-(|W|+28b+E_W+3s)
                                      \ge2|W|-28b-3s .          \tag{12}
$$
The genuine high-degree excess at W cancels rather than being lost again on both sides.

### Jointly avoid the already charged isolated T incidences

We must not automatically subtract all of (12) from the degree budget on Y', since it may include the ordinary isolated-T incidences previously subtracted. An ordinary isolated-T incidence at W either hits a repeated small-T recipient (total repeated incidence≤24b by Pass 719) or is that recipient's unique ordinary small-T service. In the latter case the site belongs to \(G_0\). Moreover a W site in \(G_0\) arises from an eligible P3 endpoint, so its P3 is productive in the sense of Pass 721: either endpoint is adjacent to \(G_0\). Each productive P3 can have at most two W recipients by uniqueness of its eligible endpoint neighbors. Write \(k_{\rm prod}\) for the number of productive P3s. The length-eight route bank of Pass 721, starting with the isolated T service and ending with the mate's length-three service, gives
$$
                          k_{\rm prod}\le8b+E_{G_0}
$$
where \(E_{G_0}=\sum_{G_0}(d_U-3)\le X-y-s\). Briefly, group one chosen route per productive triple by the isolated T service site on its other end. Different groups are physically private, and a group has at most two recipients, each carrying at most two P edges plus its actual high excess. At most \(2b\) independent group representatives can project. This proves the displayed bound without a maximum degree assumption. Thus the number of ordinary isolated T incidences in W is at most
$$
                  |W\cap G_0|+24b\le2k_{\rm prod}+24b
                                        \le40b+2E_{G_0}.
$$
Combining with (12), the non-P incidences in W **beyond** the already charged isolated services are at least
$$
                      2|W|-68b-3s-2E_{G_0}.                  \tag{13}
$$
From §3 there is the separate deficit from \(Z_0\), of at least \(2|Z_0|\) after its mandatory isolated service. The two sites sets are disjoint: by definition W has an eligible P-neighbor, and \(Z_0\) has no P-neighbor. Thus one can subtract (13) and \(2|Z_0|\) **simultaneously** from the Y' degree budget, unlike treating the two obstructions in separate inequalities. This is the central improvement in the arithmetic.

Start from the bound using its true degree sum and ordinary isolated incidences:
$$
                 e(P,Y')\le3(y-p)+(X-y-s)-2t_0+5b.
$$
Subtract \(2|Z_0|\) using (7), and (13) using (11). We get
$$
 \begin{split}
 e(P,Y')&\le3(y-p)-4t_0-\tfrac43m_3
               +11s+3(X-y-s)+2E_{G_0}+343b\\
         &\le5X-2y-3p-4t_0-\tfrac43m_3+6s+343b .
 \end{split}                                                   \tag{14}
$$
The last inequality uses \(E_{G_0}\le X-y-s\). All contacts in this subtraction are actual edges counted at their \(Y'\) endpoint, and extra high degrees are charged as true degree excess; no set of external labels has been counted twice as available fresh volume.

## 5. Eliminate the core parameter and obtain density \(9/7\)

Insert (14) in the exact P degree estimate (8):
$$
    2e_H(P)\ge 5p+4t_0+\tfrac43m_3
                         -5X+2y-5s-378b .
$$
Using (6) in the opposite direction yields
$$
                       m_3\le5X-2y-4p-4t_0+5s+682b .          \tag{15}
$$
Compare the two actual residual P3 count constraints (10) and (15):
$$
                       16p+16t_0
                           \le8X+4y+17s+1918b .
$$
By (3), \(p\ge u-y-t_0-47b\), so
$$
                      16u\le8X+20y+17s+2670b .
$$
This is where tracking the two excess sets was essential. Since \(0\le s\le X-y\) and \(y\le X\),
$$
            8X+20y+17s\le25X+3y\le28X .
$$
Consequently \(X\ge(4/7)u-(2670/28)b\). Inserting the degree identity and \(D\le6b\) yields
$$
                e_H(U)\ge {9\over7}u-
                                 \left({2670\over56}+3\right)b
                         \ge {9\over7}u-51b .
$$
This proves (1) and the fixed-layer factor (2). The arithmetic combines physical route-bank constraints, with the genuine removed high degrees paid by (4)–(5). No bound that charges a few high removed sites as if they were cubic was assumed.

For an actual ball \(U=B_r(v)\) before its eccentricity, \(\partial U\) is exactly the next ordinary sphere. Thus
$$
                        |S_{r+1}(v)|\ge
              \frac{(9/7)|B_r(v)|-e_H(B_r(v))}{51}.             \tag{16}
$$
As before, this is a useful fixed-percentage increment when the internal density is bounded by a fixed margin below \(9/7\), and is vacuous if its right-hand side is negative. The density obstruction for a genuinely slow ball is now \(9/7\), strictly stronger than the previous \(189/148\approx1.2770\). It still does not exclude denser balls in arbitrary true minima.

## 6. Structural frontier

The high-degree removal lemma (4)–(5) prevents a spurious apparent obstruction in which a small set of paired-served high sites stores macroscopic degree excess into the same served core. Those incidences produce real length-four paths to exterior labels through cubic neighbors, so they cannot pile up arbitrarily among the deleted sites. Moreover the actual isolated-service vertices with no P adjacency and the actual P3 recipients consume disjoint high-site degree budgets, yielding (14). The separate constraints from Pass 721 could not be added without this disjointness check.

The new limiting density configuration has more restrictive relative counts and must satisfy both the rescued P3 count and its joint interface loss. To go further, one can inspect the residual paired-service components together with the high sites that receive no paired service, instead of merely increasing the same error constants. In particular the cubic neighbors of high internal sites provide private power-four services as in (4); another level of service activation may be possible, but must maintain genuinely disjoint interiors and constant power length. No assertion that every remaining high site has such a service was made.

[Deterministic controls](check_pass_722.js), [receipt](check_pass_722.txt) check actual high-label length-four route construction with conflict matching, cubic P collision-bank private interiors and degree-six conflict bound, and the explicit density algebra. Generic graph fixtures may contain forbidden cycles and are not true minima. No end-to-end Lean proof or brute-force claim is made. The numerical radius floor remains at least six, five p5 patterns remain open, and no unrestricted vertex/circumference ceiling or solution has been established.

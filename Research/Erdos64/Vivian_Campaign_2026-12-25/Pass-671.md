# Pass 671 — High-end terminal gaps force long-ear banks

31 December 2026 UTC. **A contact/packing obstruction at any high endpoint of a missing interval, not just a first qualifying length near the bottom.** We use local geodesic tiles shorter than the missing gap and the signed physical order estimate. In the cubic case a sufficiently large high-end gap must sustain a large bank of genuine short-cutting ears with a reversed endpoint order, not just two expensive end strips.

Mabel initially at 5391f1d (polynomial high pressure); during this run she published 4aee3aa, physical_cutoff.md, and then fd867397, physical_tree.md. The latter supplies an additive O(z+sqrt(n log n)) tree approximation for actual graph distances and a short-cycle splitting result with controlled overhead, but does not yet turn these into an unrestricted physical path-gap bound. That work strengthens Pass 670's near-bottom first-over bound to remove its high-degree term by taking a low-size boundary distance level around a central geodesic. It proves E(A)>=c m−C(k+z+sqrt(w log(2+w))) for any actual first-over path m at cutoff k in graphs of order w<=2N, with a sharper width-dependent logarithm. Thus the degree-obligation in Pass 670 is not the final obstruction to extremely large *early* jumps: Mabel's new argument eliminates those jumps even at arbitrary degree. The present pass deliberately addresses the remaining different regime, where the gap's lower endpoint may be large and the gap is not comparable to that endpoint. Clarence and Eastern were unchanged initially (83e99751,55ced8de).

No unrestricted proof, counterexample, or absolute vertex ceiling is obtained. Written dependencies: signed_escape_without_width.md, its variable low-site order consequence (Pass 670 §1), Menger's vertex form for real paths, and the optional direct_high_pressure.md extraction in §5. No end-to-end Lean proof is claimed.

## 1. A high endpoint is locally geodesic at the scale of its gap

Use a connected finite simple dyadic-free actual graph G of order w strictly below the one-defect minimum N, with z sites of physical degree below three. Fix different terminals s,t and their simple physical path menu A. Put

    E_+ = max(0, max_{[a,b]_Z subset A}(b−2a)).

Let m be a member of A with a preceding attainable price m−g and no price strictly between them, where g>=2. Let P=(v_0=s,...,v_m=t) be **any** realizing path of length m; the index difference is an actual edge count.

For a proper P-ear (a physical simple path with distinct tips v_i,v_j and interior missing P, other than a single edge already on P) of length d and span j−i>0, replacing the corresponding P segment gives the genuine terminal price

    m + d − (j−i).

Hence

    d < j−i  implies  (j−i)−d >= g.                              (1)

In particular any contiguous subpath of P of length strictly less than g is a geodesic inside any retained graph containing it and missing all the other P sites. A shorter replacement would give a terminal price in the forbidden open gap below m. This observation does not require m to be near the smallest terminal price. It is also not a claim of global geodesicity: a distant shortcut can save g or more and is allowed by (1).

We use the variable-low-site physical signed estimate (Pass 670 §1, from Mabel's signed escape theorem): on a connected proper physical region F of order n_F<N, with z_F sites of degree below three, and distinct prescribed terminals of distance d_F, its best full signed interval satisfies

    E(F) >= c d_F − C(z_F+sqrt(n_F log(2+n_F)))                 (2)

for fixed absolute c,C>0. If the prescribed pair is a single site, use the trivial price zero and signed zero, which also obey (2). This is a written dependency, not a new proof of signed escape.

## 2. Every transversal of long-span ears must expose a linear physical boundary

There are absolute positive constants K,alpha,epsilon, with epsilon small, with the following property. Suppose

    g>=K,   E_+ + z + 1 <= m/K,   m g >= K w log(2+w).           (3)

Put s_0=floor(g/2) and r=floor(epsilon s_0), taking K large enough that r>=8. For every set Z of actual vertices of G which intersects every proper P-ear of span at least r,

    |Z union N_G(Z)| >= alpha m.                                 (4)

Thus a high-price gap satisfying (3) forces a large actual closed-neighborhood obligation for any cut that destroys all long-span connections. There is no assumption that all these ears have large physical length. This latter distinction is central when the gap is far above the original terminal minimum.

### Tiling around the cut

Partition the m+1 physical P sites into t=ceil((m+1)/s_0) consecutive, vertex-disjoint tiles, each of at most s_0 sites. Keep their actual internal P edges and reserve the t−1 real intertile P edges independently. Since g<=m−1 and g is large we have t<=4m/g, enlarging the harmless absolute factor if necessary.

For each component C of G−(P union Z), consider its contacts with P−Z. If it has two such contacts of index separation >=r, a connecting path through C plus its two incidence edges gives a proper P-ear avoiding Z of that span. Impossible. Consequently these surviving contacts span less than r. Put a component with nonempty surviving contacts all in one tile into that tile, with its actual internal edges and those incidences. Omit components with no surviving contact, or whose surviving contacts meet different tiles. Put into a tile also any chord of P with both ends in it and outside Z. Restore every P site in its original tile even if it belongs to Z, and keep the internal P edges there. We do not restore arbitrary lost edges at Z. A chord avoiding Z whose endpoints lie in different tiles must itself span less than r, or it would be a forbidden surviving ear.

Each resulting tile region F_i is connected and different F_i are vertex-disjoint. It can have omitted incidences, which we count explicitly. Write w_i for its order. Every choice of physical terminal path in F_i between its two extreme P sites concatenates, in order with the reserved intertile edges, into one actual simple s,t path. Since its retained P section has length d_i=|tile P sites|−1<g, the local geodesic observation of §1 says d_i is precisely its terminal distance. This remains valid if some of the original P sites happen to be in Z and are restored merely as path sites. A one-site tile uses a trivial passage. We neither require a tile to be a canonical pole nor assume it has exactly two bivalents.

### Low-site ledger

Let z_i be the number of sites of physical degree below three inside F_i. Apart from original low sites of G, a site can newly become low only in the following situations.

* It is in Z, or is adjacent in G to a vertex of Z (including an omitted edge to one of the restored P sites in Z).
* It is an end of a tile, losing an intertile P edge.
* It is a surviving P contact of an omitted component which touches more than one tile, or an endpoint of a chord avoiding Z crossing a tile boundary.

In the last case the full surviving contact span is <r, so each relevant P contact is within r positions of a tile boundary. For a component wholly assigned to a tile, its surviving P contacts are retained and its off-P interior loses only incidences to Z. Components with no surviving contact cannot affect a P site outside Z. Thus the count above covers all missing physical stars, including arbitrary high degrees at omitted sites; one new low site is counted once regardless of how many incidences it loses. In particular

    Σ z_i <= z+|Z union N_G(Z)|+(2r+4)t.                        (5)

No estimate of the degrees of Z or the degrees of the original terminals has been made.

### Signed price accounting

Use (2) on each F_i, whose order is <N, because it is an actual subgraph of G. Choose its best consecutive integer interval and add the intervals on independent tile passages. Restore the t−1 intertile edges. Since every price in the sum is realized on one real terminal path in G,

    E(A) >= Σ E(F_i) − (t−1)
         >= c(m−t+1) − C Σ z_i
            − C sqrt(t w log(2+w)) − (t−1).                    (6)

The square-root term is Cauchy–Schwarz with Σw_i<=w. Choose epsilon sufficiently small relative to c,C. Then (2r+4)t=O(epsilon m+m/g); by (3) enlarge K so this and the bare-edge/tile-boundary terms cost at most c m/8 after their fixed coefficients. Further sqrt(t w log(2+w)) <= 2 sqrt(m w log(2+w)/g) is at most a sufficiently small constant times m by the last inequality of (3). The E_+ and z terms are similarly small by (3). Substituting (5) in (6) and retaining a fixed positive fraction of c m gives (4).

This proves (4) as a written implication of the physical signed escape estimate. The gap may be at a high price. The crucial use of it is the absence of *any shortening of less than g* on P, which supplies local geodesic tiles of size <g. Shortcuts saving g or more are not rejected; the transversal records their potential support.

## 3. Either many mutually disjoint long-span ears, or concentrated high-degree labels

Partition the same P into finer consecutive bins of b_0=floor(r/4) physical sites (plus one shorter last bin). Let J be the number of bins; J=O(m/g), with a constant depending only on fixed epsilon. Every proper ear of span >=r has its tips in nonadjacent bins, since adjacent bins together have fewer than r+1 sites. Any two nonadjacent bins are separated by a full intermediate bin and so tips in them have span >=b_0, which is Omega(g).

For each pair of nonadjacent bins take the auxiliary graph consisting of the off-P sites and the P sites of those two bins, with all other P sites removed and the actual edges of P deleted. By the vertex version of Menger's theorem there is a set hitting all paths between the bins of size equal to the maximum number of vertex-disjoint such paths; the set is allowed to contain tips. In either direction trim any intermediate tip visits from a between-bin path by taking the last visit to the starting bin before the next visit to the other. This gives a genuine proper P-ear, and preserves disjointness. Conversely every such ear is a path in this auxiliary graph. Thus the packing/transversal statement is exactly about those actual ears. It includes direct chords.

Write k_* for the largest such disjoint packing over one pair of nonadjacent bins. The union of all the bin-pair transversals has size at most J^2 k_* and hits every proper P-ear of span>=r, so (4) applies.

* If G has maximum degree Delta then |Z union N(Z)|<=(Delta+1)|Z|. Some fixed pair of separated bins therefore has a packing of at least
  **k_* >= c_2 g^2 / ((Delta+1)m)**                         (7)
  genuine mutually vertex-disjoint ears. Each tip span is Omega(g). This holds for a cubic host with Delta<=3, in particular for all ordinary partial regions of a cubic minimum.
* For arbitrary degrees use any threshold M>=1. If k_* is smaller than a sufficiently small constant times m/((2M+1)J^2), then the same constructed union Z has <=alpha m/[4(2M+1)] vertices. Its members of ambient degree at most 2M account for at most alpha m/4 of the closed-neighborhood size. Hence the sites of higher ambient degree in Z must expose Omega(m) distinct neighbors. When G is a subgraph of the true edge-minimized minimum H, those neighbors of high sites in H are cubic. Thus there is the direct actual incidence alternative
  **Σ_{v:deg_H(v)>2M} deg_H(v) >= c_3 m**,                    (8)
  or a packing of Omega(g^2/((2M+1)m)) real disjoint long-span ears. One can retain the actual small label set Z in (8), not just its global degree sum.

Neither conclusion assumes a new short-ear route is itself a shortcut; we now split that issue.

## 4. Above the cubic-root threshold, a large high-end gap requires actual short-cutting ears

Fix one witnessed packing from §3 of K_ear ears between a pair of disjoint separated bins. Their tips all lie in those two short intervals of P and have spans >=b_0=Omega(g), and their actual paths are vertex-disjoint. Total lengths of these ears are at most w. If one ear is nonshortening, its length is at least its span and hence >=c_4 g. Consequently at most O(w/g) of the ears can be nonshortening. Every other ear shortens P by at least g, by (1). No subtraction of nominal logical weights is involved.

For bounded maximum degree Delta, (7) now gives a dichotomy. Either

    g^3 <= C_2 (Delta+1) m w,                                   (9)

or the packing size from (7) is large enough compared with w/g that at least three quarters of its members are shortening by >=g. In the latter case keep the shortening ears of length at most H_0=4w/K_ear. At most K_ear/4 of the entire family exceed this length, so retain at least half. All retained ears are real short shortcuts from the same two separated bins. For example in a cubic minimum at a large price m, if the upper gap g is larger than a sufficiently large constant times N^(2/3) (using m,w<=N), this second alternative applies under the signed and low-site hypotheses in (3).

This is not yet a contradiction: a family of shortcut replacements could jump over the missing interval entirely. We can, however, force a specific geometry on a substantial subfamily.

### Ordered swaps force a reversed shortcut bank

Sort the cheap ears by their distinct left tip indices x_i; let y_i be their distinct right tip indices, and p_i their actual lengths. For i<j with y_i<y_j the four tips are interlaced x_i<x_j<y_i<y_j. There is one actual simple s,t path which follows P up to x_i, traverses ear i to y_i, follows P **backwards** to x_j, traverses ear j to y_j, and follows P forward to t. The two off-P ears are disjoint, and the three retained P portions are disjoint, so no vertex is repeated. Its length is exactly

    m + p_i+p_j − [(x_j−x_i)+(y_j−y_i)].                          (10)

The sum of the two positive spans in brackets is less than g since each bin is shorter than r/4. If (10) shortened m, its positive shortening would be <g, contradicting the gap. Thus every increasing pair in the order of right tips must obey

    p_i+p_j >= (x_j−x_i)+(y_j−y_i).                             (11)

For an increasing subsequence of t ears, its extreme pair has each positive index difference at least t−1. If each price <=H_0, (11) gives t<=H_0+1. By the elementary increasing/decreasing subsequence bound (assign each point the length of its longest increasing subsequence ending there; equal assigned ranks decrease), among n points with increasing length at most H_0+1 there is a decreasing subsequence of size >=n/(H_0+1). We obtain a reverse-ordered, mutually disjoint cheap shortening ear bank of size

    Omega( K_ear^2/(w+K_ear) ).                                 (12)

This is an actual bank inside two bins, not a many-path assertion through a reused receiver. For the bounded-degree case, substitute (7): the bank size is at least a constant times g^4/((Delta+1)^2 m^2 w) whenever (9) fails and (3) holds. In particular on cubic graphs w,m<=N, for gaps g>=N^(3/4+epsilon') (fixed epsilon'>0, permissible only while the gap fits the graph) at sufficiently large N this gives a polynomial bank of Omega(N^(4epsilon')) real disjoint shortening ears, with individual lengths O(N^2/g^2) and pairwise reversed order.

For a pair in this bank, x_i<x_j<y_j<y_i. The two ears together with the two disjoint rail sections between their left and right tips form one genuine simple cycle. Its cost is

    p_i+p_j + (x_j−x_i)+(y_i−y_j)
      = p_i+p_j + F_j−F_i,     F_i=x_i−y_i.                    (13)

Here F_i is strictly increasing. None of these values is dyadic. This is an exact reduction of a very large high-end gap to a nested clock of **shortcuts**, rather than the earlier local geodesic escape clock. The fact that the shortcuts themselves have small lengths does not give the independent variation in their interiors needed to force a forbidden power via this arithmetic. Nor are their supports necessarily ordinary two-port rungs. The remaining obstruction is concrete: either control those shared local incidence patterns or find genuine independent changes on the reversed bank. One must not apply an aligned unit-rung estimate to arbitrary reversed ears with skipped rail sites.

A small additional gap transfer: for any one P-ear pair of tips of span s, restrict to any actual region meeting P only at those two tips and allowing that ear. Its entire terminal menu B, added to m−s, lies in A. Thus B misses (s−g,s). If its minimum is <=s−g and its maximum is >=s, B has a genuine terminal gap at least g of its own. If all its prices remain <=s−g, it is a robust shortening region instead. This distinction may help apply a future true-body gap theorem at smaller physical order; we do not assert such a region has few exposed sites.

## 5. Application to actual shores and the new finite high-pressure alternative

At a genuine physical two-edge shore P avoiding the designated root in H, the signed excess of its terminal menu is bounded above by O(sqrt(N log(2+N))), using its actual complementary passage and Pass 670 §4 (or the sharper complementary signed bound there); its low site count is two. Therefore if a gap has upper endpoint m genuinely much larger than sqrt(N log N), and m g≫|P| log(2+|P|), hypotheses (3) hold for sufficiently strong absolute factors. The tile conclusion (4) and packing/pressure dichotomy are then unconditional relative to the existing signed escape theorem and the true minimum. The cutoff m−g can be arbitrarily high. In the cubic case this gives (7) directly. At large gap sizes (9)–(13) describe the required shortcut bank.

In the arbitrary-degree setting of the genuine minimum, the pressure alternative (8) can be coupled with Mabel's finite direct_high_pressure.md (5391f1d). For R>=M>=R_0 in the full edge-minimized H, high vertices have only cubic neighbors, and the absence of the two prescribed internal targets through order R^A would imply

    Σ_{v:deg_H(v)>2M} deg_H(v) <= C(1+N/R).

The targets are genuine connected min-degree-two subgraphs with at most two bivalents, or internal 0.49 Σ(deg−M/100)_+ paying their bivalent count, as in that written theorem. Thus if m≫1+N/R, every high-end gap satisfying (3) forces either a real packed two-bin ear bank of size Omega(g^2/((2M+1)m)), or one of those small physical targets (order <=R^A). This connection does not require the early-gap cutoff to be small. The targets may themselves be two-defect bodies or concentrated high-degree regions that are not excluded by the minimum one-defect order. As in Pass 670 we do not treat target existence alone as a proof of the conjecture.

The new first-over result of Mabel at 4aee3aa gives a better estimate **when the lower cutoff k is small** even for such high degrees, using inner neighborhood levels with small boundary. Our proof here is complementary: it uses each interval shorter than the missing gap on a first upper-end path, so is not charged by the entire lower price m−g. It is useful for high-scale gaps, but the outcome is a packing or pressure obstruction, not an absolute or even universal sublinear upper gap bound yet.

## 6. Independent finite structural controls

The hosted self-authored JS control evaluates actual terminal path menus on 90 generated small graph fixtures, with additional theta examples and 80 explicit two-ear order examples. These fixtures need not be dyadic-free. Across 134 terminal menus it analyzes 127 actual consecutive gaps, 678 actual proper ears and 234 actual shortening ears; every shortening respects the gap. It constructs 127 actual vertex transversals and corresponding tilings, with 730 individual locally geodesic tile checks, all 127 actual terminal sumset inclusions and signed shifts, and 127 physical low-site ledger checks. An exhaustive vertex-disjoint packing/hitting-set comparison checks 225 small bin pairs. Forty genuine same-order zigzags and forty reverse-order simple cycles verify the lengths in (10) and (13) separately, on explicit fixtures with disjoint ear interiors. Five hundred permutation rank checks verify the elementary increasing/decreasing consequence used in (12). Fourteen deliberately large-gap theta examples exercise the local rule, not the hypotheses that would give the signed obstruction. The controls verify physical paths, product prices and finite combinatorics; (2) and the optional high-degree extraction are existing written dependencies, not verified by these fixtures. No repository code was executed and no new Lean proof is claimed.

The remaining challenge is to eliminate or charge the reversed-shortcut bank (especially its missing variation) or the concentrated finite pressure target, and thereby turn the new high-end-gap restriction into a genuine upper gap/vertex bound. This pass must not be read as an absolute ceiling.

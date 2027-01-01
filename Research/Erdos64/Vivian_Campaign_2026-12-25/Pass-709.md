# Pass 709 — two-end cost law for a consecutive run of thin radial blocks

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 708](Pass-708.md) proved that sufficiently thin radial strips regenerate positive signed reserve and force fresh volume outside their central portions. Here we show that a **consecutive run** of such thin blocks can pay neither in the selected centers nor in the gaps between them. Its reserve must be paid in the two end regions. The quadratic volume bill depends on the size of just the **two end cuts**, not on the sum of all intervening cuts. For a run beginning at the root, the initial end is cheap as well, so the bill is necessarily outward, past the entire run. This is a new conditional radial amplification law, not an absolute fixed-block exponential theorem.

## 1. Setting and local reserve

Use a true 2-connected dyadic-free minimum H, edge-minimized at its order, \(n\le2N\) and at most one original low site, as in Pass 708. Its edge-minimality gives the actual BFS cut-edge estimate \(h(a)\le3(|S_a|+|S_{a+1}|)\). Take q consecutive completed integer root-depth blocks of common width w,
$$
           J_i=(A+(i-1)w,A+iw], \qquad i=1,\ldots,q,
$$
where A≥0 and \(A+qw\le\operatorname{ecc}(v)\). Let \(v_i\) be the number of their actual sites, and suppose each satisfies
$$
                        v_i\le c_* w^{1+\delta}.               \tag{1}
$$
Here \(c_*>0\) is sufficiently small from [Pass 708 §3](Pass-708.md#3-every-sufficiently-thin-wide-radial-block-has-large-active-length), \(0<\delta\le1/4\) the fixed all-scale exponent, and w sufficiently large in terms of the proof constants, uniformly in q and A. Write \(S=qw\), \(V=\sum v_i\). Using the two cuts from the first and last quarter of each block, write them \(a_i,b_i\). Then \(b_i-a_i-1\ge c_1 w\); both spheres incident to each cut lie in that original block; and
$$
                    h(a_i)+h(b_i)\le C v_i/w .
$$
Delete all those real cut edges. Let J denote the actual expanded closure of the minimum connecting forest of the residual graph and the deleted edges, with the usual private route menus. All its residual components lie in actual radial strips. Its active forest segments are the nonbridge segments. The total number h of deleted edges is \(O(V/w)=O(qw^\delta)=o(S)\).

By [Pass 708 §4](Pass-708.md#4-prepare-positive-signed-menus-within-the-selected-thin-strips) prepare fixed simultaneously available physical route menus on all active segments in the central strips \(a_i<d\le b_i\) with total signed excess at least \(c_3 S\). This uses the inactive-block path bound and the true signed distance test. Let \(\mathcal C\) be the union of the nonbridge closure components meeting any of those active segments. The chosen menus in their entirety lie in \(\mathcal C\). All deleted edges have signed excess −1. The nonbridge forest segments of \(\mathcal C\) otherwise lie either in the q−1 intervening strips, or in the **two end regions**
$$
               G_- = H[B_{a_1}(v)],\qquad
               G_+ = H[V(H)\setminus B_{b_q}(v)].
$$
The first is connected, the second may have several residual components. Every end-region terminal really lies on its own boundary face, because only one selected cut is incident to that region.

## 2. The intermediate gaps cannot absorb the reserve

For \(1\le i<q\), the intervening strip \(b_i<d\le a_{i+1}\) lies wholly in the union of the two adjacent original blocks. Its true volume is at most \(v_i+v_{i+1}\). Its real cut edge count, hence the number of its connecting-tree segments up to a constant, is at most \(C(v_i+v_{i+1})/w\). On those of its active segments belonging to \(\mathcal C\), prepare independent physical menus by the minimum-cutoff halo construction with guard \(10+\lceil\sqrt w\rceil\). As in Pass 708 (8), for each gap the resulting sum of signed excesses is bounded below by its positive active-length contribution minus
$$
                   C\{z_H(i)+(v_i+v_{i+1})
                                    \sqrt{\log(2+w)/w}\},
$$
where \(z_H(i)\) counts original low sites there. This bound applies just as well to the subset of segments in \(\mathcal C\); the estimate on the sum of negative errors uses the full local volume and cut count as upper bounds. Discard the positive active-length contribution for the present purpose. The sum of the gap errors is at most
$$
            C\{1+V\sqrt{\log(2+w)/w}\}
                  \le C\{1+qw^{1/2+\delta}\sqrt{\log(2+w)}\}
                  =o(S).
$$
Every prepared menu stays in its own actual residual strip, so its open sites are disjoint from all other strips. Hence, including the fixed cut-edge prices \(-1\), the total signed contribution of all these central and intermediate parts of \(\mathcal C\) is still at least
$$
                           \boxed{c_4 S>0.}                   \tag{2}
$$
Choose w sufficiently large to absorb both the gap error and h against \(c_3S\). The constants are independent of the number of intervening blocks. This is the feature that makes the new end budget possible. One cannot charge a large unknown gap in this way if the blocks are not consecutive or the intervening region is not comparably thin.

## 3. Both ends must pay using only their own cut sizes

Let
$$
        h_-=h(a_1),\quad h_+=h(b_q),\quad H_e=h_-+h_+ .
$$
They are actual edge counts, and
$$
                            H_e\le C(v_1+v_q)/w.               \tag{3}
$$
In the whole union \(\mathcal C\), denote the total number of active forest segments in the two end regions by k and their physical length by L. Then
$$
                             k\le C H_e.                       \tag{4}
$$
Indeed each end region's entire forest has at most a constant times its real terminal count in suppressed segments, and each terminal has an actual incidence at that one end cut. The many central cut edges do not create terminals or split sites deep within either end region. The same holds for a disconnected outer end, summing its own component trees. If k=0, parity at the fixed menus of (2) already contradicts dyadic avoidance, so k≥1 in a hypothetical host.

Choose \(\Lambda=c_4 S+c_0 L>0\), with \(c_0\) from the local signed forest estimate, and fix a guard \(R=\lfloor\eta\Lambda/k\rfloor\), for sufficiently small absolute eta. By (1), (3), (4), \(\Lambda/k\) is large uniformly as w grows. Use the exact nested physical off-tree halo of Pass 706 on just these end active segments, with \(1\le t\le\lfloor R/2\rfloor-1\). The fixed inside menus of (2) remain available, and the end-halo open supports are private. Let \(M(t)\) be the number of retained halo sites in the two end regions and \(s(t)=M(t)-M(t-1)\) the exact fresh transverse shell. The signed estimate on the current end menus gives
$$
 \sum_{\text{end segments}} E_f(t)
        \ge c_0 L-C\{z_H+kR+s(t)+
                           \sqrt{kM(t)\log(2+M(t)/k)}\}.
$$
Use the even-space circuit inequality component by component in \(\mathcal C\). By (2) it implies
$$
          \boxed{\Lambda\le C\{z_H+kR+s(t)+
                             \sqrt{kM(t)\log(2+M(t)/k)}\}.}     \tag{5}
$$
Every counted segment and halo lies in one end or the other; no internal gap may supply sites to (5). All errors inside the run, including **all** deleted edges, have already been absorbed in (2).

The exact fresh-shell inversion of Pass 706 now applies with just k from (4). There exist absolute \(\alpha,\beta>0\) such that
$$
 \boxed{\displaystyle
       M(t)\ge\min\left\{\alpha\frac{\Lambda^2}
                                     {k\log(2+\Lambda/k)},\
                                M(0)+\beta\Lambda t\right\}.}    \tag{6}
$$
To check constants explicitly, the fixed guard and original low count can be made to cost at most \(\Lambda/4\); taking \(\alpha\) small makes the square-root term cost at most \(\Lambda/4\) below the displayed threshold (since \(\log(2+(\Lambda/k)^2)\le2\log(2+\Lambda/k)\)). Thus every fresh transverse layer below the threshold has at least \(\beta\Lambda\) real new sites. The threshold is reached after \(O(\Lambda/[k\log(2+\Lambda/k)])\) off-tree steps or was paid at depth zero; for sufficiently large \(\Lambda/k\) that many steps fit within the fixed guard. Taking merely the lower \(\Lambda\ge c_4 S\) and (4) yields the **two-end count theorem**:
$$
 \boxed{\displaystyle
   |B_{a_1}(v)|+|V(H)\setminus B_{b_q}(v)|
           \ \ge\ c\,\frac{S^2}{H_e\log(2+S/H_e)}.}            \tag{7}
$$
The left side counts only actual end regions, disjoint from every central or intervening strip. More strongly (6) controls the private vertices in them. In contrast to Pass 708 (12), the denominator here is bounded by the **two end cut counts**, not the O(q) internal cut counts. If all \(v_i\le K w^{1+\epsilon}\), \(0\le\epsilon\le\delta\), the lower bound in (7) is at least
$$
                    c_K\,\frac{q^2 w^{2-\epsilon}}
                                      {\log(2+qw)}.             \tag{8}
$$
The earlier bound with all cut counts only guaranteed a scale linear in q (with comparable uniform masses). The endpoint restriction gives quadratic growth in the **length of a consecutive run** relative to its end interfaces. This is not quadratic growth in all arbitrary graph balls.

### These end sites are genuinely outside the whole run, up to a finite two-margin bill

The two end regions may include some sites of \(J_1\) before its first cut and of \(J_q\) after its last cut. Those are the only end-region vertices within the original run, with total number at most \(v_1+v_q\), even if q=1. Thus (7) gives
$$
 |V(H)\setminus\{A<d\le A+qw\}|
    \ge c\frac{S^2}{H_e\log(2+S/H_e)}-(v_1+v_q).                \tag{9}
$$
Under (1), the margin is \(O(w^{1+\delta})\). The threshold with \(H_e=O(w^\delta)\) is at least \(c q^2 w^{2-\delta}/\log(2+qw)\). Uniformly for q≥1 the ratio of this to the margin grows, since \(\log(2+qw)\le q\log(2+w)\) and \(\delta<1/2\). Hence after enlarging the absolute minimum w if necessary the margin can be absorbed, and the same lower bound with reduced c in (7) holds **outside the entire original run**. There is also a fresh-shell version: among the transverse steps below the threshold in (6), at most \(2(v_1+v_q)/(\beta\Lambda)\) can have fewer than \(\beta\Lambda/2\) fresh sites outside the whole run. Every such deficient step must fill at least \(\beta\Lambda/2\) distinct margin sites. This is a two-sided margin debt; it does not identify transverse shells with ordinary root-distance layers.

### How remote can the end payment be?

Write \(L_-,L_+\) for active segment length in the two ends, so \(L=L_-+L_+\). Each connected portion of the active forest in an end region has an actual terminal in that region (every active edge lies in a terminal-class subtree). All prefix terminals have depth \(a_1\), all suffix terminals depth \(b_q+1\). By following the active tree to a terminal and then the chosen halo path, the measured end vertices have actual depths in
$$
       [a_1-L_--R,\ a_1]\quad\text{or}\quad
                 [b_q+1,\ b_q+1+L_++R],
$$
clipped to the root's depth range. Thus the threshold is paid in these two explicit radial windows; no unrelated distant vertices are included. In particular if \(L\le C_0 S\), the end windows extend \(O_{C_0}(S)\) beyond the run. If the reconnections travel farther, (6) has the **larger** reserve \(c_4S+c_0L\), not merely S; their own longitudinal price creates a near-quadratic-over-k bill in that reach. No unconditional upper bound \(L=O(S)\) is asserted.

## 4. One end can be made to pay all of it

There is a useful directed variant when the inward end has small signed deficit. Let \(M_-=|B_{a_1}(v)|\) and \(r_-=a_1\) denote its actual order and cut depth. We can keep its active forest menus fixed with total signed excess bounded below by \(-D_-\), where
$$
 D_-\le
   \min\left\{h_- a_1,\
         C\big(1+h_-+
                   \sqrt{M_-h_-\log(2+M_-/h_-)}\big)\right\}.   \tag{10}
$$
For the first bound, the prefix is a connected actual BFS ball; the union of root paths of length a1 for its real cut terminals is a connected graph, so its minimum connecting tree has at most \(h_- a_1\) edges. Fixing the original prices on its active segments gives negative cost at most this. For the second, prepare genuine independent menus using locally optimized guard \(10+\lceil\sqrt{M_-/k_-}\rceil\), where \(k_-\) counts its active segments in \(\mathcal C\). If \(k_-=0\), take deficit zero. The usual signed Steiner estimate gives the lower bound by summing the local error terms, dropping the nonnegative length term and using \(k_-\le\min(M_-,C h_-)\). This proves the displayed conservative form with at most one original low site and no assumption on high degrees. One may choose whichever construction has the smaller verified bound.

If \(D_-\le c_4 S/2\), combine those fixed inward menus with (2). Their net signed excess is still at least \(c_4S/2\). Then the whole fresh-shell construction of §3 needs **only the outer end**. In particular \(k_+\ge1\), \(k_+\le C h_+\), and with \(\Lambda_+=c_4S/2+c_0L_+\) and a corresponding fixed guard \(R_+=\lfloor\eta\Lambda_+/k_+\rfloor\), its private halos obey (6) with the plus quantities. Hence
$$
 \boxed{\displaystyle
 |V(H)\setminus B_{A+qw}(v)|
          \ \ge\ c\frac{S^2}{h_+\log(2+S/h_+)}
           \quad (D_-\le c_4 S/2),}                            \tag{11}
$$
for sufficiently large thin width. The threshold first pays in \(\{d>b_q\}\), then subtract its at most \(v_q\) sites within the last original block; this margin is negligible exactly as in (9). The actual paid vertices are at depth at most \(b_q+1+L_++R_+\), clipped at eccentricity. Thus (11) is an honest **outward radial** volume gain beyond the chosen run, not just a gain to one unspecified side. If \(L_+=O(S)\), it is an outward gain within an additional \(O(S)\) root layers. Longer travel adds to the reserve and to its volume threshold. Before crossing the threshold there are at least \(c\Lambda_+\) actual fresh transverse sites per step; among those steps at most \(O(v_q/\Lambda_+)\) can be deficient in fresh sites beyond the full run's end, by the same one-margin accounting.

For a **run beginning at the root** (A=0), condition \(D_-\le c_4 S/2\) is automatic for large w: \(M_-\le1+v_1,\ h_-\le Cv_1/w\), so (10) costs \(O(1+v_1\sqrt{\log(2+w)/w})=o(w)\). If its original volumes are \(O(w^{1+\epsilon})\), \(\epsilon\le\delta\), the outward bill is at least \(c q^2 w^{2-\epsilon}/\log(2+qw)\), while the entire original run has volume at most \(C q w^{1+\epsilon}\). The ratio is at least
$$
                    c\,\frac{q w^{1-2\epsilon}}{\log(2+qw)}.   \tag{12}
$$
This is an explicit growing amplification factor in the thin prefix regime. It is not a proof that an arbitrary ball is in that regime. Nor can we assume repeatedly that the new large mass is distributed among thin blocks. The latter would contradict the thin premise itself.

## 5. Long thin runs cannot end at eccentricity for free

If instead the consecutive thin run ends exactly at the root's eccentricity, its suffix after the last cut consists only of the margin in the last block. Thus all outer active segments can be supplied fixed menus with signed deficit at most
$$
                C(1+v_q\sqrt{\log(2+w)/w})=o(w).
$$
Use the same cutoff estimate as in the intermediate gaps. Equation (2) and parity then force the inward end to provide a negative signed contribution of magnitude at least \(c S\). In particular both independent upper bounds in (10) must be at least \(c S\), since either can be used to fix those actual inward menus while keeping all other paths available. Consequently
$$
      \boxed{\displaystyle
       a_1\ge c S/h_-,\qquad
       |B_{a_1}(v)|\ge c'\frac{S^2}{h_-\log(2+S/h_-)}.}         \tag{13}
$$
The second follows by inversion after absorbing \(1+h_-=o(S)\). The first is the real inward travel requirement. If the run starts at depth zero as well, (10) already gives a contradiction for large w. More generally a long thin terminal tail demands an earlier prefix with this explicit high mass and spatial depth. This is sharper than paying from an arbitrary ambient n because it charges the real initial prefix through its one end interface.

## 6. Next target and verification

Pass 709 concentrates the cost of a long run of sparse radial growth at its two real cut interfaces. This is why paying from unrelated inward/outward volume with a total cut count proportional to q is no longer necessary. A run beginning at the root gives a true one-sided gain, and a run ending at eccentricity imposes a substantial inward bill. The outstanding issue is a mechanism that forces such low-volume runs or produces still more reserve in the thick blocks between them, plus a uniform bound on receiver travel if we want a fixed number of ordinary BFS layers. No new numerical radius floor or absolute vertex ceiling, and no unconditional fixed-factor or exponential theorem, is claimed.

The [deterministic controls](check_pass_709.js), [receipt](check_pass_709.txt) check actual consecutive depth partitions, intermediate gap containment, end forest segment counts depending only on two end cuts, end terminal alignment and depth travel, precise outer-margin accounting, and the quadratic-log inversion arithmetic. Their generic synthetic graph fixtures may contain dyadic cycles. They do not replace the signed comparison/all-scale path inputs, and are not an end-to-end Lean proof. Mabel's last checked head [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9), Clarence and Eastern unchanged. Ordinary radius≥6 with five joint p5 arrangements still open; the main Erdős problem remains OPEN.

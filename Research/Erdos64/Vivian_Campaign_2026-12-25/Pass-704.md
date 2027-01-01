# Pass 704 — polynomial transverse amplification of a thin physical geodesic tube

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 703](Pass-703.md) forced near-quadratic volume at activation of an individual thin ball's retained signed reserve. Here the same physical mechanism is made longitudinally simultaneous and transverse: a long actual geodesic whose entire tube stays thin supplies many disjoint real two-ended regions, each with ends on the geodesic and with controlled return price. The final enclosing tube must pay an explicit multiple of its initial volume. No maximum-degree bound is needed. This is a conditional transverse growth theorem, not yet an unconditional ball-by-ball geometric rate.

## 1. Result and hypotheses

Let H be a 2-connected true minimum, either in the full or the one-defect class, with \(n\le2N\) and at most one original site below degree three. Let P be an arbitrary actual shortest path of length R in H. Define the actual closed tube
$$
     T_w(P)=\{x\in V(H):d_H(x,V(P))\le w\},\qquad
     m_w=|T_w(P)|,\qquad D_P=\max_x d_H(x,V(P)).
$$
Every tube is an actual induced connected region. All distances in this note are physical. In the full cutvertex case apply inside a genuine one-defect limb and interpret the result there; no artificial gluing of routes across a cut is claimed.

Fix \(\beta\in(0,1]\), \(K\ge1\), and choose a sufficiently small positive \(\epsilon\) depending on beta and the all-scale path exponent \(\delta\); for instance \(0<\epsilon<\beta\delta/[2(1+\delta)]\) with \(0<\delta<1\) suffices below. Suppose
$$
             R^\beta\le w\le R,\qquad m=m_w\le K R^{1+\epsilon}.  \tag{1}
$$
For all sufficiently large R we prove that some completed enclosing tube of radius \(T\ge w/2\), determined by activation of real retained passages, has
$$
 \boxed{\quad |T_T(P)|=M\ \ge\
         c\,\frac{R^2 w}{m\,\log(2+R)},\qquad
         T\le C\big(w+\sqrt{n\log(2+n)}\big)\quad}                \tag{2}
$$
with the radius clipped at \(D_P\). The constants can depend on K and the fixed input exponents. If the last retained exterior bypass is genuinely delayed past the thin initial tube used in the proof, we also get \(M\ge c T^2/\log(2+T)\). That near-quadratic transverse estimate in fact holds whenever \(w\le C_0R^2/m\) for a fixed \(C_0\), whether or not there was further delay (constants may depend on \(C_0\)).

In particular (1)–(2) imply
$$
        \frac{M}{m}\ge
         c_K\,\frac{w}{R^{2\epsilon}\log(2+R)}
         \ge c_K\,\frac{R^{\beta-2\epsilon}}{\log(2+R)}.          \tag{3}
$$
This factor tends to infinity. Thus a long tube with unusually little room transverse to its length cannot remain at that volume once the identified real connections open. If \(T<w\) in a small degenerate range the lower bound still applies to the original \(T_w\); for the assumed polynomially wide thin tubes at sufficiently large R, (3) ensures \(M>m\), so necessarily \(T>w\). No universal premise that such a thin tube exists has been established.

## 2. Choose a thin transverse boundary and decompose the true geodesic

Average the actual tube layers over integers \(\lceil w/2\rceil\le j\le w\) to find
$$
                    s=|\{d_H(x,P)=j\}|\le C m/w .
$$
Let G be the induced \(T_j(P)\). Its sites of degree below three are confined to this layer and the possible original defect, hence \(z_G\le s+1\). If \(j\ge D_P\), G is the whole ambient graph and has no actual lost stars; the arguments below still apply. We will see that this case contradicts the thin large-R premises, so no artificial boundary is needed when the tube is already complete.

Use the block-center/real-site incidence tree as in [Mabel's thin-balls theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/thin_balls.md). Mark the two ends of P, every actual outer-layer site in G, and the original defect if present in G. Retain the minimum subtree joining the marks. Every actual block center and every actual articulation survives: otherwise a physical open side with no boundary mark would be separated off the ambient graph by one real vertex, contradicting H's 2-connectivity. At least two distinct marks exist. Unretained real sites are noncut sites of their respective blocks and have all ambient incidences in that block.

The tree route between the actual endpoints of P is the sequence of blocks P traverses and their successive real joints. Such a route cannot make an excursion returning to the same joint on a simple path. Every traversed block's P segment joins exactly its two real contact sites on this route. Marked real sites and branching real sites split the route. Branching block centers and their two route contacts also split it, and we pay the P visit to any branching block separately. The tree degree sum bounds the number of paid branching blocks and the remaining clean chains by \(O(s+1)\). Each clean chain consists of entire actual blocks, has both ends on P, and every site of its open part retains its full original H star. Including the original defect among marks ensures it does not lie in a clean zone's open part. This is the block-chain geometry of the thin-ball proof, but restricted here to one fixed actual geodesic through a tube. There are no numerical probabilities on the longitudinal route.

Use Mabel's [all-scale physical path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md) **on G**, not H of ambient order n. The total P length spent in the paid branching blocks is at most
$$
 O_K\!\left(m^{1-\delta}(1+s+m/N)^\delta+s+1\right)
                                   =O_K(m w^{-\delta})=o(R).     \tag{4}
$$
For this, trim each path visit's endpoints to make paths in the actual nonbridge blocks disjoint; there are \(O(s+1)\) of them. Any empty visits or bridge visits can be paid directly by \(O(s+1)\). The comparison uses \(m/N\le2\) and \(m\ge R\ge w\) and replaces the actual local order by its upper bound m only in the monotone right side. Since w≥\(R^\beta\) and epsilon<\(\beta\delta\), the final little-o is valid uniformly. If G is already H and has no articulation, P is in its one actual block and (4) would pay the entire length R, impossible for large R. In particular the completed thin case poses no exception.

## 3. Split clean chains by longitudinal *span*, not by physical order

Let H0 be the number of clean chains along P; from the tree count \(H_0\le C_1m/w\), with an absolute constant C1 (allow empty list). Fix a small absolute \(\eta>0\) with \(C_1\eta\le1/10\), and put
$$
                     \ell=\lfloor\eta Rw/m\rfloor .
$$
For sufficiently large R this tends to infinity, with \(\ell\ge c_K R^{\beta-\epsilon}\) and \(\ell\le w\). Inside each clean chain accumulate successive whole blocks, closing a zone at the first joint for which its P-span is at least \(\ell\); start again from that joint. Discard the final remainder of span less than \(\ell\) in each clean chain. Their total length along P is at most \(H_0\ell\le R/10\).

In each completed zone, if it has a single block or P-span greater than \(2\ell\), charge that zone to its **last** block, whose own P-span is at least \(\ell\). In an oversized zone the sum of earlier spans was less than \(\ell\), so the entire span is at most twice that last block's span. A single-block zone is even simpler. Across P there are at most \(R/\ell=O(m/w)\) visits with span at least \(\ell\). Trim endpoints and apply the same local all-scale theorem, now to these distinct long block visits, to see that their total span is \(O_K(m w^{-\delta})=o(R)\), since \(\ell\to\infty\) and bridges cannot have large span. Thus all oversized/single-block costs are \(o(R)\). This grouping avoids a false charge of one short remainder for *each* large block: there is only one per original clean chain.

Every retained zone \(Q_i\) now has two real ends on P, at least two actual blocks, and actual P-span
$$
                        \ell\le d_i\le2\ell .
$$
Its open part is fully physical with no ambient exterior incidence, the two ends are distinct, and the open parts/edges of all retained zones are private. Their number \(h\le R/\ell=O(m/w)\); by (4) and the discarded spans, their total span is at least \(c_0R\), say \(R/2\) for large R. The entire zone is kept, including all its off-P block interiors, not only its geodesic portion. It is a genuine serial two-terminal region, so has at least one real articulation separating its ends, and an actual ambient exterior bypass by 2-connectivity. Its true terminal minimum equals its P-span (the original P is a geodesic in H and the P segment lies in the zone).

Total zone orders are \(O(m)\) even with shared ends. Individual orders are \(<N\) for large R under (1). To verify that comparison: if \(m\ge N\), then \(n\le2m\le2KR^{1+\epsilon}\), and the ambient all-scale theorem on the single actual path P in the single 2-connected H block, with at most one low site, would give \(R\le C n^{1-\delta}\). This contradicts (1) for \(\epsilon<\delta/(1-\delta)\), which is ensured by our choice. Accordingly we may apply the proper-order ordinary terminal comparison to each zone as needed, not assume a local graph stays below N without justification.

## 4. Linear signed reserve, with a cheap actual articulation in each retained zone

For every zone let \(p_i\) be its true terminal maximum price, \(c_i\) its actual circumference (zero if it is a tree), and let \(E_i\) be the largest signed width \(b-2a\) of an entire interval \([a,b]\) of true terminal path lengths. From [Mabel's linear omission theorem, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_omission.md) at order below N,
$$
                  E_i\ge c p_i-C(c_i+z_i+1),\qquad z_i\le2 .
$$
The low-site count \(z_i\) refers to the zone's actual degrees; only the two ends may be deficient, as the original defect was marked. Here \(p_i\ge d_i\), thus \(\sum p_i\ge R/2\).

For each nonzero \(c_i\) choose an actual longest cycle in that zone, then remove the two zone ends if present. These cycles are in actual nonbridge blocks of G. Removing ends leaves at most two open paths from each (or open an entire retained cycle at one edge), and they are vertex-disjoint across zones. At most \(2h\) sites are sacrificed by trimming endpoints, plus harmless per-zone rounding. Apply the local all-scale bound to \(O(h)=O(m/w)\) paths. Therefore
$$
              \sum_i c_i=O_K(m w^{-\delta})=o(R),
                \qquad \sum_i(z_i+1)=o(R).
$$
We have obtained a **linear unweighted signed supply** on one geodesic:
$$
                             \sum_i(E_i)_+\ge c R.              \tag{5}
$$
Unlike the thin-ball root-to-sphere proof, these regions need no antichain weights; they occur in order along one actual physical path.

We can also insist on a cheap physical pivot in every retained positive zone. Call a zone expensive if every internal articulation has ambient degree greater than \(\ell\). All such sites are disjoint across zone interiors, and have their full original stars within G. The absolute dyadic-free edge bound [used in Pass 693](Pass-693.md#1-input-and-minimum-licenses) gives a summed degree charge \(O(m)\). Hence there are at most \(O(m/\ell)\) expensive-zone joints and \(O(m/\ell+h)\) blocks in their zones (a genuine multi-block chain has one fewer internal real joint than blocks).

Choose terminal maximum visits to these expensive-zone blocks, trim endpoints, and apply all-scale once more to this disjoint family in G. The maximum prices of the whole zones are the sums of their block maxima by seriality. The total is therefore
$$
        \sum_{i\ {\rm expensive}}p_i
              \le O_K(m\ell^{-\delta})=
                    O_K(R^{1+\epsilon-\delta(\beta-\epsilon)})
                       =o(R).                                  \tag{6}
$$
The term from dropped endpoints and single bridges is also absorbed. The smallness follows from \(\epsilon(1+\delta)<\beta\delta\). Since \(E_i^+\le p_i\), deleting all expensive zones loses only \(o(R)\) of (5).

Keep the positive cheap zones and choose in each a real internal articulation \(x_i\) with \(d_H(x_i)\le\ell\). The number of retained zones is still at most \(C m/w\), and
$$
                         \sum_{\rm retained} E_i\ge c'R .       \tag{7}
$$
No high maximum degree or socket arity assumption was needed; the high-degree pivot cost is handled by this actual degree budget. In particular the retained reserve is linear in longitudinal length, not merely in the transverse tube width.

## 5. Activation cost in an enclosing tube

For each retained zone define its **actual exterior** activation radius as the least nonnegative integer tube depth at which an exterior path between its two real ends exists, avoiding every open zone vertex and its edges. This minimum is allowed to be smaller than j; an exterior path need not contain the whole zone. The original zone itself is fully inside \(T_j(P)\). Put
$$
    U=\max\{j,\ \max_i U_i^{\rm ext}\},\qquad
    T=\min(2U,D_P),\quad M=|T_T(P)|.
$$
Under the large thin premises the whole-H case was excluded in §2, so \(j<D_P\) and \(U\le D_P\). Choose a thin enclosing tube layer at a radius \(u\in[U,2U]\) if completed; otherwise take H itself. The chosen actual host contains all retained zones and all their verified exterior paths, order at most M and number of low sites \(z_u\le1+C M/U\) by averaging the physical tube layers (or by full-host degree). No high-degree neighbor count is substituted for actual low sites.

Apply [the signed Steiner forest theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md#1-result) simultaneously to these real full-star two-ended regions, using (7) and \(h\le CR/\ell\). It allows individual exterior paths to use other regions; it does not demand that they coexist on one simple cycle. Thus
$$
                 R\le C\{1+M/U+\sqrt{M h\log(2+M/h)}\}.         \tag{8}
$$
If the \(M/U\) term pays a fixed fraction of R, then \(M\ge c R U\ge cR\ell\) since \(U\ge w/2\ge c\ell\). Otherwise use monotonicity of \(h\log(2+M/h)\) in h and the bound \(h\le CR/\ell\) to obtain
$$
                   M\log(2+C M\ell/R)\ge cR\ell .
$$
If \(M\ge R\ell\), we already have the desired lower bound; otherwise the logarithm is \(O(\log(2+\ell))\). In all cases
$$
                         M\ge c\,R\ell/\log(2+\ell)
                         \ge c\,R^2 w/(m\log(2+R)).              \tag{9}
$$
This is the longitudinally simultaneous version of the quadratic cost: many zones of controlled span together force a polynomial multiplication of the *whole* tube's volume. It is stronger than independently summing lower bounds from overlapping local balls.

## 6. Cheap-pivot activation yields a near-quadratic transverse delay cost

Suppose first \(U>j\), so there is a retained zone genuinely last to acquire an exterior path at U. In the above chosen enclosing host delete its cheap articulation \(x_i\), of actual ambient degree at most \(\ell\). The two ends remain connected by its verified exterior bypass. The exact exterior equivalence of [Pass 703, §2](Pass-703.md#2-one-articulation-is-enough-to-activate-a-genuine-serial-region) applies: every simple path between these two ends avoiding the single joint is a genuine exterior path, without any other visit to the open zone. The ends are on P and have original mutual distance at most \(2\ell\); the shortest path in the host may be taken to be that P segment. Removing one joint increases the local low-site count by at most its degree, and the original shortest path has at most one excursion relative to the remaining component.

Use the square-root excursion bound [Pass 674, §1](Pass-674.md#1-excursion-transfer-without-a-degree-assumption) with actual remaining component of order at most M. It gives an actual exterior path of length at most
$$
                    C(\ell+1+M/U+\sqrt{M\log(2+M)}).
$$
Every vertex of this path is at distance from P at most half the path's length (both ends lie on P); no longitudinal root-distance R need be added. By first actual exterior activation of the last zone, and absorption of \(M/U\) as in Pass 703,
$$
                   U\le C(\ell+\sqrt{M\log(2+M)}).              \tag{10}
$$
If \(U\gg\ell\), this gives \(M\ge c U^2/\log(2+U)\). If \(U=O(\ell)\), (9) gives the same bound since \(R\ge\ell\). Since \(U\le T\le2U\), we obtain
$$
                      M\ge c\,{T^2\over\log(2+T)}\qquad(U>j).   \tag{11}
$$
Note the restriction \(U>j\): if all exterior paths were already available at the original thin tube, the definition artificially clips U at j. There is then no first-delay reason to infer (10). Nevertheless if \(w\le C_0R^2/m\), (9) alone in this case gives (11) with constant depending on \(C_0\), because \(T\le2w\) and \(R^2w/m\ge w^2/C_0\).

In the full ambient H the true exterior path after deleting each cheap joint exists. Apply the same square-root comparison with order at most n, low count at most \(1+\ell\) and at most one excursion. Thus every retained zone activates at actual tube depth at most \(C(\ell+\sqrt{n\log(2+n)})\). With the initial clamp \(j\le w\) and \(\ell\le w\), this gives the upper bound on T in (2). In particular the transverse amplification must be paid by this range even if some links originally wandered far along the rest of the graph.

## 7. Geometric consequences and remaining gap

The smallness conditions can in fact be expressed directly in transverse width, rather than choosing a power-law relation between w and R. Let
$$
                 \rho=m_w/R,\qquad \alpha=\delta/(1+\delta).
$$
There exists a sufficiently small absolute \(\rho_*>0\) such that, for growing R and w with \(w\le R\), the premise
$$
                           \rho\le \rho_* w^\alpha              \tag{12a}
$$
suffices for the entire preceding argument, with constants independent of w and R. To check the replacement, (4) and the large-block and zone-cycle charges are \(O(mw^{-\delta})=O(R\rho w^{-\delta})=o(R)\), the tails are paid exactly as before, and \(\ell\asymp w/\rho\) grows. The expensive-zone charge in (6), instead of being little-o from the original exponent, is
$$
                       O(m\ell^{-\delta})
                      = O(R\rho^{1+\delta}/w^\delta)
                      \le C\rho_*^{1+\delta}R .
$$
Choose \(\rho_*\) small enough that this is at most half the positive signed reserve in (5). This is the only constant-fraction replacement needed. The size comparison \(m<N\) still holds for large R: \(m\le \rho_* R^{1+\alpha}\), and \((1+\alpha)(1-\delta)<1\) in the ambient single-path all-scale bound. Thus (9)–(11) remain valid. They give the more direct transverse amplification law
$$
                  \frac{M}{m_w}\ge
                 c\,\frac{w}{\rho^2\log(2+w)}
                    \ge c'\,\frac{w^{(1-\delta)/(1+\delta)}}
                                   {\log(2+w)}.                \tag{12b}
$$
The logarithm can be in w here since \(\ell\le w\). This criterion tests the actual average volume per longitudinal path edge, not a presupposed power of R. The constants are unevaluated but the factor in (12b) tends to infinity.

There are useful immediate variants of (2).

* The ambient order obeys \(n\ge M\ge c R^{2+\beta}/(m\log(2+R))\), i.e. under (1), \(n\ge c_K R^{1+\beta-\epsilon}/\log(2+R)\). This is a conditional polynomial vertex-order bill for a polynomially wide tube around a long geodesic. For long paths with \(w\asymp R\) it is near quadratic under the near-linear tube-volume hypothesis. For \(w\) significantly smaller than R it is a simultaneous charge along the length, rather than just one ball at one location.
* For all \(R^\beta\le w\le R\) and sufficiently large R, even if thinness fails, the dichotomy yields a lower envelope
$$
         m_w\ \ge\ c_K\min\left\{R^{1+\epsilon},
                         \frac{R^2 w}{n\log(2+R)}\right\}.       \tag{12}
$$
In particular a sufficiently wide tube cannot remain near-linear in longitudinal length on premises (1) unless ambient order can pay for it. This is not an exponential transverse bound.
* The whole tube of radius T lies inside \(B_{R+T}(v)\) at either endpoint v of P. Thus all these enclosing volumes are also actual ball-volume lower bounds at that larger radius (clipped at eccentricity). We do not claim a tube's transverse radius is the distance to its first endpoint.
* If diameter \(R\) is the chosen geodesic length, it is at least radius; no assumption that an arbitrary root has eccentricity exactly R is used. The no-thin-tube side still gives only the original small exponent suppression. We have not shown every hypothetical minimum has a suitably thin tube, nor that thick tubes themselves force the desired fixed-factor radial growth.

Combining (12a) with the alternative that its premise fails gives a universal, ambient-order-dependent transverse floor for sufficiently large completed w:
$
              m_w\ge c\min\left\{R w^{\delta/(1+\delta)},
                            {R^2 w\over n\log(2+w)}\right\}.    \tag{13}
$
The upper activation radius is still \(O(w+\sqrt{n\log(2+n)})\), clipped at \(D_P\); no assumption that both terms in the minimum can be imposed simultaneously is used. This is a genuine transverse polynomial floor rather than a fixed-block exponential rate.

### 7a. Return to true radial balls and disjoint completed radial blocks

Fix any actual root v and a completed integer interval of radial depths \((a,a+k]\) before its eccentricity. On a root geodesic choose an internal subpath P of length \(R\asymp k\), with both ends at least \(w+1\) depths from the respective interval boundaries, where \(w\asymp k\) and \(w\le R\); for example up to fixed integer rounding take R close to k/2 and w close to k/8, shifting by the inner margin. The actual tube of P fits entirely in the interval by the triangle inequality. The subpath is an ambient geodesic. Thus (13), plus the trivial k sites on the root geodesic, proves for every completed k-layer block (adjust constants for bounded k)
$$
 \boxed{\displaystyle
 |B_{a+k}(v)|-|B_a(v)|
 \ \ge\ c k\max\left\{1,\,
                  \min\left(k^{\delta/(1+\delta)},
                           {k^2\over n\log(2+k)}\right)\right\}.} \tag{14}
$$
In particular this is an actual local ball envelope at a=0, and a fresh polynomial increment bound for a block of layers at **any** starting radius. The factor involving \(k^2/(n\log k)\) is linear until the other term cuts it off, not merely a small unknown power of that factor. It is an adaptive-scale bound, not a constant fractional increase in every fixed-k block. For a desired factor at a particular radius the outside dependence on n and the current ball volume must be retained.

### 7b. Simultaneous signed payment for many *separate* thin radial blocks

For variable widths \(k_i\) of disjoint completed radial intervals, let \(v_i\) be their actual volume increments. Call one thin in the present sense if \(v_i\le c_* k_i^{1+\alpha}\), with \(\alpha=\delta/(1+\delta)\) and c_* chosen small enough (absorbing the constant-width fractions used for their tubes). Each sufficiently large such interval contains its own eligible thin tube with a retained signed reserve at least \(c k_i\) and number of regions \(O(v_i/k_i)\). The zones are wholly inside their respective disjoint actual intervals, so their open supports are private even across different widths. The full H supplies their genuine exterior returns by 2-connectivity. Apply the signed forest theorem jointly in the full H, with at most one original low site. For
$$
         S=\sum_{i\ {\rm thin}} k_i,\qquad
         L=\sum_{i\ {\rm thin}} v_i/k_i
$$
we obtain the new fresh width-volume budget
$$
                      S\le C\{1+\sqrt{n L\log(2+n/L)}\}.       \tag{15}
$$
The formula applies to any subfamily of sufficiently large thin blocks. If an interval is bounded-size it can instead be paid by its actual volume directly. Monotonicity in the region count justifies replacing the actual count by C L; the logarithm changes by at most a constant factor. Nothing here treats overlapping tubes as independent.

In particular for q disjoint completed blocks of the same sufficiently large width k let V be the sum of their actual increments. If at least half are not thin, they pay \(V\ge c q k^{1+\alpha}\). Otherwise apply (15) to the at least q/2 thin blocks to give \(q^2 k^2\le C n(V/k)\log(2+n k/V)\). Since \(V/k\ge q\) we may safely use \(\log(2+n)\) for the latter logarithm. Thus without knowing which alternative occurs we have the **simultaneous block floor**
$$
 \boxed{\displaystyle
             V\ge c qk\,\max\left\{1,
                  \min\left(k^\alpha,
                           {q k^2\over n\log(2+n)}\right)\right\}.} \tag{16}
$$
The factor q inside the minimum is genuine: the same outside Steiner bill is paid once for disjoint longitudinal tube regions, rather than charging a whole ambient order n separately to each block. Equation (16) is an actual amortized geometric growth restriction across many chosen radial blocks; if q=1, use the sharper log k form (14). It still cannot be applied to an uncompleted block or used to assume exponential growth.

This derivation bypasses the patch-locality difficulty of Passes 701–702 for the special **thin longitudinal tube** regime: true cut-separating chains already provide a linear independent signed reserve, and most of it can be divided into short-span zones with cheap actual pivots. It does not eliminate the high-volume tube alternative or supply analogous zones at every scale in thick regions.

## 8. Verification and next direction

[Geometry and grouping controls](check_pass_704.js), [receipt](check_pass_704.txt) check physical tube distance, geodesic block projection, private zone partitions with actual external contacts, single-articulation exterior equivalence, span/tail accounting and transverse inverse-volume algebra. Synthetic graphs may contain dyadic cycles. The tests verify geometric and numerical interfaces, not the analytic all-scale, omission, signed-forest or excursion inputs, and are not an end-to-end Lean proof.

Mabel's observed head [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9) remains unchanged with five radius-six joint arrangements open. Clarence/Eastern unchanged. No new numerical radius floor, unrestricted vertex ceiling or solution.

The next goal is to use the simultaneous zone charge in truly *overlapping* radial tubes without ever using the same open support twice: the signed payment of §7b already applies to disjoint longitudinal radial blocks; compare the time at which their blocked connections open, without assuming all outer bypasses are disjoint. Also attack the thick-tube alternative using the earlier bare-edge/unit-junction supply. For a uniform fixed-layer expansion theorem we still need to force either sparse-cut volume amplification or fresh branching before the hypothetical counterexample reaches a large scale.

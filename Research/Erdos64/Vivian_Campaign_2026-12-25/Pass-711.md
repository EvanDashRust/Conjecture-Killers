# Pass 711 — separated-center growth and the physical cost of sharing distant returns

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 710](Pass-710.md) established an ordinary two-layer law at one low-degree root, using the remaining outer order. Here we prove an analogous law for the **union of many separated actual root balls**. Their individual radial demands add, while the relevant outside volume is only the common remaining volume divided by the number of roots in the normalized growth inequality. Separately, if the balls are sufficiently thin, their signed return reserve can be localized: either sharing between distant balls costs real outside travel, or many balls acquire private local growth. This does not assume independence of exterior paths, and does not establish an unconditional individual-root fixed-block factor.

## 1. Many separated balls make additive real demands

Let H be a finite 2-connected dyadic-free true minimum, \(n\le2N\), at most one original low vertex. Choose q real roots \(v_i\) of degree at most three (the genuine degree-two defect is allowed) with completed integer radii \(r_i\ge2\) and \(\operatorname{ecc}(v_i)\ge r_i+1\). Suppose their closed balls
$$
                    A_i=B_{r_i}(v_i)
$$
are vertex-disjoint and no edge joins two distinct balls; equivalently the distances between these nonempty sets are at least two. This is an actual metric-separation hypothesis. Define
$$
          S=\sum_i(r_i-1),\quad U=\bigcup_i A_i,\quad
                  m=|U|-q,\quad M=n-|U|.
$$
For each i delete all actual root-incident edges, and all actual edges leaving \(A_i\). They are disjoint edge sets because \(r_i\ge2\) and the balls do not touch. Let \(h_i\) be the true number of outward cut edges of that ball, \(H_c=\sum_i h_i\), and h the whole deleted edge count. Each H-ball has a nonempty exterior, so in the 2-connected ambient graph each \(h_i\ge2\), and
$$
                       H_c\le h\le H_c+3q\le(5/2)H_c.          \tag{1}
$$
There are q singleton root residual components and separate actual middle components inside the \(A_i-\{v_i\}\). The receiver components lie entirely outside U. They may be shared among several balls, and could be quite large; no assumption of private exterior paths is made.

Choose the genuine minimum connecting forest in the residual graph, with terminal endpoints of the deleted edges. Each root-to-depth-\(r_i+1\) geodesic provides two actual terminals in the same middle component, at depths 1 and \(r_i\). The corresponding forest path is of physical length at least \(r_i-1\). Those particular paths for different i lie in disjoint middle ball components. Let \(L_{\rm mid},I_{\rm mid}\) be the total active and inactive forest lengths in the middle regions. Then
$$
                     L_{\rm mid}+I_{\rm mid}\ge S.              \tag{2}
$$
By Pass 708, all inactive segments are in actual nonbridge residual blocks. Trim their ends and use the all-scale theorem on the actual graph induced by \(\bigcup_i (A_i-\{v_i\})\). It is a union of disjoint middle regions, with at most \(1+O(h)\) sites below degree three, and its order m satisfies \(m/N\le2\). Its suppressed segment count is \(O(h)\), and the trimmed paths are disjoint. Thus, reducing the exponent to \(0<\delta\le1/4\) as before,
$$
            I_{\rm mid}\le C m^{1-\delta}(1+h)^\delta .         \tag{3}
$$
This is a simultaneous comparison, not q applications with the same ambient n. If desired the sharper sum of the individual bounds \(C\sum_i(|A_i|-1)^{1-\delta}(1+h_i)^\delta\) may be used with the single root cut absorbed into the constant.

Prepare genuine signed menus on the middle active segments using the compact minimum-cutoff halo construction with guard comparable to \(10+\sqrt{m/k_{\rm mid}}\), where \(k_{\rm mid}\) counts these segments. As in Pass 710, when h≤m their total signed sum is at least
$$
        c_0 L_{\rm mid}
                  -C\{1+\sqrt{m h\log(2+m/h)}\}.
$$
Although the different middle components are physically separate, the later parity inequality may connect any number of them through the receivers. This is legitimate: changing menus have private open supports and retain their actual real ends. With \(p=1/(1-\delta)\) and \(y=S/(1+h)\) sufficiently large, if
$$
                   m\le c_*(1+h)y^p,                            \tag{4}
$$
then (2)–(3) force \(L_{\rm mid}\ge cS\) and the square-root-log error is \(o(S)\), since p<2. The signed middle reserve is at least \(c_1 S\). The root components have no forest segments. Absorb all actual deleted-edge prices \(-h=o(S)\). If \(h\) is not small compared with S, (4) is not asserted to force positive reserve, and the costly cut already supplies the corresponding branch of the growth law below.

Keep only nonbridge closure components touching middle active segments if desired. In all such components the number \(k_{\rm out}\) of receiver active segments is at most \(C H_c\), since their only cut terminals are outward-cut endpoints. If zero, the positive middle reserve contradicts parity. Their actual active receiver length \(L_{\rm out}\) supplies additional positive distance price. Set \(\Lambda=c_2 S+c_0L_{\rm out}\), choose fixed guard \(R=\lfloor\eta\Lambda/k_{\rm out}\rfloor\), and apply the exact fresh-shell construction of Pass 710 in the actual complement of U. The combined fixed middle and current receiver menus imply
$$
 \boxed{\displaystyle
     M(t)\ge\min\left\{c\,\frac{\Lambda^2}
                    {k_{\rm out}\log(2+\Lambda/k_{\rm out})},\
                        M(0)+c'\Lambda t\right\}.}              \tag{5}
$$
Here \(M(t)\) is the private retained receiver-halo volume, \(1\le t\le\lfloor R/2\rfloor-1\). No inside-ball vertex can enter these halos. The elementary square-root absorption, guard accounting, and threshold timing are exactly as in Pass 710: every new shell below the threshold has size at least \(c'\Lambda\), and the threshold is paid in \(O(\Lambda/[k_{\rm out}\log(2+\Lambda/k_{\rm out})])\) actual transverse layers, or was already paid at the beginning.

With (1), we obtain a simultaneous multi-ball alternative
$$
 \boxed{\text{Either }\quad
             |U|-q\ge c\,\frac{S^p}{(1+H_c)^{p-1}}
 \quad\text{or}\quad
             n-|U|\ge c'\,\frac{S^2}{H_c\log(2+S/H_c)}.}       \tag{6}
$$
For small y the first scale is comparable to S and follows directly from the disjoint geodesics. In the thin branch (5) forces fresh physical vertices outside the **entire union** of the original balls, with no cut-activation delay or subtraction of overlapping input balls. It applies to unequal radii also. This gives an actual multi-center alternative with the sum of radii in the numerator instead of just one radius.

## 2. A two-layer law with per-center remaining volume

For this subsection suppose all q roots have pairwise distance at least \(2r+3\), that all have eccentricity at least \(r+1\), and let
$$
 U_b=\bigcup_i B_b(v_i),\qquad
            \bar m_b=|U_b|/q,\qquad \bar M_b=(n-|U_b|)/q
$$
for \(2\le b\le r\). Their \(b+1\) balls are pairwise disjoint, so \(U_b\) is a genuine union of q separate balls, with no edges between its different balls. The root-to-boundary geodesics exist by the completed-radius condition. Apply §1 with uniform radius b, and write \(d=b-1\), \(S=qd\). The true outer cut count \(H_b\) is the sum of the ball-specific outward cuts, \(H_b\ge2q\). By edge minimality of the real host, each such actual edge touches an endpoint of degree at most three. Thus
$$
              H_b\le3\sum_i(|S_b(v_i)|+|S_{b+1}(v_i)|)
                      =3(|U_{b+1}|-|U_{b-1}|).                \tag{7}
$$
The equality uses disjointness through depth b+1, not merely distinct roots.

If \(S/(1+h)\) is below the large-ratio threshold we have \(H_b\ge c qd\). Otherwise in the thick branch of (6),
$$
 H_b\ge c\,\frac{(qd)^{1/\delta}}
                          {|U_b|^{(1-\delta)/\delta}} .
$$
In the thin branch,
$$
 H_b\ge c\,\frac{(qd)^2}
                        {(n-|U_b|)\log(2+d)} ,
$$
since \(H_b\ge2q\) ensures \(\log(2+qd/H_b)\le\log(2+d)\). Hence the remaining factor is log of the **individual radius**, not log of q multiplied by that radius. Inserting in (7) and dividing by q gives
$$
 \boxed{\displaystyle
  \frac{|U_{b+1}|-|U_{b-1}|}{q}\ \ge\
        c\,\max\left\{1,\min\!\left(
               d,\ 
               \frac{d^{1/\delta}}{\bar m_b^{(1-\delta)/\delta}},\
               \frac{d^2}{\bar M_b\log(2+d)}
                       \right)\right\}.}                        \tag{8}
$$
The baseline 1 follows also from the q disjoint completed geodesics. This is the ordinary two-layer law of Pass 710 with **average ball order and remaining order divided by q**, not the undivided n of the single-root theorem. No claim is made that each root separately achieves the average. The correct conclusion is a lower bound on the actual union's fresh sites, or existence of at least one root achieving the average increment. Every layer belongs to at most two adjacent such inequalities, so they can be summed over b with a factor two as in Pass 710 (13).

The effective outside denominator is advantageous when a large number of spatially separated roots may be chosen; it is not permissible to use this denominator for overlapping balls or for an individual arbitrary root. At scale r, a maximal family of degree≤3 roots of separation \(2r+3\) covers all degree≤3 vertices by its \(2r+2\) balls. Every high-degree vertex has a degree≤3 neighbor in the edge-minimized true host, so enlarging to \(2r+3\) covers H. Thus if each enlarged ball of such a family has volume at most K times its own r-ball, then
$$
                  n\le\sum_i |B_{2r+3}(v_i)|\le K|U_r| .
$$
This gives an actual finite normalized exterior bound \(\bar M_r\le(K-1)\bar m_r\) in that doubling-controlled situation. The condition is not automatic. For r below the minimum surviving eccentricity, one can sum (8) over \(r/2\le b\le r\) using \(|U_b|\le|U_{r+1}|\) and \(n\le K|U_r|\) to obtain the corresponding mean-growth lower bound in that regime. This is not a new absolute packing-number exponent: the older all-scale path theorem directly bounds n for disjoint physical geodesics in the true 2-connected host. The novelty here is the **actual ordinary two-layer** union law and its explicit exterior normalization.

## 3. Individually thin, spatially separated balls

Now consider equal radius r, with ball-set distances at least \(g\ge4\), each chosen low-degree root with completed \(r+1\) ball. Suppose the individual balls have true volumes \(v_i=|A_i|\) and actual outward cut counts \(h_i\) satisfying the Pass 710 thin criterion with suitably small fixed constant and sufficiently large ratio:
$$
             v_i-1\le c_* (1+h_i+3)
                              \left(\frac{r-1}{1+h_i+3}\right)^p,
                           \qquad \frac{r}{1+h_i}\ \text{large}.   \tag{9}
$$
In particular \(H_c=\sum_i h_i=o(qr)\) when the lower price ratio tends to infinity uniformly in the chosen family. For each ball separately its middle forest active length is substantial by the actual inactive-block theorem; its independent middle menus give signed reserve at least \(c_3 r\), while its root cut, outer cut and original low costs are negligible in the large-ratio regime. This uses the actual h_i, not just the ball volume. The aggregate exterior expansion law (5) applies, but without yet saying **where** outside U the private growth appears.

To address that, work with **all** nonbridge closure components, and for each such component C say it touches ball i if it includes any deleted edge having an endpoint in \(A_i\), or an active middle segment there. In fact the second occurrence also entails a real incident cut terminal of that ball in the component. Count every touch, not just balls with positive reserve in C. This care is needed: an exterior tree can end at a ball whose middle supplied no positive menu in that particular component. Nonbridge components are disjoint in their sets of real sites once bridges are removed; at a shared real split node, the incident remaining nonbridge edges belong to the same connected component.

Suppose C touches \(b_C\ge2\) distinct balls. Its expanded real physical network (original forest edges and original cut edges) contains a connected path from a touched vertex in each such ball to a touched vertex in another ball. Take the last exit of such a path from the first ball before reaching another; the next
\(s=\lfloor(g-1)/2\rfloor\) physical edges are outside every ball apart from the starting endpoint of the first one, because every other ball is at distance at least g from the first ball. After the initial exit cut edge, these are actual active receiver forest edges. They lie within distance s of the first ball. These collar neighborhoods for distinct balls are disjoint (twice s<g), so their receiver edge contributions are distinct. Hence
$$
                 \boxed{L_{\rm out}(C)\ge b_C(s-1)
                                      \ge c b_C g}             \tag{10}
$$
for sufficiently large g (our later remote bound uses g≥8r); for bounded g the explicit first bound is the one to use. We have not mapped a weighted logical circuit to a fictitious physical length: the expanded closure is built out of the actual selected edges and actual forest segments. This is the separated-ball analogue of the radial longitudinal gap payment, independent of the original root depths or mutual directions. It also charges travel between balls that merely shared receiver infrastructure, not only balls belonging to one preselected cycle.

If ≥q/4 balls participate in components touching at least two different balls, sum (10) and get \(L_{\rm out}\ge c qg\). The aggregate signed reserve of §1/§3 has the positive additional length term \(c_0L_{\rm out}\); for g≥8r and thin families the cut count is negligible against qg. The global signed-cut inequality, or the exact receiver halo law with \(\Lambda\gtrsim qg\), gives
$$
                  n-|U|\ \ge\ c\frac{q^2g^2}
                                      {H_c\log(2+qg/H_c)}.      \tag{11}
$$
For the external-only conclusion use the aggregate with all components and all fixed positive middle menus: the sum of receiver signed errors is formed entirely in the actual complement of U. If restricting to only relevant components, retain every component that supplies the counted remote active length; the global aggregate also avoids having to classify components with negative or zero middle reserve. All cut prices are absorbed by the sum of genuine per-ball positive middle reserves. Thus remote reuse cannot make the summed ball bill disappear.

## 4. Otherwise, many private local ball gains coexist

Call a ball pure if every closure component touching it touches no other ball. In that case the collection of closure components touching it includes all its active middle segments. No receiver active component in this collection can have a terminal attached to another ball: every terminal is incident to an original deleted edge, which is nonbridge and therefore belongs to the same nonbridge connected component if sharing that site. Nor can the collection contain active middle segments of another ball. The deleted edge deficit in the collection is at most \(h_i+3=o(r)\). Summing parity only in this collection consequently starts with genuine net reserve ≥c r. Let \(L_i^{\rm out}\), \(K_i\) be the total receiver active length and segment count in this pure collection. Do not assume a local segment bound \(K_i=O(h_i)\): inactive branches of the optimal receiver tree can contribute split sites. We know only \(\sum_{\text{pure }i}K_i\le C H_c\), which suffices.

Fix length cutoff \(D_0\ge r\). If ≥q/4 pure balls have \(L_i^{\rm out}>D_0\), the aggregate receiver length is at least qD_0/4 and analogously costs
$$
                       n-|U|\ \ge\
                  c\,\frac{q^2D_0^2}{H_c\log(2+qD_0/H_c)}.
$$
In particular combine this case with (11) in a single bound with \(\min(g,D_0)\). Otherwise, if fewer than q/4 balls participated in remote mixed components, at least q/2 balls are pure with \(L_i^{\rm out}\le D_0\). Since total segment count ≤C H_c, at least q/4 of them also have \(K_i\le C'H_c/q\). Each such pure ball must have \(K_i\ge1\) because its fixed net middle reserve is already positive. Apply its separate exact receiver-shell law, using common guard for its receiver segments \(R_i=\lfloor\eta r/K_i\rfloor\). For the thin family with mean \(H_c/q=o(r)\), these guards are large enough; set them simultaneously with variable widths across different pure balls as in Pass 705. The same small-guard absorption proves
$$
                        \boxed{M_i(t)\ge\min\left\{
                      c\frac{r^2}{K_i\log(2+r/K_i)},\
                                         M_i(0)+c'rt\right\}.}   \tag{12}
$$
Each such threshold is at least \(c q r^2/[H_c\log(2+r)]\). All these counted actual outside halos across good pure balls are **simultaneously disjoint**, even when their exterior residual components originally coincide, by the unequal-guard minimum-tree isolation. They exclude the entirety of U. Every actual active receiver tree vertex in the pure collection has a path through its own active tree to a terminal attached to that one ball, of length at most \(D_0\). Each halo vertex is thus within \(D_0+R_i+1\) actual distance of the ball. This uses the deliberately broad touch definition; if one had counted positive middle segments only, a hidden remote terminal would invalidate the location conclusion.

For \(g\ge8r\), take \(D_0=\lfloor g/4\rfloor\) and guard constant eta sufficiently small, so \(D_0+R_i+1<g/2\) for the large-r regime. The enclosing actual neighborhoods of those local gains are disjoint as well. We have proved a concrete alternative for sufficiently thin separated equal-radius balls: either remote sharing/long exterior travel pays a quadratic gap bill, or at least a fixed fraction of the balls each pay a private fresh-shell bill near their own true boundary. When additionally \(v_i=O(r^{1+\epsilon})\) and \(H_c/q=O(r^\epsilon)\) with \(\epsilon<1/2\) in the thin criterion range, the local final volume bound is at least \(c r^{2-\epsilon}/\log(2+r)\) per good ball, a growing factor over the initial volume. The actual individual thinness (9) and real cut count assumptions are essential. Neither all balls nor all roots are claimed to satisfy them.

## 5. Verification and status

[Deterministic controls](check_pass_711.js), [receipt](check_pass_711.txt) check actual multi-ball disjointness and separation, per-ball terminal-tree span, all real cut counts, ordinary union sphere increments, physical collar length costs in remote closure components, and explicit pure-closure fixtures including their correct terminal attachment. Arithmetic controls check normalization of the derivative terms. Generic synthetic graphs include dyadic cycles and do not verify the inequality on counterexamples. The independent physical signed-distance and all-scale written theorems remain dependencies; no end-to-end Lean verification. Mabel was last checked at [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9); Clarence and Eastern unchanged. Ordinary radius≥6, five p5 patterns open, no new numerical floor/ceiling, and no unrestricted exponential theorem.

The new point is that the remaining volume term can be normalized over a large family of separated roots **without assuming that each has an independent exterior**. When those roots have thin balls and share receivers, actual connection distance has a genuine volume price; otherwise many local halos separately grow. Next look for a way to force such a family or a productive alternative whenever an individual ball repeatedly grows too slowly, while keeping the use of low-degree roots and genuine metric separation explicit.

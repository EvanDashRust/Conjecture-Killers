# Pass 713 — slow balls force shared remote escape, then serial collapse at a radial collar

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass adopts and sharpens an independently proposed many-root remote-escape obstruction. It complements [Pass 712's typical-root polynomial lower volume](Pass-712.md): what if a particular large completed ball is exceptionally thin anyway? We find polynomially many thin separated subballs in its central portion. Almost all of their active middle travel has to belong directly to actual nonbridge closure components escaping far into the original ball. The number of these remote components is small. After cutting the closure at a thin outer collar, almost all that middle travel becomes **real bridge edges of the truncated closure**, on only a small number of serial bridge-block chains. We also give a direct outward payment from the same bank after adding the collar cut. This is a concrete collective sharing and separator obstruction, not an exponential-growth theorem.

## 1. A near-linear ball supplies a bank of separated thin subballs

Use a true 2-connected edge-minimized dyadic-free minimum H, \(n\le2N\), with at most one original low site. Every edge has a degree≤3 endpoint. Fix an actual root v, a completed radius R≤ecc(v), and suppose
$$
                          m=|B_R(v)|\le K R^{1+\epsilon},        \tag{1}
$$
for K fixed and sufficiently small fixed \(\epsilon>0\). Let \(\delta\le1/4\) be the previous all-scale exponent. Set \(r=\lfloor R^\beta\rfloor,\ g=\lfloor R^\gamma\rfloor\) for fixed exponents
$$
       0<\beta<\gamma<1,\qquad
        \gamma+\epsilon<\beta(1+\delta),\qquad
        3\beta-2\gamma>2\epsilon,\qquad
        1-\gamma-\epsilon>0.                                  \tag{2}
$$
For example take \(\beta=1/2,\gamma=1/2+\delta/8,\epsilon=\delta/32\) or any smaller positive epsilon. All constant factors and rounding are harmless for sufficiently large R.

On the first half of an actual radius-R geodesic select \(q_0\asymp R/g\) sites at true separation at least 4g. If necessary move each by at most one edge to a degree≤3 vertex (by edge minimality every high vertex has a low-degree neighbor). Their distances are still at least \(4g-2\); this is an actual metric bound from the geodesic, not tree-coordinate distance alone. The final geodesic endpoint guarantees each selected root has eccentricity≫r. Their \(r+1\) balls are disjoint, all lie in \(B_{R/2+O(r)}(v)\), and their set distances are at least g for large R.

Use one common integer cut level \(b\in[\lceil r/2\rceil,r-1]\). Summing and averaging the actual cut-edge estimates \(h_i(b)\le3(|S_b(v_i)|+|S_{b+1}(v_i)|)\) over all centers and candidate levels gives
$$
                            \sum_i h_i(b)\le C m/r.
$$
Their total \(B_b\) volume is at most m. Discard the centers with volume or actual b-cut larger than a sufficiently large constant times the corresponding average. Markov's inequality retains at least a fixed positive fraction. Relabel the retained q centers:
$$
  q\asymp R/g,\qquad
  |A_i|=|B_b(v_i)|\le C m/q,\qquad
  h_i=h_i(b)\le C m/(qr),\qquad H_c=\sum_i h_i\le C m/r.         \tag{3}
$$
All \(A_i\) still have the original separation and central location. Delete the real root and b-outward cut edges of these balls, forming the full actual minimum connecting forest and closure J of Pass 711. All deleted-edge endpoints lie in \(B_{R/2+O(r)}(v)\). The q roots are singleton residual components. There are separate middle residual components inside each \(A_i-\{v_i\}\), and receiver components outside their union. The whole deleted-edge count is \(h=H_c+O(q)\le C m/r\), since each completed ball contains at least b+1 sites.

The inequalities in (2) ensure these are genuinely thin subballs, even though the initial assumption (1) was only on the large ball. In fact the local inactive-length estimate of Pass 708 in each middle graph gives
$$
         I_i\le C (m/q)^{1-\delta}(1+h_i+3)^\delta
               \le C m/(q r^\delta)=o(r).
$$
Here \(m/q\ge c r\) and the last ratio is \(O(R^{\gamma+\epsilon-\beta(1+\delta)})=o(1)\) by (2). Its real terminal tree spans at least \(b-1\ge c_1 r\), so each middle active total \(L_i^{\rm mid}\ge c_2 r\).

Prepare fixed physical menus on all their active middle segments, using a common guard \(10+\lceil\sqrt r\rceil\) and the minimum cutoff halos of Pass 705. For each segment f let \(E_f\) denote its chosen maximizing interval excess in its private restricted menu, and \(e_f\ge0\) its error bound relative to \(c_0l_f\), so \(E_f\ge c_0l_f-e_f\). Summing the local comparison estimates over these disjoint middle graphs gives
$$
 \sum_{\text{middle } f} e_f
       \le C\{1+h\sqrt r +m/\sqrt r+
                     \sqrt{h m\log(2+m/h)}\}
       \le C\{1+m\sqrt{\log(2+m)/r}\}=:E_* .                   \tag{4}
$$
The first bound uses actual local supports, excluded terminals, and concavity for the square-root-log sum. We may charge all errors in (4) even when using only a subset of segments. Rounding and per-segment fixed short prices are bounded by the guard term. Because \(3\beta-2\gamma>2\epsilon\),
$$
                       E_*/(qr)=O(R^{\gamma+\epsilon-3\beta/2}
                                                   \sqrt{\log R})=o(1).
$$
Also \(h=o(qr)\). Thus the aggregate chosen physical middle menus, even after all their genuine cut-edge prices \(-1\), give a net signed reserve at least \(c_3qr\). Every segment in the receiver forest is still available to be priced; no receiver activation or exterior path independence is assumed.

## 2. Nearly every subball directly uses remote closure components

All references to components below mean **connected components of the nonbridge-edge subgraph of the original expanded closure J**, not components of an abstract weighted quotient. Call such a component local if all its active receiver edges have both endpoints in \(B_{\lfloor3R/4\rfloor}(v)\). The middle edges and all selected cut edges are already central. A component with no receiver segment is also local. Every nonlocal component has an actual receiver vertex beyond depth 3R/4 (up to integer rounding).

The union of complete local nonbridge components may be priced separately from the rest by even-space parity. Their middle edges are some subset of the already fixed menus. Their total excess is at least \(c_0 L_{\rm mid,loc}-E_*\), where \(L_{\rm mid,loc}\) is the actual active middle length in those components. This inequality, from (4), is valid even if a chosen ball touches several different components and not all are local. In particular **we need not join all components touching a ball into an incidence group**: a partially included ball could contribute negative errors, but all such errors are already paid once in E_*.

Let k be the number of active receiver segments in the local components. If k>0, choose guard \(D=10+\lceil\sqrt{m/k}\rceil\) and use the ordinary minimum cutoff construction on just those segments, using the full original optimizing forest for all isolation comparisons. Because \(k\le C h\le C m/r\) and \(D=O(\sqrt m)=o(R)\), all these halos lie inside the original \(B_R(v)\), and their combined order is at most m. Their independent signed prices have total lower bound
$$
   c_0 L_{\rm out,loc}
               -C\{1+kD+m/D+\sqrt{k m\log(2+m/k)}\}
       \ \ge\ c_0 L_{\rm out,loc}-C E_* .
$$
All other segments are not used in this parity test; the full minimum tree remains in the geometric separation argument, so there is no invalid reoptimization or overlap. For k=0 the receiver sum is zero. Applying the circuit inequality precisely to the complete local components, and charging their actual deleted edges by at most h, gives
$$
                      \boxed{L_{\rm mid,loc}
                                    \le C E_*.}                 \tag{5}
$$
This is slightly stronger than a bound on the number of balls whose touched components are all local. Since every retained ball has \(L_i^{\rm mid}\ge c_2r\), at most \(O(E_*/r)\) balls can have less than \(c_2r/2\) middle active length in nonlocal components. Hence
$$
        \boxed{\text{all but }o(q)\text{ balls have }\Omega(r)
           \text{ middle active length in directly touched
           nonlocal closure components}.}                      \tag{6}
$$
There is no need to interpret this as membership in a group connected only through other balls. Each of these roots directly contributes real active edges to a component that reaches the remote collar. This proves and strengthens the independently suggested incidence-group obstruction.

## 3. The remote components share a narrow actual collar

Let G count the nonlocal components of J (not incidence groups). Every nonbridge closure component contains some deleted edge: the forest by itself has no cycle. Thus each nonlocal C touches some retained ball, at depth at most \(R/2+O(r)\), and reaches beyond \(3R/4\). Its actual expanded graph is connected and bridgeless. Every depth cut
$$
           5R/8\ \le j\ <3R/4-O(1)
$$
therefore crosses at least two actual edges of C. They are receiver active edges, because no selected ball or deleted-edge incidence lies in that collar. Distinct nonbridge components have disjoint edges. True edge-minimality consequently yields at every such j
$$
            2G\le h_H(j)
                    \le3(|S_j(v)|+|S_{j+1}(v)|).
$$
Sum across this collar within B_R to obtain
$$
                    \boxed{G\le C m/R\le C_K R^\epsilon.}      \tag{7}
$$
This is a genuine ordinary radial increment requirement of at least \(cG\) per two collar layers, not a transverse shell. In particular (6) and (7) imply that **one actual nonbridge closure component**, not merely an incidence group, touches at least
$$
             \boxed{c q/G\ge c_K R^{1-\gamma-\epsilon}}         \tag{8}
$$
of the selected separated subballs. This grows polynomially under (2). An individual ball may touch several components, but counting incidences gives the pigeonhole bound without assuming uniqueness. The graph cannot finance each subball by a separate remote network when its collar volume is so thin.

Also each nonlocal component contributes \(\Omega(R)\) actual active receiver edge length across this collar (sum its crossing edges). Thus the total actual receiver length is at least \(c G R\). Combining the fixed middle reserve \(\Omega(qr)\) with this positive active travel, and using the exact outside halo estimate of Pass 711, the complement of the selected balls must have order at least
$$
        c\frac{(qr+GR)^2}{H_c
                            \log(2+(qr+GR)/H_c)}.              \tag{9}
$$
In this expression H_c is the actual cut count from (3), not q unrelated copies of an ambient volume. Since \(G\le C h\le C H_c,\ h\le C H_c\) (each b-cut at least two edges), the ratio in the log is at most \(C R\) once we use \(qr/H_c\le C r\) and G/H_c bounded. Under (1)–(3), (9) entails the simpler true volume bill
$$
                           n\ge
                  c_K G^2 R^{1+\beta-\epsilon}/\log(2+R).
$$
Its qualitative meaning is the tradeoff: many independent remote components are costly, whereas few force many subballs to share a single nonbridge closure component. The actual upper bound (7) shows that the thin collar strongly restricts the independent-component escape option already.

## 4. Cutting the closure at a thin collar reveals serial bridge chains

Take a real cut depth \(j\) in the previous collar with
$$
                h_H(j)\le C m/R                                \tag{10}
$$
by averaging the cut-edge counts (both incident spheres are inside B_R). Let \(D_j^J\) be the set of actual edges of the expanded closure J that cross this cut; it has at most \(h_H(j)\) edges. Write \(J_{\rm in}=J[V(J)\cap B_j(v)]\). The original selected D edges are all in \(J_{\rm in}\). Forest segments of J may be subdivided into pieces by this truncation. We claim that only
$$
                              C E_*                             \tag{11}
$$
total physical forest length remains active (nonbridge) in \(J_{\rm in}\).

Here is the needed new isolation check. Split each original minimum-tree segment at every endpoint of a crossing edge of \(D_j^J\), keeping the entire original T unchanged for all comparisons. A retained piece inside B_j has no original terminal or branch in its interior. Its endpoints are original split sites or artificial split sites on the original path. Each crossing creates only constantly many pieces, so total piece count is \(O(h+|D_j^J|)=O(m/r)\), including short pieces. Activity within a piece is uniform because its internal sites have degree two in the truncated closure. For a long piece use the standard central interval and source interval with the guard \(10+\lceil\sqrt{m/k'}\rceil\), where \(k'>0\) is the number of active pieces in \(J_{\rm in}\).

The original minimum-forest replacement proof remains valid when using these artificial piece boundaries. A path off the original whole T between an interior source and a different piece (even another piece of the **same original segment**) must pay at least the guard-length nonterminal degree-two portion of its tree route toward the end of its current piece. It cannot reach another piece at the short exploration cost, or produce a shorter real central distance. Thus the same private halo isolation works, including across adjacent pieces of one original segment. The guard is \(O(\sqrt m)=o(R)\), so even if an off-tree path leaves B_j it remains inside \(B_R\). We explore in the **original F=H-D**, without deleting the actual collar edges in the physical graph. This is legitimate: \(J_{\rm in}\) is a circuit-selection graph only. The changed route still has its prescribed real split ends, an open interior disjoint from every other available route and from all original and artificial split sites. A circuit of \(J_{\rm in}\) therefore lifts to an actual simple cycle of H, even if its selected private detours leave B_j. We do not claim the resulting physical cycle is contained in the truncated graph.

All terminals with missing original D incidences are excluded from the central halos, and artificial split sites are paid by the fixed collars; no fictitious degree assumption on them is needed. The same signed-distance estimate now gives a total error ≤ \(C(1+m\sqrt{\log(2+m)/r})=C E_*\), because guard times piece count, cutoff boundary and square-root-log error are bounded using \(k'\le C m/r\) and total private halo order≤m. Use the even-space parity inequality **in \(J_{\rm in}\)**, where each of its nonbridge forest pieces has marginal one half. All surviving nonbridge D edges have signed price −1 and total count≤h; bridges of this truncated graph have no role in the parity inequality. Consequently its active forest length is at most \(C(E_*+h)\le C'E_*\), proving (11). The empty active case is trivial.

Every original active middle segment is entirely central, so it appears unchanged in \(J_{\rm in}\), now either still nonbridge or a bridge. At most \(C E_*=o(qr)\) total middle length can remain nonbridge. Hence all but \(o(q)\) balls each have at least \(c r\) actual original active middle length that has become bridges of \(J_{\rm in}\). This is an edge-length statement, not a claim of an induced physical bridge in H: the truncated closure is a chosen finite subgraph. The low-volume collar is essential to restoring the original cycles.

### Only \(O(h_H(j))\) serial chains can contain these newly bridging edges

There is a purely graph-theoretic characterization. In \(J-D_j^J\), contract each connected component of the nonbridge-edge subgraph, including isolated vertices, to a distinct vertex. The residual bridges become a forest of real bridge-block edges (one tree per residual connected component). Mark all images of endpoints of the removed edges \(D_j^J\), at most \(2|D_j^J|\) real marked vertices. In every tree retain its minimum subtree joining the marked sites, or nothing if fewer than two distinct marks occur. A bridge that was nonbridge in original J must belong to this retained subtree: otherwise one side of that bridge in its residual connected component contains no marked site, and adding back the removed edges cannot reconnect its ends. Such an edge would remain a bridge in J, a contradiction.

Suppress the unmarked degree-two vertices in these retained subtrees. Their nonempty paths between marks and branches number \(O(|D_j^J|)\), by the elementary tree degree sum. Thus every newly bridging middle edge from the previous paragraph lies on one of at most \(C h_H(j)\) **serial bridge-block chains** of this quotient forest. The edges are actual bridges of \(J-D_j^J\); contractions merely identify the residual nonbridge blocks. There is no assertion of a numeric length for a contracted vertex. Each chain can be lifted to a physical path using its actual bridge edges and connections through successive residual blocks (those blocks are disjoint), but different chains may meet in a contracted block or share such internal paths, so we count their disjoint **bridge edges**, not independently routable whole lifted paths.

Label each newly bridging middle edge by its actual selected ball. Almost all q balls have a substantial number of these edges, so the number of distinct ball/chain incidences is at least \((1-o(1))q\). Some single serial chain therefore contains bridge edges from at least
$$
                         \boxed{c q/h_H(j)
                                      \ge c_K R^{1-\gamma-\epsilon}}    \tag{12}
$$
distinct retained balls. This is stronger than merely a component-level sharing claim: after removal of a small actual collar cut, their formerly active middle travel is organized along a small number of serial chains. The chain can meet a ball several times, so the pigeonhole counts distinct labels, not the number of visits. The requirement of a remote collar is now a physically specified potential obstruction for further proof work.

## 5. Direct outward shell payment with only the added actual collar interface

There is a complementary fresh-volume check on this same many-ball bank. This time add to the selected root and ball cuts **all actual H edges across a depth cut** j, with j chosen in the interval \([3R/4,R-1]\) by averaging, so \(h_H(j)\le C m/R\). This j need not be the earlier truncated-closure cut. The selected middle components and their genuine minimum connecting trees are unchanged (all selected balls lie entirely inside B_j); only the receiver components are subdivided. Use a genuine new minimum forest in the newly cut residual graph for this separate comparison, choosing the same original middle trees. The actual receiver components inside B_j have total volume at most m and terminal count \(O(h+h_H(j))\le C m/r\). Their signed negative deficit using optimized local cutoffs costs \(O(E_*)=o(qr)\). All selected cut edges, including the newly added collar edges, cost \(O(m/r)=o(qr)\). Thus the fixed middle bank has net positive reserve \(\Omega(qr)\) after absorbing every inner-receiver price as well. The only remaining active forest segments that may pay it are in the actual exterior of B_j, with count at most \(C h_H(j)\), not proportional to all ball cuts.

Apply the exact fresh-shell law of Pass 710 with this small exterior interface. With \(\Lambda=cqr+c_0 L_{\rm outer}\), it gives genuinely new physical private halos outside B_j, of order at least
$$
        c\frac{(qr)^2}{h_H(j)\log(2+qr/h_H(j))}
                   \ge c_K \frac{R^{2+2\beta-2\gamma-\epsilon}}
                                      {\log(2+R)} .             \tag{13}
$$
The stronger zero-activation fixed-guard statement holds with threshold \(c\Lambda^2/[k_{\rm outer}\log(2+\Lambda/k_{\rm outer})]\) and fresh transverse increments \(\Omega(\Lambda)\) until payment. Such sites cannot be financed in any retained subball, a gap within B_j, or any other inside region. At most m of the paid sites can lie in the collar \(B_R-B_j\). Since \(1+2\beta-2\gamma-2\epsilon>0\) for the concrete choices in §1, the right side of (13) grows faster than m; it therefore gives the same lower bound, up to constants, on actual vertices **outside B_R**. Their halo travel is within \(L_{\rm outer}+R_{\rm guard}\) of the actual j-cut face, as in the earlier end localization.

The direct single-root two-cut theorem can already produce comparable or stronger outward order bills for a uniformly near-linear ball. The point of (13) is the stronger structural attribution: this whole many-root reserve cannot be paid even after allowing all internal receiver forest growth before a genuinely sparse outer interface. Together with (6)–(12), it gives a way to attack the shared remote network rather than simply iterate an ambient size inequality.

## 6. Status and verification

Credit the independent proposed remote incidence-group mechanism; the main new refinements here are the bound (5) on local **active length** and hence direct component touches (6), the actual collar increment and sharing bound (7)–(8), and the newly bridging serial chains (11)–(12). The [deterministic controls](check_pass_713.js), [receipt](check_pass_713.txt) test bridgeless collar crossings, original-active edges that become bridges, their covering by the marked forest of contracted residual nonbridge blocks, the serial path count, and private central halo isolation even for artificial subdivisions of a single optimizing segment. Arithmetic controls check the exponent conditions. The generic fixtures can contain dyadic cycles and are not an end-to-end Lean proof.

No numerical radius floor, unrestricted order/circumference ceiling, or solution has been established. Polynomial ball volume at typical roots remains Pass 712's fallback result. Here the next obstruction is specific: can a long physical bridge-block chain of a truncated closure, carrying many independent positive middle menus, be eliminated by a bounded contact/routing argument, rather than financed by a distant common receiver? No inference of q independent physical cycles, disjoint internal paths through contracted blocks, or bounded-width H is licensed by this result.

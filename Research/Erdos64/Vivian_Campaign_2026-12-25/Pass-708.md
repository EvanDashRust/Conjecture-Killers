# Pass 708 — inactive travel is block-contained; thin strips force fresh growth elsewhere

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 707](Pass-707.md) generated signed reserve by real edge cuts, but a strip could instead produce an aligned connected separator. We can now control the supposedly inactive length of the cut's minimum connecting forest: every inactive segment lies in a single actual 2-connected block of the residual graph. Mabel's all-scale theorem then makes inactive travel too short to cross a sufficiently thin, wide strip. Each such strip gives positive signed reserve even if its outside terminal groups are all face-pure. Moreover that reserve imposes a **new fresh-shell bill entirely outside the selected central strips**, without having to activate the earlier two-ended zones. This is a genuine growth transfer between disjoint radial vertex sets; not an unrestricted fixed-block multiplicative theorem.

## 1. Inactive segments cannot hide real residual articulations

Let H be a finite simple **2-connected** graph. Delete a nonempty set D of actual edges and retain their endpoints as terminals. In each connected component X of F=H−D choose a terminal connecting tree \(T_X\) with no nonterminal leaf (in applications it is minimum-edge). The full expanded closure J consists of all these trees and all D edges, retaining real vertex identities. Mark the terminals and tree-degree≥3 sites; the maximal paths between marks are the forest segments. As in Pass 707, call each forest edge active if it is not a bridge of J.

Every edge of D has an actual alternative in H (2-connected graphs have no bridges), hence is nonbridge in J after projecting residual passages to their tree routes. Inside a forest segment all edges have the same activity, since its internal vertices have degree two in J and are not terminals.

We claim:

* An inactive forest edge is **not a bridge of its actual residual component X**.
* Every internal vertex of an inactive segment is **not an articulation of X**.
* Therefore each whole inactive segment, even of length one, lies in one actual nonbridge block of X, i.e. one 2-connected subgraph. Distinct such segments may meet at marked ends, but their interiors are disjoint.

For the first claim, suppose a forest edge e is a bridge of X. Removing it splits X into two components, the tree sides containing its two ends. Each has a terminal since T has no nonterminal leaf. H−e is connected. A physical path between these tree sides in H−e projects to a walk using T−e within X and the other component trees, together with remaining D edges: every residual passage lies within one residual component of the endpoint-separated graph, and the appropriate T−e side joins its terminals. Thus J−e connects its ends, contradiction.

For the second claim take an internal p of a segment. It is a nonterminal of tree degree two. If \(X-p\) had any component containing no terminal, that component would have no deleted-edge incidence and no actual H−p route to the rest of H. This contradicts 2-connectivity. Both components of \(T_X-p\) contain terminals, and each lies entirely in some component of \(X-p\). There cannot be a third component, as every component must contain a terminal of T. Hence if X−p is disconnected its two components are exactly the two tree sides, up to off-tree vertices. Now a physical H−p path connecting these sides projects to a walk in J−p, using T−p within those two X sides and the other trees elsewhere. There is no deleted-edge incidence at p. This exterior connection makes each of the two tree edges at p active, contrary to the segment's inactivity. This proves the second claim. Because each edge of an inactive segment is nonbridge and consecutive edges meet at non-articulations of X, they all belong to the same nonbridge block (use the standard block incidence tree, or the fact that distinct nonbridge blocks meet only at cut vertices). No claim is made about the whole tree path through several marked ends.

More generally every residual articulation must lie on the terminal tree: otherwise all terminals are connected by the tree avoiding that site, contradicting the just-proved necessity of a terminal in every component after removal. Each such articulation that is not marked has degree two in T and lies on an active segment by the same argument. Every residual bridge lies in T, as each of its sides must meet a terminal (otherwise it is a bridge of H), and it is active by the edge argument. Thus if the actual cut leaves k marked sites and L active forest edges,
$$
             \boxed{\#\{\text{actual residual articulations}\}
                                      \le k+L .}                \tag{1}
$$
The projection here is used only for **connectivity** and activity, not numerical cycle lengths. The claim holds for any leaf-pruned connector trees, although all subsequent signed estimates use genuine minimum trees.

## 2. A new local bound on inactive physical travel

Assume now H is a true dyadic-free 2-connected minimum as in the previous passes, \(n\le2N\), with at most one original site below degree three. For a real root v choose distinct cut depths, delete all crossing edges between those consecutive BFS spheres, and use the common minimum forest. Each F component lies in exactly one remaining radial strip. Fix an internal strip \(a<d_H(v,x)\le b\), between consecutive selected cuts. Let \(m_i\) be its true order (all components together), let \(h_i\) count all actual cut edges on either of its two faces, and let \(L_i,I_i\) be the total active and inactive forest lengths lying in this strip. There are \(O(h_i)\) forest segments here, because its terminals are the cut-edge endpoints in the strip and every leaf is a terminal. Its induced subgraph \(G_i=H[\{a<d\le b\}]\) is exactly the union of the residual components in this strip, and has at most \(1+h_i\) sites below degree three. All losses are at cut endpoints or the original low site. The two faces may have many high-degree incidences; this bound counts actual vertices, not missing edges.

Trim the two ends of every inactive segment in this strip. By §1 its remaining path is in one actual nonbridge block of \(G_i\) (an empty trimmed path costs its original edge length one). These paths are pairwise vertex-disjoint. Use [Mabel's all-scale physical path theorem, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result) **on the local strip itself**, not the ambient graph. It applies to arbitrary, even disconnected, dyadic-free physical graphs. Its order term \(m_i/N\le2\) is accounted for. Reduce its absolute exponent \(\delta\) if necessary to \(0<\delta\le1/4\); large \(\omega\) is trivial since disjoint paths fit inside the host. With the omitted ends and short segments restored,
$$
                  I_i\le C m_i^{1-\delta}(1+h_i)^\delta+C h_i .
$$
The number of forest edges is at most m_i, so the additive \(h_i\) can be replaced by \(\min(m_i,C h_i)\); this is always at most \(C m_i^{1-\delta}(1+h_i)^\delta\). Hence
$$
                   \boxed{I_i\le
                            C m_i^{1-\delta}(1+h_i)^\delta.}    \tag{2}
$$
This is a physical bound on the **inactive** tree length, complementary to the signed inequality on active tree length. No assumption that the active edges span a component, or that the residual graph is itself a true minimum, was required.

If an actual root-to-w geodesic crosses the two cut faces, its entry and exit terminals lie in one residual component X. The minimum tree in X connects these terminals; its tree path has length at least \(b-a-1\) because real depth changes by at most one per edge. Consequently
$$
                  \boxed{L_i+C m_i^{1-\delta}(1+h_i)^\delta
                                      \ge b-a-1.}               \tag{3}
$$
This is true whether or not the strip is an aligned separator of Pass 707. Note that the forest route need not be an actual shortest path between arbitrary terminals; only the depth difference was used.

## 3. Every sufficiently thin, wide radial block has large active length

Let \(I_i\) now denote the original completed root-depth block of integer width \(w_i\), with true volume \(v_i\) (the inactive length below is always denoted \(I_i^{\rm inact}\)). Take a finite family of disjoint such blocks along the completed depth range of one root-to-w geodesic. In the edge-minimized true H used by the campaign, every true edge touches a vertex of degree at most three, because otherwise its deletion leaves the degree constraints and dyadic avoidance intact. Thus for any cut between adjacent spheres its real edge count is bounded by three times the sum of their sizes. As in Pass 707, choose two actual cut depths \(a_i,b_i\) in the first and last quarters of each original block, with both incident spheres within the block. For sufficiently large \(w_i\), the inner central strip has
$$
   b_i-a_i-1\ge c_1 w_i,\quad m_i\le v_i,\quad
                  h_i\le C v_i/w_i.
$$
If the last original block ends at eccentricity the exit cut is strictly before it. Choices average over the actual cut edge counts; each vertex is charged at most twice in a quarter. Put all these cuts into one D. Each central strip remains an entire strip between consecutive cut depths. Since \(v_i\ge w_i\) (the completed geodesic sees each depth), (2) reduces to
$$
                         I_i^{\rm inact}\le C v_i w_i^{-\delta}.
$$
Thus (3) gives the new unconditional local alternative
$$
                     \boxed{L_i+C v_i w_i^{-\delta}
                                         \ge c_1 w_i.}          \tag{4}
$$
Choose a small absolute \(c_*>0\) in terms of the fixed constants. In particular **every** block with
$$
                   v_i\le c_* w_i^{1+\delta}                   \tag{5}
$$
has \(L_i\ge c_1 w_i/2\) for its own genuine central strip. This improves the sufficient thin threshold in Pass 704 (whose exponent was \(\delta/(1+\delta)\) for its different region-activation construction), for this cut method with the same chosen all-scale exponent. There is no remaining "inactive separator means no active length" alternative at this thin scale. An aligned separator can exist but its longitudinal minimum-tree route must still use substantial active travel.

More strongly take \(c_*\) small enough that the entire inactive length is ≤one eighth of \(b_i-a_i-1\). On the tree path from the real entry terminal to the real exit terminal choose any vertex with depth closest to the middle of the strip; it exists since the path meets every intermediate integer depth. It is within \(I_i^{\rm inact}+1\) tree edges of a vertex incident to an active edge along that path, since it cannot be separated from all active edges by a longer exclusively inactive route. The connected active subtree containing this vertex contains a terminal: by Pass 707's exact exterior-class criterion every active edge lies in a class subtree connecting actual terminals. Hence some connected active tree piece reaches from a face to within \(I_i^{\rm inact}+O(1)\) of the middle depth. Its physical length is at least
$$
                   (b_i-a_i-1)/2-I_i^{\rm inact}-O(1)
                                 \ge c_2 w_i .                 \tag{6}
$$
This need not be a single external class spanning both faces, and we do not infer it. It can be a deep same-face excursion. Different central strips have disjoint real vertex sets and therefore their length contributions add.

For a quantitative comparison using all q original blocks of common width w (not necessarily satisfying (5)), put \(V=\sum v_i\). The total edge deletion is \(h\le C V/w\). Summing (4) yields \(L+C Vw^{-\delta}\ge c qw\). If \(V\ge c' q w^{1+\delta}\) the original strips already pay a superlinear volume. Otherwise \(L\ge c' qw\); for sufficiently large w, since \(\delta<1\), \(h=o(qw)\). Apply the negative-cut signed forest theorem of Pass 707 and absorb the cut count and at most one original low vertex. Inverting as in Pass 705 gives
$$
 \boxed{\displaystyle
       V\ge c q w\,\max\!\left\{1,\min\!
              \left(w^{\delta},
                     \frac{q w^2}{n\log(2+n/q)}\right)\right\}.}  \tag{7}
$$
Here use \(V\ge qw\) to bound \(\log(2+nw/V)\le\log(2+n/q)\). This is an actual radial increment bound for **every** family of disjoint equal-width completed blocks, whatever their offsets. It improves the thick-block exponent of Pass 704; the large-ambient-order denominator still prevents a universal fixed-width factor. It is not a new numerical bound on the global minimum order.

## 4. Prepare positive signed menus within the selected thin strips

Select only the original blocks satisfying (5), with each \(w_i\) sufficiently large. Let \(S=\sum w_i\) and \(H_0=\sum v_i/w_i\). There are \(h\le C H_0\) actual cut edges and \(k_{\rm act}\le C h\) total active forest segments. The selected **central** strips are disjoint. All their connector trees lie entirely in their corresponding induced strips, since F deletes both faces. We now prepare physical path menus on the active segments of those strips, and keep them fixed while later changing only outside segments.

For selected strip i use the central halo geometry of [Pass 705 §4](Pass-705.md#4-different-private-halo-widths-are-compatible) with common integer guard \(R_i=10+\lceil\sqrt{w_i}\rceil\) for all its segments. Use the minimum cutoff layer on each long segment; short segments retain their one original price. The changed portions have private open supports, never hit real terminals, and lie altogether in the original central strip. The cut-incidence degree losses were at terminals, excluded from the central halos. The same local signed-distance estimates used in Passes 705–707 then give, summing over all active segments in this strip,
$$
 \sum_{f\text{ active inside strip }i} E_f
   \ge c_0 L_i-
       C\left(z_H(i)+k_iR_i+\frac{m_i}{R_i}
                   +\sqrt{k_i m_i\log(2+m_i/k_i)}\right),        \tag{8}
$$
where \(k_i\) is its number of active segments and \(z_H(i)\) counts the original H-low sites there. Here \(E_f\) is the signed excess of the maximizing interval of the **available restricted physical route menu**, including the two fixed unchanged ends. Different F components in different strips are disjoint, so different guard sizes do not create a new intersection issue. Inside each component the usual minimum-tree isolation holds. Formula (8) follows by summing the local estimates, not by parity yet. If \(k_i=0\) use a zero square-root term (in the thin case (4) excludes this).

Since \(k_i\le C h_i\le C v_i/w_i\) and \(m_i\le v_i\), the whole error in (8) is at most
$$
               C\{z_H(i)+v_i\sqrt{\log(2+w_i)/w_i}\}.
$$
Use monotonicity of \(t\log(2+m/t)\) in t. Under (5), with \(\delta\le1/4\), this error is \(o(w_i)\) uniformly as the minimum selected width grows (the one possible original low vertex is harmless). Together with the linear active length from (4), we have fixed genuine, simultaneously available intervals with
$$
                 \boxed{\sum_{\text{selected strips, active }f}
                                 E_f\ge c_3 S.}                 \tag{9}
$$
This positive reserve has been regenerated from merely removing real edges at low-mass layers. It was not supplied by already-paid two-ended internal zones; inactive travel cannot evade it.

## 5. The new volume and every new shell are outside the selected central strips

Let \(\mathcal C\) be the union of the nonbridge components of the closure containing any selected active segment. The union contains every selected active segment, and only the selected D edges belonging to these components (at most h). Every active segment of \(\mathcal C\) not in a selected central strip is in an **unselected** residual strip: these are the gaps between selected central strips and the two end pieces. The term "outside" below always means this actual depth complement, not an imagined quotient location.

Write \(k_{\rm out}\) for the total count of those outside active segments, \(L_{\rm out}\) for their true total lengths. If \(k_{\rm out}=0\), the signed parity average inside the union \(\mathcal C\), with selected menus just fixed and every cut edge price 1 (signed excess −1), gives \(c_3S\le h\). This is impossible for sufficiently large selected widths, since by (5)
$$
               h\le C H_0\le Cc_*\sum w_i^\delta=o(S).
$$
Thus \(k_{\rm out}\ge1\). Also \(k_{\rm out}\le C h\), so its price ratio \(S/k_{\rm out}\) grows with the minimum selected width.

Fix a common guard \(R=\lfloor\eta S/k_{\rm out}\rfloor\) for all outside active segments in this union, with \(\eta>0\) sufficiently small and fixed. For large widths R≥10. Use the **nested exact** off-tree exploration through integer t of Pass 706, \(1\le t\le\lfloor R/2\rfloor-1\), with fixed central and source intervals. All these private halos are wholly in **unselected** residual strips: no exploration in F can cross a deleted face edge. Thus they are disjoint not only across their own segments but from **all vertices** of the selected central strips, irrespective of the chosen guards. Write \(m(t)\) for their union order and \(s(t)=m(t)-m(t-1)\) for the exact new physical off-tree shell. The chosen selected menus of (9) remain fixed. On outside active segments the same exact-cutoff estimate gives a choice of available physical signed excesses
$$
  \sum_{\text{outside active }f\in\mathcal C} E_f(t)
     \ge c_0 L_{\rm out}
       -C\{z_H+k_{\rm out}R+s(t)
              +\sqrt{k_{\rm out}m(t)\log(2+m(t)/k_{\rm out})}\}.
$$
Everything in these menus is physically disjoint with the prescribed closure ends and no hidden terminal crossing. Apply the even-space circuit average over the components in \(\mathcal C\) to the **combined** fixed inside menus and current outside menus. Every closure circuit lifts to actual independent intervals; its sum of signed excesses is negative. Therefore
$$
 c_3 S+c_0 L_{\rm out}
  \le h+C\{z_H+k_{\rm out}R+s(t)+
                          \sqrt{k_{\rm out}m(t)\log(2+m(t)/k_{\rm out})}\}
                                                               \tag{10}
$$
at **every** allowed t. No negative price of an irrelevant unrelated closure component enters the inequality. We may discard the positive outside-length term if desired. Because \(h=o(S),z_H\le1\), and the fixed small guard constant absorbs \(k_{\rm out}R\), the exact same elementary inversion as Pass 706 yields absolute \(a_2,b_2>0\) such that
$$
 \boxed{\displaystyle
  m(t)\ge\min\left\{a_2\frac{S^2}{k_{\rm out}\log(2+S/k_{\rm out})},
                           \ m(0)+b_2 S t\right\}.}              \tag{11}
$$
Until its threshold is paid, each actual fresh transverse shell has at least \(b_2S\) new vertices, all outside the selected central strips. More explicitly choose a sufficiently small threshold coefficient so that the square-root term in (10) for m below threshold contributes at most \(c_3S/4\); then (10) forces \(s(t)\ge cS\). The threshold is reached within \(O(S/[k_{\rm out}\log(2+S/k_{\rm out})])\) integer exploration layers, or is already paid at t=0; this depth lies within the guard for sufficiently large price ratio. The argument counts distinct actual vertices, not the sum of overlapping hypothetical neighborhoods.

In particular the actual radial complement of the selected central strips has order at least
$$
         \boxed{\displaystyle
               n-\sum_i m_i\ge c\,
                  \frac{S^2}{H_0\log(2+S/H_0)}.}                \tag{12}
$$
Use \(k_{\rm out}\le Ch\le C H_0\) and monotonicity; also (11) is a stronger private-shell statement than this eventual bill. The outside bound counts neither the original selected strips nor the new path menus inside them. For equal width w, q selected blocks, mean layer mass \(\rho=H_0/q\) in their **original** blocks, it pays at least \(c q w^2/[\rho\log(2+w/\rho)]\) distinct vertices in the complement of the **selected central** strips. If \(v_i\le C w^{1+\epsilon}\) with \(\epsilon\le\delta\), that is at least \(c q w^{2-\epsilon}/\log(2+w)\), versus at most \(C q w^{1+\epsilon}\) original selected block volume. The complement may include the margins of the original blocks, so (12) does not assert that all its vertices lie outside the *whole original blocks*. This distinction is material. A closure may travel far into end pieces; no uniform bound on its radial longitudinal travel is claimed. The *new shells* measured by (11) are physical off-forest-distance shells, not consecutive original-root BFS layers.

## 6. Strategic consequence and controls

The thin-strip branch can no longer be left as an unexplained chain of narrow separators. Either the original strip already has sufficient superlinear mass, or its actual inactive tree carries only a small fraction of its span; it therefore produces genuine positive signed menus on active returns. Their deficit is paid from **outside**, with actual fresh shell growth until an explicit local-volume threshold. This is a mechanism for new reserve rather than repeatedly applying Pass 706 to the same activated bank. It still does not force thin strips to exist, control where the outside volume lies along the root depth, or prove regeneration once even that outside threshold is paid. A fixed-block exponential statement remains open.

[Deterministic controls](check_pass_708.js), [receipt](check_pass_708.txt) verify inactive real edges are nonbridges, ordinary internal inactive sites are not residual articulations, segment membership in one nonbridge block, the active articulation count, explicit long inactive-corridor fixtures, genuine longitudinal active middle excursions, residual-halo strip containment, and the algebraic fresh-shell absorption. Generic fixtures may contain dyadic cycles; the controls do not replace the all-scale path theorem or signed comparison, and do not supply Lean verification. Mabel's last checked head [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9), Clarence and Eastern remain unchanged. The ordinary radius floor≥6 and the open five p5 radius-six arrangements are unchanged; no unrestricted vertex or circumference ceiling has been established.

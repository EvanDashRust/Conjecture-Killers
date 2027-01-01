# The ceiling with a localized star exception

1 January 2027 UTC. New sufficient conditions and a structural alternative for the [moving-window ceiling](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices). This uses the new [sharp third-set bound](deficit.md) and [integral packing theorem](transversal.md). The graph G throughout the packing is the **original 3-connected skeleton**, not the graph after the larger slots have been deleted.

## 1. Setup and conclusions

Use a rigid opening \(X=G-e_0\) attaining M in an ordinary derivation below the one-defect order N. Let n be its number of anchors. On each real edge e use the whole price menu \(A_e\), maximum \(p_e\) and best interval excess
\[
                E_e=\max_{[a,b]\subseteq A_e}(b-2a),\qquad
                q_e=(-E_e)_+,\quad Q=\sum_{e\in X}q_e .
\]
All intervals are integer intervals. As in [the ordinary convention](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), the slot interiors are private, prices include all joins, and all choices on a single logical cycle or terminal path lift simultaneously. An orientation reversal changes no menu. We assume
\[
          E_{\rm root}\le B\le C_1n,                              \tag{1}
\]
where \(E_{\rm root}\) refers to the **terminal menu of this opening's body** and B is nonnegative. This holds at any proper occurrence by fixing the other slots on an actual parent circuit at minima, whose sum is \(O(M)\) by [minimum pricing](../astra63/cardinality_prices.md). It also holds when a real enclosing return costs \(O(n)\), or under the stated numerical test. A root with just the more general enclosure of [clipped routes](../astra63/clipped_routes.md) can instead use the marker count in §4. We give the alternative for unqualified roots there too.

Fix \(J,C_1\) and \(0<\gamma\le1\). Fixed edges have maximum at most J, an actual interval of excess at least \(\gamma p_e\), or price one. If an edge has price one one may replace it now by a unit, as in [the comparison](../astra63/relative_interval_slots.md#2-the-comparison), or just use the single price one. Keep the original real menus when testing physical necessity. Every other edge is designated and must have
\[
       [l_e,u_e]\subseteq[1,p_e],\qquad u_e-2l_e\ge\gamma p_e.   \tag{2}
\]
Use dyadic bands \(s\le p_e<2s\). There is a **fixed** large dyadic threshold T, chosen below. Below T require the designated intervals to be exact. For \(s\ge T\), put
\[
 \rho=\gamma/50,\quad t=2\lfloor\rho s/2\rfloor,\quad
            h=t+1,\quad w=\lfloor t/40\rfloor .                  \tag{3}
\]
Use the following relaxed tests on each designated menu.

* Each h-site subinterval of (2) has at least \(h/2-w/20\) prices. Its first \(\lfloor t/4\rfloor\) sites must include one. In the full-range test require also a price at most \(w/4\) if using automatic parity.
* In the first and last \(w+1\) sites of (2) at least \((w+1)/2-w/20\) prices occur, including both parities. If the whole band uses \([1,p_e]\) just the first such window suffices. In a full-range band the parity requirement at the bottom is automatic for a genuine slot under the two count tests, for sufficiently large T, as proved in §2.

An edge satisfying the exact h-window inequality alone can always use that inequality in a **pair**. For use in a mixed triple require the relaxed tests above on all participants. Exact half on every odd window down to size \(o(w)\) supplies the two parity conditions too, since a long one-parity stretch contains an odd window with the wrong majority.

Call two designated edges of the same band **compatible in price** if their two menus alone sum to a full interval of excess at least \(\gamma s/2\). It suffices to give the exact odd h-window bound on both, by the reflection in [§7 of the old ceiling](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices). The definition also permits other proofs of this interval, for example three private price sets split across the two slots.

**Conclusion.** The order n, hence M, is bounded if for some fixed \(D_0<\infty\) there are no \(D_0+1\) pairwise incompatible designated edges of one band at one vertex. In particular this applies with no exact half condition at large scales when the designated subgraph in each band has bounded degree, even if the logical degrees are unbounded. The incompatibility restriction need only hold within particular groups of short returns described in §5. One can even allow the indicated slowly increasing bound there. The threshold T depends on fixed parameters and the earlier comparison constants. No evaluation of it is claimed.

This condition concerns *each band separately*. No adjacency test between different scales and no true upper price relation to the logical order beyond the existing bound are required. A stronger convenient uniform formulation of the window hypotheses uses all odd windows of size at least \(\epsilon p_e\) and count at least half minus \(\epsilon p_e\), for a sufficiently small fixed \(\epsilon\), with the endpoint parities in the general nominal case. At the shorter even size one may take the largest odd subwindow and absorb the lost half. Below T require singleton windows with that same error smaller than \(1/2\). All parameters controlling the choice of T are independent of further decreases of \(\epsilon\).

## 2. Why three are enough

For three designated slots in one band, order the three nominal spans so the third is smallest. In the third slot take the actual prices in either indicated end window, translated by their minimum v to C. Then \(H=\max C\le w,\ k=|C|-1\ge w/3\) for large w. Its density is strictly greater than one third with linear slack, so its difference gcd is at most two, and is one by the parity condition. For each desired integer
\[
            v+l_1+l_2+t\le T'\le v+u_1+u_2-t
\]
place h-site windows in the first two intervals starting at \(x,y\) with \(T'=v+x+y+t\). Every such choice of the starts' sum is possible. Recall the short-window check in §1,
\[
 \text{in each h-site window the first }\lfloor t/4\rfloor
                      \text{ sites contain an actual price}.      \tag{4}
\]
This is automatic under the all-odd-window formulation there, by decreasing \(\epsilon\). We only use it to find two entries a,b with \(t-a-b\ge t/2\). This is at least \(9w\ge (3+\lceil2H/k\rceil)H\). The deficit is at most \(w/10<k\). Thus [the integer bound](deficit.md#1-sharp-deficit-explicit-approach-length) fills that interval exactly.

The intervals obtained from the two end windows overlap, since their relative shift is at most the third span and the width from the first two is their summed span minus \(2t\). The covered sum loses at most \(t+w\) at each outer end, so its excess is at least \(\gamma(p_1+p_2+p_3)-3(t+w)\). If all three nominal intervals are full ranges, using just the first window of the third gives excess at least
\[
                          p_1+p_2-4-3t-v
                           \ge 2s-5-3t-w .
\]
In either version an excess of at least \(2\gamma s/3\) and width at least \(\gamma s\) are available. To mix full and nonfull ranges, use both end tests for any slot to be used as the third unless the one-end calculation itself suffices.

Now use *all* r designations of a band on one simple cycle, \(r\ge3\). In the two-end argument the initial excess is at least \(\gamma(p_1+p_2+p_3)-3(t+w)\), and in the all-full-range argument at least \(2s-5-3t-w\). Every remaining designated edge of that band has an entry in the first and last h positions and successive gaps at most h in its nominal interval. Thus the translates of the existing interval overlap or abut. Its excess increases by at least \(\gamma p_e-3t\). In particular the final interval has excess at least
\[
                                 c s r,\qquad c=\gamma/10.       \tag{5}
\]
A compatible pair also gives (5) at \(r=2\). The other edges, **including larger prices**, now use their best actual intervals, each of excess at least \(-q_e\).

### Parity in a full-range prefix

In the full-range case use the count on odd windows or the separate prefix hit at \(w/4\) from §1. Then for a nonbare slot write its serial list as raw menus plus actual units. If some raw has maximum at least \(w/4\), its maximum is still at most \(2s\). By [fixed-fraction parity](../astra63/fixed_fraction_parity.md#1-theorem-and-reduction) both parities in that raw occur below \(w/2\) for sufficiently large s, since \(w/s\) is bounded below by a fixed positive constant. Minimize everything else at cost at most \(w/4\). Otherwise varying a single raw through its unit pair, fixing all others at minima, also supplies both parities in the first window. The all-odd-window formulation gives the shorter prefix hit directly. No claim is made about automatic parity at the high end of an arbitrary nominal interval.

## 3. The actual LP

At band s take one column for each **simple cycle** C of the completed skeleton qualifying for (5). A column may include the marker at most once. Put \(r_C=|C\cap F_s|\) where \(F_s\) denotes the designated edges of this band. On a real cycle the attainable interval cannot have nonnegative excess, since its lower end is at least three and it would contain a dyadic. On a cycle through the marker the remaining edges are a simple terminal route, so (1) bounds the excess instead. In both cases
\[
               cs r_C\le \sum_{e\in C\setminus(F_s\cup\{e_0\})}q_e
                                    +B\,{\bf1}_{e_0\in C}.       \tag{6}
\]
This is a **terminal upper bound** at the marker. It is never a claim that that edge is real.

Use unit capacities on the individual edges. The fractional packing maximizes \(\sum_C r_C x_C\) for \(x_C\ge0,\ \sum_{C\ni e}x_C\le1\). Its dual minimizes \(\sum y_e\) over \(y_e\ge0,\ \sum_{e\in C} y_e\ge r_C\). Equation (6) gives a feasible dual of cost at most \((Q+B)/(cs)\), with zero weight on the designated edges of that band. In particular their primal capacity constraints may be omitted. A cycle supported entirely on the uncharged edges would contradict (6). For the structural lower bound use the ordinary integral packing with all capacities one, which only weakens the primal. This permits common vertices on different cycles, but no common edge. If the packing has congestion L instead, divide its weights by L.

The graph theorem yields
\[
                  \operatorname{matching}(F_s)
                             \ll 1+(Q+B)/s .                     \tag{7}
\]
One can run just the triple LP and use (7) before knowing anything about compatible pairs. In fact, for any proposed dual of value u in that LP a cover has size \(O(1+u)\). No claim about rounding a general cycle-hitting LP with right-hand side one is needed.

## 4. The price of losing a single marker cycle

Alternatively apply the integral theorem and discard the at most one selected cycle containing the marker. The same bound for the matching then reads
\[
 \operatorname{matching}(F_s)\ll 1+Q/s+
 \max_{\text{simple marker-end paths in }X}|E(P)\cap F_s|.       \tag{8}
\]
In a qualified opening the last term is \(O(1+M/s)\) by [clipped routes](../astra63/clipped_routes.md#4-global-physical-consequences). This includes the qualified ring case. At an arbitrary unqualified root (8) remains valid **with** its last term, and does not by itself prove (7) with \(B=O(n)\). The [ladder](obstructions.md) shows that this loss can be linear for a purely graph-theoretic assertion.

## 5. Where exact arithmetic may still be needed

Choose a maximal matching in \(F_s\), using its ends as Y, so \(|Y|\ll1+(Q+B)/s\) under (7). If using (8) under the path qualification, use \(Q+M\) instead throughout. Edges of \(F_s\) inside Y cost at most \(2|Y|\) by 2-degeneracy of X. In \(X-Y\) choose spanning trees, one per component. There are \(O(1+|Y|)\) components by the rigid-opening component count in [the graph theorem](transversal.md) and deletion of just the marker. Give the tree edges lengths \(q_e\). Partition their vertices into disjoint connected sets of internal tree diameter at most \(c s/2\), numbering
\[
                          O_\gamma(1+|Y|+Q/s).                  \tag{9}
\]
For example root each tree and cut at distance levels spaced \(cs/4\) apart with a common uniform random offset. Omit each edge crossing any level. Its deletion probability is at most \(4q_e/(cs)\). Zero lengths cause no problem. The uncut pieces have the required diameter.

Use a bipartite graph with vertices Y and the pieces. For every different pair realized by a designated spoke retain one representative. This simple graph is a **forest**. A simple cycle would have at least four spokes. Connect contacts within each visited piece by its unique tree path, trivial if equal. This gives one actual simple cycle, with total outside toll at most \(cs/2\) per visited piece. Its designated spokes are independent even if consecutive at a shared hub. This contradicts (6). Thus the number of occupied pairs is bounded by (9).

For a single hub and one piece, the tree path between **any two** of their distinct contacts closes the two corresponding slots simply. Its total toll is at most \(cs/2\). A compatible pair is forbidden by (6). Hence each pair of a hub and a piece supplies a **pairwise incompatible family**. This is a constructive certificate, with a common tree of short returns, even if no bound on the sizes of the families is assumed. At this point one may use any stronger physical correction on these returns, including [several smaller choices](deficit.md#3-moving-windows-and-physical-use), in place of compatibility of the two menus alone. One just has to rule out more than D surviving spokes per occupied pair. The tree paths for different pairs are never required simultaneously in this step.

Under a bound \(D(s)\ge1\) on these multiplicities we obtain
\[
                   |F_s|\ll D(s)(1+(Q+B)/s).                    \tag{10}
\]
A sufficient bound is \(D(s)=D_0\). More generally write \(\lambda(s)=2^{-a\sqrt{\log_2 s}}\) for a sufficiently small fixed \(a>0\) in the signed estimate below. One can take \(D(s)\le D_0\lambda(s)^{-1/2}\). This permits a growing number of mutually uncorrected spokes at each actual hub. No factor for a maximum degree elsewhere is used.

## 6. Closing the price budget and the ceiling

The needed individual input is the [signed whole-slot bound, §§3–4](../astra63/signed_global_tradeoff.md#4-closing-the-terms). It gives \(q_e\ll s\lambda(s)\) at \(p_e\in[s,2s)\) on every nonbare slot, with the actual serial joins retained. This is a prior written result with its stated dependencies. Fixed edges cost \(O_J(n)\) in total by 2-degeneracy and the fixed-edge alternatives. Designations below T cost zero by their exact intervals. Thus
\[
       Q\le C_J n+C_2\sum_{T\le s\le P}
                         D(s)\lambda(s)(s+Q+B),                \tag{11}
\]
with sums over doubling scales, \(P=\max p_e\). The constant \(C_2\) does not depend on T. By [two reflection scales](../astra63/two_reflection_scales.md#5-an-almost-single-logarithm-bound-for-the-whole-physical-price), \(P=O(n\log^C(2n))\). Indeed X is 2-connected and every slot occurs on a real circuit. Since \(D(s)\lambda(s)\ll\sqrt{\lambda(s)}\), the series over doubling scales converges. The sum weighted by s through P is \(O(n)\). For instance sum separately through \(\sqrt n\) and use \(\sqrt{\lambda(\sqrt n)}\log^C(2n)=O(1)\) above it. Choose T large enough that the coefficient of Q on the right of (11) is at most \(1/2\). Then \(Q=O(n)\) uniformly for all larger T.

By (10) the number r of remaining designated edges is at most
\[
             C_3 n\sum_{s\ge T}D(s)/s+
                         C_3\sum_{s\le P}D(s).
\]
The first factor multiplying n tends to zero with T. The second summand is \(n^{o(1)}\) up to a fixed multiplier. Choose the constant \(C_4\) from [marked slot loss](../astra63/marked_slot_loss.md) at the **original** fixed J and \(\gamma\), allowing price-one replacement. After deleting those r edges and marking their endpoints the bound is \(n\le C_4(3+2r)\). Unmarked stars and the three-neighbor condition are preserved, physical order cannot increase, and the price-one substitutions lift. Taking T larger so that \(2C_3C_4\sum_{s\ge T}D(s)/s<1/2\) proves the claimed ceiling. This is the needed quantitative replacement for the old descending count. It does not iterate a growing J.

If preferred, replace the fixed exact positive-excess class by the [donor comparison](../astra63/relative_interval_slots.md#2-the-comparison) on exact low slots with its stated order guard. Such intervals already have positive excess and cost zero in (11). The top bands in this proof are measured at true maxima. The argument does not give the signed decay at an arbitrarily smaller assigned donor scale.

### What the LP actually needs

The proof still works for a bound (10) obtained directly by any other argument. In particular a packing with effective coverage at least \((|F_s|-b_s)/L_s\) gives \(|F_s|\le b_s+L_s(Q+B)/(cs)\) by weak duality. It suffices that the tails of \(\sum L_s/s\) and \(\sum L_s\lambda(s)\) vanish uniformly, that \(\sum b_s\) is an arbitrarily small fraction of n at sufficiently large fixed T and large n, and that \(\sum s\lambda(s)b_s=O(n)\) uniformly. These are sufficient scales for this budget, not necessary conditions on all possible proofs. A logarithmic loss in **s** is harmless. An unrestricted logarithm of the ambient order multiplying the bottom band is not paid here.

## 7. What remains

This removes exact half density for the whole dispersed part under the stated window and terminal tests. With no restriction on local star multiplicities it locates a remaining obstruction. It does not prove the window premise on all genuine slots. In particular [uniform windows](../astra63/uniform_windows.md) gives its estimates when the individual scale \(L+w_{\rm slot}\) is small compared with the tested length. The common scale in [unclipped windows](../astra63/unclipped_windows.md) can also be too large. Neither estimate establishes the required short cases, the unqualified marker estimate or a bound on all multiplicities above. A logical bound in the genuine bivalent ring class would transfer by [the ring comparison](../astra63/clipped_routes.md#4-global-physical-consequences) under its own hypotheses. No finite first obstruction or no-defect cubic case is settled here.

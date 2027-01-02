# A physical expansion lower test controlled by circumference

2 January 2027 UTC. We obtain the expansion half of the lower test on genuine induced regions when circumference is less than a \(4/3\) power of width, with fixed power room. There is no upper hypothesis on ambient order in terms of the width. An additional condition on degree loss remains, stated using disjoint paths to internal low sites.

## 1. A small induced support for the new terminals

Use a 2-connected K with h growing terminals as in [the cycle selection](width_cycle.md#1-the-terminal-and-path-assertions), at fixed C. Put \(p=\operatorname{circ}(K)\) and \(L=\lceil\log_2(2h)\rceil\). Choose its actual A of size \(a\gtrsim_C h\) and the cycle containing it from that proof. There is a connected induced subgraph U of K containing that whole cycle with
\[
          |U|\le p^{3/2}\exp\big(O_C(\sqrt{\ln(2p)\ln\ln(4p)})\big),
               \qquad 1+\operatorname{tw}(U)\gtrsim_C h/L^3.    \tag{1}
\]
After at most \(c_C h/L^3\) deletions from U some component contains all but \(C' L^3\) times the deletion count of A. These are new terminals. The approaches to the original Y are not charged in (1) and U need not contain Y.

Apply [the averaging proof](expander_terminal_support.md#1-a-single-support) on A with (2) of the cycle selection replacing the old cost. For a set of j terminals and a disjoint set at least as large, \(1\le j\le a/2\), retention gives \(\lceil j/(10(C+1))\rceil\) vertex-disjoint paths between them by Menger. Each family obeys that new bound no matter how often the paths visit the chosen cycle.

Here is the mixing calculation. Start with the a distinct unit vectors at the terminals. At a step average the vectors at the two ends of each selected path, leaving other terminals unchanged. Write \(v_i\) for the current vector at i minus the constant vector of entries \(1/a\), and \(\Phi=\sum_i\|v_i\|^2\). At positive energy some choice of signs e satisfies
\[
     \sum_i\langle v_i,e\rangle^2\ge\Phi/2,\qquad
       \langle v_i-v_j,e\rangle^2\le16L\|v_i-v_j\|^2
                               \quad\text{for all }i,j.
\]
Indeed the first sum has expectation \(\Phi\) and maximum at most \(a\Phi\) under independent fair signs. The probability of any violation of the second bound is at most \(2a^2e^{-8L}\) by the sign tail estimate. Centering the projections at a median does not decrease the square sum since their old mean was zero. On one strict side there are j sites at distance at least d with \(jd^2\gtrsim\Phi/L\), by the harmonic sum. Match from this set to the opposite closed side by the above disjoint paths. The drop is half the sum of squared distances of the matched vectors, at least \(c_C\Phi/L^2\). Thus \(O_C(L^3)\) steps suffice for every coordinate to be within \(a^{-2}\) of \(1/a\).

Take U induced on the cycle and all paths used, giving the order bound since \(a\le p\). Interpret the updates by walks, half the mass at each matched terminal moving to its partner. Each site carries total expected mass at most two in one step, including stationary mass. A j-site deletion therefore meets at most \(O_C(L^3j)\) mass of the walks including ends. For \(j\le c_C h/L^3\) at small fixed coefficient, some component retains a majority or a positive fraction of all mass travels across the cut. Every origin outside that majority pays at least \(1/3\) to reach it. This proves retention. A centroid on A in a tree decomposition gives the width bound.

## 2. An exponent below one half, with damage still open

Fix \(1\le b<4/3\). Assume \(p\le h^b\), allowing a fixed multiplicative coefficient by increasing b slightly. Pick
\[
       \tfrac32 b<\kappa<2,\qquad
                             1-1/\kappa<a_0<1/2 .               \tag{2}
\]
Then \(|U|\le h^\kappa\) for large h. There is a genuine induced 2-connected subgraph X inside U with
\[
             u=|X|\gtrsim_C h/L^3,\qquad
             \boxed{\alpha(X)\gtrsim_C h/(u L^4)
                                           \ \ge\ c u^{-a_0}.}  \tag{3}
\]
The lower exponent can thus approach \(1-2/(3b)\). No assumption on the internal low count of U or X is needed for this step.

Start at U with the certified lower bound \(w=c_C h/L^3\) on bag size. Take the greatest-width block whenever the current graph is not 2-connected. This preserves bag size and the induced property. At current order v, if expansion is below \(w/(100v\ln(2|U|))\), split at such a side of size \(x\le v/2\) with y exterior sites. Use the closed side and the complement of the open side as candidate induced children. At least one has bag size at least the old one minus y, by adding the exterior to all bags and joining the decompositions. Keep that child. Its order \(v'\le v-x/2\) since \(y<x/2\) while \(v\ge w/2\). Then
\[
              y\le\frac{2w}{100\ln(2|U|)}\ln(v/v').
\]
All accumulated losses cost less than \(w/50\), proving \(v\ge w/2\) inductively. The process stops by strict decrease and yields (3), using \(\ln|U|=O(L)\). For the last comparison \(u^{1-a_0}\le h^{\kappa(1-a_0)}=o(h/L^4)\). If K itself is induced in the minimum then X is induced there too.

Under [the sub-half upper estimate](expander_half.md#1-result) the **actual** internal low count of X is at least \(c' h/L^4\) at order at most \(2N\). In fact fix \(a_0<a_1<1/2\). In (3) the upper error \(O(u^{-a_1})\) is negligible compared with \(\alpha(X)\), so the term \(O(d_X/u)\) pays the bound. This is the precise reason this selection alone does not qualify.

## 3. An inequality on actual disjoint approaches

Work under the [sub-half upper theorem](expander_half.md#1-result) with K of order at most \(2N\) and (2). Let J be **any** induced extension of U in K with \(|J|\le h^\kappa\). Use
\[
                     D_J=\{x\in J:\deg_J(x)<3\}.
\]
For every fixed \(0<\rho<1\) at sufficiently large h there must be at least \(h^{1-\rho}\) mutually vertex-disjoint paths in J from A to \(D_J\), allowing hits at their own starts. Under the additional inputs of [the terminal-width estimate](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) there are at least
\[
                           c_C h/L^3                              \tag{4}
\]
such paths. At least half the number in (4) may be taken of order \(O_C(|J|L^3/h)\) by disjointness. If K has \(o(h/L^3)\) original low sites, all targets in this latter version can be required to have lost a real neighbor of K after decreasing the coefficient. Distinct exterior neighbors are not inferred.

A smaller packing gives a cut Q by Menger, allowing endpoint deletions. Keep all components of \(J-Q\) meeting \(A-Q\), and restore Q. The resulting induced F has at most \(|Q|\) low sites, since every retained site outside Q keeps its entire **J** star and none belongs to \(D_J\). Its bag size is at least \(w=c_1 h/L^3\) for a fixed positive \(c_1\) once the coefficient in (4) is sufficiently small. Otherwise take a centroid bag weighted on the surviving terminals. Deleting Q and the bag in U, intersecting with its vertices, leaves an A majority by §1 for sufficiently small \(c_1\). Such a component lies in F since it contains a surviving A site and avoids Q. This contradicts balance.

For the first conclusion take \(a_0\) from (2) and a fixed \(\eta>0\) small enough that \(\kappa(1-a_0)<1-2\eta\) and \(2\eta<\rho\). Put \(T=h^{1-\eta}\) and choose \(s_0>0\) so small that \(\kappa s_0<\eta/2\). If \(|Q|<h^{1-\rho}\), then \(T\ge |Q|+4\) and \(T(2|F|/w)^{s_0}=o(w)\). By [the finite reverse descent](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound), there is an induced 2-connected block of order \(v\ge w/2\) with
\[
       \alpha\gtrsim_{s_0} R(v)/v,\qquad
                 d\le 2R(v),\qquad R(v)=T(|F|/v)^{s_0}=o(w).
\]
Here \(v^{1-a_0}=o(T)\), so the expansion exponent holds and \(d=o(v),\ d=O(\alpha v)\). This meets the [block-ratio criterion](block_ratio.md#1-result) **with its additional inputs**. To obtain the contradiction using just the sub-half upper theorem, use instead the full-star partition argument in §4.

With the additional terminal-width estimate, apply it to F to get \(w\le C_2(1+|Q|+|F|^\beta)\) with \(\beta<1/2\). The last term is \(o(w)\). Taking \(c_C<c_1/(3C_2)\) proves (4).

## 4. Using the sub-half inputs alone

The [mark-dependent partition](expander_finite_test_rate.md#4-full-star-consequence-without-block-escape) applies at \(a_0\) by [the sub-half proof](expander_half.md#4-completing-the-ladder). For any sufficiently small fixed \(\epsilon>0\), it yields
\[
              1+\operatorname{tw}(F)
                  \ll_{\epsilon,a_0}|F|^{1-a_0+\epsilon}
                                       +d_F |F|^\epsilon          \tag{5}
\]
where \(d_F\) is its low count. For completeness at order m use the partition with mark exponent \(\epsilon/2\) and size cap \(\lfloor m/B\rfloor\), B a sufficiently large fixed integer. Pay all separator sites at once. Each remaining component has size at most \(m/B\), but we recurse on its closed group **with its listed separator vertices restored**, so that only these restored sites and old low sites can be low. Group orders can be kept at most \(2m/B\): if using a cap on private sites only and the total mark bill exceeds \(m/B\), the trivial m-site bag alone is already covered by (5) at a sufficiently large coefficient depending on B. Otherwise the same order bound follows directly.

The total mark and separator bill is at most \(C_2(B^{a_0}m^{1-a_0}+B^{\epsilon/2}d_F)\) with \(C_2\) independent of B. Join child decompositions by a central bag of separator sites, including those same sites in each child bag. This covers edges within the separator too. In the inductive target
\(A m^{1-a_0+\epsilon}+D d_F m^\epsilon\)
choose B large so \((2/B)^{1-a_0+\epsilon}<1/4\) and \(C_2B^{\epsilon/2}(2/B)^\epsilon<1/4\). Then choose D sufficiently large to absorb the new bag term proportional to \(d_F\), and A sufficiently large in terms of B,D to pay the other terms. Bounded m costs a fixed enlargement. This proves (5), as in [the earlier tree argument](expander_reverse_width.md#4-an-alternative-width-upper-bound-without-the-extra-block-ratio-input).

Choose \(\kappa\epsilon<\min(1-\kappa(1-a_0),\rho)/2\). If \(|Q|<h^{1-\rho}\), both terms in (5) on the actual F of §3 are \(o(h/L^3)\), contradicting the retained width. This proves the first assertion of §3 without the block-ratio step.

## 5. The open branch

At \(p=h^{1+o(1)}\), (3) reaches every fixed lower exponent strictly above \(1/3\) and below \(1/2\), but only with the loss alternative (4). For instance a single extension in (2) having \(o(h/L^3)\) paths of the indicated disjoint type would give a contradiction on the terminal-width inputs. Alternatively a bound \(h^{1-\rho}\) at some fixed \(\rho>0\) for that packing, using a smaller \(\rho\) in §3, suffices with just the sub-half inputs. Width need not grow in every minimum, \(p\) need not obey (2), and this proof does not forbid all the indicated disjoint approaches to genuinely low sites. See [the finite checks](width_cycle_check.py) and [receipt](width_cycle_check.txt).

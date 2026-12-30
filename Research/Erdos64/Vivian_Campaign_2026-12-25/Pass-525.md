# Pass 525 — Local short-parent payment and the repeated on-source hub obstruction

30 December 2026 UTC. This applies Mabel's [global short optimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/short_optimum.md) and [long activated returns](https://github.com/EvanDashRust/Conjecture-Killers/blob/334aff681f7b07848cb75c476e530c0293cc4d8a/Research/Erdos64/work/astra63/long_activation.md) to a more local cost model. The latter theorem leaves a real obstruction: many long adjustable arms can end at a few hubs **on the source itself**. Those hubs cannot simply be used for a path detour while their old source positions remain available. We derive a signed interval normalization for such a bank that is insensitive to whether its receiving labels are on or off the source. The new cost depends on the actual local boundary and old short parents within the component, not the total graph circumference or a high-degree label's full degree.

## 1. A local component budget with short parents allowed inside

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Fix a nonempty protected source cut \(S\) containing X, the original sites of degree below three. Let \(\mathcal P\) be a global maximum-cardinality packing of cycles of length at least \(L\ge4\) in \(G-X\), with unrestricted upper length. As in short optimum take
\[
              K_0=\lceil C L^d\log_2(2c)\rceil,\qquad
              R=4A(L)(K_0+1),
\]
where c bounds the actual circumference (increased to at least three), and \(A(L)=CL^C\) is the local cycle-cost constant from [incidence width](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/incidence_width.md), with adequate absolute constants. Call packing members of length at most R short, the others large.

For a component U of \(G-S\), let
\[
 h_U=|H_U|,\quad H_U=N_G(U)\setminus U\subseteq S,\quad
 u_U=\#\{\text{short packing members wholly in }U\}.
\]
Every U-site has its full original degree at least three. In particular \(h_U\ge1\), since a component missing S altogether would itself be a smaller one-defect example (S is nonempty). A packing member that meets U but is not wholly inside U must meet \(H_U\). The number of such crossing parents is at most \(h_U\), irrespective of their total perimeter. Denote that number by \(\ell\), and the number of large parents wholly inside U by k.

**Local packing estimate.** The maximum number \(\nu_L(U)\) of disjoint physical cycles of length at least L in U satisfies
\[
                       \nu_L(U)\le \frac43(h_U+u_U).          \tag{1}
\]
In particular the component can contain short optimum members; one does not need U to be missing all such members.

Proof. Any disjoint cycle bank in U of lengths at least L has count at most \(k+u_U+\ell\), because otherwise replacing *all* old parents wholly in U and all old parents meeting U across its boundary would increase the original global packing count. The new cycles lie in \(G-X\) and miss all retained parents. There is no upper-length restriction on this exchange.

Take an inclusion-maximal disjoint packing in U with lengths \([L,K_0]\) and union Z. By the exchange bound, \(|Z|\le K_0(k+u_U+h_U)\). Work on the actual induced graph \(G_U=G[U\cup H_U]\), which retains every star of an interior U-site. Here \(H_U\) contains all its possible low sites; we do **not** need to add all the unrelated original protected sites outside the local graph. Its circumference is at most c. Off \(H_U\cup Z\) there is no cycle in the small band, by maximality of this auxiliary packing. Apply the local incidence-width cycle payment to the k large parents wholly inside U, permitting overlap with Z in the cut:
\[
             kR\le A(L)\big[h_U+K_0(k+u_U+h_U)\big].
\]
Thus
\[
        k\le\frac{A(L)\,[h_U(1+K_0)+K_0u_U]}{R-A(L)K_0}
                         \le (h_U+u_U)/3 .
\]
Adding \(u_U+\ell\le u_U+h_U\) gives (1). The proof counts parents *actually intersected* by the exchange. In particular a short parent crossing U need not be paid a second time by its length.

## 2. Eliminate the global circumference factor from component pricing

Use the long-cycle Erdős–Pósa bound cited in [Mabel's short optimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/short_optimum.md) and [polynomial cut §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/c553c33aca88840c4b3a5bac57d2dc41d11d00b8/Research/Erdos64/work/astra63/polynomial_cut.md): a graph with at most b disjoint cycles of length at least L has a real transversal of size \(O((b+1)(L+\log(2+b)))\). In U, (1) therefore gives a set Q of size
\[
             O\bigl((h_U+u_U)(L+\log_2(2(h_U+u_U)))\bigr)     \tag{2}
\]
hitting all its cycles of length at least L. This bound has no \(\log c\) factor, even if U has arbitrarily large diameter or arbitrarily high-degree boundary sites. It is a statement about an actual physical transversal.

Consider any finite bank of paths with distinct endpoints within each path, each having both its endpoints in \(H_U\) and its open interior in U. The open interiors of the prescribed paths are all disjoint; endpoints may be shared actual labels. Let \(p_i\) denote the length of the *prescribed* path i, not necessarily its maximum. The [local simultaneous price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c553c33aca88840c4b3a5bac57d2dc41d11d00b8/Research/Erdos64/work/astra63/local_path_cut.md) can now be applied in the actual graph \(G_U\) at cut \(H_U\cup Q\). Each remaining component has circumference below L.

Cut the original path bank at these sites, keeping fixed all its edges incident to the cut. The cut at Q creates at most \(|Q|\) additional pieces, since open interiors are disjoint. Protect singleton sites as singleton pieces and keep all the original path endpoints fixed. The total fixed-edge count is at most \(2|Q|+2k_U\), with \(k_U\) the number of original paths, since endpoints in \(H_U\) may be reused but each path has just two. Apply simultaneous pricing to the remaining pieces, then concatenate with the fixed edges. We obtain, at exactly the original endpoints, genuine consecutive intervals with
\[
  2l_i-u_i\le-\eta p_i+e_i,\qquad e_i\ge0,\qquad
  \sum_{i\ {\rm in}\ U} e_i
   \le B(L)\left[(h_U+u_U)(L+\log_2(2(h_U+u_U)))+k_U\right].   \tag{3}
\]
The constant \(B(L)=CL^C\) is absolute; fixed parts and the additional fragment count are absorbed. In particular it is independent of c and the maximum degree. The intervals must be realized simultaneously off the named original boundary sites, and their pieces are physically disjoint. We use new intervals within the original U, not a claim that the old unit-pair witnesses can be used along with all such new substitutions.

Different U components of \(G-S\) are disjoint. We can sum (3) over just the components used by a particular bank, without paying any other regions. Write
\[
     \mathcal B=\sum_{\text{touched }U}
                       (h_U+u_U)(L+\log_2(2(h_U+u_U))).       \tag{4}
\]
For a bank of q paths, the total error is at most \(B(L)(\mathcal B+q)\).

This is a local refinement of the short-optimum payment: even when each original donor target is itself a short packing member and lies inside the priced component, its presence is charged by **one** unit in \(u_U\). We do not assume that a target used in a record can be freely removed from the optimal packing. The price theorem does not make any new cycle exchange here.

## 3. Forest bound for long arms, including repeated hubs on the source

Let the physical source A be a union of t vertex-disjoint actual paths or cycles, total m sites. Remove the original X where needed, treating every resulting gap as a real break in the source turn geometry. Let \(Z_{\rm on}\) consist of reused endpoint sites lying on A, and \(Z_{\rm off}\) of reused labels outside it. Take
\[
       S=A\cup X\cup Z_{\rm off},\qquad
       z=|Z_{\rm on}|+|Z_{\rm off}|,\qquad s_0=t+x+z.
\]
Consider a bank of q prescribed physical records, each a path of length at least T between two actual sites of S, open interior outside S. Its ordinary source tips are pairwise distinct and avoid all reused labels. The paths have disjoint interiors, and can share endpoints only at named reused labels or protected sites X. They can be:

* ordinary returns between two different available A sites;
* arms between an ordinary A tip and a source hub, protected site or off-source hub;
* a mixture of these.

This includes the hole-free long activated records from [long activation](https://github.com/EvanDashRust/Conjecture-Killers/blob/334aff681f7b07848cb75c476e530c0293cc4d8a/Research/Erdos64/work/astra63/long_activation.md), once their prescribed long choices are taken **simultaneously**. We do not require that the original small-step witness has large price. In the application source activation may provide a long option on its actual selected support even if its small-step pair differs from that option. Each prescribed open interior lies inside a single component of \(G-S\). Source holes are not included implicitly; if some original source sites are unusable then treat them as explicit deleted positions and count the new path fragments, or first take the hole-free case.

**Long-bank inequality.** For T at least a sufficiently large absolute multiple of \(B(L)\),
\[
             q\le C\left(\frac{m}{T}+s_0+
                                \frac{B(L)\mathcal B}{T}\right).       \tag{5}
\]
No maximum-degree hypothesis, source optimality, or upper price bound is needed. In particular these repeated receivers need not be off the source.

Proof. Use (3) on each component touched by the bank, with the actual simultaneously private length-\(\ge T\) choices. The sum of errors is at most \(B(L)(\mathcal B+q)\). Discard all whose error exceeds \(\eta T/2\). There are at most \(2B(L)(\mathcal B+q)/(\eta T)\) such records. Every remaining record now has a genuine interval of signed cost at most \(-\eta T/2\), at its original endpoints. The new usable interval supports are private off endpoint labels by (3).

Make every reused on-source hub a **singleton part**, removing it from all source turns. Do likewise for protected sites used as endpoints, and for the off-source receivers. Split the remaining physical paths or opened circles into bins of at most \(a=\max(1,\lfloor\eta T/4\rfloor)\) sites. These are actual consecutive path portions; no crossing of a removed hub is allowed in a turn. The number of parts including singleton labels is at most \(m/a+2s_0\), by paying one additional fragment per removed source site.

Project the remaining records to their actual endpoint parts. Their graph is a forest, including prohibition of loops and parallel pairs. For any simple projected j-circuit use one true path turn inside each visited bin, of cost at most a, and a zero turn at a reused singleton. All intervals are simultaneously usable. A bin is used once, so no old position of a hub is reused. Even a projected loop between two distinct sites in one bin, or parallel pair between a bin and a hub, closes a simple actual cycle. The interiors avoid all A sites and all label sites except their own ends. Its consecutive length interval has signed cost at most
\[
                           j(a-\eta T/2)<0.
\]
A physical simple cycle has length at least three; such an interval contains a power of two at least four. Contradiction. Thus at most the number of parts survive. Combining the two costs,
\[
 q\le O(m/T+s_0)+\frac{2B(L)(\mathcal B+q)}{\eta T}.
\]
Absorb the last q term at the stated threshold, increasing constants. This proves (5).

The singleton placement of reused **on-source** labels is essential: the proof never treats a repeated label as an exterior point in an optimal path comparison. The [on-source counterexample to the off-source arm estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/c553c33aca88840c4b3a5bac57d2dc41d11d00b8/Research/Erdos64/work/astra63/ui_review.md) shows the danger of that step. Here the new graph on bins is controlled by actual positive interval excess, not by a path-length optimization across that label.

## 4. Consequences for the remaining long activation alternative

At a fixed L, suppose \(m\to\infty\), the prescribed long lengths satisfy \(T\to\infty\), \(q\ge\delta m\) for a fixed \(\delta>0\), and \(s_0=o(m)\). Then (5) implies
\[
                      \mathcal B \ge c_\delta\, mT/B(L)       \tag{6}
\]
for all sufficiently large m. The alternative of positive density of long arms to a vanishing fraction of the sites on A **cannot be supported behind boundaries and short-cycle populations with a bounded average charge**.

For example, if each touched component has \(h_U+u_U\le D_0\) for one fixed finite \(D_0\), then
\[
                  \mathcal B\le D_0(L+\log_2(2D_0))q
\]
because each touched component has at least one record. Equation (5) now excludes a positive-density bank at diverging T, whether its endpoints are all distinct, or its terminal sites include arbitrarily high-degree hubs on A. More generally it suffices that \(\mathcal B/q=o(T/B(L))\). Thus the obstruction requires components with many **distinct** boundary labels or many additional short packed cycles, counted at the logarithmic local weight in (4). Counting repeated edges at one hub as numerous different labels would be incorrect.

This also covers records containing a designated short target inside a component, provided the component contains only boundedly many other short parents and has bounded distinct boundary. Unlike simply applying short optimum to regions missing W, we have allowed full short parents inside the priced region. An onset of (6) is not yet contradictory: the source activation construction may have a huge population of unused short targets inside one touched component, or many source sites bordering several components. The price bill reflects exactly those unresolved geometric configurations.

When A consists of the large parents of the global optimum, every short parent wholly outside S is assigned to one component, so \(\sum_U u_U\le r_{\rm short}\). A short parent split by off-source labels is instead paid via actual boundary incidence. Without a bound on \(r_{\rm short}/m\) or the distribution of \(h_U+u_U\), one cannot replace the weighted bill by a linear source-mass charge. That is a precise target for a subsequent routing or minimum-order argument.

## 5. Latest small-cell results and separate scope

Mabel's [triangle/R6 reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/c553c33aca88840c4b3a5bac57d2dc41d11d00b8/Research/Erdos64/work/astra63/triangle_r6.md) extends the unconditional-contact restricted assembly descent to T, R4, R5, R6 with up to two missing ports at their corresponding minimum orders. Her [turn payments](https://github.com/EvanDashRust/Conjecture-Killers/blob/c553c33aca88840c4b3a5bac57d2dc41d11d00b8/Research/Erdos64/work/astra63/turn_payments.md) give finite smaller-replacement profiles for all seven overlap types and uncovered singleton vertices, subject to an actual supply-segment compensation criterion. Mabel's subsequent [matching supply](https://github.com/EvanDashRust/Conjecture-Killers/blob/856998a62db2d27b16c86a6f252f90d0f6310218/Research/Erdos64/work/astra63/matching_supply.md) and [adjacent triangles with X](https://github.com/EvanDashRust/Conjecture-Killers/blob/856998a62db2d27b16c86a6f252f90d0f6310218/Research/Erdos64/work/astra63/tt_angles.md) extend these finite descents: all five types T/X/R4/R5/R6 up to the stated defects, and all seven types under the explicit sparse supplier-matching condition for P and R2. Neither result licenses arbitrary overlap mixtures without those premises. The new local payment above addresses the complementary large-source access line; it does not replace those exact finite descents.

The controls verify the local exchange algebra including short parents that are used inside U, signed price and bin forest counts, and synthetic physical projected circuits with hubs on the original source. The local EP and incidence-width inputs remain written theorem dependencies; no unrestricted absolute ceiling, counterexample, or Lean closure is claimed.

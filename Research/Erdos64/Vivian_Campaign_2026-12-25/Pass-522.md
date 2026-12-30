# Pass 522 — Cap-aware cycle rank and far switches in a bounded-band packing

30 December 2026 UTC. The [scale-separated quota](Pass-521-Addendum.md) uses targets chosen in a bounded band, not an unrestricted long-cycle packing. A cycle exchange that makes a very long cycle is therefore **not licensed**. We address this limitation in two ways: short parents carry a definite fraction of the mass of a wider optimal band, and genuine bounded-price connectors between those short parents satisfy both a local constant multiplicity bound and a global rank bound using cycles that stay inside the band. Mabel's [preferred exit](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/preferred_exit.md) supplies switches at arbitrary boundary sizes; the price cap is obtained by the incidence-width theorem rather than assumed.

## 1. Parameters and the short-parent mass guarantee

Let G be finite, simple, dyadic-free, of order at most the one-defect minimum N. Let \(c\ge3\) be an upper bound on its actual physical circumference. Let X, of order x, be a nonempty protected set including every site below degree three. Use the [incidence-width theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/incidence_width.md), with
\[
               K_0=\lceil C L^d\log_2(2c)\rceil,\qquad
               B_0=CL^d,                                      \tag{1}
\]
where \(d,C\) may be enlarged. Its local consequence from [Pass 521 addendum](Pass-521-Addendum.md) is: for disjoint source cycles of length at least L, if every component off a marked cut H that touches any surviving source vertex misses the band \([L,K_0]\), their total **original** mass is at most \(B_0|H|\). All remote components may be arbitrary. The implication uses the extra transversal and signed local pricing, preserving all exact cycle edges at the enlarged cut.

Fix a wider upper cutoff \(K\ge K_0\). Take a **maximum-cardinality** packing of cycles with length in \([L,K]\) in \(G-X\), with union W of order s, r parent cycles. No exchange in this proof may produce a cycle longer than K. Consider a length threshold \(D\) with
\[
                     D\ge 2 B_0 K_0,\qquad K\ge D.             \tag{2}
\]
Let \(W_s\) be the union of parents of length **below D**, total mass \(s_s\), number \(r_s\); let \(W_\ell\) be the rest with mass \(s_\ell\) and number \(r_\ell\).

In \(G-X-W_s\) take a maximal disjoint family of cycles of lengths \([L,K_0]\); write Z for its union. It contains at most \(r_\ell\) cycles, because otherwise replacing *all* the long parents by these cycles and keeping the short parents would increase the wider-band packing count. No claim that only particular long parents can be exchanged is needed. Thus \(|Z|\le K_0 r_\ell\).

In \(G-(X\cup W_s\cup Z)\) the small band is missing. Use (1) on the original long parents, including any sites removed by Z:
\[
       s_\ell\le B_0(x+s_s+K_0r_\ell)
               \le B_0(x+s_s)+\frac12 s_\ell .
\]
Consequently
\[
                       s_\ell\le 2B_0(x+s_s).                 \tag{3}
\]
In particular if x is negligible compared with s, a definite fraction \(1/(1+2B_0)\) of the old packing perimeter must be carried by parents shorter than \(D=O(L^C\log(2c))\) even when the wider band has a vastly larger upper cutoff. The fraction is polynomial in \(1/L\), not a loss depending on the circumference or degree. Maximality by inclusion alone would not suffice for this argument.

## 2. Threshold-aware local multiplicity when the parents are short

Work with any selected subset of q short parents of W, each length at most D, and a bank of genuinely private connector paths each of actual length at most F. Each connector has two distinct actual contacts on these parents. All contacts are distinct across the bank; every open connector interior misses W, X and all other selected connector interiors. A connector from one parent to another is far; a same-parent return is far only if the two circular distances between its contacts are both at least L.

Suppose we first color-conflict thin the far bank so that **any two contacts on the same parent are separated in both directions by at least L**. As in [Pass 520 §4](Pass-520.md#4-vanishing-density-for-independently-tipped-far-switches), the same-edge condition is automatic and at most \(4(L-1)\) other connectors conflict with any given one. The loss is at most \(4L-3\).

For this thinned bank every cycle of the real graph consisting of its chosen parents and connectors has length at least L. A cycle using a connector must traverse a parent arc between distinct contacts before the next connector (each contact supports only one connector); that arc alone has length at least L.

Assume additionally
\[
                               2D+32F\le K .                  \tag{4}
\]
There are now at most eleven thinned returns on any one parent, and at most 31 connectors between any two given distinct parents. If there were twelve or 32 respectively, take just that subbank, and the corresponding one or two whole parent cycles. Its total physical edge count is at most \(2D+32F\). **Every** cycle in this small comparison therefore has length in \([L,K]\), both lower and upper checks. The subcubic rank estimate of [Pass 410](Pass-410.md) gives more disjoint cycles than the number of selected parents: for cycle rank \(\mu=j+c_0\), with j connectors and at least one component \(c_0\), the allowable maxima are \(R(1)=12,\ R(2)=32\) as in that pass. Replacing these parents would improve the band packing. This is the exact missing upper-length license from Pass 521. The numerical multiplicities do not depend on the global parent count.

## 3. A logarithmic-circumference global rank payment with bounded physical cycle lengths

The local cap (4) does not control a simultaneous exchange involving many parents. Here is a separate global estimate that does.

**Claim.** There is an absolute \(C_*\) such that, when
\[
                 K\ge C_*\max(D,F)\log_2(2c),                 \tag{5}
\]
the number m of connectors in the thinned bank on q selected short parents satisfies
\[
                              m\le C_* q\log_2(2c).           \tag{6}
\]

We prove the bounded physical cycle extraction rather than invoke an unrestricted rank certificate.

### 3a. The physical graph has bounded treewidth

Every 2-connected block of G has simple path length at most \(c^2\) by the [path/circumference bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits). Its depth-first tree gives a tree decomposition using root-to-site paths as bags; edges join comparable vertices and the bags of a fixed site form a connected subtree. Join the decompositions at their real articulation sites, including two-vertex bags for bridges and isolated-site bags. Thus the whole physical G admits a decomposition of bag size at most \(1+c^2\). Subgraphs and minors keep this bound (on contractions identify the two adjacent labels in each bag). Every nonempty simple minor therefore has minimum degree less than that bag size, by pruning leaf bags contained in their neighbors and selecting a private site in a remaining leaf bag.

In any nonempty multigraph minor J of G of minimum degree at least three there is a circuit using \(O(\log(2c))\) logical edges. A loop or a parallel pair suffices if present. Otherwise set \(b=\lceil12\log_2(2c)\rceil\). If J had girth \(>8b+4\), partition it by nearest centers in a maximal set with distances greater than \(2b\), consistently breaking ties. Each part contains the radius-b ball at its center, hence at least \(2^b\) vertices, and has a spanning tree of radius at most \(2b\). There is no other intra-part edge and no parallel inter-part pair, by the girth threshold (each tree turn costs at most \(4b\) edges). A part of order t has at least \(3t-2(t-1)=t+2\) outgoing edges. Contract the part trees; the simple minor has minimum degree at least \(2^b\), greater than the bag size. Contradiction. This is the minor argument of [incidence width](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/incidence_width.md), now applied just to the physical subcubic graph and its minors, not to a weighted graph claiming to be physical.

### 3b. Keep eligible cycle lengths through repeated extractions

In the physical graph on q parents and m connectors, suppress every degree-two path (retaining its true physical price), and disregard the separate pure-parent components for the extraction. The multigraph \(Q_0\) has \(2m\) degree-three sites, \(3m\) edges. Each edge represents a private real path of length at most \(F_0=\max(D,F)\), either one whole connector or an arc between successive contacts on a parent. A loop of one-contact parent represents that genuine cycle at its root. This is a minor of G, including its multigraph interpretation. When later expanding circuits, use the true paths. All cycles expanded from \(Q_0\) have length at least L by tip separation.

Iterate the following operation. After selecting disjoint circuits, let B be the set of their original \(Q_0\) vertices. Delete every original edge incident to B, at most \(3|B|\) edges, and keep other original edges (isolated used sites can also be removed). Recompute the [bounded resuppression](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/healthy_core.md#edge-volume-and-bounded-resuppression) from this damaged \(Q_0\). That loss-token procedure starts at minimum degree three, trims degree-at-most-one sites and deletes maximal degree-two strings of more than ten original edges, discards separate degree-two cycles, then suppresses the remaining strings. It loses only \(O(|B|)\) original edges in total. The resulting J, if nonempty, has minimum degree three with each new edge using at most ten original edges. This application concerns unweighted incidence and is valid for loops and parallel edges as in the cited count.

Write \(g=8\lceil12\log_2(2c)\rceil+4\). In a nonempty J the preceding minor argument gives a circuit of length at most g (edges). It expands to at most \(10g\) original \(Q_0\) edges and at most \(10g\) original sites, and then to a genuine physical cycle of length at most \(10g F_0\). It avoids all previously selected physical cycles: expansions use private original edge interiors, and every original vertex on a previous circuit belongs to B. The lower length L holds as above. Add its original sites to B and continue.

If t cycles have been extracted, \(|B|\le10gt\), and at most \(C_1gt\) of the \(3m\) original edges are lost including all damage and recomputed long-string deletions. Thus J remains nonempty while \(C_1gt<3m\). We can extract \(\Omega(m/\log(2c))\) **vertex-disjoint physical cycles of length between L and \(10gF_0\)**. These cycles miss all old parents not among the q selected ones. Enlarge \(C_*\) in (5) so that their entire range is within the chosen wide band. If their number exceeds q, the actual band packing improves, impossible. This proves (6).

The use of bounded resuppression is necessary here: deleting prior cycles and then freely suppressing arbitrarily long degree-two strings would not control the physical price of the next short logical circuit. Recomputing from the original weighted kernel preserves the per-edge cost bound at every step.

## 4. Wide-band version of the matched far-switch theorem

Put \(S=X\cup W\). Since W is maximal for \([L,K]\), no component of \(G-S\) contains a cycle in that band, hence none in \([L,K_0]\). Use Mabel's incidence-width local theorem to add \(O(|S|\log(2L))\) vertices to S, hitting all cycles of length at least L. Keep the actual original W tips and endpoints in the following price comparisons.

Select any collection of distinct exterior components, one independent path switch (difference one or two) through each, with both actual tips on short parents \(W_s\), and all tips distinct across the bank. This includes the preferred exits of cyclic components or repeated preferred label provided by Mabel's [preferred-exit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/preferred_exit.md). No assumption on the number of exits or boundary edges of those components is imposed.

Let \(p_i\) be the maximum actual path length between those two tips through its own component. Use that path once, splitting it at the extra cut and keeping its edges incident with the enlarged cut fixed. The remaining portions have disjoint supports inside low-circumference components off that cut. Protect even singleton portions and their endpoints; apply [simultaneous local pricing, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/local_path_cut.md#1-statement-for-paths). Then concatenate with the fixed pieces. All replacements stay in their original component outside S and use the original two tips. The summed cuts and fixed edges cost \(O((s+x)\log(2L))\), and there are at most \(s_s/2\) switches since tips are distinct. We obtain genuine, simultaneously usable intervals at the chosen tips with
\[
                2l_i-u_i\le-\eta p_i+e_i,\quad
                e_i\ge0,\quad \sum_i e_i\le B_1(L)(s+x),       \tag{7}
\]
where \(B_1=CL^C\) is absolute. This is the signed interval version of the width reduction, not the assertion that each switch has short physical length.

Fix integer bin width \(A\ge 2\) and partition the short parents into path bins of at most A sites, with \(v\le s_s/A+r_s\) bins. Call \(m_f\) the number of far switches in the original bank. Set aside errors \(e_i>A\), at most \(B_1(L)(s+x)/A\) of them. Project the remaining switches with maximum \(p_i>3A/\eta\) to their bins. They form a forest including exclusion of loops and parallel pairs: a simple circuit would concatenate the independent intervals along its actual turns of length at most A, giving strictly positive excess, hence a power of two. There are at most v such long-price switches. On the rest both switch choices have physical price at most \(F=\lceil\max(A,3A/\eta)\rceil\).

Assume the local cap (4) holds with this F. Color-conflict thin far switches at factor \(4L-3\) as in §2. Remove the at most \(11r_s\) same-parent returns (including all bin loops), and keep one per bin pair, at a factor at most 31. This leaves the simple privately tipped adjustable graph with true price and bin length at most F. [Adjustable projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8641de4b3a8c47e2fca61072a4127b747c6bc88/Research/Erdos64/work/astra63/adjustable_projection.md) gives
\[
 m_f\le\frac{B_1(L)(s+x)}{A}
       + O\!\left(L(s_s/A+r_s)A^{7/9}\log^{14/3}(2A)\right).  \tag{8}
\]
If instead (5) is also met, §3 bounds the normalized, thinned bank by \(O(r_s\log(2c))\), and hence alternatively
\[
 m_f\le\frac{B_1(L)(s+x)}{A}
                +O(s_s/A+r_s+Lr_s\log(2c)).                 \tag{9}
\]
Every replacement used in these deductions is genuinely within the wide band, including those used to bound multiplicity. The density test itself just uses dyadic avoidance on its actual simple cycles.

By (3), when \(x\le s_s\) we have \(s+x\le O(B_0)s_s\). Thus for fixed L and \(\epsilon>0\) choose sufficiently large A polynomial in \(L+1/\epsilon\) (all costs here including B0,B1 are polynomial), then choose a wide cutoff K satisfying (4). This yields
\[
                             m_f\le\epsilon s_s+C_{\epsilon,L}r_s,  \tag{10}
\]
with a finite polynomial dependence on L and \(1/\epsilon\), *even though W is a maximum packing only in the bounded band*. No estimate of c is used in the normalization except in choosing K0 and D; the constant A is independent of c. If c grows, one may take K of order a sufficiently large polynomial in L times \(\log(2c)\) with a constant allowing (4), or a larger power scale. In an ordinary body of price p with \(c\le2p\), choose \(L=p^\alpha\) with appropriately small fixed \(\alpha\) and K a higher fixed power of p. Then the short parents D and switch-price F are below the wide scale with a certified upper exchange license.

## 5. Scope and next step

Mabel's new [variable-turn models](https://github.com/EvanDashRust/Conjecture-Killers/blob/d941b6d0b61e1d5f7d2e7444d4de228b9f253183/Research/Erdos64/work/astra63/turn_models.md) supply a different genuine dyadic descent whenever actual cells and seams realize a uniform fourfold cycle price, with variable internal turns allowed. Its 30 checked concrete controls lift quotient four-cycles to physical 16-cycles. It complements the cap-aware matching result here; it does not claim a universal supply of the cells or seams. A promising next step is to calibrate chosen physical switches and short parent cells to uniform cycle prices, retaining actual port separation rather than requiring an ordinary equal-length subdivision.

Pass 521 supplied many simultaneous accesses to bounded target cycles but could not invoke a maximum-packing rank constraint for arbitrary new cycles. The present proof supplies the missing upper-length license for banks with **short parents and bounded chosen prices**, and derives such a short-parent mass guarantee for the wider optimum itself. A repeated-tip bank still has to be converted into a matching (or handled by a separate label argument). Near returns, genuine long-price forest edges, tree components, and the possibility of a sparse far-switch supply are explicit remaining branches. The argument has not forced an exact power on a genuine counterexample.

The synthetic checks exercise the short/long mass absorption, actual far-tip spacing, the original-kernel damage/resuppression and physical traversal accounting, and the numerical exchange and bin-density bounds. They do not formally verify the cited price, width or adjustable projection theorems. No unrestricted vertex ceiling, counterexample, or Lean closure is claimed.

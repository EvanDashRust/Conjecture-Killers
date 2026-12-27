# Pass 299 — ordinary price amplification without a common bounded gcd

2026-12-27 UTC. **Written conditional arithmetic lemma, independently tested residue interface; no new unconditional vertex or density jaw.** This supplements rather than replaces Mabel's fixed-slot gap theorem (commit [20f83ca](https://github.com/EvanDashRust/Conjecture-Killers/commit/20f83ca01f03357d26d28fa168d3597655473231)). That theorem already obtains a power-saving on terminal spectrum gaps with genuine return and fixed true-slot parameters, using its separate bounded paired modulus, compatible arm and interval sweep. Here the algebraic amplification works even without a fixed bound on the individual gcd, and identifies the precise shared-modulus obstruction of the ordinary price sum.

## 1. Setup

Let \(A_1,\ldots,A_k\) be independent finite subsets of nonnegative integers with \(0\in A_i\), width \(w_i\le H\), and
\[
 |rA_i-rA_i|\ge S\ge2,\quad r\ge1 \text{ fixed}.
\]
The repeated signed sets here are **only cardinality inputs**; an actual assembly always uses each menu at most once. Write \(g_i=\gcd A_i>0\), \(W=\sum_i w_i\), and \(G=\max(1,\lceil4rH/S\rceil)\). The elementary interval count gives
\[
 S\le 2rw_i/g_i+1,\quad g_i\le G,\quad w_i\ge H/G.
\]
The last inequality uses \(S-1\ge S/2\). There are at most \(G(1+\lfloor\log_2 H\rfloor)\) classes classified by gcd and the dyadic bin of \(w_i/g_i\). A largest cohort shares gcd \(g\le G\) and normalized widths in \([H_1,2H_1]\). In particular \(H_1\ge H/(2G^2)\). Divide that cohort by \(g\), preserving signed cardinality.

A sufficient large-scale regime is \(H_1\to\infty\), \(t\le H_1/4\), where
\[
 t=\max(1,\lceil H_1/S\rceil,\lceil4r(1+\log\log(4H_1))\rceil),
\]
and cohort size at least \(C_r(t+G^2+1)\) for a sufficiently large constant depending only on \(r\). For example, it suffices to require
\[
 H/G^2\gg G+\log\log(4H),\qquad
 k\ge C'_r G\log(2H)(G^2+\log\log(4H)+1).
\]
Here the first inequality is an asymptotic sufficient condition, not a computed finite cutoff. No comparison of graph order is used in this integer lemma.

## 2. Get an ordinary lattice interval from signed counts

The normalized cohort has gcd one individually. This extends the integer argument of Mabel's [logarithmic amplification](../work/astra63/logarithmic_amplification.md) from \(3A-A\) to \(rA-rA\).

For a sum \(B\) of \(b\le t\) distinct normalized menus, the signed sum is the sum of their signed sets. These sets have gcd one and diameter between \(2rH_1\) and \(4rH_1\). Each has size at least \(S\ge H_1/t\). Adding them in increasing order of their diameter and applying Lev's Theorem 5 ([arXiv:0806.4580](https://arxiv.org/abs/0806.4580)) gives increments at step \(j\ge2\) at least
\[
 \min(2rH_1,1+\sum_{\ell\le j}(|rA_\ell-rA_\ell|-2))
 \ \ge jH_1/(2t),
\]
since \(H_1/t\ge4\). Count the first set directly. Summing yields
\[
 |rB-rB|\ge b^2 H_1/(4t).
\]
For any physical ordinary partial sum \(Z\), Pluennecke–Ruzsa (Petridis, Theorem 1.2, [arXiv:1101.3507](https://arxiv.org/abs/1101.3507)) gives
\[
 |Z+B|\ge |Z|^{1-1/(2r)}|rB-rB|^{1/(2r)}.
\]
Use \(u=\lceil4r(1+\log\log(4H_1))\rceil\) fresh single menus starting with \(\{0\}\). This produces at least \(H_1/(2t)\) elements (iterate the previous inequality; \((1-1/(2r))^u\le e^{-u/(2r)}\)). Append disjoint blocks of \(b=1,2,4,\ldots,2^{\lfloor\log_2t\rfloor}\) fresh menus. After each block the cardinality is at least \(c_r b^2H_1/t\), where \(c_r=4^{-2r}\). The induction uses the identity
\[
 (c_r/4)^{1-1/(2r)}(1/4)^{1/(2r)}=c_r .
\]
For the initial block the seed already suffices. Thus at most \(3t\) menus produce a gcd-one ordinary sum with at least \(c_rtH_1/4\) elements in a width at most \(6tH_1\).

Repeat with a sufficiently large constant number of disjoint blocks. Lev's Corollary 1 at \(\ell=6tH_1,\ n=\lfloor c_rtH_1/4\rfloor\), with more than \(2\lceil(\ell-1)/(n-2)\rceil\) blocks, gives an interval of at least \(2H_1\) consecutive width. This requires \(n>2\) and holds for sufficiently large \(H_1\). No signed sum is taken as an ordinary price.

Rescale by \(g\). The interval now has step \(g\), width at least \(2gH_1\), and endpoint loss measured against the full range of these seed menus at most \(C_rH t\). Since \(t=O_r(G+\log\log(4H))\), this is the loss budget.

## 3. Absorb the heterogeneous residues

Every unused member of the cohort extends the seed lattice interval by its entire width using the two extrema. This follows from its width at most \(2gH_1\), which is no larger than the current interval, and from divisibility by \(g\). Reserve enough of these cohort members to make the interval width at least \((g+2)H\). All widths are at least \(H/G\), so at most \((g+2)G+1\) further menus suffice. Their addition costs no endpoint loss.

For the remaining menus, start a residue set \(R=\{0\}\) in \(\mathbb Z/g\mathbb Z\). Greedily reserve one menu whenever adding its residue set strictly enlarges \(R\); stop when no menu does so. At most \(g-1\) menus are reserved. At the stopping point every remaining menu's translations preserve \(R\): addition contains \(R\) and has the same cardinality. Since translation on a finite group is invertible, \(R\) is invariant under the subgroup they generate, and contains that subgroup because \(0\in R\).

Let \(d=\gcd(g,\bigcup_{\mathrm{remaining}}A_i)\), with \(d=g\) for an empty remainder. The subgroup consists of residues divisible by \(d\). Every such residue has an actual representative \(v\) obtained by selecting one constituent of each reserved menu, \(0\le v\le(g-1)H\). If the lattice interval is \([L,U]_g\), it follows that every multiple of \(d\) in
\[
 [L+(g-1)H,U]
\]
is in its ordinary sum with the reserved menus: select the representative modulo \(g\), then take \(x-v\in[L,U]_g\).

Round the endpoints inward to multiples of \(d\). The resulting grid has width at least \(3H-2d\ge H\) (indeed \(g\le H\) from the original positive menu widths). All remaining menus consist of multiples of \(d\) and have width at most \(H\), hence append them using their extrema and extend the interval by their full width.

**Conclusion.** The ordinary sum of ALL menus contains a step-\(d\) progression, for some \(1\le d\le G\), whose endpoint loss relative to \([0,W]\) totals at most
\[
 O_r(H(G+\log\log(4H))).
\]
Moreover **all except at most \(g-1\le G-1\) menus have every element divisible by \(d\)**. The cohort menus used for seed and extension are divisible by \(g\); all unreserved remainder menus are divisible by \(d\) by construction. In particular, at least \(G\) menus with gcd one force \(d=1\); at least \(G\) with gcd at most two force \(d\in\{1,2\}\).

This is a single-use physical price statement if and only if the underlying physical composition realizes all ordinary independent selections. It does not provide that composition by itself.

## 4. Application and scope against the latest gap proof

Use the independent sections in [paired signed index](../work/astra63/paired_signed_index.md), \(k=\lfloor B^a\rfloor,\,d_{\rm geom}\gtrsim B^{1-a/100},\,h=d_{\rm geom}/k\), with \(\sum_i\max E_i\le B\), minimum \(w_i\), and signed size \(|rE_i-rE_i|\gtrsim h/\log^{202}(2B)\) for fixed \(r\). Translate to \(A_i=E_i-w_i\). For sufficiently large \(B\), discard only \(O(B^{.95a})=o(k)\) menus whose maxima exceed \(H=\lceil B^{1-.95a}\rceil\). With the signed lower bound,
\[
 G=O_r(B^{.06a}\log^{202}(2B))\le B^{.08a}
\]
eventually. This is an asymptotic bound, not a practical numerical estimate. The cohort-size and scale requirements hold even in any restriction to at least \(B^{a/2}\) of the remaining menus. The resulting progression has step at most \(B^{.08a}\), endpoint loss \(O_r(B^{1-.87a})\), and total available width at least a constant times \(B^{1-.51a}/\log^{202}(2B)\). The loss is lower order than that width. Almost all of these menus share the final modulus. This supplies an alternative arithmetic interface if local gcd control deteriorates with the scale, as for sparse damaged sections. The precise physical hypothesis remains that the menus are independently realizable, and their full signed growth survives any damage.

Mabel's newer [paired gcd](../work/astra63/paired_gcd.md), [paired gap rate](../work/astra63/paired_gap_rate.md) and [interval sweep](../work/astra63/pair_interval_sweep.md) (20f83ca) establish stronger bounded-gcd/compatible-arm inputs in their *fixed true-slot* geometry, and a written conditional actual-cycle closure. Where those inputs hold, use that theorem directly. This pass does not assert that heterogeneous gcd alone forces a dyadic length: the lattice can have an incompatible translation, and end connections can cost too much. Nor does it prove the true-slot parameters remain fixed through arbitrary reduction, or furnish an effective unrestricted order cutoff.

## 5. Controls

[Pass299Control.js](Pass299Control.js) is standalone JavaScript (Node compatible); [recorded output](Pass299Control.log). It exhaustively forms ordinary sums for 3,000 deterministic small random inputs to the residue-extension step and checks every reported progression point (412,545 points), including 2,268 gcd-one cases. It also checks 8,320 elementary lattice-width bounds and 21 structured residue controls. These controls do not prove the general analytic lemmas, graph composition, a finite upper bound or Erdős #64. The written proof uses the cited integer-set results. The unrestricted conjecture remains open.

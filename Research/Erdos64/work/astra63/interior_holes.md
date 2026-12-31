# Charging only displacements across an interior boundary

31 December 2026 UTC. [Vivian 620](https://github.com/EvanDashRust/Conjecture-Killers/blob/b9d86fe2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-620.md) counts the primary holes of a row in its whole enlarged frame. Counting instead on an **interior overlap** avoids charging the entire cost cutoff as a loss. For a smaller cap, the only possible loss at an endpoint requires its own origin to be close on the scale of that cap.

## 1. Result

Write \(\ell(x)=\log_2(2x)\), \(\ell_2(x)=\log_2(2+\ell(x))\). For a genuine raw or whole nonbare slot A strictly below N, with p its true maximum, w its actual largest interval width and L its own maximum opened logical circumference increased to three, set \(D=L+w+1\). Then
\[
                      p=O\big(D\ell(D)^2\ell_2(D)^2\big).        \tag{1}
\]
Consequently in any ordinary derivation, for K,R the largest circuit sums of slot minima and slot maxima respectively,
\[
                   R=O\big(K\ell(K)^2\ell_2(K)^2\big)
                     =O\big(M\ell(M)^2\ell_2(M)^2\big).         \tag{2}
\]
This concerns actual price. M itself is still unbounded by this argument.

For (2), on any contrary sequence \(R/K\to\infty\) apply the [half-density branch](half_branch.md) with \(p=\Theta(R),\ L\le M\le K,\ w=O(K)\). All constants in the analytic estimates are absolute, but this gives no numerical cutoff at the first obstruction. The dependencies include [the window theorem](unclipped_windows.md), which uses only the earlier unspecified polylogarithmic estimate at the relevant point.

## 2. Local losses

For (1) we can pass to \(p/D\to\infty\), the only case needing proof. Use the same row as [Vivian 620 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/b9d86fe2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-620.md). By [width expansion](width_absolute_half.md#2-expansion-at-the-actual-width) there is a maximizing chain segment with \(n=\Theta(p)\) plain steps, summed nonplain maximum \(B=O(D)\). The unary tree has boundedly many chains. On a chain the steps of movement at most w cost \(O(w)\) together, the bounded number above w pay \(O(L+w)\) for their exposed units, and the other unexpanded children all together cost \(O(w)\). This uses the maximizing traversal defining the unary tree.

Use the [parity reference frame](plain_parity_images.md#1-data-and-claims) for this segment. Its origins x lie in \([0,X]\), \(X=2n+O(B+1)\), with spacing at least two. The number in any subinterval of length l differs from \(l/2\) by \(O(B+1)\). The opposing cap at x has maximum \(b_x\le p\). A unit is allowed. For a nonunit, the full cap menu has suffix deficit \(O(D)\) at every suffix by [the earlier absolute suffix bound](uniform_windows.md#1-results), since its entire menu translates into A.

For each dyadic \(P\ge D\), **in any position window of length P**, Vivian 620 §1 gives
\[
          \#\{x:P\le b_x<2P\}
                 =O\big(\sqrt{P D}\log_2(2+P/D)\big).          \tag{3}
\]
Use the trivial bound when P is within the absolute deficit coefficient of D. All prices at each such position can be tested against every price at a different position with the intervening real advances fixed. This is the required directed pair hypothesis.

At **any one boundary** t the number of origins with \(|x-t|\le b_x+2\) is at most
\[
                    E=O\big(\sqrt{nD}\log_2(2+n/D)\big).       \tag{4}
\]
Indeed the origins of cap cost below \(2D\) cost \(O(D)\) by spacing. At scale P the relevant origins lie within \(2P+2\) of t, so (3) applies in constantly many position windows. Sum the increasing geometric bound up to \(p=O(n)\). This argument does not multiply the price count over the **whole row** by a typical displacement. In particular \(E=o(n)\).

Choose a power \(S\in[n/16,n/8]\), take \(H=\lfloor S/10^5\rfloor\) and omit all caps with maximum above H. This loses at most \(O(E)\) positions by (3), since all omitted scales are comparable with n with fixed constants. The whole-row hole bound would also lose \(O(H)\), which is too large here. By [aligned service](mixed_aligned.md#counting-lemma) after inserting skipped lattice points in each constant-parity block, the largest block span is at most \(32H+O(B+E+1)\). Indeed the no-B inequality there is \(r\le14h+8S'+6\) in lattice sites with \(S'\le2H\) larger than all retained powers. Consequently S exceeds ten times H plus ten times this largest span plus ten, eventually. All image tests below therefore apply.

## 3. Two interior counts

For the remaining origins write U for direct units, and take a primary even power \(P_x\ge4\) and an odd \(Q_x+1\) at each nonunit, with \(Q_x\ge2\) a power of two. Use the exact [image identities](plain_parity_images.md#2-nearly-full-images). The following images are all different:
\[
          x-1,\ x+1\quad(x\in U),\qquad
          x+P_x,\ x-P_x+S\quad(x\notin U).
\]
At every unit the extra image \(x-1+S\) misses the primary set, as does \(x-Q_x-1+S\) at each nonunit. Distinct extra images are **not** presumed. The tests use reduction by two across an odd coordinate difference, and across a displacement exceeding every constant-parity block when the correction is required. This is why S was chosen above the block threshold.

For any integer interval \(I\subseteq[S,X]\), write \(u(I)=|U\cap I|\) and let Z(I) count the integers of I missing from the primary images. Then
\[
                     Z(I)\le u(I-S)-u(I)+O(E).                \tag{5}
\]
Indeed every retained nonunit with origin in I pays its plus image there, except for crossings of the right boundary counted in (4). The minus images of nonunits in \(I-S\) lose at most (4) at the left boundary in their unshifted coordinates. The corresponding two nonunit counts before boundary losses are \(|I|/2-u(I)+O(E)\) and \(|I|/2-u(I-S)+O(E)\), since \(B+1=O(E)\) and the omitted count is \(O(E)\). Units pay at least \(2u(I)-O(1)\). All these payments are distinct and (5) follows.

First take \(I=[S,X]\). The extra unit images from \(I-S\) are mutually distinct and all but at most one land in I. Thus (5) gives
\[
                                 u([S,X])=O(E).
\]
This alone need not control the unit count before S. Take now \(I'=[2S,X]\). Its predecessor \(I'-S\) lies in \([S,X]\), so \(Z(I')=O(E)\). At each remaining nonunit with origin in \([3S,X-S]\), the extra odd image lies inside \(I'\), since \(Q_x+1\le H\). These origins number \(\Omega(n)\) by spacing and the unit and omission counts. At a fixed extra image there is at most one origin per Q. Hence
\[
             n=O(E\log(2H))
              =O\big(\sqrt{nD}\log_2(2+n/D)\ell(n)\big).
\]
The separate applications of (5) avoid any requirement that a unit extra image differ from an odd extra image.

Writing \(r=n/D\), we have \(\sqrt r\le C\log_2(2+r)\ell(n)\), hence \(r=O(\ell(n)^2\ell_2(n)^2)\). For example the ratio of \(\sqrt r\) to \(\log_2(2+r)\) is eventually increasing and a sufficiently large constant multiple of \(\ell(n)^2\ell_2(n)^2\) exceeds the possible r. This upper bound implies \(n\le D^2\) eventually, so we can replace \(\ell(n),\ell_2(n)\) by constant multiples of \(\ell(D),\ell_2(D)\). With \(p=O(n)\) this proves (1).

[Controls](check_interior_holes.py) and [receipt](check_interior_holes.txt) exercise the boundary counts, both applications of the unit correction with overlapping extra types, and the arithmetic of the dyadic tail. No finite global price bound is computed.

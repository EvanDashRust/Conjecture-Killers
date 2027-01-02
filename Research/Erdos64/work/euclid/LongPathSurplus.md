# A terminal maximum far above the circumference supplies linear signed surplus

2 January 2027 UTC. **Conditional on the explicit local price inputs below.** In this note p is the maximum between prescribed terminals, c the circumference **inside the very same test**. The input is local margin and price counting. We use neither the uniform detour theorem nor a path exponent.

## 1. Claim

Let G be a finite connected simple dyadic-free graph of order strictly below N. Count z sites of degree below three. For distinct prescribed vertices s,t write p for the length of a longest simple s,t path, c for the longest cycle length (zero in a tree), and \(E\) for the greatest value \(u-2l\) over full intervals of actual simple s,t prices. There are absolute constants \(a>0,C<\infty\) on the indicated inputs such that
\[
                         \boxed{ E\ge a p-C(1+c+z). }           \tag{1}
\]
Consequently in a common dyadic-free host, if there is a genuine exterior s,t path of length b disjoint from G internally and using no edges of G, then
\[
                             \boxed{ p\ll 1+c+z+b. }            \tag{2}
\]
For the latter conclusion the host itself need not be strict. Indeed \(E\ge b\) would give a simple cycle interval reaching twice its lower endpoint. A fixed exterior slot of price b is needed just once.

This does not assert that a long path in an arbitrary 2-connected graph is covered by a bounded number of cycles. A long path here may run through many reversals on different rungs of a ladder, giving genuine independent price choices instead.

## 2. Local hypotheses

For clarity use the following uniform inputs at order below N. On any connected subtest with distinct terminals, maximum b, minimum d and r sites of degree below three counting also its terminals, there are absolute \(J,\alpha,\beta>0\) such that for \(b>Jr\) the actual terminal menu L satisfies
\[
        b-2d\ge\alpha b,\qquad |L|-1\ge\beta b,\qquad
                         L\text{ contains a consecutive pair}. \tag{3}
\]
Use J large, \(\alpha,\beta\le1\). The first follows from [Mabel shared_margin_damage §1(1)](https://github.com/EvanDashRust/Conjecture-Killers/blob/b3ff10b9d9918881a7e4802ae24fe15db0473a5e/Research/Erdos64/work/mabel_ii/expansion/shared_margin_damage.md), with truncated deficit at most \(3r\). The second follows from [Astra linear_terminal_unbounded](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) and the third from [physical_tile_cut §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/physical_tile_cut.md), since the through core has order at least \(b+1\). The core/embedded-loss, finite computational and local uniformity dependencies there remain inputs. We use [uneven_sumsets](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md) on independent menus with gcd one.

For a nonbridge block with its two chain ends bivalent and all other degrees full use also the ordinary unit pair and margin
\[
                      b-2d\ge 2+\xi(b+1)
\]
for some fixed \(\xi>0\), as in [Mabel radial_uniform_all §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b3ff10b9d9918881a7e4802ae24fe15db0473a5e/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_all.md). Import only these local rows. Its path-packing exponent, all large-order cover hypotheses and the disputed numerical step of V804 are unnecessary.

## 3. One nonbridge block

Fix two distinct sites in a nonbridge block X with terminal maximum b, circumference \(c_X\), and r sites below three including its two terminals whether low or not. We show
\[
                E_X\ge\alpha b-C_1(c_X+r) .                    \tag{4}
\]
Take a longest terminal path and use [LadderLoss](LadderLoss.md). Use (3) on each rung test whose maximum \(w_i>Jz_i\), and fix all others at their original portions. The cost v held fixed, including the parts of the path on the cycle, is at most \(c_X+J(r+1000c_X)\). The retained menus are independent for this actual path. Each has width at most its maximum \(w_i\le c_X\). Their total cardinality excess is at least \(\beta\) times their total width. After translating the minima to zero the gcd of each is one.

By uneven interpolation the total interval loses at most \(H=\lceil12c_X/\beta\rceil\) at either end. If the width is at most \(2H\), using the minimum singleton loses at most \(2H\) on top instead. An empty list also works. The interval excess after adding back the fixed cost is therefore at least
\[
                      \alpha(b-v)-v-3H ,
\]
which proves (4). All variable sections are actual choices off the remainder of the chosen path. The two rails of LadderLoss are used to bound the exposed positions, not for closure of these price alternatives.

## 4. Combining many blocks without summing their circumferences

Use the s,t chain of blocks and bridges in G. Restricted to that chain, at most \(2z\) sites are low by charging each additional joint to an original low in its hanging part, as in RestoredStar §2. True minima and maxima add on the chain. In a nonbridge block i write \(j_i\) for the number of bivalents **off** its two chain ends, and \(b_i,d_i\) for its genuine extrema. Thus \(\sum j_i\le2z\). There are at most \(g+1+2z\) bridges for g nonbridge blocks. Indeed adjacent bridges in the chain have a low common site. A chain of only bridges already gives (1) by enlarging C.

We can fix positive \(\delta,\beta'\) and sufficiently large \(J'\) so that all blocks with \(j_i=0\) or \(b_i>J'j_i\) have a unit pair and
\[
                b_i-2d_i\ge 1+\delta b_i,\qquad
                              |L_i|-1\ge\beta' b_i .           \tag{5}
\]
For \(j_i=0\) both ends are bivalent within the block by strict comparison, so use the last row of §2, and the unit pair at bounded prices. For \(j_i>0\) use (3) since \(r_i\le j_i+2\le3j_i\), increasing the threshold to allow the extra one. All excluded blocks have summed maximum at most \(2J'z\).

For blocks satisfying (5) with \(b_i>M(1+c)\), use their individual intervals from (4), choosing a large **fixed** M first. They contribute at least \(1+\alpha b_i/2-O(j_i)\) each, since \(c_X\le c\) and \(r_i\le j_i+2\). For all other blocks satisfying (5) take **one sum** of their actual menus. Uneven interpolation as in §3 with loss \(\lceil12M(1+c)/\beta'\rceil\) supplies an interval of excess at least their count plus \(\delta\) times their total maximum less \(O(1+c)\). Both families of blocks are independent. Use the remaining blocks at their minima and pay one per bridge.

The extra one in (5) and in the large-block bound pays for at least g minus the number of excluded blocks, leaving bridge cost \(O(1+z)\). Thus
\[
                         E\ge a_0\sum_i b_i-O(1+c+z)
\]
for some fixed \(a_0>0\). Since \(g\le\sum b_i\), the bridge bound gives \(p\le2\sum_i b_i+1+2z\). This proves (1). No choice of M depends on the number of blocks or their physical orders.

## 5. Additional form and scope

Together with the guarded connected signed estimate \(E\ge\gamma d-\nu p-C_\nu(1+z)\), (1) gives
\[
                       E\ge(\gamma/2)d-\epsilon c-C'_\epsilon(1+z)
\]
with an adjusted coefficient on d, for example \(\gamma/2\), for every fixed \(\epsilon>0\). Indeed take a convex combination with a sufficiently small positive weight on (1) and then choose \(\nu\) small enough to cancel the p term. With any fixed \(\gamma'<\gamma\) the same argument retains \(\gamma'\) by decreasing that weight first.

For (2) and (4) an exterior walk sharing ordinary sites would not suffice. And replacing \(c\) in the error by a constant without an independent bound is not justified. A single giant internal cycle remains a possible source of a high ratio.

# An exact serial interval and compulsory shortest-even turns

This is a finite comparison at the actual one-defect order minimum N of [terminal comparison](terminal_comparison.md). It does not assume a growing instance. Use the genuine-defect branch and [serial reassembly](serial_reassembly.md). Write q for the defect, \(B_i\) for the k nonbridge blocks of \(H-q\), and \(L_i\) for their simple port lengths. Write
\[
 T=r+\sum_iL_i,\quad r=k+1-f,\quad P=\min T,\quad Q=\max T,\quad \Delta=Q-2P.
\]
Here \(f=0,1\) counts the identifications and f is zero at \(k=1\). For \(k=1\) assume the ports are nonadjacent in the pinning arguments below. Each block has two bivalent ports and otherwise full degree. Each has both terminal parities by [unit passage](unit_passage.md). Under the computer-assisted [third margin](third_margin.md) one has \(\Delta\ge2k-1+f\), as in [Vivian 325](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0099200762f2f67866f13379a8c2aac6f266d6c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-325.md).

## An elementary sumset identity

All menus in this paragraph are finite nonempty integer sets. A menu is saturated on a parity if it contains every integer of that parity between its two extrema of that parity. For a menu containing both parities, put
\[
  a(X)=\min\{x-\min X:x\in X,\ x-\min X\ {\rm odd}\},\quad
  b(X)=a(-X).
\]
For an independent sum of sets with both parities, a is the minimum of all the a values, and similarly for b. This follows by using just one odd change at an extremum. Write \(w(X)=\max X-\min X\).

**Two menus with gaps at most two and both parities have a sum saturated on both parities.** More generally this holds for any independent sum of at least two such menus. Normalize every minimum to zero, write W for the sum of widths, and let a,b be the extremal odd changes for the sum. Its missing integers in \([0,W]\) are exactly the odd x below a and the integers x with \(W-x\) odd below b in distance from the top.

To prove this take a missing integer \(x\le W/2\). For a factor i of width \(w_i\) with \(W-w_i\ge x\), the first odd entry \(a_i\) has \(a_i-1\) also present, by the gap bound and evenness below it. The sum of all other factors has gaps at most two by increasing one coordinate at a time. Thus that adjacent pair covers the whole interval \([a_i-1,a_i+W-w_i]\) after the other factors are added. Hence \(a_i-1>x\) and \(w_i>x\). Such an i exists since there are at least two factors. Its width gives \(W-w_j>x\) for every other j, so the same conclusion holds at every factor. Their entries through x are the even integers there. Thus x is odd and below a. Reflection proves the top assertion. Missing integers of the indicated kinds really are missing by the minimum-odd-change identity.

A sum S saturated on both parities can absorb a further arbitrary menu C, maintaining exact saturation, whenever its largest consecutive gap is at most
\[
       R(S)=w(S)+2-a(S)-b(S).
\]
Indeed for either required output parity the translate from each successive entry of C is a step-two interval. Its lower endpoint before translation is at most \(\min S+a(S)\) and its upper endpoint at least \(\max S-b(S)\). These intervals therefore overlap or abut on the parity grid. This even applies to single-parity C. Both extremal odd changes can only decrease, so the next available bound grows by at least \(w(C)\). This is an exact absorption rule with no discarded ends. For the first two dense menus one has \(R(S)\ge \max(w_1,w_2)+1\), since \(a_i+b_i\le w_i+1\) by the first and last parity changes. The rule can be applied recursively on actual independent submenus, provided every endpoint used in the next test is witnessed. Saturation of the full rooted T is stronger than saturation of a subfamily with other extrema.

## The physical pinning

Suppose just the even part of T is saturated. Set \(P_e=\min(T\cap2\mathbb Z)\) and \(Q_e=\max(T\cap2\mathbb Z)\). Then, for a dyadic D,
\[
               P_e=D+2,\qquad Q_e\le 2D-2.                         \tag{1}
\]
Indeed at \(k\ge2\) the contraction of two units of joining price forces some \(D+2\in T\). At \(k=1\) identify the two nonadjacent terminals of \(H-q\), which have no common neighbor by square exclusion. The only possible dyadics of this strict comparison open to lengths D between the two ports, giving \(D+2\in T\). In either case saturation would supply D itself unless \(D+2=P_e\). It would also supply \(2D\) if \(Q_e\ge2D\).

In fact **each incident block edge at either port of every block is used by some realization of this very same minimum even price \(D+2\)**. Choose any specified port. For \(k\ge2\) use \(r-2=k-1-f\) unit joins and \(1+f\) identifications, placing one identification at that port, with the same cyclic choice of blocks up to permutation and reversal. The order is \(N-2\). For \(k=1\) use the identification above. The identified vertex has degree four. Delete the *other* edge at the specified port. The vertex remains full. Only the other end of the deleted edge can now be bivalent. Thus a dyadic is forced and cannot lie inside an old block. For \(k=2,r-2=0\) the only possible parallel edge would require both blocks to have terminal edges, impossible since the old total minimum would be four. The argument therefore works even in that case. At \(k=1\) any dyadic through the identification using incidences of just one port would have been in the original block. The new dyadic always uses the prescribed incidence. Restoring the two removed units gives a price in T, hence (1) forces the stated minimum. The selected port path can be installed in the original order and orientation. Different incidences need not be witnessed together.

More generally every even \(2\le j\le r\) at \(k\ge2\) gives the **same D** for the comparison at shift j. Indeed the opened price is \(D'+j\in[P_e,Q_e]\), and \(D\ge 2k-1-f\) from \(P\ge2k+1-f\). Hence \(j\le k+1-f<D/2+2\), which excludes every \(D'\le D/2\). Equation (1) excludes \(D'\ge2D\). At \(k=2\) an even j in range can only be two. At \(k\ge3\) no duplicate is possible. One may delete additional edges in that shifted ring whenever minimum degree at least two and at most one bivalent are preserved. Any forced cycle then still opens at this same D.

A consequence is that for \(r\ge4\) **at most one block can have a direct port edge**. Suppose two blocks do. Their only shortest price is one and every alternative costs at least four. Length three would give a square and length two would make both bivalent terminals have their remaining neighbor in common, impossible in a nonbridge block with no other bivalents. The pinning above already implies both have a nondirect alternative at an even minimum of T. In particular \(P\) must be odd and \(\alpha=P_e-P\) is the least odd increment in any block. When P is even set \(\alpha=0\).

Now reorder the two blocks consecutively and at \(j=4\) identify the three joins immediately before, between and after them. There are \(3+f\) identifications available and \(4\le r\). Drop both direct edges. The middle identified site is bivalent and the two others still have degree three. The forced dyadic gives \(D+4=P+\alpha+2\) in T. Each of the two blocks costs at least three above minimum. Some increment in the whole selection is odd and therefore at least \(\alpha\). At least one of the two named blocks must contribute an additional increment of at least three, impossible. This consequence permits other factors with arbitrarily large gaps if saturation has been obtained by absorption.

## Locating the remaining failure inside one block

Write \(\beta=Q-Q_e\). Equation (1) implies
\[
                       2\alpha+\beta\ge\Delta+6.                    \tag{2}
\]
At either extreme the correction is zero if that extreme is even. Otherwise it is the minimum cost of changing parity at that extreme, over all actual realizations. Thus odd alternatives of costs \(g_-,g_+\) on any one minimizing and any one maximizing route suffice for a contradiction when \(2g_-+g_+<\Delta+6\). There is no requirement that the two routes agree. A visited four-pole must preserve its actual pairing. A parity change there costs at most its span and must actually exist. A step two somewhere in its menu does not supply it.

If \(\alpha>0\), every minimum even realization uses exactly one above-minimum block, whose price increase is \(\alpha\). All other blocks use shortest paths. This follows since any odd increase already costs at least \(\alpha\). If \(\alpha=0\), every such path is shortest in every block. Consequently the pinning proves a further dichotomy at either end of a block. An incidence unavailable to shortest paths requires a block attaining the global cheapest opposite-parity increment and that incidence occurs on a path at exactly that increment.

Set \(c=(\Delta+6)/3\). At one fixed extreme, every realization has no parity change of cost less than c. In particular every traversed ordinary two-port subbody with all its physical terminal choices independent has span at least c. This assertion is recursive through the actual decomposition of [general pole geometry](general_pole_geometry.md) since a passage at that extreme realizes the appropriate extremum in every visited subbody. The same bound applies to any parity-flexible fixed-pairing visit. Under the multiplicative margin \(b_i+1-2(d_i+1)\ge\gamma(b_i+1)\) of [maximizing routes](maximizing_routes.md), one has
\[
       \Delta \ge \gamma \sum_i(b_i+1)-(1-f),\qquad
       c>\gamma Q/3 .
\]
All k blocks have both parities. Consequently \(k<3/\gamma\) and **each block has span greater than \(\gamma Q/3\)**. This is a constant count and comparable-scale conclusion, independent of the absolute width or maximum gap, once the even-band premise holds. A single comparatively small ordinary block rules out such failure.

At that fixed extreme, descend through any visited nonbare slot, choosing one visited child, until the extremal route in a remaining body P uses only bare slots. The size bound applies also to this last body. The traversal in P has no opposite-parity alternative within c of its cost. In the maximizing case its bare length is at least c. In the minimizing case it is the *opposite-parity price* that is at least c, with no lower bound c asserted on the bare length. No uniform conclusion about the sizes of unused slots follows. The reduction to one extremal bare route applies also to a single nonadjacent block whose even spectrum is saturated.

## The one-block case when the shortest through price is even

For \(k=1\) and \(P=P_e\), the shortest terminal distance in \(H-q\) is exactly D. No two shortest paths are internally disjoint, since their union would be a \(2D\)-cycle. In the directed acyclic graph of all geodesics, oriented by increasing distance from the first port, vertex Menger therefore gives an interior site on all geodesics. Both edges at each port occur by pinning. In particular there is a first mandatory interior site x and a last such site y, possibly equal. The geodesic prefixes to x contain two internally disjoint paths of the same length, as otherwise they would have an earlier mandatory interior site. Their length cannot be one because the first edges differ. Their union is a cycle, so this length is not a power. The corresponding suffix length at y is also not a power. The directed proof uses genuinely shortest paths. It should not be applied without a separate argument when only the shortest even price is prescribed.

The obstruction for the general problem remains absence of such a saturated band, or an extremal parity gap at the scale of (2). The accompanying synthetic examples deliberately do not assert the existence of any full graph realizing their data.

For arithmetic controls run `python -B check_even_band.py` in this directory. See [the receipt](check_even_band.txt).

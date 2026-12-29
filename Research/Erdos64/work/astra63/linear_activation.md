# Linear absolute gaps and interval widths up to the first raw failure

29 December 2026 UTC. Written argument at the [one-defect comparison](terminal_comparison.md), with the charged ordinary margin and [site deficit](site_deficit.md) as numerical inputs. This is independent of the asymptotic vanishing-gap theorem. The descent below uses only true prices, at the scale of one actual activated circuit. It does not multiply an error relative to the largest physical price by an uncontrolled ratio.

## Statement

Use the [physical ordinary decomposition](general_pole_geometry.md#physical-bodies-and-decomposition) of a genuine ordinary body below N. Assume **every proper raw descendant** has an interval of consecutive prices
\[
                             [l,2l+3].                         \tag{W}
\]
The root need not pass. In particular the statement applies to a least-order failure of (W), if one exists. No (W) comparison is imposed on the one-defect minimum itself. Write \(M\ge3\) for an upper bound on the logical circumferences of the openings after deleting their markers, allowing the parallel pair as a circuit if present. Fix \(0<\gamma\le1\) so every ordinary body in use has
\[
                       p-2d\ge1+\gamma p,                     \tag{1}
\]
with d and p its true raw price extremes. The [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition) supplies an absolute such constant with its earlier dependencies. Alternatively one may use the minimum positive value of \((p-2d-1)/p\) in a given derivation. No numerical value is claimed for the universal constant.

Activate each occurrence of a proper raw body at any one interval (W), independently between occurrences. Write the **activated lower** of a logical path or circuit as the sum of these l's and the physical unit edges on the traversed slots. Include no cost for an identification. Then:

* Every simple logical circuit in any opening has activated lower at most \(257 M/\gamma\).
* The maximum consecutive **absolute** gap of every raw terminal menu, including that of the root, and of every slot menu, is at most \(257 M/\gamma\).
* The activation choices may be varied arbitrarily before the proof. In particular the same linear bound applies to the largest width of an interval (W) in any proper raw occurrence.

These statements do not assert that the entire true maximum is \(O(M)\), that a relative gap is universally bounded, or that all ordinary bodies pass (W).

## 1. Switching between activated routes

On a route or circuit of j slots, if k proper raw terms are used there are \(u\le k+j\) units. The independent prices include the entire interval
\[
      [S,2S+3k-u],\qquad S=u+\sum_{i=1}^{k}l_i .
\]
For a genuine simple circuit S is at least three by physical simplicity. The interval lies between consecutive powers \(P,2P\), allowing \(P=2\). Therefore
\[
       3k-u\le-3,\quad 2k+3\le j,\quad u\le3j/2,\quad
                     P<S\le P+j/2.                            \tag{2}
\]
On a bare circuit the same formulas hold with \(k=0\).

For any raw body let K bound the activated circuit lowers in its own opening and every opening strictly below it. We claim that **all its actual terminal prices can be joined by steps of size at most K**, where intermediate prices are actual prices. In particular its largest consecutive gap is at most K.

Within a single opening any two simple logical terminal routes can be connected by replacing portions one at a time, with the two differing arcs forming a simple circuit. Follow a desired route to the first divergence from the current route, then to its next hit on the unused suffix of the current route, and replace the intervening portion of the current route. The common prefix strictly increases and every route stays simple. This includes the alternative branches at a dipole. At activated lower choices each price change has magnitude at most K by the circuit bound.

For a fixed logical route its price set is an independent sum of the proper raw terms and the units. By induction each of these raw menus has gaps at most K. Therefore its whole price set connects to the activated lower by the same step bound, varying one term at a time. The leaf case has only the logical route changes. This proves the claim without any bound on the number of levels or on the cost of an arbitrary logical path. The same sum rule gives the slot assertion once a global K is established.

Two further facts will be used. First, in the indicated body there is a terminal price at most \(K/2\). Take two internally disjoint logical terminal routes whose union is a simple circuit, possible by 2-connectivity, or use the two branches. Their activated lowers sum to at most K. Second, any independent subfamily of these raw menus can be added **in full** to an interval of width at least K. Their sum has gaps at most K, so the union of all translates includes the entire interval from the old minimum plus summed minima through the old maximum plus summed maxima.

## 2. The deepest high circuit

Put \(X=M/\gamma\). Suppose some activated circuit has preceding power larger than \(256X\). Choose an opening as **deep as possible** with such a circuit. In this opening let D be the largest preceding power, and fix a circuit with that value. Every circuit in any strict descendant has preceding power at most \(D/2\), since the possible powers are dyadic and the descendants did not qualify. Thus by (2) and Section 1 the raw terms on any route or circuit in this opening have gaps at most
\[
                                 K=D/2+M/2.                     \tag{3}
\]
The same holds for deeper terms. Each such term has a true price at most \(K/2\).

Here is the absorption account for an arbitrary independent list of k such raw terms, \(u\le k+j\) fixed units, and an exterior interval \(I=[L,U]\) of deficit \(t=2L-U\). Require that **every combined choice** is a genuine simple cycle price. The same calculation works with the singleton zero as I when the list itself is a circuit. For a subfamily T of the terms, if
\[
                         U-L+\sum_{i\notin T}(l_i+3)\ge K,
\]
activate the complement and add T in full. The resulting interval has negative excess by dyadic exclusion. By (1),
\[
             \gamma\sum_{i\in T}p_i+|T|+3(k-|T|)-u-t<0,
             \qquad \gamma\sum_{i\in T}p_i<t+j.                 \tag{4}
\]
This is a single physical list with independent choices, not an addition of prices from different logical paths.

Apply this to the chosen circuit with \(I=\{0\}\). If \(\sum_{i\in T}l_i\le D/2-2M\), the complementary width is at least
\[
                    S-u-\sum_{i\in T}l_i>D/2+M/2
\]
by (2). Thus each term with \(l_i\le D/2-2M\) has \(p_i\le X\), and **all** such terms have total maximum at most X. Otherwise take a first partial sum exceeding X. It is at most \(2X\le D/2-2M\), so (4) contradicts that sum.

There must be at least one remaining term since \(S>D\). There are at most two since \(S\le D+M/2\). We treat these alternatives separately.

## 3. A single dominant occurrence

Write \(l\) for its lower. We have
\[
                     D-\tfrac32M-X<l\le D+M/2.
\]
Thus \(l+3>K\). Take **any** logical circuit of this opening through its slot. Use this occurrence as the sole reserve in (4). Every other raw term on that circuit, including any companions on the same slot, has total maximum at most X over the whole list. The fixed units cost at most \(3M/2\).

In the physical body of the opening remove the dominant raw occurrence, keeping its two poles but deleting its open interior and all its edges, including a direct pole edge if present. This leaves a connected graph between the poles. Indeed both ends have an exterior path by a logical circuit through the slot, and any remaining portion reaches at least one end by the original connectivity. Each simple pole return in this graph closes independently with the removed body and uses a logical circuit through the indicated slot. To see the latter, follow the two flanks in the series containing the removed body. They have no other exits before their respective slot ends. All remaining slots on the return are traversed through their actual two anchors. This is the physical slot projection, including zero-cost joins and the dipole case.

Every such return price r is at most \(3M/2+X\). Hence \(l+r<2D\) while \(2l+3+r>D\). Since the interval misses D and \(2D\), every return satisfies
\[
                    D-l+1\le r\le 2(D-l)-4 .
\]
Writing \(d',p'\) for the extrema of the return graph, this gives \(p'\le2d'-6\). Its [terminal deficit](site_deficit.md) is at most four. Only the two removed-body poles could have lost an incidence, contributing at most one each as possibly leaf terminals, and at most the original two bivalents are additional losses. Thus \(p'\ge2d'-5\), impossible. This is a strict comparison on the actual residual subgraph.

## 4. The half-scale pair

Take one of the two remaining occurrences Y. Its lower is greater than \(D/2-2M\) and at most \(D/2+5M/2\) by the presence of the other one. Activate all other terms and include all units of the circuit. This gives an exterior interval \([L,U]\) for Y, where
\[
    D/2-5M/2\le L\le D/2+5M/2,\qquad 0<t=2L-U\le M .
\]
Indeed \(L=S-l_Y\) and \(t=u-3(k-1)\), with \(k\ge2\). Put
\[
                     r=D-U-1\le6M,\qquad
                     s=D-L+1>D/2-5M/2 .
\]
Every true price of Y is either at most r or at least s, since any other price would realize D. Both classes occur. The activated lower of Y is in the upper class by \(S>D\). The price at most \(K/2\) in Section 1 is below s, so it must lie in the lower class.

### A deepest mixed occurrence

Inside Y choose a deepest raw occurrence Z, allowing Y itself, admitting a fixed nonnegative flank price F for which
\[
                     F+L(Z)\subseteq L(Y)
\]
meets both classes. Here \(L(Z)\) denotes a full raw menu, separate from the scalar L. Take only actual nested through substitutions, so every price from Z combines with the same flank choices inside Y. This family is nonempty and finite. We have \(F\le r\).

On a single logical terminal route in Z, all resulting prices after the shift F belong to just one class. Otherwise raise one raw price at a time from the joint minimum to the joint maximum along that route. At a first transition to the upper class the changing raw occurrence alone would be a deeper mixed one with the other costs fixed. Consequently there are logical routes of each class. Choose two of opposite classes differing by a single simple circuit, by the same elementary path changes as in Section 1. The low route has at most r steps by positivity, so the high route has
\[
                               j\le r+M\le7M                     \tag{5}
\]
steps, regardless of the total order of its opened atom.

### The high route must descend again

Write \(k',u'\) for its raw and unit counts. Its exterior interval is now \([L+F,U+F]\), of deficit \(t+F\le7M\) and width at least \(D/2-7M/2\). Activating all its terms gives
\[
        3k'-u'<t+F,\qquad 2k'\le14M,\qquad u'\le14M .
\]
As even the activated price is high,
\[
                          \sum l_i\ge s-F-u'>D/2-23M .         \tag{6}
\]

Every subfamily whose l sum is at most \(D/4\) has total maximum at most \(14X\). Indeed the remaining activated widths total at least \(D/4-23M>4M\), enough with the exterior to apply (3),(4). As before, every term of lower at most \(D/4\) has maximum at most \(14X\). If together they exceeded \(14X\), a first partial sum exceeding the bound would be at most \(28X<D/4\), impossible. Thus (6) needs a larger term. Two larger terms are impossible since either one could be used as a reserve for the other in (4).

Replace the sole larger term by one of its actual prices at most \(K/2\), using Section 1 in that term's opening. Keep all other terms at their activated choices. The resultant shifted price is at most
\[
                   6M+14M+14X+D/4+M/4 <D/2-5M/2<s .
\]
It is therefore low on this very same high route, a contradiction. This eliminates the pair case. The argument uses no assertion that a given through path persists at the chosen cost after crossing to another logical route.

## 5. Consequences and scope

All preceding powers are at most \(256M/\gamma\), so (2) proves the claimed bound on circuit lowers. Section 1 gives the absolute gaps, and every proper raw occurrence is on a circuit of its parent. Such a circuit contains at least six units by (2), paying even the extra three in the raw width. One can thus use any of the chosen proper intervals in the bound. These estimates are independent of order or depth inside the derivation and do not assume that N is infinite.

The input (W) here is on proper raw bodies only. A large gap at the root can still be a large fraction of a much smaller price. In particular this does not yield (W) at the root, and it is not an unrestricted bound on M. [Finite checks](check_linear_activation.py) and [receipt](check_linear_activation.txt) exercise the route changes, rounding and two threshold calculations. The structural and comparison arguments remain written proofs.

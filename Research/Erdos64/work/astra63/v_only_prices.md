# Quasipolynomial physical prices from the one-unit raw excess

29 December 2026 UTC. This argument uses the maximizing expansion and genuine two-track caps, with the four-position test on the opposing menus. It does not assume the two-lead singleton property, a relative gap bound or an output condition at the root.

## Statement

Let \(Y\) be a genuine ordinary body below the one-defect minimum \(N\) of [terminal comparison](terminal_comparison.md), using the [physical derivation](general_pole_geometry.md#physical-bodies-and-decomposition). Suppose the raw through set of every **strict descendant** contains
\[
                           [l,2l+1],\qquad l\ge1.                   \tag{V}
\]
All paths and cycles have physical unit-edge prices. Write \(M\ge3\) for a bound on the maximum opened logical circumference over this derivation. There is an absolute \(C\) such that
\[
               \log_2(2+p)\le C\log_2^2(2M)                       \tag{1}
\]
for the true maximum of every actual slot, the true raw maximum at every occurrence including \(Y\), and the length of every simple physical path in \(Y\). The hypotheses on strict descendants are weaker than those needed to license (V) on arbitrary fresh comparisons. Only actual strict descendants need the raw test here.

Indeed, in a slot with \(q\ge1\) children the indicated intervals and at most \(q+1\) unit joins give excess at least \(-1\), where excess is upper minus twice lower. Thus a nonbare slot offers \([a,2a-1]\). A direct edge also has excess \(-1\). A parallel node is impossible since its two alternatives would give an actual cycle interval of excess at least \(-2\) starting at least at three. Every such interval contains a dyadic. The openings are therefore rigid. In every opening simple paths have at most \(B=M^2\) logical steps by the [ordinary path bound](exceptional_price_bound.md#a-low-realization-on-every-slot).

## A long descending chain on a heavy maximizing circuit

Take a real logical circuit in any opening and set \(R\) equal to the sum of its true maximum slot prices. At the circuit and recursively at each selected child take a maximizing through realization. Start with a formal root for the circuit itself. A body node uses one maximizing simple logical route, with every ordinary child in each used slot included as a separate child in the tree. If \(m_v\) is the true **raw** maximum, with \(m_{\rm root}=R\), then at each expansion
\[
                m_v=c_v+\sum_{w\text{ child of }v}m_w,\qquad
               0\le c_v\le B+\#\{\text{children of }v\}.
\]
The constants count ordinary edges, including leads and joins, not identifications.

We prove (1) on such \(R\) by contradiction. Take a sequence with \(\log R/\log^2(2M)\to\infty\). Then \(R\) dominates every fixed power of \(B\log R\). For each body on the tree with true minimum \(d_v\), use the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition)
\[
                   m_v-2d_v\ge 1+\gamma(m_v+1)
\]
for an absolute \(0<\gamma\le1\). This is a property of the entire raw menu, independent of which interval is chosen. It uses the [ordinary margin](ordinary_margin.md) and additive inputs, not (V).

Set \(H=\lfloor R/(C_0\log_2(2R))\rfloor\), with \(C_0\) a sufficiently large absolute constant depending on \(\gamma\). Expand every occurrence of maximum above \(H\), stopping with a frontier of smaller bodies. This only uses positive prices and all occurrences decrease in physical order. Let \(I\) be the number expanded including the circuit root, \(f\) the frontier size, \(A\) the sum of the frontier maxima and \(c\) the sum of the fixed terms. Then
\[
              R=c+A,\qquad c\le (B+1)I+f,\qquad f\le A.
\]

By (V) every frontier menu contains a unit step. The [explicit interval loss](route_trim.md#an-explicit-interval-loss) applies to these raw menus at \(H\). Their independent sum has an interval of total endpoint loss at most
\[
                  E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil).
\]
Each term is a true ordinary two-terminal graph below \(N\). The independent additions here are on a single physical circuit, and the signed sumsets used to prove this loss are only for counting. Adding \(c\) gives an actual cycle interval of excess at least
\[
                 f+\gamma A-c-2E(H)\ge\gamma A-(B+1)I-2E(H).
\]
It must be negative. Since \(2E(H)<\gamma R/8\) for large enough \(C_0\), and \(R\le(B+1)I+2A\), we have
\[
                              I\gtrsim R/B .                       \tag{2}
\]
In particular the \(+1\) in the raw margin pays for the extra joins at the boundary of the exposure.

The expanded occurrences at each individual depth have disjoint subtrees and sum of maxima at most \(R\). There are therefore \(O(\log R)\) at each depth. From (2), ignoring the initial circuit-to-body step, some chain of consecutive body-to-child steps has length
\[
                             n\gtrsim R/(B\log R).                 \tag{3}
\]
For \(i=0,\ldots,n-1\) let \(\Delta_i=m_i-m_{i+1}\), indexing the bodies consecutively on this chain. These positive integers sum to at most \(R\).

## A signed cap at every small advance

At step \(i\) denote the artificial marker of the current rigid atom by \(e\) and the slot carrying the continuing child by \(g\). The [nonplain step](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge) supplies two genuine advances
\[
                      u_i,\quad u_i+\epsilon_i,\qquad
               1\le u_i\le\Delta_i,\qquad\epsilon_i\in\{1,2\}.
\]
There is no plain step since we excluded parallel nodes. Indeed a sibling in \(g\) or a compatible nonbare slot gives a unit change by (V). In the remaining case use the two-mark or fixed-pair step of the cited proof, or its third-edge calculation. The marker is used only to describe which routes exist. Because the child is on a maximizing route, *every* advance is at most \(\Delta_i\). Retain a reference realization for \(u_i\), and put \(F_0=0,\ F_{i+1}=F_i+u_i\). Thus \(n\le F_n\le R\).

Call an index small if \(\Delta_i\le T=\lceil4R/n\rceil\). At least \(3n/4\) indices are small. Here \(T=O(B\log R)\). On a small step every slot other than \(g\) jointly traversable with \(g\) on a terminal route has true maximum at most \(T\), by using its maximum and the continuing child's maximum simultaneously. There is at most one other slot \(h\) incompatible with \(g\), by the three-edge-cut criterion in the same proof. More precisely any such \(h\) forms a three-edge cut with \(e,g\). Two different third edges would contradict 3-edge-connectivity by symmetric difference.

Use the [physical cap construction](general_pole_geometry.md#bounded-advance-positions-on-a-clock) at each small step. The two reference tracks run from the marker ends toward the two ends of \(g\), with the serial flanks in \(g\) included on the child side. A connector between the tracks determines a distance sum \(d_i'\) to the two first hits measured from the marker side, \(0\le d_i'\le u_i\). Its price \(x\) gives separately an outer bypass \(x+d_i'\) and an inner closing price \(x+u_i-d_i'\). These are alternative uses of that connector.

* If there is no incompatible nonbare slot, join the two tracks in the atom minus \(e,g\) by a simple path internally missing both. Its price is at most \(BT\), giving a singleton connector interval.
* Otherwise use \(h\) itself and an approach from each of its ends to the first hit of the corresponding track in its shore of the three-edge cut. A singleton shore permits the trivial approach. All steps of the approaches are compatible slots since \(h\) is the only exception. Their total price \(c_i'\) is at most \(2BT\) using the logical path bound on each. The actual slot \(h\) offers \([a,2a-1]\) by (V) on its children, including all actual joins. Hence the connector offers \([a+c_i',2a-1+c_i']\).

In both cases the positive price interval \(I_i=[l_i,v_i]\) of the connector has
\[
                           2l_i-v_i\le 1+2BT.
\]
The arbitrary interior of \(g\) never has to be disjoint from itself. At a selected step a path uses only the indicated flanks or the actual continuing child, as in the cap construction.

For any two small indices \(i<j\), put \(z_i=F_i+d_i'\), and similarly \(z_j\). Every price
\[
        x_i+x_j+z_j-z_i+
                 \sum_{i<k<j}\theta_k\epsilon_k,\qquad
             x_i\in I_i,\quad x_j\in I_j,\quad \theta_k\in\{0,1\},       \tag{4}
\]
is the length of a simple physical cycle. Use the inner closure at \(i\), a through traversal at each intervening step and the outer bypass at \(j\). At the boundary between levels the two distinct contacts of a child and its private open interior give simultaneous substitution in either orientation. In particular changing an intervening route or reversing the orientation of a later traversal does not require another use of any flank. Formula (4) is the nested closing identity of [the finite clock](exceptional_price_bound.md#an-explicit-height-bound).

## Most of the small steps have cheap connectors

The integer positions \(z_i\) lie in \([F_i,F_{i+1}]\), so are nondecreasing with multiplicity at most two. Split ties into two lists. Take
\[
                   t=(2+2BT+\lceil\log_2 R\rceil)^2,\qquad Z=t^2 .
\]
For each list, partition \([0,R]\) into windows of \(Z\) consecutive positions. On one such window at most \(5t+\lceil Z/t\rceil\) positions can have \(l_i\ge4Z\). Indeed use the [four-position inequality](signed_arm_access.md#four-positions-in-a-window) with the signed bound \(t\). Its proof needs only the four pair intervals obtained by setting the interior switches in (4) to zero. They are genuine cycle prices here, with no exterior label or projection needed.

Thus there are \(O(R/t+t)=o(n)\) such positions, since \(R/n\le T/4=o(t)\) and \(t\) is bounded by a fixed polynomial in \(B\log R\). Keep \(\Omega(n)\) small steps with \(l_i<4Z\), all having the same parity of \(l_i+z_i\).

### Centering a one-sided interval of actual prices

For two retained indices \(i<j\), let \(k=j-i-1\), counting **all** intervening steps. With both connectors at their chosen lower prices the base in (4) is even. Every even integer from 0 to \(k\) is available as a switch sum by pairing the ones and using the twos singly. Thus all even integers within \(k/2\) of
\[
                      c_{ij}=l_i+l_j+z_j-z_i+k/2
\]
are attained. Place the retained marks on the increasing axis
\[
                               y_i=F_i+i/2 .
\]
Then
\[
         |c_{ij}-(y_j-y_i)|\le8Z+T+1 .
\]
The number of intervening steps between positions dominates the number between the retained marks. In particular at retained rank difference \(q\ge4\), one has \(k/2\ge q/8\).

Apply [the metric estimate](GeodesicContacts.md#a-metric-estimate) with identically zero other coordinate, error parameter \(8Z+T+4\), and dyadic containing length between \(2R\) and \(4R\). The \(y_i\)'s are separated by at least one and less than \(2R\). The estimate uses precisely the displayed center error and the radius available on each pair's own cycle. It gives
\[
 \log R
    =O\left(\log(2Z+T)+\log^2(2R/n)\right)
    =O\left(\log^2(2B\log R)\right).
\]
Absorb \(O(\log^2\log R)=o(\log R)\) to obtain \(\log R=O(\log^2(2M))\), contrary to the choice of sequence.

## Full physical prices and scope

Every slot lies on a real circuit in its opening. Its true maximum is bounded by the maximizing price of that circuit. Every raw terminal path projects to a route on at most \(B\) logical edges, and a 2-connected ordinary body of terminal maximum \(p\) has maximum simple physical path length at most \(4p^2\), as in [the physical path bound](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). This proves (1) for all claimed prices.

This is a written consequence using the cited margin and additive inputs. Its constant is not evaluated. In particular it supplies \(O(\log^2(2M))\) potential power exponents instead of a linear logarithmic count. At the circuit-trimming step the price-shell count would accordingly allow \(O(\log^4(2M))\) exceptional terms. Every omitted nonbare slot still supplies excess at least \(-1\), the same lower bound as a bare edge, which is sufficient for [that interval charge](route_trim.md#price-sums-charged-to-an-actual-interval-test). Other uses of a two-lead interval of excess \(+1\) need separate checks and are not implied by this bound.

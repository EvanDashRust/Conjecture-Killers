# Seven starts force a five-eighths terminal tail

1 January 2027 UTC. The [arbitrary-grid proof](radial_grid_tail.md) gives a stronger coefficient. This seven-start version improves the leading coefficient at small W in [the all-gap estimate](radial_central.md). It uses the same finite comparison inputs and four elementary two-ear comparisons followed by a final forbidden reversal. The starts are on one physical longest terminal path. A chord or an ear at each start suffices. We do not require all seven chosen ears to be traversable together.

## 1. Statement

Take the same hypotheses and notation as in [the central estimate](radial_central.md#1-result). In particular the order is strictly below the one-defect test, all sites except the two terminals have degree at least three with at most one additional bivalent, and the terminal completion is 2-connected. Let \(a<b\) be consecutive attained simple terminal path lengths, P the true maximum, \(W=P-b\), \(H=P-a\). Then
\[
                  \boxed{\displaystyle
                      H<3P/8+128(W+1).}                         \tag{1}
\]
In particular a second-highest distinct terminal price a must exceed \(5P/8-128\). Equivalently (1) gives \(P<(8/5)a+(1024/5)(W+1)\) for every gap. At smaller prices use also \(P\le 2a+3W+2e\) and at \(W=0\) the earlier \(P\le 2a+e\). The bounds do not cap P without a condition on a or W.

## 2. The contacts

Suppose (1) fails. Put
\[
             U=P/8,\qquad E=W+1,\qquad D=32E,\qquad H\ge3U+4D .
\]
The earlier bound \(P\le 2a+3W+2e\) gives \(H\le P/2+3W/2+e\), so \(U>3D\) and \(H>2W\).

Take the longest path Q with coordinates \(0,\ldots,P\). A crossing ear includes a possible chord and has saving at least H. By [the individual-contact estimate](radial_central.md#7-individual-contacts-along-the-entire-longest-path), at most \(9E\) Q sites have no crossing ear, since \(H-W>3P/8\). Any one open component off Q has at most \(\lfloor W/2\rfloor+2\le2E\) contacts in any window of length D. Indeed the contacts of that component there have extreme separation smaller than H, so every clean passage between these extremes saves at most W. Use [the monotone offset bound](central_gap.md#3-only-linearly-many-contacts-in-each-noncrossing-component) on this list.

In each of the seven intervals \([iU,iU+D]\), \(1\le i\le7\), choose an integer start and one crossing ear. Choose greedily, avoiding all components already represented and avoiding the other endpoint of any already chosen chord. At most \(9E+12E+6<D\) positions are lost in any window. Thus open interiors are disjoint, and all starts are distinct. Far ends may coincide. Every reversal below verifies the required strict order separately.

## 3. The transfer across one pair

A right-going ear starts at position x from the left and ends at position \(P-u\), with length r. A left-going ear starts at position y measured from the **right** and ends at position v measured from the left, with length s. Write
\[
                       A_x=u+r,\qquad B_y=v+s .
\]
The crossing condition gives
\[
                0<A_x\le P-H-x,\qquad
                0<B_y\le P-H-y .                               \tag{2}
\]
If \(x+y<P,\ A_x<y,\ B_y<x\), their four sites are strictly ordered
\[
                        v<x<P-y<P-u .
\]
Use Q to v, take the left-going ear in reverse to \(P-y\), use Q backwards to x, then the right-going ear to \(P-u\) and Q to its end. This genuine simple terminal path has saving
\[
                       x+y-A_x-B_y .                           \tag{3}
\]
Thus whenever both inequalities \(A_x\le y-D\) and \(B_y\le x-D\) hold and \(x+y<P\), the saving is at least \(2D>W\). Consequently it is at least H. We get
\[
                       A_x+B_y\le x+y-H .                       \tag{4}
\]

## 4. The seven starts

Orient Q so the middle selected ear goes to the right. If the orientation was reversed, the selected positions still differ from their respective prescribed multiples of U by at most D. Denote by \(x_j\) the distance of the selected start near \(jU\) from the left and by \(y_j\) the analogous distance from the right. Use \(x_4\) for the middle one. Every indicated start with \(j\le3\) is closer than H to its named end, so its crossing ear goes **away** from that end. In particular the \(x_j\) ears go right and the \(y_j\) ears go left. The initial bounds (2) are
\[
                    A_{x_j}, B_{y_j}\le(5-j)U-3D
\]
where defined. Every pair below has sum of the start coordinates at most \(5U+2D<P\).

* Use the pairs \((x_2,y_3),(x_3,y_2),(x_4,y_1)\). In each, the two indices sum to five. Each initial bound is at least \(2D\) below the opposite start distance, so (4) applies. Each sum of the two costs is at most \(5U+2D-H\le2U-2D\). In particular
\[
                     A_{x_2},B_{y_2},B_{y_1}\le2U-2D.
\]
* Now use \((x_2,y_2)\). Both new bounds are at least D below the opposite start coordinate, so (4) gives
\[
                       A_{x_2}+B_{y_2}\le4U+2D-H\le U-2D .
\]
* Finally use \((x_2,y_1)\). We have \(A_{x_2}\le U-2D\le y_1-D\) and \(B_{y_1}\le2U-2D\le x_2-D\). The saving (3) exceeds W but is at most \(3U+2D<H\), a contradiction.

Each use is a separate physical path. The numerical bounds transfer because the same actual selected ears, with the same endpoints and lengths, are used whenever their costs reappear. This argument does not charge different return components to a common synthetic terminal.

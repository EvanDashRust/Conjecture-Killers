# Restarting the geodesic test inside a large first return

2 January 2027 UTC. This is a finite geometric step at a vertex of the [bounded-price branching argument](cheap_branches.md). Large ears can have their beginnings or ends very close to the base. We use a middle section of the **shortest** ear past the requested threshold. No forbidden prices, degree hypothesis or rank estimate are needed here.

## 1. A protected geodesic inside the ear

Let B be a specified base subgraph of a simple graph X, and let \(x\in B\). Take a B ear E of minimum length l among ears starting at x, with a different other end on B and of price at least t, where \(l\ge1000t,\ t\ge1\). Interior sites are off B. Assume l large enough for the integer intervals below. Use coordinates \(0,\ldots,l\) from x.

Every point w of E at coordinate \(j\in[l/8,l/6]\) has
\[
                  \operatorname{dist}_X(w,B)\ge l/10 .           \tag{1}
\]
For any X path of length at most \(l/20\) from such w, all visits to E differ in coordinate from j by at most the length spent, and the path cannot hit B.

To see this, first follow a path of length below \(l/10\) from w, stopping on first arrival at B if necessary. A portion between successive E visits whose price is strictly below its coordinate span would shorten E. If its interior is off B, this requires the new price to be below t, so its span exceeds \(l-t\). Before the **first** such portion all displacements have been paid. Thus its near starting tip is still in \((l/40,l/3)\), impossible. In particular the path does not reach either end of E. If it reaches another B site, take the E prefix to its last E visit followed by its remaining tail. This is a simple ear of length at least \(l/40\) and less than \(l/3+l/10\), again impossible. This proves (1) and the displacement assertion.

In particular the whole interval \([\lceil l/8\rceil,\lfloor l/6\rfloor]\) of E is geodesic in X. Modifications confined to a sufficiently short, buffered subinterval in it can use the protections of [the geodesic test](cheap_geodesics.md#4-windows-with-prescribed-geodesic-exteriors). Indeed a visit to E from the modified sites outside that buffered subinterval would require precisely the prohibited short displacement. The old tails of E are not assumed geodesic.

## 2. Keeping the middle portions apart

Here are two possible configurations for different such records \(i=1,2\) with \(l_i\in[M,2M]\). Each has its own base \(B_i\), start \(x_i\), ordinary first neighbor \(w_i\), and threshold t. Put \(I_i\) for the interval used in (1). Allow for large l by assuming \(M\ge1000(h+1)t\), with h a fixed positive integer.

* The bases agree, \(B_1=B_2=B_0\), the starts are distinct, and \(w_1,w_2\) are at distance greater than \(10t\) in \(X-V(B_0)\).
* The bases contain a common earlier \(B_0\). Each \(x_i\) is outside \(B_0\) and has a path \(A_i\) in \(B_i\) back to \(B_0\), of length at most \(2(h+1)t\), stopping at its first hit. In \(X-V(B_0)\) the two paths with their final sites dropped have distance greater than \(10t\).

Then
\[
                     \operatorname{dist}_X(I_1,I_2)>M/50 .     \tag{2}
\]
In particular no ambient shortcut via an earlier high vertex is being treated as two separated routes in this assertion.

Suppose there is a connector of length at most \(M/50\) at two indicated middle points. Take the prefixes of the two ears up to these points. If the prefixes intersect, use a first meeting along one prefix, then the reverse of the other prefix to its start. The resulting simple route from \(x_1\) to \(x_2\) has length at most \(2M/3\). At least one prefix used has length at least t. Otherwise, in the first configuration the route between the two first neighbors is too short off \(B_0\), and in the second so is the route between the starts. In the first configuration the prefixes cannot meet at one of their two starts, since the bases agree.

If the prefixes do not meet, use the connector between them, trimmed to its first visit on the second prefix and last prior visit on the first. Its whole path misses both bases by (1). Both prefix portions used now cost at least t by the displacement test at the two middle points. In either case we have a simple route of length less than \(3M/4\), beginning from one start, say \(x_1\), with at least t steps along its own ear. The route avoids \(B_0\) internally.

In the second case of the list, append \(A_2\). Even if this requires erasing loops, the first t steps from \(x_1\) survive since the first t steps avoid \(A_2\) by separation in \(X-V(B_0)\). In the first case there is no appendage. In both cases stop on the first new visit to \(B_1\). The result is a genuine ear starting at \(x_1\), with length at least t but below M, contrary to the minimal choice. This proves (2).

For nodes at one depth of the branching proof with no earlier restarts, the second configuration follows by taking the last common base. Indeed backtrack to this base on the beginnings of the selected ears. The sum is at most ht because every later start is in the first \(t-1\) open positions of its parent. These paths stay within ht of the respective initial neighbors off the common base, which were separated by \(40(h+1)t\) there.

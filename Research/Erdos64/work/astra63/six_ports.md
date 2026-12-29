# Six boundary sites allow a simultaneous change on interlaced ladder windows

29 December 2026 UTC. Written proof. Only the final price charge uses a comparison. The topology allows arbitrary order of the windows on a single simple cycle.

## A local calculation

Two disjoint rails are ordered from left to right. Direct rungs off the original rim join corresponding positions in the same order. At two further contact sites \(e,f\), with \(e\) strictly to the left of \(f\), attach independent exterior half-edges. There is at least one rung strictly to the left of \(e\), at least two strictly between the two positions and at least one strictly to the right of \(f\), all inside the designated strip. The contacts can themselves be ends of unused rungs. Use the six ports
\[
    1=L_e,\quad 2=L_{\rm other},\quad
    3=R_f,\quad 4=R_{\rm other},\quad 5=e,\quad 6=f ,
\]
where the subscripts at left and right refer to the rail of the indicated contact. The following matchings are all realizable by three vertex-disjoint paths with no extra component. Each uses at least one rung.

| Matching | Construction |
| --- | --- |
| \(15,36,24\) | Use the two direct outer portions to the contacts. For \(24\) switch once in the middle if the contacts are on opposite rails, or twice via the vacated part of their common rail otherwise. |
| \(12,34,56\) | Close the two end caps by the outer rungs. Join \(e,f\) in the middle, using one middle rung if necessary. |
| \(12,45,36\) | Close only the left cap. Use the right portion on the rail of \(f\) and reach the other right end from \(e\), switching in the middle if necessary. |
| \(34,15,26\) | Use the reflected construction. |

For every exterior matching of the six ports at least one row shares no pair with it. If the exterior misses all of the second row use that row. If it contains \(12\), the first row works unless \(36\) is present too, when the last row works. Use the reflected argument at \(34\). If \(56\) is present, the first row works unless \(24\) is present too, when the third row works. The union of two perfect matchings on six sites without a common pair is one circuit. Thus in a system already routed in disjoint circuits, a strip meeting more than one circuit can always be changed to merge **all** its incident circuits, retaining a rung.

## The global assertion

On a simple cycle \(C\) take \(p\) ladders, each given by two disjoint proper subpaths (rails) and a matching of direct rungs outside \(E(C)\) ordered as above. All \(2p\) rails are mutually disjoint. An individual ladder can always name one end of its second rail as the left end so long as the rung orders are monotone up to reversal. No relation to the cyclic order between the different rails is imposed.

Call a new link a simple path between distinct \(C\) sites, with no cycle edge, no rung edge and open interior off \(C\). Take a vertex-disjoint family of \(k\) such links, each with one chosen **source** on some rail. For each ladder, all its chosen source positions are mutually separated by at least six rung coordinates and at least six coordinates from its two ends. Rung tips on either rail have the same integer index and intervening positions have strictly increasing coordinates. Other endpoints are unrestricted. A link joining sites of the same ladder must join positions differing by at least five.

Write \(t\) for the maximum number of rungs at one ladder. Assume that every simple cycle contains at most \(A\) of the designated rungs. Then the links returning to their own ladder number at most \(t A\). For links between different ladders or going to the rest of the rim, there are at most \(p\) disjoint simple cycles whose aggregate number of designated rungs is at least
\[
                           \frac{k-t A}{8}-\frac{3p}{2}.             \tag{1}
\]
All these cycles are supported on the rim, the rungs and the given links. A negative lower bound allows an empty family. In particular, if a bound on total length is available for the links separately, it need not be multiplied by \(p\).

**Same ladder.** Choose one returning link per ladder admitting one. If its contacts in order are \(e,f\), follow the original rail to \(e\), take the link and continue from \(f\) on its rail. Join the complementary sides by using one or two intermediate rungs, as needed. This forms two disjoint through tracks using a rung. To obtain a different pairing use instead two opposite caps at separate rungs, omitting the link. Each of these two choices uses a designated rung. At a four-port substitution one of two different internal pairings always keeps a single circuit. There is no change to the untouched rails except possibly to their traversal directions and relative order. Thus one cycle uses at least one rung from each of these ladders. At most \(A\) could be chosen, and each accounts for at most \(t\) links by the source condition.

**Other links.** Activate each ladder independently with probability one half. Keep a link if its source is on an active ladder and its other endpoint is outside the active rails. At least \((k-t A)/4\) links survive for some choice. The other endpoints lie on the passive stretches of the rim between the active rails. There are at most \(2p\) stretches if there are any active ladders. Make a multigraph of the retained links between active ladder identities and passive stretches. Remove at most \(3p\) edges to make all degrees even by toggling the required subset in a spanning forest. Write \(h\) for the number left.

Pair retained contacts consecutively within each active ladder in longitudinal order. Use disjoint smaller strips, one around each pair, with at least one rung on either outer side and two rungs between the contacts. Adjacent strips can be separated by a cut between successive rungs by the assumed spacing. Each such strip has the four options in the table. On each passive stretch cut out the gaps between the first and second retained contacts, third and fourth, and so on. Keep endpoints with their links and the other incident rim edge. Use the unchanged rim outside the strips and gaps. An endpoint of a passive stretch keeps the exterior rim edge if its forward or backward internal gap is cut. These paths close to disjoint circuits. Each circuit is a real simple cycle since the pieces have disjoint open supports, and the links and rim are edge-disjoint.

Minimize the number of circuits over the table choices. If a six-port strip is used by two or three circuits, the exterior of the strip pairs its ports. Replacing the internal pairing by one sharing no pair with the exterior merges all incident circuits. Hence each strip now meets a single cycle. Two successive strips of one active ladder are joined along both intervening rail portions and belong to the same cycle. When \(h>0\), every cycle uses a strip since all added links touch one and a proper part of the old circle alone cannot contain a cycle. Thus at most \(p\) cycles occur, and each of the \(h/2\) strips contributes at least one rung. This proves (1). In general removing the passive gaps can disconnect the wiring, so this proof does not claim that it is one cycle.

## True prices on a disjoint window family

Assume now the actual opening hypotheses of [price trimming](route_trim.md), \(L=\lceil\log_2(2M)\rceil\), and all designated rungs with **true maximum** above \(J\ge2\). Use \(A=C(M/J+L^2)\) in the preceding argument by the circuit estimate. Across the at most \(p\) cycles their total logical length is at most
\[
                          2M+\sum_{\rm links} |E(\text{link})|,
\]
since the rim and the designated rungs each cost at most \(M\) in total. The price test is per circuit, so there are \(O(pL^2)\) exceptional occurrences in all, even without bounded actual prices on the links. Consequently
\[
             k=O\left(t(M/J+L^2)+pL^2+
                                \frac{\sum |E(\text{link})|}{J}\right).       \tag{2}
\]
In particular, if the individual lengths are at most \(o(J)\), the final term is absorbed. The same applies with a sufficiently small constant times \(J\), depending on the margin. The difficult long case is now charged to the actual total length of the chosen link supports, independently of how the windows interlace.

If one link direction ends on another ladder, that ladder is kept passive for the test on the retained subfamily. The argument never counts it as furnishing a second simultaneous turn. All formulas here concern logical edges with their physical menus. The count uses the existence of a maximum price even though that price need not be the one finally selected for any particular cycle test.

The [connected selection](even_word.md) now handles the passive gaps by restricting the initial bank, at the cost of a logarithmic factor on the number of windows. See [the six-port controls](check_even_word.txt).

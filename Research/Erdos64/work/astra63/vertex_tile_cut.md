# A vertex cut cannot remove all long-span crossings

This combines [the circuit tile cut](circuit_tile_cut.md), [one-apex signed growth](one_apex_count.md), [the packet calculation](apex_packet.md) and scaled endpoint selection. It applies at arbitrary logical degree. It pays for deleted **vertices** and no term proportional to their degrees is needed.

Use an actual opening G of the least ordinary weak-singleton failure and a simple logical cycle C of m edges. As throughout, M is the largest opened circumference, and \(L=\lceil\log_2(2M)\rceil\). Put
\[
    \lambda=\log_2 L,\qquad
    X=\lceil2^{\lambda^{9/4}}\rceil,\quad
    U=\lceil2^{\lambda^5}\rceil,\quad
    W=\lceil2^{\lambda^6}\rceil .
\]
Allow \(m\ge M/X^{1/10}\). Let \(1\le D\) be any integer with \(DW\le m\). An ear has distinct tips on C, open interior off C, and no edge of C. Direct chords are allowed. Span means shorter cyclic **logical** distance on C. Suppose Z is any set of vertices of G, possibly on C, with
\[
                              |Z|\le m/(DW).
\]
For all sufficiently large M there are at least \(m/X\) different vertices on C starting ears of span at least D in \(G-Z\). The span is still measured on the original cycle.

As a consequence the maximum number p of **vertex-disjoint** ears of span at least D, including disjoint tips, satisfies
\[
                   p\ \ge\ c\,m/(DWL) \qquad(2DW\le m)          \tag{1}
\]
for some absolute \(c>0\). More generally the same lower bound up to a constant survives a prior deletion of at most \(m/(4DW)\) sites. This includes \(D=\lceil2^{(\log_2 L)^{150}}\rceil\) for large M. The thresholds are not computed here.

## Charge positions before cutting near high sites

Suppose the starting set F of those ears has size below \(m/X\). Add the marker ends to Z, still using \(O(m/(DW))\) total, and keep the old F as an upper set. Work with components E of \(G-(C\cup Z)\), where deleting C means deleting its vertices. Their contacts are their neighboring sites on \(C-Z\). If two contacts are at cyclic distance at least \(2D\), every contact belongs to F. Indeed it is at distance at least D from one of that pair, and the component supplies a proper passage. Call the other components local. All contacts of a local component meeting C lie within distance less than \(2D\) of any chosen one. A chord of \(G-Z\) of span at least D also has both ends in F.

Let A be the sites on \(C-Z\) with a noncycle direction directly to Z or meeting a local component which also meets Z. Let T be the least power of two at least \(D X\). Divide C into consecutive arcs of at most T steps. Keep the arc itself, all short chords between its sites, and each local component meeting that arc but not Z whose contacts all lie in that arc. Keep all its contacts. In a tie at an arc endpoint assign the component to just one arc. All kept off-cycle stars are complete. A charged interior site of a rail arc belongs to A, F or Z, or is within \(2D\) of an end: any omitted local component at a more interior site has all contacts in that arc. Hence [the tile cut](circuit_tile_cut.md#the-cut-inequality) gives
\[
          m\le C_0\{O(|A|+|F|+|Z|+D\lceil m/T\rceil)+TL^2\}.
\]
All terms except \(|A|\) are \(o(m)\), so \(|A|=\Omega(m)\). This is a charge at sites of C. Incidences from components to a high vertex have not been bounded separately.

## Independent arms of bounded signed cost

Clip C at the \(O(L^2)\) exceptional edges of [price trimming](route_trim.md) and at sites of Z. The remaining chosen-low bill is \(O(m)\) since the cycle itself has length m. Exclude from A the positions within \(30T\) steps of any break, costing \(O(T(L^2+|Z|))=o(m)\). Greedily choose \(n=\Omega(m/T)\) stations separated on C by at least \(20T\) steps.

A direct direction to Z supplies one unit or weak interval. Otherwise at each chosen station take one of its local components E meeting Z, with its contacts and all actual slot realizations of the edges at E. Include its incidences to Z, merging their label ends at one fresh apex. These groups are private off Z since their contact sets lie in disjoint \(2D\)-neighborhoods. Apply the [complete fold test](common_label_chambers.md#private-chambers-and-complete-physical-folds). This costs at most \(O(|Z|L)=o(m/T)\) failed stations. The same physical order argument holds here, as the large remaining part of C is omitted. A sole contact gives a weak arm. With two or more contacts let p be the longest physical passage between two contacts missing all the others internally in the nonapex graph of the fold.

For every such group realize p and replace the intervening short arc of C by this passage. All those arcs fit in their respective \(2D\)-neighborhoods, leaving the other parts of C unchanged. These replacements are simultaneous. Every passage uses whole slots since an open part leading to the deleted apex cannot be traversed. The new simple logical circuit has length at most M. Its [price trim](route_trim.md) implies
\[
                        \sum p=O(M)
\]
after omitting at most \(O(L^2)\) affected groups. Hence \(p\le TX\) outside \(O(M/(TX))=o(m/T)\) additional groups. The second [return-core arm calculation](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) gives a true interval at the specified station of signed cost at most \(2p+1\), with an actual final label which may vary by price. It has no other contact with C before its end.

## Independent nonapex passages after the stations

Orient C. For each remaining station put a tile of T edges starting \(3T\) steps after the station. Keep its arc. Include every local component, including those touching Z, whose nonempty set of contacts is confined to that arc. Include all edges at these components, all short chords of the arc, and all incidences from arc sites to Z. Restore the full slots and merge the label ends at one new apex. If no such incidence occurs use an isolated apex. Different tiles are private off Z and avoid all the reserved station arms off Z. In particular an E used by a station has all its contacts near that station and cannot be attached at a tile site. The restoration omits nearly all C sites and has order below the least ordinary failure. The \(O(|Z|L)\) failed-fold payment is therefore valid once more, including failures at prices outside the weak intervals.

In the successful comparisons the number of possible degree exceptions in the nonapex graph measured **before** deleting the apex is at most
\[
                        d_i\le 4D+4+|F\cap I_i|,
\]
where the endpoints of the tile \(I_i\) are included. Indeed a local component omitted at the arc must reach beyond one of its ends. Any other missing incidence away from this boundary belongs to F. An included Z direction retains its actual slot and contributes its entire old incidence at the base. This counts degree losses once at each retained physical site. Internal stars of all slots are full. Thus \(\sum_i d_i=O(m/X)\), and outside \(o(m/T)\) tiles we have \(d_i\le T/\sqrt X\).

Let \(R_i\) be the complete nonapex menu between the tile ends, with maximum \(p_i\ge T\). Once more these are genuine passages in the original graph. Taking their maxima simultaneously on C and trimming the resulting logical circuit shows \(p_i\le TX\) except at \(o(m/T)\) tiles. The reserved tiles remain private even though a path in a tile may revisit arc sites in a new order.

The [one-apex count](one_apex_count.md) at \(L'=1000L\) gives \(|3R_i-R_i|\ge p_i/\Phi(p_i)-d_i\), with \(\Phi(p_i)=2^{O((\log L)^2)}\le X^{1/10}\) eventually. Its path bound holds by the physical subgraph estimate in [the chamber proof](common_label_chambers.md#private-chambers-and-complete-physical-folds). The [difference rule](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) also gives difference gcd one or two. In particular
\[
        T\le p_i\le TX,\qquad |3R_i-R_i|\ge p_i/(2X^{1/10}).
\]
Discard the exceptional stations together with their tiles. There remain \(\Omega(m/T)\) stations, each with its own contact arm of signed cost at most \(3TX\) and a separate tile.

## Bounding the arm lows on the separated stations

We need a scale-sensitive count because the physical length of one terminal arm could be much larger than T. On the clipped C stretches use actual chosen low coordinates. Stations are separated there by at least T. Put \(Z_0=TX^6,\ t=TX^2\). Divide each stretch into windows of \(Z_0\) integer positions and each window into bins of t positions, permitting short last pieces. There are \(O(m/Z_0+|Z|+L^2)\) windows. Consider those stations whose arm low is at least \(4Z_0\).

If in one window there are two bins at least five indices apart each containing two such stations, the [four-position argument](signed_arm_access.md#four-positions-in-a-window) applies. The interval of each arm has signed cost at most t. Any pair test holds on the original C portion with the two selected accesses. It forces either an old dyadic or a true opening between distinct labels. There are at most \(O(|Z|L)\) such windows by disjointness, each costing \(O(Z_0/T)=O(X^6)\) stations.

In every other window at most five bins have more than one expensive station. Thus the number there is \(O(t/T+Z_0/t)=O(X^4)\), using the spacing rather than counting every site in a rich bin. Together the discarded count is
\[
              O\bigl(X^4(m/Z_0+|Z|+L^2)+X^6 |Z|L\bigr)
                              =o(m/T).
\]
In all bounds use \(T<2DX,\ m\ge DW\) and \(W\gg X^a U L^a\) for each fixed a. An arm at any retained endpoint can now be used at a specific actual price at most \(4TX^6\).

## Step width on the logical scale T

Use disjoint groups of U consecutive surviving stations in each intact stretch. Incomplete groups lose \(O(U(|Z|+L^2))=o(m/T)\) stations. Discard groups with chosen original rail bill between the extreme stations greater than \(UTX\), a loss of at most \(O(m/(TX))\) groups. We have \(\Omega(m/(TU))\) disjoint groups.

In one group divide the gaps between consecutive stations into complete runs of X gaps. In each gap the earlier station's tile lies entirely before the next station. Some dyadic class \([Y,2Y)\) of tile maxima in a run occurs at least \(X/O(\log X)\) times, with \(T/2\le Y\le TX\). The [integer packet calculation](apex_packet.md#an-integer-packet) needs at most \(O(X^{1/10}\log^2(2Y))\) such menus for a progression of step one or two of width at least \(100Y\). This is available since \(\log Y=O(L)\). It suffices to use a fixed multiple of \(X^{1/10}\) for its loss parameter. Keep a subprogression of step two and width \(2T\), and fix all other tiles at their original rail choices. This gives genuine total prices from the first station of a run to its last, continuing right up to the next run, with **every even increment** between zero and \(2T\).

The total of the run baselines is at most \(2UTX\), by adding the old rail bill and the upper bounds on the tested tile prices. The baselines are each greater than T, because at least \(19T\) original logical steps per gap remain outside the tile. Write \(F_i\) for the successive cumulative baselines and \(a_i\) for the chosen arm prices at these boundaries. These are actual integers in physical edges. Keep the larger parity class of \(F_i+a_i\). Any two retained endpoints i,j with \(i<j\) permit all even prices in
\[
           [F_j-F_i+a_i+a_j,\ F_j-F_i+a_i+a_j+2T(j-i)] .        \tag{2}
\]
The choices on a run are made on its whole actual passage. Intermediate arms are not used.

To apply [Vivian 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md), use integer coordinates \(\lfloor F_i/T\rfloor\). They are distinct, with least dyadic coordinate bound \(N_0=O(UX)\) and at least order \(U/X\) retained positions. Hence the density reciprocal is \(O(X^2)\). In that calculation take \(Q=4X^6+2\), covering both the scaled arm and a rounding allowance. The number of refinement levels is at least order \((\log U)/\log X\), dominating \(O(\log X)\) since \((\log X)^2=o(\log U)\). Therefore the occupied pair in its proof exists. For its dyadic half-length P and parameter \(\epsilon\) we have
\[
 (1-\epsilon)P\le\lfloor F_j/T\rfloor-\lfloor F_i/T\rfloor
            \le(1-\epsilon/2)P,\quad j-i\ge\epsilon P,\quad
                       \epsilon P\ge4Q .
\]

The actual scaled difference differs by less than one from the integer-coordinate difference. The scaled low of (2) is thus at most \((1-\epsilon/2)P+1+8X^6\le P\). The scaled upper is at least \((1-\epsilon)P-1+2\epsilon P\ge P\). Because T was chosen dyadic, \(TP\) is an even dyadic in the **actual** interval (2). If the two final labels agree it is a genuine cycle, otherwise it is a power opening. The disjoint groups force \(\Omega(m/(TU))\) such openings while the projection budget is \(O(|Z|L)=o(m/(TU))\). This proves the claimed starting-site estimate.

## From the cut to disjoint crossings

Suppose \(2DW\le m\) and a set of at most \(m/(4DW)\) sites is already deleted. Let p count a maximum vertex-disjoint family of the indicated surviving ears of span at least D. Partition the original rim into consecutive bins of D sites each, shortening at most the last. Choose source bins independently with probability one half. Allow destinations at sites of cyclic distance at least D from **all** chosen bins. A prescribed pair of surviving sites at distance at least \(2D\) is tested with probability bounded below by an absolute constant. Indeed its start bin can be chosen while omitting all bins within distance below D of the other end, at most five bins, excluding that start bin.

Take \(O(L)\) such assignments covering every prescribed far pair by the union bound. For each use vertex Menger with terminal deletions, directing edges out of the starts and into the destinations, suppressing C edges and internal C visits. This gives a cut of at most p sites, since all such paths are ears of span at least D. With the old deletion the union kills all ears of span at least \(2D\). The opening estimate at \(2D\) requires more than \(m/(2DW)\) deleted sites in all, giving (1).

This is a written asymptotic result using the named growth and arithmetic inputs. The lower bound in (1) loses the factor D as well as the subpolynomial factor W. It is not an inverse-logarithmic crossing count at all scales.

## Checks

Run `python -B check_vertex_tile_cut.py`. The [control](check_vertex_tile_cut.py) and [receipt](check_vertex_tile_cut.txt) test the signed rounding at dyadic scale T, the color-cut geometry, and the nearby incidence charges of [the many-label extension](many_apex_count.md). The small support fixtures and numeric comparisons do not certify the asymptotic deductions.

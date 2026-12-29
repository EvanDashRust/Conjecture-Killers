# Power openings along a rim after a small cut

Use an actual opening G of the least ordinary weak-singleton failure, and a longest simple logical cycle C of length \(M\), the maximum over the derivation. This note and [the three-scale application](three_scale_cut.md) take
\[
  L=\lceil\log_2(2M)\rceil,\quad \lambda=\log_2 L,\quad
  X=\lceil2^{\lambda^{5/2}}\rceil,\quad
  U=\lceil2^{\lambda^6}\rceil,\quad W=\lceil2^{\lambda^8}\rceil.
\]
In particular \(X\) dominates every fixed power of \(2^{O(\lambda^2)}\), \( (\log X)^2=o(\log U)\), and \(W\gg U^a X^a\) for every fixed a. The comparison is asymptotic, with no threshold asserted.

Let \(1\le d\le M/W\). A set H including the two marker ends has size \(O(M/W)\). In \(G-H\) suppose every ear of C has span less than d. Ears have different surviving C contacts, open interiors outside C, and no C edge. Span is shorter cyclic **logical** distance on the original C. Let \(Z\subseteq H\) with \(|Z|=O(M/(dW))\).

A site of \(C-H\) offers an access if there is a true interval of arm prices of signed cost at most \(10d\), each price realized from that site to a site of Z. A singleton interval is allowed. The actual label may vary with the price. Require one common support of either form

* a noncycle slot from the start to Z, or
* one connected component E of \(G-(C\cup H)\), with the starting and label incidences and all their slots.

Every passage has no C or H site internally. No disjointness among the offers at different sites is assumed at the outset.

**Claim.** The number of distinct sites offering an access is \(o(M)\).

The additional cut H need not be small on the \(M/d\) scale. Only the final labels Z have that requirement.

## Separating the starts

Assume a positive fraction of M sites have offers. Fix a direction around C. Contacts of any one component of \(G-(C\cup H)\) on \(C-H\) have pairwise distance less than d, since any two can be joined through the component. Let \(T\) be the least dyadic at least \(dX\). Clip C at \(O(L^2)\) exceptional edges from [price trimming](route_trim.md) and the sites of Z, opening once more at an arbitrary edge if needed. Fix the chosen lower prices on the remaining stretches, of total \(O(M)\). Drop offers in a \(30T\)-neighborhood of these breaks, losing \(O(T(|Z|+L^2))=o(M)\). Greedy selection gives \(\Omega(M/T)\) stations spaced at least \(20T\) original steps apart. Their chosen supports are private outside Z by the contact observation.

After each station put a tile of T consecutive edges starting \(3T\) original steps later. These arcs are separate from one another, from every chosen start and from every other contact of the components used for the arms. The latter statement uses the contact observation only on \(C-H\). In particular none of the stations' open supports can belong to a component assigned to a tile below.

## The actual subgraphs

For each tile retain its rail arc. With H removed, include every off-C component having a nonempty set of surviving C contacts all in this arc, with all its actual incidences to those contacts. Include the chords between surviving arc sites. Retain also the full slots of incidences to H from these included components and from the arc sites outside H, using each slot only once. Do not add any further incidence **from** a rail site in H. Edges of the original rim between different tiles and intervening gaps are not added in this step.

In this instruction an additional incidence to H includes all its slot-interior sites, with the final physical edges to that H label counted as missing incidences. Keep those edges as ordinary edges if appropriate when that site belongs to the tile itself. For the original rail arc always keep the full slots on its edges, including the endpoints in H. Thus if a label occurs on the arc, its own rail vertex is a true site of the tile, declared exceptional. If the label is elsewhere, it occurs only as an external label. No copies of a label are used as extra internal sites.

The resulting physical subgraphs \(U_i\), omitting all exterior labels, are vertex-disjoint. The subgraphs may have incidence to a common H site by missing edges. No slot has been used from two different tiles. Indeed an extra slot to H starts at a retained off-C site or at an ordinary non-H arc site, and is outside the other arcs. These choices also avoid every chosen arm except possibly at its final label in Z, which is outside all the tiles. A chosen arm ends at Z and has no H site internally, so it cannot use an extra slot directed out of a tile towards H.

Use the two ends of a tile as roots. Its exceptional sites can be taken among
\[
   \{\text{sites within d arc steps of the ends}\}
                \ \cup\ (H\cap\text{arc}),
       \qquad \sum_i d_i=O(M/X).
\]
Indeed every other retained site has its full physical star counting the missing H incidences. At a non-H interior rail vertex farther than d from the ends, any neighboring surviving chord end or contact of an incident off-C component must be on the same arc. Entire stars at the interiors of all restored slots are retained. The estimate on the sum follows from \(T\ge dX\) and the bound on \(|H|\).

Let \(R_i\) be the full nonlabel through menu between the tile ends, that is, the actual menu in \(U_i\). Its maximum \(p_i\ge T\) is realized on the original host. A slot missing its external end cannot be traversed from its only remaining entrance, since the route is simple. Thus every through route projects to a genuine simple logical path, possibly visiting its own arc sites in a different order. Choosing all tile maxima together and retaining the rest of C gives one simple logical cycle. Its [price trim](route_trim.md) yields \(p_i\le TX\) outside \(O(L^2+M/(TX))=o(M/T)\) tiles.

Apply [simultaneous signed growth](simultaneous_apices.md) at \(L'=1000L\) to these disjoint subgraphs in the original ordinary body. All simple physical paths have length polynomial in M by the [physical path bound](common_label_chambers.md#private-chambers-and-complete-physical-folds). The coefficient \(L'^{120}\max_i\Phi(6p_i)\) is \(2^{O((\log L)^2)}\), at most \(X^{1/10}\) eventually. Apply (1) to just the tiles with \(|3R_i-R_i|<p_i/X^{1/5}\). For this subcollection
\[
       \sum p_i
         \le X^{1/10}\left(O(M/X)+\sum p_i/X^{1/5}\right).
\]
Hence they cost \(o(M/T)\) tiles. Likewise (2) discards \(o(M/T)\) tiles of bad gcd. We retain the stations with successful tiles, satisfying
\[
    T\le p_i\le TX,\qquad |3R_i-R_i|\ge p_i/X^{1/5},
                   \qquad \gcd(R_i-R_i)\in\{1,2\}.                \tag{1}
\]
All losses are relative to the number of separate stations.

## Price interpolation along the original stretches

The remainder uses [the low-price and interpolation steps](vertex_tile_cut.md#bounding-the-arm-lows-on-the-separated-stations). We recall the counts since the scale exponents and the available labels differ.

Put \(Z_0=TX^6,\ t=TX^2\). Divide each intact stretch in chosen lower coordinates into windows of \(Z_0\) integer positions, then into bins of t positions. Among the stations with arm low at least \(4Z_0\), two bins at index separation at least five, with two such stations each, give a power opening by [the four-position test](signed_arm_access.md#four-positions-in-a-window). The arms have signed cost at most \(10d\le t\). A repeated final label already gives a simple dyadic. The passing pairs use only the two chosen arms and the corresponding intact original stretch. Distinct windows have disjoint open supports, so at most \(O(|Z|L)\) windows can trigger this test. Elsewhere only five bins at most have two or more such stations. The spacing of T in chosen lower coordinates therefore gives a total of at most
\[
             O\left(X^4(M/Z_0+|Z|+L^2)+X^6|Z|L\right)=o(M/T)
\]
expensive stations. Only the labels Z occur in this projection. In particular any H sites on intervening original rail segments need not be cut. Fix arm lows of at most \(4TX^6\) at the remaining stations.

Group U consecutive stations in each stretch. Lose incomplete groups, at cost \(O(U(|Z|+L^2))=o(M/T)\). Discard groups whose chosen original bill between their extremes exceeds \(UTX\), losing \(O(M/(UTX))\) groups. There remain \(\Omega(M/(TU))\) disjoint groups.

In each group form complete runs of X consecutive interstation gaps. Every gap contains the earlier station's tile. Among the X tiles of a run at least \(X/O(\log X)\) have maxima in a common dyadic class \([Y,2Y)\), \(T/2\le Y\le TX\). By (1) the [integer packet](apex_packet.md#an-integer-packet) needs \(O(X^{1/5}\log^2(2Y))\) such tiles for a progression of step one or two and width at least \(100Y\). This is available as \(\log Y=O(L)\). Keep a step-two subprogression of width \(2T\). Every other tile in the run uses its original rail prices. Thus the complete run admits its own baseline and all even increments up to \(2T\). Each baseline exceeds T because of the intervening rail portions. The sum of the baselines is at most \(2UTX\).

Write \(F_i\) for cumulative baselines at the run boundaries and \(a_i\) for the fixed arm prices there. Keep a larger parity class of \(F_i+a_i\). For any retained \(i<j\) all even prices in
\[
        [F_j-F_i+a_i+a_j,\quad F_j-F_i+a_i+a_j+2T(j-i)]
\]
are genuine. The choices are made on complete runs, using neither of the two endpoint arms internally.

Apply [Vivian 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md) to the **distinct integer coordinates** \(\lfloor F_i/T\rfloor\), with \(Q=4X^6+2\). The least dyadic coordinate bound is \(O(UX)\) and the retained count is \(\Omega(U/X)\). Thus the inverse density is \(O(X^2)\) and there are at least order \((\log U)/\log X\) refinements. This dominates \(\log X\). Its paired-bin test finds a dyadic P with
\[
     (1-\epsilon)P\le\lfloor F_j/T\rfloor-\lfloor F_i/T\rfloor
          \le(1-\epsilon/2)P,\qquad j-i\ge\epsilon P,\qquad
                      \epsilon P\ge4Q .
\]
The actual scaled difference has rounding error less than one. Its scaled total low is at most \((1-\epsilon/2)P+1+8X^6\le P\), and the upper is at least \((1-\epsilon)P-1+2\epsilon P\ge P\). Hence the true interval of even prices contains the even power \(TP\).

A repeated final label closes a physical dyadic. Otherwise the \(\Omega(M/(TU))\) disjoint groups give private power openings between Z labels, contrary to the bound \(O(|Z|L)=o(M/(TU))\). This proves the claim. The rounding uses actual physical parity before any scaling. No power is inferred from a fractionally rounded length alone.
